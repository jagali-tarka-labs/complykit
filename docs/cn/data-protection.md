# Data Protection — China (CN, mainland) compliance guide

This domain covers how a website, app or platform that handles the personal
information (PI) of people in **mainland China** must behave under the
**Personal Information Protection Law (PIPL)**, in force since **1 November 2021**,
read with the **Network Data Security Management Regulations** (State Council, in
force **1 January 2025**) and the CAC **Provisions on Facilitating and Regulating
Cross-Border Data Flows** (in force **22 March 2024**), which relaxed the outbound
transfer thresholds.

Checks for this domain live in `checks/cn/data-protection.yaml` (IDs `DP-01`–`DP-10`).

> **Scope note.** This pack is **mainland China only**. Hong Kong (PDPO), Macau and
> Taiwan (PDPA) have their own, separate data-protection regimes and are **out of
> scope**. PIPL has extraterritorial reach (Art 3): a processor outside mainland
> China that offers goods/services to, or analyses the behaviour of, people in
> China is in scope and may need a local representative (`DP-10`).

---

## What PIPL requires

- **Notice before collection (Arts 17–18).** Plain-language notice of processor
  identity, purposes and methods, PI categories, retention, and the rights route.
  → `DP-01`.
- **Separate consent for sensitive PI (Arts 28–31).** Biometrics, health, finance,
  precise location, religion, specific identity and minors-under-14 data each need a
  distinct, purpose-specific separate consent (guardian consent for under-14s).
  → `DP-02`.
- **Separate consent to share with third parties (Arts 23, 25).** Name the recipient
  and purpose before providing PI onward; public disclosure also needs separate
  consent. → `DP-03`.
- **Cross-border provision (Art 39).** Separate consent plus a notice naming the
  overseas recipient and how to exercise rights against it. → `DP-04`.
- **A valid transfer mechanism (Art 38 + 2024 Provisions).** Depending on volume and
  sensitivity: a CAC **security assessment**, a filed **Standard Contract (SCCs)** or
  **certification**, or an **exemption**. → `DP-05`.
- **Data-subject rights (Arts 44–50).** Access, copy, correct, delete, withdraw
  consent, portability, and explanation, through a convenient channel. → `DP-06`.
- **Withdrawal + no forced consent (Arts 15–16).** Easy withdrawal; the core service
  must not be gated on non-essential consent. → `DP-07`.
- **PI protection officer (Art 52; 2025 Network Data Regs).** Required above a
  CAC-set volume; the 2025 Regulations fix a **10-million-person** threshold for a
  responsible person, a management body and annual risk reports. → `DP-08`.
- **PI protection impact assessment / PIPIA (Arts 55–56).** Before sensitive-PI
  processing, automated decisions, sharing, and cross-border transfers. → `DP-09`.
- **Local representative (Arts 3, 53).** Offshore processors targeting China name a
  China-based representative/institution. → `DP-10`.

**Cross-border thresholds (2024 Provisions), counted cumulatively since 1 Jan:**

| Band | Mechanism |
|------|-----------|
| CIIO (any PI); identified important data; >1,000,000 non-sensitive PI; >10,000 sensitive PI | CAC **security assessment** |
| 100,000–1,000,000 non-sensitive PI; or <10,000 sensitive PI | Filed **Standard Contract** or **certification** |
| <100,000 non-sensitive PI (no sensitive PI); or contract-performance / HR / emergency necessity | **Exempt** (no mechanism) |

**Enforcement.** The Cyberspace Administration of China (CAC) and sector regulators.
Grave PIPL violations: fines up to **RMB 50 million or 5% of prior-year turnover**,
plus suspension and personal liability for responsible individuals (Art 66).

---

## Sources

- CAC (Cyberspace Administration of China): http://www.cac.gov.cn/
- State Council / gov.cn: https://www.gov.cn/
- Cross-border Provisions (secondary analysis, MoFo): https://www.mofo.com/resources/insights/240326-chinas-data-regulator-significantly-relaxes-cbdt-regime
- Network Data Security Management Regulations (secondary, China Briefing): https://www.china-briefing.com/news/china-issues-new-regulations-on-network-data-security-management-effective-january-1-2025/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| DP-01 | Privacy notice before collection | PIPL Arts 17–18 | 2021-11-01 | hard |
| DP-02 | Separate consent — sensitive PI | PIPL Arts 28–31 | 2021-11-01 | hard |
| DP-03 | Separate consent — third-party sharing | PIPL Arts 23/25 | 2021-11-01 | hard |
| DP-04 | Separate consent + notice — cross-border | PIPL Art 39 | 2021-11-01 | hard |
| DP-05 | Valid cross-border transfer mechanism | PIPL Art 38 + 2024 Provisions | 2024-03-22 | indicator |
| DP-06 | Data-subject rights exercisable | PIPL Arts 44–50 | 2021-11-01 | hard |
| DP-07 | Withdrawal; no forced consent | PIPL Arts 15–16 | 2021-11-01 | hard |
| DP-08 | PI protection officer at threshold | PIPL Art 52 + 2025 Regs | 2025-01-01 | indicator |
| DP-09 | PIPIA before high-risk processing | PIPL Arts 55–56 | 2021-11-01 | indicator |
| DP-10 | Local representative for offshore processor | PIPL Arts 3/53 | 2021-11-01 | indicator |

The 2024 cross-border thresholds and the 2025 Network Data Regulations duties were
verified via secondary (law-firm) sources on 2026-12-01. PIPL article numbers are
**from recall, not re-checked against the primary text this session** — confirm on
the CAC / NPC sites; each check's `verification` field marks its status.

---

Not legal advice — verify with counsel.
