# Consumer & E-commerce — South Africa compliance guide

This domain covers the law that protects consumers who buy from a South
Africa-facing website, app or marketplace. Two statutes work together:

- **Electronic Communications and Transactions Act 25 of 2002 (ECTA)** — in force
  since **30 August 2002**. **Chapter VII** gives consumers specific rights in
  **electronic transactions**: supplier information disclosure, a cooling-off
  right, and an order-review requirement.
- **Consumer Protection Act 68 of 2008 (CPA)** — **fully in force 1 April 2011**,
  regulated by the **National Consumer Commission (NCC)**. It governs fair
  marketing, pricing, unfair terms, and product-quality rights across all consumer
  transactions.

Checks for this domain live in `checks/za/consumer-ecommerce.yaml` (IDs `CP-01`–`CP-09`).

---

## ECTA Chapter VII — the e-commerce layer

- **Supplier information (s.43).** An online supplier must publish its legal
  identity and registration status, physical address and contact details, a
  sufficient description of goods/services, the **full price** (including delivery,
  tax and fees), payment/security arrangements, and the **return/refund policy**,
  before the consumer places the order. → `CP-01`.
- **Cooling-off period (s.44).** The consumer may cancel **without reason or
  penalty within 7 days** — of **receipt** for goods, or of **concluding the
  agreement** for services — with a refund within 30 days, bearing only the direct
  return cost. The **s.42(2) exclusions** apply (e.g. personalised/perishable goods,
  unsealed audio/video/software, certain time-sensitive services). → `CP-02`.
- **Review and correct (s.43(5)–(6)).** The checkout must let the consumer review
  the whole transaction, correct errors and withdraw before final confirmation, and
  provide confirmation; failure gives a **14-day** cancellation right. → `CP-03`.

> **Two cooling-off rights can overlap.** ECTA s.44 (7 days, electronic
> transactions) and CPA s.16 (5 business days, direct-marketing sales) are
> separate. Where both apply, honour whichever benefits the consumer.

---

## CPA — the general consumer layer

- **Fair marketing (ss.29–31).** No misleading representations, **no bait
  marketing** (advertising at a price you cannot supply), and **no negative-option
  marketing** (treating silence/inaction as acceptance). → `CP-04`.
- **Direct-marketing cooling-off (s.16).** A **5-business-day** right to cancel a
  transaction that resulted from direct marketing. → `CP-05`.
- **Price display (s.23).** Goods must show a price; the supplier cannot charge more
  than displayed; the **lower of two displayed prices** applies; prices to
  consumers are **VAT-inclusive**. → `CP-06`.
- **Unfair/prohibited terms (ss.48–52).** No unfair, unreasonable or unjust terms;
  certain terms are banned outright; **s.49 risk/limitation/indemnity clauses** must
  be specifically drawn to the consumer's attention and separately assented to. →
  `CP-07`.
- **Quality & returns (ss.55–56).** Consumers have a right to safe, good-quality
  goods and a **6-month implied warranty**: if goods are defective/unsafe/unfit, the
  consumer chooses **repair, replacement or refund** at no charge. Cannot be
  contracted out. → `CP-08`.
- **Plain language (s.22).** Consumer notices must be understandable by an ordinary
  consumer of average literacy. → `CP-09`.

**Enforcement.** CPA breaches can lead to NCC compliance notices, National Consumer
Tribunal referrals, and **administrative fines of up to R1 million or 10% of annual
turnover**, whichever is greater. ECTA offences carry fines and/or imprisonment.

**Sources.**
- ECTA full text: https://www.gov.za/sites/default/files/gcis_document/201409/a25-02.pdf
- CPA full text: https://www.gov.za/sites/default/files/gcis_document/201409/a68-08.pdf

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| CP-01 | Supplier information disclosure | ECTA s.43 | 2002-08-30 | hard |
| CP-02 | 7-day electronic cooling-off | ECTA s.44 | 2002-08-30 | hard |
| CP-03 | Review/correct order before confirm | ECTA s.43(5) | 2002-08-30 | indicator |
| CP-04 | Fair marketing (no bait / negative-option) | CPA ss.29-31 | 2011-04-01 | hard |
| CP-05 | 5-business-day direct-marketing cooling-off | CPA s.16 | 2011-04-01 | hard |
| CP-06 | Price display and honouring | CPA s.23 | 2011-04-01 | hard |
| CP-07 | Fair / non-prohibited terms | CPA ss.48-52 | 2011-04-01 | indicator |
| CP-08 | Quality + 6-month implied warranty | CPA ss.55-56 | 2011-04-01 | hard |
| CP-09 | Plain-language notices | CPA s.22 | 2011-04-01 | indicator |

---

Not legal advice — verify with counsel.
