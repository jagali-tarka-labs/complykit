# Data Protection & Privacy — Singapore compliance guide

This domain covers how a Singapore-facing website, app or platform collects and
handles personal data under the **Personal Data Protection Act 2012 (PDPA)**,
regulated by the **Personal Data Protection Commission (PDPC)**.

The PDPA has been **live since 2014**. The **Personal Data Protection (Amendment)
Act 2020** added three headline changes on a staggered timeline:

- **Mandatory data breach notification** — in force **1 Feb 2021**.
- **Higher financial-penalty cap** — in force **1 Oct 2022**.
- **Data portability obligation (new Part 6B)** — **enacted but NOT yet in force**
  (no commencement notification found as of 2026-12-01).

Checks for this domain live in `checks/sg/data-protection.yaml` (IDs `DP-01`–`DP-10`).

---

## The core obligations (all LIVE)

The PDPA frames compliance as a set of named obligations on an *organisation*:

- **Consent (ss. 13–14, withdrawal s. 16).** Collect/use/disclose personal data
  only with consent for an appropriate purpose; consent can be withdrawn. → `DP-01`.
- **Deemed consent & exceptions (ss. 15–15A, s. 17 + First Schedule).** Deemed
  consent (incl. by notification) and the legitimate-interests / business-improvement
  exceptions have statutory conditions — legitimate interests needs a documented
  assessment. → `DP-02`.
- **Notification & purpose limitation (ss. 18, 20).** Tell individuals the purposes
  at/before collection; stay within them. → `DP-03`.
- **Access & correction (ss. 21–22).** Honour access and correction requests. → `DP-04`.
- **Accountability / DPO (s. 11(3), s. 11(5)).** Designate at least one **Data
  Protection Officer** and **make the DPO's business contact public** — applies to
  every organisation, including sole proprietors. → `DP-05`.
  **2024–25 note:** PDPC has pressed organisations to register DPO business-contact
  information (previously via ACRA BizFile+), and has treated failure to designate a
  DPO / publish contact details as an enforcement ground. The PDPC posted that **DPO
  registration on BizFile+ is unavailable from 1 Dec 2024 until further notice** — so
  verify the current registration route on the PDPC DPO page before advising a client.
  This is a *registration-channel* nuance; the underlying s. 11 duty is unchanged and
  live.
- **Protection & retention (ss. 24–25).** Reasonable security; stop retaining data
  once the purpose is served. → `DP-07`.
- **Transfer limitation (s. 26 + PDP Regulations 2021).** Overseas transfers need
  comparable-protection safeguards (contract, BCRs, certification). → `DP-08`.
- **Do Not Call (s. 43, Part 9).** Check the DNC register before telemarketing to a
  Singapore number, unless valid consent; identify the sender; don't hide CLI.
  → `DP-09` (see also the `spam` pack).

---

## Mandatory data breach notification — get the thresholds right

This is the highest-stakes check (`DP-06`, severity **critical**). Under **Part 6A
(ss. 26A–26E)** and the **PDP (Notification of Data Breaches) Regulations 2021**:

- A breach is **notifiable** if it (a) results in, or is likely to result in,
  **significant harm** to affected individuals (certain data categories are *deemed*
  to cause significant harm), **OR** (b) affects **not fewer than 500 individuals**
  (the prescribed number under **s. 26B(3)(a)**).
- **Notify the PDPC** as soon as practicable and in any case **within 3 calendar
  days** of determining a breach is notifiable.
- **Notify affected individuals** where significant harm is likely (with limited
  exceptions, e.g. encryption or remedial action making harm unlikely).
- PDPC guidance expects the **assessment** of whether a breach is notifiable to be
  completed promptly — as a rule of thumb, within **30 days** of having credible
  grounds.

**Sources.**
- Notification of Data Breaches Regulations 2021: https://sso.agc.gov.sg/SL/PDPA2012-S64-2021
- PDPC Guide on Managing and Notifying Data Breaches: https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Other-Guides/Guide-on-Managing-and-Notifying-Data-Breaches-under-the-PDPA-15-Mar-2021.pdf

---

## Enforcement — the financial-penalty cap

For contraventions of the data-protection provisions (Parts 3–6B) on or after
**1 Oct 2022**, the maximum financial penalty is **10% of the organisation's annual
turnover in Singapore** where that turnover **exceeds S$10 million**, and **S$1
million** otherwise. Note this is **Singapore turnover, not global turnover**. The Do
Not Call provisions (Part 9) carry a separate cap (up to **S$1 million**, or S$200,000
for an individual), and the address-harvesting / dictionary-attack offence (s. 48B)
is capped at **5% of Singapore turnover** above S$20 million. The cap sits in the docs,
not as a standalone check.

**Source.** Allen & Gledhill (1 Oct 2022 penalty increase):
https://www.allenandgledhill.com/sg/perspectives/articles/22616/sgkh-increased-maximum-financial-penalties-under-personal-data-protection-act-2012-from-1-october-2022

---

## Data portability — enacted, not yet in force

The **Data Portability Obligation (Part 6B)** would let individuals ask an
organisation to transmit their data to another organisation in a machine-readable
format. It was **enacted by the 2020 Amendment Act but has not been commenced**
(section 14 of the Amendment Act is absent from the 2021 and 2022 commencement
notifications, and no later commencement was found). Treat `DP-10` as a **readiness
indicator** only — do not fail a site for lacking portability today, but monitor the
PDPC for commencement. → `DP-10`.

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| DP-01 | Consent before collection | PDPA ss.13–14 | live | hard |
| DP-02 | Deemed consent / legitimate interests scope | PDPA ss.15–17 | live | indicator |
| DP-03 | Purpose notified & limited | PDPA ss.18,20 | live | hard |
| DP-04 | Access & correction | PDPA ss.21–22 | live | hard |
| DP-05 | DPO designated + contact public | PDPA s.11 | live | hard |
| DP-06 | Mandatory breach notification | PDPA Part 6A | 2021-02-01 | hard |
| DP-07 | Reasonable security & retention | PDPA ss.24–25 | live | indicator |
| DP-08 | Overseas transfer safeguards | PDPA s.26 | live | indicator |
| DP-09 | DNC check before marketing | PDPA s.43 | live | hard |
| DP-10 | Data portability readiness | PDPA Part 6B | not-yet-in-force | indicator |

Section numbers follow the current PDPA 2012 structure
(https://sso.agc.gov.sg/Act/PDPA2012); confirm exact section text on SSO before
relying on a citation.

---

Not legal advice — verify with counsel.
