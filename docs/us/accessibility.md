# US Accessibility Compliance

Checks for United States digital-accessibility obligations. Machine-readable checks:
[`checks/us/accessibility.yaml`](../../checks/us/accessibility.yaml). ID prefix **AX-**.

> **There is no federal regulation setting an explicit technical accessibility standard for ordinary
> private commercial websites.** Private-web ADA obligations rest on a **circuit split**, so those
> checks are `indicator`. WCAG 2.1 AA is the working target.

## The landscape

| Regime | Who it binds | Standard | Check |
|---|---|---|---|
| **ADA Title III** (public accommodations) | private businesses | **No DOJ web rule**; circuit split on coverage/nexus | AX-01 |
| **WCAG 2.1 AA** (W3C) | de-facto benchmark | used by courts and DOJ settlements for private sites | AX-02, AX-07 |
| **Section 508** | federal agencies + their contractors | Revised 508 Standards = **WCAG 2.0 AA** | AX-03 |
| **ADA Title II** (DOJ 2024 web rule) | **state/local government** + vendors | **WCAG 2.1 AA**, deadlines extended to 2027-2028 | AX-06 |
| **State analogs** (e.g., CA Unruh Act) | varies by state | ties to ADA violations; statutory damages | AX-04 |

**Read the standards carefully — they are not the same version.**

- **Section 508 incorporates WCAG 2.0 Level AA** (36 CFR Part 1194, Revised 508 Standards), **not
  2.1**. It binds federal agencies and ICT sold to the federal government.
- **DOJ's 2024 ADA Title II rule uses WCAG 2.1 Level AA**, but that governs **state and local
  government** web content and apps — **not** private businesses. A DOJ interim final rule (Apr 2026)
  **extended the deadlines by one year**: entities serving 50,000+ people by **26 Apr 2027**, smaller
  entities and special districts by **26 Apr 2028**.
- For **private commercial sites**, no federal rule fixes a version; **WCAG 2.1 AA** is the practical
  target courts and settlements use.

## Why most private-web checks are `indicator`

ADA **Title III** does not come with a DOJ web regulation, and the federal circuits disagree on whether
a website is a "place of public accommodation" and whether a nexus to a physical store is required.
DOJ has issued **guidance** (2022) encouraging accessibility but no binding Title III web standard. So
AX-01, AX-02, AX-04, AX-06, AX-07 and AX-08 are flagged `indicator` for counsel — the exposure is real
(demand letters are common, especially in California and New York) but the legal obligation depends on
the circuit and facts. Section 508 (AX-03) is a genuine standard, but only where there is a
federal-government nexus.

## Testable core (AX-07)

Regardless of the legal theory, the recurring, objective barriers map to WCAG 2.1 AA and are worth
fixing first: missing image **alt text** (1.1.1), insufficient **colour contrast** (1.4.3), controls
not **keyboard-operable** (2.1.1), no visible **focus indicator** (2.4.7), and **unlabeled form
fields** (4.1.2). AX-08 extends this to third-party widgets and downloadable PDFs, and notes that
automated **accessibility overlays are not a recognized substitute** for real conformance.

## Sources

- DOJ ADA — guidance on web accessibility: <https://www.ada.gov/resources/web-guidance/>
- DOJ ADA Title II 2024 web rule: <https://www.ada.gov/resources/2024-03-08-web-rule/>
- Title II web rule (Federal Register, 24 Apr 2024): <https://www.federalregister.gov/documents/2024/04/24/2024-07758/nondiscrimination-on-the-basis-of-disability-accessibility-of-web-information-and-services-of-state>
- Section 508 — applicability and conformance: <https://www.section508.gov/develop/applicability-conformance/>
- U.S. Access Board — ICT standards (36 CFR 1194): <https://www.access-board.gov/ict/>
- W3C WCAG standards: <https://www.w3.org/WAI/standards-guidelines/wcag/>

Confirm the governing circuit's ADA Title III position and your WCAG target with counsel before relying
on these.

Not legal advice — verify with counsel.
