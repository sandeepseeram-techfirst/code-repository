# TrustArc Webinar: AI Governance, Managing AI Risk

**Source:** TrustArc webinar deck, 22 slides, © 2024. Speakers: Joanne Furtsch (VP Privacy Knowledge, TrustArc), Gary Edwards (Co-founder, Golfdale Consulting) and Kristen Nosky (VP Product Management, TrustArc).

**Nature of the deck:** It is a vendor webinar. It mixes survey data and regulatory context with a product pitch for TrustArc's platform. It has no model-level or infrastructure content. The technical value is in the governance workflow, the control mapping, and the risk-scoring and inventory design patterns.

***

## 1. Core Thesis

- AI governance should extend existing privacy programs, not replace them. The deck says to "incorporate AI into your existing privacy policies and procedures."
- Principles-based approaches beat rule-by-rule compliance. The deck says "culture beats strategy" and "principles beat rules," and ties principles-based adoption to the highest privacy competence.
- Measurement matters more than anecdote. Two out of three companies measure privacy outcomes, and those that do perform significantly better at maintaining stakeholder trust.
- AI adoption correlates with privacy maturity. Early AI adopters are also top performers in privacy competence.

## 2. Key Data Points (2024 TrustArc Global Privacy Benchmark)

| Metric | Finding |
|---|---|
| AI importance to privacy and regulation | 88% of respondents say AI matters to their company in this context |
| Hardest privacy challenge | AI privacy implications ranked most challenging of 12 |
| Top privacy goal | Maintaining brand trust, with regulatory compliance a close second |
| Compliance standards | Standards and frameworks are "starting points." More stringent certifications are less used but linked to better practices. |
| Global Privacy Index | 72% for the highest-scoring standards |

## 3. Regulatory Landscape

- **EU AI Act:** The first law requiring companies to take responsibility for high-risk AI systems they place on the market or deploy. Fines run from €7.5M to €35M, or 1% to 7% of global annual turnover.
- **Colorado AI Act:** The first US law of its kind. It sets consumer-protection and transparency requirements for interacting with AI systems. Violations count as a deceptive trade practice.
- **US state privacy laws (CCPA and others):** AI requirements are being added through automated decision-making (ADM) amendments.
- **Overlap:** The EU AI Act sits alongside GDPR, and the Colorado AI Act sits alongside the Colorado Privacy Act. Each pairing adds compliance surface rather than replacing the earlier law.

**Operational pressures listed:**
- Growing volumes of customer data.
- More privacy and AI-specific laws across markets.
- Reputational damage from negative media coverage.
- Larger fines and tougher enforcement.
- Customer demand for transparency.
- More third-party vendors using AI, which shows up in ROPAs (Records of Processing Activities).
- More risk-management work for privacy and security teams.

## 4. The 7-Step Path to AI Compliance

The deck groups the steps into four phases: Requirements, Risk, Compliance and Certification.

1. Understand laws and requirements.
2. Identify AI risk.
3. Score and assess AI risk.
4. Determine risk-management activities.
5. Track and measure compliance and risk.
6. Report on risk and compliance.
7. Demonstrate responsible AI practices.

This is a standard GRC (governance, risk and compliance) loop: inventory, classify, assess, mitigate, monitor, report, attest.

## 5. Technical Architecture of the Pitched Platform

The deck maps each phase to a TrustArc module.

### Requirements (Nymity Research)
- A regulatory knowledge base with an AI-powered legal navigator. It claims 45,000+ references and 1,000+ laws in Law Tables.
- Jurisdiction comparison and an "AI Topic Matrix."
- Operational templates: Responsible AI Checklist, AI privacy notice sample, AI red teaming, AI model testing, and AI risk assessment.

### Risk (Data Inventory Hub and Assessment Manager)
- Maps and catalogs third-party AI vendors and the business processes that use them.
- Uses AI autofill and a library of 800+ vendor records, including popular AI vendors.
- Calculates a risk score automatically for third-party systems, business processes and records.
- Produces on-demand reports with a risk score and a control-effectiveness score. Severity is aligned to the EU AI Act and other regulations.
- **Score-triggered workflow:** a pre-built AI risk assessment starts automatically when a risk score crosses a threshold.

### Compliance (PrivacyCentral)
- Measures program governance against EU AI Act, NIST AI RMF, OECD AI Principles, Nymity PMAF, and 130+ global privacy and security laws and frameworks.
- **Common controls:** overlapping controls across frameworks are mapped once, so one piece of evidence can satisfy several regimes.
- Logs and tracks evidence, supports gap analysis and task prioritization, and benchmarks the program.

### Certification (TRUSTe Responsible AI Certification)
- The framework draws on the EU AI Act, NIST AI RMF, ISO/IEC 42001 and OECD AI Principles.
- It provides a public seal, a letter of attestation for partners, and a dispute-resolution service. The dispute program handles 3,000–9,000 global requests a year.

## 6. Key Technical Insights

1. **Inventory comes first.** Every downstream control depends on an AI asset and vendor inventory that links systems, business processes and data records. Without it, risk scoring is guesswork.
2. **Risk is computed, not just assessed.** Scoring is automated from inventory attributes and triggers assessments. This is a policy-as-code style pattern: a score threshold launches a workflow.
3. **A common control framework reduces duplication.** Map controls once across the EU AI Act, NIST AI RMF, ISO/IEC 42001, OECD and GDPR, then reuse the evidence.
4. **Third-party AI risk is a growing concern.** The deck highlights vendors that embed AI, and ties them to ROPAs and vendor cataloging.
5. **Testing artifacts count as compliance evidence.** Red teaming, model testing and risk assessment templates are treated as governance deliverables.
6. **Standards are a baseline.** The standards that matter converge on four: the EU AI Act, NIST AI RMF, ISO/IEC 42001 and OECD AI Principles.
7. **KPIs are evolving.** The deck notes privacy KPIs are growing. It stresses measuring outcomes and benchmarking against peers.

## 7. Limitations of the Deck

- It contains no model-level technical controls such as bias testing methods, drift monitoring, explainability, data lineage or guardrail implementations.
- The survey charts on standards and KPIs are described only in captions. Their underlying figures are not in the text.
- Capability claims for the platform (autofill, risk scoring, legal navigator) are vendor-stated and not independently validated.
- The legal disclaimer states the content is not legal advice.

## 8. Takeaways for an Engineering and Platform Team

- Treat the AI inventory as a first-class data product, with model, dataset, vendor, purpose and risk-tier attributes. Open-source model registries such as MLflow are a natural place to hold it.
- Wire risk-tier thresholds into CI/CD or intake workflows so that high-risk systems trigger assessments automatically.
- Maintain one control catalog mapped to several frameworks, and attach machine-collected evidence such as eval results, red-team reports and access logs.
- Follow the four anchor standards (EU AI Act, NIST AI RMF, ISO/IEC 42001, OECD) when designing controls, so one implementation serves several audits.