---
task: dispatch
mission: THEORY_VS_PRACTICE_AUDIT
wave: CONSOLIDATED
status: AUDIT_COMPLETE
created: 2026-04-29
related:
  - spec_8f_decompose
  - spec_stress_test_toolchain
  - spec_cex_architecture_review
---

# Task for N07

## Completed (this session)

### Whitepaper v1.0
- docs/WHITEPAPER.md: 6,712 words, 8 sections + appendices
- Commit: 9de6e5e85
- Tagline: "Your AI forgets everything. Ours compounds."
- Mass adoption research integrated (Layer 4 content)

### Theory vs Practice Audit (3 parallel agents)
- Commit: 47f37230e (stale number fixes)

**Tool Health Scan:**
- 156/156 tools present, 154/156 with tests (98.7%)
- All 16 principal tools have CLI entries
- 0 dead stubs, 0 missing autonomous tools

**Docs Claims vs Code:**
- 95%+ aligned after fixes
- FIXED: 300->301 kinds, 305->302 builders, 153->156 tools (11 files)
- 188+ internal artifacts still have stale "300 kinds" (sweep via /evolve)

**8F Decompose Wiring:**
- 85% wired (production-ready for Mode B)
- WIRED: cex_8f_runner.py (--mode A|B|auto), cex_router_v2.py (get_mode/get_tier), prompt_package template, structural_score v2 (10 checks), nucleus_models.yaml tiers
- PARTIAL: No e2e integration test for Mode B pipeline
- PARTIAL: N05 cross-nucleus review not grid-wired
- BLOCKED: Local F6 Ollama fine-tuned (deferred)

## Remaining (future sessions)

### Priority 1: Mode B e2e test
- Write _tools/tests/test_8f_mode_b_e2e.py
- Exercise: Stage 1 (prompt_package) -> Stage 2 (cheap gen) -> Stage 3 (validate)
- Nucleus: N05

### Priority 2: Internal artifact number sweep
- 188+ files reference "300 kinds", 34 reference "153 tools"
- Run: python _tools/cex_evolve.py sweep --target internal_numbers
- Or: manual find-replace with git grep

### Priority 3: Ollama tier clarification
- nucleus_models.yaml marks raw Ollama as "unsupported"
- Sovereignty claim says "runs on Ollama"
- Resolution: clarify that Mode B with prompt_packages works; raw Mode A does not

### Priority 4: Launch content stack
- README cleanup: sins + pain above fold
- Show HN post draft
- Blog post: "Why your AI forgets everything" (1,500 words)
- Demo GIF: 5-word input -> 8F trace -> governed artifact
