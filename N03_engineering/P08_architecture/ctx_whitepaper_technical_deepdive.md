---
id: ctx_whitepaper_technical_deepdive
kind: context_doc
pillar: P08
title: "Whitepaper Annex C: Technical Architecture Deep-Dive"
version: 1.0.0
quality: null
created: 2026-04-29
updated: 2026-04-29
author: n03_engineering
domain: cex_architecture
tags: [whitepaper, annex, architecture, mermaid, transcripts, 8f, mode-b]
tldr: "Show-me-the-code annex for the CEXAI whitepaper. 6 Mermaid diagrams, 3 real CLI transcripts, 4 code references with file:line, 4 integration examples. Every claim provable."
related:
  - spec_cex_architecture_review
  - p01_kc_8f_pipeline_implementation
  - p01_kc_dispatch_modes
  - p01_faq_cex_common_questions
  - rule_n03_builder
  - p05_cg_cex
---

# Annex C: Technical Architecture Deep-Dive

> **Companion to `docs/WHITEPAPER.md`.** Every architectural claim in the
> whitepaper is made provable here through diagrams, real CLI sessions, and
> file:line code references. The Inventive Pride lens demands: no hand-waving.

---

## C.1 Architecture Diagrams

### C.1.1 The 8F Pipeline (F1 to F8 + sub-steps)

```mermaid
flowchart LR
    I([intent]) --> F1[F1 CONSTRAIN<br/>kind+pillar+schema] --> F2[F2 BECOME<br/>12 builder ISOs] --> F3[F3 INJECT<br/>KC+memory+brand]
    F3 -.opt.-> F3b[F3b PERSIST] & F3c[F3c GROUND]
    F3 --> F4[F4 REASON<br/>plan] --> F5[F5 CALL<br/>tools] --> F6[F6 PRODUCE]
    F6 --> F7[F7 GOVERN<br/>H01-H06 + score]
    F7 -.fail<8.0.-> F6
    F7 -.opt-in.-> F7c[F7c COUNCIL<br/>cross-provider]
    F7 --> F8[F8 COLLABORATE<br/>save+commit+signal] --> ART([artifact])
```

**Source:** `_tools/cex_8f_runner.py:412` `f1_constrain()`, `:484` `f2_become()`;
`_tools/cex_score.py:37` `score_structural()` for the F7 gate. Stateful pipeline
-- each function produces state the next consumes.

### C.1.2 Mode A vs Mode B Decomposition

```mermaid
flowchart TB
    R{cex_router_v2<br/>get_mode}
    R -->|opus/sonnet/haiku| MA[Mode A -- monolithic<br/>F1->F2->F3->F4->F5->F6->F7->F8]
    R -->|flash/gpt| MB
    subgraph MB[Mode B -- decomposed]
        S1[Stage 1 THINK<br/>Opus ~2K tok F1-F4] --> PP[(prompt_package)]
        PP --> S2[Stage 2 GENERATE<br/>cheap model ~3K tok F6]
        S2 --> S3[Stage 3 VALIDATE<br/>tools 0 tok F7-F8]
    end
    MA --> ART([artifact])
    S3 --> ART
```

**Source:** `_tools/cex_router_v2.py:340` `get_mode(model_name)` reads tiers
from `.cex/config/nucleus_models.yaml`, returns `"A"` or `"B"`. Verified live
in C.2.2.

### C.1.3 Grid Dispatch (N07 to N01-N06, Up to 6 Parallel)

```mermaid
flowchart TB
    U([goal]) --> N07{N07 Orchestrator<br/>Sloth}
    N07 -->|GDP| DM[(decision_manifest)]
    N07 -->|writes| HF[(handoffs/<br/>nXX_task.md)]
    HF -->|dispatch.sh grid| SP[spawn_grid.ps1<br/>session-aware PIDs]
    SP --> N01[N01 Envy] & N02[N02 Lust] & N03[N03 Pride]
    SP --> N04[N04 Gluttony] & N05[N05 Wrath] & N06[N06 Greed]
    N01 & N02 & N03 & N04 & N05 & N06 -.signals.-> SIG[(signals/)]
    SIG --> N07c[N07 consolidates]
```

**Source:** `_spawn/dispatch.sh` + `boot/n0X.ps1`. PID file
`.cex/runtime/pids/spawn_pids.txt` records `{wrapper} {nucleus} {cli}
{session_id} {timestamp} {workers}` -- session ID lets multiple N07s coexist.

### C.1.4 12-Pillar Fractal (Genesis to Builder)

```mermaid
flowchart LR
    N00[N00 Genesis<br/>P01-P12 archetype] -.mirrored.-> N01_T[N01 has P01-P12]
    N00 -.mirrored.-> N03_T[N03 has P01-P12]
    N00 -.mirrored.-> N07_T[N07 has P01-P12]
    N03_T -.each builder.-> ISO[12 ISO files<br/>one per pillar]
```

Every nucleus directory contains `P01_*` through `P12_*`. Each of the 301
builders at `archetypes/builders/{kind}-builder/` ships 12 ISOs. Same shape at
every level.

### C.1.5 Builder Composition (12 ISOs to One Artifact)

```mermaid
flowchart LR
    KIND([Target kind]) --> BLD[archetypes/builders/<br/>kind-builder/]
    BLD --> ISOs[12 ISOs<br/>bld_knowledge P01<br/>bld_model P02 BECOME<br/>bld_schema P06 CONSTRAIN<br/>bld_eval P07 GOVERN<br/>...8 more, one per pillar]
    ISOs --> F2[F2 BECOME loads all 12] --> F6[F6 PRODUCE] --> ART([Artifact])
```

`python _tools/cex_doctor.py` reports `Builders: 301 / Total files: 3612
(expected 3612)`. 301 kinds x 12 ISOs. All 301 PASS.

### C.1.6 prompt_package Lifecycle (Stage 1 to Stage 3)

```mermaid
sequenceDiagram
    participant U as User
    participant N07 as N07 Opus
    participant FS as Filesystem
    participant N03 as N03 Haiku
    participant T as Tools 0 tok
    U->>N07: intent
    N07->>N07: F1-F4 (~2K tok, Stage 1)
    N07->>FS: write prompt_package
    FS->>N03: dispatch --prompt-package
    N03->>N03: F6 only (~3K tok, Stage 2)
    N03->>FS: draft artifact
    FS->>T: doctor + compile + signal
    T->>T: F7-F8 (0 tok, Stage 3)
    T-->>U: validated artifact
```

**Source:** `N00_genesis/P03_prompt/tpl_prompt_package.md`. Mode B path:
`cex_8f_runner.py "intent" --mode B --model haiku` writes the package; a cheap
model executes it.

---

## C.2 Real CLI Session Transcripts

### C.2.1 Quality Validation (`cex_doctor.py`)

```text
$ python _tools/cex_doctor.py
[...301 builder rows, 7 gate columns each...]
TOTAL                               301 ok    0 ~~    0 XX
========================================================================
Builders: 301 | Total files: 3612 (expected 3612) | Avg density: 0.89
Oversized: 0 | No frontmatter: 0 | Result: 301 PASS | 0 WARN | 0 FAIL
KC Library: 3 sources, 32 domains, 96/98 kinds covered
```

The doctor checks 7 columns per builder (frontmatter, ISO count, naming, size,
density, schema match, wikilinks). 301 / 0 / 0 = every builder passes
structural validation without a single LLM call. Avg density 0.89 > 0.85 floor.

### C.2.2 Routing Decision (`cex_router_v2.py`)

```text
$ python _tools/cex_router_v2.py --kind knowledge_card --signature production_kc
kind: knowledge_card | kind_rule: requires_external_context | preflight: True
backend: opus | fallback: ollama/qwen3:14b + human_review
reason: kind=knowledge_card needs external context; N07 pre-flight gathers
        it, then opus handles generation

$ python _tools/cex_router_v2.py --kind agent --signature unknown
kind: agent | kind_rule: none | preflight: False
backend: claude-haiku-4-5 | fallback: ollama/qwen3:14b
reason: default paid tier; Haiku 9/9 Mode A per STRESS_TEST_DECOMPOSE
```

Mode auto-detection (verified live via `get_mode`):

```text
opus  -> mode=A tier=full_8f
haiku -> mode=A tier=full_8f
flash -> mode=B tier=f6_generation
```

Routing reads `.cex/kinds_meta.json` for per-kind rules and
`.cex/config/nucleus_models.yaml` for tiers. Zero LLM tokens.

### C.2.3 8F Pipeline Dry-Run (`cex_8f_runner.py`)

```text
$ python _tools/cex_8f_runner.py "create knowledge card about React hooks" --dry-run
  CEX 8F Runner | knowledge_card | P01 | DRY-RUN
  Constrain: max=5120b, fm=13 fields
  Knowledge: builder-KC, 1 KCs, examples, memory, retriever
  Verdict:  FAIL (2/6 gates, 3 retries)
    ! H06: Body 46900 bytes > max 5120 bytes
  Timing: F1=10.5ms | F2=38.5ms | F3=1358.8ms | F4=3.8ms |
          F5=4400.1ms | F6=17.4ms | F7=4.2ms | F8=0.3ms | total=5841ms
```

Every function emits timing + gate verdicts. F3 INJECT (1.36s) and F5 CALL
(4.40s) dominate -- filesystem retrieval, free. The H06 violation is the gate
doing its job: `knowledge_card` enforces a 5120-byte cap.

---

## C.3 Code Architecture Snippets

### C.3.1 F1 CONSTRAIN: Schema Resolution

`_tools/cex_8f_runner.py:412-480` -- `Pipeline.f1_constrain()`:

```python
def f1_constrain(self) -> None:
    """Load _schema.yaml + bld_schema + bld_config -> state.constraints."""
    kind_schema = load_kind_schema(kind, pillar)
    constraints = dict(kind_schema.get("constraints", {}))
    constraints["naming"] = kind_schema.get("naming", "")
    schema_text = load_iso(bdir, "bld_schema", self.kind_slug)
    m = re.search(r"Regex:\s*`([^`]+)`", body)
    if m: constraints["id_pattern"] = m.group(1)
    m = re.search(r"max\s+(\d+)\s*bytes", body, re.IGNORECASE)
    if m and "max_bytes" not in constraints:
        constraints["max_bytes"] = int(m.group(1))
```

F1 is deterministic: load schema + bld_schema + bld_config, extract id regex
and byte cap, store in `state.constraints` for F7 to enforce. No LLM.

### C.3.2 Mode B Auto-Detection

`_tools/cex_router_v2.py:340-362` -- `get_mode(model_name)`:

```python
def get_mode(model_name: str) -> str:
    """Return 8F mode for a model: 'A' (full_8f) or 'B' (decomposed).

    Reads tiers from nucleus_models.yaml. If the model appears in a tier's
    model list, returns that tier's mode. Falls back to 'A' if not found.
    """
    cfg_path = ROOT / ".cex" / "config" / "nucleus_models.yaml"
    cfg = yaml.safe_load(open(cfg_path, encoding="utf-8"))
    for tier_name, tier_def in cfg.get("tiers", {}).items():
        for m in tier_def.get("models", []):
            if m in model_name or model_name in m:
                return tier_def.get("mode", "A") or "A"
    return "A"
```

**What this shows.** Mode is a property of the model tier, not the task. Adding
a new model = adding a YAML entry; no code changes.

### C.3.3 Structural Score: Quality Without Inference

`_tools/cex_score.py:37-100` -- `score_structural(path)`:

```python
def score_structural(path: str) -> tuple[float, list[str]]:
    """Count-based structural scoring. Returns (score 0-10 raw, notes)."""
    fm_match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if not fm_match: return (0.0, ["NO_FRONTMATTER"])
    required = ['id:', 'kind:', 'pillar:', 'quality:']
    for field in required:
        if field in fm: score += 0.3
    if size >= 1000: score += 0.3
    if size >= 2000: score += 0.4
    # Headings, tables, lists, wikilinks weighted accordingly...
```

Layer 1 of the 3-layer scoring system runs in pure Python on bytes. The LLM
judge (Layer 3) only fires when Layers 1+2 sum to >= 8.5 -- opt-in.

### C.3.4 Prompt Package Bridge

`N00_genesis/P03_prompt/tpl_prompt_package.md` (excerpt):

```yaml
---
package_type: f6_prompt_package
task_id: {{TASK_ID}}
target_kind: {{KIND}}
target_pillar: {{PILLAR}}
target_nucleus: {{NUCLEUS}}
target_path: {{OUTPUT_PATH}}
builder_isos_loaded: {{COUNT}}
context_sources: {{COUNT}}
density_target: 0.85
max_bytes: {{MAX_BYTES}}
---
```

**What this shows.** The package is a portable, runtime-agnostic Markdown file
containing builder identity, assembled context, and a fill template. Any model
that can read Markdown can execute Stage 2 -- no SDK lock-in, no provider
coupling.

---

## C.4 Integration Examples

### C.4.1 Add a New Kind (5 commands)

```bash
python _tools/cex_kind_register.py --kind my_new_kind --pillar P01 \
    --description "Domain-specific artifact"
python _tools/cex_materialize.py --kind my_new_kind  # scaffold 12 ISOs
# Edit the 12 ISOs under archetypes/builders/my-new-kind-builder/
python _tools/cex_doctor.py                          # validate
python _tools/cex_8f_runner.py "create my_new_kind for X" --execute
```

### C.4.2 Run a Composable Crew (3 commands)

```bash
python _tools/cex_crew.py list                  # 26 crews available
python _tools/cex_crew.py show artifact_factory # inspect roles + topology
python _tools/cex_crew.py run artifact_factory \
    --charter N03_engineering/crews/team_charter_demo.md --execute
```

`list` output: `[26] composable crews discovered: artifact_factory
[sequential, 4 roles], cex_full_grid [hierarchical, 7 roles],
cross_provider_council [consensus, 4 roles], ...`

### C.4.3 Dispatch a Grid (handoff + dispatch)

```bash
$EDITOR .cex/runtime/decisions/decision_manifest.yaml  # GDP gate
# write .cex/runtime/handoffs/n0X_task.md (one per nucleus)
bash _spawn/dispatch.sh grid MY_MISSION                # up to 6 parallel
bash _spawn/dispatch.sh status                         # monitor
bash _spawn/dispatch.sh stop                           # stop my session only
```

### C.4.4 Self-Improvement Loop (cex_evolve)

```bash
python _tools/cex_evolve.py sweep                      # heuristic, 0 tokens
python _tools/cex_evolve.py auto path/to/artifact.md   # heuristic + agent-if-low
python _tools/cex_evolve.py agent path/to/artifact.md --budget 50000 --target 9.0
```

`auto` runs heuristic first, escalates to the LLM agent only if score < 8.5.
LLM stays engaged for hard problems; deterministic tools handle routine ones.

---

## C.5 Quality Gates and Anti-Sycophancy

| Gate | Source | Cost |
|------|--------|------|
| H01-H06 universal | `cex_doctor.py` + `cex_score.py:37` | 0 tok |
| H04 quality is null | `cex_hooks.py` pre-commit | 0 tok |
| Cross-provider council | `cex_crew.py run cross_provider_council` (4 judges) | N x rubric (opt-in) |

H04 is a hard invariant. Quality is assigned only by `cex_score.py --apply` run
by a different nucleus than the producer. The council crew blocks publication
when `divergence_score > 0.3` and surfaces dissent rationales.

---

## C.6 Related Artifacts

| Artifact | Relationship |
|----------|--------------|
| [[spec_cex_architecture_review]] | upstream |
| [[p01_kc_8f_pipeline_implementation]] | upstream |
| [[p01_kc_dispatch_modes]] | upstream |
| [[rule_n03_builder]] | related |
