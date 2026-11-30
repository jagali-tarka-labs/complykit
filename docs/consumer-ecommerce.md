# Consumer Protection & E-Commerce

A field guide to the checks in [`checks/consumer-ecommerce.yaml`](../checks/consumer-ecommerce.yaml).
It covers what an Indian online store or marketplace must disclose, and the consumer-protection
lines it must not cross. Prefixes: **MD-** = mandatory disclosures, **CP-** = consumer protection.

_Last reviewed: 2026-12-01._

## The legal stack

Three instruments do most of the work, plus one guideline:

1. **Consumer Protection Act, 2019 (CPA)** — the parent statute. Defines *unfair trade practice*
   (s. 2(47)), *misleading advertisement* (s. 2(28)) and *unfair contract* (s. 2(46)); gives
   consumers a forum where they reside (s. 34(2)); created the **CCPA** (Central Consumer
   Protection Authority) with power to act on misleading ads (s. 21).
2. **Consumer Protection (E-Commerce) Rules, 2020** — the operative rulebook for online sellers:
   identity disclosure, grievance officer (ack within **48 hours**, redress within **one month**),
   total price with breakup, return/refund/exchange/warranty terms, country of origin, and a
   blanket bar on unfair trade practice. **These duties are live today.**
3. **Consumer Protection (E-Commerce) (Amendment) Rules, 2026** — notified **9 September 2026**,
   in force **1 January 2027**. It tightens identity disclosure, adds a "copy of the recorded
   complaint" to the grievance duty, puts the 2023 dark-patterns guidelines on a statutory footing
   with an **annual self-audit and a displayed certificate**, requires a **30-day lowest-price**
   reference on any price reduction, makes sellers furnish **GSTIN/MSME** identifiers, labels
   sponsored listings, and limits how marketplaces use consumer data.
4. **Guidelines for Prevention and Regulation of Dark Patterns, 2023** — names 13 dark patterns
   (false urgency, basket sneaking, confirm shaming, forced action, subscription trap, interface
   interference, bait and switch, drip pricing, disguised advertisement, nagging, etc.). The CCPA
   is already enforcing these under the CPA; the 2026 amendment hard-wires them into the rules.

> **Rule numbers for the 2026 amendment come from law-firm analysis of the notification, not from a
> primary read of the Gazette.** Every amendment citation in the YAML carries
> "verify against Gazette (GSR)". Treat the numbers as a pointer, confirm the text before you rely
> on it in a filing.

## Two enforcement dates, one storefront

Most of what this domain checks is **live now** under the 2020 Rules and the CPA. A handful of
duties switch on **1 January 2027** under the amendment. For those (MD-04, MD-05, MD-09, MD-10,
CP-03) the right output before that date is "upcoming requirement", not "violation". The tests say
so explicitly.

A useful mental model:

- **Drip pricing is live, not 2027.** The CCPA fined **FirstCry ₹2 lakh in September 2025** for
  showing prices as "inclusive of all taxes" and then adding GST at checkout — a 27% advertised
  discount became ~18% once tax was applied. Disclaimers like "additional charges may apply" did
  **not** cure it. What the 2026 amendment adds is the *self-audit certificate*, not the ban.

## Mandatory disclosures (MD-)

| ID | Check | Enforceable from | Type |
|----|-------|------------------|------|
| MD-01 | Legal entity name and full address disclosed | live | hard |
| MD-02 | Customer-care phone and email published | live | hard |
| MD-03 | Grievance officer named + 48h ack / 1-month redress | live | hard |
| MD-04 | Complainant gets a copy of the recorded complaint | 2027-01-01 | hard |
| MD-05 | Sellers furnish GSTIN / MSME identifiers | 2027-01-01 | hard |
| MD-06 | Country of origin disclosed for goods | live | indicator |
| MD-07 | Return/refund/exchange/cancellation/warranty terms published | live | hard |
| MD-08 | Total price shown with a breakup of all charges | live | hard |
| MD-09 | Price cuts show the lowest price of the prior 30 days | 2027-01-01 | hard |
| MD-10 | Sponsored / advertised listings clearly labelled | 2027-01-01 | indicator |

Notes:

- **MD-01/02/03** are the identity trio. A brand name and a chat widget are not enough — you need a
  registered legal name, a postal address, a reachable phone/email, and a **named** grievance
  officer with the statutory timelines stated.
- **MD-05** is marketplace-scoped. A single-brand own-store does not "onboard sellers"; it files
  its own GST returns. The rule bites where a platform lists third-party sellers.
- **MD-08** overlaps with **CP-01** but is distinct: MD-08 is *"did you show a breakup at all?"*,
  CP-01 is *"did an all-inclusive claim turn out to be false at checkout?"*.
- **MD-09** needs you to **retain price history**. The reference price on a discount must be the
  genuine 30-day low, not an inflated MRP.

## Consumer protection (CP-)

| ID | Check | Enforceable from | Type |
|----|-------|------------------|------|
| CP-01 | No drip pricing — advertised price must be all-inclusive | live | hard |
| CP-02 | No dark patterns in the interface | live | hard |
| CP-03 | Annual dark-patterns self-audit + displayed certificate | 2027-01-01 | hard |
| CP-04 | Trust badges match the actual policy | live | hard |
| CP-05 | No misleading advertisement / false discount claims | live | indicator |
| CP-06 | No blanket non-refundable / denial of return for defects | live | indicator |
| CP-07 | Mandatory-arbitration clause doesn't bar the consumer forum | live | indicator |
| CP-08 | Jurisdiction-ouster clause doesn't bind the consumer | live | indicator |
| CP-09 | Liability-cap clause void for defect/deficiency | live | indicator |

Notes:

- **CP-01 vs CP-02.** Drip pricing *is* a dark pattern, but it earns its own hard check because it
  has been repeatedly enforced (FirstCry, Zepto). CP-02 is the broader sweep across the other 12
  patterns — walk the product, cart, checkout, signup and cancel flows.
- **CP-03 is not CP-02.** A displayed self-audit certificate (CP-03, from 2027) is paperwork; it
  does **not** prove the interface is clean. One commentary (Internet Freedom Foundation) notes that
  a prior voluntary self-audit round still left most self-declared-clean platforms using dark
  patterns. Always pair the certificate check with the behavioural check (CP-02).
- **CP-04 trust badges.** The classic failure is a "FREE SHIPPING" badge sitting above a policy that
  charges for delivery, or "easy returns" over a blanket non-returnable policy. A badge contradicted
  by the binding policy is a misleading claim.
- **CP-06 to CP-09 are the unfair-contract cluster, and they are *indicators*, not hard fails.**
  Whether a specific clause is "unfair" is for a consumer commission to decide — flag them for
  counsel, don't score them as automatic violations:
  - **CP-06** — a blanket "all sales final" that refuses even defective/wrong/damaged goods.
  - **CP-07** — a forced-arbitration clause cannot oust the consumer commission's jurisdiction.
  - **CP-08** — `courts of <city> only`: a consumer may still sue where they reside (s. 34(2)(d)).
  - **CP-09** — a liability cap ("limited to order value") does not shield the seller from liability
    for defect/deficiency. Note this one is an **inference** from s. 2(46); s. 2(46) does not name
    liability caps expressly, so counsel confirmation matters most here.

## How to run this domain

```bash
# validate the YAML against the schema
python3 tools/validate.py validate

# emit a hand-runnable checklist
python3 tools/validate.py checklist --format md > CHECKLIST.md
```

For each check, collect the evidence named in its `evidence` field (usually a policy page,
a product page, or a recorded purchase flow), apply the `test`, and record pass / fail / upcoming.
For 2027 checks, "upcoming" before 1 January 2027 is the correct result, not a fail.

## Sources

- Consumer Protection Act, 2019 — [India Code PDF](https://www.indiacode.nic.in/bitstream/123456789/18964/1/cpa.pdf);
  [consumerhelpline.gov.in](https://consumerhelpline.gov.in/public/knowledgebasedetails/Consumer%20Protection%20Act%202019)
- E-Commerce Rules 2020 — [Lakshmikumaran & Sridharan](https://www.lkslaw.com/insights/news/e-commerce-consumer-protection-e-commerce-rules-2020-notified);
  [Nyaaya explainer](https://nyaaya.org/legal-explainer/consumer-complaints-against-e-commerce-platforms/)
- E-Commerce Amendment Rules 2026 —
  [Bar & Bench law-firm analysis](https://www.barandbench.com/law-firms/view-point/consumer-protection-e-commerce-amendment-rules-2026-from-consumer-disclosure-to-platform-governance);
  [SCC Online](https://www.scconline.com/blog/post/2026/09/14/consumer-protection-e-commerce-amendment-rules-2026-explained/);
  [LiveLaw](https://www.livelaw.in/consumer-cases/government-amends-e-commerce-rules-to-strengthen-consumer-protection-550184);
  [Business Today (30-day price)](https://www.businesstoday.in/latest/corporate/story/new-e-commerce-rules-how-online-discounts-and-search-rankings-will-change-556704-2026-09-21)
- Dark patterns & enforcement —
  [Internet Freedom Foundation (self-audit critique)](https://internetfreedom.in/a-certificate-is-not-compliance-and-the-e-commerce-amendment-rules-2026-forget-that/);
  [AsiaIP (jurisprudence)](https://asiaiplaw.com/index.php/section/in-depth/misleading-ads-and-dark-patterns-evolving-jurisprudence-in-india)
- FirstCry drip-pricing order —
  [Inc42](https://inc42.com/buzz/ccpa-penalises-firstcry-for-misleading-ads-unfair-trade-practices/);
  [Storyboard18](https://www.storyboard18.com/advertising/ccpa-slaps-rs-2-lakh-fine-on-firstcry-for-misleading-ads-unfair-trade-practices-81643.htm)

---

Not legal advice — verify with counsel.
