# Consumer / E-commerce — South Korea compliance guide

This domain covers how a Korea-facing online store or marketplace must treat consumers
under the **Act on the Consumer Protection in Electronic Commerce** (the "E-Commerce
Act", enacted 2002 and amended repeatedly), enforced by the **Korea Fair Trade
Commission (KFTC)**. The Act sets seller-identity disclosure, pre-contract information,
order confirmation, a cooling-off right, refund duties and protection for prepaid money.

Checks for this domain live in `checks/kr/consumer-ecommerce.yaml` (IDs `CP-01`–`CP-08`).

> **Scope note.** The Act governs "mail-order" (online) sellers and cyber-mall operators
> selling to consumers in Korea. Related advertising duties (false/exaggerated claims)
> sit under the Act on Fair Labeling and Advertising — see `docs/kr/advertising.md`.

---

## What the E-Commerce Act requires

- **Cyber-mall identity (Art 10(1)).** Display trade name, representative, address,
  phone, email, business registration number and the terms & conditions. → `CP-01`.
- **Mail-order identity + report (Art 13(1)).** In order-soliciting ads, show the seller
  identity and the **mail-order business report number** filed with the KFTC / local
  government. → `CP-02`.
- **Pre-contract information (Art 13(2)).** Before the contract, clearly present goods,
  price, payment, delivery timing and the withdrawal terms. → `CP-03`.
- **Order confirmation (Art 14).** Confirm the order and let the consumer review,
  correct or cancel it before it is concluded. → `CP-04`.
- **7-day cooling-off (Art 17).** A no-reason withdrawal within **7 days** of receiving
  the contract document; **3 months** (or 30 days from discovery) where goods differ
  from the advertisement. → `CP-05`.
- **Refund on withdrawal (Art 18).** Refund and reverse card charges within the
  statutory period, with no penalty fee. → `CP-06`.
- **Escrow for prepayment (Art 24).** For pay-first orders, offer a third-party payment
  **escrow** or consumer-damage insurance (with stated exclusions). → `CP-07`.
- **Timely supply (Art 15(1)).** Dispatch prepaid goods within **3 business days** or
  agree/notify a delay. → `CP-08`.

**What trips a violation.** Missing seller identity or mail-order report number; hidden
price/delivery terms; no order-confirm/cancel step; denying or conditioning the 7-day
cooling-off; late or penalised refunds; prepaid bank-transfer checkout with no escrow
or insurance option.

**Enforcement.** The KFTC can order correction, publication, business suspension and
surcharges, and refer serious cases for penalty.

---

## Watch item

These checks encode the E-Commerce Act as currently in force. The Act is amended
periodically; re-verify against the KFTC before relying on any amendment.

---

## Sources

- KFTC (English): https://www.ftc.go.kr/
- Act on the Consumer Protection in Electronic Commerce — English text (KLRI):
  https://elaw.klri.re.kr/eng_service/lawViewContent.do?hseq=69592
- Korea Law Information Center (English statutes): https://www.law.go.kr/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| CP-01 | Cyber-mall operator identity disclosure | E-Commerce Act Art 10(1) | live | hard |
| CP-02 | Mail-order identity + report number | E-Commerce Act Art 13(1) | live | hard |
| CP-03 | Pre-contract transaction terms | E-Commerce Act Art 13(2) | live | hard |
| CP-04 | Order confirmation / correct / cancel | E-Commerce Act Art 14 | live | hard |
| CP-05 | 7-day cooling-off withdrawal | E-Commerce Act Art 17 | live | hard |
| CP-06 | Refund on valid withdrawal | E-Commerce Act Art 18 | live | hard |
| CP-07 | Escrow / insurance for prepayment | E-Commerce Act Art 24 | live | hard |
| CP-08 | Timely supply of prepaid goods | E-Commerce Act Art 15(1) | live | indicator |

Most article numbers in this domain were **verified on 2026-12-01** against the
E-Commerce Act English text on the Korea Legislation Research Institute site
(`elaw.klri.re.kr`): Art 10 (cyber-mall identity), Art 13 (mail-order identity &
pre-contract info), Art 14 (order confirmation), Art 15(1) (3-business-day supply),
Art 17 (7-day / 3-month cooling-off), Art 24 (escrow / insurance). **CP-06 is the
exception**: the **refund duty (cited to Art 18) was not in the fetched portion** of the
text, so its article number and the exact refund-day count are **from recall** — confirm
on `law.go.kr`.

---

Not legal advice — verify with counsel.
