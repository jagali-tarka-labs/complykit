# Advertising — Switzerland (CH) compliance guide

This domain covers advertising and marketing conduct for a Swiss-facing storefront.
Two instruments and one self-regulator matter:

- **Unfair Competition Act (UWG / LCD, SR 241)** — bans **misleading advertising**
  (Art 3(1)(b)), unfair **comparative advertising** (Art 3(1)(e)), and deceptive /
  aggressive methods (Arts 2–3).
- **Price Indication Ordinance (PBV / OIP, SR 942.211)** — governs **price
  comparisons** and discount claims; SECO's revised **self-comparison discount**
  guidance entered into force **1 January 2025**.
- **Swiss Commission for Fairness (SFCC / Lauterkeitskommission)** — a
  **self-regulatory** body. It issues **recommendations and reprimands** but
  **cannot impose fines**. Its principles require commercial communication to be
  **identifiable as advertising**.

Checks for this domain live in `checks/ch/advertising.yaml` (IDs `AD-01`–`AD-08`).

---

## What the law requires

- **No misleading advertising (Art 3(1)(b)).** Claims about the product, its
  origin/quality, stock, price or the business must be accurate and not create a
  misleading overall impression. → `AD-01`.
- **Fair comparative advertising (Art 3(1)(e)).** Comparisons are allowed but
  unlawful if **inaccurate, misleading, needlessly disparaging or imitative**, or if
  they trade on a competitor's reputation. → `AD-02`.
- **Honest price comparisons (PBV).** A "was/now" or strike-through reference price
  must be **real and recent**, not invented to inflate the discount. SECO's revised
  **self-comparison discount** guidance applies from **1 Jan 2025**. (Total-price
  display lives in the consumer pack, `CP-05`.) → `AD-03`.
- **Advertising is identifiable.** Native ads, advertorials and sponsored content
  disguised as editorial are deceptive. The SFCC's identifiability principle applies.
  → `AD-04`.
- **Influencer / sponsored posts disclosed.** Paid creator posts should be marked as
  advertising; the SFCC has held identifiability applies to social-media posts.
  Because the SFCC is self-regulatory, this is framed as an **indicator** — but
  undisclosed paid promotion can also be unfair under the UWG. → `AD-05`.
- **No aggressive / fake-urgency methods.** Fake countdowns, false "only 2 left"
  scarcity and manufactured "others buying now" pressure are unfair (Arts 2–3). →
  `AD-06`.
- **Genuine testimonials and reviews.** Fake, bought or misleadingly filtered reviews
  are unfair. → `AD-07`.
- **Clear promotion and prize-draw conditions.** → `AD-08`.

**What trips a violation.** Inaccurate or misleading claims; an unfair or disparaging
comparison; a strike-through price that was never really charged; sponsored content
dressed as editorial; undisclosed paid influencer posts; fake scarcity timers; planted
reviews; hidden promotion conditions.

**Enforcement.** The **UWG** is enforced by affected competitors, consumers and
consumer organisations (and SECO in certain public-interest cases) through civil and,
for intentional breaches, criminal action; the **PBV** is enforced by **cantonal
authorities** (fines up to CHF 20,000). The **SFCC** only issues recommendations /
reprimands — effective mainly through "naming and shaming", not fines.

---

## Sources

- UWG / LCD (SR 241), Fedlex: https://www.fedlex.admin.ch/eli/cc/1988/223_223_223/en
- SECO — advertising & business methods: https://www.seco.admin.ch/seco/en/home/Werbe_Geschaeftsmethoden.html
- PBV / price labelling (SME portal): https://www.kmu.admin.ch/en/price-labeling
- SECO guidance on revised discount pricing (in force 1 Jan 2025): https://cms.law/en/che/legal-updates/advertising-discount-pricing-in-swiss-retail-seco-provides-guidance-on-the-revised-price-indication-ordinance
- Swiss Commission for Fairness (SFCC): https://www.faire-werbung.ch/en/

---

## Check index

| ID | Title | Basis | Live from | Type |
|----|-------|-------|-----------|------|
| AD-01 | No misleading advertising | UWG Art 3(1)(b) | live | hard |
| AD-02 | Comparative advertising accurate & fair | UWG Art 3(1)(e) | live | indicator |
| AD-03 | Price comparisons / discounts comply with PBV | PBV (SECO 1 Jan 2025) | live | indicator |
| AD-04 | Advertising is identifiable (no disguised native) | UWG Art 3 + SFCC | live | indicator |
| AD-05 | Influencer / sponsored posts disclosed | SFCC + UWG Art 3 | live | indicator |
| AD-06 | No aggressive / fake-urgency methods | UWG Arts 2-3 | live | indicator |
| AD-07 | Genuine testimonials and reviews | UWG Art 3(1)(b)/2 | live | indicator |
| AD-08 | Promotions / prize-draws stated clearly | UWG Art 3(1) | live | indicator |

**Verification.** The **UWG misleading-advertising** and **comparative-advertising
(Art 3(1)(e))** rules, the **SFCC's self-regulatory / no-sanction** nature and its
**social-media identifiability** stance, and the **PBV discount-pricing revision in
force 1 Jan 2025** were **verified 2026-12-01** against SECO, Chambers / legal
commentary and swissinfo (web search). The exact **UWG letter numbering** and the
**PBV Arts 16-17** are **from recall and flagged "confirm on fedlex / SFCC"** in each
check's `verification` field.

---

Not legal advice — verify with counsel.
