# Data Protection & Privacy — South Africa compliance guide

This domain covers how a South Africa-facing website, app or platform collects and
handles personal information. The governing statute is the **Protection of Personal
Information Act 4 of 2013 (POPIA)**, regulated by the **Information Regulator (South
Africa)**.

- **Commencement:** most operative sections of POPIA came into force on **1 July
  2020**, followed by a **one-year grace period**. POPIA became **fully
  enforceable on 1 July 2021**.
- **Regulator:** the **Information Regulator** (inforegulator.org.za), which also
  administers the Promotion of Access to Information Act (PAIA).

Checks for this domain live in `checks/za/data-protection.yaml` (IDs `DP-01`–`DP-11`).

---

## The core of POPIA — eight conditions for lawful processing

POPIA is built on **eight conditions** a *responsible party* (whoever determines
the purpose and means of processing) must satisfy (Chapter 3, ss.8–25):

1. **Accountability** (s.8) — the responsible party must ensure the conditions are met. → `DP-01`
2. **Processing limitation** (ss.9–12) — lawful, minimal, with a s.11 justification (consent or another ground). → `DP-01`, `DP-02`
3. **Purpose specification** (ss.13–14) — collect for a specific, explicit purpose; retention limits.
4. **Further-processing limitation** (s.15) — later use must be compatible.
5. **Information quality** (s.16) — keep data accurate and up to date.
6. **Openness** (ss.17–18) — documentation and **notification to the data subject at collection**. → `DP-03`
7. **Security safeguards** (ss.19–22) — protect integrity/confidentiality; **notify security compromises**. → `DP-06`, `DP-08`
8. **Data-subject participation** (ss.23–25) — access and correction rights. → `DP-05`

**Enforcement.** The Information Regulator can investigate, issue **enforcement
notices**, and refer matters for an **administrative fine of up to R10 million** or
prosecution (offences carry fines and/or imprisonment of up to 10 years for the
most serious). It has already acted — e.g. an **enforcement notice against Dis-Chem
(2023–24)** over a breach and s.19/s.22 failures, and an **enforcement notice
against WhatsApp (issued Sept 2024, made public April 2025)** on privacy-policy
alignment, plus a landmark **R5 million** administrative fine on the Department of
Justice for failing to comply with an enforcement notice.

**Sources.**
- POPIA full text: https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf
- Information Regulator: https://inforegulator.org.za/
- Enforcement notices: https://inforegulator.org.za/enforcement-notices/

---

## The Information Officer — appointment and registration

Every responsible party has an **Information Officer** (by default the **head/CEO**
of a private body). The Information Officer must be **registered with the
Information Regulator** before taking up POPIA duties, and may designate **Deputy
Information Officers**. → `DP-04`.

> **Deadline nuance (verify):** the Regulator originally set a registration
> deadline tied to **1 July 2021**, but **withdrew/postponed that deadline**
> indefinitely in mid-2021 following portal problems. **Registration itself remains
> compulsory** and is a prerequisite to the Information Officer acting — there is
> simply no fixed cut-off date. Confirm the current portal position with the
> Regulator. (verified 2026-12-01)

---

## Marketing, special data, children and cross-border

- **Electronic direct marketing (s.69)** needs **prior opt-in consent**; a
  non-customer may be approached **only once** (prescribed **Form 4**) to seek it.
  → `DP-11` (operational detail in the e-marketing pack).
- **Special personal information (ss.26–27)** — health, biometric, race, religion,
  sex life, criminal behaviour, etc. — is **prohibited** unless a s.27 exception or
  Regulator authorisation applies. **Children's data (ss.34–35)** needs a s.35
  ground (e.g. a competent person's consent). → `DP-09`.
- **Cross-border transfers (s.72)** are allowed only where the recipient has
  substantially similar protection, the data subject consents, or another s.72
  ground applies. → `DP-10`.
- **Operators (ss.20–21)** — processors must be bound by a **written contract** and
  secure data to s.19 standards. → `DP-07`.

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| DP-01 | Eight conditions for lawful processing | POPIA s.4 / Ch 3 | 2021-07-01 | hard |
| DP-02 | s.11 justification / consent | POPIA s.11 | 2021-07-01 | hard |
| DP-03 | Notification at collection (openness) | POPIA s.18 | 2021-07-01 | hard |
| DP-04 | Information Officer registered | POPIA ss.55-56 | 2021-07-01 | hard |
| DP-05 | Data-subject rights (access/correction) | POPIA ss.23-25 | 2021-07-01 | hard |
| DP-06 | Security safeguards | POPIA s.19 | 2021-07-01 | hard |
| DP-07 | Operator (processor) agreements | POPIA ss.20-21 | 2021-07-01 | indicator |
| DP-08 | Breach notification (Regulator + subjects) | POPIA s.22 | 2021-07-01 | hard |
| DP-09 | Special PI + children's data | POPIA ss.26-35 | 2021-07-01 | indicator |
| DP-10 | Cross-border transfers | POPIA s.72 | 2021-07-01 | hard |
| DP-11 | Electronic direct-marketing opt-in | POPIA s.69 | 2021-07-01 | hard |

---

Not legal advice — verify with counsel.
