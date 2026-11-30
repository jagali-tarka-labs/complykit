# Data Protection & Privacy — AU compliance guide

This domain covers how an Australian-facing website, app or platform collects and
handles personal information. The regulator is the **Office of the Australian
Information Commissioner (OAIC)**.

- **Live baseline:** the **Privacy Act 1988 (Cth)** and its **13 Australian Privacy
  Principles (APPs)** in Schedule 1 (APPs in force since 12 March 2014), plus the
  **Notifiable Data Breaches (NDB) scheme** in Part IIIC (live since 22 February
  2018).
- **Reform:** the **Privacy and Other Legislation Amendment Act 2024 (Cth)** — the
  "first tranche" — which received Royal Assent on **10 December 2024** and phases
  in several new duties.

Checks for this domain live in `checks/au/data-protection.yaml` (IDs `DP-01`–`DP-11`).

---

## Who must comply — the small-business exemption

The Privacy Act applies to "APP entities": Australian Government agencies and most
private-sector organisations. A business with **annual turnover of A$3 million or
less is generally exempt** — but the exemption does **not** apply (regardless of
turnover) if the business is, among others:

- a **health service provider**;
- **trading in personal information** (buying or selling it);
- a **contractor** providing services under a Commonwealth contract;
- an operator of a **residential tenancy database**; or
- a business that has **opted in** (s. 6EA).

Each Privacy Act check carries a **SKIP gate** for exempt small businesses. Verified
against OAIC small-business guidance (2026-12-01).

---

## Timeline you must get right — the 2024 reform rollout

Dates confirmed from the Act's section 2 commencement table on
**legislation.gov.au** (C2024A00128), verified 2026-12-01:

- **10 Dec 2024** — Royal Assent; most Schedule 1 privacy amendments commence the
  day after (11 Dec 2024).
- **10 Jun 2025** — the **statutory tort for serious invasions of privacy**
  (Schedule 2) commenced (Proclamation-or-default backstop, 6 months after assent).
  → `DP-11`.
- **10 Dec 2026** — **automated-decision-making transparency**: privacy policies
  must disclose significant automated decisions and the information used (day after
  the 24-month period from assent). → `DP-09`. (Note: this date is imminent.)
- **by 10 Dec 2026** — the **Children's Online Privacy Code** must be developed and
  registered by the Commissioner (24-month deadline). As of this writing it is still
  **in development**, so `DP-10` is a watch item until registration. → `DP-10`.

---

## Statute 1 — Privacy Act 1988 + the APPs (the LIVE core)

**What it requires.** An APP entity owes duties across the information lifecycle:

- **APP 1 — open and transparent management.** A free, accessible, up-to-date
  privacy policy. → `DP-01`.
- **APP 5 — collection notice** at or before collection. → `DP-02`.
- **APP 3 — collection limited** to what is reasonably necessary; **consent** for
  sensitive information. → `DP-03`.
- **APP 6 / APP 7 — use/disclosure for notified purposes; direct-marketing opt-out.**
  → `DP-04`.
- **APP 8 — cross-border disclosure** accountability for overseas recipients
  (s. 16C keeps the discloser accountable). → `DP-05`.
- **APP 12 / APP 13 — access and correction.** → `DP-06`.
- **APP 11 — reasonable security**, and destruction/de-identification when no longer
  needed. → `DP-07`.
- **NDB scheme (Part IIIC).** Assess a suspected eligible breach within 30 days;
  notify the **OAIC** and affected individuals of eligible breaches likely to cause
  serious harm. → `DP-08`.

Australia has **no GDPR-style** DPO, DPIA, 72-hour clock, or representative
requirement — do not import those. The APP framework is its own regime.

**Enforcement.** OAIC investigation and determinations; civil penalties for serious
or repeated interference with privacy.

**Sources.**
- OAIC APP quick reference: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference
- Privacy Act 1988 text: https://www.legislation.gov.au/C2004A03712/latest/text
- NDB scheme: https://www.oaic.gov.au/privacy/notifiable-data-breaches

---

## Statute 2 — Privacy and Other Legislation Amendment Act 2024 (the reform)

**What changed (and when).**

- **Automated-decision transparency (from 10 Dec 2026).** If a computer program
  makes, or substantially helps make, decisions that significantly affect an
  individual's rights or interests, the **privacy policy must disclose** the kinds
  of decisions and the kinds of personal information used. → `DP-09`.
- **Children's Online Privacy Code (register by 10 Dec 2026).** A new code (new
  s. 26GC) will set how the APPs apply to children's information for in-scope
  services. → `DP-10`.
- **Statutory tort for serious invasions of privacy (from 10 Jun 2025).** A
  standalone cause of action for intentional or reckless serious invasions where
  there was a reasonable expectation of privacy; actionable without proof of
  damage. Treat as a **litigation-risk indicator**. → `DP-11`.

**Sources.**
- Act text + s.2 commencement table: https://www.legislation.gov.au/C2024A00128/asmade/text
- OAIC privacy reforms hub: https://www.oaic.gov.au/privacy/privacy-legislation/privacy-reforms

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| DP-01 | APP 1 privacy policy | Privacy Act / APPs | live | hard |
| DP-02 | APP 5 collection notice | Privacy Act / APPs | live | hard |
| DP-03 | APP 3 collection limit + sensitive consent | Privacy Act / APPs | live | hard |
| DP-04 | APP 6/7 purpose limit + marketing opt-out | Privacy Act / APPs | live | hard |
| DP-05 | APP 8 cross-border accountability | Privacy Act / APPs | live | hard |
| DP-06 | APP 12/13 access & correction | Privacy Act / APPs | live | hard |
| DP-07 | APP 11 security & destruction | Privacy Act / APPs | live | hard |
| DP-08 | NDB eligible-breach notification | Privacy Act Pt IIIC | 2018-02-22 | hard |
| DP-09 | Automated-decision transparency | 2024 Amendment Act | 2026-12-10 | indicator |
| DP-10 | Children's Online Privacy Code | 2024 Amendment Act | 2026-12-10 | indicator |
| DP-11 | Statutory tort — serious invasion of privacy | 2024 Amendment Act | 2025-06-10 | indicator |

---

Not legal advice — verify with counsel.
