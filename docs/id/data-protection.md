# Data Protection & Privacy (Indonesia)

A field guide to the checks in [`checks/id/data-protection.yaml`](../../checks/id/data-protection.yaml).
It covers what a website or app serving Indonesian users must do under Indonesia's Personal
Data Protection Law. Prefix: **DP-**.

_Last reviewed: 2026-12-01._

## The legal stack

1. **Law No. 27 of 2022 on Personal Data Protection ("UU PDP" / PDP Law)** — Indonesia's first
   omnibus data-protection statute, modelled partly on the GDPR. Enacted **17 October 2022** with a
   **two-year transition**; its substantive obligations have been **live since 17 October 2024**.
2. **Government Regulation No. 33 of 2026 (PP 33/2026)** — the long-awaited **implementing
   regulation**, promulgated **16 July 2026** and **effective 16 January 2027** (Art. 225, six
   months after promulgation). It fills in more than twenty matters the Law deferred: consent
   detail, cross-border transfer mechanics, the breach-notification clock, the DPO, impact
   assessments and sanction calculation. Organisations have until **16 January 2027** to meet the
   GR's new detailed obligations, but the **Law's own duties are already in force**.
3. **The supervisory authority is not yet established.** The PDP Law provides for a data-protection
   agency ("lembaga") accountable to the President. As of this review a dedicated agency has **not**
   been formally set up — a draft Presidential Regulation has circulated, and the **Ministry of
   Communication and Digital Affairs (Komdigi, formerly Kominfo)** acts in the interim. **Verify
   the current agency status before relying on any agency-specific process.**

> **The implementing-regulation question in the brief is now resolved:** the PDP Law's implementing
> GR **is issued** — it is **PP 33/2026**, effective 16 January 2027. What remains open is the
> **dedicated enforcement agency**, which is still pending establishment.

## Two clocks

- **Law duties = live (17 Oct 2024).** Notice, lawful basis, consent quality, data-subject rights,
  breach notification, DPO where triggered, children's data, cross-border rules — all enforceable now.
- **GR 33/2026 detail = 16 Jan 2027.** Where a check depends on the GR's finer mechanics (exact
  consent recording, transfer paperwork, the "breach established with certainty" clock-start), the
  honest output before 16 January 2027 is "upcoming detail", layered on a live baseline.

## The checks

| ID | Check | Type |
|----|-------|------|
| DP-01 | Privacy notice states legal basis + PDP content | hard |
| DP-02 | Consent valid, explicit, unbundled, recorded | hard |
| DP-03 | Data-subject rights published and exercisable | hard |
| DP-04 | 72-hour breach notice to agency + subjects | hard |
| DP-05 | DPO appointed where Art. 53 triggers apply | indicator |
| DP-06 | Specific (sensitive) data gets heightened protection | indicator |
| DP-07 | Children's data needs parental consent | hard |
| DP-08 | Cross-border transfer: adequacy / safeguards / consent | indicator |
| DP-09 | Controller–processor bound by a written instrument | indicator |
| DP-10 | Retention limited; deletion on purpose-end / withdrawal | indicator |

Notes:

- **DP-04 (breach, Art. 46).** The deadline is **72 hours (3 × 24)** to **both** the agency and the
  affected data subjects, with prescribed content (what data, when/how, remedial steps). GR 33/2026
  clarifies the clock starts only once the failure is **established with certainty on reasonable
  grounds** — a point to verify against the gazette.
- **DP-05 (DPO, Art. 53).** Three triggers — public-service processing; core activity requiring
  regular large-scale monitoring; or core activity of large-scale specific/criminal-data processing.
  The **Constitutional Court (Decision 151/PUU-XXII/2024)** read the Art. 53(1) "and" as **"and/or"**,
  so any single trigger suffices. Confirm the decision text with counsel.
- **DP-08 (transfer, Art. 56).** A cascade: **adequacy** (equal-or-higher protection) first, else
  **binding safeguards**, else **consent**. GR 33/2026 details the mechanism.
- **Article numbers** follow the PDP Law's own numbering; a few (e.g. DP-09's processor articles,
  DP-10's deletion article) are given per the Law's standard structure and flagged to verify the
  exact subsection against the gazette text.

## How to run this domain

```bash
.venv/bin/python tools/validate.py validate
.venv/bin/python tools/validate.py checklist --format md > CHECKLIST.md
```

For each check, collect the evidence named in its `evidence` field, apply the `test`, and record
pass / fail / N/A. Where a trigger (DP-05, DP-06) clearly does not apply, N/A is the correct result.

## Sources

- PDP Law compliance by Oct 2024 — [CMS](https://cms.law/en/int/legal-updates/compliance-with-indonesia-s-personal-data-protection-law-by-october-2024)
- GR 33/2026 implementing regulation — [Rajah & Tann](https://www.rajahtannasia.com/viewpoints/pdp-law-updates-the-pdp-implementing-regulation-is-out-and-it-clarifies-some-key-questions-under-indonesias-pdp-law/);
  [PwC Indonesia](https://www.pwc.com/id/en/pwc-publications/services-publications/digital-publications/government-regulation-33-2026-personal-data-protection.html)
- Law & practice overview — [Norton Rose Fulbright](https://www.nortonrosefulbright.com/en/knowledge/publications/31bce8f0/highlights-of-indonesias-personal-data-protection-law);
  [DLA Piper Data Protection (ID)](https://www.dlapiperdataprotection.com/?c=ID&t=law);
  [Chambers 2026](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/indonesia/law-and-practice)
- Breach notification — [Conventus Law](https://conventuslaw.com/report/pdp-law-and-data-breach-notification-requirements-in-indonesia/)
- National legal database (primary texts) — [peraturan.go.id](https://peraturan.go.id)

---

Not legal advice — verify with counsel.
