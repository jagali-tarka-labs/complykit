# Accessibility — Switzerland (CH) compliance guide

The most important thing to understand here: **Switzerland is not the EU.** There is
**no in-force Swiss equivalent of the European Accessibility Act** binding an ordinary
private e-commerce website. The binding web-accessibility duty runs through the
**Disability Discrimination Act (BehiG / LHand, SR 151.3)** and applies **mainly to
the federal administration and public / public-service bodies**. The federal technical
standard is **eCH-0059** (currently **v3**, requiring **WCAG 2.1 level AA**).

**Private-sector duties are limited and contested.** So almost every private-sector
check in this pack is an **indicator**, and the **public/private split** is stated
throughout.

Checks for this domain live in `checks/ch/accessibility.yaml` (IDs `AX-01`–`AX-08`).

---

## The public / private split

- **Public / public-service bodies** must make their websites and apps accessible
  under the BehiG; in practice that means **eCH-0059 v3 / WCAG 2.1 AA**, plus an
  accessibility statement with a feedback route. This is clear and verifiable for the
  **federal administration**. → `AX-01`, `AX-07`.
- **Ordinary private shops** are **not** subject to a blanket Swiss WCAG mandate. The
  BehiG constrains **discrimination by providers of services available to the
  public**, and sector rules may apply, but there is no general private
  web-accessibility statute in force. The scope must be **assessed, not assumed** in
  either direction. → `AX-02`.

> Several vendor sources claim private-sector accessibility became mandatory "from
> June 2025" or will from "2027". **The June 2025 date appears to be confusion with
> the EU's European Accessibility Act**, and the reform dates conflict across
> sources. This pack does **not** encode any private-sector effective date; `AX-08`
> treats a BehiG reform as a **watch item to confirm on news.admin.ch / Fedlex**, not
> a live duty.

## The EU hook for Swiss shops

A Swiss shop that **sells into the EU** is separately caught by the **European
Accessibility Act (Directive (EU) 2019/882)**, whose requirements apply from **28 June
2025** to e-commerce consumer services — regardless of Swiss law. For that EU-facing
activity, **WCAG 2.1 AA** is effectively required. → `AX-03`, and see
`checks/eu/accessibility.yaml`.

## What conformance looks like (WCAG 2.1 AA)

Mandatory for public bodies via eCH-0059, good practice (and the EU target) elsewhere:

- **Perceivable** — alt text, captions, no colour-only meaning, contrast ≥ 4.5:1 (3:1
  large text / UI). → `AX-04`.
- **Operable** — full keyboard operation without traps, visible focus, adjustable
  time limits, no seizure-risk flashing. → `AX-05`.
- **Understandable & robust** — labelled form fields, text error messages, consistent
  navigation, and correct name/role/value for assistive technologies. → `AX-06`.

**What trips a violation.** A **public-service** site below WCAG 2.1 AA or with no
accessibility statement (hard failure for public bodies); for **private** sites, the
indicators flag missing alt text/captions, sub-AA contrast, keyboard-inoperable
checkout, unlabelled forms — and two scoping errors: assuming an EU-style private
mandate exists in Switzerland (it generally does not), or dismissing accessibility
entirely while selling into the EU or ignoring pending reform.

**Enforcement.** For public bodies, through the BehiG and federal administrative
channels. There is no general private-sector enforcement regime under current Swiss
law; private exposure is mainly **EU-driven** (for EU sales) or reputational.

---

## Sources

- BehiG / LHand (SR 151.3), Fedlex: https://www.fedlex.admin.ch/eli/cc/2003/667/en
- Federal IT Steering — accessibility in the federal administration: https://www.bit.admin.ch/en/accessibility-in-the-federal-administration
- Federal Office for Gender Equality (EBGB) — accessibility: https://www.ebg.admin.ch/en/accessibility-in-the-federal-administration
- eCH-0059 / WCAG 2.1 (W3C Recommendation): https://www.w3.org/TR/WCAG21/
- European Accessibility Act — Directive (EU) 2019/882: https://eur-lex.europa.eu/eli/dir/2019/882/oj

---

## Check index

| ID | Title | Basis | Live from | Type |
|----|-------|-------|-----------|------|
| AX-01 | Public / public-service bodies meet BehiG | BehiG + eCH-0059 | live | indicator |
| AX-02 | Private-sector duty assessed (no blanket mandate) | BehiG | live | indicator |
| AX-03 | EU Accessibility Act applies if selling into the EU | EAA 2019/882 | live | indicator |
| AX-04 | Perceivable (alt, captions, contrast) | eCH-0059 / WCAG | live | indicator |
| AX-05 | Operable (keyboard, focus, timing) | eCH-0059 / WCAG | live | indicator |
| AX-06 | Understandable & robust (forms, ARIA) | eCH-0059 / WCAG | live | indicator |
| AX-07 | Accessibility statement (public) / good practice | BehiG + eCH-0059 | live | indicator |
| AX-08 | Watch for BehiG / accessibility reform | BehiG (reform) | live | indicator |

**Verification.** The **eCH-0059 v3 / WCAG 2.1 AA** standard for the **federal
administration** and the **public-sector focus** of the BehiG (no in-force blanket
private web-accessibility mandate) were **verified 2026-12-01** against bit.admin.ch,
ebgb.admin.ch and multiple sources (web search). The EAA 28 June 2025 scope is
cross-referenced from the EU pack. **BehiG article numbers and any private-sector
reform date are from recall / unverified** — sources conflict on the dates, so
`AX-08` says to confirm on news.admin.ch / Fedlex before relying on any of them.

---

Not legal advice — verify with counsel.
