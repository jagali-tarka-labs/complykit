# Payments / RBI

Compliance checks for the **payment flow** of an Indian storefront or app: who may
accept and settle money, how card data must be handled, KYC, digital lending / BNPL,
and recurring gold-scheme debits. Machine-readable checks live in
[`checks/payments-rbi.yaml`](../checks/payments-rbi.yaml) (ID prefix **PAY-**).

As of: **2026-12-01**. Figures change — each check carries a `verification` field;
confirm against the RBI primary source before relying on it.

## Who holds which duty

Most of these obligations fall on a **regulated entity** (bank, NBFC, Payment
Aggregator, lender), not on an ordinary merchant. A merchant using a **licensed
gateway inherits** onboarding, card-data and settlement obligations by contract, but
the **gateway holds the PA licence**. The exceptions that bite a merchant directly are
**card-data storage (PAY-02)** and, for a marketplace that pools and settles other
sellers' funds, **needing PA authorisation itself (PAY-01)**.

## Checks

| ID | Title | Severity | Type | Enforceable from |
|----|-------|----------|------|------------------|
| PAY-01 | Payments routed through an RBI-authorised Payment Aggregator | high | indicator | live |
| PAY-02 | Customer card credentials (CoF) not stored by the merchant or aggregator | critical | hard | live |
| PAY-03 | Card-on-File tokenisation with explicit consent, AFA and de-registration | medium | indicator | live |
| PAY-04 | Payment infrastructure meets PCI-DSS / PCI-SSF expectations | medium | indicator | live |
| PAY-05 | Merchant funds held in escrow; settlement timeline disclosed | medium | indicator | live |
| PAY-06 | KYC / customer due diligence performed under PMLA and RBI KYC Direction | medium | indicator | live |
| PAY-07 | Credit / BNPL / EMI offerings comply with the RBI Digital Lending Directions | high | indicator | live |
| PAY-08 | Default Loss Guarantee (DLG/FLDG) within the RBI cap for partner-lending | medium | indicator | live |
| PAY-09 | Gold / instalment savings-scheme debits use compliant recurring e-mandates | medium | indicator | live |
| PAY-10 | Cross-border collections use a PA-CB authorised entity | medium | indicator | live |
| PAY-11 | Additional Factor Authentication applied to card / digital transactions | medium | indicator | live |
| PAY-12 | Payment-system data stored only in India (data localisation) | medium | indicator | live |

`hard` = a violation visible in the product/code (e.g. raw card storage). `indicator` =
a duty verified against a provider or contract — flag for counsel.

## Key instruments (as of 2026-12-01)

| Instrument | Reference | Covers |
|------------|-----------|--------|
| Master Direction — Regulation of Payment Aggregators | **RBI/DPSS/2025-26/141**, 15.09.2025 (updated 11.11.2026); replaces the 2020 PA/PG guidelines | PA authorisation, net worth, escrow, card-data, PCI (PAY-01, 02, 04, 05, 11) |
| PA non-bank net worth | Rs 15 crore at application; Rs 25 crore by end of 3rd FY; maintained on an ongoing basis | PAY-01 |
| Card-on-File storage ban | RBI circular 24.06.2022, **eff 01.10.2022** — only issuers/networks may store CoF data | PAY-02 |
| Card-on-File tokenisation framework | RBI circular 07.09.2021 — consent + AFA + de-register | PAY-03 |
| KYC Master Direction (under PMLA 2002) | RBI MD on KYC, 2016, amended Jun & Aug 2025 | PAY-06 |
| RBI (Digital Lending) Directions, 2025 | **RBI/2025-26/36**, 08.05.2025; consolidates the 2022 Digital Lending Guidelines | PAY-07, PAY-08 |
| E-mandate framework | Digital Payments — E-mandate Framework, 21.04.2026; AFA + 24h pre-debit notice; non-AFA limit Rs 15,000 | PAY-09 |
| PA — Cross Border (PA-CB) | RBI circular 31.10.2023 | PAY-10 |
| Storage of Payment System Data | RBI/2017-18/153, 06.04.2018 — India-only storage | PAY-12 |

## Notes on specific checks

- **PAY-01 / marketplace trap:** a marketplace that collects buyer money and settles it
  to third-party sellers is performing aggregation. Either the funds route through an
  RBI-authorised PA, or the marketplace needs PA authorisation (Rs 15 cr net worth
  rising to Rs 25 cr). Banks do not need separate authorisation.
- **PAY-02 (critical, hard):** the one duty a merchant cannot outsource away — no full
  PAN/CVV/expiry in the merchant's or aggregator's database, servers or logs. Use
  network tokens. This is the strongest, most testable failure in the domain.
- **PAY-06 (KYC):** binds the regulated entity, not the ordinary merchant. **Jewellery
  lead:** a dealer in precious metals/stones can be a *reporting entity* under PMLA for
  high-value cash transactions — treat as a lead to verify, not an established fact.
- **PAY-09 (gold schemes):** auto-collected monthly gold "savings scheme" instalments
  are recurring debits → run them through the e-mandate framework (AFA registration,
  24-hour pre-debit notice, easy cancel). The **deposit nature** of such schemes is a
  **BUDS Act** question handled in the gold-scheme / consumer-protection domain — this
  domain covers only the payment flow and card-data handling.

## Changes vs the source brief

- **PA / PG guidelines:** the governing instrument is now the **Master Direction on
  Regulation of Payment Aggregators, RBI/DPSS/2025-26/141 (15 Sep 2025, updated
  11 Nov 2026)**, which **replaces the 2020 PA/PG guidelines** the brief referenced.
- **Digital Lending:** the 2022 Digital Lending Guidelines are now **consolidated into
  the RBI (Digital Lending) Directions, 2025** (RBI/2025-26/36, 8 May 2025) — cite the
  2025 Directions.
- **E-mandate detail added:** gold-scheme recurring debits are mapped to the **Digital
  Payments — E-mandate Framework (21 Apr 2026)** with the 24-hour pre-debit notice and
  Rs 15,000 AFA limit.
- **PCI-DSS** is included as an **RBI-mandated / contractual** expectation (PA MD para
  9(a)), **not** cited as a statute, per the brief's steer.

## Unverified / confirm before relying

- **PAY-08 (DLG/FLDG cap):** the 5% cap is from **secondary sources** (2023 DLG
  guidance); Chapter VI of the 2025 Directions was **not read in full** — confirm the
  current cap and permitted forms.
- **PAY-10 (PA-CB):** existence of the cross-border PA framework is from general
  knowledge; confirm the **RBI PA-CB circular dated 31.10.2023**.
- **PAY-12 (data localisation):** the 06.04.2018 circular was **not re-read this
  session**; the rule is well established — confirm the circular text.
- **PAY-06 (KYC version):** RBI has moved some KYC duties into **entity-wise directions**
  (RRBs, SFBs) updated Sept 2026 — confirm the version applicable to your regulated
  entity.
- Primary **PA Master Direction, CoF circulars and e-mandate framework** (PAY-01 to 05,
  09, 11) were read from RBI's own pages and are marked `verified`.

## Cross-references

- **BUDS Act** deposit analysis for gold savings schemes → gold-scheme / consumer-
  protection domain.
- GSTIN display and tax-invoice duties on the payment receipt → **tax-gst** domain
  (TX-02, TX-03).

Not legal advice — verify with counsel.
