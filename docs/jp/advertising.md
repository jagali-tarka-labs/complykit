# Advertising — Japan compliance guide

This domain covers advertising-content duties for a Japan-facing service under the **Act
against Unjustifiable Premiums and Misleading Representations (景品表示法, AUPMR / Premiums
and Representations Act)**, Act No. 134 of 1962, plus the headline **stealth-marketing**
rule in force since **1 October 2023**.

Checks live in `checks/jp/advertising.yaml` (IDs `AD-01`–`AD-08`). Regulator: the **Consumer
Affairs Agency (CAA)**, caa.go.jp. (AUPMR **premium/prize value caps** sit in the
consumer-ecommerce pack, `CP-08`; this pack owns the **representation** rules.)

---

## The two classic misrepresentations

- **Yuryo-gohninn (優良誤認)** — a **misleading superior-quality** representation: making
  goods/services look significantly better than they are, or than a competitor's, without
  basis (exaggerated efficacy, unfounded "No.1", quality superlatives). → `AD-01`.
- **Yuuri-gohninn (有利誤認)** — a **misleading advantageous-terms** representation:
  making price or terms look significantly more favourable than they are — false **double
  pricing** (a struck-through price never charged), fake discounts, untrue "limited time".
  → `AD-02`.

The CAA can **require substantiation** of a quality claim on request (`AD-05`), and breach
can draw a **cease-and-desist order and a surcharge** on the connected sales (`AD-07`).
Businesses must also keep an **internal system** to prevent improper representations
(`AD-06`).

---

## The date that matters: stealth marketing (1 October 2023)

Since **1 October 2023**, a representation that is **hard for general consumers to recognise
as the business operator's own advertisement** is a **designated unfair representation**
under the AUPMR (Cabinet Office Notification No. 19 of 28 March 2023). In practice:

- Paid **influencer** posts, **affiliate** reviews and seeded "organic" posts must be
  **identifiable as advertising** (e.g. "PR" / "広告" / "Advertisement"). → `AD-03`.
- The rule targets the **advertiser**, not the creator — so a business that uses influencers
  is responsible for instructing disclosure and **monitoring** it. → `AD-04`.

Beyond the AUPMR, **sector rules** (the Health Promotion Act and the PMD Act for
health/food/cosmetic efficacy claims; financial-product promotion rules) restrict claims in
regulated categories. → `AD-08`.

> **Verification.** The AUPMR **article numbers were read from the official English
> translation**: Art 5 item (i) yuryo, item (ii) yuuri, item (iii) the designated-
> representation basket; Art 7(1) order for measures; Art 7(2) substantiation power; Art 8(1)
> surcharge (3% base rate); Art 22(1) management-system duty. (An earlier recall of "Art 26"
> for the management-system duty was **corrected to Art 22(1)**.) The **stealth-marketing
> designation in force 1 October 2023** via Cabinet Office Notification No. 19 of 28 March
> 2023 is confirmed by web search across multiple legal sources.

---

## Sources

- Consumer Affairs Agency (CAA): https://www.caa.go.jp/en/
- AUPMR official English translation: https://www.japaneselawtranslation.go.jp/en/laws/view/4860/en
- e-Gov law search (sector rules): https://elaws.e-gov.go.jp/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| AD-01 | No superior-quality misrepresentation (yuryo) | AUPMR Art 5(i) | live | hard |
| AD-02 | No advantageous-terms misrepresentation (yuuri) | AUPMR Art 5(ii) | live | hard |
| AD-03 | Stealth marketing: ads disclosed | AUPMR Art 5(iii) | live (1 Oct 2023) | hard |
| AD-04 | Influencer/affiliate disclosure | AUPMR Art 5(iii) + CAA standards | live | indicator |
| AD-05 | Efficacy claims substantiated | AUPMR Art 7(2) | live | indicator |
| AD-06 | System to prevent improper ads | AUPMR Art 22(1) | live | indicator |
| AD-07 | Order/surcharge exposure | AUPMR Arts 7(1)/8(1) | live | indicator |
| AD-08 | Sector-specific ad rules | Health Promotion / PMD Act | live | indicator |

The AUPMR article numbers (`AD-01`–`AD-07`) are verified against the official translation;
the **1 October 2023 stealth-marketing** date is verified by web search; `AD-08`'s sector
rules are named from recall. Each check's `verification` field records this.

---

Not legal advice — verify with counsel.
