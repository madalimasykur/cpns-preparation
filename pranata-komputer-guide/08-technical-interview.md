# 08. Technical Interview Questions and Answer Keywords

[Previous: interview preparation](07-interview-preparation.md) | [Index](README.md) | [Next: behavioral scenarios](09-behavioral-interview.md)

Practice questions, not an official question bank. Tailor depth to the announced position. The points below are engineering answer guidance; consult [technical and regulatory sources](11-sources.md) for further study.

## 1. How would you develop a government information system?

- Clarify mandate, users, current workflow, service owner, and problem.
- Check existing/shared solutions and integration needs.
- Agree requirements, privacy/security constraints, and acceptance criteria.
- Design, implement, review, and test proportionately.
- Plan migration, controlled release, rollback, operation, and handover.
- Verify outcomes with users and service measurements.
- Keywords: **service need, reuse, secure SDLC, acceptance, maintainability**.

## 2. A public-service application is unavailable. What do you do?

- Establish scope, severity, affected users, and incident coordination.
- Review monitoring, dependencies, and recent changes.
- Restore safely using approved mitigation, rollback, or failover.
- Preserve evidence and communicate impact and progress.
- Verify end-to-end service, then analyze causes and follow-up actions.
- Keywords: **impact, triage, restoration, evidence, communication, RCA**.

## 3. A database query is slow. How do you investigate?

- Reproduce and measure the relevant workload.
- Inspect execution plan, rows, indexes, joins, locking, and I/O.
- Identify the bottleneck before selecting a change.
- Test realistic data and concurrency; consider write/storage costs of indexes.
- Compare before/after behavior and monitor after release.
- Keywords: **baseline, query plan, selectivity, locking, verification**.

## 4. How do you protect personal data?

- Establish purpose, authority/legal basis, classification, and minimum required data.
- Restrict access, secure transmission/storage, manage keys, and redact logs.
- Define retention/deletion and controlled sharing.
- Test controls and follow applicable incident/escalation procedures.
- Keywords: **purpose limitation, minimization, least privilege, retention, auditability**.
- Do not state that consent is always the only lawful basis.

## 5. How do authentication and authorization differ?

- Authentication establishes identity; authorization determines permitted actions/resources.
- Check permissions on the server for each relevant operation and object.
- Test cross-user access and privilege escalation.
- Keywords: **identity, permission, object-level checks, deny by default**.

## 6. How would you prevent duplicate processing?

- Identify business uniqueness and transaction boundaries.
- Use appropriate unique constraints and idempotency mechanisms.
- Handle retries and concurrent requests; persist reliable processing state.
- Reconcile downstream effects and define recovery for partial failure.
- Keywords: **idempotency, uniqueness, atomicity, concurrency, reconciliation**.
- Avoid claiming a retry alone guarantees exactly-once effects.

## 7. Two systems produce different report totals. What next?

- Confirm definitions, period/timezone, cutoff, filters, status, and source.
- Compare identifiers, duplicates, missing records, and transformation rules.
- Reconcile differences; obtain business-owner agreement before correction.
- Document lineage and preventive validation.
- Keywords: **semantic consistency, reconciliation, traceability, data ownership**.

## 8. What is the difference between backup and disaster recovery?

- Backup creates recoverable copies; disaster recovery coordinates restoration of services and dependencies.
- Agree RPO/RTO based on service needs.
- Test restoration, credentials/keys, configuration, network, and dependency readiness.
- Keywords: **recoverability, RPO, RTO, restore test, dependencies**.

## 9. How do you deploy a risky change?

- Evaluate impact, review approvals, and verify tests and compatibility.
- Define release window, observability, rollback triggers, and recovery steps.
- Use a staged approach when appropriate to the environment.
- Verify service behavior and data after release.
- Keywords: **risk assessment, controlled change, rollback, verification**.

## 10. How would you modernize a legacy application?

- Map services, dependencies, data, support status, and failure risks.
- Compare remediation, incremental replacement, and migration options.
- Prioritize value and risk; preserve continuity and data integrity.
- Validate cutover and retain an appropriate recovery path.
- Keywords: **assessment, incremental change, migration, continuity, lifecycle cost**.

## 11. When would you choose microservices?

- Start from domain boundaries, independent delivery needs, scale, and team capacity.
- Evaluate network failure, consistency, observability, security, and operating costs.
- Choose the simplest architecture that meets requirements.
- Keywords: **tradeoffs, operational capability, domain boundaries, maintainability**.

## 12. What should an audit trail capture?

- Actor, action, target, timestamp, outcome, and appropriate correlation/context.
- Integrity/access protection and retention appropriate to requirements.
- Avoid secrets and unnecessary sensitive payloads.
- Distinguish business/security audit records from verbose debugging.
- Keywords: **accountability, traceability, integrity, data minimization**.

## 13. How do you turn a regulation into an IT control?

- Confirm applicability and exact requirement with responsible stakeholders.
- Map the obligation to risks, processes, systems, and owners.
- Define the control and operating procedure.
- Verify design and operation using evidence; remediate gaps.
- Keywords: **applicability, obligation, control, owner, evidence, review**.

## 14. What is SPBE, and how would you support it?

- Explain technology-enabled government services and administration.
- Link service processes, data, applications, infrastructure, and security.
- Support interoperability, service improvement, and sustainable operation.
- Keywords: **institutional objectives, integrated services, architecture, governance**.
- Use [R5–R7](11-sources.md) rather than a purely commercial digital-transformation definition.

## 15. How would you work with an IT vendor?

- Define requirements and measurable acceptance criteria.
- Review technical deliverables, licensing, security, operational access, and handover terms.
- Test deliverables and track defects through authorized channels.
- Build institutional knowledge and an exit/continuity approach where relevant.
- Keywords: **acceptance, evidence, ownership, handover, continuity**.

## 16. How do you prioritize limited IT resources?

- Compare public/service impact, security risk, urgency, dependencies, effort, and obligations.
- Agree priorities with the authorized owner.
- Document tradeoffs and residual risks.
- Reassess using evidence as circumstances change.
- Keywords: **risk-based prioritization, service criticality, transparency**.

## 17. Explain governance versus management.

- Governance establishes direction, oversight, and accountability.
- Management plans, implements, and operates within that direction.
- Give an example: deciding service-risk tolerance versus implementing and operating recovery controls.
- Keywords: **decision rights, oversight, execution, accountability**.

## 18. How do you respond to a suspected data leak?

- Activate the authorized incident process; assess and contain exposure.
- Preserve logs/evidence and restrict further access safely.
- Coordinate security, management, privacy/legal, and relevant service owners.
- Let authorized roles determine required notifications and external communication.
- Verify recovery and implement preventive measures.
- Keywords: **containment, evidence preservation, escalation, legal obligations**.

## 19. What makes an IT output complete?

- Meets agreed needs and acceptance criteria.
- Has appropriate test evidence, documentation, and approved deployment/operation arrangements.
- Can be maintained by the institution.
- Has an honest record of remaining limitations.
- Keywords: **usable output, verification, handover, accountability**.
- Relate this to R1 Articles 8–9 and current performance rules.

## 20. How do you know an improvement succeeded?

- Choose a baseline and a metric reflecting the original problem.
- Examples: fewer failed requests, shorter processing time, fewer reconciliation exceptions, successful restore testing.
- Check unintended consequences and user outcomes.
- Report measured results and limitations.
- Keywords: **baseline, outcome, measurement, verification**.

## Follow-up questions to rehearse for every answer

- What assumptions are you making?
- What would you check first, and why?
- What could go wrong with your proposed action?
- Who has authority to approve it?
- What evidence would show it worked?
- What would change if time, staffing, or budget were limited?

Continue with [behavioral and ethical scenarios](09-behavioral-interview.md).

## Advanced framework and lifecycle questions

Continue with the [integrated workbook's mock interview questions](23-integrated-practice-workbook.md). The [advanced governance map](12-governance-and-management-map.md) links each domain to its frameworks, workflows, outputs, and interview prompts.
