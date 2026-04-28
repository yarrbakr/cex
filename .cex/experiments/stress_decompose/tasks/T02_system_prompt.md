---
task_id: T02
task_name: System Prompt
target_kind: system_prompt
target_pillar: P03
target_nucleus: N03
complexity: low
heavy_f_stages: [F2, F3, F6]
expected_output: N03_engineering/P03_prompt/p03_sp_code_review_agent.md
mode_a_prompt: true
mode_b_prompt: true
mode_c_prompt: true
related:
  - system-prompt-builder
  - bld_collaboration_system_prompt
  - bld_memory_system_prompt
  - bld_architecture_system_prompt
  - bld_collaboration_response_format
  - agent-builder
  - bld_collaboration_agent
  - p01_kc_agent
  - agent-profile-builder
  - bld_knowledge_card_agent
---

## Task

Create a system prompt for an automated code review agent. The agent should:
- Review pull requests for security vulnerabilities (OWASP top 10)
- Check for performance anti-patterns
- Enforce project naming conventions
- Provide actionable feedback with line references

The system prompt must define persona, constraints, output format, and examples.

## Acceptance Criteria

- Valid frontmatter: id, kind, title, version, quality: null
- Persona section defining the agent's role and expertise
- Constraints section (what the agent must NOT do)
- Output format specification (structured review format)
- At least 1 few-shot example
- density >= 0.85
- Structural score >= 8/10

## F-Stage Checkpoints

- [ ] F1: Resolved kind=system_prompt, pillar=P03
- [ ] F2: system-prompt-builder ISOs loaded
- [ ] F3: Injected existing system prompts or agent cards as context
- [ ] F4: Planned sections (persona, constraints, format, examples)
- [ ] F5: Tool usage (compile)
- [ ] F6: Complete .md with frontmatter + structured body
- [ ] F7: Validated against system_prompt schema
- [ ] F8: Saved + compiled + committed

## Tool Wiring Test

1. Run: `python _tools/cex_compile.py {output_file}`
2. Run: `python _tools/cex_doctor.py`
3. Commit with test prefix

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[system-prompt-builder]] | related | 0.38 |
| [[bld_collaboration_system_prompt]] | related | 0.36 |
| [[bld_memory_system_prompt]] | related | 0.31 |
| [[bld_architecture_system_prompt]] | related | 0.30 |
| [[bld_collaboration_response_format]] | related | 0.29 |
| [[agent-builder]] | related | 0.28 |
| [[bld_collaboration_agent]] | related | 0.28 |
| [[p01_kc_agent]] | related | 0.27 |
| [[agent-profile-builder]] | related | 0.26 |
| [[bld_knowledge_card_agent]] | related | 0.26 |
