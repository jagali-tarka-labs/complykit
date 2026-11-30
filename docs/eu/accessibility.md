# Accessibility — EU compliance guide

This domain covers the accessibility duties an EU-facing website, app or service
must meet. Two regimes matter, plus one technical standard:

- **European Accessibility Act — Directive (EU) 2019/882 (EAA)** — a **Directive**,
  via national law; its obligations **apply from 28 June 2025** to a list of products
  and services that **includes e-commerce consumer services**. This is the headline
  change for online retailers. → the `AX-` checks.
- **EN 301 549** — the harmonised technical standard that gives a presumption of
  conformance, incorporating **WCAG 2.1 level AA** as the practical web/app target.
- **Web Accessibility Directive (EU) 2016/2102 (WAD)** — a **Directive** for
  **public-sector bodies'** websites and apps; separate from the EAA.

Checks for this domain live in `checks/eu/accessibility.yaml` (IDs `AX-01`–`AX-10`).

---

## The date that matters

The EAA has **applied since 28 June 2025**. A B2C e-commerce service aimed at EU
consumers is in scope now and must meet the accessibility requirements unless an
exemption applies. Two exemptions are real but must be assessed, not assumed:

- **Microenterprise services exemption (Art 4(5)).** A service provider with **fewer
  than 10 persons and annual turnover/balance-sheet total ≤ EUR 2 million** is exempt
  from the EAA service obligations. It is a service-provider exemption — product
  operators do not get it the same way. → `AX-02`.
- **Disproportionate burden / fundamental alteration (Art 14).** Not a blanket
  opt-out: it needs a documented, reasoned, periodically-reviewed assessment.
  → `AX-08`.
- **Transitional period to 28 June 2030 (Art 32).** Covers services using products
  lawfully in use before 28 June 2025 and pre-existing service contracts — not
  net-new services launched after that date. → `AX-10`.

> Article numbers for the microenterprise exemption, the service-information duty
> and the transitional period are cited from recall and flagged in the YAML as
> "confirm on eur-lex"; the **28 June 2025** application date and the e-commerce
> scope are confirmed across the Commission and multiple legal sources.

---

## What conformance looks like (EN 301 549 / WCAG 2.1 AA)

The EAA's Annex I sets functional requirements; in practice web and mobile meet them
by conforming to **EN 301 549**, which incorporates **WCAG 2.1 AA**. The four
principles:

- **Perceivable** — text alternatives for images, captions (and audio description)
  for media, no colour-only meaning, contrast ≥ 4.5:1 (3:1 large text / UI). → `AX-04`.
- **Operable** — full keyboard operation without traps, visible focus, adjustable
  time limits, no seizure-risk flashing. → `AX-05`.
- **Understandable** — labelled form fields, text error messages, consistent
  navigation. → `AX-09`.
- **Robust** — valid markup and correct name/role/value so assistive technologies
  can interpret custom controls. → `AX-09`.

Plus a published **accessibility statement / conformance information** in an
accessible format (and, for public-sector sites under the WAD, a statement with a
feedback mechanism). → `AX-06`, `AX-03`.

**What trips a violation.** An in-scope shop with no conformance work and no valid
exemption; missing alt text or captions; contrast below AA; a checkout that cannot
be completed by keyboard; unlabelled form fields; no accessibility statement;
relying on "disproportionate burden" or the transitional period without the basis.

**Enforcement.** National market-surveillance authorities designated under the EAA;
remedies/penalties are set by each Member State's implementing law. The WAD is
enforced separately for public-sector bodies.

---

## Sources

- European Accessibility Act — Directive (EU) 2019/882: https://eur-lex.europa.eu/eli/dir/2019/882/oj
- European Commission — EAA page: https://ec.europa.eu/social/main.jsp?catId=1202
- Web Accessibility Directive (EU) 2016/2102: https://eur-lex.europa.eu/eli/dir/2016/2102/oj
- WCAG 2.1 (W3C Recommendation): https://www.w3.org/TR/WCAG21/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| AX-01 | EAA applies to e-commerce service | EAA Art 2 | live (28 Jun 2025) | hard |
| AX-02 | Microenterprise exemption assessed | EAA Art 4(5) | live | indicator |
| AX-03 | WCAG 2.1 AA / EN 301 549 conformance | EAA Annex I | live | indicator |
| AX-04 | Perceivable (alt, captions, contrast) | EAA / WCAG | live | indicator |
| AX-05 | Operable (keyboard, focus, timing) | EAA / WCAG | live | indicator |
| AX-06 | Accessibility statement published | EAA / WAD | live | indicator |
| AX-07 | Public-sector WAD conformance | WAD 2016/2102 | live | indicator |
| AX-08 | Non-conformity / disproportionate burden | EAA Art 14 | live | indicator |
| AX-09 | Understandable & robust (forms, ARIA) | EAA / WCAG | live | indicator |
| AX-10 | Transitional period within limits | EAA Art 32 | live | indicator |

The **28 June 2025** application date and the e-commerce scope were **verified
2026-12-01** by web search across the Commission and multiple legal sources. The
microenterprise threshold (<10 staff / ≤ EUR 2m) is the standard EU SME definition,
and all EAA article numbers (incl. Art 4(5) and the EN 301 549 / WCAG mapping) are
**from recall, not re-checked against the primary text/standard this session** —
confirm on EUR-Lex / ETSI; each check's `verification` field marks this.

---

Not legal advice — verify with counsel.
