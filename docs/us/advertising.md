# US Advertising Compliance

Checks for United States advertising law — truthful, substantiated, and clearly-identified advertising.
Machine-readable checks: [`checks/us/advertising.yaml`](../../checks/us/advertising.yaml). ID prefix
**AD-**.

## Three layers

1. **FTC Endorsement Guides (16 CFR Part 255, revised June 2023)** — *interpretive guides*, not a
   standalone rule. They explain how FTC Act s.5 applies to endorsements, influencers, and
   testimonials. Because they are enforced **through s.5** (case by case), endorsement items are typed
   `indicator`.
2. **Consumer Reviews and Testimonials Rule (16 CFR Part 465)** — a **binding trade regulation rule**,
   effective **21 October 2024**, carrying **civil penalties**. Its objective prohibitions are typed
   `hard`.
3. **FTC dark-patterns staff report** — "Bringing Dark Patterns to Light" (Sept 2022) is a **staff
   report**, not a rule; dark-pattern advertising items (AD-08) are `indicator`, enforced via s.5.

## Checks

| ID | Obligation | Type | Authority |
|---|---|---|---|
| AD-01 | Influencer / endorsement material-connection disclosure (#ad) | indicator | 16 CFR 255; s.5 |
| AD-02 | No fake / AI-generated / purchased reviews | hard | 16 CFR 465.2, 465.4 |
| AD-03 | No review suppression or unlawful gag clauses | hard | 16 CFR 465.7; CRFA (15 U.S.C. 45b) |
| AD-04 | Disclose insider reviews; no disguised company-run review site | hard | 16 CFR 465.5, 465.6 |
| AD-05 | No fake/bought social-media indicators | hard | 16 CFR 465.8 |
| AD-06 | Substantiate objective claims before publishing | indicator | FTC Act s.5 |
| AD-07 | Testimonials reflect typical results or disclose otherwise | indicator | 16 CFR 255.2; s.5 |
| AD-08 | No deceptive/manipulative dark patterns | indicator | s.5 (2022 staff report) |
| AD-09 | Native / sponsored content clearly labeled as ads | indicator | s.5; Native Advertising guidance |

**The 2024 Reviews Rule in one line.** It bans fabricated, AI-generated, and purchased reviews
(AD-02), review suppression and gag clauses (AD-03, reinforced by the Consumer Review Fairness Act),
undisclosed insider reviews and disguised company-controlled review sites (AD-04), and bought fake
social-media indicators like followers/likes/views (AD-05) — each enforceable now with civil penalties.

**Endorsement Guides (AD-01, AD-07).** The June 2023 revision stresses that an influencer's material
connection (payment, free product, affiliate commission, employment, family) must be disclosed
**clearly, upfront, in the post itself** — not buried in a bio, hidden behind "more", lost in hashtag
clutter, or left to a platform's built-in "paid partnership" tag. Results-based testimonials must
reflect typical outcomes or substantiate and disclose generally-expected performance; a bare "results
not typical" line does not cure a misleading impression.

## Sources

- FTC Endorsement Guides — what people are asking: <https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking>
- Endorsement Guides (Federal Register notices): <https://www.ftc.gov/legal-library/browse/federal-register-notices/guides-concerning-use-endorsements-testimonials-advertising>
- Consumer Reviews and Testimonials Rule: <https://www.ftc.gov/legal-library/browse/rules/consumer-reviews-testimonials-rule>
- Reviews Rule — questions and answers: <https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers>
- Consumer Review Fairness Act: <https://www.ftc.gov/business-guidance/resources/consumer-review-fairness-act-what-businesses-need-know>
- Advertising substantiation policy statement: <https://www.ftc.gov/legal-library/browse/federal-register-notices/ftc-policy-statement-regarding-advertising-substantiation>
- Bringing Dark Patterns to Light (2022 staff report): <https://www.ftc.gov/reports/bringing-dark-patterns-light>
- Native Advertising: A Guide for Businesses: <https://www.ftc.gov/business-guidance/resources/native-advertising-guide-businesses>

Not legal advice — verify with counsel.
