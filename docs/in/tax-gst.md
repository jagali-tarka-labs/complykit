# Tax / GST

Compliance checks for Indian **GST and direct-tax** obligations of online sellers,
marketplaces and jewellers. Machine-readable checks live in
[`checks/tax-gst.yaml`](../checks/tax-gst.yaml) (ID prefix **TX-**). This doc is the
human companion: what each check means, the current rates, and what changed since
the source brief.

As of: **2026-12-01**. Rates and thresholds change frequently — every check carries a
`verification` field; confirm against the primary source before relying on it.

## Checks

| ID | Title | Severity | Type | Enforceable from |
|----|-------|----------|------|------------------|
| TX-01 | GST registration obtained where threshold crossed or supply is inter-state / via e-commerce | high | indicator | live |
| TX-02 | GSTIN displayed on the storefront and on tax invoices | high | hard | live |
| TX-03 | Tax invoice carries all mandatory particulars (GSTIN, HSN, place of supply, tax split) | medium | indicator | live |
| TX-04 | Prices shown inclusive of all taxes — no drip pricing | high | hard | live |
| TX-05 | TCS under GST s.52 collected and remitted by the e-commerce operator | medium | indicator | live |
| TX-06 | E-invoicing (IRN) generated where turnover exceeds the threshold | medium | indicator | live |
| TX-07 | GST on gold / jewellery charged at the correct rate (3% gold, making charges) | medium | indicator | live |
| TX-08 | TDS on e-commerce payments under s.194-O deducted by the operator | medium | indicator | live |
| TX-09 | Seller GSTIN / MSME disclosure to marketplace (CP E-Commerce Amendment Rules 2026) | medium | indicator | 2027-01-01 |
| TX-10 | Place of supply determined correctly — IGST vs CGST+SGST | low | indicator | live |
| TX-11 | Composition-scheme taxpayers do not sell through e-commerce operators | low | indicator | live |
| TX-12 | GST rate applied matches the notified slab for the product's HSN | low | indicator | live |

`hard` = a violation visible from the site/app (fail it). `indicator` = a back-office or
contestable duty — flag it for counsel rather than auto-failing.

## Rates & thresholds (as of 2026-12-01)

| Item | Current position | Source / note |
|------|------------------|---------------|
| GST registration threshold | Rs 40 lakh goods / Rs 20 lakh services (Rs 20L / Rs 10L special-category states) | CGST Act ss. 22-24 |
| Inter-state goods supply | Registration mandatory regardless of turnover | CGST Act s. 24 |
| E-commerce sellers | Registration mandatory; exception for small **intra-state goods** sellers via Notif 34/2023-CT | Notif 34/2023-CT |
| TCS under GST (s. 52) | **0.5%** of net taxable supplies (cut from 1%) | Notif 15/2024-CT, eff 10.07.2024 |
| E-invoicing threshold | Rs 5 crore aggregate turnover | since 01.08.2023 (Rs 2 cr cut *proposed, not notified*) |
| TDS on e-commerce (s. 194-O) | **0.1%** of gross sales (cut from 1%); Rs 5 lakh exemption for resident individuals/HUF with PAN | eff 01.10.2024; renumbered s. 393(1) under Income-tax Act 2025 from 01.04.2026 |
| GST on gold / jewellery | **3%** on metal value (retained under GST 2.0, 22.09.2025) | Notif 1/2017-CT (Rate) |
| GST on making charges | Commonly **5%** (job work) — **treatment disputed**, see TX-07 | CBIC — verify |
| Equalisation levy / digital tax | **Abolished** — see status note below | Finance Acts 2024 & 2025 |

## Status note — Equalisation Levy abolished

India's equalisation levy has been **fully withdrawn** and is no longer a live check:

- The **2% levy on non-resident e-commerce operators** was withdrawn with effect from
  **1 August 2024** (Finance Act 2024).
- The **6% levy on online advertising ("Google tax")** was abolished with effect from
  **1 April 2025** (Finance Act 2025 amendment).

India currently has **no dedicated digital services tax** on foreign technology
companies. Do not withhold or charge equalisation levy on digital-ad or e-commerce
payments. (Sources: Business Standard, Bloomberg Tax, Mondaq, Business Today.)

## Changes vs the source brief

- **TCS under GST (TX-05):** rate is now **0.5%**, not the older 1% — reduced by
  **Notification 15/2024-Central Tax** effective **10 July 2024**.
- **TDS s. 194-O (TX-08):** rate is now **0.1%** (cut from 1% on 1 Oct 2024); from
  **1 April 2026** the duty is carried under **s. 393(1)** of the **Income-tax Act,
  2025** (the 1961 Act's s. 194-O is superseded) — per secondary sources, confirm.
- **Equalisation levy:** the brief flagged "check if abolished" — it **is abolished**
  (both 2% and 6%); captured as a status note, not a check.
- **Gold making charges (TX-07):** the brief's "making charges 5% GST (verify)" is
  **genuinely disputed**. Most explainers apply 5% to separately-shown making charges;
  CBIC guidance cited by ClearTax/Bluestone treats the **3%** as covering the whole
  jewellery value whether or not making charges are shown separately. Left as an
  `indicator` pending the CBIC rate-notification text.
- **GSTIN display / inclusive pricing / r.6(5)(j):** adopted from the brief. The
  inter-state registration rule is **not** blanket — it is mandatory for goods but a
  small intra-state-only services supplier can stay below threshold (reflected in TX-01).

## Unverified / confirm before relying

- TCS 0.5% and e-invoicing Rs 5 cr rest on **secondary sources + notification numbers**;
  confirm against CBIC notification text.
- s. 194-O → s. 393 renumbering is from **secondary sources**; confirm in the
  Income-tax Act, 2025.
- **Gold making-charge GST treatment** is unsettled (TX-07).
- **TX-09 (CP E-Commerce Amendment Rules 2026, r. 6(5)(j), eff 1 Jan 2027):** taken from
  the task brief; primary notification URL not located.
- FirstCry drip-pricing CCPA fine and the exact LMPC/CCPA citations for TX-04 are from
  the brief / secondary sources; confirm the CCPA order.

## Cross-references

- Consumer-protection / e-commerce disclosure duties (price display, seller identity)
  overlap with the **consumer-protection** domain.
- Gold savings-scheme instalments touch the **payments-rbi** domain (PAY-09) and the
  **BUDS Act** deposit analysis in the gold-scheme domain.

Not legal advice — verify with counsel.
