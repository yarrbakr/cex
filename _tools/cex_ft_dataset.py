#!/usr/bin/env python3
"""
cex_ft_dataset.py -- Fine-tuning dataset generator for cex-student (v3).

7 generators produce ~8,635 training pairs from 6,255+ verified repo artifacts.
Outputs Alpaca-format JSONL for QLoRA fine-tuning on gemma2:9b.

Usage:
    python _tools/cex_ft_dataset.py --generate all
    python _tools/cex_ft_dataset.py --generate g1,g2
    python _tools/cex_ft_dataset.py --stats
    python _tools/cex_ft_dataset.py --validate _data/ft/cex_student_train.jsonl
    python _tools/cex_ft_dataset.py --export --format alpaca
"""

import argparse
import glob
import hashlib
import json
import os
import random
import re
import sys
import time
import traceback
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
KINDS_META_PATH = REPO_ROOT / ".cex" / "kinds_meta.json"
CONFIG_PATH = REPO_ROOT / "_data" / "ft" / "generator_config.yaml"
TRAIN_PATH = REPO_ROOT / "_data" / "ft" / "cex_student_train.jsonl"
EVAL_PATH = REPO_ROOT / "_data" / "ft" / "cex_student_eval.jsonl"
STATS_PATH = REPO_ROOT / "_data" / "ft" / "dataset_stats.json"

PILLAR_NUCLEUS_MAP = {
    "P01": "N04", "P02": "N03", "P03": "N03", "P04": "N05",
    "P05": "N03", "P06": "N03", "P07": "N05", "P08": "N03",
    "P09": "N05", "P10": "N04", "P11": "N05", "P12": "N07",
}

PTBR_PATTERNS = [
    r"\b(voce|voces|tambem|nao|entao|porque|atraves)\b",
    r"\b(funcao|funcoes|acao|acoes|solucao|producao)\b",
    r"\b(analise|indice|indices|conteudo|titulo)\b",
    r"\b(configuracao|aplicacao|validacao|descricao)\b",
    r"\b(instancia|especifica|nucleo|nucleos)\b",
]
_PTBR_RE = re.compile("|".join(PTBR_PATTERNS), re.IGNORECASE)

VERB_VARIANTS = [
    "create", "build", "make", "set up", "configure",
    "generate", "design", "write", "produce", "scaffold",
]


def load_kinds_meta():
    with open(KINDS_META_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def parse_frontmatter(content):
    if not content.startswith("---"):
        return None, content
    end = content.find("---", 3)
    if end < 0:
        return None, content
    fm_text = content[3:end].strip()
    fm = {}
    for line in fm_text.split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            key, _, val = line.partition(":")
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if val.startswith("["):
                try:
                    val = json.loads(val.replace("'", '"'))
                except Exception:
                    val = [
                        v.strip().strip("'\"")
                        for v in val[1:-1].split(",") if v.strip()
                    ]
            fm[key] = val
    body = content[end + 3:].strip()
    return fm, body


def has_ptbr(text):
    return bool(_PTBR_RE.search(text))


def hash_pair(instruction, output, prefix_len=500):
    raw = instruction + "|" + output[:prefix_len]
    return hashlib.sha256(raw.encode("utf-8", errors="ignore")).hexdigest()[:16]


def scan_artifacts(kinds_meta):
    """Scan repo for .md files with valid frontmatter and kind field."""
    patterns = [
        str(REPO_ROOT / "N0*_*" / "**" / "*.md"),
        str(REPO_ROOT / "archetypes" / "builders" / "**" / "*.md"),
    ]
    artifacts = []
    seen_hashes = set()
    for pat in patterns:
        for fpath in glob.glob(pat, recursive=True):
            if "compiled" in fpath or "node_modules" in fpath:
                continue
            try:
                with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
            except Exception:
                continue
            fm, body = parse_frontmatter(content)
            if not fm or "kind" not in fm:
                continue
            if len(body) < 200:
                continue
            kind = fm["kind"]
            if kind not in kinds_meta:
                continue
            content_hash = hashlib.sha256(
                content[:500].encode("utf-8", errors="ignore")
            ).hexdigest()[:16]
            if content_hash in seen_hashes:
                continue
            seen_hashes.add(content_hash)
            artifacts.append({
                "path": fpath,
                "kind": kind,
                "frontmatter": fm,
                "body": body,
                "full_content": content,
            })
    return artifacts


# ---------------------------------------------------------------------------
# G1: Artifact Completion (~4000 pairs)
# ---------------------------------------------------------------------------
def generate_g1(kinds_meta, artifacts, config=None):
    """Artifact completion pairs from repo artifacts."""
    target = 4000
    cap_per_kind = 20
    floor_per_kind = 3

    by_kind = defaultdict(list)
    for art in artifacts:
        by_kind[art["kind"]].append(art)

    pairs = []
    kinds_used = set()

    for kind in sorted(by_kind.keys()):
        items = by_kind[kind]
        random.shuffle(items)
        n = min(len(items), cap_per_kind)
        n = max(n, min(len(items), floor_per_kind))
        for item in items[:n]:
            meta = kinds_meta.get(kind, {})
            pillar = meta.get("pillar", item["frontmatter"].get("pillar", "P01"))
            primary_8f = meta.get("primary_8f", "F6_produce")
            desc = meta.get("description", kind.replace("_", " "))
            keywords = item["frontmatter"].get("keywords", "")
            if isinstance(keywords, list):
                keywords = ", ".join(str(k) for k in keywords)
            elif not keywords:
                keywords = item["frontmatter"].get("tags", "")
                if isinstance(keywords, list):
                    keywords = ", ".join(str(k) for k in keywords)

            instruction = (
                "Produce a %s artifact for domain: %s. "
                "Follow the 8F pipeline." % (kind, desc)
            )
            inp = (
                "Kind: %s\nPillar: %s\n8F: %s\n"
                "Keywords: %s\nPurpose: %s" % (
                    kind, pillar, primary_8f, keywords, desc
                )
            )
            output = item["full_content"]

            if has_ptbr(instruction) or has_ptbr(inp):
                continue

            pairs.append({
                "instruction": instruction,
                "input": inp,
                "output": output,
                "task_type": "artifact_completion",
                "kind": kind,
                "pillar": pillar,
                "source": "repo_artifact",
            })
            kinds_used.add(kind)

    random.shuffle(pairs)
    if len(pairs) > target:
        pairs = pairs[:target]

    print("  G1 artifact_completion: %d pairs, %d kinds" % (
        len(pairs), len(kinds_used)))
    return pairs


# ---------------------------------------------------------------------------
# G2: Intent Classification (~1700 pairs)
# ---------------------------------------------------------------------------
def _load_prompt_compiler_patterns():
    """Extract kind patterns from the prompt compiler."""
    pc_path = (
        REPO_ROOT / "N00_genesis" / "P03_prompt" / "layers"
        / "p03_pc_cex_universal.md"
    )
    patterns = defaultdict(list)
    if not pc_path.exists():
        return patterns
    try:
        with open(pc_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception:
        return patterns

    for line in content.split("\n"):
        line = line.strip()
        if not line.startswith("|") or "---" in line:
            continue
        cols = [c.strip() for c in line.split("|")]
        cols = [c for c in cols if c]
        if len(cols) >= 3:
            phrase = cols[0].strip('"').strip("'")
            if phrase.lower() in (
                "user says", "user input", "pattern", "trigger",
            ):
                continue
            kind_match = re.search(r"kind:\s*(\w+)", " ".join(cols[1:]))
            if kind_match:
                patterns[kind_match.group(1)].append(phrase)
    return patterns


def generate_g2(kinds_meta, config=None):
    """Intent classification pairs."""
    pc_patterns = _load_prompt_compiler_patterns()
    pairs = []
    kinds_used = set()

    for kind, meta in sorted(kinds_meta.items()):
        desc = meta.get("description", kind.replace("_", " "))
        pillar = meta.get("pillar", "P01")
        nucleus = PILLAR_NUCLEUS_MAP.get(pillar, "N03")

        phrases = []

        for verb in random.sample(VERB_VARIANTS, min(3, len(VERB_VARIANTS))):
            phrases.append("%s a %s" % (verb, kind.replace("_", " ")))
        phrases.append(
            "I need a %s for %s" % (kind.replace("_", " "), desc))
        phrases.append("set up %s" % kind.replace("_", " "))

        if kind in pc_patterns:
            for pat in pc_patterns[kind]:
                if pat not in phrases:
                    phrases.append(pat)

        for phrase in phrases:
            if has_ptbr(phrase):
                continue
            instruction = (
                "Classify the user intent into "
                "{kind, pillar, nucleus, verb}."
            )
            inp = 'User request: "%s"' % phrase

            verb = "create"
            for v in VERB_VARIANTS:
                if v in phrase.lower():
                    verb = v
                    break

            output = (
                "kind: %s\npillar: %s\nnucleus: %s\n"
                "verb: %s\nconfidence: 0.95" % (
                    kind, pillar, nucleus, verb)
            )
            pairs.append({
                "instruction": instruction,
                "input": inp,
                "output": output,
                "task_type": "intent_classification",
                "kind": kind,
                "pillar": pillar,
                "source": "template_expansion",
            })
            kinds_used.add(kind)

    random.shuffle(pairs)
    target = 1700
    if len(pairs) > target:
        pairs = pairs[:target]

    print("  G2 intent_classification: %d pairs, %d kinds" % (
        len(pairs), len(kinds_used)))
    return pairs


# ---------------------------------------------------------------------------
# G3: Frontmatter Validation (~1500 pairs)
# ---------------------------------------------------------------------------
REQUIRED_FM_FIELDS = ["id", "kind", "pillar", "version", "title"]


def _corrupt_frontmatter(fm_dict, corruption_type):
    """Create a corrupted copy of frontmatter for negative examples."""
    corrupted = dict(fm_dict)
    if corruption_type == "missing_required_field":
        field = random.choice(REQUIRED_FM_FIELDS)
        if field in corrupted:
            del corrupted[field]
            return corrupted, "Missing required field: %s" % field
        return corrupted, None
    elif corruption_type == "wrong_type":
        corrupted["version"] = 123
        return corrupted, "Wrong type: version should be string, got int"
    elif corruption_type == "invalid_enum_value":
        corrupted["pillar"] = "P99"
        return corrupted, "Invalid enum: pillar P99 not in P01-P12"
    elif corruption_type == "extra_unknown_field":
        corrupted["bogus_field_xyz"] = "unexpected"
        return corrupted, "Unknown field: bogus_field_xyz not in schema"
    elif corruption_type == "malformed_yaml":
        corrupted["title"] = "unbalanced: [bracket"
        return corrupted, "Malformed YAML: unbalanced bracket in title"
    return corrupted, None


def _fm_to_yaml_str(fm_dict):
    lines = ["---"]
    for k, v in fm_dict.items():
        if isinstance(v, list):
            lines.append(
                "%s: [%s]" % (k, ", ".join(str(x) for x in v)))
        elif isinstance(v, (int, float)):
            lines.append("%s: %s" % (k, v))
        else:
            lines.append('%s: "%s"' % (k, v))
    lines.append("---")
    return "\n".join(lines)


def generate_g3(kinds_meta, artifacts, config=None):
    """Frontmatter validation pairs (valid + corrupted)."""
    pairs = []
    valid_fms = []

    for art in artifacts:
        fm = art["frontmatter"]
        if "kind" in fm and "pillar" in fm:
            valid_fms.append(fm)
    random.shuffle(valid_fms)

    for fm in valid_fms[:750]:
        fm_str = _fm_to_yaml_str(fm)
        instruction = (
            "Validate this artifact frontmatter against the CEX schema.")
        inp = fm_str
        output = (
            "valid: true\nissues: none\nfields_present: %s" %
            ", ".join(sorted(fm.keys()))
        )
        pairs.append({
            "instruction": instruction,
            "input": inp,
            "output": output,
            "task_type": "frontmatter_validation",
            "kind": fm.get("kind", "unknown"),
            "pillar": fm.get("pillar", "P01"),
            "source": "valid_frontmatter",
        })

    corruption_types = [
        "missing_required_field", "wrong_type", "invalid_enum_value",
        "extra_unknown_field", "malformed_yaml",
    ]
    for fm in valid_fms[:750]:
        ctype = random.choice(corruption_types)
        corrupted, issue = _corrupt_frontmatter(fm, ctype)
        if issue is None:
            continue
        fm_str = _fm_to_yaml_str(corrupted)
        instruction = (
            "Validate this artifact frontmatter against the CEX schema.")
        inp = fm_str
        output = (
            "valid: false\nissues:\n  - %s\ncorrection: %s" %
            (issue, ctype)
        )
        pairs.append({
            "instruction": instruction,
            "input": inp,
            "output": output,
            "task_type": "frontmatter_validation",
            "kind": fm.get("kind", "unknown"),
            "pillar": fm.get("pillar", "P01"),
            "source": "corrupted_frontmatter",
        })

    random.shuffle(pairs)
    print("  G3 frontmatter_validation: %d pairs" % len(pairs))
    return pairs


# ---------------------------------------------------------------------------
# G4: Handoff Drafting (~335 pairs)
# ---------------------------------------------------------------------------
def generate_g4(kinds_meta, config=None):
    """Handoff drafting from real handoffs + specs."""
    pairs = []
    handoff_dir = REPO_ROOT / ".cex" / "runtime" / "handoffs"
    spec_dir = REPO_ROOT / "_docs" / "specs"

    if handoff_dir.exists():
        for fpath in sorted(handoff_dir.glob("*.md")):
            if fpath.name.startswith("n0") and fpath.name.endswith("_task.md"):
                continue
            try:
                content = fpath.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            if len(content) < 100:
                continue

            fm, body = parse_frontmatter(content)
            nucleus = "N03"
            if fm and "nucleus" in fm:
                nucleus = fm["nucleus"].upper()
            mission = fpath.stem.rsplit("_", 1)[0]

            instruction = (
                "Draft a dispatch handoff for nucleus %s." % nucleus)
            inp = (
                "Mission: %s\nNucleus: %s\n"
                "Include: task description, context artifacts, "
                "expected output, completion signal." % (mission, nucleus)
            )
            pairs.append({
                "instruction": instruction,
                "input": inp,
                "output": content,
                "task_type": "handoff_drafting",
                "kind": "handoff",
                "pillar": "P12",
                "source": "real_handoff",
            })

    if spec_dir.exists():
        for fpath in sorted(spec_dir.glob("spec_*.md")):
            try:
                content = fpath.read_text(
                    encoding="utf-8", errors="ignore")
            except Exception:
                continue
            if len(content) < 200:
                continue

            fm, body = parse_frontmatter(content)
            title = fpath.stem.replace(
                "spec_", "").replace("_", " ").title()

            for nuc in random.sample(
                ["N01", "N02", "N03", "N04", "N05"], 2
            ):
                instruction = (
                    "Draft a dispatch handoff for nucleus %s." % nuc)
                inp = (
                    "Mission: %s\nNucleus: %s\n"
                    "Spec excerpt:\n%s" % (title, nuc, body[:800])
                )
                output = (
                    "---\nnucleus: %s\ntask: dispatch\n"
                    "created: 2026-04-25\n---\n"
                    "# Task for %s\n\n%s\n\n"
                    "## Context\nSpec: %s\n\n"
                    "## Expected Output\n"
                    "Artifacts per spec section 4.\n\n"
                    "## ON COMPLETION\n"
                    "1. git add -A && git commit\n"
                    "2. Signal complete\n" % (
                        nuc, nuc, title, fpath.name)
                )
                pairs.append({
                    "instruction": instruction,
                    "input": inp,
                    "output": output,
                    "task_type": "handoff_drafting",
                    "kind": "handoff",
                    "pillar": "P12",
                    "source": "synthetic_from_spec",
                })

    if pairs:
        pairs = pairs * 2
    random.shuffle(pairs)
    target = 335
    if len(pairs) > target:
        pairs = pairs[:target]

    print("  G4 handoff_drafting: %d pairs" % len(pairs))
    return pairs


# ---------------------------------------------------------------------------
# G5: 8F Pipeline Reasoning (~600 pairs)
# ---------------------------------------------------------------------------
def generate_g5(kinds_meta, config=None):
    """8F pipeline reasoning from builder ISOs."""
    pairs = []
    builders_dir = REPO_ROOT / "archetypes" / "builders"

    if not builders_dir.exists():
        print("  G5 8f_pipeline_reasoning: 0 pairs (no builders dir)")
        return pairs

    for builder_dir in sorted(builders_dir.iterdir()):
        if not builder_dir.is_dir():
            continue
        kind = builder_dir.name.replace("-builder", "").replace("-", "_")
        if kind.startswith("_"):
            continue

        prompt_iso = builder_dir / ("bld_prompt_%s.md" % kind)
        eval_iso = builder_dir / ("bld_eval_%s.md" % kind)

        prompt_content = ""
        eval_content = ""

        if prompt_iso.exists():
            try:
                prompt_content = prompt_iso.read_text(
                    encoding="utf-8", errors="ignore")
            except Exception:
                pass
        if eval_iso.exists():
            try:
                eval_content = eval_iso.read_text(
                    encoding="utf-8", errors="ignore")
            except Exception:
                pass

        if not prompt_content and not eval_content:
            continue

        meta = kinds_meta.get(kind, {})
        pillar = meta.get("pillar", "P01")
        primary_8f = meta.get("primary_8f", "F6_produce")

        instruction = (
            "Show the 8F pipeline trace for building a "
            "%s artifact." % kind
        )
        inp = "Kind: %s\nPillar: %s\n8F: %s" % (
            kind, pillar, primary_8f)

        approach = "template"
        if prompt_content and "template" not in prompt_content.lower():
            approach = "fresh"

        trace_lines = [
            "=== 8F PIPELINE ===",
            "F1 CONSTRAIN: kind=%s, pillar=%s" % (kind, pillar),
            "F2 BECOME: %s-builder loaded (12 ISOs)" % (
                kind.replace("_", "-")),
            "F3 INJECT: kc_%s.md loaded" % kind,
            "F4 REASON: approach=%s" % approach,
            "F5 CALL: compile+doctor ready",
            "F6 PRODUCE: artifact generated",
            "F7 GOVERN: quality gate applied",
            "F8 COLLABORATE: saved, compiled, committed",
            "===================",
        ]

        if prompt_content:
            _, pbody = parse_frontmatter(prompt_content)
            trace_lines.append(
                "\n## Builder Instructions (from bld_prompt)")
            trace_lines.append(pbody[:600])

        if eval_content:
            _, ebody = parse_frontmatter(eval_content)
            trace_lines.append(
                "\n## Quality Gates (from bld_eval)")
            trace_lines.append(ebody[:400])

        output = "\n".join(trace_lines)

        pairs.append({
            "instruction": instruction,
            "input": inp,
            "output": output,
            "task_type": "8f_pipeline_reasoning",
            "kind": kind,
            "pillar": pillar,
            "source": "builder_isos",
        })

        if prompt_content:
            _, pbody = parse_frontmatter(prompt_content)
            instruction2 = (
                "What are the production steps for a "
                "%s artifact?" % kind
            )
            pairs.append({
                "instruction": instruction2,
                "input": inp,
                "output": pbody[:2000],
                "task_type": "8f_pipeline_reasoning",
                "kind": kind,
                "pillar": pillar,
                "source": "builder_prompt_iso",
            })

    random.shuffle(pairs)
    target = 600
    if len(pairs) > target:
        pairs = pairs[:target]

    print("  G5 8f_pipeline_reasoning: %d pairs" % len(pairs))
    return pairs


# ---------------------------------------------------------------------------
# G6: Vocabulary + Terminology (~500 pairs)
# ---------------------------------------------------------------------------
def generate_g6(kinds_meta, config=None):
    """Vocabulary and terminology mapping pairs."""
    pairs = []

    md_path = REPO_ROOT / "_docs" / "specs" / "spec_metaphor_dictionary.md"
    if md_path.exists():
        try:
            content = md_path.read_text(
                encoding="utf-8", errors="ignore")
        except Exception:
            content = ""

        for line in content.split("\n"):
            line = line.strip()
            if not line.startswith("|") or "---" in line:
                continue
            cols = [c.strip() for c in line.split("|")]
            cols = [c for c in cols if c]
            if len(cols) >= 3:
                user_says = cols[0]
                if user_says.lower() in (
                    "user says", "metaphor", "internal term",
                ):
                    continue
                industry_term = cols[1] if len(cols) > 1 else ""
                cex_impl = cols[2] if len(cols) > 2 else ""

                if not industry_term or has_ptbr(user_says):
                    continue

                instruction = (
                    "Map the user term to the correct "
                    "CEX industry term."
                )
                inp = 'User says: "%s"' % user_says
                output = (
                    "industry_term: %s\n"
                    "cex_implementation: %s\n"
                    "usage: Use '%s' in all artifacts "
                    "and handoffs." % (
                        industry_term, cex_impl, industry_term)
                )
                pairs.append({
                    "instruction": instruction,
                    "input": inp,
                    "output": output,
                    "task_type": "vocabulary_terminology",
                    "kind": "glossary_entry",
                    "pillar": "P01",
                    "source": "metaphor_dictionary",
                })

    for vc_path in sorted(
        REPO_ROOT.glob("N0*_*/P01_knowledge/kc_*_vocabulary.md")
    ):
        try:
            content = vc_path.read_text(
                encoding="utf-8", errors="ignore")
        except Exception:
            continue
        fm, body = parse_frontmatter(content)
        if not fm:
            continue

        for line in body.split("\n"):
            line = line.strip()
            if not line.startswith("|") or "---" in line:
                continue
            cols = [c.strip() for c in line.split("|")]
            cols = [c for c in cols if c]
            if len(cols) >= 3:
                term = cols[0]
                if term.lower() in (
                    "term", "new term", "canonical term",
                ):
                    continue
                definition = cols[1]
                if has_ptbr(term) or has_ptbr(definition):
                    continue

                instruction = (
                    "Define this CEX term with its "
                    "industry equivalent."
                )
                inp = 'Term: "%s"' % term
                output = (
                    "definition: %s\ndomain: %s" % (
                        definition, fm.get("domain", "general"))
                )
                pairs.append({
                    "instruction": instruction,
                    "input": inp,
                    "output": output,
                    "task_type": "vocabulary_terminology",
                    "kind": "glossary_entry",
                    "pillar": "P01",
                    "source": "vocabulary_kc",
                })

    for kind, meta in sorted(kinds_meta.items()):
        desc = meta.get("description", "")
        boundary = meta.get("boundary", "")
        if not desc:
            continue
        instruction = (
            "What is a %s in the CEX taxonomy?" % kind)
        inp = "Kind: %s" % kind
        output = (
            "kind: %s\ndescription: %s\n"
            "boundary: %s\npillar: %s\n"
            "llm_function: %s" % (
                kind, desc, boundary,
                meta.get("pillar", "P01"),
                meta.get("llm_function", "PRODUCE"),
            )
        )
        pairs.append({
            "instruction": instruction,
            "input": inp,
            "output": output,
            "task_type": "vocabulary_terminology",
            "kind": kind,
            "pillar": meta.get("pillar", "P01"),
            "source": "kinds_meta",
        })

    random.shuffle(pairs)
    target = 500
    if len(pairs) > target:
        pairs = pairs[:target]

    print("  G6 vocabulary_terminology: %d pairs" % len(pairs))
    return pairs


# ---------------------------------------------------------------------------
# G7: Error Correction (~300 pairs)
# ---------------------------------------------------------------------------
def generate_g7(kinds_meta, config=None):
    """Error correction pairs from feedback ISOs."""
    pairs = []
    builders_dir = REPO_ROOT / "archetypes" / "builders"

    if not builders_dir.exists():
        print("  G7 error_correction: 0 pairs (no builders dir)")
        return pairs

    for builder_dir in sorted(builders_dir.iterdir()):
        if not builder_dir.is_dir():
            continue
        kind = builder_dir.name.replace(
            "-builder", "").replace("-", "_")
        if kind.startswith("_"):
            continue

        feedback_iso = builder_dir / ("bld_feedback_%s.md" % kind)
        if not feedback_iso.exists():
            continue

        try:
            content = feedback_iso.read_text(
                encoding="utf-8", errors="ignore")
        except Exception:
            continue

        fm, body = parse_frontmatter(content)
        if not body or len(body) < 100:
            continue

        meta = kinds_meta.get(kind, {})
        pillar = meta.get("pillar", "P01")

        instruction = (
            "Identify and correct common errors in a "
            "%s artifact." % kind
        )
        inp = "Kind: %s\nPillar: %s" % (kind, pillar)
        output = body[:2000]

        if has_ptbr(output):
            continue

        pairs.append({
            "instruction": instruction,
            "input": inp,
            "output": output,
            "task_type": "error_correction",
            "kind": kind,
            "pillar": pillar,
            "source": "feedback_iso",
        })

    if pairs:
        pairs = pairs * 2
    random.shuffle(pairs)
    target = 300
    if len(pairs) > target:
        pairs = pairs[:target]

    print("  G7 error_correction: %d pairs" % len(pairs))
    return pairs


# ---------------------------------------------------------------------------
# Post-processing pipeline
# ---------------------------------------------------------------------------
def dedup_pairs(pairs):
    seen = set()
    unique = []
    for p in pairs:
        h = hash_pair(p["instruction"], p["output"])
        if h not in seen:
            seen.add(h)
            unique.append(p)
    removed = len(pairs) - len(unique)
    if removed:
        print("  Dedup: removed %d duplicates" % removed)
    return unique


def filter_language(pairs):
    clean = []
    removed = 0
    for p in pairs:
        text = (
            p["instruction"] + " " + p["input"] + " " +
            p.get("output", "")[:200]
        )
        if has_ptbr(text):
            removed += 1
            continue
        clean.append(p)
    if removed:
        print("  Language filter: removed %d PT-BR pairs" % removed)
    return clean


def filter_short_outputs(pairs, min_len=50):
    clean = []
    removed = 0
    for p in pairs:
        if len(p.get("output", "")) < min_len:
            removed += 1
            continue
        clean.append(p)
    if removed:
        print("  Length filter: removed %d short outputs" % removed)
    return clean


def split_train_eval(pairs, seed=42):
    """Kind-level split: all examples of a kind go to train OR eval."""
    rng = random.Random(seed)
    kinds = sorted(set(p["kind"] for p in pairs))
    rng.shuffle(kinds)

    pillar_kinds = defaultdict(list)
    for k in kinds:
        pillar = None
        for p in pairs:
            if p["kind"] == k:
                pillar = p.get("pillar", "P01")
                break
        if pillar:
            pillar_kinds[pillar].append(k)

    eval_kinds = set()
    for pillar, pkinds in sorted(pillar_kinds.items()):
        n_eval = max(2, len(pkinds) // 10)
        eval_kinds.update(pkinds[:n_eval])

    remaining = [k for k in kinds if k not in eval_kinds]
    while len(eval_kinds) < 30 and remaining:
        eval_kinds.add(remaining.pop(0))

    train = [p for p in pairs if p["kind"] not in eval_kinds]
    eval_ = [p for p in pairs if p["kind"] in eval_kinds]

    print("  Split: %d train (%d kinds), %d eval (%d kinds)" % (
        len(train), len(kinds) - len(eval_kinds),
        len(eval_), len(eval_kinds),
    ))
    return train, eval_


def to_alpaca(pair):
    rec = {
        "instruction": pair["instruction"],
        "input": pair["input"],
        "output": pair["output"],
    }
    for meta_key in ("task_type", "kind", "pillar", "source"):
        if meta_key in pair:
            rec[meta_key] = pair[meta_key]
    return rec


def write_jsonl(pairs, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for p in pairs:
            line = json.dumps(to_alpaca(p), ensure_ascii=True)
            f.write(line + "\n")
    print("  Wrote %d pairs to %s" % (len(pairs), path))


# ---------------------------------------------------------------------------
# CLI: --stats
# ---------------------------------------------------------------------------
def show_stats(path=None):
    if path is None:
        path = TRAIN_PATH
    path = Path(path)
    if not path.exists():
        alt = REPO_ROOT / "_data" / "ft" / "ft_all.jsonl"
        if alt.exists():
            path = alt
        else:
            print("[FAIL] No dataset found at %s" % path)
            return 1

    pairs = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                pairs.append(json.loads(line))

    print("=== Dataset Stats: %s ===" % path.name)
    print("Total pairs: %d" % len(pairs))

    kinds = Counter()
    task_types = Counter()
    pillars = Counter()
    output_lens = []
    yaml_count = 0

    for p in pairs:
        kind_match = re.search(r"Kind:\s*(\w+)", p.get("input", ""))
        if kind_match:
            kinds[kind_match.group(1)] += 1

        if "task_type" in p:
            task_types[p["task_type"]] += 1

        pillar_match = re.search(
            r"Pillar:\s*(P\d+)", p.get("input", ""))
        if pillar_match:
            pillars[pillar_match.group(1)] += 1

        output = p.get("output", "")
        output_lens.append(len(output))
        if "---" in output and output.count("---") >= 2:
            yaml_count += 1

    print("\nKind coverage: %d unique kinds" % len(kinds))
    print("YAML output rate: %.1f%%" % (
        100 * yaml_count / max(len(pairs), 1)))

    if task_types:
        print("\nTask type distribution:")
        for tt, count in task_types.most_common():
            print("  %-25s %5d (%.1f%%)" % (
                tt, count, 100 * count / len(pairs)))

    print("\nPillar distribution:")
    for p_name in sorted(pillars.keys()):
        count = pillars[p_name]
        print("  %s: %5d (%.1f%%)" % (
            p_name, count, 100 * count / len(pairs)))

    if output_lens:
        output_lens.sort()
        print(
            "\nOutput length: min=%d, median=%d, max=%d, mean=%d" % (
                output_lens[0],
                output_lens[len(output_lens) // 2],
                output_lens[-1],
                sum(output_lens) // len(output_lens),
            ))

    print("\nTop 10 kinds:")
    for kind, count in kinds.most_common(10):
        print("  %-30s %5d" % (kind, count))

    ptbr_count = 0
    for p in pairs:
        text = (
            p.get("instruction", "") + " " +
            p.get("input", "") + " " +
            p.get("output", "")[:200]
        )
        if has_ptbr(text):
            ptbr_count += 1
    print("\nPT-BR contamination: %d (%.1f%%)" % (
        ptbr_count,
        100 * ptbr_count / max(len(pairs), 1),
    ))

    return 0


# ---------------------------------------------------------------------------
# CLI: --validate
# ---------------------------------------------------------------------------
def validate_dataset(path):
    path = Path(path)
    if not path.exists():
        print("[FAIL] File not found: %s" % path)
        return 1

    errors = []
    total = 0
    valid = 0

    with open(path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            total += 1
            line = line.strip()
            if not line:
                continue
            try:
                pair = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append(
                    "Line %d: invalid JSON -- %s" % (i, e))
                continue

            for field in ["instruction", "input", "output"]:
                if field not in pair:
                    errors.append(
                        "Line %d: missing field '%s'" % (i, field))
                    continue

            if len(pair.get("output", "")) < 50:
                errors.append(
                    "Line %d: output too short (%d chars)" % (
                        i, len(pair.get("output", ""))))
                continue

            valid += 1

    print("=== Validation: %s ===" % path.name)
    print("Total lines: %d" % total)
    print("Valid pairs: %d" % valid)
    print("Errors: %d" % len(errors))

    if errors:
        print("\nFirst 20 errors:")
        for e in errors[:20]:
            print("  %s" % e)

    return 0 if not errors else 1


# ---------------------------------------------------------------------------
# CLI: --generate
# ---------------------------------------------------------------------------
def run_generate(generators_str):
    print("=== CEX FT Dataset Generator v3 ===")
    print("Loading kinds_meta.json...")
    kinds_meta = load_kinds_meta()
    print("  %d kinds loaded" % len(kinds_meta))

    print("Scanning artifacts...")
    t0 = time.time()
    artifacts = scan_artifacts(kinds_meta)
    print("  %d verified artifacts (%.1fs)" % (
        len(artifacts), time.time() - t0))

    gen_map = {
        "g1": ("artifact_completion",
               lambda: generate_g1(kinds_meta, artifacts)),
        "g2": ("intent_classification",
               lambda: generate_g2(kinds_meta)),
        "g3": ("frontmatter_validation",
               lambda: generate_g3(kinds_meta, artifacts)),
        "g4": ("handoff_drafting",
               lambda: generate_g4(kinds_meta)),
        "g5": ("8f_pipeline_reasoning",
               lambda: generate_g5(kinds_meta)),
        "g6": ("vocabulary_terminology",
               lambda: generate_g6(kinds_meta)),
        "g7": ("error_correction",
               lambda: generate_g7(kinds_meta)),
    }

    if generators_str == "all":
        selected = sorted(gen_map.keys())
    else:
        selected = [
            g.strip().lower() for g in generators_str.split(",")]
        for g in selected:
            if g not in gen_map:
                print("[FAIL] Unknown generator: %s (valid: %s)" % (
                    g, ", ".join(sorted(gen_map.keys()))))
                return 1

    all_pairs = []
    print("\nRunning %d generators..." % len(selected))
    for gen_id in selected:
        name, fn = gen_map[gen_id]
        try:
            pairs = fn()
            all_pairs.extend(pairs)
        except Exception as e:
            print("  [FAIL] %s: %s" % (gen_id, e))
            traceback.print_exc()

    print("\n--- Post-processing ---")
    print("Raw pairs: %d" % len(all_pairs))

    all_pairs = dedup_pairs(all_pairs)
    all_pairs = filter_language(all_pairs)
    all_pairs = filter_short_outputs(all_pairs, min_len=50)

    train, eval_ = split_train_eval(all_pairs)

    print("\n--- Writing output ---")
    write_jsonl(train, TRAIN_PATH)
    write_jsonl(eval_, EVAL_PATH)

    train_kinds = len(set(p["kind"] for p in train))
    eval_kinds = len(set(p["kind"] for p in eval_))
    task_types = Counter(
        p.get("task_type", "unknown") for p in all_pairs)

    stats = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "total_pairs": len(all_pairs),
        "train_pairs": len(train),
        "eval_pairs": len(eval_),
        "train_kinds": train_kinds,
        "eval_kinds": eval_kinds,
        "generators_run": selected,
        "task_type_distribution": dict(task_types.most_common()),
    }
    with open(STATS_PATH, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, ensure_ascii=True)
    print("  Stats written to %s" % STATS_PATH)

    print("\n=== Summary ===")
    print("Train: %d pairs (%d kinds)" % (len(train), train_kinds))
    print("Eval:  %d pairs (%d kinds)" % (len(eval_), eval_kinds))
    for tt, count in task_types.most_common():
        print("  %-25s %5d" % (tt, count))
    print("[OK] Dataset generation complete.")
    return 0


# ---------------------------------------------------------------------------
# CLI: --export
# ---------------------------------------------------------------------------
def run_export(format_name):
    if format_name != "alpaca":
        print(
            "[FAIL] Only 'alpaca' format supported (got: %s)" %
            format_name)
        return 1

    if not TRAIN_PATH.exists():
        print(
            "[FAIL] No training data at %s. "
            "Run --generate first." % TRAIN_PATH)
        return 1

    print("Training data in Alpaca format at %s" % TRAIN_PATH)
    if EVAL_PATH.exists():
        print("Eval data at %s" % EVAL_PATH)
    return 0


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(
        description=(
            "CEX fine-tuning dataset generator "
            "for cex-student model (v3)"),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python _tools/cex_ft_dataset.py --generate all\n"
            "  python _tools/cex_ft_dataset.py --generate g1,g2\n"
            "  python _tools/cex_ft_dataset.py --stats\n"
            "  python _tools/cex_ft_dataset.py --validate "
            "_data/ft/cex_student_train.jsonl\n"
            "  python _tools/cex_ft_dataset.py --export "
            "--format alpaca\n"
        ),
    )
    parser.add_argument(
        "--generate", metavar="GENERATORS",
        help=(
            "Run generators "
            "(all, or comma-separated: g1,g2,g3,g4,g5,g6,g7)"),
    )
    parser.add_argument(
        "--stats", nargs="?", const="default", metavar="FILE",
        help="Show dataset statistics",
    )
    parser.add_argument(
        "--validate", metavar="FILE",
        help="Validate a JSONL dataset file",
    )
    parser.add_argument(
        "--export", action="store_true",
        help="Export dataset in specified format",
    )
    parser.add_argument(
        "--format", default="alpaca",
        help="Export format (default: alpaca)",
    )
    parser.add_argument(
        "--seed", type=int, default=42,
        help="Random seed (default: 42)",
    )

    args = parser.parse_args()
    random.seed(args.seed)

    if args.generate:
        return run_generate(args.generate)
    elif args.stats is not None:
        path = None if args.stats == "default" else args.stats
        return show_stats(path)
    elif args.validate:
        return validate_dataset(args.validate)
    elif args.export:
        return run_export(args.format)
    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main

        def _main_wrapper(argv):
            sys.argv = [sys.argv[0]] + argv
            return main()

        sys.exit(wrap_main(_main_wrapper, sys.argv[1:], label="cex_ft_dataset"))
    except ImportError:
        sys.exit(main())
