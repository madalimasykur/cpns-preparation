# 14. IT Service Management

[Previous: enterprise](13-enterprise-it-and-architecture.md) | [Index](README.md) | [Next: audit](15-it-audit-and-assurance.md)

## 1. Purpose and scope

IT service management connects the technology team with the people relying on a service. It defines what is offered, who owns it, how support works, what performance matters, and how changes and improvements are controlled.

**R1 connection:** Article 7; Articles 8–9 include service catalogue/request activities at Ahli Pertama and broader service planning, change, incident, and related activities at other levels. Your responsibilities follow assigned authority.

## 2. Frameworks and standards

- **ITIL:** practical service/product management guidance. PeopleCert currently publishes **Version 5**; study ITIL 4 only with an explicit edition label when a syllabus or workplace uses it. [Qualification framework](https://www.peoplecert.org/Frameworks-Professionals/ITIL-framework).
- **ISO/IEC 20000-1:2018:** requirements for a service management system. Use the scoped system requirements to structure responsibility, delivery, evaluation, and improvement. [ISO record](https://www.iso.org/standard/70636.html).
- **COBIT:** connect service activities to organizational objectives and oversight; it does not replace service operating procedures.
- **SRE:** engineering practices can support measurable reliability and automation within the service model; see [operations](21-operations-backup-and-disaster-recovery.md).

## 3. Distinguish the work items

| Item | Example | Main goal |
|---|---|---|
| Service request | A new approved user account | Fulfil an agreed request |
| Incident | Users cannot submit applications | Restore acceptable service |
| Problem | Repeated failures from resource exhaustion | Understand/control underlying causes |
| Change | Modify connection-pool settings | Make a controlled alteration |
| Release | Make an approved feature available | Coordinate availability/use |
| Deployment | Install a new application build | Move components into an environment |
| Event | Disk usage crossed a threshold | Observe a relevant state change |

A technical event is not automatically an incident; a successful deployment is not automatically a successful release.

## 4. Practical service setup guide

1. Identify service users, owner, technical/support teams, suppliers, and dependencies.
2. Create a clear catalogue entry: purpose, request channels, hours, access, support, and limitations.
3. Define impact/urgency criteria and escalation responsibilities.
4. Agree service measures and achievable objectives.
5. Establish request, incident, problem, change, and knowledge workflows appropriate to scale.
6. Verify monitoring, backup, restore, access, and support readiness.
7. Review outcomes and recurring issues with service stakeholders.

This is an original implementation guide; it is not a verbatim ITIL practice description.

## 5. Measurement guide

- **SLI:** the actual measure, such as successful submissions divided by eligible attempts.
- **SLO:** the target for that measure over a defined period.
- **SLA:** the agreed service commitments and responsibilities.
- Define the measurement boundary, source, exclusions, and reporting period.
- Evaluate user impact: a healthy server does not prove a user can complete the service.
- Treat response time, resolution time, restoration time, and closure time as distinct measures.
- Avoid improving ticket closure statistics by closing unresolved user problems.

## 6. Operational documents

- Catalogue and ownership list.
- Support and escalation matrix.
- Incident timeline and problem investigation record.
- Change request with risk, tests, approvals, rollback, and verification.
- Knowledge article/runbook.
- Dependency/configuration records proportionate to service needs.
- Service review with outcomes, recurring issues, risks, and improvement actions.

## 7. Example: recurring slow report generation

- Incident handling restores acceptable access or offers an authorized temporary alternative.
- Problem investigation identifies the recurrent data/query/capacity cause.
- A controlled change implements and tests a solution.
- Monitoring measures completion time and failures after deployment.
- The service review checks whether user delays actually decreased.

## 8. Study and interview prompts

- Explain incident versus problem without using the words interchangeably.
- Explain why a service catalogue is more than a list of servers.
- Describe the approval and verification needed for an emergency change.
- Identify the user journey your SLI represents.
- Keywords: **service value, ownership, restoration, controlled change, continual improvement**.

Official reading and access notes: [F4–F5 and O1](24-framework-and-guide-sources.md).
