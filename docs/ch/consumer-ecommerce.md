# Consumer & e-commerce — Switzerland (CH) compliance guide

This domain covers the duties a Swiss online shop owes its consumers. Three
instruments do the work:

- **Unfair Competition Act (UWG / LCD, SR 241), Art 3(1)(s)** — the **e-commerce
  disclosure rule**: a trader offering goods/services online must give clear,
  complete **identity and contact details (incl. email)**, indicate the **steps** to
  conclude the contract, provide **technical means to detect and correct input
  errors** before the order is sent, and **confirm the order without delay**.
- **Price Indication Ordinance (PBV / OIP, SR 942.211)** — the **total-price rule**:
  the **actual price to be paid in Swiss francs**, including **VAT and all
  non-optional surcharges**, must be shown.
- **Code of Obligations (OR / CO, SR 220)** — general contract and warranty rules.

Checks for this domain live in `checks/ch/consumer-ecommerce.yaml` (IDs `CP-01`–`CP-09`).

---

## The big contrast: no general online withdrawal right

**Swiss law gives online buyers no general cooling-off / right of withdrawal.** The
statutory withdrawal right in **CO Art 40a ff.** covers **doorstep and
telephone-type sales only**, not ordinary web orders. Any return or refund window a
Swiss shop offers is **voluntary** and governed by its own terms.

This is the opposite of the EU's mandatory **14-day** withdrawal right — so **do not
let the EU template bleed in**. The compliance duty is the reverse: state returns
**accurately** as a voluntary policy, and do **not** claim a statutory online
withdrawal right that Swiss law does not grant. → `CP-07`.

---

## The UWG Art 3(1)(s) e-commerce checklist

A trader selling electronically must, cumulatively:

- **Give clear, complete identity and contact details, including a valid email.** →
  `CP-01`.
- **Indicate the technical steps** that lead to the contract. → `CP-02`.
- **Provide tools to detect and correct input errors** before the order is sent (an
  editable review step). → `CP-03`.
- **Confirm the order without delay** by electronic means. → `CP-04`.

Giving false, misleading or incomplete identity/contact details — or omitting them —
is itself an act of unfair competition.

## Prices: show the all-in total (PBV / OIP)

- **Total price in CHF, incl. VAT and all non-optional surcharges** (Arts 3–4 for
  goods, Art 10 for services). A **card-payment surcharge** is "optional" only if a
  **free, commonly used alternative** payment method exists; otherwise it must be in
  the price. → `CP-05`.
- **Delivery and other unavoidable costs shown with the price** (inline, or via a
  clear link where space is tight); the price must be clearly visible and legible
  (Arts 7–8). → `CP-06`.

> Price **comparisons and discounts** ("was/now", "% off") are handled in the
> **advertising** pack (`AD-03`), not here, to avoid duplication.

## Terms and warranty

- **General terms accessible before the order**, and not **abusive** under **UWG
  Art 8** (no significant, unjustified imbalance against the consumer). → `CP-08`.
- **Warranty for defects** under the CO (two-year default for consumer goods, Art
  210) must not be misrepresented; delivery and availability claims must be honest.
  → `CP-09`.

**What trips a violation.** No reachable legal identity or email; a checkout with no
step overview, no error-correction/review step, or no order confirmation; headline
prices that exclude VAT or mandatory fees, or surprise delivery costs at the end;
claiming a "14-day" statutory online return right; abusive GTCs; "no warranty"
claims that misstate the CO position.

**Enforcement.** The UWG is enforced by affected competitors, consumers and consumer
organisations (and SECO for certain public-interest actions); the PBV is enforced by
**cantonal authorities**, with fines up to **CHF 20,000** for breaches.

---

## Sources

- UWG / LCD (SR 241), Fedlex: https://www.fedlex.admin.ch/eli/cc/1988/223_223_223/en
- PBV / OIP (SR 942.211) — price labelling (SME portal): https://www.kmu.admin.ch/en/price-labeling
- Statutory obligations — Swiss & EU e-commerce (SME portal): https://www.kmu.admin.ch/en/statutory-obligations-swiss-and-european-e-commerce-laws
- Code of Obligations (SR 220), Fedlex: https://www.fedlex.admin.ch/eli/cc/27/317_321_377/en

---

## Check index

| ID | Title | Basis | Live from | Type |
|----|-------|-------|-----------|------|
| CP-01 | Clear, complete identity & contact (incl. email) | UWG Art 3(1)(s) | live | hard |
| CP-02 | Steps to conclude the contract indicated | UWG Art 3(1)(s) | live | hard |
| CP-03 | Means to detect/correct input errors | UWG Art 3(1)(s) | live | hard |
| CP-04 | Order confirmed without delay | UWG Art 3(1)(s) | live | hard |
| CP-05 | Total price in CHF incl. VAT & surcharges | PBV Arts 3-4/10 | live | hard |
| CP-06 | Delivery/unavoidable costs shown with price | PBV Arts 7-8 | live | hard |
| CP-07 | No statutory online withdrawal right — state it right | CO Art 40a ff. | live | indicator |
| CP-08 | GTCs accessible and not abusive | UWG Art 8 | live | indicator |
| CP-09 | Warranty not misrepresented; honest delivery | CO Arts 197-210 | live | indicator |

**Verification.** The **UWG Art 3(1)(s)** elements, the **PBV total-price rule**
(CHF, VAT, non-optional surcharges) and the **absence of a general online withdrawal
right** (CO Art 40a ff. covering doorstep/phone only) were **verified 2026-12-01**
against kmu.admin.ch / seco.admin.ch and ch.ch (web search). The **sub-paragraph and
CO/UWG article numbers** (Art 3(1)(s)(1)-(4), Arts 7-8/10 OIP, Arts 40a-40f/197-210
CO, UWG Art 8) are **from recall and flagged "confirm on fedlex"** in each check.

---

Not legal advice — verify with counsel.
