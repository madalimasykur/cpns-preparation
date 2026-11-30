# 21. Operations, Backup, Data Recovery, and Disaster Recovery

[Previous: delivery](20-project-management-and-system-lifecycle.md) | [Index](README.md) | [Next: security testing/response](22-security-testing-monitoring-and-response.md)

## 1. Essential distinctions

| Term | Purpose | Important boundary |
|---|---|---|
| Operations | Sustain a usable service | Includes ownership, support, capacity, maintenance, change |
| Backup | Preserve recoverable copies | A completed job does not prove a usable restore |
| Data recovery | Restore valid data to a required point | Requires integrity and application consistency checks |
| High availability | Reduce interruption through redundancy | Can replicate corruption or malicious deletion |
| Disaster recovery | Restore IT services after major disruption | Includes infrastructure, identities, keys, dependencies, people |
| Business continuity | Continue priority organizational activities | Includes people, facilities, manual alternatives, suppliers |
| Incident response | Coordinate handling of incidents | Cybersecurity response may require evidence preservation/containment |

## 2. Guides to use

- [ISO 22301](https://www.iso.org/standard/75106.html): business continuity management system requirements.
- [NIST SP 800-34 Rev. 1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final): contingency-planning reference originally written for US federal information systems; adapt its context rather than importing US mandates.
- [Google SRE books](https://sre.google/books/): freely available practical reliability reading, including monitoring and incident-related practices.
- [PostgreSQL backup/restore documentation](https://www.postgresql.org/docs/current/backup.html): concrete database learning; match the version in use.
- ITIL/20000 support service ownership and coordination; NIST incident guidance supports cyber incidents.

## 3. Operations setup guide

1. Inventory service owners, components, dependencies, critical schedules, and suppliers.
2. Define support coverage, escalation, access, and authorized changes.
3. Establish baseline service measures, capacity, and health checks.
4. Maintain patching, certificate/license renewal, secrets rotation, and configuration records.
5. Document routine tasks and failure runbooks.
6. Verify backup/recovery arrangements and periodically exercise relevant scenarios.
7. Review recurring incidents, operational toil, and improvement priorities.

These are original operational recommendations, not a universal required schedule.

## 4. Set recovery objectives from impact

- Perform a business/service impact assessment: what fails, who is affected, and how impact grows over time?
- **RTO:** target time to restore the service to the agreed level.
- **RPO:** target recoverable data point, expressing a tolerated data-loss window in time.
- Define what starts/stops the recovery timer and which service state counts as restored.
- Recovery priorities must account for shared dependencies and the order of restoration.
- Validate objectives through exercises and actual capability; do not assume “daily backup” proves every recovery objective is met.

Example: with a two-hour RPO, a successful nightly backup alone leaves an excessive recovery gap unless another verified mechanism provides sufficiently recent recoverable data. A standby replica needs independent protection against corruption/deletion.

## 5. Backup design checklist

- Identify databases, files, configuration, infrastructure definitions, certificates, keys, and identity dependencies.
- Select full/incremental/log-based methods appropriate to the platform.
- Define frequency, retention, isolation, access controls, encryption, and key recovery.
- Consider separate failure domains and protection against account compromise/ransomware.
- Monitor failures, unexpected size/duration changes, and missing recovery points.
- Ensure authorized people can recover even when the primary environment is unavailable.
- Test restoration and record achieved recovery time, data point, and consistency.

## 6. Data-restoration exercise guide

1. Authorize scope, target recovery point, environment, and handling of sensitive data.
2. Verify backup provenance and required dependencies/keys.
3. Restore to an isolated suitable environment.
4. Validate database integrity and application/schema compatibility.
5. Reconcile representative counts, identifiers, business totals, and cross-system state.
6. Verify access, essential workflows, scheduled jobs, and integrations safely.
7. Record achieved RTO/RPO, limitations, failures, and corrective owners.
8. Clean up test copies according to approved data-handling rules.

A real recovery may require suspending outbound jobs to avoid duplicate notifications or transactions.

## 7. Disaster recovery plan contents

- Activation criteria and decision authority.
- Contacts, roles, access, supplier support, and communications.
- Dependency map and prioritized recovery sequence.
- Infrastructure provisioning and configuration recovery.
- Identity, secrets, keys, network, DNS, certificate, and database recovery.
- Application restoration, reconciliation, verification, and user acceptance.
- Alternate service/manual arrangements where approved.
- Failback plan and checks against split-brain or divergent writes.
- Exercise records, unresolved gaps, and plan maintenance ownership.

## 8. Exercise types

- **Tabletop:** discuss decisions and dependencies.
- **Component restore:** prove recoverability of a backup or component.
- **Integrated recovery:** restore a meaningful service path and verify dependencies.
- **Failover/failback:** exercise transitions under an approved safe plan.
- Define risk controls and success criteria appropriate to each exercise; a tabletop is not evidence of a measured full technical recovery.

## 9. Monitoring and evaluation

- Service availability, latency, failures, and actual user-workflow success.
- Saturation/capacity, storage growth, queues, scheduled jobs, and certificate expiry.
- Backup completion, recovery-point freshness, restore-test success, and remediation age.
- Verify the meaning of a dashboard and the action required by an alert.
- Avoid measuring success only by infrastructure uptime while users cannot complete service requests.

Interview prompts: “Why isn't replication a backup?” “How do you prove recovery works?” “How are RTO and RPO different?” Keywords: **impact, dependencies, isolation, consistency, exercised capability, failback**.

Related: [security incidents](22-security-testing-monitoring-and-response.md), [risk ownership](17-it-risk-management.md), [restore worksheet](23-integrated-practice-workbook.md).
