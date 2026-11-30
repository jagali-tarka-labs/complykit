# Advertising — UK compliance guide

This domain covers advertising and marketing claims. The UK uses a **two-layer**
model:

- **Self-regulation (live).** The **UK Code of Non-broadcast Advertising and Direct
  & Promotional Marketing (the CAP Code)**, written by CAP and enforced by the
  **Advertising Standards Authority (ASA)**. Breaches lead to rulings, adverse
  publicity and referral; CAP Code checks are therefore marked **indicator**.
- **Statutory overlap (live; strengthened 6 Apr 2025).** Misleading advertising can
  also be an unfair commercial practice under the **Digital Markets, Competition
  and Consumers Act 2024 (DMCCA)**, directly enforceable by the **CMA** with fines
  of up to **10% of global turnover**. These are marked **hard**.

Checks for this domain live in `checks/uk/advertising.yaml` (IDs `AD-01`–`AD-10`).

---

## Statute 1 — the CAP Code (ASA)

- **Not misleading (s.3).** No false, exaggerated or ambiguous claims, and no
  misleading omission. → `AD-01`.
- **Substantiation (rule 3.7).** Hold documentary evidence for objective claims
  before publishing. → `AD-02`.
- **Recognisable advertising + influencer/affiliate disclosure (rules 2.1, 2.3–
  2.4).** Ads must be obviously identifiable; paid/incentivised influencer and
  affiliate content must carry a clear **#ad**/"advertisement" label. Hidden
  commercial intent also breaches the DMCCA, so this is treated as **hard**. →
  `AD-03`.
- **Prices (rules 3.18–3.22).** Include non-optional taxes (VAT for consumers) and
  compulsory fees; flag unavoidable extras. → `AD-04`.
- **Testimonials & endorsements (rules 3.45–3.52).** Genuine, documented and
  permissioned; incentivised endorsements disclosed (aligns with the DMCCA
  fake-reviews ban). → `AD-05`.
- **Comparisons (rules 3.33–3.37).** Like-for-like, verifiable, not denigratory.
  → `AD-06`.
- **"Free" and trials (rules 3.23–3.26).** No cost hidden behind "free"; disclose
  trial-to-paid terms up front. → `AD-07`.
- **Sales promotions (s.8).** Publish significant conditions; administer fairly.
  → `AD-08`.
- **Children (s.5).** No exploitation of credulity, no direct exhortation to buy or
  pester, and product-specific age rules. → `AD-09`.

**Sources.**
- CAP Code: https://www.asa.org.uk/codes-and-rulings/advertising-codes/non-broadcast-code.html
- ASA influencers guide: https://www.asa.org.uk/resource/influencers-guide.html

---

## Statute 2 — DMCCA / CMA overlap

Where advertising could materially deceive the average consumer — false scarcity or
urgency, bait pricing, fake endorsements, drip pricing — it is a **misleading
action or omission** under the DMCCA, enforceable directly by the CMA (in force
**6 April 2025**). Treat high-impact claims as a statutory matter, not merely a CAP
Code one. → `AD-10` (and see the consumer guide, `CP-09`–`CP-11`).

**Sources.**
- DMCCA 2024: https://www.legislation.gov.uk/ukpga/2024/13/part/4
- CMA unfair-practices guidance: https://www.gov.uk/government/publications/guidance-on-unfair-commercial-practices

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| AD-01 | Not misleading | CAP s.3 | live | indicator |
| AD-02 | Substantiation of objective claims | CAP 3.7 | live | indicator |
| AD-03 | Ads identifiable; #ad disclosure | CAP/DMCCA | live | hard |
| AD-04 | Accurate, inclusive prices | CAP 3.18 | live | indicator |
| AD-05 | Genuine, documented testimonials | CAP/DMCCA | live | indicator |
| AD-06 | Fair comparative advertising | CAP 3.33 | live | indicator |
| AD-07 | Accurate "free"/trial claims | CAP 3.23 | live | indicator |
| AD-08 | Fair sales promotions | CAP s.8 | live | indicator |
| AD-09 | Responsible advertising to children | CAP s.5 | live | indicator |
| AD-10 | DMCCA/CMA misleading-practices overlap | DMCCA 2024 | 2025-04-06 | hard |

---

Not legal advice — verify with counsel.
