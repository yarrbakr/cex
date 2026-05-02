# Static screenshot plan (launch comms)

7 screenshots that pair with the 60-second hero GIF. Each is one-shot,
quick to capture, and routed to a specific launch channel.

Capture conventions (apply to all):

- 80x24 terminal, PowerShell or bash, plain `$ ` prompt.
- Dark theme. Paste-buffer disabled (no flicker).
- No usernames, machine names, or absolute paths visible.
- Save as PNG under `docs/assets/screenshots/`.

| # | File | What it shows | Setup | Launch channel |
|---|------|---------------|-------|----------------|
| 1 | `01_readme_hero.png` | README hero block: title + GIF + 60s tagline | Browser at github.com/GatoaoCubo/cex top of README, scrolled so hero is centered | Twitter pin / LinkedIn cover |
| 2 | `02_cex_doctor_pass.png` | `cex_doctor.py` ending with `301 PASS / 0 FAIL` | Run `python _tools/cex_doctor.py \| tail -10`. Crop to the summary block. | HN top comment ("repo is green") |
| 3 | `03_worktree_isolation.png` | `git worktree list` showing per-cell worktrees mid-grid | Run `bash _spawn/dispatch.sh grid SUBSTRATE_TEST -w`, then `git worktree list` while cells are alive. | DEV.to "How CEX avoids grid races" |
| 4 | `04_generated_artifact.png` | A finished agent_card opened in the editor with frontmatter visible | Open `N03_engineering/P08_architecture/agent_card_n03.md`. Show top 35 lines. | Twitter thread image 2 ("typed knowledge assets") |
| 5 | `05_dispatch_status_complete.png` | `dispatch.sh status` after a 6-cell grid all reach COMPLETE | Run `bash _spawn/dispatch.sh status` after the grid finishes. Crop to the table. | LinkedIn launch post / DEV.to lead image |
| 6 | `06_comparison_table.png` | `docs/comparison.md` table: CEXAI vs LangChain vs CrewAI vs DSPy | Render `docs/comparison.md` on GitHub, screenshot the comparison table. | HN submission preview / Reddit r/LocalLLaMA |
| 7 | `07_8f_pipeline_trace.png` | An 8F trace block (F1..F8 with scores) in terminal | Run `python _tools/cex_8f_runner.py "agent for nights" --dry-run --mode A`. Crop to the `=== 8F PIPELINE ===` block. | Twitter thread image 3 ("the loop") |

## Crop ratios

- Twitter: 1200x675 (16:9) -- screenshots 1, 4, 7
- LinkedIn: 1200x627 -- screenshots 1, 5
- HN / DEV.to inline: keep native (do not upscale; HN compresses anyway)

## Order of capture (recommended)

Run once in order; everything chains off a single grid:

1. Capture #2 first (doctor) -- proves baseline before any dispatch.
2. Dispatch the grid with `-w`, then capture #3 (worktree list) and
   #5 (status COMPLETE) without touching the terminal in between.
3. Capture #7 (8F trace) from a separate dry-run -- it does not need
   a real grid.
4. Capture #4 (artifact) and #6 (comparison) at any time.
5. Capture #1 (README hero) **last**, after the GIF is committed and
   the README has been pushed.

## Anti-patterns

- Do **not** include a Claude Code banner / agent header. Strip with
  `clear` before the screenshot.
- Do **not** use accent colors that disappear on dark mode in the
  README preview. Stick to default ANSI.
- Do **not** capture during an active `cex_evolve` run -- progress
  bars produce noisy frames.
