# E-Marketing (Indonesia)

A field guide to the checks in [`checks/id/e-marketing.yaml`](../../checks/id/e-marketing.yaml).
It covers consent, opt-out, purpose limits and honesty when marketing to Indonesian users.
Prefix: **EM-**.

_Last reviewed: 2026-12-01._

## The legal stack

Indonesia has **no single dedicated anti-spam statute**. Electronic-marketing compliance is assembled
from three sources:

1. **Law No. 27 of 2022 (PDP Law)** — the main engine. Sending direct marketing to a person uses
   their personal data, so it needs a **lawful basis** (in practice, **separate marketing consent**),
   must stay within the **consented purpose**, and must honour the rights to **withdraw consent** and
   **object** (the opt-out).
2. **EIT Law (UU 11/2008 as amended by UU 19/2016 & UU 1/2024) + GR 71/2019** — prohibited-content and
   unlawful-access rules that catch deceptive or unlawfully sourced bulk electronic marketing.
3. **Consumer Protection Law (UU 8/1999)** — promotional honesty (no false offers, discounts or
   prize promises), which overlaps the advertising domain.

> **There is no explicit "spam" provision to cite.** The brief asked about EIT spam/electronic-
> marketing provisions; the honest position is that unsolicited-marketing control rests on **PDP
> consent + EIT prohibited-content + sectoral telecom/OTT rules**, not a named anti-spam clause.
> EM-04 says so and flags it for counsel. Verify any sector-specific telemarketing/SMS rule.

## The checks

| ID | Check | Type |
|----|-------|------|
| EM-01 | Marketing rests on a lawful basis (usually consent) | hard |
| EM-02 | Every message carries a working opt-out | hard |
| EM-03 | Marketing confined to the consented purpose | indicator |
| EM-04 | No unsolicited marketing that is unlawful content / unlawfully sourced | indicator |
| EM-05 | Marketing claims truthful and not misleading | indicator |
| EM-06 | Cookie / tracker consent for ad analytics | indicator |
| EM-07 | Children not targeted with behavioural marketing | indicator |
| EM-08 | Influencer / affiliate identity and data-sharing controlled | indicator |

Notes:

- **EM-01 / EM-02 are the two hard checks.** Marketing consent must be **separate** (not bundled into
  terms, not pre-ticked, not forced as a condition of service), and **every** marketing message must
  carry a **working unsubscribe/opt-out** honoured promptly — the PDP rights to withdraw consent and
  object make this non-optional.
- **EM-03 (purpose limitation).** Data gathered for a purchase cannot be silently repurposed for
  unrelated marketing, nor shared to third parties for their marketing, without a fresh basis.
- **EM-06 (trackers).** Indonesia has **no cookie-specific statute**; consent for marketing/analytics
  trackers is derived from the PDP lawful-basis rule applied to device IDs and behavioural data. How
  online identifiers are treated under GR 33/2026 should be verified.
- **EM-07 overlaps DP-07.** Profiling children for targeted ads without a parental-consent basis is
  not permitted; age threshold follows the PDP implementing rule.
- **EM-08** ties the commercial-disclosure duty (advertising domain / EPI) to the PDP basis needed
  before customer data is shared with affiliates.

## How to run this domain

```bash
.venv/bin/python tools/validate.py validate
.venv/bin/python tools/validate.py checklist --format md > CHECKLIST.md
```

Walk the signup/preferences flow (EM-01), inspect real sent messages for the opt-out (EM-02), and run
a network trace for pre-consent trackers (EM-06).

## Sources

- PDP Law consent & rights — [Rajah & Tann](https://www.rajahtannasia.com/viewpoints/pdp-law-updates-the-pdp-implementing-regulation-is-out-and-it-clarifies-some-key-questions-under-indonesias-pdp-law/);
  [Norton Rose Fulbright](https://www.nortonrosefulbright.com/en/knowledge/publications/31bce8f0/highlights-of-indonesias-personal-data-protection-law);
  [DLA Piper (ID)](https://www.dlapiperdataprotection.com/?c=ID&t=law)
- EIT Law (prohibited content) — [Makarim & Taira](https://www.makarim.com/news/second-amendment-to-indonesia-s-ite-law-what-s-changed);
  [Baker McKenzie key data & cyber laws](https://resourcehub.bakermckenzie.com/en/resources/global-data-and-cyber-handbook/asia-pacific/indonesia/topics/key-data-and-cybersecurity-laws)
- Consumer Protection Law (promotion honesty) — [ASEAN Consumer](https://aseanconsumer.org/file/pdf_file/04%20Law-No.-8-Concerning-Consumer-Protection.pdf)

---

Not legal advice — verify with counsel.
