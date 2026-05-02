# Example 07 -- Podcast Walkthrough

End-to-end OSS walkthrough for the `/podcast` skill. A fresh `git clone`
plus three commands gets you to `/podcast play ep01 --tour` -- a fully
narrated, Obsidian-synchronized episode running on Windows, macOS, or
Linux.

The skill ships ten canonical episodes (CEXAI fundamentals: 8F, pillars,
kinds, nuclei, CLI, git intelligence, exchange, multi-runtime, building
your Jarvis) plus their tour manifests under `_courses/video_series/`.
Every episode has a paired companion knowledge card and storyboard so
the visuals follow the script line by line.

---

## 1. Prerequisites

Before the three commands below, make sure you have:

| Requirement | Why | How to install |
|-------------|-----|----------------|
| Python 3.11+ | runs `cex_say_show.py` and the setup validator | https://python.org |
| Obsidian | renders the synchronized markdown view | https://obsidian.md |
| Advanced URI plugin (Obsidian) | enables `obsidian://advanced-uri?heading=` deep-links | Obsidian -> Settings -> Community plugins -> Browse -> "Advanced URI" |
| `edge-tts` (pip) | offline Microsoft Edge TTS voices | covered by step 1 below |
| `pyyaml` (pip) | parses tour manifests + podcast config | covered by step 1 below |

The host also needs an audio output device. On Linux, install one of
`mpv`, `ffplay`, or `sox` so `cex_say_show.py` can play MP3 output.

---

## 2. The 3-command walkthrough

```bash
# (a) Install the two Python dependencies
pip install edge-tts pyyaml

# (b) Open Obsidian, point it at this repo as a vault, install
#     "Advanced URI" from the community plugin browser (one-time)

# (c) Validate everything end-to-end
python _tools/cex_podcast_setup.py --fix
```

After step (c) prints `Summary: 11 OK, 0 WARN, 0 FAIL`, drop into Claude
Code (or any CEXAI-aware runtime) and run:

```
/podcast play ep01 --tour
```

You will hear "Question 1: The Problem" narrate while Obsidian jumps to
the matching script section, then to the companion KC, then to the
storyboard hook -- driven by `_courses/video_series/manifests/manifest_ep01.yaml`.

To preview the tour without launching Obsidian or burning TTS quota:

```bash
python _tools/cex_say_show.py \
    --manifest-file _courses/video_series/manifests/manifest_ep01.yaml \
    --silent --dry-run-tour
```

---

## 3. Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `[FAIL] edge_tts_import` | `edge-tts` not installed | `pip install edge-tts` (or rerun `cex_podcast_setup.py --fix`) |
| `[WARN] obsidian_executable -- Obsidian not found` | Obsidian missing from PATH and standard install locations | install Obsidian; on Linux verify it lives under `/usr/bin`, `/snap/bin`, or `flatpak run md.obsidian.Obsidian` |
| `[WARN] advanced_uri_plugin -- not in community-plugins.json` | Advanced URI plugin not enabled in this vault | open Obsidian -> Settings -> Community plugins -> install + enable "Advanced URI" |
| Tour fires no nav, only audio | `obsidian://` URIs blocked by browser handler | open Obsidian once manually so the OS registers the protocol handler, then retry |
| `[FAIL] ps_mediaplayer` (Windows) | PowerShell missing or System.Windows.Media.MediaPlayer broken | install Windows PowerShell 5.1+ |
| Episode plays but Obsidian opens the wrong vault | multiple vaults registered, name auto-detect picked the wrong one | set `CEX_VAULT_NAME` env var or override with `--vault-name <name>` |
| `[FAIL] vault_name -- no .obsidian/ found` | running from outside an Obsidian vault | open this repo as a vault in Obsidian once, then re-run setup |

The setup tool is idempotent: rerun `python _tools/cex_podcast_setup.py
--fix` any time something breaks. It will install missing pip packages
and create the output directory if needed.

---

## 4. Customizing voices

`cex_say_show.py` resolves voice in a strict priority order, so any
layer beats the layer above it:

```
--voice <id> (CLI flag)
    > CEX_PODCAST_VOICE (env var)
    > .cex/config/podcast_config.yaml (voices.default)
    > en-US-GuyNeural (built-in fallback)
```

### Browse all voices

```bash
python -c "import asyncio, edge_tts; \
print('\n'.join(v['ShortName'] for v in asyncio.run(edge_tts.list_voices())))"
```

### CLI flag override (one-shot)

```bash
python _tools/cex_say_show.py --voice en-US-AriaNeural \
    "Welcome to CEXAI"
```

### Env override (per-shell)

```bash
# Windows PowerShell
$env:CEX_PODCAST_VOICE = "en-GB-RyanNeural"

# bash / zsh
export CEX_PODCAST_VOICE=en-GB-RyanNeural
```

### Config override (persistent, repo-wide)

Edit `.cex/config/podcast_config.yaml`:

```yaml
voices:
  default: en-US-AvaNeural
  guest: en-US-EmmaNeural
  host: en-US-GuyNeural
```

The two-voice Lex Fridman format honors `voices.host` and `voices.guest`
during interview-style episodes.

---

## See also

- `.claude/commands/podcast.md` -- the slash-command spec with full subcommand reference
- `.claude/skills/podcast.md` -- the skill contract every runtime loads
- `_tools/cex_say_show.md` -- the runtime helper companion doc
- `_courses/video_series/manifests/_schema.yaml` -- tour manifest schema (script + anchors + companions)
- `_courses/video_series/companion_kc/kc_universal_llm_techniques.md` -- shared knowledge card cross-referenced by every episode
- `_docs/UPGRADING.md` -- pull-model update guide; covers conflict handling on user-customized config files
