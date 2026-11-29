# 12. IT Governance and Management: The Overall Map

[Index](README.md) | [Next: enterprise IT](13-enterprise-it-and-architecture.md)

## 1. Connection to the supplied regulation

PermenPANRB 32/2020 Article 7(2)(a) groups five subareas under **tata kelola dan tata laksana teknologi informasi**: IT enterprise, IT service management, data management, IT audit, and IT risk management. Articles 8–9 distribute activities and outputs by level. See [official duty mapping](02-duties-and-deliverables.md).

The frameworks below are learning and implementation references. Their inclusion here does not mean the regulation mandates every framework, certification, or artifact.

## 2. Governance versus management

- **Governance:** establish direction, accountability, decision rights, oversight, and acceptable risk in pursuing institutional objectives.
- **Management:** plan, implement, operate, measure, and improve activities within that direction.
- **Tata laksana**, in this guide, emphasizes the arrangements and processes through which work is carried out. It is not reduced to routine operations alone.
- A governing body may decide which outcomes and risks are acceptable; managers organize delivery; engineers implement controls; assurance functions evaluate evidence.

| Question | Main discipline | Useful references | Start here |
|---|---|---|---|
| Why invest, who decides, and who is accountable? | Enterprise IT governance | COBIT; ISO/IEC 38500 | [Enterprise](13-enterprise-it-and-architecture.md) |
| How should services and technology fit together? | Enterprise architecture | TOGAF; ArchiMate; SPBE architecture | [Enterprise](13-enterprise-it-and-architecture.md) |
| How do we deliver and improve ongoing services? | Service management | ITIL; ISO/IEC 20000-1 | [ITSM](14-it-service-management.md) |
| Can data be understood, trusted, protected, and reused? | Data management/governance | DAMA-DMBOK; DCAM; Satu Data | [Data](16-data-governance-and-management.md) |
| What uncertainty could prevent our objectives? | Risk management | ISO 31000; ISO/IEC 27005; COSO ERM | [Risk](17-it-risk-management.md) |
| Are controls suitable and actually operating? | Audit and assurance | ITAF; IIA Standards; ISO 19011 | [Audit](15-it-audit-and-assurance.md) |
| How do we deliver a bounded change? | Project and system lifecycle | PMBOK; Scrum; SSDF | [Delivery](20-project-management-and-system-lifecycle.md) |
| How do we sustain and recover a service? | Operations and continuity | SRE; ISO 22301; NIST contingency guidance | [Operations](21-operations-backup-and-disaster-recovery.md) |
| How do we test security and respond to threats? | Security engineering and response | ASVS; WSTG; NIST guidance | [Security practice](22-security-testing-monitoring-and-response.md) |

## 3. Different kinds of authority

- **Law/regulation:** mandatory when the legal scope covers the organization/activity.
- **Management-system standard:** specifies requirements for a scoped management system; examples include ISO/IEC 27001 and 42001.
- **Guidance standard/framework:** structures decisions or activities; examples include ISO 31000, TOGAF, and COBIT.
- **Professional assurance framework:** supports professional audit conduct and evidence-based conclusions.
- **Industry/contractual requirement:** may be imposed through participation or contract; PCI DSS is an important example.
- **Internal policy/procedure:** governs authorized organizational work and must remain consistent with applicable law.

ISO standards are international standards, not inherently foreign legislation. NIST publications do not automatically become Indonesian legal requirements.

## 4. Combine frameworks around one service

Illustrative service: a government licensing application.

1. Define the public-service outcome, owner, funding, and acceptable risk.
2. Map the workflow, data, applications, infrastructure, and security dependencies.
3. Define data ownership, quality rules, access, and retention.
4. Deliver changes with requirements, tests, approvals, and migration controls.
5. Establish service support, monitoring, recovery, and escalation.
6. Evaluate performance and obtain proportionate independent assurance.
7. Improve using incidents, user feedback, audit findings, and changing obligations.

This sequence is an original teaching workflow, not a prescribed combined-framework methodology.

## 5. Certification distinctions

- Organizational management-system certification has a defined scope and period; inspect the actual certificate and audit arrangements.
- A personal training certificate demonstrates a different kind of achievement from organizational certification.
- Certification does not prove every system is secure or every law is satisfied.
- ISO develops standards; certification is conducted by certification bodies, not granted by ISO itself.
- Guidance standards such as ISO 31000 and ISO 19011 are not requirements standards for certifying an organization's risk/audit management system.
- Learn the methods before deciding whether a paid credential is relevant to a vacancy.

## 6. Reading route

- Start with this map, then the five domain chapters 13–17.
- Read [standards and AI](18-iso-security-privacy-and-ai.md) and [foreign rules](19-international-rules-and-assurance.md).
- Apply them through chapters 20–23.
- Use the [annotated source directory](24-framework-and-guide-sources.md) for verified publisher links, edition notes, and access limitations.
