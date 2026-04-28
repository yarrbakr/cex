---
id: p12_pt_ci_cd_artifact_validation
kind: pipeline_template
pillar: P12
nucleus: N03
title: Pipeline Template - CI/CD Artifact Validation
version: 1.0
quality: null
tags: [ci-cd, validation, quality-gate, automation]
---

## Overview

This pipeline validates all CEX artifacts during CI/CD. It enforces code quality, structural compliance, and compilation gates. Pipeline succeeds only if all 5 validation steps pass.

## Environment Variables

```bash
ARTIFACT_ROOT=.               # Root directory to scan
QUALITY_FLOOR=8.0            # Minimum quality score to pass
TIMEOUT_SANITIZE=300         # 5 minutes
TIMEOUT_DOCTOR=600           # 10 minutes
TIMEOUT_SCORE=900            # 15 minutes
TIMEOUT_COMPILE=600          # 10 minutes
TIMEOUT_REPORT=300           # 5 minutes
PARALLEL_JOBS=4              # Parallel test workers
```

## Pipeline Steps

### Pre-Step: Setup & Checkout

**Pre-conditions:**
- Git repository available
- Python 3.9+ installed
- CEX dependencies installed

**Command:**
```bash
git checkout main
pip install -q -r _tools/requirements.txt
echo "Setup complete at $(date)"
```

**Expected Output:**
```
Setup complete at [timestamp]
```

**Timeout:** 120s
**Error Handling:** If Python install fails, exit 1
**Fallback:** None (prerequisite)

---

### Step 1: ASCII Code Gate (cex_sanitize.py)

**Pre-conditions:**
- All .py, .ps1, .sh, .cmd, .bat files staged or committed
- ARTIFACT_ROOT env var set

**Command:**
```bash
python _tools/cex_sanitize.py --check --scope _tools/ --scope N*/
```

**Expected Output:**
```
[OK] All executable code is ASCII-only (0x00-0x7F)
Files checked: 234
Issues found: 0
```

**Success Criteria:** Exit code 0, "Issues found: 0"

**Timeout:** $TIMEOUT_SANITIZE (300s)

**Error Handling:**
- If non-ASCII detected: print offending files + line numbers
- Exit code 1 (FAIL, do not proceed to step 2)

**Fallback:** 
- Manual fix: `python _tools/cex_sanitize.py --fix --scope _tools/`
- Re-run step 1

---

### Step 2: Health Check (cex_doctor.py)

**Pre-conditions:**
- Step 1 passed
- All builder directories present

**Command:**
```bash
python _tools/cex_doctor.py check 2>&1 | tee doctor_report.txt
```

**Expected Output:**
```
========================================================================
CEX Doctor v3.0
Root: [path]
========================================================================

Builder Health: 301/301 OK
Builder density: avg 0.87
Frontmatter: 100% valid
...
```

**Success Criteria:** "Builder Health: 301/301 OK" in output

**Timeout:** $TIMEOUT_DOCTOR (600s)

**Error Handling:**
- Missing frontmatter or invalid YAML: list files + exit 1
- Density < 0.75: warn but continue (don't fail gate)

**Fallback:** 
- Review `doctor_report.txt` for failures
- Fix identified issues manually

---

### Step 3: Quality Gate (cex_score.py)

**Pre-conditions:**
- Step 2 passed
- All compiled artifacts available

**Command:**
```bash
python _tools/cex_score.py --structural --all --threshold $QUALITY_FLOOR --parallel $PARALLEL_JOBS
```

**Expected Output:**
```
Scoring 301 artifacts...
Passed: 298 (score >= 8.0)
Failed: 3 (score < 8.0)
Mean: 8.4, Median: 8.5
```

**Success Criteria:** "Failed: 0"

**Timeout:** $TIMEOUT_SCORE (900s)

**Error Handling:**
- Artifacts below floor: list failed artifacts + scores
- Exit code 1 if any Failed > 0

**Fallback:**
- Run `cex_score.py --structural [failing_artifact] --verbose` for detail
- Improve artifact and re-run step 3

---

### Step 4: Compilation Gate (cex_compile.py)

**Pre-conditions:**
- Step 3 passed
- All .md files valid YAML frontmatter

**Command:**
```bash
python _tools/cex_compile.py --all --check-only
```

**Expected Output:**
```
Compiling 301 artifacts...
OK: 301/301 compiled successfully
Validation: PASS
```

**Success Criteria:** "301/301 compiled successfully"

**Timeout:** $TIMEOUT_COMPILE (600s)

**Error Handling:**
- Compilation errors: print YAML parse errors + line numbers
- Exit code 1

**Fallback:**
- Fix YAML syntax in frontmatter
- Re-run step 4

---

### Step 5: Quality Report

**Pre-conditions:**
- Steps 1-4 passed
- Doctor, scoring, compilation outputs available

**Command:**
```bash
python _tools/cex_quality_report.py --output quality_summary.json --include-metrics
```

**Expected Output:**
```json
{
  "timestamp": "2026-04-28T...",
  "total_artifacts": 301,
  "pass_rate": 1.0,
  "mean_score": 8.4,
  "ascii_compliance": true,
  "compilation_success": true
}
```

**Success Criteria:** JSON with pass_rate: 1.0

**Timeout:** $TIMEOUT_REPORT (300s)

**Error Handling:**
- If report generation fails: create minimal JSON summary

**Fallback:**
- Manual report: `cat doctor_report.txt quality_summary.json`

---

### Post-Step: Signal & Commit

**Command:**
```bash
python -c "from _tools.signal_writer import write_signal; write_signal('ci_cd', 'validation_complete', 9.0)"
git add quality_summary.json && git commit -m "[CI] Validation passed (301/301 artifacts)"
echo "Pipeline complete. All gates passed."
```

**Timeout:** 120s

**Error Handling:**
- If commit fails due to no changes: log and continue (OK)
- If signal fails: log warning but don't fail pipeline

---

## Dependency Graph

```
Pre-Step
  |
  +--- Step 1 (Sanitize) [must pass]
  |      |
  |      +--- Step 2 (Doctor) [must pass]
  |             |
  |             +--- Step 3 (Score) [must pass]
  |                    |
  |                    +--- Step 4 (Compile) [must pass]
  |                           |
  |                           +--- Step 5 (Report) [must pass]
  |                                  |
  |                                  +--- Post-Step
```

**Parallelization:** Steps are sequential (each depends on previous).

## Success Criteria (Overall)

- All 5 steps exit with code 0
- Quality floor threshold met (8.0 default)
- No ASCII violations
- 100% compilation success
- All wikilinks resolve

**Result:** PASS (green) / FAIL (red)

## Related Artifacts

[[p12_wf_builder_8f_pipeline]] -- Pipeline design patterns
[[bld_instruction_chain]] -- Chain/workflow best practices
