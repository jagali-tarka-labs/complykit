# Sector pack: Jewellery / BIS hallmarking

Checks in `checks/sector-jewellery.yaml` (ID prefix **JW-**). This pack covers
BIS hallmarking and HUID, purity claims, price-component disclosure, GST, Legal
Metrology and buy-back for Indian gold-jewellery storefronts and marketplaces.

## Scope and key facts (verified 2026-12-01)

- **Mandatory hallmarking is district-by-district.** It began **w.e.f. 23 June
  2021** (first phase) and gold jewellery/artefacts may be sold only if
  hallmarked in **notified districts**, with coverage expanding. **Check the
  current BIS district list** — do not assume nationwide coverage and do not
  hard-code a district count (public figures conflict). Exemptions exist (e.g.
  small-turnover jewellers and certain item categories) — confirm the current
  BIS exemption list.
- **HUID.** Since **1 July 2021** the hallmark is three marks — the BIS logo, the
  purity/fineness grade, and a **6-digit alphanumeric HUID** — verifiable in the
  BIS Care app. Secondary sources also report that selling hallmarked gold
  *without* a HUID was separately prohibited from around April 2023; verify the
  exact BIS order if the date is load-bearing for you.
- **Six caratages.** Gold is hallmarked in **14K, 18K, 20K, 22K, 23K and 24K**
  (IS 1417). Advertised purity must match the hallmarked fineness.
- **Purity trap.** **916 = 22K gold; 925 (92.5%) = sterling *silver*.** A
  "92.5% BIS Hallmarked" badge on a gold product is a real misleading-claim
  finding under the Consumer Protection Act 2019.
- **Invoice (BIS FAQ Q18).** The bill must show, per article, a description, the
  net precious-metal weight, purity in carat and fineness, and the hallmarking
  charges, plus a statement that the buyer can verify purity at any
  BIS-recognised assaying and hallmarking centre.
- **GST.** GST on gold is **3%**. The treatment of **making charges is contested**
  — many sources apply 5% to a separately-billed making/job-work charge, others
  treat the sale as a 3% composite supply. JW-07 makes *itemisation* a hard check;
  JW-08 makes *rate correctness* an indicator to confirm against the CBIC rate
  notification.

## Checks

| ID | Title | Type | Severity |
|----|-------|------|----------|
| JW-01 | Hallmarked where hallmarking is notified | hard | critical |
| JW-02 | 6-digit HUID on each article | hard | high |
| JW-03 | Invoice records hallmark details | hard | high |
| JW-04 | Purity is one of six permitted caratages | hard | high |
| JW-05 | 916 vs 92.5 used correctly | hard | high |
| JW-06 | Making charges & wastage disclosed | indicator | medium |
| JW-07 | Gold / making / hallmark / GST itemised | indicator | medium |
| JW-08 | GST rate applied correctly | indicator | medium |
| JW-09 | Legal Metrology declarations on packed jewellery | indicator | medium |
| JW-10 | Bill states BIS purity-verification option | hard | low |
| JW-11 | Buy-back / exchange terms disclosed | indicator | medium |
| JW-12 | Stone weight not billed as gold | indicator | medium |

## Sources

- BIS Hallmarking FAQ — https://www.bis.gov.in/hallmarking-overview/hallmarking-faqs/hallmarking-faq
- BIS Hallmarking (jewellers) — https://www.bis.gov.in/hallmarking-jewellers/
- Sale of hallmarked gold without HUID prohibited (Vikaspedia) — https://en.vikaspedia.in/viewcontent/social-welfare/social-awareness/consumer-education/hallmarking-of-jewellery/sale-of-hallmarked-gold-without-huid-prohibited
- BIS hallmarking scheme (Lakshmikumaran & Sridharan) — https://lakshmisri.com/insights/articles/hallmarking-scheme-of-bis-safeguarding-the-purity-of-precious-metals
- PIB / consumer affairs — https://consumeraffairs.nic.in/sites/default/files/PIB1904262.pdf
- GST on gold (Razorpay) — https://razorpay.com/learn/gst-rates-on-gold/
- GST impact on gold (ClearTax) — https://cleartax.in/s/gst-impact-on-gold
- Legal Metrology packaged-commodity rules (Consumer Affairs) — https://consumeraffairs.nic.in/organisation-and-units/division/legal-metrology/updated-package-commodity-rule

## Caveats

- District coverage and the HUID-without-sale prohibition date change over time —
  confirm against the live BIS district list and the current hallmarking order.
- The GST making-charge treatment is genuinely disputed across sources; treat
  JW-08 as an escalation to a tax adviser, citing the CBIC entry.
- Legal Metrology applicability to loose/custom jewellery is fact-specific.

Not legal advice — verify with counsel.
