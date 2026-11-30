# Consumer Protection & E-Commerce (Indonesia)

A field guide to the checks in [`checks/id/consumer-ecommerce.yaml`](../../checks/id/consumer-ecommerce.yaml).
It covers what an online store, marketplace or social-commerce platform must disclose and must not
do when selling to Indonesian consumers. Prefix: **CP-**.

_Last reviewed: 2026-12-01._

## The legal stack

1. **Law No. 8 of 1999 on Consumer Protection ("UUPK")** — the parent statute. It sets consumer
   **rights** (notably the right to correct, clear and honest information, art. 4) and
   **business-actor duties** (art. 7), prohibits misleading offers and advertising (arts. 8-13, 17),
   bans **prohibited standard clauses** (art. 18), and gives a compensation right (art. 19).
2. **Government Regulation No. 80 of 2019 on Trading Through Electronic Systems ("PMSE")** — the
   e-commerce implementing regulation: identity disclosure, price and product information, return
   and exchange periods, and complaint handling.
3. **Minister of Trade Regulation No. 31 of 2023 ("Permendag 31/2023")** — effective **26 September
   2023**, replacing Permendag 50/2020. It tightens the e-commerce regime and, famously, **separates
   social media from social commerce**: a platform that facilitates transactions is a **PPMSE** and
   needs the e-commerce **business licence**; a foreign PPMSE must appoint a **local representative**
   and obtain the **SIUP3A** through OSS once it passes the notified thresholds. It also bars
   marketplace/social-commerce operators from **acting as producers** of their listed goods (Art. 21(2)).

> **Permendag 31/2023 is confirmed and in force** (effective 26 Sep 2023). Sources differ on the
> finer points (e.g. whether a social-media platform may facilitate in-app payment), so the YAML
> flags those to verify against the gazette text.

## What's live

Everything in this domain is **live now** — the UUPK since 1999, the PMSE regulation since 2019,
and Permendag 31/2023 since September 2023. There is no future commencement date to track here.

## The checks

| ID | Check | Type |
|----|-------|------|
| CP-01 | Business-actor identity and legal address disclosed | hard |
| CP-02 | Correct, clear, honest product and price information | hard |
| CP-03 | Total price with all charges before checkout | hard |
| CP-04 | Return / refund / exchange / cancellation terms published | hard |
| CP-05 | PPMSE holds the e-commerce licence (SIUP3A for foreign) | indicator |
| CP-06 | Social-commerce separated from transaction facilitation | indicator |
| CP-07 | Complaint / dispute-handling mechanism provided | indicator |
| CP-08 | No prohibited standard (take-it-or-leave-it) clauses | indicator |
| CP-09 | Indonesian-language information / required labelling | indicator |

Notes:

- **CP-02 / CP-03 are UUPK art. 4(c) in action.** The consumer's right to correct, clear and honest
  information is the backbone; drip pricing (charges revealed only at the final step) is treated as a
  misleading practice (arts. 8-10). Severity on CP-03 is flagged for counsel because "drip pricing as
  an unfair practice" is an inference from the information duty rather than a single named article.
- **CP-04.** A blanket "all sales final / no returns" that denies even defective, wrong or
  undelivered goods collides with the PMSE return/exchange rules and UUPK art. 19 compensation.
- **CP-05 / CP-06 are the Permendag 31/2023 core.** Licensing (PPMSE / SIUP3A) and the
  social-media-vs-social-commerce split. A foreign platform over-threshold needs a local
  representative; a marketplace must not sell its own-produced goods (Art. 21(2)).
- **CP-08 (art. 18).** Prohibited standard clauses — liability disclaimers, blanket no-refund,
  unilateral-change bindings, burden-shifting — are **null and void** by statute. They are still
  logged as indicators because whether a specific clause falls within art. 18 is for counsel.

## How to run this domain

```bash
.venv/bin/python tools/validate.py validate
.venv/bin/python tools/validate.py checklist --format md > CHECKLIST.md
```

Run a real test purchase to the payment step for CP-03, and read the ToS for CP-08; most of the rest
is a disclosure read across the about/contact/legal/merchant pages.

## Sources

- Consumer Protection Law (primary English text) — [ASEAN Consumer](https://aseanconsumer.org/file/pdf_file/04%20Law-No.-8-Concerning-Consumer-Protection.pdf);
  [FAO FAOLEX](https://faolex.fao.org/docs/pdf/ins19048.pdf)
- Permendag 31/2023 (e-commerce / social commerce) — [HSF Kramer](https://www.hsfkramer.com/insights/2023-10/new-e-commerce-regulation-introduces-new-requirements-for-social-commerce-platforms);
  [Baker McKenzie InsightPlus](https://insightplus.bakermckenzie.com/bm/consumer-goods-retail_1/indonesia-the-new-e-commerce-regulation-heightened-levels-of-responsibility-for-e-commerce-platforms-operators);
  [Mondaq overview](https://www.mondaq.com/international-trade-investment/1430890/general-overview-of-new-e-commerce-regulation-in-indonesia)
- Social-commerce ban — [Allen & Gledhill](https://www.allenandgledhill.com/sg/publication/articles/26694/bans-e-commerce-sales-on-social-media-platforms)

---

Not legal advice — verify with counsel.
