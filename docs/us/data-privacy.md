# US Data Privacy Compliance

Checks for United States consumer data-privacy obligations. Machine-readable checks:
[`checks/us/data-privacy.yaml`](../../checks/us/data-privacy.yaml). ID prefix **DP-**.

> **There is no single federal consumer-privacy law.** US privacy is a patchwork of (a) state
> comprehensive privacy laws and (b) sectoral federal laws (COPPA, HIPAA, GLBA). This pack writes
> checks for the **common obligations** of the state-law family and flags threshold/state-specific
> items as `indicator`.

## The state-law family

As of October 2026, **~24 states** have enacted comprehensive consumer-privacy laws. **California**
(the CCPA, as amended by the CPRA) is the anchor and the strictest; **Virginia (VCDPA)**, **Colorado
(CPA)**, **Connecticut (CTDPA)** and **Utah (UCPA)** led the first wave, with ~19 more following.
They share a common core, with variations:

| Common obligation | Check | Notes on the patchwork |
|---|---|---|
| Privacy notice / policy | DP-01 | California adds retention + source-category disclosures |
| Opt-out of sale/sharing ("Do Not Sell or Share") | DP-02 | California's "Your Privacy Choices" link; most states cover sale |
| Honor Global Privacy Control / universal opt-out | DP-03 | CA (GPC), CO and CT **require** honoring a universal opt-out signal |
| Sensitive data | DP-04 | **California = opt-out/limit**; **most other states = opt-in consent** |
| Access / delete / correct / portability | DP-05 | ~45-day response default; CA needs two request methods for many businesses |
| Non-discrimination + no dark-pattern consent | DP-06 | CPRA: dark-pattern "consent" is not valid consent |
| Opt-out of targeted advertising / profiling | DP-07 | Common across the VA/CO/CT family |
| Applicability thresholds | DP-08 | **Indicator** — CPI-adjusted, state-specific |

**Why so many indicators.** Which law applies, and whether sensitive-data processing needs opt-in or
only an opt-out, both turn on the resident's state and on revenue/volume thresholds. Those are routed
to counsel (`indicator`) rather than decided from the storefront.

## Sectoral federal laws

- **COPPA (DP-09)** — if a service is directed to children under 13, or knowingly collects under-13
  data, it needs a children's notice and **verifiable parental consent before collection**. The
  **amended COPPA Rule** (16 CFR Part 312) took effect **23 Jun 2025**, with most compliance required
  by **22 Apr 2026**; it adds separate consent for third-party disclosures (e.g., targeted ads,
  certain AI uses) and new verifiable-consent methods. Typed `hard` and **critical**.
- **HIPAA (DP-11)** — applies **only** to covered entities / business associates handling protected
  health information. Most e-commerce is **not** covered. `indicator`.
- **GLBA (DP-12)** — applies **only** to financial institutions; adds the FTC Safeguards Rule. Most
  retailers are not financial institutions. `indicator`.

## Data brokers (DP-10)

Businesses that sell personal data of consumers with whom they have no direct relationship may be
**data brokers** and must register in **California, Texas, Oregon and Vermont**. California's **Delete
Act** adds the **Delete Request and Opt-out Platform (DROP)**: the consumer portal opened **1 Jan
2026**, and brokers' duty to access DROP (at least every 45 days) and process deletion requests began
**1 Aug 2026**. `indicator` — status depends on the data-sourcing model.

## Sources

- California AG — CCPA: <https://oag.ca.gov/privacy/ccpa>
- California Privacy Protection Agency — regulations: <https://cppa.ca.gov/regulations/>
- Colorado AG — Colorado Privacy Act: <https://coag.gov/resources/colorado-privacy-act/>
- Virginia AG — privacy: <https://law.lis.virginia.gov/vacodefull/title59.1/chapter53/>
- FTC — Children's Privacy (COPPA): <https://www.ftc.gov/business-guidance/privacy-security/childrens-privacy>
- Amended COPPA Rule (Federal Register, 22 Apr 2025): <https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule>
- California Delete Act / DROP: <https://cppa.ca.gov/data_brokers>
- HHS — HIPAA for professionals: <https://www.hhs.gov/hipaa/for-professionals/index.html>
- FTC — Gramm-Leach-Bliley Act: <https://www.ftc.gov/business-guidance/privacy-security/gramm-leach-bliley-act>
- State-law count (MultiState, Oct 2026): <https://www.multistate.us/insider/2026/10/28/twenty-four-states-now-have-comprehensive-consumer-privacy-laws>

Verify exact statutory section numbers and your state-by-state applicability against primary sources
before relying on them.

Not legal advice — verify with counsel.
