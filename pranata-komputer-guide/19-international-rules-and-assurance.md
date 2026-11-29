# 19. Relevant Foreign Rules and International Assurance References

[Previous: standards/AI](18-iso-security-privacy-and-ai.md) | [Index](README.md) | [Next: project/system delivery](20-project-management-and-system-lifecycle.md)

## 1. Determine relevance before claiming an obligation

For Indonesian public-sector work, begin with applicable Indonesian law, SPBE requirements, institutional policy, and contracts. A foreign rule may be useful for comparison without directly governing the institution.

Ask:

- Which legal entity, jurisdiction, activity, service, people, and data are involved?
- Does the rule have a relevant territorial or sectoral connection?
- Is the obligation direct, contractual, supplier-related, or merely a learning benchmark?
- Which version, national implementation, amendments, and transition dates apply?
- Who is authorized to determine legal applicability and accept the implementation approach?

This chapter is a study orientation, not an institution-specific legal assessment.

## 2. GDPR — European Union

- Regulation (EU) 2016/679 concerns personal-data protection.
- Article 3 addresses territorial scope, including relevant establishment and certain offering-of-goods/services or monitoring situations involving people in the Union.
- Do not equate applicability with merely storing data about a person who has European nationality.
- Study processing principles, legal bases, controller/processor responsibilities, rights, privacy by design, impact assessment, transfers, and breach response.
- Apply exact requirements only after determining scope and the relevant processing context.

Sources: [official regulation](https://eur-lex.europa.eu/eli/reg/2016/679/oj/), [EDPB territorial-scope guidance](https://www.edpb.europa.eu/documents/guideline/guidelines-32018-on-the-territorial-scope-of-the-gdpr-article-3-version-adopted_en).

## 3. DORA — European Union financial sector

- Regulation (EU) 2022/2554 addresses digital operational resilience for the financial sector.
- Important study areas include ICT risk, incident reporting, resilience testing, and ICT third-party dependencies.
- Particularly relevant to your banking background as a comparative resilience reference.
- Covered financial entities and relevant third-party arrangements require specific scope analysis; it does not automatically bind all Indonesian government systems.

Sources: [ESMA overview](https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/digital-operational-resilience-act-dora), [official regulation](https://eur-lex.europa.eu/eli/reg/2022/2554/oj).

## 4. NIS2 — European Union cybersecurity

- Directive (EU) 2022/2555 addresses cybersecurity across covered sectors/entities.
- Study risk-management measures, governance responsibility, incident reporting, and supply-chain concerns.
- A directive is implemented through Member State law; assess the relevant national implementation and entity scope.
- Public administration scope is not equivalent to saying every public body worldwide is covered.

Sources: [European Commission FAQ](https://digital-strategy.ec.europa.eu/en/faqs/directive-measures-high-common-level-cybersecurity-across-union-nis2-directive-faqs), [official directive](https://eur-lex.europa.eu/eli/dir/2022/2555/oj).

## 5. EU AI Act

- Regulation (EU) 2024/1689 establishes an AI-specific legal framework.
- Study provider/deployer roles, prohibited practices, risk classification, transparency, oversight, and relevant general-purpose AI obligations.
- Scope can depend on the market, actor, and use of system outputs; a foreign location alone does not resolve applicability.
- Implementation is phased and has been subject to amendments. Do not reuse an old infographic as a current legal timeline.
- For this study guide, consult the current Commission timeline before quoting an effective date for a specific obligation.

Sources: [Commission overview](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai), [official implementation timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act).

## 6. BCBS 239 — international banking guidance

- Basel Committee principles on effective risk-data aggregation and reporting.
- Useful concepts: governance, data architecture, accuracy/integrity, completeness, timeliness, adaptability, and useful reporting.
- Supervisory application depends on relevant banking frameworks; it is not a general worldwide law for all datasets.
- Transfer the discipline of traceable definitions and dependable reporting while verifying actual obligations.

Source: [BIS official principles](https://www.bis.org/publ/bcbs239.htm).

## 7. PCI DSS — payment-card industry standard

- PCI DSS v4.0.1 is a payment-account-data security reference published by PCI SSC.
- Assess card-data flows, environment scope, relevant parties, and applicable payment-industry/contractual obligations.
- PCI DSS is not a national statute or a requirement for every application that handles money.
- Study scope reduction, access, secure configuration, testing, monitoring, and evidence using authorized official material.

Sources: [publisher release](https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1), [official document library](https://www.pcisecuritystandards.org/document_library/).

## 8. SOC 2 — service-organization assurance

- An AICPA assurance-reporting approach using Trust Services Criteria, rather than an ISO-style certification.
- Relevant categories include security, availability, processing integrity, confidentiality, and privacy; inspect what the actual engagement covers.
- When evaluating a supplier report, examine scope, period/date, opinion, exceptions, exclusions, and customer responsibilities.
- A report does not prove every service offered by the supplier is covered.
- Watch for proposed updates: an exposure draft is not automatically an effective replacement criterion.

Source: [AICPA SOC resources](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services).

## 9. Comparison table

| Reference | Kind | Appropriate use in this guide |
|---|---|---|
| GDPR | EU regulation | Privacy and cross-border applicability study |
| DORA | EU financial-sector regulation | Resilience and third-party risk comparison |
| NIS2 | EU directive with national implementation | Cybersecurity governance comparison |
| EU AI Act | EU regulation | AI actor/risk/obligation study |
| BCBS 239 | Banking supervisory principles | Risk-data governance reference |
| PCI DSS | Industry security standard | Applicable payment-card environments |
| SOC 2 | Professional assurance reporting | Supplier-control assurance analysis |
| ISO/TOGAF/COBIT/ITIL | Standards/frameworks/guidance | Methods adapted to applicable obligations |

## 10. Interview answer structure

> First I would verify the institution, activity, jurisdiction, data flows, and contractual context. I would then map applicable obligations to accountable owners, controls, evidence, and review. International references can improve our methods, but their legal or contractual applicability must be established.

Related: [privacy/AI](18-iso-security-privacy-and-ai.md), [risk](17-it-risk-management.md), [audit](15-it-audit-and-assurance.md).
