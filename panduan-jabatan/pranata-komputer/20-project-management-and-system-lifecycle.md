# 20. Project Management, Planning, Development, and Implementation

[Previous: international rules](19-international-rules-and-assurance.md) | [Index](README.md) | [Next: operations/recovery](21-operations-backup-and-disaster-recovery.md)

## 1. Distinguish the lifecycles

- A **project** is a bounded change effort with objectives, scope, resources, and accountable decisions.
- A **product/system lifecycle** continues through planning, evolution, operation, and retirement.
- A **service** continues delivering outcomes after a project closes.
- Agile delivery does not remove funding, procurement, access, privacy, security, documentation, or acceptance obligations.

**R1 connection:** system planning/analysis, design, implementation, testing, documentation, and evaluation activities are distributed across levels. Consult Articles 8–9 for exact allocation rather than treating all project roles as Ahli Pertama duties.

## 2. Framework and guide choices

- [PMI PMBOK Guide, Eighth Edition](https://www.pmi.org/standards/pmbok): project-management reference for planning and coordinating delivery, with tailoring to context.
- [Scrum Guide, November 2020](https://scrumguides.org/scrum-guide.html): accountabilities, events, artifacts, and commitments for iterative work; not a complete organizational governance model.
- [NIST SSDF v1.1 / SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final): secure-development practices; distinguish the selected published baseline from any newer drafts on the project page.
- [OWASP ASVS](https://asvs.owasp.org/): security verification requirements.
- [ISO/IEC 25010](https://www.iso.org/standard/78176.html): product-quality-model reference.
- TOGAF links system delivery to institutional architecture; ITIL/20000 links handover to ongoing service management.

## 3. End-to-end delivery guide

The following is an original practical workflow, not a prescribed process from one framework.

| Stage | Core questions | Suggested outputs and review |
|---|---|---|
| Initiation | What problem, users, mandate, owner, benefit? | Brief/charter, scope, stakeholders, success criteria |
| Feasibility | Reuse, enhance, buy, build, integrate, retire? | Options, costs, risks, dependencies, recommendation |
| Requirements | What must happen and under what constraints? | Workflows, rules, acceptance criteria, data/access needs |
| Planning | Who delivers what, when, with which resources? | Work breakdown/backlog, milestones, dependencies, risk register |
| Design | How will the system meet agreed needs? | Architecture, data model, interfaces, threat model, decisions |
| Development | Can changes be reviewed and reproduced? | Source control, review, builds, secure configuration |
| Verification | Does it work under expected and adverse conditions? | Functional/integration/security/performance evidence |
| Implementation | Can we introduce change safely? | Migration, training, deployment, rollback, communications |
| Acceptance | Is the service ready for authorized use? | UAT, agreed limitations, readiness and acceptance records |
| Operation | Who monitors, supports, recovers, and maintains it? | Runbooks, ownership, alerts, recovery, support arrangements |
| Evaluation | Did the intended benefit occur? | Outcome review, defects, lessons, improvement backlog |
| Retirement | How do dependencies and retained data survive? | Decommission plan, retention/export, access/license closure |

## 4. Project control practices

- Define sponsor/service owner, project lead, technical responsibilities, users, approvers, suppliers, and security/privacy roles.
- Maintain scope, assumptions, dependencies, risk/issues, decisions, and changes.
- Compare progress through completed usable outcomes rather than activity counts alone.
- Make cost, resource, schedule, quality, and scope tradeoffs visible.
- Use formal approvals appropriate to procurement and institutional authority.
- Escalate unresolved decisions with options and consequences.
- Keep project closure separate from benefit verification that may occur later.

## 5. Requirements and planning example

Service: an online application workflow.

- Functional: submit, validate, review, request correction, approve/reject, notify, report.
- Nonfunctional: accessibility, latency, availability, data integrity, privacy, security, supportability.
- Rules: permitted status transitions, officer authority, deadlines, source-of-truth data.
- Acceptance: an authorized reviewer can complete a specified workflow; an unauthorized user cannot access another applicant's record.
- Risks: incomplete external data, unstable integration, inadequate capacity, uncertain supplier handover.
- Metrics: completion success, processing time, correction rate, service errors.

These are illustrative requirements, not assumed requirements for a specific institution.

## 6. Secure development and testing

- Identify trust boundaries and misuse scenarios during design.
- Protect repositories, build dependencies, secrets, and release artifacts.
- Validate inputs, enforce server-side permissions, use safe database access, and handle errors appropriately.
- Test business rules, integration contracts, concurrency, retries, partial failures, and migrations.
- Perform security testing proportionate to service risk and authorized scope.
- Retest fixes and retain meaningful evidence.
- Link each material requirement to a verification method; avoid tests that merely repeat implementation.

## 7. Implementation readiness

- Approved version/configuration and change authority.
- Data migration rehearsal and reconciliation.
- Backup plus demonstrated recovery, including schema compatibility.
- Monitoring, alerts, ownership, support, and escalation.
- Capacity and security readiness.
- User training and accessible instructions.
- Rollback/forward-fix criteria and responsible decision maker.
- End-to-end validation and communications after cutover.

Rolling back application binaries may not safely undo a destructive data migration. Plan the database/application sequence explicitly.

## 8. Evaluation and improvement

- Compare outcomes with the baseline and acceptance conditions.
- Review adoption, failure rates, data accuracy, security findings, support demand, and operating costs.
- Distinguish a live system, an accepted deliverable, and a realized benefit.
- Assign improvement actions with owners and verification.

Interview prompts: “How do you plan a system?” “How do you control scope?” “How does Agile coexist with approvals?” Keywords: **value, scope, owner, risk, acceptance, traceability, readiness, benefits**.

Further guides: [source directory P1–P3](24-framework-and-guide-sources.md), [security practice](22-security-testing-monitoring-and-response.md), [workbook](23-integrated-practice-workbook.md).
