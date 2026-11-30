# 18. ISO Standards, Security, Privacy, Quality, and AI

[Previous: risk](17-it-risk-management.md) | [Index](README.md) | [Next: international rules](19-international-rules-and-assurance.md)

## 1. How to read standards

- Identify whether a document specifies requirements, gives guidance, or defines a model/vocabulary.
- Identify scope, edition, amendments, and the institution's adoption before applying it.
- A standard's public catalogue description supports orientation; exact compliance assessment needs authorized access to the applicable full text.
- Certification applies to a defined management-system scope; it is not a universal guarantee about every product or legal obligation.
- Many management-system standards have climate-action amendments. Check each applicable catalogue rather than assuming the base edition year captures all changes.

## 2. Standards map

Each link is an official ISO record. Summaries identify purpose, not reproduce clauses.

| Standard/reference edition | Main purpose | Practical learning question |
|---|---|---|
| [ISO/IEC 38500:2024](https://www.iso.org/standard/81684.html) | Organizational IT governance guidance | Who directs and oversees IT use? |
| [ISO/IEC 20000-1:2018](https://www.iso.org/standard/70636.html) | Service management system requirements | How are services planned, delivered, evaluated, improved? |
| [ISO/IEC 27001:2022](https://www.iso.org/standard/27001) | Information security management system requirements | How is security managed within a defined scope? |
| [ISO/IEC 27002:2022](https://www.iso.org/standard/75652.html) | Information-security control guidance | Which controls support the assessed risks? |
| [ISO/IEC 27005:2022](https://www.iso.org/standard/80585.html) | Information-security risk guidance | How are security risks assessed and treated? |
| [ISO/IEC 27701:2025](https://www.iso.org/standard/27701) | Privacy information management system requirements/guidance | Who is accountable for personal-data processing? |
| [ISO 31000:2018](https://www.iso.org/standard/31000) | Risk-management guidance | How is uncertainty integrated into decisions? |
| [ISO 22301:2019](https://www.iso.org/standard/75106.html) | Business continuity management system requirements | How can priority activities continue through disruption? |
| [ISO 19011:2026](https://www.iso.org/standard/19011) | Management-system auditing guidance | How should audits be planned and conducted? |
| [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) | Software/system product-quality model | Which quality attributes need measurable evaluation? |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/42001) | AI management system requirements | How is organizational AI use controlled and improved? |
| [ISO/IEC 23894:2023](https://www.iso.org/standard/77304.html) | AI risk-management guidance | How are AI-specific risks assessed and treated? |

The 2025 edition of ISO/IEC 27701 is an independent management-system standard; do not describe it solely through its older extension model. ISO states that ISO/IEC 27002 does not itself provide organizational certification, unlike certification against applicable 27001 requirements.

## 3. Practical ISMS learning guide

Original application sequence, not a substitute for 27001 clauses:

1. Define scope, stakeholders, services, information, and responsibilities.
2. Identify legal/contractual/internal obligations.
3. Assess risks and determine treatments and needed controls.
4. Maintain the relevant applicability rationale, procedures, competence, and operating records.
5. Operate and monitor the controls; manage incidents and exceptions.
6. Evaluate through review, internal audit, management review, and corrective action.
7. Improve based on evidence and changed circumstances.

Example: a system stores citizen identity documents. Identify purpose, access roles, retention, encryption/key management, backup, logging, supplier involvement, and deletion controls. Verify actual operation rather than merely writing a security policy.

## 4. Privacy implementation focus

- Inventory purposes, data categories, processing activities, and responsible parties.
- Determine applicable legal bases and obligations with authorized privacy/legal stakeholders.
- Minimize collection and restrict sharing and retention.
- Provide workable processes for relevant rights and requests.
- Evaluate processor/vendor arrangements and cross-border flows where applicable.
- Keep incident and accountability records appropriate to the legal requirements.
- Privacy and cybersecurity overlap; authorized processing can still be inappropriate for its purpose even when securely encrypted.

## 5. AI governance: use complementary references

- **ISO/IEC 42001:** the organizational management system for AI.
- **ISO/IEC 23894:** guidance on AI risk management.
- **NIST AI RMF 1.0:** Govern, Map, Measure, Manage; use its [official Playbook](https://airc.nist.gov/airmf-resources/playbook/) as adaptable suggestions, not a universal checklist. The publisher notes that the framework is being updated.
- **NIST AI 600-1:** a [generative-AI profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) supplementing AI risk study.
- **EU AI Act:** a legal framework when its scope applies; it is distinct from voluntary risk guidance and ISO certification. See [international rules](19-international-rules-and-assurance.md).

## 6. Practical AI-system guide

Illustrative government use case: an assistant helping users find service requirements.

- Define intended users, permitted purpose, prohibited uses, and accountable service/AI owners.
- Classify data and restrict submission of sensitive institutional information to unapproved external tools.
- Evaluate hallucination, bias, leakage, prompt injection, insecure tool use, stale knowledge, and overreliance.
- Build representative evaluation cases, including unsupported queries and adversarial inputs.
- Keep human oversight appropriate to potential harm and decision authority.
- Define source/version traceability, user disclosures, fallback, complaints, and incident handling.
- Assess supplier changes, retention, external processing, access, and service continuity.
- Re-evaluate after changing models, prompts, retrieval sources, tools, or user population.
- Do not assume a chatbot is low risk merely because it does not train its own model.

## 7. Useful AI deliverables

- AI inventory and use-case assessment.
- Data-flow and supplier assessment.
- Risk/impact assessment with accountable decisions.
- Evaluation dataset and results with known limitations.
- Human-oversight and escalation procedure.
- Change/version record, monitoring plan, and fallback procedure.

These are practical suggestions, not a claim that each named artifact is mandated by every referenced standard.

## 8. Quality and evaluation

Use ISO/IEC 25010 as a quality-model reference. Translate selected quality needs into acceptance criteria and appropriate tests rather than asserting that a functional demo proves overall quality. For a service, also evaluate operational readiness, accessibility, user outcomes, and continuity.

Interview prompts: “Does ISO certification mean no breach can happen?” “How does AI governance differ from model accuracy?” “How do privacy and security differ?” Answer through **scope, risk, accountability, evidence, monitoring, and improvement**.

More resources and access notes: [standards directory](24-framework-and-guide-sources.md).
