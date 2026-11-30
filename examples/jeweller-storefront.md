# Worked example — a white-label jeweller storefront

This kit started as a reverse-engineering audit of **a mid-size Indian online jeweller**, a shop
running on a white-label SaaS platform ("SaaSGold"). The audit read the storefront,
its shipped JavaScript, and the platform's public API response (which carried every
policy text, the GSTIN field, payment config, and footer badges).

~15 defect classes surfaced. None were unique to this shop — they were the
*template's* defects, shipped to every tenant. Below, each finding maps to the
check ID that catches it, so you can see the checklist doing real work.

> Not legal advice — verify with counsel. IDs reference `../checks/in/*.yaml`.

| # | What was wrong | Check(s) | Statute | Severity |
|---|---|---|---|---|
| 1 | GSTIN field blank while 3% GST charged on products | `TX-02`, `MD-05` | CGST Act + E-Com Amendment r.6(5)(j) | high |
| 2 | No Grievance Officer named anywhere | `MD-03`, `IT-03` | E-Com Rules r.4(4)/(5) + IT Rules 2021 | high |
| 3 | Privacy policy cites only IT Act 2000, ignores DPDP 2023 | `DP-01` | DPDP Act 2023 | high |
| 4 | Collects / stores Aadhaar + PAN (retailer over-collection) | `DP-17` | Aadhaar Act + Puttaswamy + DPDP minimisation | high |
| 5 | Clause disclaiming liability for breaches "beyond our control" | `DP-13` | DPDP breach duty (unwaivable) | high |
| 6 | Gold scheme "redeemable only as jewellery, no cash refund", no stated regulatory status | `DEP-01` | BUDS Act 2019 / Chit Funds Act 1982 | high (indicator) |
| 7 | "Fast / Free Insured Shipping" badges vs "showroom pickup only" policy | `CP-04` | CPA 2019 — misleading practice | critical |
| 8 | "92.5% BIS Hallmarked" on a 22K/916 **gold** store; "15-day returns" badge vs non-refundable policy | `JW-05`, `CP-04` | BIS QCO + CPA 2019 | critical |
| 9 | No HUID / hallmark detail on gold products | `JW-02` | BIS Act 2016 + Hallmarking QCO | high |
| 10 | Headline price excludes GST (true payable higher) | `CP-01`, `TX-04` | E-Com price-incl-tax + Dark Patterns | high |
| 11 | Policies written for "mobile application" only, not the website | `TM-01` | CPA 2019 misleading-conduct | medium |
| 12 | Blanket non-refundable; forced arbitration; exclusive courts in one south-Indian city; liability capped | `CP-06`,`CP-07`,`CP-08`,`CP-09` | CPA 2019 unfair-contract | critical (unenforceable) |
| 13 | Copy-paste bleed: stray "Shipping Policy" section inside the Privacy Policy | `TM-02` | CPA 2019 quality of disclosure | medium |
| 14 | Identical auto-stamped policy dates; grievance contact a personal Gmail | `MD-03`, `TM-01` | Good-faith disclosure + IT Rules | medium |
| 15 | `account_cancellation_policy` and FAQ fields EMPTY (no working deletion method) | `PL-01`, `PL-02`, `TM-03` | Google Play account-deletion policy | critical / Play-blocker |

## What the example demonstrates

- **One template, many victims.** Because the defects live in the platform
  template, every tenant on SaaSGold inherits them. Running this checklist against
  *one* tenant tells you about *all* of them — and tells the platform what to fix
  once.
- **Severity is grounded, not inflated.** The DPDP findings (3, 5) are real but
  carry a runway to May 2027; they're `high`, not `critical`. The misleading
  badges and unenforceable clauses (7, 8, 12) bite today — those are `critical`.
- **`hard` vs `indicator`.** The gold-scheme finding (6) and the arbitration
  clause (12) are judgement calls flagged for counsel, not mechanical fails.

## How it was produced

Static read of the shipped JS bundle + a headless crawl + the platform's own
public API response (which over-shared: owner PII, payment config, and all policy
texts in one 67 KB blob). The legal review was then generalized into the checks in
this repo. The over-sharing and the expired TLS certificate were separate security
findings, out of scope for this legal example.
