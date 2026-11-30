# Accessibility — UK compliance guide

This domain covers digital accessibility: whether a website or app can be used by
disabled people. The UK position differs by sector:

- **Private sector (indicator).** The **Equality Act 2010** requires service
  providers to make **reasonable adjustments** so disabled people are not put at a
  substantial disadvantage. This anticipatory duty is widely understood to extend
  to the websites and apps through which services are provided, but there is no
  statute that fixes a specific technical standard for private-sector sites and the
  case law is limited — so these checks are **indicators**, with **WCAG 2.2 AA** as
  the practical benchmark.
- **Public sector (hard).** The **Public Sector Bodies (Websites and Mobile
  Applications) (No. 2) Accessibility Regulations 2018** (SI 2018/952) require
  public sector bodies to meet **WCAG 2.2 AA** and publish an accessibility
  statement. These are **hard** checks, but apply **only to public sector bodies**.

Checks for this domain live in `checks/uk/accessibility.yaml` (IDs `AX-01`–`AX-10`).

---

## The standard — WCAG 2.2 AA

GOV.UK now states the standard for public-sector sites and apps as **WCAG 2.2 AA**
(updated from the earlier 2.1 AA). WCAG 2.2 is the current W3C Recommendation and
adds criteria over 2.1. These checks therefore use **WCAG 2.2 AA** as the target
for both sectors, while recognising that for the private sector it is evidence of
reasonable adjustment rather than a statutory line.

---

## Statute 1 — Equality Act 2010 (private sector, live)

- **Reasonable adjustments (ss.20–21, 29).** Take reasonable steps so disabled
  users can access and complete core journeys, or provide an accessible
  alternative. → `AX-01`.
- **WCAG 2.2 AA as the practical standard.** Audit against WCAG 2.2 AA; fix Level
  A/AA failures. → `AX-02`.

The practical WCAG criteria below apply to any site aiming to evidence reasonable
adjustments:

- **Keyboard operability** (SC 2.1.1, 2.1.2, 2.4.7). → `AX-05`.
- **Text alternatives** (SC 1.1.1). → `AX-06`.
- **Colour contrast** (SC 1.4.3, 1.4.11). → `AX-07`.
- **Form labels and error identification** (SC 1.3.1, 3.3.1–3.3.3). → `AX-08`.
- **Captions and media alternatives** (SC 1.2.1–1.2.5). → `AX-09`.
- **Reflow and resize** (SC 1.4.4, 1.4.10). → `AX-10`.

**Sources.**
- Equality Act 2010: https://www.legislation.gov.uk/ukpga/2010/15/contents
- WCAG 2.2: https://www.w3.org/TR/WCAG22/

---

## Statute 2 — Public Sector Bodies Accessibility Regulations 2018 (public sector, live)

Applies **only** to public sector bodies — skip for ordinary commercial sites.

- **WCAG 2.2 AA (regs 4–6).** Meet WCAG 2.2 AA unless a documented disproportionate
  burden applies. → `AX-03`.
- **Accessibility statement (reg 8).** Publish and keep reviewed a compliant
  statement: how accessible the service is, non-accessible content and why, and how
  to request alternatives or report problems. → `AX-04`.

**Sources.**
- GOV.UK accessibility requirements: https://www.gov.uk/guidance/accessibility-requirements-for-public-sector-websites-and-apps
- SI 2018/952: https://www.legislation.gov.uk/uksi/2018/952/contents

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| AX-01 | Reasonable adjustments for the service | Equality Act 2010 | live | indicator |
| AX-02 | WCAG 2.2 AA as practical standard | Equality Act / WCAG | live | indicator |
| AX-03 | Public sector meets WCAG 2.2 AA | PSBAR 2018 | live | hard |
| AX-04 | Public sector accessibility statement | PSBAR 2018 | live | hard |
| AX-05 | Keyboard operable | WCAG 2.2 AA | live | indicator |
| AX-06 | Text alternatives for images | WCAG 2.2 AA | live | indicator |
| AX-07 | Sufficient colour contrast | WCAG 2.2 AA | live | indicator |
| AX-08 | Form labels + error identification | WCAG 2.2 AA | live | indicator |
| AX-09 | Captions + media alternatives | WCAG 2.2 AA | live | indicator |
| AX-10 | Reflow / usable at 200% zoom | WCAG 2.2 AA | live | indicator |

---

Not legal advice — verify with counsel.
