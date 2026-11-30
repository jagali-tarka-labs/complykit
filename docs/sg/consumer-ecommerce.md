# Consumer Protection & E-commerce — Singapore compliance guide

This domain covers the law protecting Singapore consumers who buy online, under the
**Consumer Protection (Fair Trading) Act 2003 (CPFTA)**, administered and enforced by
the **Competition and Consumer Commission of Singapore (CCCS)**, supported by
**CASE** (the Consumers Association of Singapore). The CPFTA applies to
**business-to-consumer transactions only** (not B2B).

Checks for this domain live in `checks/sg/consumer-ecommerce.yaml` (IDs `CP-01`–`CP-09`).

---

## Statute — the CPFTA

**Unfair practices (s. 4 + Second Schedule).** A supplier must not engage in an
unfair practice: making a false claim, misleading or deceiving a consumer, or taking
advantage of a consumer who cannot protect their own interests. The **Second
Schedule** lists specific unfair practices (a non-exhaustive list CASE summarises as
24 examples). Enforcement is by CCCS, with civil remedies against persistent
offenders. → `CP-01`, `CP-05`, `CP-06`.

**Lemon Law (Part 3, in force 1 Sep 2012).** Where goods **do not conform to the
contract at delivery**, the consumer can require **repair or replacement** within a
reasonable time, and failing that a **price reduction or refund**. Non-conformity
found **within 6 months of delivery is presumed** to have existed at delivery, putting
the burden on the retailer to prove otherwise (limited exceptions). A blanket "no
refunds/exchanges" on **faulty** goods is not enforceable against these rights.
→ `CP-02`.

**Sources.**
- CCCS CPFTA page: https://www.ccs.gov.sg/legislation/consumer-protection-fair-trading-act
- CPFTA on SSO: https://sso.agc.gov.sg/Act/CPFTA2003
- CCCS consumer-protection FAQs: https://www.cccs.gov.sg/resources/faqs/consumer-protection

---

## E-commerce & price transparency (CCCS guidance)

CCCS treats misleading pricing and presentation as unfair practices under s. 4:

- **Upfront, all-in pricing.** Show a **GST-inclusive** price with unavoidable fees;
  **drip-pricing** (adding compulsory charges late at checkout) is potentially
  misleading. → `CP-03`.
- **Pre-contract information.** Give a clear description, total price, delivery terms
  and the trader's identity before purchase. → `CP-04`.
- **Genuine discounts.** "Was/now" and savings claims must reflect prices actually
  charged; fake or perpetual "sales" mislead. → `CP-05`.
- **No dark patterns.** Avoid pre-ticked add-ons, hidden subscriptions and obstructive
  cancellation. → `CP-06`.
- **Delivery, cancellation & refunds.** State and honour them; non-supply or
  persistent delay can be an unfair practice. → `CP-07`.
- **Marketplaces.** Platforms should police seller claims and review integrity; CCCS
  has acted on fake listings and misleading platform-level claims. → `CP-08`.
- **Business identity & redress.** Identify the trading entity and provide terms and a
  complaint route (CASE / Small Claims Tribunals as escalation). → `CP-09`.

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| CP-01 | No unfair practices | CPFTA s.4 + Sch 2 | live | hard |
| CP-02 | Lemon Law remedies | CPFTA Part 3 | live | indicator |
| CP-03 | All-in / GST-inclusive pricing | CPFTA + CCCS | live | indicator |
| CP-04 | Pre-contract information | CPFTA + CCCS | live | indicator |
| CP-05 | No fake discounts | CPFTA s.4 + Sch 2 | live | indicator |
| CP-06 | No dark patterns at checkout | CPFTA s.4 | live | indicator |
| CP-07 | Delivery / cancellation / refund terms | CPFTA s.4 | live | indicator |
| CP-08 | Marketplace seller controls | CPFTA + CCCS | live | indicator |
| CP-09 | Business identity & dispute route | CPFTA context | live | indicator |

The CPFTA core (`CP-01`) and the Lemon Law (`CP-02`) are black-letter; the pricing,
dark-pattern and marketplace items are CCCS **enforcement positions / guidance**
applied through the s. 4 unfair-practice provisions, so they are marked `indicator`.

---

Not legal advice — verify with counsel.
