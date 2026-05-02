# CEX Quickstart (5 minutes)

## Prerequisites

- Python 3.10+
- Git
- One of: Claude Code CLI, Gemini CLI, or Ollama (for local)

## 1. Clone and install

```bash
git clone https://github.com/GatoaoCubo/cex.git
cd cex
pip install -r requirements.txt
```

## 2. Set up your API key

```bash
cp .env.example .env
# Edit .env and add at least one API key:
# ANTHROPIC_API_KEY=sk-ant-...    (for Claude)
# or install Ollama for free local models
```

## 3. Bootstrap your brand

```bash
python _tools/cex_bootstrap.py
```

Answer ~6 questions: company name, domain, product, audience, tone, archetype.
This generates your brand config and propagates it to all nuclei.

**Alternative**: In any Claude session with CEX loaded, just type `/init`.

## 4. Verify system health

```bash
python _tools/cex_doctor.py          # Builder integrity
python _tools/cex_hooks.py validate-all  # Frontmatter validation
python _tools/cex_flywheel_audit.py audit  # Full system audit
```

Expected: 0 FAIL on doctor, 0 Errors on hooks, 100% WIRED on audit.

## 5. Build your first artifact

```bash
# Dry run (no LLM cost, shows pipeline)
python _tools/cex_8f_runner.py "create knowledge card about our product" \
  --kind knowledge_card --dry-run --verbose

# Real build (requires API key or Ollama)
python _tools/cex_8f_runner.py "create knowledge card about our product" \
  --kind knowledge_card --execute
```

## Try the Podcast (5 minutes)

The repo ships a self-contained narrated walkthrough of CEXAI: ten
canonical episodes with Obsidian-synchronized visuals, runnable on
Windows, macOS, and Linux from a fresh clone.

```bash
# 1. Install the two Python dependencies
pip install edge-tts pyyaml

# 2. Open Obsidian, point it at this repo as a vault, then install the
#    "Advanced URI" community plugin (one-time, from the plugin browser)

# 3. Validate dependencies (auto-fixes anything safe to fix)
python _tools/cex_podcast_setup.py --fix
```

Then in any Claude Code session loaded against this repo:

```
/podcast play ep01 --tour
```

You hear narration while Obsidian deep-links to script sections,
companion knowledge cards, and storyboard frames -- all driven by
`_courses/video_series/manifests/manifest_ep01.yaml`.

Preview the tour without firing audio or Obsidian:

```bash
python _tools/cex_say_show.py \
    --manifest-file _courses/video_series/manifests/manifest_ep01.yaml \
    --silent --dry-run-tour
```

See [`examples/07_podcast_walkthrough/README.md`](examples/07_podcast_walkthrough/README.md)
for prerequisites, troubleshooting, and voice customization.

## 6. Compile and export

```bash
# Compile all .md to .yaml
python _tools/cex_compile.py --all

# Export to CLAUDE.md format
python _tools/cex_compile.py --target claude-md --output CLAUDE_GENERATED.md
```

## First-week ritual

Open the repo each morning and refresh from upstream:

```bash
# 1. Pull the latest stable from public
git pull origin main

# 2. Re-validate after the pull
python _tools/cex_doctor.py
python _tools/cex_hooks.py validate-all
python _tools/cex_flywheel_audit.py audit
```

If any check fails, see `_docs/UPGRADING.md` for conflict handling (most common: `brand_config.yaml` keeps yours, `compiled/*.yaml` rebuilds automatically).

For production stability, pin to a tag instead of tracking `main`:

```bash
git fetch --tags
git checkout v1.5.0
```

## What next?

| Goal | Command |
|------|---------|
| Build multiple artifacts at once | `python _tools/cex_mission.py "launch product X"` |
| Check model versions | `python _tools/cex_model_updater.py --check` |
| Autonomous improvement | `python _tools/cex_auto.py cycle --max 5` |
| Launch multi-nucleus grid | `bash _spawn/dispatch.sh grid MISSION_NAME` |
| Full system diagnostic | `python _tools/cex_system_test.py --quick` |
| Stay updated cleanly | See `_docs/UPGRADING.md` |

## Folder map

```
You edit:        .cex/config/nucleus_models.yaml  (which LLM per nucleus)
                 .cex/brand/brand_config.yaml      (your brand identity)
                 .env                               (API keys)

CEX manages:     archetypes/builders/   (300+ builder factories)
                 P01-P12_*/            (12 knowledge pillars)
                 N01-N07_*/            (7 operational nuclei)
                 _tools/               (197 CLI tools)
```
