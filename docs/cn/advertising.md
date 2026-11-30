# Advertising — China (CN, mainland) compliance guide

This domain covers advertising and marketing by a website, app or marketplace to
consumers in **mainland China**, under the **Advertising Law of the PRC** (major
revision in force **1 September 2015**, further amended 2018 and 2021) and the SAMR
**Measures for the Administration of Internet Advertising** (in force **1 May 2023**,
replacing the 2016 Interim Measures), which cover livestream/influencer marketing and
ad identifiability.

Checks for this domain live in `checks/cn/advertising.yaml` (IDs `AD-01`–`AD-08`).

> **Scope note.** Mainland China only. Hong Kong, Macau and Taiwan are separate and
> **out of scope**. Endorser PI/consent issues also engage PIPL (data-protection
> pack); false pricing/reviews engage the e-commerce pack (`CP-08`, `CP-10`).

---

## What the advertising regime requires

- **Truthful, non-misleading ads (Arts 3–4, 28).** No false or misleading content;
  material claims must match reality and be substantiated. → `AD-01`.
- **No absolute superlatives (Art 9).** No 国家级 ("national-level"), 最高级
  ("highest-grade"), 最佳 ("the best"), "No.1" or similar. → `AD-02`.
- **Regulated-category claims (Arts 16–19, 25).** Limits on drug/medical/health-food/
  food claims (and the health-food caution), and no guaranteed returns in financial
  ads. → `AD-03`.
- **Ads identifiable; paid search marked (Ad Law Art 14; Internet Ad Measures Art 9).**
  Internet ads marked **"广告"**; paid search set off from organic results. → `AD-04`.
- **Endorser duties (Art 38).** Endorsers must have used the product, can't endorse
  restricted categories, and may bear joint liability for false ads. → `AD-05`.
- **Livestream commerce = agent/publisher duties (Internet Ad Measures).** Livestream
  rooms and streamers take on advertising agent/publisher/endorser obligations.
  → `AD-06`.
- **Genuine one-click close for pop-ups (Internet Ad Measures Art 10).** No deceptive
  close buttons or forced viewing. → `AD-07`.
- **Prohibited-product and minor limits (Arts 22, 40; Art 20).** No tobacco ads in
  media/public/online (Art 22); breast-milk-substitute ban (Art 20); special limits
  on ads aimed at or harmful to minors (Art 40). → `AD-08`.

**Enforcement.** SAMR and local market-regulation authorities; remedies include
correction orders, advertising bans, confiscation of gains and fines (e.g. multiples
of the advertising fee for false advertising), with endorser joint liability in
health and life/property categories.

---

## Sources

- Internet Advertising Measures (secondary analysis, Morgan Lewis): https://morganlewis.com/pubs/2023/04/new-measures-for-online-advertising-in-china-what-you-need-to-know
- CAC: http://www.cac.gov.cn/
- State Council / gov.cn: https://www.gov.cn/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| AD-01 | No false or misleading advertising | Ad Law Arts 3–4/28 | 2015-09-01 | hard |
| AD-02 | No absolute superlatives | Ad Law Art 9 | 2015-09-01 | hard |
| AD-03 | Health/medical/finance claim limits | Ad Law Arts 16–25 | 2015-09-01 | hard |
| AD-04 | Ads identifiable; paid search marked | Ad Law Art 14 + Internet Ad Measures Art 9 | 2023-05-01 | hard |
| AD-05 | Endorser liability; must have used product | Ad Law Art 38 | 2015-09-01 | indicator |
| AD-06 | Livestream = agent/publisher duties | Internet Ad Measures | 2023-05-01 | indicator |
| AD-07 | Pop-up ads: genuine one-click close | Internet Ad Measures Art 10 | 2023-05-01 | hard |
| AD-08 | Prohibited-product / minor limits | Ad Law Arts 22/40 | 2015-09-01 | indicator |

The Internet Advertising Measures' in-force date (1 May 2023), the "广告" labelling
and the livestream agent/publisher duties were verified via secondary (Morgan Lewis,
Hogan Lovells) sources on 2026-12-01; the one-click-close duty and its Art 10
placement (`AD-07`) are from recall, not separately confirmed. For `AD-08`, a WIPO
Lex summary places the tobacco ban at **Art 22** and the breast-milk-substitute ban
at **Art 20** of the 2015 revision. Other Advertising Law article numbers are **from
recall, not re-checked against the primary text this session** — confirm on the SAMR /
NPC sites; each check's `verification` field marks its status.

---

Not legal advice — verify with counsel.
