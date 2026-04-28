---
task_id: T03
task_name: Agent Scaffold
target_kind: agent
target_pillar: P02
target_nucleus: N03
complexity: medium
heavy_f_stages: [F2, F4, F6]
expected_output: N03_engineering/P02_model/p02_agent_dependency_scanner.md
mode_a_prompt: true
mode_b_prompt: true
mode_c_prompt: true
related:
  - bld_collaboration_agent
  - p01_kc_agent
  - bld_architecture_agent
  - bld_knowledge_card_agent
  - agent-builder
  - n00_agent_manifest
  - bld_instruction_agent
  - p01_fse_meta_builder_recipe
  - bld_collaboration_agent_package
  - bld_tools_capability_registry
---

## Task

Create an agent artifact for a dependency scanner agent. This agent:
- Scans package.json / requirements.txt / Cargo.toml for outdated deps
- Cross-references CVE databases for known vulnerabilities
- Produces a risk-scored report (critical/high/medium/low)
- Suggests upgrade paths with breaking change warnings

## Acceptance Criteria

- Valid frontmatter: id, kind=agent, title, version, quality: null
- capabilities section listing all tools the agent can use
- input_schema and output_schema defined
- At least 3 wikilinks to related artifacts (tools, configs, schemas)
- Error handling section (what happens when CVE API is unreachable)
- density >= 0.85
- Structural score >= 8/10

## F-Stage Checkpoints

- [ ] F1: Resolved kind=agent, pillar=P02
- [ ] F2: agent-builder ISOs loaded (12 ISOs)
- [ ] F3: Cross-referenced existing agents + tool definitions
- [ ] F4: Planned: capabilities, schema, error handling, related
- [ ] F5: Searched for similar agents in compiled/
- [ ] F6: Complete agent .md with all required sections
- [ ] F7: Validated schema compliance + wikilink targets exist
- [ ] F8: Saved + compiled + committed

## Tool Wiring Test

1. Run: `python _tools/cex_compile.py {output_file}`
2. Verify wikilinks resolve: `python _tools/cex_doctor.py`
3. Commit with test prefix

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_agent]] | related | 0.37 |
| [[p01_kc_agent]] | related | 0.36 |
| [[bld_architecture_agent]] | related | 0.31 |
| [[bld_knowledge_card_agent]] | related | 0.31 |
| [[agent-builder]] | related | 0.30 |
| [[n00_agent_manifest]] | related | 0.29 |
| [[bld_instruction_agent]] | related | 0.29 |
| [[p01_fse_meta_builder_recipe]] | related | 0.25 |
| [[bld_collaboration_agent_package]] | related | 0.25 |
| [[bld_tools_capability_registry]] | related | 0.25 |
