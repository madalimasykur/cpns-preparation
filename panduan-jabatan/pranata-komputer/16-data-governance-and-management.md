# 16. Data Governance and Data Management

[Previous: audit](15-it-audit-and-assurance.md) | [Index](README.md) | [Next: risk](17-it-risk-management.md)

## 1. Governance and management responsibilities

- Data governance defines ownership, decision rights, policy, definitions, quality expectations, access rules, and issue escalation.
- Data management carries out the lifecycle work needed to collect, model, store, protect, integrate, use, retain, and dispose of data.
- Database administration is one component; it does not establish who may decide a record's business meaning.
- Distinguish business/data owner, steward, technical custodian, system owner, and privacy/security responsibilities; actual titles vary.

**R1 connection:** Articles 7–9 include models, integration, metadata/taxonomy-related work, database operations, backup/recovery, access, classification, quality-related activities, and other data work distributed by level.

## 2. Frameworks and sources

- **DAMA-DMBOK:** a body of knowledge spanning governance, architecture, modeling, storage/operations, security, integration/interoperability, documents/content, reference/master data, warehousing/BI, metadata, and quality. Study relationships between these disciplines rather than treating the book as a database manual. [DAMA overview](https://dama.org/about-dama/what-is-data-management/).
- **DMBOK edition:** use the revised second-edition material where applicable; development of a third edition does not automatically make a draft the required reference. [DAMA revised material](https://dama.org/dmbok2r-infographics/).
- **DCAM:** a capability-assessment reference useful for evaluating an organizational data-management program and evidence of its operation. Verify the edition and licensed material. [Official framework training](https://edmcouncil.org/trainings/the-dcam-framework-v2-2-on-demand-elearning-training-with-certification/).
- **Satu Data Indonesia:** prioritize the applicable national governance requirements; see [R7](11-sources.md).
- **BCBS 239:** useful banking context for risk-data aggregation/reporting, not an automatic obligation for every public-sector dataset. [BIS principles](https://www.bis.org/publ/bcbs239.htm).

## 3. Practical data-governance setup

1. Identify critical datasets and the services/decisions relying on them.
2. Assign accountable owners and operational stewardship.
3. Agree terms, identifiers, authoritative sources, metadata, and sharing purposes.
4. Define classifications, access, lawful processing, retention, and deletion responsibilities.
5. Establish quality checks and reconciliation thresholds based on use.
6. Record source-to-target lineage and transformations.
7. Implement issue handling with accountable correction and traceable approvals.
8. Monitor quality and changes; review downstream impact before modifying definitions or schemas.

## 4. Data-quality examples

| Dimension | Example check | Important qualification |
|---|---|---|
| Completeness | Required service fields present | Collect only fields actually needed |
| Validity | Values match defined format/domain | Valid format does not prove factual accuracy |
| Uniqueness | No unintended duplicate business identity | Define legitimate exceptions |
| Consistency | Status agrees across related records | Agree the authoritative definition |
| Timeliness | Data refreshed before a reporting cutoff | State timezone and source latency |
| Accuracy | Verified against an authoritative source/process | Requires more than a regex |

## 5. Data integration and processing guide

- Define contracts: source/target semantics, schema, types, identifiers, classification, and version.
- Validate inputs and preserve relevant processing lineage.
- Handle duplicates, retries, late data, partial failures, and correction events.
- Reconcile expected versus actual records and totals.
- Protect credentials, transfers, staging data, and logs.
- Record exceptions and assign owners rather than silently discarding errors.
- Verify downstream reports after deployment or backfill.

## 6. Deliverables

- Data inventory/catalogue and business glossary.
- Ownership/stewardship matrix.
- Data model and dictionary.
- Source-to-target mapping and lineage description.
- Classification/access matrix and retention rules.
- Quality rule register, dashboard, and exception log.
- Reconciliation and recovery results.

These are suggested engineering/governance artifacts; exact statutory outputs depend on the assigned activity.

## 7. Banking example and interview prompts

- Two reports disagree: compare definitions, cutoffs, timezones, status filters, duplicates, and transformations before changing code.
- A data owner decides the legitimate definition with the appropriate stakeholders; an engineer implements and tests the agreed rule.
- Backup restoration needs business consistency checks, not merely proof that the database process starts.
- Interview: “How does governance differ from DB administration?” Keywords: **accountability, definition, policy, implementation**.
- Interview: “Why is an API insufficient for interoperability?” Keywords: **shared meaning, identifiers, schema, authority, quality**.

Further reading: [D1–D3](24-framework-and-guide-sources.md), [recovery](21-operations-backup-and-disaster-recovery.md), [privacy standards](18-iso-security-privacy-and-ai.md).
