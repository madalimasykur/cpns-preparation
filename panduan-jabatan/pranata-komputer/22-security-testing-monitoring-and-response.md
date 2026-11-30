# 22. Security Testing, Advisory, Monitoring, Detection, and Incident Response

[Previous: operations](21-operations-backup-and-disaster-recovery.md) | [Index](README.md) | [Next: practical workbook](23-integrated-practice-workbook.md)

## 1. Different activities, connected evidence

- **Advisory:** explain risks, options, and control recommendations to responsible decision makers.
- **Security testing:** assess defined technical properties/weaknesses under authorized scope.
- **Monitoring:** observe service/security conditions over time.
- **Detection:** identify meaningful indicators or suspicious behavior using telemetry and context.
- **Incident response:** coordinate assessment, containment, restoration, evidence, communications, and improvement.
- **Audit:** independent assurance against defined criteria; see [audit chapter](15-it-audit-and-assurance.md).

## 2. Frameworks and guides

- [OWASP ASVS](https://asvs.owasp.org/): application verification requirements.
- [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/): web-security testing guidance; record the version used rather than treating a mutable development page as a fixed baseline.
- [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final): assessment planning and execution guidance. It is a longstanding publication; supplement technical coverage with current platform/threat material.
- [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final): integrate security practices into development.
- [NIST CSF 2.0](https://www.nist.gov/cyberframework/faqs): Govern, Identify, Protect, Detect, Respond, Recover as outcome groups, not a rigid sequence.
- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final): incident response within cybersecurity risk management. Do not present Rev. 2's familiar lifecycle diagram as the current publication's whole structure.
- ISO/IEC 27001/27002/27005 and institutional/BSSN requirements provide the management and control context.

## 3. Authorized testing workflow

1. Establish written scope, system ownership, permitted techniques, timing, contacts, and stop conditions.
2. Classify data and agree evidence-handling and incident-escalation rules.
3. Review architecture, trust boundaries, access roles, and relevant business rules.
4. Select tests appropriate to risk and environment.
5. Execute within authorization; protect service continuity and sensitive information.
6. Validate findings and distinguish evidence from automated-tool assumptions.
7. Explain impact, affected scope, remediation options, and limitations.
8. Retest fixes and document remaining exposure and accountable decisions.

## 4. Testing methods and their roles

| Method | Useful for | Limitation |
|---|---|---|
| Threat modeling | Anticipating misuse at design time | Requires realistic system/context understanding |
| SAST | Static source/build analysis | Findings need contextual verification |
| SCA | Dependency/component vulnerability analysis | Applicability/exposure and provenance still matter |
| DAST | Observing running-system behavior | Coverage depends on reachable paths and credentials |
| Configuration/IaC review | Deployment/permission weaknesses | Must compare with actual deployed state |
| Manual business-logic testing | Workflow and authorization abuse | Needs domain understanding and defined scope |
| Penetration testing | Exploitability under engagement conditions | A point-in-time assessment, not proof of no vulnerabilities |
| Retesting | Confirming remediation | Can require broader regression checks |

## 5. Advisory guide

- Start with the institution's service objective and concern.
- Identify applicable obligations, assets, architecture, threats, and constraints.
- Explain options with benefits, risks, cost/effort, and uncertainty.
- Recommend proportionate controls and a verification approach.
- Assign decisions and risk acceptance to authorized owners.
- Produce a concise memo that distinguishes facts, assumptions, recommendations, and unresolved questions.

Example: advising on external AI adoption should examine data handling, supplier terms, access, output reliability, human oversight, monitoring, and exit options; “use AI” or “ban AI” alone is not a sufficient analysis.

## 6. Monitoring and detection guide

1. Select priority service failures and threat scenarios.
2. Identify useful telemetry: application, identity, host, network, database, cloud/control-plane, and relevant business events.
3. Ensure time consistency, access protection, retention, and appropriate correlation identifiers.
4. Define detection logic, severity, ownership, routing, and response runbooks.
5. Test expected alerts and investigation queries using authorized safe simulations.
6. Review false positives, missed coverage, alert overload, and telemetry gaps.
7. Update detection after incidents and material system changes.

- Logs record events; metrics summarize measurements; traces connect operations across components.
- A SIEM can correlate security data; tooling alone does not establish effective detection.
- Never place credentials or unnecessary sensitive payloads in telemetry.
- A dashboard is an observation aid, not proof someone will respond.

## 7. Incident handling: practical workflow

This is an original operational summary compatible with risk-based response; it is not a verbatim NIST phase list.

- **Prepare continuously:** roles, access, backups, telemetry, contacts, exercises, and legal/security escalation.
- **Assess:** validate the signal, establish impact, classify severity, and open a timeline.
- **Coordinate:** appoint the responsible incident lead and involve appropriate technical/business/security roles.
- **Contain:** limit harm through approved measures without unnecessarily destroying evidence.
- **Investigate:** preserve relevant records and analyze affected identities, systems, data, and scope.
- **Remediate/recover:** remove causes or unsafe conditions, restore safely, and verify service/data integrity.
- **Communicate:** provide factual updates; authorized privacy/legal roles determine required external notification.
- **Improve:** review causes, control/detection gaps, and accountable corrective actions.

Actions may overlap and repeat. Recovery from a cyber incident may require a trustworthy environment and credential rotation before reconnecting restored systems.

## 8. Incident versus vulnerability versus event

- Event: an observable occurrence.
- Vulnerability: a weakness that can contribute to harm.
- Incident: a situation meeting the institution's incident criteria and requiring coordinated handling.
- A failed login is not automatically a breach; repeated suspicious access with evidence of compromise needs investigation.
- A severe vulnerability may require urgent treatment even before exploitation is confirmed.

## 9. Suggested records and measures

- Test authorization, test plan, findings, evidence handling, and retest report.
- Advisory memo and decision/risk register.
- Detection rule/use-case description and validation evidence.
- Incident timeline, affected scope, actions, communications, and recovery verification.
- Follow-up register with owners and evidence of closure.
- Measure coverage, time to acknowledge/contain/restore under clearly defined clocks, recurrence, and overdue actions; do not optimize time metrics by hiding complex incidents.

Interview prompts: “How do you validate a scan finding?” “What would you log?” “When would you isolate a host?” “How does an incident differ from a problem ticket?” Keywords: **authorization, scope, evidence, context, containment, recovery, learning**.

See [source directory](24-framework-and-guide-sources.md) and [practice worksheets](23-integrated-practice-workbook.md).
