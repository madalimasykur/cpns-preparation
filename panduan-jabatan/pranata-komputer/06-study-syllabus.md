# 06. Study Syllabus and Learning Resources

[Previous: motivation](05-motivation-outline.md) | [Index](README.md) | [Next: interview preparation](07-interview-preparation.md)

## 1. Prioritization

- **P1:** essential baseline for understanding the role and explaining your engineering experience.
- **P2:** broaden technical readiness after P1; raise priority if emphasized in the vacancy.
- **P3:** specialize according to placement and official material.
- These priorities are preparation advice, not official exam weights.
- The vacancy's official material and applicable BPS competency documents take precedence.

## 2. Role, ASN responsibilities, and government context — P1

**Know:**

- Pranata Komputer definition, categories, levels, three duty groups, and representative outputs.
- Difference between a functional profession, organizational authority, and an assigned project role.
- ASN functions: implementing public policy, public service, and national cohesion; see R8.
- BerAKHLAK: **Berorientasi Pelayanan, Akuntabel, Kompeten, Harmonis, Loyal, Adaptif, Kolaboratif**; relate each to observable behavior.
- Integrity, neutrality, confidentiality, and accountability.
- Difference between CPNS recruitment, PPPK recruitment, and professional competency assessment after appointment.
- Performance-based credit administration versus historical activity-credit tables.

**Practice:** explain the role in 90 seconds and connect an actual engineering example to two ASN values.

**Sources:** R1–R4, R8, R9, and the actual institution's mandate and announcement.

## 3. SPBE and enterprise architecture — P1

**Know:**

- SPBE as government administration using ICT to provide services.
- Relationship between institutional objectives, business/service processes, data, applications, infrastructure, and security.
- Current-state assessment, target state, gaps, roadmap, dependencies, and service ownership.
- Reuse, interoperability, shared services, accessibility, and avoiding unnecessary duplication.
- Architecture as a decision tool rather than merely a system diagram.

**Practice:** explain why a new application may be less appropriate than improving an existing service or integrating data.

**Sources:** R5 and R6. R6's architecture attachment concerns 2020–2024; verify the applicable current architecture before treating it as a present roadmap.

## 4. Software engineering and information systems — P1

**Know:**

- Requirements, business rules, acceptance criteria, and nonfunctional requirements.
- SDLC: analysis, design, development, verification, deployment, operation, and maintenance.
- Data structures, algorithmic reasoning, modularity, interfaces, and error handling.
- API design, authentication/authorization boundaries, validation, pagination, compatibility, and error semantics.
- Transactions, concurrency, duplicate processing, retries, timeout budgets, and idempotency.
- Unit, integration, system, acceptance, regression, and security testing: purpose and appropriate boundaries.
- Git review workflow, release traceability, configuration/secrets separation, rollback, and deployment verification.
- Monolith versus distributed architecture: operational cost and actual requirements.

**Practice:** design a simple public-service request API with authorization, audit events, retries, and failure recovery.

**Sources:** T1 for security requirements; T2 for data behavior; R1 for professional scope. Use official documentation for your actual programming language and platform.

## 5. Databases and data quality — P1

**Know:**

- Relational modeling, keys, constraints, normalization, and appropriate denormalization.
- SQL filtering, joins, aggregation, subqueries, null behavior, and transaction boundaries.
- ACID, isolation, locking, concurrency, and deadlocks.
- Index tradeoffs, query plans, selectivity, and avoiding unbounded queries.
- Migration safety, backfill validation, rollback/forward-fix choices, and deployment order.
- Quality dimensions: accuracy, completeness, consistency, timeliness, validity, and uniqueness.
- Reconciliation, lineage, metadata, data ownership, retention, and classification.
- Backup verification and restore testing.

**Practice:** explain a duplicate-record incident, an inconsistent report total, and a slow query using distinct diagnostic steps.

**Sources:** T2, R1, R7. PostgreSQL is a concrete learning tool, not a prescribed government database.

## 6. Security, privacy, and incident handling — P1

**Know:**

- Confidentiality, integrity, availability; threat, vulnerability, likelihood, impact, and risk.
- Authentication versus authorization; least privilege; role-based access; separation of duties.
- Secure session handling, input validation, parameterized queries, output encoding, and server-side authorization.
- Encryption in transit/at rest, key management, password hashing, and secrets rotation.
- Audit trails versus diagnostic logs; avoid recording credentials and unnecessary personal data.
- Privacy purpose, legal basis, minimization, retention, and controlled disclosure.
- Incident assessment, containment, evidence preservation, recovery, communication, and improvement.
- Escalation to the institution's authorized security/privacy roles; apply the relevant legal notification rules rather than improvising deadlines or recipients.

**Practice:** respond to suspected unauthorized access without destroying evidence or exposing affected information.

**Sources:** R10, R11, T1, T3. Use current legal texts and institutional procedures for exact privacy obligations.

## 7. IT service management and operations — P1

**Know:**

- Service catalogue, service owner, request fulfilment, incident, problem, change, release, and configuration management.
- Incident: restore service; problem: address underlying causes.
- SLA, SLI, SLO: agreement, measurement, and target.
- Availability, latency, error rate, capacity, logs, metrics, and traces.
- Risk-based change approval, emergency changes, rollback triggers, and post-change verification.
- Business continuity, disaster recovery, backup, failover, and restoration.
- RTO: recovery time objective; RPO: tolerable data-loss window expressed in time.

**Practice:** build a short incident runbook and explain why a successful backup job does not prove recoverability.

**Sources:** R1; T3. ITIL is an optional framework reference: use the official edition relevant to your material, and do not assume certification is required.

## 8. Networking, operating systems, and infrastructure — P2

**Know:**

- TCP/IP and OSI concepts; subnetting, routing, VLANs, DNS, DHCP, NAT, firewalls, VPNs, and TLS.
- HTTP request path: name resolution → connection → TLS → proxy/application → database/dependencies.
- Linux processes, permissions, services, filesystems, disk/memory/CPU, and system logs.
- Virtualization and container concepts, image provenance, patching, and resource limits.
- Load balancing, reverse proxies, high availability, capacity, and failure domains.
- Infrastructure inventory, configuration records, and lifecycle support.

**Practice:** explain how you would distinguish a DNS failure, unreachable server, failed TLS negotiation, and application error.

**Sources:** R1 and the official manuals for the actual operating system/network platform. Focus on concepts before vendor-specific commands.

## 9. Governance, risk, audit, and vendor management — P1/P2

**Know:**

- Governance: direction, oversight, accountability; management: planning and running activities within that direction.
- Business/IT alignment, decision rights, policy, standards, procedures, and evidence.
- Risk register: asset/service, risk event, likelihood, impact, controls, owner, treatment, and residual risk.
- Control design versus operating effectiveness.
- Audit scope, criteria, evidence, findings, root cause, remediation, and follow-up.
- Avoid assessing your own work as if you were an independent auditor.
- Vendor deliverables, licensing, institutional access, handover, and technical acceptance criteria.
- Total cost of ownership, maintainability, and dependency risks.

**Practice:** translate a regulatory requirement into a technical control and explain what evidence demonstrates it operates.

**Sources:** R1, R5, R11, T4. COBIT is a supplementary framework; do not memorize a version's terminology as if it were statutory wording.

## 10. Satu Data Indonesia and interoperability — P1

**Know:**

- Standards, metadata, interoperability, reference codes, and master data.
- Consistent definitions across services; an API alone does not solve semantic differences.
- Data producer/owner and applicable governance responsibilities.
- Schema/version management, source-to-target mapping, validation, reconciliation, and lineage.
- Controlled data sharing according to purpose and access authority.

**Practice:** explain why two units can produce different totals from apparently identical records.

**Source:** R7. Link this with [technical questions](08-technical-interview.md).

## 11. Multimedia, spatial data, and specialized areas — P3

**Know if relevant:**

- Multimedia workflow, storyboard, asset formats, compression, accessibility, and testing.
- Spatial data, coordinate/reference systems, projections, attribute data, and thematic maps.
- Specialized data processing according to the institution's services.

**Practice:** identify which of these activities appears in the actual placement, rather than discarding them because your background is backend development.

**Source:** R1 Articles 7–9; then study the official documentation of the assigned tools.

## 12. SKD and selection-format preparation

- Keep a separate preparation track for the SKD areas specified in the current official announcement, commonly described as TWK, TIU, and TKP.
- This guide emphasizes the profession, technical competence, and interview preparation; it is not a complete SKD question bank.
- Confirm timing, thresholds, scoring, additional tests, and permitted materials from the applicable announcement.
- Do not assume an interview exists, or that the same interview format applies to CPNS and PPPK.

**Sources:** R9 and the actual recruitment notice.

## 13. Test your understanding

- Can I explain each P1 topic without relying on acronyms?
- Can I give a concrete example, a failure mode, and a verification method?
- Can I distinguish a legal requirement, a framework recommendation, and an internal procedure?
- Can I connect a technical improvement to a public-service outcome?
- Can I identify the limits of my authority and when to escalate?

See the [source register](11-sources.md) for links and the [four-week plan](10-preparation-plan.md) for sequencing.

## Advanced study guides

- [Enterprise governance and architecture](13-enterprise-it-and-architecture.md): TOGAF, COBIT, ISO 38500.
- [Service management](14-it-service-management.md): ITIL and ISO 20000.
- [Audit](15-it-audit-and-assurance.md), [data](16-data-governance-and-management.md), and [risk](17-it-risk-management.md).
- [Security/privacy/AI standards](18-iso-security-privacy-and-ai.md) and [international rules](19-international-rules-and-assurance.md).
- [Project/system delivery](20-project-management-and-system-lifecycle.md), [operations/recovery](21-operations-backup-and-disaster-recovery.md), [security testing and response](22-security-testing-monitoring-and-response.md).
- [Practical exercises](23-integrated-practice-workbook.md) and [annotated official sources](24-framework-and-guide-sources.md).

The advanced chapters deepen this syllabus; use the vacancy and your demonstrated gaps to set priorities.
