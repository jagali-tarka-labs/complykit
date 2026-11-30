# Online Safety — UK compliance guide

This domain covers the **Online Safety Act 2023 (OSA)**, regulated by **Ofcom**. It
imposes safety duties on providers of certain online services and is being
implemented in phases through 2025–2026.

**Applicability — read this first.** The OSA applies **only** to:

- **user-to-user services** (services that let users encounter content generated,
  uploaded or shared by *other* users), and
- **search services**,

that have **links with the UK**. A service that only publishes its **own**
first-party content, or that falls within a listed exemption (one-to-one email/SMS,
limited-functionality services, internal business tools), is **out of scope**.

`OSA-01` is the applicability gate. **If the service is not a regulated
user-to-user or search service, OSA-02..OSA-10 are N/A** and should be skipped —
each later check's test says so. A standard brochure/e-commerce site with no
user-generated content is typically out of scope.

Checks for this domain live in `checks/uk/online-safety.yaml` (IDs `OSA-01`–`OSA-10`).

---

## Timeline you must get right — Ofcom's phases

Verified against Ofcom's "important dates" page (2026-12-01):

- **16 Mar 2025** — deadline to complete the **illegal-content risk assessment**.
  → `OSA-02`.
- **17 Mar 2025** — **illegal-content safety duties** and Ofcom's **Illegal
  Content Codes** in force; terms/reporting/complaints duties engage. → `OSA-03`,
  `OSA-08`.
- **16 Apr 2025** — deadline to complete the **children's access assessment**
  (a check on whether children are likely to access the service). → `OSA-04`.
- **24 Jul 2025** — deadline to complete the **children's risk assessment** (a
  separate, deeper duty for services likely accessed by children). → `OSA-05`.
- **25 Jul 2025** — **Protection of Children Codes** in force; child-safety duties
  apply. → `OSA-06`.
- **17 Jan 2025** — **highly effective age assurance** duties for Part 5
  pornographic content in force (also relevant to primary priority content on
  user-to-user services). → `OSA-07`.
- **Through 2026** — **categorised services** (Category 1/2A/2B) phases: register
  (~Jul 2026, TBC), risk-assessment records to Ofcom (~Oct 2026) and published
  summaries (~Nov 2026). Some of these dates remain **TBC** on Ofcom's page. →
  `OSA-09`.

Note the access assessment (16 Apr 2025) and the risk assessment (24 Jul 2025) are
**two distinct duties**, not a single date in dispute.

---

## Statute — Online Safety Act 2023

- **Scope (ss.2–4).** Regulated user-to-user and search services with UK links.
  → `OSA-01`.
- **Illegal content (ss.9–10).** Risk-assess the priority offences; take
  proportionate measures to prevent and swiftly remove priority illegal content,
  following Ofcom's codes. → `OSA-02`, `OSA-03`.
- **Children (ss.11–12, 36).** Children's access assessment; if children are likely
  to access, a children's risk assessment and proportionate protection measures,
  with highly effective age assurance for the riskiest content. → `OSA-04`,
  `OSA-05`, `OSA-06`, `OSA-07`.
- **Transparency & user tools (ss.20–21, 71–72).** Clear safety-focused terms,
  content-reporting and complaints mechanisms. → `OSA-08`.
- **Records & categorised duties (ss.23, 34, 95).** Keep risk-assessment records;
  categorised services take on extra transparency, user-empowerment and
  fraudulent-advertising duties as Ofcom phases them in. → `OSA-09`.
- **Governance.** Ofcom's codes expect named accountability for online-safety
  compliance, proportionate to size and risk. → `OSA-10`.

**Enforcement.** Ofcom can fine up to **£18m or 10%** of global turnover, and in
serious cases seek business-disruption measures.

**Sources.**
- OSA 2023: https://www.legislation.gov.uk/ukpga/2023/50/contents
- Ofcom important dates: https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/important-dates-for-online-safety-compliance
- Ofcom roadmap: https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/roadmap-to-regulation

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| OSA-01 | Applicability gate (U2U/search + UK links) | OSA ss.2-4 | live | indicator |
| OSA-02 | Illegal-content risk assessment | OSA s.9 | 2025-03-16 | hard |
| OSA-03 | Illegal-content safety duties / codes | OSA s.10 | 2025-03-17 | hard |
| OSA-04 | Children's access assessment | OSA s.36 | 2025-04-16 | hard |
| OSA-05 | Children's risk assessment | OSA s.11 | 2025-07-24 | hard |
| OSA-06 | Child-safety duties / codes | OSA s.12 | 2025-07-25 | hard |
| OSA-07 | Highly effective age assurance | OSA Parts 3/5 | 2025-01-17 | hard |
| OSA-08 | Terms, reporting & complaints | OSA ss.20-21,71-72 | 2025-03-17 | hard |
| OSA-09 | Records + categorised-service duties | OSA ss.23,34,95 | 2025-03-17 | indicator |
| OSA-10 | Governance accountability | OSA / Ofcom codes | 2025-03-17 | indicator |

---

Not legal advice — verify with counsel.
