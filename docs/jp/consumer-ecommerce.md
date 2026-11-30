# Consumer / e-commerce — Japan compliance guide

This domain covers the consumer-protection duties a Japan-facing online shop must meet.
Three instruments matter:

- **Act on Specified Commercial Transactions (特定商取引法, SCTA)**, Act No. 57 of 1976 —
  the mail-order (online retail) disclosure regime, including the **final confirmation
  screen** rules in force since **1 June 2022**. → most `CP-` checks.
- **Consumer Contract Act (消費者契約法)**, Act No. 61 of 2000 — rescission for
  misrepresentation/undue influence and voiding of unfair clauses. → `CP-06`, `CP-07`.
- **Act against Unjustifiable Premiums and Misleading Representations (景品表示法, AUPMR)** —
  here only the **premium (prize) value limits** (`CP-08`); the misleading-representation
  rules live in `checks/jp/advertising.yaml`.

Checks live in `checks/jp/consumer-ecommerce.yaml` (IDs `CP-01`–`CP-09`). Regulator: the
**Consumer Affairs Agency (CAA / 消費者庁)**, caa.go.jp.

---

## The date that matters

The SCTA amendment **in force since 1 June 2022** added the **final confirmation screen**
duty for online mail-order: the last screen before the order button must clearly show
quantity, total price, payment and delivery timing, any recurring/subscription charges and
period, and the cancellation terms — and must **not be misleading** about whether the click
forms a contract. A consumer misled by that screen may **rescind** the order. This is the
main anti–dark-pattern / anti–hidden-subscription rule. → `CP-02`, `CP-03`.

---

## What the law requires

- **Commerce disclosure ("tokushoho" page).** Seller identity (name, address, phone),
  price, payment, delivery and **return/withdrawal** terms must be displayed. → `CP-01`.
- **No statutory cooling-off for mail order.** Online sales have **no cooling-off period**;
  the seller's return policy governs, and if none is displayed the SCTA default lets the
  consumer return goods within 8 days at their own cost. A "no returns" policy only works if
  specifically disclosed. → `CP-09`.
- **Subscriptions** must disclose total cost, period and how to cancel, and must not make
  cancelling harder than signing up. → `CP-04`.
- **Marketing email/fax** to consumers needs opt-in under the SCTA too — a second layer on
  top of the Specified Electronic Mail Act (see `checks/jp/e-marketing.yaml`). → `CP-05`.
- **Consumer Contract Act**: a consumer can **rescind** for misrepresentation of an
  important matter or undue influence, and **unfair clauses** (full liability waivers,
  excessive cancellation fees, one-sided terms) are **void**. → `CP-06`, `CP-07`.
- **Premiums/prizes** must stay within the AUPMR value caps. → `CP-08`.

> The SCTA article numbers for advertising disclosure (Art 11) and the final-confirmation
> screen (Art 12-6) were **read from the official English translation** and are verified;
> the **1 June 2022** in-force date is confirmed by web search. The SCTA email/fax opt-in
> (Arts 12-3/12-5), the mail-order return default (Art 15-3), and the Consumer Contract Act
> and AUPMR article numbers are **from recall** and flagged "confirm" in the YAML.

---

## Sources

- Consumer Affairs Agency (CAA): https://www.caa.go.jp/en/
- SCTA official English translation: https://www.japaneselawtranslation.go.jp/en/laws/view/4302/en
- AUPMR official English translation: https://www.japaneselawtranslation.go.jp/en/laws/view/4860/en
- e-Gov law search (Consumer Contract Act): https://elaws.e-gov.go.jp/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| CP-01 | Mail-order advertisement disclosures | SCTA Art 11 | live | hard |
| CP-02 | Final confirmation screen | SCTA Art 12-6(1) | live (1 Jun 2022) | hard |
| CP-03 | No misleading application screen | SCTA Art 12-6(2) | live | hard |
| CP-04 | Subscription terms clear & cancellable | SCTA Art 11/12-6 | live | indicator |
| CP-05 | Email/fax advertising opt-in | SCTA Arts 12-3/12-5 | live | hard |
| CP-06 | Rescission for misrepresentation | Consumer Contract Act Art 4 | live | indicator |
| CP-07 | Unfair clauses void | Consumer Contract Act Arts 8–10 | live | indicator |
| CP-08 | Premium / prize limits | AUPMR Art 4 | live | indicator |
| CP-09 | Return/refund policy disclosed | SCTA Art 15-3 | live | hard |

The **final-confirmation-screen** change (in force 1 Jun 2022) and SCTA Arts 11 and 12-6
are verified against the official translation; the remaining article numbers are from
recall — confirm on the CAA / e-Gov. Each check's `verification` field records this.

---

Not legal advice — verify with counsel.
