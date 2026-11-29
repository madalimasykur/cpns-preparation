# 17. IT Risk Management

[Previous: data](16-data-governance-and-management.md) | [Index](README.md) | [Next: ISO/security/AI](18-iso-security-privacy-and-ai.md)

## 1. What is managed?

Risk is uncertainty affecting objectives. In IT, examples include service interruption, unauthorized access, incorrect data, unsuccessful change, unsupported technology, supplier failure, and inappropriate AI use.

- Start from the affected service and objective, not a vulnerability list alone.
- Separate a threat/event, a weakness, an impact, and a control.
- An issue has already occurred; a risk concerns uncertainty, including recurrence or future consequences.
- A risk owner must have appropriate accountability; the developer is not automatically authorized to accept institutional residual risk.

**R1 connection:** Article 7 includes IT risk management; Article 8 distributes identification, analysis, treatment, monitoring, and framework-related activities across levels.

## 2. Framework choices

| Reference | Use | Limitation |
|---|---|---|
| ISO 31000:2018 | Organization-wide risk principles and process | Guidance, not organizational certification requirements |
| COSO ERM | Integrate risk with strategy/performance | Adapt to the institution's mandate and governance |
| ISO/IEC 27005:2022 | Information-security risk within an ISMS context | Does not cover every enterprise risk by itself |
| NIST CSF 2.0 | Organize cybersecurity outcomes and current/target profiles | Not a complete mandatory technical checklist |
| NIST AI RMF / ISO/IEC 23894 | AI-related risk reasoning | Requires use-case and stakeholder context |

Sources: [ISO 31000](https://www.iso.org/standard/31000), [COSO](https://www.coso.org/enterprise-risk-management), [27005](https://www.iso.org/standard/80585.html), [CSF](https://www.nist.gov/cyberframework/faqs). AI references are in [section 18](18-iso-security-privacy-and-ai.md).

## 3. Practical risk workflow

1. Define scope, objectives, stakeholders, criteria, and decision authority.
2. Identify credible scenarios and affected services/data/dependencies.
3. Assess likelihood and impact with evidence and stated assumptions.
4. Evaluate existing control design and operation.
5. Prioritize against agreed criteria and tolerance.
6. Select treatment, accountable owners, resources, and completion dates.
7. Evaluate residual risk and obtain authorized decisions.
8. Monitor indicators, treatment progress, and changes in context.
9. Review after incidents, major changes, new obligations, or failed controls.

## 4. Vocabulary worth explaining accurately

- **Inherent risk:** assessment before the relevant controls, under a stated assessment convention.
- **Residual risk:** risk remaining after relevant controls/treatment.
- **Risk appetite/tolerance:** organizational direction and acceptable boundaries; use institutional definitions consistently.
- **Treatment:** change the risk, avoid an activity, share/transfer aspects, or retain it through authorized decisions.
- **Control owner:** accountable for operating a control; may differ from the risk owner.
- **KRI:** an indicator of exposure or changing risk; it is not the same as proof a control works.

## 5. Example risk register

Illustrative entries, without invented numeric ratings:

| Scenario | Service impact | Existing/proposed controls | Accountable decision/evidence |
|---|---|---|---|
| Privileged account compromise | Unauthorized changes/disclosure | Strong authentication, restricted access, review, detection | Owner acceptance; review and alert test records |
| Unrestorable backup | Extended outage/data loss | Isolated copies, key recovery, restore exercises | Service owner; observed RTO/RPO results |
| Duplicate processing after retry | Incorrect status/payment/reporting | Idempotency, constraints, reconciliation | Business/system owners; concurrent failure tests |
| Vendor withdrawal | Loss of support/operability | Contractual handover, internal knowledge, export testing | Contract/service owners; exit exercise |
| AI provides incorrect eligibility advice | Misleading service decisions | Restricted scope, human review, evaluation, fallback | Authorized service/AI owners; test and review evidence |

## 6. Evaluation pitfalls

- A 1–5 likelihood × impact score is an agreed prioritization device, not a precise monetary estimate.
- Document assumptions, time horizon, scale, and evidence.
- Avoid reducing risk solely because a policy exists.
- Consider shared dependencies and correlated failures.
- Outsourcing does not remove the institution's responsibility for its service.
- Acceptance should identify scope, conditions, expiry/review, and authorized owner.

## 7. Study prompts

- Explain a risk using **cause/event → affected objective → consequence**.
- Explain how you would verify a proposed control.
- Describe the difference between patching one vulnerability and managing a service-level risk.
- Identify who may accept a remaining exposure.
- Keywords: **objective, scenario, evidence, owner, treatment, residual risk, review**.

Next: [standards and AI](18-iso-security-privacy-and-ai.md); practice with [the workbook](23-integrated-practice-workbook.md).
