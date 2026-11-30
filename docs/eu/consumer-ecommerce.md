# Consumer & e-Commerce — EU compliance guide

This domain covers the consumer-protection law an EU online shop must meet. Several
instruments stack:

- **Consumer Rights Directive 2011/83/EU (CRD)** — a **Directive**, via national
  law: pre-contract information, the 14-day withdrawal right, and button labelling.
- **"Omnibus" / Enforcement & Modernisation Directive (EU) 2019/2161** — amends
  **four** instruments (confirmed against the Omnibus text on EUR-Lex): the Unfair
  Contract Terms Directive 93/13/EEC, the **Price Indication Directive 98/6/EC** (the
  30-day prior-price rule), the **UCPD 2005/29/EC** (fake-review and ranking duties)
  and the **CRD 2011/83/EU** (personalised-pricing disclosure). Member States **apply
  its rules from 28 May 2022** (live).
- **Directive (EU) 2023/2673** — adds an online **withdrawal function** to the CRD;
  transposition **19 Dec 2025**, **applies from 19 June 2026**.
- **e-Commerce Directive 2000/31/EC** — identity, commercial-communication and
  ordering duties.
- **Geo-blocking Regulation (EU) 2018/302** — a **Regulation**, directly applicable
  since 3 Dec 2018.

Checks for this domain live in `checks/eu/consumer-ecommerce.yaml` (IDs `CP-01`–`CP-11`).

---

## What the law requires

- **Pre-contract information (CRD Art 6(1)).** Before the consumer is bound: main
  characteristics; trader identity, address and contact; **total price inclusive of
  taxes** and all charges; delivery/payment/performance; the **withdrawal right**;
  contract duration/termination. → `CP-01`.
- **14-day withdrawal (CRD Arts 9–16).** No reason, no cost beyond disclosed return
  postage; the period runs from delivery and **extends up to 12 months** if the
  right was not disclosed; Art 16 lists exemptions (custom goods, unsealed hygiene
  items, dated travel/accommodation). → `CP-02`, `CP-03` (model form).
- **Order-button labelling (CRD Art 8(2)).** The final button must read **"order
  with obligation to pay"** or an unambiguous equivalent, or the consumer is not
  bound. → `CP-04`.
- **Online withdrawal function (new CRD Art 11a, from Dir 2023/2673).** For
  online-concluded contracts, a prominent **"withdraw from contract here"** function,
  continuously available through the withdrawal period. **Applies from 19 June
  2026.** → `CP-05`.
- **Prior-price rule (Price Indication Directive 98/6/EC, new Art 6a(2), Omnibus).**
  A price-reduction announcement must show the **lowest price of the previous 30
  days** as the reference — blocking pre-sale price inflation. (Confirmed against the
  Omnibus text on EUR-Lex: the 30-day rule sits in 98/6/EC, not the CRD.) → `CP-06`.
- **Reviews (UCPD Art 7(6) + Annex I points 23b–23c, Omnibus).** State whether and
  how review authenticity is checked; fake/commissioned reviews are per-se banned
  under UCPD Annex I. → `CP-07`.
- **Personalised-pricing disclosure (CRD Art 6(1)(ea), Omnibus).** Tell the consumer
  when the price was personalised by automated decision-making. → `CP-08`.
- **e-Commerce duties (Dir 2000/31 Arts 5, 6, 10–11).** A complete imprint (identity,
  address, email, VAT), identifiable commercial communications, order
  acknowledgement, and an input-error-correction step. → `CP-09`.
- **Geo-blocking (Reg 2018/302 Arts 3–5).** No consent-less IP redirect, no blocking
  EU customers by country, no payment discrimination by account location. → `CP-10`.
- **Ranking transparency (UCPD Art 7(4a) + Annex I point 11a; marketplace variant
  CRD Art 6a(1)(a), Omnibus).** Disclose the main ranking parameters and clearly
  label paid placement. → `CP-11`.

**What trips a violation.** Prices shown without taxes; no 14-day withdrawal or a
restocking fee on an eligible sale; a bare "Order" button; a struck "was" price that
is not the 30-day low; undisclosed personalised pricing; no imprint; auto-redirecting
EU shoppers; undisclosed sponsored ranking.

**Enforcement.** National consumer authorities, coordinated under the CPC
Regulation; the Omnibus raised fines to at least **4% of annual turnover** (or
EUR 2 million where turnover is unavailable) for widespread cross-border
infringements.

---

## Dates to get right

| Instrument | Key date | Status (Dec 2026) |
|------------|----------|-------------------|
| CRD 2011/83 | in force (national law) | live |
| Omnibus 2019/2161 | rules **apply from 28 May 2022** | live |
| Withdrawal-function Dir 2023/2673 | transpose 19 Dec 2025, **apply 19 June 2026** | live, national transposition was still catching up through 2026 |
| Geo-blocking Reg 2018/302 | applicable 3 Dec 2018 | live |

---

## Sources

- CRD 2011/83/EU: https://eur-lex.europa.eu/eli/dir/2011/83/oj
- Omnibus Directive (EU) 2019/2161: https://eur-lex.europa.eu/eli/dir/2019/2161/oj
- Directive (EU) 2023/2673 (withdrawal function): https://eur-lex.europa.eu/eli/dir/2023/2673/oj
- e-Commerce Directive 2000/31/EC: https://eur-lex.europa.eu/eli/dir/2000/31/oj
- Geo-blocking Regulation (EU) 2018/302: https://eur-lex.europa.eu/eli/reg/2018/302/oj

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| CP-01 | Pre-contract information | CRD Art 6 | live | hard |
| CP-02 | 14-day withdrawal right | CRD Arts 9–16 | live | hard |
| CP-03 | Withdrawal info + model form | CRD Art 11 / Annex I | live | hard |
| CP-04 | "Order with obligation to pay" button | CRD Art 8(2) | live | hard |
| CP-05 | Online withdrawal function | CRD Art 11a (2023/2673) | 2026-06-19 | hard |
| CP-06 | Prior-price (30-day lowest) | Dir 98/6/EC Art 6a(2) (Omnibus) | live | hard |
| CP-07 | Review authenticity disclosure | UCPD Art 7(6) / Annex I 23b–23c | live | indicator |
| CP-08 | Personalised-pricing disclosure | CRD Art 6(1)(ea) | live | indicator |
| CP-09 | e-Commerce info + ordering duties | Dir 2000/31 Arts 5–11 | live | hard |
| CP-10 | No unjustified geo-blocking | Reg 2018/302 | live | indicator |
| CP-11 | Ranking / sponsored transparency | UCPD Art 7(4a) / Annex I 11a | live | indicator |

The Omnibus enforcement date (28 May 2022) and the CP-06/07/11 citations were
**verified against Directive (EU) 2019/2161 on EUR-Lex** on 2026-12-01 (the 30-day
prior-price rule is in the Price Indication Directive 98/6/EC, review and ranking
duties in the UCPD — not the CRD). Dir 2023/2673 (19 June 2026) was verified by web
search. Core CRD/e-Commerce/Geo-blocking article numbers (CP-01–04, 09, 10) are from
recall, not re-checked this session — confirm on EUR-Lex; each check's `verification`
field marks this.

---

Not legal advice — verify with counsel.
