---
id: p04_ce_n03
kind: code_executor
8f: F5_call
pillar: P04
title: "Code Executor -- N03 Sandboxed Build Validation"
version: 1.0.0
created: 2026-04-17
author: n03_engineering
domain: artifact-construction
quality: 9.1
tags: [code-executor, N03, sandbox, validation, build, compile, 8F]
tldr: "Sandboxed code execution environment for N03 build validation. Executes cex_compile.py, cex_doctor.py, cex_sanitize.py, and cex_score.py in a controlled context. Captures stdout/stderr, enforces timeout, and reports structured results to F7 GOVERN."
keywords: [sandboxed, timeout-enforced, artifact_path, frontmatter, exit code, stderr, stdout, non-ascii]
density_score: 0.90
updated: "2026-04-17"
related:
  - p07_se_ops_n05
  - p10_lr_cli_tool_builder
  - bld_tools_default
  - p11_qg_cli_tool
  - p04_fd_builder_toolkit
---

# Code Executor: N03 Sandboxed Build Validation

## Purpose

N03 produces artifacts and VALIDATES them by executing Python tools.
The code executor defines HOW those tools run -- what's sandboxed, what's timeout-enforced,
what counts as a pass, and how results feed back into the pipeline.

## Execution Contexts

| Context | When Used | Tools | Timeout |
|---------|----------|-------|---------|
| post_produce | After F6 generates draft | cex_compile.py (dry) | 30s |
| govern | F7 GOVERN validation | cex_doctor.py + cex_score.py | 60s |
| post_f8 | After artifact saved | cex_compile.py (write) + cex_sanitize.py | 45s |
| bugloop | Auto error correction | cex_compile.py + cex_doctor.py | 30s |
| regression | Regression detection | cex_retriever.py --vocab-check | 15s |

## Tool Specifications

### cex_compile.py

```bash
python _tools/cex_compile.py {artifact_path}
# OR
python _tools/cex_compile.py --all

# Success: exit code 0
# Failure: exit code 1 + error message on stderr
# Output: {artifact_path}.yaml created on success
```

**Pass condition:** exit code 0 + .yaml file created  
**Fail condition:** exit code 1 OR missing .yaml  
**Common failures:** YAML parse error, missing required frontmatter field, invalid kind

### cex_doctor.py

```bash
python _tools/cex_doctor.py --file {artifact_path}
# OR
python _tools/cex_doctor.py --nucleus n03

# Success: exit code 0 + "PASS" count >= total count
# Failure: exit code 1 + FAIL lines on stdout
```

**Pass condition:** exit code 0 + zero FAIL lines  
**Warn condition:** exit code 0 + WARN lines  
**Fail condition:** exit code 1 OR FAIL lines present

### cex_sanitize.py

```bash
python _tools/cex_sanitize.py --check --scope N03_engineering/
# OR single file:
python _tools/cex_sanitize.py --check {artifact_path}

# Success: exit code 0
# Failure: exit code 1 + list of non-ASCII positions
```

**Pass condition:** exit code 0  
**Only runs on:** .py, .ps1, .sh code blocks extracted from artifacts

### cex_score.py

```bash
python _tools/cex_score.py {artifact_path} --nucleus n03
# Returns: JSON score object {score, dimensions, gates}
# Never sets quality in the file (read-only analysis)
```

**Returns:** structured score object; does NOT write to file  
**Used by:** scoring_rubric_n03.md D1-D5 composite calculation

## Execution Protocol

```python
from __future__ import annotations

import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Final, Literal, Sequence

ContextName = Literal["post_produce", "govern", "post_f8", "bugloop", "regression"]
ToolName = Literal[
    "cex_compile.py",
    "cex_doctor.py",
    "cex_sanitize.py",
    "cex_score.py",
    "cex_retriever.py",
]

STDOUT_CAP: Final[int] = 4096
STDERR_CAP: Final[int] = 2048
REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True)
class ToolResult:
    tool: ToolName
    exit_code: int
    stdout: str
    stderr: str
    passed: bool


@dataclass(frozen=True, slots=True)
class ExecutionResult:
    context: ContextName
    artifact_path: Path
    tools: tuple[ToolResult, ...]
    all_passed: bool
    failure_count: int


def execute_build_validation(
    artifact_path: Path,
    context: ContextName,
) -> ExecutionResult:
    """Run every tool registered for `context` against `artifact_path`.

    Each tool runs in a subprocess with a context-scoped timeout. stdout/stderr
    are truncated to bounded windows so a runaway tool cannot blow the caller's
    log budget. The returned tuple is immutable -- callers must not mutate it.
    """
    tools: Sequence[ToolName] = CONTEXT_TOOLS[context]
    timeout: int = CONTEXT_TIMEOUTS[context]
    results: list[ToolResult] = []

    for tool in tools:
        cmd: list[str] = build_command(tool, artifact_path)
        proc: subprocess.CompletedProcess[str] = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=REPO_ROOT,
            check=False,
        )
        results.append(
            ToolResult(
                tool=tool,
                exit_code=proc.returncode,
                stdout=proc.stdout[:STDOUT_CAP],
                stderr=proc.stderr[:STDERR_CAP],
                passed=proc.returncode == 0,
            )
        )

    return ExecutionResult(
        context=context,
        artifact_path=artifact_path,
        tools=tuple(results),
        all_passed=all(r.passed for r in results),
        failure_count=sum(1 for r in results if not r.passed),
    )
```

> **Inventive Pride note:** `frozen=True, slots=True` dataclasses are deliberate.
> A `ToolResult` is an immutable record of *what happened*; mutating it after the fact
> would corrupt the audit trail. A precise type contract is cheaper than a defensive copy.

## Error Classification

| Exit Code | stdout pattern | Classification | Action |
|-----------|---------------|----------------|--------|
| 0 | "PASS" | success | Continue pipeline |
| 1 | "SyntaxError" | yaml_error | bugloop: heuristic fix |
| 1 | "FAIL" + field name | missing_field | bugloop: field injection |
| 1 | "non-ASCII" | ascii_violation | bugloop: cex_sanitize fix |
| 1 | "UnknownKind" | unknown_kind | Escalate to N07 |
| timeout | — | timeout | Retry once; if again -> escalate |

## Output Format

```yaml
execution_result:
  context: govern
  artifact_path: N03_engineering/P06_schema/input_schema_build_contract.md
  all_passed: true
  failure_count: 0
  tools:
    - tool: cex_compile.py
      exit_code: 0
      passed: true
      stdout: "Compiled: N03_engineering/P06_schema/input_schema_build_contract.yaml"
    - tool: cex_doctor.py
      exit_code: 0
      passed: true
      stdout: "1/1 PASS"
```

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p07_se_ops_n05]] | downstream | 0.29 |
| [[p10_lr_cli_tool_builder]] | downstream | 0.25 |
| [[bld_tools_default]] | related | 0.25 |
| [[p11_qg_cli_tool]] | downstream | 0.25 |
| [[p04_fd_builder_toolkit]] | related | 0.24 |
