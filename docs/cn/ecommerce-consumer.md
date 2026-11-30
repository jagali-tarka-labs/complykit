# E-commerce & Consumer — China (CN, mainland) compliance guide

This domain covers an online store, app or marketplace selling to consumers in
**mainland China**, under the **E-Commerce Law (ECL)** (in force **1 January 2019**),
the **Consumer Rights Protection Law (CRPL)**, and the **Implementing Regulations for
the CRPL** (State Council Decree 778, in force **1 July 2024**), which added rules on
auto-renewal, differential pricing, no-reason-return scope and prepaid consumption.

Checks for this domain live in `checks/cn/ecommerce-consumer.yaml` (IDs `CP-01`–`CP-10`).

> **Scope note.** Mainland China only. Hong Kong, Macau and Taiwan are separate and
> **out of scope**. Advertising/endorsement rules are in the advertising pack;
> personalised pricing/recommendation also engages the content-algorithm pack
> (`ALG-02`, `ALG-03`) and PIPL.

---

## What the e-commerce / consumer regime requires

- **Operator registration + licence display (ECL Arts 10–11, 15).** Register as a
  market entity; display business-licence/permit information conspicuously. → `CP-01`.
- **Platform verifies sellers; publishes rules (ECL Arts 27–34).** Verify/record
  in-platform operators; post the platform agreement and transaction rules; no abusive
  restrictions. → `CP-02`.
- **Clear order terms; no default-set add-ons (ECL Arts 17, 19).** Full, truthful
  disclosure; bundled add-ons must not be pre-selected defaults. → `CP-03`.
- **Auto-renewal notice (Implementing Regs Art 10).** Prominent notice **before**
  acceptance **and before each renewal** date. → `CP-04`.
- **7-day no-reason return (CRPL Art 25; Implementing Regs Art 19).** For online
  goods; the exclusion list cannot be expanded and each excluded item needs consumer
  confirmation; normal inspection doesn't void the right. → `CP-05`.
- **No big-data differential pricing (ECL Art 18; Implementing Regs Art 9).** No
  undisclosed profile-based price differences on identical terms; offer a non-targeted
  option. → `CP-06`.
- **Prepaid consumption (Implementing Regs Art 22).** Written contract; refund of the
  unused balance; halt prepayments on serious operating risk. → `CP-07`.
- **No fake transactions/reviews (ECL Arts 17, 39).** No order-brushing, planted
  reviews or deletion of genuine negative reviews. → `CP-08`.
- **Platform liability (ECL Art 38).** Act on unsafe/infringing listings; verify
  sellers in life/health categories or face joint liability. → `CP-09`.
- **Clear, separate pricing (Implementing Regs Art 8).** Itemise charges; mark
  combined offers; state deposit/refund rules. → `CP-10`.

**Enforcement.** The State Administration for Market Regulation (SAMR) and local
market-regulation authorities; remedies include correction orders, fines, and
consumer compensation (including statutory multiples for fraud under the CRPL).

---

## Sources

- Consumer Rights Implementing Regulations (official gov.cn gongbao text): https://www.gov.cn/gongbao/2024/issue_11266/202404/content_6944108.html
- State Council summary (official, english.gov.cn): https://english.www.gov.cn/news/202404/09/content_WS66152385c6d0868f4e8e5e33.html
- CAC: http://www.cac.gov.cn/
- State Council / gov.cn: https://www.gov.cn/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| CP-01 | Operator registered; licence displayed | ECL Arts 10–11/15 | 2019-01-01 | hard |
| CP-02 | Platform verifies sellers; posts rules | ECL Arts 27–34 | 2019-01-01 | hard |
| CP-03 | Clear order terms; no default add-ons | ECL Arts 17/19 | 2019-01-01 | hard |
| CP-04 | Auto-renewal prominent notice | Impl. Regs Art 10 | 2024-07-01 | hard |
| CP-05 | 7-day no-reason return for online goods | CRPL Art 25 + Impl. Regs Art 19 | 2024-07-01 | hard |
| CP-06 | No big-data differential pricing | ECL Art 18 + Impl. Regs Art 9 | 2024-07-01 | indicator |
| CP-07 | Prepaid consumption: contract + refund | Impl. Regs Art 22 | 2024-07-01 | hard |
| CP-08 | No fake transactions / reviews | ECL Arts 17/39 | 2019-01-01 | indicator |
| CP-09 | Platform liability for unsafe listings | ECL Art 38 | 2019-01-01 | indicator |
| CP-10 | Clear price labelling; deposit rules | Impl. Regs Arts 9–10 | 2024-07-01 | indicator |

The 2024 Implementing Regulations (in force 1 Jul 2024) and the article numbers
**Arts 9 (info + anti-discrimination), 10 (auto-renewal + price labelling), 19
(no-reason-return scope) and 22 (prepaid)** were verified against the **official
gov.cn gongbao text** on 2026-12-01 (read through a summarising fetch). Note: Art 8 is
actually the unsafe-product/recall provision, not pricing, and the exact
pricing-article number for CP-10 is not firmly pinned. ECL and CRPL article numbers
are otherwise **from recall, not re-checked against the primary text this session** —
confirm on the gov.cn / NPC sites; each check's `verification` field marks its status.

---

Not legal advice — verify with counsel.
