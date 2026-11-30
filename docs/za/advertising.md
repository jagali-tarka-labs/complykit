# Advertising — South Africa compliance guide

This domain covers advertising and marketing claims by a South Africa-facing
brand. Two layers apply:

- **Self-regulation — the Advertising Regulatory Board (ARB)** and its **Code of
  Advertising Practice**. The ARB is the industry body that **replaced the
  Advertising Standards Authority (ASA)** from 2018. It handles complaints about
  advertising content (identifiability, honesty, substantiation, comparative ads,
  children, etc.).
- **Statute — the Consumer Protection Act 68 of 2008 (CPA)**, which makes
  **misleading and bait marketing unlawful** (ss.29–31, 41) with real penalties.

Checks for this domain live in `checks/za/advertising.yaml` (IDs `AD-01`–`AD-08`).

---

## Status nuance — what the ARB Code can and cannot do

The ARB Code **binds ARB members**. Following the **Bliss Brands v ARB** litigation
(**SCA 2022**, with a **Constitutional Court** leave application dismissed in
**2023**), the position is:

- The ARB **may rule** on a **non-member's** advertising **for the benefit of its
  members**, but such a ruling is **not legally binding or directly enforceable**
  against a non-member.
- In practice an adverse ARB ruling still bites, because member media, platforms
  and agencies may **refuse to carry** the advertising.

For this reason, **ARB-Code-only duties are marked `indicator`** (flag for
counsel/brand), while duties that also rest on the **CPA are `hard`** (statutory,
enforceable).

---

## What the rules require

- **Identifiable advertising (AD-01).** Ads, advertorials, native content and paid
  placements must be clearly recognisable as advertising. *ARB Code — indicator.*
- **Truthful claims (AD-02).** No false, misleading or deceptive claims about
  goods, price, benefits or sponsorship. *CPA s.29 + ARB Code — hard.*
- **Substantiation (AD-03).** Hold documentary evidence for every objective claim
  **before** publishing. *ARB Code — indicator.*
- **Influencer disclosure (AD-04).** Paid or incentivised influencer/endorsement
  posts must **clearly disclose** the commercial relationship (e.g. **#Ad /
  #Sponsored**) and reflect genuine opinion. *ARB Code — indicator.*
- **Comparative advertising (AD-05).** Compare like with like, substantiate, do not
  disparage. *ARB Code — indicator.*
- **Price / discount / "free" claims (AD-06).** Genuine reference ("was") prices, no
  **bait marketing**, honest "free" offers. *CPA ss.29–30 + ARB Code — hard.*
- **Genuine testimonials/reviews (AD-07).** Real, verifiable, honest; disclose any
  incentive; no fabricated reviews. *ARB Code + CPA s.41 — indicator.*
- **Advertising to children (AD-08).** Not exploitative of children's credulity; no
  pestering appeals; sector appendices (e.g. HFSS food) add limits. *ARB Code —
  indicator.*

**Enforcement.** ARB — complaint rulings, ad withdrawal, and member-media
refusal-to-carry. CPA — the National Consumer Commission and National Consumer
Tribunal can order withdrawal and impose **administrative fines up to R1 million or
10% of annual turnover**.

**Sources.**
- ARB Code of Advertising Practice: https://arb.org.za/advertising-code/
- CPA full text: https://www.gov.za/sites/default/files/gcis_document/201409/a68-08.pdf

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| AD-01 | Advertising is identifiable | ARB Code | live | indicator |
| AD-02 | Truthful, non-misleading claims | CPA s.29 + ARB | 2011-04-01 | hard |
| AD-03 | Claims substantiated before publishing | ARB Code | live | indicator |
| AD-04 | Influencer/endorsement disclosure | ARB Code | live | indicator |
| AD-05 | Fair comparative advertising | ARB Code | live | indicator |
| AD-06 | Honest price / "free" / discount claims | CPA s.30 + ARB | 2011-04-01 | hard |
| AD-07 | Genuine testimonials/reviews | ARB Code + CPA s.41 | live | indicator |
| AD-08 | Responsible advertising to children | ARB Code | live | indicator |

---

Not legal advice — verify with counsel.
