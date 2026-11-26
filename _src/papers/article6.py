# -*- coding: utf-8 -*-
"""Article 6 of 6 — Open Source Is a Strong Start. The final article.

Transcribed from `DTFF Digital Sovereignty Series Article 6 Open Source and
Technical Sovereignty - Issue Date is 26 Nov 2026.docx`, which was already
DTFF-authored. Figures 1-6 are the source's own diagrams, stored once in
react-app/public/assets/papers/figures/ and drawn from there by both formats.

Rendered by single_source.py:

    python3 article6.py out.pdf     # the PDF
    python3 article6.py --web       # the TypeScript for insights.ts

Departures from the source, all deliberate:
  * Sections follow the series convention: an unnumbered executive summary,
    then 1-6. The source numbered the summary as section 1.
  * A stray full stop before "A realistic sovereign DPI deployment
    architecture" is removed.
  * Lead phrases in lists ("Clear legal basis.", "Build integrity.") are set in
    bold, as in articles 4 and 5.
  * The author line follows the series ("Godfrey Kutumela"; "Executive Lead and
    Digital Trust Practitioner"). The source has "Godfrey H. Kutumela,
    Executive Director". Flagged for review.
  * As the last article in the series it has no series bridge.
"""
import os
import sys

FIG_WEB = "/assets/papers/figures/open-source-is-a-strong-start"

NUMBER = 6
SLUG = "open-source-is-a-strong-start"
TITLE = "Open Source Is a Strong Start"
SUBTITLE = "Making sovereignty technically true"
DATELINE = "26 November 2026"
MONTH = "November 2026"
STANDFIRST = (
    "Open-source digital public goods are the right default for sovereign DPI, but they mainly settle one of "
    "five dimensions of sovereignty. This final article in the series sets out what open source does not "
    "decide — where data sits, who holds the keys, who can compel access — and the technical controls, "
    "supply chain disciplines and regional arrangements that make sovereignty technically true."
)
EDITION_NOTE = [
    "This edition updates the June 2026 original for developments since: the start of EU Cyber Resilience "
    "Act reporting duties, the EU Open Source Strategy, a new wave of self-spreading open-source supply chain "
    "attacks, published attacks on confidential computing hardware, and continued growth in DPG adoption.",
    "It is general analysis, not legal advice. Confirm legal and regulatory status with counsel before "
    "acting.",
]


def fig(n, caption, alt):
    return {"k": "figure", "n": n, "caption": f"Figure {n}. {caption}", "alt": alt}


SECTIONS = [
    {"id": "executive-summary", "title": "Executive summary", "blocks": [
        {"k": "lede", "text":
            "Open-source digital public goods (DPGs) such as MOSIP, Mojaloop, OpenG2P and X-Road are correctly "
            "viewed as sovereignty-positive choices because they reduce proprietary lock-in and create a path "
            "for domestic capability. The important qualification is that **open source primarily advances "
            "architectural sovereignty.** Data sovereignty, infrastructure sovereignty, operational sovereignty "
            "and security sovereignty still have to be designed, governed and tested separately."},
        {"k": "p", "text":
            "This final article in the series brings the argument to implementation. It explains the "
            "open-source boundary, the smaller-country capability dilemma, the technical controls that make "
            "sovereignty true even when a country uses foreign or regional cloud infrastructure, and the supply "
            "chain risks that come with choosing open source. It builds on Article 5, which showed why local "
            "hosting is not the same as control."},
        {"k": "stats", "items": [
            {"value": "31", "label": "Country engagements reported by MOSIP, with more than 185 million IDs generated"},
            {"value": "191", "label": "Digital public goods in the DPGA registry in February 2026"},
            {"value": "11 Sep 2026", "label": "EU Cyber Resilience Act vulnerability reporting duties began"},
            {"value": "500+", "label": "npm packages compromised by the first self-spreading worm, September 2025"},
        ]},
        {"k": "h3", "text": "Key points for policymakers and DPI leaders"},
        {"k": "ul", "items": [
            "Open source is a strong start, but it does not decide where data is stored, who holds keys, or who can compel disclosure.",
            "Smaller countries should not be pushed into performative sovereignty; regional cooperation is often the credible equaliser.",
            "External key custody, confidential computing, zero-trust identity and access management, and software supply chain assurance are practical controls available today.",
            "Open source brings its own risks: the code is only as trustworthy as the process that builds, signs and updates it.",
        ]},
        fig(1, "Five dimensions of sovereignty: open source mainly settles the architectural dimension (illustrative).",
            "Five dimensions of sovereignty — architectural, data, infrastructure, operational and security — each with what it covers and how much open source contributes. Architectural: strong contribution. Data and infrastructure: not decided by the code. Operational: partly, as skills can be built. Security: mixed, since code is inspectable but brings new supply chain risk."),
        {"k": "h3", "text": "What has changed since the June 2026 edition"},
        {"k": "table", "head": ["Development", "What changed", "Why it matters here"],
         "ratios": [0.2, 0.46, 0.34],
         "caption": "Table 1. Developments since June 2026.",
         "rows": [
            ["EU Cyber Resilience Act",
             "Reporting obligations for manufacturers began on 11 September 2026: early warning within 24 hours, notification within 72 hours, and a final report after a fix. Open-source stewards face a lighter regime, with reporting from 11 December 2027 [3].",
             "DPG foundations, implementers and vendors that ship to Europe need vulnerability handling that works on a clock."],
            ["EU Tech Sovereignty Package",
             "The June 2026 package includes an EU Open Source Strategy, and the proposed Cloud and AI Development Act carries an open-source-first principle for public purchases of cloud and AI software [6].",
             "Policy momentum favours open source, which raises the stakes on securing it."],
            ["Open-source supply chain attacks",
             "Attacks became self-spreading from September 2025, with further waves in 2025 and 2026, including one stolen maintainer token used to publish malicious versions of 317 packages in minutes in May 2026 [5].",
             "Supply chain assurance is a core control, not an add-on."],
            ["Confidential computing research",
             "Physical-access attacks on current Intel and AMD trusted execution environments were demonstrated in 2025 and presented in 2026; vendors treat physical attacks as outside their threat models [4].",
             "Enclaves help, but the design must account for who controls the physical host."],
            ["DPG adoption",
             "MOSIP reports 31 country engagements; the DPGA registry listed 191 digital public goods in February 2026 [1][2].",
             "Growing dependence on shared codebases makes upstream security a shared national concern."],
         ]},
    ]},

    {"id": "necessary-not-sufficient", "title": "1. Open source is necessary, not sufficient", "blocks": [
        {"k": "p", "text":
            "Open-source DPGs are one of the strongest foundations available to countries building sovereign "
            "DPI. They reduce proprietary lock-in, allow inspection and adaptation, support domestic skills "
            "development, and help countries avoid building critical systems on opaque closed platforms. Their "
            "reach is growing quickly: MOSIP reports 31 country engagements and more than 185 million IDs "
            "generated, including pilots in island nations of under a million people, and the DPGA registry "
            "listed 191 digital public goods in February 2026 [1][2]."},
        {"k": "p", "text":
            "The boundary is equally important. Open source does not decide where data is hosted, who manages "
            "infrastructure, who holds encryption keys, how privileged access is controlled, how vulnerabilities "
            "are patched, or whether a country has the operational capability to run the system under pressure. "
            "**Those are deployment and governance decisions.**"},
        {"k": "table", "head": ["Dimension", "What it means", "What open source contributes", "What must be added"],
         "ratios": [0.16, 0.26, 0.28, 0.3],
         "caption": "Table 2. Five dimensions of sovereignty and what open source does and does not do.",
         "rows": [
            ["Architectural", "Ability to understand, adapt and evolve the system.", "Inspectable code, modifiability, freedom from vendor lock-in, local skills.", "Capacity to contribute upstream and govern which versions are used."],
            ["Data", "Who holds the data and keys, and who can compel access.", "Nothing by itself.", "Key custody, transfer controls and jurisdictional analysis (see Article 5)."],
            ["Infrastructure", "Who hosts, operates and can physically reach the platform.", "Nothing by itself.", "A hosting model chosen on evidence; exit and portability; physical custody decisions."],
            ["Operational", "Ability to run, patch and recover the system under pressure.", "Skills can be built around open code.", "A trained operations team, runbooks, tested offline fallback."],
            ["Security", "Protection against compromise and misuse.", "Transparency helps reviewers find flaws.", "Privileged access control, zero trust, supply chain assurance, independent assessment."],
         ]},
        {"k": "callout", "tone": "teal", "title": "A country that stops at “we chose open source”", "paras": [
            "Open-source DPGs should remain the default choice for countries building new DPI. But a country "
            "that stops its sovereignty strategy there has addressed roughly one of five necessary dimensions, "
            "and has not yet addressed the supply chain threats specific to open-source dependencies.",
            "Adherence to the DPG Standard is a useful signal about a product; it is not an assurance about any "
            "particular deployment."]},
        {"k": "h3", "text": "Why openness does not equal security"},
        {"k": "ul", "items": [
            "**Inspection is only as good as the inspectors.** Anyone can read code, but defects are found only where someone is funded and skilled enough to look.",
            "**Shared code means shared exposure.** A flaw in a widely adopted DPG can affect many countries at once, so upstream security is a collective concern.",
            "**Deployment decides most outcomes.** Misconfigured keys, over-privileged administrators and slow patching defeat well-written code.",
        ]},
    ]},

    {"id": "smaller-country-dilemma", "title": "2. The smaller-country sovereignty dilemma", "blocks": [
        {"k": "p", "text":
            "Smaller countries face a genuine structural challenge. Meaningful sovereignty requires capability, "
            "infrastructure, people, assurance and continuous funding. These costs do not scale down neatly for "
            "small economies. As a result, the sovereignty agenda can unintentionally disadvantage the very "
            "countries that need trusted digital foundations most."},
        {"k": "table", "head": ["Requirement", "Why costs do not shrink with country size", "A pooled alternative"],
         "ratios": [0.18, 0.46, 0.36],
         "caption": "Table 3. What sovereignty requires, and why it is hard to scale down.",
         "rows": [
            ["Capability", "Specialist skills in cryptography, cloud security and incident response are scarce and priced globally.", "Shared training academies and secondment pools."],
            ["Infrastructure", "Facilities, redundancy and certified hardware carry high fixed costs.", "Regional facilities or shared use of sovereign cloud regions."],
            ["People", "A national security operations team needs round-the-clock coverage.", "Shared CSIRT and managed detection under regional governance."],
            ["Assurance", "Independent assessment is a fixed cost per system.", "Joint assessments and mutual recognition of results."],
            ["Continuous funding", "Patching, key rotation and exercises recur every year.", "Pooled funding and shared procurement leverage."],
         ]},
        {"k": "p", "text":
            "The wrong response is **performative sovereignty**: announcing a national cloud, banning vendors or "
            "mandating localisation without the technical and institutional depth to operate securely. It can "
            "raise risk by concentrating data in an under-resourced facility and by creating a false sense of "
            "safety. A more realistic response is pooled capacity: regional infrastructure, shared CSIRT "
            "capability, joint security assurance, common cloud-control requirements, and shared procurement "
            "leverage that help smaller countries achieve control without pretending each must become a "
            "hyperscaler."},
        fig(2, "Pooled capacity: countries share capability while keeping legal authority, keys and data decisions.",
            "Six countries around a central box of regional shared services: CSIRT and incident response, joint assurance, key custody service, common cloud controls, shared procurement and training. A note reads: each country keeps legal authority and its own keys and data decisions; it pools capability, not control."),
        {"k": "h3", "text": "Design principles for regional pooling"},
        {"k": "ul", "items": [
            "**Clear legal basis.** Written agreements that say who may do what, with what data, under which law.",
            "**Accountable governance.** A named body answerable for each shared service, with member representation.",
            "**National control of keys and data decisions.** Pool capability, not control; a regional key service must still leave each country able to revoke.",
            "**Exit rights.** Any country can leave with its data, keys and configurations.",
            "**Interoperability.** Shared services built on open standards so no member is locked in.",
            "**Fair cost sharing.** Formulas that do not exclude the smallest members.",
        ]},
    ]},

    {"id": "technical-controls", "title": "3. Technical controls that make sovereignty real", "blocks": [
        {"k": "p", "text":
            "Technical sovereignty begins with **separating who hosts data from who can make it intelligible.** "
            "If the same provider hosts the data and controls the keys, legal or operational pressure on that "
            "provider can produce readable data. If the country, or a trusted domestic or regional institution, "
            "holds the keys outside the provider’s infrastructure, the disclosure risk changes materially."},
        fig(3, "The difference key custody makes when a lawful order reaches the provider.",
            "Two side-by-side flows, each starting with a lawful order served on the provider whose storage holds encrypted data. Where the provider also holds the key, it can decrypt and readable data can be produced. Where the key is held outside the provider, decryption needs a live call to a domestic or regional HSM, and the provider can hand over only encrypted bytes."),
        {"k": "table", "head": ["Model", "How it works", "What it actually protects against"],
         "ratios": [0.2, 0.36, 0.44],
         "caption": "Table 4. Key custody models and what each actually protects against.",
         "rows": [
            ["Provider-managed keys (default)", "The provider generates and holds the keys that encrypt customer data at rest.", "Theft of storage media and some insider risk. It does not protect against a legal compulsion directed at the provider, which holds the key."],
            ["Bring Your Own Key (BYOK)", "The country generates its own keys and imports them into the provider’s key management service.", "Strengthens key lifecycle control and auditability. On its own, it does not prevent the provider from accessing the key once imported."],
            ["Hold Your Own Key (HYOK) / External Key Management", "Keys are generated and stored entirely outside the provider’s infrastructure, in a domestically or regionally controlled hardware security module. The provider must call the external system whenever data needs decrypting.", "Directly addresses the compelled-disclosure exposure described in Article 5: a provider can hand over encrypted bytes but cannot supply a key it does not hold. Major cloud providers and independent HSM vendors offer implementations."],
            ["Double Key Encryption", "Data is encrypted with two keys from independent custodians; both must be present to decrypt.", "Defence in depth if one custodian is compromised or compelled, at the cost of added complexity and performance impact."],
         ]},
        {"k": "callout", "title": "The critical caveat", "paras": [
            "Encryption at rest managed entirely by the cloud provider is not an effective protection against a "
            "legal compulsion order, because the provider compelled to disclose the data is the same party that "
            "holds the key. Only encryption where the key is held outside the provider’s infrastructure and "
            "control meaningfully changes what a compelled disclosure can deliver.",
            "This distinction is not optional technical detail; it is the difference between genuine and "
            "performative data sovereignty."]},
        {"k": "h3", "text": "Beyond encryption: layered controls"},
        {"k": "table", "head": ["Control", "What it stops", "Limits to design around"],
         "ratios": [0.24, 0.3, 0.46],
         "caption": "Table 5. What each control stops, and its limits.",
         "rows": [
            ["Confidential computing (trusted execution environments)", "Exposure of data during processing to host software and administrators.", "Researchers showed in 2025 and 2026 that attackers with physical access to the host can extract secrets from current Intel and AMD designs; vendors treat physical attacks as out of scope [4]. Combine with attestation-gated key release and control of the physical host."],
            ["Zero-trust identity and access management", "Unauthorised requests; stolen passwords; lateral movement.", "Needs phishing-resistant multi-factor authentication and continual policy review; guided by NIST SP 800-207 [7]."],
            ["Privileged access management with session recording", "Misuse of administrator rights; unattributable changes.", "The state must hold recordings or an independent party, not only the provider."],
            ["Segmentation", "A breach in one component spreading to others.", "Requires disciplined network and identity design and testing."],
            ["Independent logging", "Silent access that no one can later verify.", "Logs must be tamper-evident and available to the state."],
         ]},
    ]},

    {"id": "supply-chain", "title": "4. Securing the open-source supply chain", "blocks": [
        {"k": "p", "text":
            "Choosing open source changes the threat model rather than removing it. A modern DPG is assembled "
            "from hundreds of third-party packages and build tools. An attacker who compromises a single "
            "maintainer account, build pipeline or release process can place malicious code inside a government "
            "platform **without ever breaching the government.**"},
        fig(4, "How an open-source compromise reaches a government system, and the controls that interrupt it.",
            "A four-step attack chain: a maintainer account or CI token is stolen; a malicious release is published to a registry; an automatic update pulls it into a DPG build; it is deployed inside the national platform. Beneath each step, the control that interrupts it: phishing-resistant MFA and short-lived tokens; pinned and verified dependencies with an internal mirror and delay; signed builds and provenance; SBOMs, runtime monitoring and tested rollback. A footer notes that independent review and funding of maintainers address the underlying cause."),
        {"k": "table", "head": ["Incident", "What happened", "Lesson"],
         "ratios": [0.22, 0.44, 0.34],
         "caption": "Table 6. Recent incidents and the lessons for DPI teams (vendor and press reporting; verify before citing).",
         "rows": [
            ["xz utils backdoor (2024)", "A long social-engineering campaign against a lone maintainer placed a backdoor in a widely used compression library; it was caught by chance before wide deployment.", "Critical code can rest on one overstretched volunteer; review capacity is a security control."],
            ["npm maintainer phishing (September 2025)", "A phished maintainer account led to malicious releases of about 18 popular packages with billions of weekly downloads.", "Maintainer authentication is a national concern when the package is in your stack."],
            ["Shai-Hulud worm (September and November 2025)", "A self-spreading attack used stolen tokens to infect hundreds of packages; a second wave followed.", "Attacks now propagate automatically; pinning and delay buffers matter."],
            ["Mini Shai-Hulud waves (2026)", "In May 2026, a single compromised maintainer account published 637 malicious versions across 317 packages within minutes.", "A single token can cascade; adopters need controlled intake, not automatic updates."],
         ]},
        {"k": "h3", "text": "What the law now expects"},
        {"k": "p", "text":
            "The EU Cyber Resilience Act requires manufacturers to report actively exploited vulnerabilities and "
            "severe incidents, with an early warning within 24 hours, a notification within 72 hours and a final "
            "report after a fix, from 11 September 2026; most other duties apply from 11 December 2027. "
            "Open-source stewards, the foundations that sustain open source for commercial use, face a lighter "
            "regime of a security policy and cooperation, with reporting from 11 December 2027 [3]. Countries "
            "that export or depend on such software should expect the same discipline from their suppliers."},
        {"k": "h3", "text": "What a DPG adopter should require"},
        {"k": "ol", "items": [
            "**A software bill of materials** for every DPG and vendor component, kept current and monitored.",
            "**Build integrity.** Signed builds and verifiable provenance, aiming at SLSA Level 3 or higher for critical components [7].",
            "**Controlled intake.** Pin versions, mirror dependencies internally, and delay automatic updates until reviewed.",
            "**Patch service levels.** Define time targets for critical fixes, test rollbacks, and exercise procedures.",
            "**Independent review** of critical components and of the deployment pipeline.",
            "**Funding for upstream.** Support the maintainers and foundations the platform depends on, directly or through shared funds.",
        ]},
    ]},

    {"id": "deployment-architecture", "title": "5. A realistic sovereign DPI deployment architecture", "blocks": [
        {"k": "p", "text":
            "For most countries, the practical future will not be a purely domestic stack or full digital "
            "isolation. It will be a carefully governed mixture of open-source DPGs, domestic operational "
            "capability, regional institutions and global cloud infrastructure constrained by technical "
            "controls. The reference architecture below shows how those parts fit together."},
        fig(5, "Reference architecture: open-source DPGs on governed infrastructure, with keys and operations kept under domestic or regional control.",
            "A layered stack: citizens, agencies and the private sector at the top; open-source DPG applications for identity, payments, data exchange and social protection; a platform layer with segmentation, zero-trust access and privileged session recording; and cloud or sovereign cloud in-region at the base, with confidential computing and no provider key access. Alongside sit a domestic or regional HSM for external key custody, a domestic or regional operations team with independent assurance, and tested offline and manual fallback procedures."),
        {"k": "table", "head": ["Control layer", "Minimum viable implementation", "Achievable without domestic hyperscale?", "Evidence to ask for"],
         "ratios": [0.18, 0.36, 0.22, 0.24],
         "caption": "Table 7. Control layers, minimum implementation and evidence to ask for.",
         "rows": [
            ["Data residency", "Use the provider’s in-region or sovereign cloud offering as a baseline.", "Yes", "Region and operator attestations."],
            ["Data sovereignty (the gap residency leaves open)", "Hold Your Own Key or External Key Management with domestically or regionally custodied HSMs.", "Yes", "Key custody records; independent key logs."],
            ["Processing-time protection", "Confidential computing for sensitive workloads, with attestation-gated key release.", "Yes", "Attestation reports; hardware custody statement."],
            ["Access control", "Zero-trust IAM, phishing-resistant MFA, PAM with session recording.", "Yes", "Access reviews; recordings held by the state."],
            ["Supply chain assurance", "Mandatory SBOM, SLSA Level 3 or higher, and defined patch SLAs for all DPG and vendor components.", "Yes", "SBOMs; provenance records; patch metrics."],
            ["Operational sovereignty", "Domestic or regionally trained operations team; tested offline and manual fallback.", "Requires sustained investment, not ownership of infrastructure", "Exercise results; staffing plans."],
            ["Independent security assurance", "Regular, genuinely independent, conflict-free third-party assessment, not self-assessment by the implementers.", "Yes; one of the most cost-effective controls for any country", "Assessment reports; retest evidence."],
         ]},
        {"k": "callout", "tone": "teal", "title": "The core message of this section", "paras": [
            "A country does not need to build its own hyperscale cloud to achieve genuine, technically verifiable "
            "data sovereignty. It needs to insist on, contractually require, and independently verify externally "
            "held encryption keys, confidential computing for sensitive workloads, zero-trust access controls, "
            "and supply chain assurance, on top of whatever infrastructure, domestic or foreign-operated, it "
            "actually uses.",
            "Countries of any size can achieve this today with mature, commercially available technology."]},
    ]},

    {"id": "closing-recommendations", "title": "6. Closing recommendations", "blocks": [
        {"k": "p", "text":
            "Three practical recommendations close this series. Each is expanded below into actions a government "
            "can start now."},
        {"k": "ol", "items": [
            "**Start with an honest architecture and dependency audit, not a policy announcement.** Map every system that holds citizen data: where it is hosted, who holds the keys, who administers it, which open-source components it relies on, and who maintains them. Publish a summary so that claims can be checked.",
            "**Treat security, data protection and sovereignty as one coordinated function** rather than three separate conversations. Give one accountable office the mandate to align legal requirements with technical controls and procurement.",
            "**Pursue regional cooperation early.** For many countries, it is not a weaker substitute for national sovereignty; it is the only credible path to it.",
        ]},
        fig(6, "An indicative sequence from audit to regional integration over about three years.",
            "Four phases: phase 0, months 0 to 3, an honest architecture and dependency audit; phase 1, months 3 to 9, baseline controls for keys, access, SBOMs and patch targets; phase 2, months 9 to 18, capability through an operations team, assurance and tested fallback; phase 3, months 18 to 36, regional integration and pooled services. Indicative sequencing for a country starting from a typical mixed estate."),
        {"k": "h3", "text": "Measures a government can track"},
        {"k": "table", "head": ["Measure", "Why it matters"],
         "ratios": [0.5, 0.5],
         "caption": "Table 8. Sovereignty measures.",
         "rows": [
            ["Share of sensitive datasets protected by externally held keys", "Shows whether data sovereignty is real or only declared."],
            ["Time to patch critical vulnerabilities in DPG and vendor components", "Shows operational capability and supply chain discipline."],
            ["Coverage of SBOMs and provenance for critical systems", "Shows how much of the stack is known and verifiable."],
            ["Independent assessments completed and findings closed per year", "Shows genuine assurance rather than self-assessment."],
            ["Share of operations performed by domestic or regional staff", "Shows whether capability is being built."],
            ["Frequency and results of fallback and compelled-disclosure exercises", "Shows readiness under pressure."],
         ]},
        {"k": "h3", "text": "Ten questions for a minister or permanent secretary"},
        {"k": "ol", "items": [
            "Which systems hold our citizens’ most sensitive records, and who administers each?",
            "Who holds the encryption keys, and could they be compelled to hand them over?",
            "Can our provider read our data, and how do we know?",
            "Which open-source components does each system depend on, and who maintains them?",
            "How fast can we patch a critical vulnerability, and have we tested it?",
            "Who independently verifies our claims, and are they conflict-free?",
            "Could we operate manually if the platform or provider failed?",
            "Which of these functions could we share with neighbouring countries?",
            "Which public statements about sovereignty could we not defend with evidence?",
            "Who is accountable, by name, for key custody and access policy?",
        ]},
        {"k": "p", "text":
            "The full thought-leadership paper will bring the complete argument together in one country guide: "
            "what digital sovereignty is, what it is often mistaken for, how cyberwar changes the risk "
            "environment, how DPI should be architected, why data protection and localisation must be treated "
            "carefully, why open source is necessary but not sufficient, and how countries can make sovereignty "
            "technically true without isolating themselves from global innovation."},
    ]},

    {"id": "references", "title": "References and further reading", "blocks": [
        {"k": "p", "text":
            "This list is organised by institutional category and reflects the regulatory and threat landscape "
            "as understood in October 2026. Numbers in square brackets in the text refer to the numbered items "
            "below. Several items are secondary or vendor reporting and should be checked against primary "
            "sources before official use."},
        {"k": "h3", "text": "Numbered references cited in the text"},
        {"k": "table", "head": ["Ref", "Source", "Used for"],
         "ratios": [0.08, 0.6, 0.32],
         "caption": "Table 9. Sources for the figures and developments cited.",
         "rows": [
            ["[1]", "MOSIP Connect 2026 coverage (Biometric Update, February 2026) and MOSIP Progress Report (2026); MOSIP Decode 2026 programme page.", "Country engagements and IDs generated; verify with MOSIP."],
            ["[2]", "Overseas Development Institute, Rewards and risks of using DPGs for digital government systems (2026).", "191 DPGs in the DPGA registry, February 2026."],
            ["[3]", "Regulation (EU) 2024/2847 (Cyber Resilience Act); European Commission, CRA reporting obligations page.", "Reporting dates and steward regime."],
            ["[4]", "Research on physical-access attacks on trusted execution environments: WireTap and Battering RAM (2025); TEE.Fail (Georgia Tech and Purdue; IEEE Symposium on Security and Privacy 2026); trade-press summaries.", "Limits of confidential computing."],
            ["[5]", "Vendor and press reporting on open-source supply chain attacks, including StepSecurity, Aikido, SafeDep, Microsoft guidance on Shai-Hulud 2.0 (December 2025), and coverage of the xz utils backdoor (2024).", "Supply chain incident facts; verify before citing."],
            ["[6]", "European Commission, Tech Sovereignty Package and proposed Cloud and AI Development Act (3 June 2026), including the EU Open Source Strategy.", "Open-source-first procurement principle."],
            ["[7]", "NIST SP 800-207, Zero Trust Architecture; OpenSSF, Supply-chain Levels for Software Artifacts (SLSA) specification; CISA guidance on software bills of materials.", "Control standards."],
         ]},
        {"k": "h3", "text": "United Nations and development bodies"},
        {"k": "ul", "items": [
            "UN Office for Digital and Emerging Technologies and UNDP: Universal DPI Safeguards Framework and Resource Hub.",
            "UN General Assembly: Global Digital Compact (2024).",
            "ITU: GovStack Initiative. UNCTAD: Digital Economy Report series. World Bank: ID4D Practitioner’s Guide and “Resilient, Secure and Trusted: The Next Frontier for Digital Public Infrastructure” (2025).",
            "World Economic Forum: “Building Security into India’s Digital Public Infrastructure” (October 2025). OECD: Going Digital project.",
        ]},
        {"k": "h3", "text": "DPI and DPG communities"},
        {"k": "ul", "items": [
            "Digital Public Goods Alliance: DPG Registry and DPG Standard.",
            "MOSIP Foundation and IIIT-Bangalore; Mojaloop Foundation; OpenG2P; Estonia X-Road and the Nordic Institute for Interoperability Solutions; Centre for Digital Public Infrastructure; Digital Impact Alliance Principles for Digital Development; Gates Foundation DPI programme.",
        ]},
        {"k": "h3", "text": "Standards, frameworks and technical references"},
        {"k": "ul", "items": [
            "OpenSSF Scorecard and SLSA; CISA Known Exploited Vulnerabilities catalog; NIST Secure Software Development Framework (SP 800-218), Cybersecurity Framework and Digital Identity Guidelines (SP 800-63-4).",
            "MITRE ATT&CK; OWASP API Security Top 10; CIS Benchmarks; ISO/IEC 27001 and 42001.",
            "Confidential Computing Consortium (Linux Foundation) materials on trusted execution environments and attestation.",
            "Cloud and key-management vendors’ documentation on external key management, customer-held keys, enclaves and double key encryption (Microsoft, Google Cloud, Amazon Web Services, Thales, Utimaco).",
        ]},
        {"k": "h3", "text": "Related legal and policy references"},
        {"k": "ul", "items": [
            "Article 5 of this series for the legal reach of foreign authorities (US CLOUD Act, FISA Section 702, Executive Order 12333), the EU–US Data Privacy Framework, the EU Cloud and AI Development Act and South Africa’s National Policy on Data and Cloud.",
            "African Union: Digital Transformation Strategy for Africa 2020–2030 and AfCFTA digital trade provisions.",
        ]},
        {"k": "h3", "text": "Verification notes"},
        {"k": "ul", "items": [
            "Adoption statistics for DPGs come from project and press sources and change frequently.",
            "Supply chain incident details come from vendor blogs and press; confirm against registry and advisory records before citing.",
            "The classification of this article is Public; official use should rely on primary texts and counsel.",
        ]},
    ]},
]

META = {
    "slug": SLUG, "number": NUMBER, "title": TITLE, "subtitle": SUBTITLE, "standfirst": STANDFIRST,
    "published": "2026-11-26", "publishedLabel": DATELINE,
    "version": "Series version 1.0", "classification": "Public",
    "tags": ["Digital sovereignty", "Open source", "Digital public goods", "Supply chain security", "Key custody"],
    "filters": ["dpi", "policy", "opensource", "identity", "payments"],
    "pdf": "/assets/papers/dtff-digital-sovereignty-06-open-source-is-a-strong-start.pdf",
}

if __name__ == "__main__":
    from single_source import run
    run(sys.modules[__name__])
