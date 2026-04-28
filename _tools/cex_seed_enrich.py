#!/usr/bin/env python3
"""Seed-word enrichment via Ollama local models.

Reads artifact body, extracts domain keywords via local LLM,
injects `keywords:` and optionally `8f:` into frontmatter.

Usage:
    python _tools/cex_seed_enrich.py --check                    # report gaps
    python _tools/cex_seed_enrich.py --fix --scope kind-kcs     # enrich kind KCs
    python _tools/cex_seed_enrich.py --fix --scope isos         # enrich ISOs
    python _tools/cex_seed_enrich.py --fix --scope nucleus      # enrich nucleus arts
    python _tools/cex_seed_enrich.py --fix --scope all          # everything
    python _tools/cex_seed_enrich.py --fix-8f                   # deterministic 8f injection
    python _tools/cex_seed_enrich.py --fix --dry-run --scope X  # preview
    python _tools/cex_seed_enrich.py --fix --scope X --model gemma2:9b  # override model

Modes:
    --check     Report missing keywords/8f counts per scope
    --fix       Extract keywords via Ollama and inject
    --fix-8f    Deterministic 8f injection (no LLM, uses kinds_meta.json)
    --dry-run   Preview changes without writing

Models (fallback order):
    1. llama3.1:8b  (fast, proven agentic base)
    2. gemma2:9b    (structural, proven for frontmatter)
    3. qwen3:14b    (complex reasoning, slower)
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
KINDS_META = REPO / ".cex" / "kinds_meta.json"
KC_DIR = REPO / "N00_genesis" / "P01_knowledge" / "library" / "kind"
BUILDERS_DIR = REPO / "archetypes" / "builders"
NUCLEUS_DIRS = [REPO / d for d in [
    "N01_intelligence", "N02_marketing", "N03_engineering",
    "N04_knowledge", "N05_operations", "N06_commercial", "N07_admin"
]]

OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODELS = ["gemma2:9b", "llama3.1:8b", "qwen3:14b"]

# 8F mapping from kinds_meta.json llm_function field
FUNC_TO_8F = {
    "CONSTRAIN": "F1_constrain",
    "BECOME": "F2_become",
    "INJECT": "F3_inject",
    "REASON": "F4_reason",
    "CALL": "F5_call",
    "PRODUCE": "F6_produce",
    "GOVERN": "F7_govern",
    "COLLABORATE": "F8_collaborate",
}


def load_kinds_meta():
    with open(KINDS_META, encoding="utf-8") as f:
        return json.load(f)


def parse_frontmatter(text):
    """Return (fm_text, body_text, fm_dict)."""
    m = re.match(r"^(---\n.*?\n---)\n?(.*)", text, re.DOTALL)
    if not m:
        return "", text, {}
    fm_text = m.group(1)
    body = m.group(2)
    fm = {}
    for line in fm_text.split("\n"):
        if ":" in line and not line.startswith(" ") and not line.startswith("-") and line != "---":
            key, _, val = line.partition(":")
            fm[key.strip()] = val.strip().strip('"').strip("'")
    return fm_text, body, fm


def ollama_generate(prompt, model="llama3.1:8b", timeout=90):
    """Call Ollama API, return full response text."""
    payload = json.dumps({
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.1, "num_predict": 200}
    }).encode("utf-8")
    req = urllib.request.Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read())
            return data.get("response", "")
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        return ""


def extract_keywords_ollama(body_text, model="llama3.1:8b"):
    """Extract keywords from body text using Ollama."""
    truncated = body_text[:2000].replace("\n", " ").strip()
    if len(truncated) < 50:
        return []

    prompt = (
        "Extract 5-10 domain-specific technical keywords from this text. "
        "Return ONLY a JSON array of lowercase strings. No explanation, no markdown. "
        "Keywords must be specific technical terms, not generic words like 'system' or 'data'. "
        "Example output: [\"retrieval augmented generation\", \"vector embedding\", \"cosine similarity\"]\n\n"
        "Text: %s" % truncated
    )

    response = ollama_generate(prompt, model=model)
    if not response:
        return []

    # Parse JSON array from response
    # Try to find a JSON array in the response
    m = re.search(r'\[.*?\]', response, re.DOTALL)
    if not m:
        return []
    try:
        keywords = json.loads(m.group(0))
        if isinstance(keywords, list):
            # Clean: lowercase, strip, remove empties, max 10
            cleaned = []
            for kw in keywords[:10]:
                if isinstance(kw, str):
                    kw = kw.strip().lower()
                    if 2 < len(kw) < 60 and kw not in ("system", "data", "file", "code", "type"):
                        cleaned.append(kw)
            return cleaned
    except (json.JSONDecodeError, TypeError):
        pass
    return []


def inject_field(filepath, field_name, field_value, dry_run=False):
    """Inject a frontmatter field into a file. Returns True if changed."""
    text = filepath.read_text(encoding="utf-8")

    # Skip if field already exists
    if re.search(r"^%s:" % re.escape(field_name), text, re.MULTILINE):
        return False

    lines = text.split("\n")
    in_fm = False
    fm_end = None

    for i, line in enumerate(lines):
        if line.strip() == "---":
            if not in_fm:
                in_fm = True
                continue
            else:
                fm_end = i
                break

    if fm_end is None:
        return False

    # Find insertion point: before related: or density_score: or closing ---
    insert_idx = fm_end
    for i in range(1, fm_end):
        if lines[i].startswith("related:") or lines[i].startswith("density_score:"):
            insert_idx = i
            break

    # Format the value
    if isinstance(field_value, list):
        formatted = "%s: [%s]" % (field_name, ", ".join(field_value))
    else:
        formatted = '%s: "%s"' % (field_name, str(field_value).replace('"', "'"))

    lines.insert(insert_idx, formatted)

    if not dry_run:
        filepath.write_text("\n".join(lines), encoding="utf-8")

    return True


def find_files(scope):
    """Return list of Path objects for the given scope."""
    files = []
    if scope in ("kind-kcs", "all"):
        files.extend(sorted(KC_DIR.glob("kc_*.md")))
    if scope in ("isos", "all"):
        files.extend(sorted(BUILDERS_DIR.rglob("bld_*.md")))
    if scope in ("nucleus", "all"):
        for ndir in NUCLEUS_DIRS:
            if ndir.exists():
                for md in sorted(ndir.rglob("*.md")):
                    if "/compiled/" not in str(md).replace("\\", "/"):
                        files.append(md)
    return files


def check_gaps(scope="all"):
    """Report missing keywords and 8f fields."""
    files = find_files(scope)
    missing_kw = 0
    missing_8f = 0
    total = 0

    for f in files:
        text = f.read_text(encoding="utf-8")
        total += 1
        if not re.search(r"^keywords:", text, re.MULTILINE):
            missing_kw += 1
        if not re.search(r"^8f:", text, re.MULTILINE):
            missing_8f += 1

    print("Scope: %s" % scope)
    print("Total files: %d" % total)
    print("Missing keywords: %d" % missing_kw)
    print("Missing 8f: %d" % missing_8f)
    return missing_kw, missing_8f


def fix_keywords(scope, model, dry_run=False, batch_size=50):
    """Extract and inject keywords for files in scope."""
    files = find_files(scope)
    # Filter to only those missing keywords
    targets = []
    for f in files:
        text = f.read_text(encoding="utf-8")
        if not re.search(r"^keywords:", text, re.MULTILINE):
            targets.append(f)

    print("Scope: %s | Model: %s | Targets: %d" % (scope, model, len(targets)))
    if dry_run:
        print("MODE: DRY RUN")

    changed = 0
    failed = 0
    batch_num = 0

    for i, fpath in enumerate(targets):
        text = fpath.read_text(encoding="utf-8")
        _, body, fm = parse_frontmatter(text)

        keywords = extract_keywords_ollama(body, model=model)
        if not keywords:
            # Fallback: try with purpose/title fields
            fallback_text = "%s %s %s" % (
                fm.get("title", ""),
                fm.get("purpose", ""),
                fm.get("domain", "")
            )
            if len(fallback_text.strip()) > 10:
                keywords = extract_keywords_ollama(fallback_text, model=model)

        if keywords:
            ok = inject_field(fpath, "keywords", keywords, dry_run=dry_run)
            if ok:
                changed += 1
                if dry_run:
                    rel = fpath.relative_to(REPO)
                    print("  [DRY] %s -> %s" % (rel, keywords[:5]))
        else:
            failed += 1

        # Progress every batch_size files
        if (i + 1) % batch_size == 0:
            batch_num += 1
            print("  [%d/%d] %d enriched, %d failed" % (i + 1, len(targets), changed, failed))

    mode = "DRY RUN" if dry_run else "FIXED"
    print("\n%s: %d / %d enriched (%d failed)" % (mode, changed, len(targets), failed))
    return changed


PILLAR_TO_8F = {
    "P01": "F3_inject",
    "P02": "F2_become",
    "P03": "F3_inject",
    "P04": "F5_call",
    "P05": "F6_produce",
    "P06": "F1_constrain",
    "P07": "F7_govern",
    "P08": "F1_constrain",
    "P09": "F1_constrain",
    "P10": "F3_inject",
    "P11": "F7_govern",
    "P12": "F8_collaborate",
}


def fix_8f_deterministic(dry_run=False):
    """Inject 8f: field using kinds_meta.json + pillar mapping. No LLM needed."""
    km = load_kinds_meta()

    # Build kind -> 8f mapping
    kind_8f = {}
    for kind_name, meta in km.items():
        if isinstance(meta, dict):
            p8f = meta.get("primary_8f")
            if p8f:
                kind_8f[kind_name] = p8f
            else:
                llm_func = meta.get("llm_function", "")
                if llm_func in FUNC_TO_8F:
                    kind_8f[kind_name] = FUNC_TO_8F[llm_func]

    print("8f mapping: %d kinds mapped" % len(kind_8f))

    # Scan all files
    all_files = find_files("all")
    targets = []
    kind_hits = 0
    pillar_hits = 0
    for f in all_files:
        text = f.read_text(encoding="utf-8")
        if re.search(r"^8f:", text, re.MULTILINE):
            continue

        resolved = None

        # Strategy 1: kind -> 8f from kinds_meta.json
        m = re.search(r"^kind:\s*(\S+)", text, re.MULTILINE)
        if m:
            kind = m.group(1).strip().strip('"').strip("'")
            kind_norm = kind.lower().replace("-", "_").replace(" ", "_")
            if kind_norm in kind_8f:
                resolved = kind_8f[kind_norm]
                kind_hits += 1
            elif kind in kind_8f:
                resolved = kind_8f[kind]
                kind_hits += 1

        # Strategy 2: pillar -> 8f (fallback for ISOs and unmatched kinds)
        if not resolved:
            pm = re.search(r"^pillar:\s*(P\d{2})", text, re.MULTILINE)
            if pm:
                pillar = pm.group(1)
                if pillar in PILLAR_TO_8F:
                    resolved = PILLAR_TO_8F[pillar]
                    pillar_hits += 1

        if resolved:
            targets.append((f, resolved))

    print("Files missing 8f with known mapping: %d (kind: %d, pillar: %d)" % (
        len(targets), kind_hits, pillar_hits))
    if dry_run:
        print("MODE: DRY RUN")

    changed = 0
    for fpath, f8_value in targets:
        ok = inject_field(fpath, "8f", f8_value, dry_run=dry_run)
        if ok:
            changed += 1
            if dry_run:
                rel = fpath.relative_to(REPO)
                print("  [DRY] %s -> %s" % (rel, f8_value))

    mode = "DRY RUN" if dry_run else "FIXED"
    print("\n%s: %d / %d injected with 8f" % (mode, changed, len(targets)))
    return changed


def resolve_model(preferred=None):
    """Try preferred model, fall back through DEFAULT_MODELS."""
    models_to_try = [preferred] if preferred else []
    models_to_try.extend(DEFAULT_MODELS)

    for model in models_to_try:
        if not model:
            continue
        test = ollama_generate("Say OK", model=model, timeout=60)
        if test:
            print("Model resolved: %s" % model)
            return model

    print("[FAIL] No Ollama model available")
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Seed-word enrichment via Ollama")
    parser.add_argument("--check", action="store_true", help="Report gaps")
    parser.add_argument("--fix", action="store_true", help="Extract + inject keywords")
    parser.add_argument("--fix-8f", action="store_true", help="Deterministic 8f injection")
    parser.add_argument("--dry-run", action="store_true", help="Preview only")
    parser.add_argument("--scope", default="all",
                        choices=["kind-kcs", "isos", "nucleus", "all"],
                        help="Which files to process")
    parser.add_argument("--model", default=None, help="Override Ollama model")
    parser.add_argument("--batch-size", type=int, default=50, help="Progress report interval")
    args = parser.parse_args()

    if not any([args.check, args.fix, args.fix_8f]):
        parser.print_help()
        sys.exit(1)

    if args.check:
        check_gaps(args.scope)
        sys.exit(0)

    if args.fix_8f:
        fix_8f_deterministic(dry_run=args.dry_run)
        sys.exit(0)

    if args.fix:
        model = resolve_model(args.model)
        fix_keywords(args.scope, model, dry_run=args.dry_run, batch_size=args.batch_size)


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main

        def _main_wrapper(argv):
            sys.argv = [sys.argv[0]] + argv
            main()
            return 0

        sys.exit(wrap_main(_main_wrapper, sys.argv[1:], label="cex_seed_enrich"))
    except ImportError:
        main()
