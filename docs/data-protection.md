# Data Protection & Privacy — India compliance guide

This domain covers the law that governs how an Indian website, app or platform
collects and handles personal data. India is mid-transition between two regimes,
so **two bodies of law apply at once**:

- **Live baseline (today):** IT Act 2000 **s. 43A** + the **SPDI Rules 2011**,
  plus the **CERT-In Directions 2022** for breach reporting.
- **Incoming regime:** the **Digital Personal Data Protection Act 2023 (DPDP)**
  and the **DPDP Rules 2025**, whose substantive data-fiduciary duties come into
  force **13 May 2027** (eighteen months after the Rules' publication).

Checks for this domain live in `checks/data-protection.yaml` (IDs `DP-01`–`DP-18`).

---

## Timeline you must get right

The **DPDP Rules 2025** were notified as **G.S.R. 846(E)**, published in the
Official Gazette on **13 November 2025** (New Delhi). Rule 1(2)–(4) sets a three-
phase commencement, keyed to the publication date:

- **On publication (13 Nov 2025):** Rules 1, 2 and 17–21 — Data Protection Board
  constitution, definitions, Board functioning, appeal and information powers.
- **One year later (13 Nov 2026, now in force):** Rule 4 — Consent Manager
  registration and obligations.
- **Eighteen months later (13 May 2027):** Rules 3 and 5–16, 22, 23 — the
  operative duties: notice (r. 3), security safeguards (r. 6), breach intimation
  (r. 7), retention/erasure (r. 8), children's data (r. 10–12), Significant Data
  Fiduciary duties (r. 13), data-principal rights (r. 14), cross-border (r. 15).

On the same 18-month date, DPDP **s. 44(2)** omits IT Act **s. 43A** (the Act
text reads "section 43A shall be omitted"), and the SPDI Rules 2011 lapse with
it. Until then, s. 43A + SPDI remain the enforceable baseline, and the Board
cannot levy DPDP penalties before the Schedule / s. 33 commence.

**Date note:** checks use **`2027-05-13`**, derived from the primary gazette
(published 13 Nov 2025 + 18 months). The repo's `_EXAMPLE.yaml` and the project
brief use **14 May 2027**; secondary trackers split between 13 and 14 May because
some report the notification date as 14 Nov. The primary gazette says 13 Nov, so
these checks use 13 May 2027. Treat the exact day as subject to a one-day
computation question and confirm with counsel.

**Status as of Dec 2026 (post-notification updates):** the Board's *provisions*
commenced on 13 Nov 2025, but its **members were not yet appointed** — MeitY
advertised the Chairperson and Member posts in mid-2026 and, per public trackers
through autumn 2026, no appointments had been reported. Secondary sources also
mention a possible "Removal of Difficulties" clarification on ss. 9–10 and a
Supreme Court challenge to the RTI amendment in s. 44(3); neither was verified
against a primary source here.

---

## Statute 1 — DPDP Act 2023 + DPDP Rules 2025 (duties from 13 May 2027)

**What it requires.** A *data fiduciary* (whoever decides why and how personal
data is processed) owes duties to each *data principal*:

- **Notice & consent (Act s. 5–6; Rule 3).** Give an itemised, plain-language
  notice of purpose, rights and how to withdraw consent and complain. Consent must
  be free, specific, informed, unconditional, unambiguous and by clear affirmative
  action. Notice must be available in English and the 22 Eighth-Schedule
  languages. → `DP-01`, `DP-02`.
- **Consent withdrawal (Act s. 6(4)–(6)).** As easy to withdraw as to give; on
  withdrawal, stop processing within a reasonable time. → `DP-03`.
- **Purpose limitation & minimisation (Act s. 4, 6(1)).** Process only for the
  consented purpose; collect only what that purpose needs. → `DP-04`.
- **Data-principal rights (Act s. 11–14; Rule 14).** Access summary,
  correction/erasure, grievance redressal, and nomination. → `DP-05`, `DP-06`.
- **Children's data (Act s. 9; Rule 10, Rule 12).** Verifiable parental/guardian
  consent for under-18s; no tracking, behavioural monitoring or targeted
  advertising at children. Rule 12 lists narrow exempted classes (health,
  education, child-safety). → `DP-07`.
- **Significant Data Fiduciary (Act s. 10; Rule 13).** If Government notifies an
  entity as an SDF, it must — once every 12 months — run a Data Protection Impact
  Assessment and audit and report observations to the Board, verify its
  algorithmic software does not risk data-principal rights, and keep
  Government-specified data (and its traffic data) from leaving India. → `DP-08`.
- **Security safeguards (Rule 6).** Minimum measures: encryption / masking /
  tokenisation, access control, logging with monitoring, backups, **one-year log
  retention**, and security terms in the processor contract. → `DP-15`.
- **Breach intimation (Act s. 8(6); Rule 7).** Intimate each affected principal
  without delay (via their user account / registered channel) with prescribed
  content; intimate the Board without delay and file a **detailed report within
  72 hours** (extendable on written request). → `DP-10` (distinct from the live
  CERT-In duty).
- **Retention & erasure (Act s. 8(7); Rule 8 + Third & Seventh Schedules).** Erase
  when consent is withdrawn or the purpose is served; for Third-Schedule classes
  (e-commerce, online gaming, social media over notified thresholds) erase after
  the specified inactivity period with **48 hours' advance notice**; Seventh-
  Schedule processing is retained at least one year. → `DP-11`.
- **Cross-border transfer (Act s. 16; Rule 15).** Transfers abroad are permitted
  subject to requirements the Central Government may specify by order for a foreign
  State or entities under its control; SDF localisation (r. 13(4)) can also apply.
  → `DP-12`.
- **Responsibility is non-waivable (Act s. 8(1)–(2); Rules 6–7).** The fiduciary
  stays responsible for data in its control even when a processor handles it, and
  engages a processor only under contract. A "not liable for breaches" clause does
  not remove the statutory security and notification duties. → `DP-13`.

**What trips a violation.** A privacy policy that cites only the IT Act; bundled
or pre-ticked consent; no withdrawal control; over-collection beyond purpose; no
published rights/grievance route; child-directed tracking without guardian
consent; no breach-notification plan; indefinite retention; unrestricted overseas
transfer; a terms clause disclaiming breach liability.

**Enforcement timing.** Substantive duties and penalties (the Act's Schedule sets
caps up to ₹250 crore) from 13 May 2027; Consent Manager provisions are live from
13 Nov 2026; the Board is constituted in law but members were not yet appointed as
of late 2026.

**Sources.**
- DPDP Rules 2025 — G.S.R. 846(E), 13 Nov 2025 (MeitY gazette PDF): https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf
- DPDP Act 2023 (MeitY PDF): https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf
- MeitY data-protection framework: https://www.meity.gov.in/data-protection-framework

---

## Statute 2 — IT Act 2000 s. 43A + SPDI Rules 2011 (the LIVE baseline)

**What it requires.** A body corporate handling *sensitive personal data or
information* (passwords, financial, health, biometric, etc.) must:

- Publish a **privacy policy** stating the data collected, purpose, disclosure
  practices and security measures (**SPDI Rule 4**). → `DP-14`.
- Obtain **consent** (in writing, including electronically) before collecting
  sensitive data, and give notice at collection (**SPDI Rule 5**).
- Maintain **reasonable security practices**; IS/ISO/IEC **27001** is a recognised
  standard (**SPDI Rule 8**). → `DP-15`.

**What trips a violation.** No published policy, a policy missing the Rule 4
elements, collecting sensitive data without consent, or negligent security that
causes wrongful loss or gain (the s. 43A compensation hook).

**Enforcement timing.** In force **now**; s. 43A and the SPDI Rules are omitted by
DPDP s. 44(2) on **13 May 2027**. This is the regime a reviewer should test
against today.

**Sources.**
- SPDI Rules 2011 (PRS India copy of the IT Rules 2011): https://prsindia.org/files/bills_acts/bills_parliament/2011/IT_Rules_2011.pdf
- IT Act 2000 (MeitY): https://www.meity.gov.in/content/information-technology-act-2000

---

## Statute 3 — CERT-In Directions 2022 (breach reporting, LIVE)

**What it requires.** Under IT Act **s. 70B(6)**, the CERT-In Directions of
**28 Apr 2022** (in force 27 Jun 2022) require any body corporate, intermediary or
service provider to report listed cyber incidents to CERT-In **within 6 hours** of
noticing them, retain ICT logs **180 days within India**, and sync system clocks to
NIC/NPL. → `DP-09`.

**What trips a violation.** No incident-response runbook naming CERT-In and the
6-hour window; logs not retained in India; no reporting on a listed incident.
This duty is **separate from and additional to** the DPDP breach duty (`DP-10`).

**Enforcement timing.** Live since 27 Jun 2022; non-compliance can draw action
under IT Act s. 70B.

**Sources.**
- CERT-In Directions 70B (28 Apr 2022): https://www.cert-in.org.in/Directions70B.jsp

---

## Statute 4 — Aadhaar Act 2016 s. 57 (partly struck down) + Income-tax PAN rule

**What it requires.** A private entity **cannot compel Aadhaar** to authenticate a
contract — Aadhaar Act **s. 57** was struck down insofar as it permitted body
corporates / private entities to demand Aadhaar, in *Justice K.S. Puttaswamy
(Retd.) v. Union of India* (judgment 26 Sep 2018). Identity numbers (Aadhaar, PAN)
should be collected only where a law requires it; PAN quoting is mandatory for
specified transactions above the Income-tax threshold (Rule 114B, re-numbered as
Rule 159 under the 2026 Income-tax Rules — verify the current figure). → `DP-17`.

**What trips a violation.** Mandating Aadhaar for an ordinary retail purchase, or
collecting Aadhaar/PAN with no legal basis or stated purpose — an indicator-level
over-collection flag for counsel.

**Enforcement timing.** Live (Puttaswamy is binding; the PAN rule is in force).

**Sources.**
- Puttaswamy (Aadhaar) judgment, 26 Sep 2018 (Indian Kanoon): https://indiankanoon.org/doc/127517806/
- Income-tax Rule 114B: https://www.incometaxindia.gov.in/w/rule-114b

---

## Cookies & consent banners

India has **no cookie-specific statute**. Non-essential cookies and trackers are
governed by the general DPDP consent standard: affirmative, unbundled consent,
with a **reject option as easy as accept** and a way to change the choice later.
Non-essential trackers should not load before consent. A registered **Consent
Manager** may mediate this (Rule 4, in force from 13 Nov 2026). → `DP-16`.

---

## Processor vs fiduciary — white-label SaaS / marketplaces

Role allocation matters where a platform processes data on a merchant's behalf.
The **merchant is usually the fiduciary** and the **platform the processor**, which
may be engaged only under a valid contract (Act s. 8(2); and Rule 6(1)(f) requires
security terms in that contract). But if the platform reuses the merchant's
end-customer data for its own purposes (cross-marketing, model training), it
becomes a **fiduciary in its own right** and needs its own consent basis. → `DP-18`.

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| DP-01 | Privacy policy reflects DPDP, not only IT Act | DPDP | 2027-05-13 | hard |
| DP-02 | Consent free, specific, affirmative | DPDP | 2027-05-13 | hard |
| DP-03 | Consent withdrawal as easy as giving | DPDP | 2027-05-13 | hard |
| DP-04 | Purpose limitation & minimisation | DPDP | 2027-05-13 | indicator |
| DP-05 | Data-principal rights published | DPDP | 2027-05-13 | hard |
| DP-06 | Grievance redressal + Board escalation | DPDP | 2027-05-13 | hard |
| DP-07 | Children's data — parental consent | DPDP | 2027-05-13 | hard |
| DP-08 | Significant Data Fiduciary duties (r. 13) | DPDP | 2027-05-13 | indicator |
| DP-09 | CERT-In 6-hour reporting + logs | CERT-In | live | indicator |
| DP-10 | DPDP breach intimation (Board + users) | DPDP | 2027-05-13 | indicator |
| DP-11 | Retention limited; erasure | DPDP | 2027-05-13 | indicator |
| DP-12 | Cross-border transfer restrictions | DPDP | 2027-05-13 | indicator |
| DP-13 | No breach-liability disclaimer clause | DPDP | 2027-05-13 | hard |
| DP-14 | Published privacy policy (SPDI Rule 4) | IT Act 43A/SPDI | live | hard |
| DP-15 | Reasonable security practices | SPDI / DPDP r. 6 | live | indicator |
| DP-16 | Cookie/consent banner quality | DPDP | 2027-05-13 | indicator |
| DP-17 | No forced Aadhaar; no PAN over-collection | Aadhaar/IT | live | indicator |
| DP-18 | Processor vs fiduciary contracted | DPDP | 2027-05-13 | indicator |

DP-01 intentionally mirrors the privacy-policy check in `_EXAMPLE.yaml`; the
example file is left untouched.

---

*Not legal advice — verify with counsel.*
