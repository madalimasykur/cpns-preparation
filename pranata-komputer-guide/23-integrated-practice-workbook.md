# 23. Integrated Practical Guides and Exercises

[Previous: security practice](22-security-testing-monitoring-and-response.md) | [Index](README.md) | [Next: source directory](24-framework-and-guide-sources.md)

All scenarios below are fictional learning cases. The worksheets are prompts for your own work, not invented personal achievements or official mandatory templates.

## 1. Integrated case: public-service application

An institution wants an online submission service. It must validate applications, coordinate reviewers, exchange reference data, and retain decisions. Existing services and supplier dependencies must be assessed before selecting a solution.

### A. Governance and enterprise planning

- Define the service problem, intended users, legal mandate, and accountable owner.
- Identify who approves funding, architecture, data sharing, risk, and acceptance.
- Compare reuse, enhancement, purchase, build, and integration options.
- Identify the target capability and a feasible roadmap.
- Output: brief, options appraisal, dependency map, and decision record.
- Guide: [enterprise IT](13-enterprise-it-and-architecture.md).

### B. Project and system planning

- Describe scope, business rules, stakeholders, dependencies, and milestones.
- Define acceptance criteria and nonfunctional requirements.
- Map roles, decisions, risks, issues, and change approvals.
- Output: backlog/work plan, requirements, architecture decisions, and test strategy.
- Guide: [delivery lifecycle](20-project-management-and-system-lifecycle.md).

### C. Data management

- Define records, identifiers, authoritative sources, status transitions, and report totals.
- Assign owners and quality rules; classify personal/sensitive information.
- Define integration, reconciliation, retention, and recovery needs.
- Output: model, dictionary, mapping, quality register, and access matrix.
- Guide: [data governance](16-data-governance-and-management.md).

### D. Development and implementation

- Implement validation, permissions, error handling, audit events, and safe retries.
- Review code and dependencies; test functional and failure behavior.
- Rehearse migration, release verification, and recovery.
- Output: working version, review/test evidence, implementation and handover records.
- Guides: [delivery](20-project-management-and-system-lifecycle.md), [security testing](22-security-testing-monitoring-and-response.md).

### E. Operations and continuity

- Define support, escalation, service objectives, alerts, and maintenance ownership.
- Establish recoverable copies and verified recovery procedures.
- Test critical workflows and dependencies after recovery.
- Output: service catalogue entry, runbooks, monitoring plan, and restore exercise.
- Guides: [ITSM](14-it-service-management.md), [operations](21-operations-backup-and-disaster-recovery.md).

### F. Risk, assurance, and evaluation

- Assess credible scenarios and controls; assign risk decisions.
- Review control design and operating evidence.
- Compare service outcomes with baseline and accepted criteria.
- Output: risk register, assurance evidence, findings/actions, and outcome review.
- Guides: [risk](17-it-risk-management.md), [audit](15-it-audit-and-assurance.md).

## 2. Worksheet: architecture or advisory decision

Answer in short bullets:

- Decision needed and accountable decision maker.
- Service objective and affected users.
- Verified facts, assumptions, and unknowns.
- Options and relevant legal/technical constraints.
- Benefits, lifecycle cost, dependencies, and risk of each option.
- Recommendation and rationale.
- Required approvals and evidence of success.
- Conditions, limitations, and date/event for review.

## 3. Worksheet: requirement to evidence

| Prompt | Example for practice |
|---|---|
| Requirement | An officer may access only cases within their authorized responsibility |
| Risk | Unauthorized access to another unit's applicants |
| Control | Server-side authorization using approved role and case scope |
| Implementation evidence | Reviewed rules/configuration and approved permission mapping |
| Verification | Positive and negative access tests, including cross-unit cases |
| Operating evidence | Appropriate access review and meaningful protected audit records |
| Accountability | Service/data owner and responsible technical/security roles |

This is illustrative. Actual authorization can require additional conditions, exceptions, and review.

## 4. Worksheet: implementation readiness review

- What exact version, schema, configuration, and dependencies will change?
- Who approves the change and who may stop it?
- Which requirements and critical failure paths were tested?
- Was migration rehearsed and reconciled?
- Can application and database recovery work together?
- Are support, monitoring, security, and training ready?
- What are success/failure thresholds and rollback/forward-fix triggers?
- Who verifies service behavior and informs affected users?

## 5. Worksheet: backup and recovery exercise

- Service/datasets and affected dependencies.
- Approved RTO/RPO and their measurement definitions.
- Selected backup, recovery point, key/access requirements, and isolated target.
- Restoration steps and responsible operators.
- Technical integrity checks and business reconciliation.
- Safe handling of outbound integrations and scheduled jobs.
- Measured recovery results and unresolved limitations.
- Corrective owners, dates, and required retest.

## 6. Worksheet: monitoring/detection design

- Failure/threat scenario and affected service.
- Telemetry sources and expected normal behavior.
- Signal/logic and known blind spots.
- Severity, service impact, and routing owner.
- Investigation query and response runbook.
- Safe test showing whether the alert reaches the responder.
- False-positive review and rule maintenance ownership.

## 7. Worksheet: incident record

- Detection time, source, severity, and initial evidence.
- Verified affected scope and current uncertainty.
- Incident lead, technical responders, business owner, and security/privacy contacts.
- Timeline of decisions and containment/restoration actions.
- Evidence handling and communication record.
- Service/data recovery verification.
- Root causes and contributing factors, with evidence.
- Corrective actions, owners, dates, and closure verification.

## 8. Worksheet: evaluation report

- Original problem, expected benefit, and baseline.
- Delivered scope and acceptance result.
- Measured outcomes and measurement limitations.
- Security/reliability/data-quality observations.
- User feedback and accessibility/usability issues.
- Operating cost/support burden and supplier concerns.
- Remaining risks and prioritized improvement actions.

## 9. Mock interview expansion

| Question | Strong answer anchors |
|---|---|
| Which framework would you choose? | Start from the problem; distinguish governance, architecture, service, risk, assurance |
| What does TOGAF contribute to delivery? | Stakeholders, baseline/target, gaps, roadmap, implementation governance |
| What does COBIT add beyond technical procedures? | Accountability, objectives, oversight, evidence, organizational alignment |
| How do you plan information-system development? | Mandate, requirements, options, risk, scope, acceptance, operating readiness |
| How do you evaluate an implemented system? | Baseline, criteria, user outcomes, reliability, security, cost, improvement |
| How would you advise on a security weakness? | Evidence, impact, options, owner, proportionate treatment, verification |
| Why test recovery if backups succeed? | Recoverability, dependencies, integrity, actual RTO/RPO, key availability |
| How does monitoring become useful detection? | Scenario, signal, context, alert owner, tested response |
| Does ISO 42001 certification prove AI accuracy? | Management-system scope differs from use-case performance/impact evaluation |
| Does a foreign law automatically apply here? | Jurisdiction, activity, actor, data flows, contracts, legal applicability |

## 10. Suggested study progression

- **Foundation:** chapter 12, then understand one example in each of 13–17.
- **Delivery:** chapters 20–22; practice readiness, recovery, and response worksheets.
- **Standards:** chapter 18; identify purpose and limitations without memorizing every clause.
- **International context:** chapter 19; practice scope analysis rather than asserting universal obligations.
- **Evidence:** turn a genuine banking example into a short explanation using these prompts.
- **Deepening:** use chapter 24's official guides for your weak areas and the actual vacancy's priorities.

Return to [original interview questions](08-technical-interview.md) or [the full source directory](24-framework-and-guide-sources.md).
