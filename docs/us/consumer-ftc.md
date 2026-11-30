# US Consumer Protection / FTC Compliance

Checks for United States federal consumer-protection law enforced chiefly by the FTC. Machine-readable
checks: [`checks/us/consumer-ftc.yaml`](../../checks/us/consumer-ftc.yaml). ID prefix **FTC-**.

> **Two volatile FTC rules — stated accurately below.** The "Click-to-Cancel" rule was **vacated** in
> 2025; the junk-fees rule is **in force but narrow**. Do not treat either as the headlines suggested.

## Volatile-rule status (verified 2026-12-01)

**Click-to-Cancel / amended Negative Option Rule (2024): VACATED, not in force.**
On **8 July 2025** the U.S. Court of Appeals for the Eighth Circuit, in *Custom Communications, Inc.
v. FTC*, **vacated** the FTC's 2024 amended Negative Option Rule ("Click-to-Cancel") on procedural
(rulemaking) grounds, days before its 14 July 2025 effective date. It never took effect. Auto-renewal
and negative-option offers are instead governed by **ROSCA** (online), the **1973 Negative Option
Rule** (16 CFR Part 425), **FTC Act s.5**, and **state auto-renewal laws** (see
[`ecommerce-payments.yaml`](../../checks/us/ecommerce-payments.yaml) PAY-05). This pack hangs the
cancellation check (FTC-03) on those, not on the vacated amendments. In **March 2026** the FTC issued
an **Advance Notice of Proposed Rulemaking** to restart a negative-option rulemaking, and it keeps
bringing ROSCA and s.5 cases applying the same disclosure/consent/easy-cancel principles — but as of
December 2026 **there is still no final federal Click-to-Cancel rule in force**.

**Junk-fees rule (16 CFR Part 464): IN FORCE since 12 May 2025, but only two industries.**
The FTC's *Rule on Unfair or Deceptive Fees* requires up-front **total-price disclosure** for
**live-event tickets** and **short-term lodging** only. It is **not** a general junk-fees ban and does
not cover other retail sectors. The FTC is actively enforcing it (e.g., its settlement with StubHub).
Outside those two industries, hidden mandatory fees are addressed under FTC Act s.5 and **state**
price-transparency laws such as California's SB 478 (FTC-06).

## The framework

| Check | Obligation | Type | Authority |
|---|---|---|---|
| FTC-01 | No unfair or deceptive acts/practices (umbrella) | indicator | FTC Act s.5 (15 U.S.C. 45) |
| FTC-02 | ROSCA: disclose terms, get express consent, simple cancel (online subscriptions) | hard | 15 U.S.C. 8401-8405 |
| FTC-03 | Auto-renewal / negative option (Click-to-Cancel **vacated**) | indicator | 16 CFR 425; ROSCA; state law |
| FTC-04 | Mail/Internet Order Rule: ship on time or notify + refund | hard | 16 CFR Part 435 |
| FTC-05 | Junk-fees rule: total price for tickets/lodging | hard | 16 CFR Part 464 (eff. 2025-05-12) |
| FTC-06 | Price transparency / drip pricing outside tickets+lodging | indicator | FTC Act s.5; state laws |
| FTC-07 | "Made in USA": all-or-virtually-all | hard | 15 U.S.C. 45a; 16 CFR Part 323 |
| FTC-08 | Refund/return/cancellation terms disclosed and honored | indicator | FTC Act s.5; state posting laws |

**`hard` vs `indicator`.** `hard` covers binding rules with an objectively testable pass/fail (ROSCA
disclosures, the 30-day shipping rule, the tickets/lodging total-price rule, the Made-in-USA
standard). `indicator` covers the open-textured s.5 standard, the vacated Click-to-Cancel provisions
(best practice, not a current mandate), and sector-outside-the-rule or state-varying items.

## Sources

- FTC Act: <https://www.ftc.gov/legal-library/browse/statutes/federal-trade-commission-act>
- ROSCA: <https://www.ftc.gov/legal-library/browse/statutes/restore-online-shoppers-confidence-act>
- Negative Option Rule: <https://www.ftc.gov/legal-library/browse/rules/negative-option-rule>
- Eighth Circuit vacates Click-to-Cancel (Greenberg Traurig, Jul 2025): <https://www.gtlaw.com/en/insights/2025/7/eighth-circuit-vacates-ftcs-click-to-cancel-rule>
- Mail, Internet, or Telephone Order Merchandise Rule: <https://www.ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule>
- Rule on Unfair or Deceptive Fees (junk fees): <https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees>
- Junk-fees rule — Federal Register (10 Jan 2025): <https://www.govinfo.gov/content/pkg/FR-2025-01-10/html/2024-30293.htm>
- Complying with the Made in USA Standard: <https://www.ftc.gov/business-guidance/resources/complying-made-usa-standard>
- Made in USA Labeling Rule: <https://www.ftc.gov/legal-library/browse/rules/made-usa-labeling-rule>

Confirm the current status of the Negative Option / Click-to-Cancel matter and the junk-fees rule
against ftc.gov before relying on them, as both have been litigated.

Not legal advice — verify with counsel.
