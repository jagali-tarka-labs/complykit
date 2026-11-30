# Data Security — China (CN, mainland) compliance guide

This domain covers network- and data-security duties for a website, app or platform
operating in **mainland China**, under the **Data Security Law (DSL)** (in force
**1 September 2021**), the **Cybersecurity Law (CSL)** (in force **1 June 2017**;
first amendment in force **1 January 2026**), the **Multi-Level Protection Scheme
(MLPS 2.0)** graded-protection regime, and the **Network Data Security Management
Regulations** (State Council, in force **1 January 2025**).

Checks for this domain live in `checks/cn/data-security.yaml` (IDs `DS-01`–`DS-09`).

> **Scope note.** Mainland China only. Hong Kong, Macau and Taiwan have separate
> regimes and are **out of scope**. Personal-information duties live in the
> data-protection pack (PIPL); cross-border PI transfer mechanisms are `DP-05`.
> This pack covers data classification, network-operator security, MLPS grading,
> CIIO localisation and important-data duties.

---

## What the data-security regime requires

- **Categorised & graded data protection; important data (DSL Art 21).** Classify
  data by importance and identify any "important data" against the applicable
  catalogue. → `DS-01`.
- **Important-data processor duties (DSL Arts 27, 30; 2025 Regs).** Appoint a
  responsible person and body; run and report periodic risk assessments. → `DS-02`.
- **MLPS 2.0 grading & filing (CSL Art 21).** Grade each system (1–5), file level-2+
  systems with public security, and evaluate to grade. → `DS-03`.
- **Network-operator baseline security (CSL Art 21).** Security owner, anti-intrusion
  / anti-malware measures, **≥6-month** logs, and encrypted/backed-up important data.
  → `DS-04`.
- **Real-identity verification (CSL Art 24).** Verify real identity before enabling
  publishing/messaging. → `DS-05`.
- **CIIO localisation + outbound assessment (CSL Art 37).** CIIOs store PI and
  important data in China and pass a CAC security assessment before any export.
  → `DS-06`.
- **Incident remediation, notice and report (CSL Art 42; DSL Art 29; PIPL Art 57).**
  Keep an incident-response plan; remediate, notify and report breaches. → `DS-07`.
- **Product/service security; critical-equipment certification (CSL Arts 22–23).**
  → `DS-08`.
- **2026 CSL amendment (in force 1 Jan 2026).** Higher penalties, broader
  extraterritorial reach (any activity endangering China's cybersecurity, not only
  CII harm), and DSL/PIPL alignment. Re-check the programme against the amended text.
  → `DS-09`.

**Enforcement.** CAC, the Ministry of Public Security, MIIT and sector regulators;
penalties include fines, suspension, licence revocation, and, under the amended CSL,
heavier fines and personal liability.

---

## Sources

- CAC: http://www.cac.gov.cn/
- State Council / gov.cn: https://www.gov.cn/
- Network Data Security Management Regulations (secondary, China Briefing): https://www.china-briefing.com/news/china-issues-new-regulations-on-network-data-security-management-effective-january-1-2025/
- CSL amendment in force (Library of Congress): https://www.loc.gov/item/global-legal-monitor/2026-01-08/china-amended-cybersecurity-law-takes-effect/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| DS-01 | Data classified; important data identified | DSL Art 21 | 2021-09-01 | indicator |
| DS-02 | Important-data processor duties | DSL Arts 27/30 + 2025 Regs | 2025-01-01 | indicator |
| DS-03 | MLPS 2.0 grading and filing | CSL Art 21 + MLPS 2.0 | 2017-06-01 | indicator |
| DS-04 | Network-operator baseline security | CSL Art 21 | 2017-06-01 | indicator |
| DS-05 | Real-identity verification | CSL Art 24 | 2017-06-01 | indicator |
| DS-06 | CIIO localisation + outbound assessment | CSL Art 37 | 2017-06-01 | indicator |
| DS-07 | Incident remediation, notice, report | CSL Art 42 / DSL Art 29 / PIPL Art 57 | 2021-09-01 | hard |
| DS-08 | Product/service security; cert. equipment | CSL Arts 22–23 | 2017-06-01 | indicator |
| DS-09 | Updated duties under 2026 CSL amendment | CSL (amended 2025) | 2026-01-01 | indicator |

The CSL 2026 amendment and the 2025 Network Data Regulations were verified via
secondary (law-firm / Library of Congress) sources on 2026-12-01. DSL/CSL article
numbers and MLPS grading detail are **from recall, not re-checked against the primary
text this session** — confirm on the CAC / NPC sites; each check's `verification`
field marks its status.

---

Not legal advice — verify with counsel.
