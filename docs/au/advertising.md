# Advertising & Marketing — AU compliance guide

This domain covers advertising and promotion to Australian consumers. It rests on
two layers:

- **Law:** the **Australian Consumer Law (ACL)** — Schedule 2 to the Competition and
  Consumer Act 2010 (Cth) — enforced by the **ACCC**. The same misleading-conduct and
  false-representation prohibitions that govern selling also govern advertising.
- **Self-regulation:** the **AANA Code of Ethics** and related AANA codes
  (e.g. the Children's Advertising Code), administered by **Ad Standards**. Not
  statute, but industry-binding; complaints are determined by Ad Standards.

All checks are **live**. They live in `checks/au/advertising.yaml` (IDs `AD-01`–`AD-08`).

---

## What the ACCC enforces

- **Truthful, substantiated claims (ss. 18, 29).** Hold evidence for every
  performance, quality, benefit or comparative claim **before** it runs; the ACCC
  can issue a substantiation notice. → `AD-01`.
- **Influencer / paid-partnership disclosure.** Undisclosed paid, gifted or affiliate
  promotion is misleading conduct; the AANA Code also requires advertising to be
  **clearly distinguishable**. Label with "#ad" / "paid partnership". → `AD-02`.
- **No fake reviews or testimonials (s. 29(1)(e)).** No fabricated reviews, no posing
  as a customer, no undisclosed incentives, no selective suppression of negatives.
  → `AD-03`.
- **Genuine was/now pricing (s. 29(1)(i)).** The "was" price must be a real, recent
  selling price; no permanent "sales". → `AD-04`.
- **All-inclusive advertised price (s. 48).** Advertise a prominent single total
  including taxes and unavoidable fees. → `AD-05`.
- **Environmental claims (greenwashing).** "Carbon neutral", "eco", "recyclable",
  "sustainable" claims must be specific and substantiated; the ACCC is actively
  enforcing. → `AD-06`.
- **No undisclosed drip pricing / hidden conditions in promotions.** Disclose
  material conditions with the headline claim. The forthcoming **Unfair Trading
  Practices** reform (from **1 Jul 2027**, see `checks/au/consumer.yaml` `CP-10`)
  will tighten this further. → `AD-07`.

---

## AANA self-regulation

The **AANA Code of Ethics** (e.g. clause 2.7 — advertising must be clearly
distinguishable) and the **Children's Advertising Code** apply to advertising
content and to advertising directed at children. Breaches are determined by **Ad
Standards**; while not statutory penalties, adverse determinations carry reputational
and platform consequences. Child-directed or heavily targeted advertising should be
reviewed against these codes. → `AD-08`.

---

## Verification notes

The core ACL advertising prohibitions (ss. 18, 29, 48) and ACCC positions on
influencers, fake reviews and greenwashing are verified against ACCC guidance
(2026-12-01). Specific subsection references (s. 29(1)(e), s. 29(1)(i), s. 219
substantiation notices) and the AANA clause numbering are cited from recall and
should be confirmed against the current text.

**Sources.**
- ACCC advertising & selling risks: https://www.accc.gov.au/business/advertising-and-promotions/managing-advertising-and-selling-risks
- ACCC influencers & the ACL: https://www.accc.gov.au/about-us/publications/influencers-and-the-australian-consumer-law
- ACCC managing online reviews: https://www.accc.gov.au/business/advertising-and-promotions/managing-online-reviews
- ACCC greenwashing: https://www.accc.gov.au/business/advertising-and-promotions/greenwashing
- AANA Code of Ethics: https://aana.com.au/self-regulation/codes-guidelines/code-of-ethics/
- Ad Standards: https://adstandards.com.au/

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| AD-01 | Truthful, substantiated claims | ACL ss.18/29 | live | hard |
| AD-02 | Influencer/paid-partnership disclosure | ACL s.18 + AANA | live | indicator |
| AD-03 | No fake reviews/testimonials | ACL s.29(1)(e) | live | hard |
| AD-04 | Genuine was/now pricing | ACL s.29(1)(i) | live | hard |
| AD-05 | All-inclusive advertised price | ACL s.48 | live | hard |
| AD-06 | Substantiated environmental claims | ACL ss.18/29 | live | indicator |
| AD-07 | No undisclosed drip pricing in promos | ACL ss.18/48 | live | hard |
| AD-08 | AANA Codes (targeted/children's ads) | AANA Codes | live | indicator |

---

Not legal advice — verify with counsel.
