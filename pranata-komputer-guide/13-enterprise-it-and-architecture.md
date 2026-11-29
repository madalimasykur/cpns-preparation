# 13. Enterprise IT, Governance, and Architecture

[Previous: overview](12-governance-and-management-map.md) | [Index](README.md) | [Next: ITSM](14-it-service-management.md)

## 1. Meaning of enterprise IT

- The organization-wide system of capabilities, services, people, decisions, information, applications, suppliers, and infrastructure supporting the mandate.
- It includes investment priorities, architecture, ownership, performance, technology lifecycle, and strategic risks.
- Enterprise architecture explains relationships and planned change across these elements.
- A software architecture diagram is one useful view; it does not by itself describe the enterprise.

**R1 connection:** Article 7's IT enterprise subgroup; Article 8 contains different levels of strategy, architecture, governance, measurement, and planning activities. Ahli Pertama contribution must follow actual level and assignment rather than assuming ownership of all strategic decisions.

## 2. TOGAF and ArchiMate

**TOGAF** provides an enterprise architecture approach. The 10th Edition separates fundamental material from contextual Series Guides. **ArchiMate** provides a modeling language that can express architecture views. They serve different purposes and can be used together. [Open Group overview](https://help.opengroup.org/hc/en-us/articles/32726995273362-Understanding-the-TOGAF-Standard), [ArchiMate relationship](https://help.opengroup.org/hc/en-us/articles/32115987894930-How-the-ArchiMate-Language-and-the-TOGAF-Standard-Complement-Each-Other).

Study the Architecture Development Method: scope/vision; business architecture; information-system architectures; technology architecture; solution options; migration planning; implementation governance; architecture change. Requirements remain relevant across the work. Verify detailed phase terminology in the official standard for the edition you use.

**How to study:** start with objectives and stakeholders, then baseline/target/gap/roadmap, then architecture governance. Do not begin by producing every available template.

## 3. COBIT and ISO/IEC 38500

- COBIT supports governance and management of enterprise information and technology. ISACA published **COBIT 7 on 19 November 2026**; do not label COBIT 2019 as the latest edition. [Publisher announcement](https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-updated-cobit-7-with-enhanced-assessment-model-and-modern-digital-platform).
- For **COBIT 2019-specific** study, recognize EDM, APO, BAI, DSS, and MEA as its governance/management domain groupings. Keep their terminology and mappings tied to that edition. [ISACA explanation](https://www.isaca.org/resources/news-and-trends/industry-news/2019/employing-cobit-2019-for-enterprise-governance-strategy).
- ISO/IEC **38500:2024** provides guidance for governing bodies and supporters on organizational use of IT. It is a governance reference rather than an engineering implementation checklist. [ISO record](https://www.iso.org/standard/81684.html).

## 4. Practical enterprise planning guide

Original application example, not a TOGAF/COBIT checklist:

1. **Mandate:** identify statutory services, users, service pain points, and decision makers.
2. **Capabilities:** describe what the institution needs to do, independent of current software products.
3. **Baseline:** inventory services, applications, data flows, technology, contracts, and owners.
4. **Constraints:** record security/privacy obligations, budget, skills, deadlines, and support risks.
5. **Target:** describe a feasible desired capability and supporting architecture.
6. **Options:** compare reuse, integration, enhancement, replacement, and retirement.
7. **Roadmap:** sequence work by dependencies, value, risk, and operating readiness.
8. **Governance:** define approvals, architecture review, exceptions, and reporting.
9. **Evaluation:** compare delivered outcomes with the original service problem.

## 5. Useful deliverables

| Artifact | Why it matters | Useful contents |
|---|---|---|
| Capability/service map | Connects technology to the mandate | Service, users, owner, criticality |
| Application portfolio | Supports investment and retirement | Owner, purpose, cost, dependencies, support status |
| Architecture views | Reveals dependencies and design decisions | Processes, data flows, interfaces, security boundaries |
| Options appraisal | Makes tradeoffs reviewable | Benefits, costs, risks, assumptions |
| Roadmap | Sequences feasible change | Work packages, dependencies, milestones, measures |
| Decision/exception record | Preserves accountable reasoning | Decision, alternatives, approver, conditions, review date |

## 6. Banking-to-government example

- Banking familiarity with integration and controlled delivery is useful when several agencies exchange records.
- First agree service ownership and data definitions; then choose integration technology.
- A technically elegant API cannot resolve contradictory mandates or unclear data authority.
- Reuse architecture discipline while adapting to SPBE, institutional policy, and actual decision rights.

## 7. Evaluation and interview prompts

- Can you trace an investment to a service outcome and accountable owner?
- Does the target design address a verified gap?
- Are operating costs, vendor dependencies, migration, and recovery considered?
- Interview: “How do TOGAF and COBIT differ?”
- Answer points: architecture development versus governance/management; complementary purposes; edition awareness; practical outputs and evidence.
- Interview: “Would you replace all legacy systems?”
- Answer points: assess dependencies and risk; compare options; incremental delivery; continuity and verified outcomes.

Further guides: [source directory F1–F3](24-framework-and-guide-sources.md), [project lifecycle](20-project-management-and-system-lifecycle.md), [risk](17-it-risk-management.md).
