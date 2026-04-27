#!/usr/bin/env python3
"""Heuristic keyword extraction -- zero LLM, instant.

Extracts domain keywords from artifact frontmatter + body using:
1. Frontmatter fields: title, purpose, domain, tags
2. Body text: backtick terms, capitalized phrases, frequent bigrams
3. TF-IDF-like term frequency filtering

Usage:
    python _tools/cex_seed_heuristic.py --check --scope all
    python _tools/cex_seed_heuristic.py --fix --scope nucleus
    python _tools/cex_seed_heuristic.py --fix --scope isos
    python _tools/cex_seed_heuristic.py --fix --scope all --dry-run
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

NUCLEUS_DIRS = [REPO / d for d in [
    "N01_intelligence", "N02_marketing", "N03_engineering",
    "N04_knowledge", "N05_operations", "N06_commercial", "N07_admin"
]]
KC_DIR = REPO / "N00_genesis" / "P01_knowledge" / "library" / "kind"
BUILDERS_DIR = REPO / "archetypes" / "builders"

STOP_WORDS = frozenset([
    "the", "and", "for", "that", "this", "with", "from", "have", "will",
    "been", "are", "was", "were", "not", "but", "can", "all", "each",
    "its", "also", "into", "when", "how", "what", "which", "more", "than",
    "only", "other", "some", "such", "very", "most", "just", "where",
    "about", "should", "could", "would", "does", "then", "they", "them",
    "their", "these", "those", "here", "there", "after", "before", "over",
    "under", "between", "through", "during", "above", "below", "being",
    "while", "both", "same", "different", "because", "since", "until",
    "against", "further", "once", "again", "still", "already", "always",
    "never", "often", "usually", "every", "many", "much", "several",
    "must", "shall", "may", "might", "need", "used", "using", "make",
    "like", "well", "even", "back", "first", "last", "next", "take",
    "give", "good", "best", "new", "old", "high", "low", "long", "short",
    "system", "data", "file", "code", "type", "example", "section",
    "value", "field", "name", "path", "list", "table", "none", "true",
    "false", "null", "note", "required", "optional", "default", "string",
    "number", "boolean", "array", "object", "property", "artifact",
    "related", "score", "pillar", "kind", "nucleus", "domain",
])


def find_files(scope):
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


def parse_frontmatter(text):
    m = re.match(r"^(---\n.*?\n---)\n?(.*)", text, re.DOTALL)
    if not m:
        return {}, text
    fm_text = m.group(1)
    body = m.group(2)
    fm = {}
    for line in fm_text.split("\n"):
        if ":" in line and not line.startswith(" ") and not line.startswith("-") and line != "---":
            key, _, val = line.partition(":")
            fm[key.strip()] = val.strip().strip('"').strip("'")
    return fm, body


def extract_keywords_heuristic(fm, body):
    """Extract keywords using heuristic methods. No LLM needed."""
    keywords = []
    seen = set()

    def add(term):
        t = term.strip().lower()
        if t and t not in seen and len(t) > 3 and t not in STOP_WORDS:
            seen.add(t)
            keywords.append(t)

    # 1. Frontmatter high-value fields
    for field in ["purpose", "domain", "title", "tldr"]:
        val = fm.get(field, "")
        if val:
            # Extract multi-word phrases from purpose/tldr
            phrases = re.findall(r"[a-zA-Z][a-zA-Z_ -]+[a-zA-Z]", val)
            for p in phrases:
                p = p.strip()
                if len(p) > 5 and " " in p and len(p.split()) <= 4:
                    add(p)

    # 2. Tags from frontmatter
    tags_str = fm.get("tags", "")
    if tags_str:
        tags = re.findall(r"[a-zA-Z][a-zA-Z0-9_-]+", tags_str)
        for t in tags:
            add(t)

    # 3. Backtick terms from body (code/technical terms)
    backtick_terms = re.findall(r"`([^`]+)`", body[:3000])
    for bt in backtick_terms[:10]:
        bt = bt.strip()
        if 3 < len(bt) < 50 and not bt.startswith("/") and not bt.startswith("$"):
            add(bt)

    # 4. Capitalized phrases (proper nouns / technical names)
    cap_phrases = re.findall(r"[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+", body[:3000])
    for cp in cap_phrases[:5]:
        if len(cp) < 40:
            add(cp)

    # 5. Frequent technical terms from body
    body_lower = body[:3000].lower()
    words = re.findall(r"[a-z][a-z_-]{3,}", body_lower)
    word_freq = Counter(w for w in words if w not in STOP_WORDS and len(w) > 4)

    # Bigrams
    bigrams = []
    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i + 1]
        if w1 not in STOP_WORDS and w2 not in STOP_WORDS and len(w1) > 3 and len(w2) > 3:
            bigrams.append("%s %s" % (w1, w2))
    bigram_freq = Counter(bigrams)

    # Add top frequent terms
    for term, count in bigram_freq.most_common(5):
        if count >= 2:
            add(term)
    for term, count in word_freq.most_common(10):
        if count >= 2:
            add(term)

    # 6. Kind name as keyword (from filename or frontmatter)
    kind_val = fm.get("kind", "")
    if kind_val and kind_val not in ("knowledge_card", "builder_default"):
        add(kind_val.replace("_", " "))

    return keywords[:10]


def inject_field(filepath, field_name, field_value, dry_run=False):
    text = filepath.read_text(encoding="utf-8")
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

    insert_idx = fm_end
    for i in range(1, fm_end):
        if lines[i].startswith("related:") or lines[i].startswith("density_score:"):
            insert_idx = i
            break

    if isinstance(field_value, list):
        formatted = "%s: [%s]" % (field_name, ", ".join(field_value))
    else:
        formatted = '%s: "%s"' % (field_name, str(field_value).replace('"', "'"))

    lines.insert(insert_idx, formatted)
    if not dry_run:
        filepath.write_text("\n".join(lines), encoding="utf-8")
    return True


def check_gaps(scope):
    files = find_files(scope)
    missing = sum(1 for f in files if not re.search(r"^keywords:", f.read_text(encoding="utf-8"), re.MULTILINE))
    print("Scope: %s | Total: %d | Missing keywords: %d" % (scope, len(files), missing))
    return missing


def fix_keywords(scope, dry_run=False):
    files = find_files(scope)
    targets = []
    for f in files:
        text = f.read_text(encoding="utf-8")
        if not re.search(r"^keywords:", text, re.MULTILINE):
            targets.append(f)

    print("Scope: %s | Targets: %d" % (scope, len(targets)))
    if dry_run:
        print("MODE: DRY RUN")

    changed = 0
    skipped = 0
    for i, fpath in enumerate(targets):
        text = fpath.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(text)
        keywords = extract_keywords_heuristic(fm, body)

        if keywords and len(keywords) >= 2:
            ok = inject_field(fpath, "keywords", keywords, dry_run=dry_run)
            if ok:
                changed += 1
                if dry_run and changed <= 10:
                    rel = fpath.relative_to(REPO)
                    print("  [DRY] %s -> %s" % (rel, keywords[:5]))
        else:
            skipped += 1

        if (i + 1) % 500 == 0:
            print("  [%d/%d] %d enriched, %d skipped" % (i + 1, len(targets), changed, skipped))

    mode = "DRY RUN" if dry_run else "FIXED"
    print("\n%s: %d / %d enriched (%d skipped -- insufficient terms)" % (mode, changed, len(targets), skipped))
    return changed


def main():
    parser = argparse.ArgumentParser(description="Heuristic keyword extraction (zero LLM)")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--fix", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--scope", default="all", choices=["kind-kcs", "isos", "nucleus", "all"])
    args = parser.parse_args()

    if not any([args.check, args.fix]):
        parser.print_help()
        sys.exit(1)

    if args.check:
        check_gaps(args.scope)
    elif args.fix:
        fix_keywords(args.scope, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
