---
id: kc_compliance_checklist
kind: knowledge_card
8f: F3_inject
title: Compliance Checklist
version: 1.0.0
quality: 8.6
pillar: P01
tldr: "Actionable checklist of regulatory controls for SOC2, GDPR, and HIPAA compliance verification"
when_to_use: "When auditing a system against specific regulatory frameworks with discrete pass/fail items"
keywords: [data encryption, data flow diagrams, incident response protocols, business associate agreements, electronic health record access, data protection impact assessments, data subject rights, lawful basis for data processing]
density_score: 1.0
related:
  - p09_kc_data_residency
  - kc_ai_compliance_gdpr
  - bld_instruction_compliance_checklist
  - bld_knowledge_card_compliance_checklist
  - p11_qg_compliance_checklist
---

# Compliance Checklist

## SOC2
- [ ] Verify data encryption in transit and at rest
- [ ] Confirm third-party vendor agreements
- [ ] Audit access controls and permissions
- [ ] Validate incident response protocols
- [ ] Ensure system and data availability metrics

## GDPR
- [ ] Implement data subject rights processes
- [ ] Conduct data protection impact assessments
- [ ] Maintain detailed data flow diagrams
- [ ] Establish data breach notification procedures
- [ ] Ensure lawful basis for data processing

## HIPAA
- [ ] Validate HIPAA-compliant data storage
- [ ] Confirm business associate agreements
- [ ] Audit electronic health record access
- [
```

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p09_kc_data_residency]] | sibling | 0.36 |
| [[kc_ai_compliance_gdpr]] | sibling | 0.34 |
| [[bld_instruction_compliance_checklist]] | downstream | 0.31 |
| [[bld_knowledge_card_compliance_checklist]] | sibling | 0.30 |
| [[p11_qg_compliance_checklist]] | downstream | 0.29 |
