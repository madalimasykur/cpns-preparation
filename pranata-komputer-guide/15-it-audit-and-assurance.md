# 15. IT Audit, Assurance, and Advisory

[Previous: ITSM](14-it-service-management.md) | [Index](README.md) | [Next: data](16-data-governance-and-management.md)

## 1. What IT audit establishes

- Whether relevant controls are suitably designed and operate as intended within a defined scope and period.
- Whether evidence supports conclusions against stated criteria.
- What gaps, risks, causes, and improvement actions require attention.
- Assurance has limitations: sample coverage, period, scope, evidence quality, and judgment matter.

**R1 connection:** Article 7 includes IT audit. Ahli Pertama activities include collecting audit data; this does not automatically appoint the engineer as an independent auditor for their own system.

## 2. Frameworks and guides

- **ISACA ITAF, 5th Edition:** professional IT audit/assurance guidance covering conduct and engagement planning, execution, and reporting. [Official resources](https://www.isaca.org/resources/it-audit).
- **IIA Global Internal Audit Standards, 2024 Edition:** professional internal-audit standards. Read with applicable public-sector arrangements. [IIA publication](https://www.theiia.org/en/products/bookstore/global-internal-audit-standards-2024-edition).
- **IIA Three Lines Model:** distinguishes management responsibilities and independent internal assurance. It is not a rule that the security department always occupies one identical organizational position. [Official model](https://www.theiia.org/globalassets/documents/resources/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense-july-2020/three-lines-model-updated-english.pdf).
- **ISO 19011:2026:** management-system auditing guidance, replacing the older edition in current publisher material. [ISO record](https://www.iso.org/standard/19011).
- **COBIT:** possible criteria/reference for organizational IT controls; it does not itself grant audit authority.

## 3. Practical audit-support workflow

1. Confirm the audit mandate, scope, period, criteria, authority, and independence arrangements.
2. Understand the service and risks; establish what evidence is needed.
3. Preserve approved records in a controlled repository.
4. Support walkthroughs and evidence extraction without altering historical facts.
5. Test or support testing according to the engagement plan and assigned role.
6. Validate factual accuracy of observations while preserving the auditor's independent judgment.
7. Assign remediation owners, actions, and due dates through authorized management.
8. Retest/verify closure rather than accepting a promise as completed remediation.

## 4. Control testing examples

| Area | Design question | Operating-evidence example |
|---|---|---|
| Access | Are sensitive permissions approved and restricted? | Selected requests, access listings, removal records |
| Change | Does risky delivery require suitable review/testing? | Selected releases, approvals, tests, deployment evidence |
| Recovery | Is recovery planned for critical dependencies? | Restore test, timing, consistency checks, follow-up actions |
| Logging | Are meaningful security actions recorded and protected? | Event samples, access controls, retention settings |
| Data quality | Are errors identified and reconciled? | Validation results, exception handling, reconciliation records |

These are teaching examples, not a complete audit program or sufficient evidence for every engagement.

## 5. Writing a useful finding

- **Criteria:** what should happen and where that expectation comes from.
- **Condition:** what verified evidence shows happened.
- **Cause:** why the gap exists, where established.
- **Risk/effect:** credible consequence for the service or institution.
- **Action:** feasible correction with an owner and target date.
- **Follow-up:** evidence needed to demonstrate closure.

Avoid overstating a single failed sample as a proven organization-wide failure without appropriate analysis.

## 6. Audit versus testing versus advisory

- **Security testing:** investigates technical weaknesses under an authorized scope.
- **Audit:** evaluates evidence against defined criteria with appropriate independence.
- **Advisory:** helps management assess options, design controls, or improve practices.
- **Management:** owns implementation and risk decisions.
- An advisor should make assumptions and limitations explicit and avoid assuming management authority; address later assurance conflicts through the applicable professional arrangements.

## 7. Practical evidence checklist

- Record provenance, extraction time, scope, owner, and confidentiality.
- Preserve completeness and relevant history.
- Redact sensitive values appropriately without concealing the fact being tested.
- Do not fabricate approvals, backdate records, or quietly change evidence.
- Track findings to verified action rather than only producing a report.

Interview keywords: **scope, criteria, independence, sufficient evidence, design effectiveness, operating effectiveness, remediation**.

Further reading: [A1–A3](24-framework-and-guide-sources.md), [security testing](22-security-testing-monitoring-and-response.md), [practical workbook](23-integrated-practice-workbook.md).
