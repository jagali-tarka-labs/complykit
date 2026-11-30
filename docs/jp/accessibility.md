# Accessibility — Japan compliance guide

This domain covers accessibility duties for a Japan-facing website or app. Two things
matter — one legal duty and one technical standard:

- **Act for Eliminating Discrimination against Persons with Disabilities (障害者差別解消法)**,
  Act No. 65 of 2013, as amended by the 2021 Act. Since **1 April 2024**, providing
  **reasonable accommodation** became a **legal duty for private business operators** (it was
  previously best-efforts). Unjust discriminatory treatment was already prohibited. →
  `AX-01`–`AX-04`.
- **JIS X 8341-3:2016** — the Japanese Industrial Standard for web accessibility, **identical
  to ISO/IEC 40500:2012**, i.e. aligned with **WCAG 2.0** (level AA is the usual target). It
  is a **standard, not itself a private-sector legal mandate**, so the conformance checks are
  **indicators**. → `AX-05`–`AX-09`.

Checks live in `checks/jp/accessibility.yaml` (IDs `AX-01`–`AX-09`). References:
soumu.go.jp (MIC) and cao.go.jp (Cabinet Office).

---

## The date that matters: 1 April 2024

From **1 April 2024**, a private business must provide **reasonable accommodation** when a
person with a disability asks for a social barrier to be removed and doing so is **not a
disproportionate burden** — for example, offering an alternative or assisted route when a
disabled user cannot complete an online flow. Important nuances:

- The duty is **request-driven**, so in practice the business needs a **reachable contact
  route** a disabled user can use when the standard flow fails. → `AX-03`.
- **Proactive** web/app accessibility ("environmental improvement") remains a **best-efforts
  duty**, not a hard mandate. → `AX-04`.
- The Act sets **no direct fine** for failing to accommodate; enforcement is through
  guidance, reporting and dialogue. So `AX-01` and `AX-02` are marked `hard` because the duty
  is clear; `AX-03` (a help channel) is a practical corollary, and conformance to the
  technical standard is an **indicator**.

---

## What conformance looks like (JIS X 8341-3:2016 = WCAG 2.0)

Japan's recognised technical benchmark is **JIS X 8341-3:2016**, which maps to **WCAG 2.0**
(not 2.1 or 2.2) at **level AA**. The four principles:

- **Perceivable** — text alternatives, captions, no colour-only meaning, AA contrast
  (4.5:1 / 3:1). → `AX-06`.
- **Operable** — full keyboard operation without traps, visible focus, adjustable timing.
  → `AX-07`.
- **Understandable & robust** — labelled form fields, text error messages, consistent
  navigation, correct name/role/value for assistive tech. → `AX-08`.

Public-sector bodies are expected (per MIC guidance) to publish a **JIS X 8341-3:2016
conformance statement** with scope, level, method and a feedback route; it is good practice
for others too. → `AX-09`.

> **Verification.** The **1 April 2024** private-sector reasonable-accommodation duty and the
> fact that **JIS X 8341-3:2016 = ISO/IEC 40500:2012 = WCAG 2.0** (current edition, level AA)
> are **confirmed by web search** across the Cabinet Office, MIC/JSA and legal sources. The
> disability-Act **article numbers** (Art 5, Art 8) are from recall and flagged "confirm" in
> the YAML.

---

## Sources

- Act for Eliminating Discrimination against Persons with Disabilities (official translation): https://www.japaneselawtranslation.go.jp/en/laws/view/3052/en
- Cabinet Office — disability policy: https://www.cao.go.jp/
- Ministry of Internal Affairs and Communications (MIC): https://www.soumu.go.jp/
- WCAG 2.0 (W3C Recommendation): https://www.w3.org/TR/WCAG20/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| AX-01 | Reasonable accommodation provided | Disability Act (2021 amd) | live (1 Apr 2024) | hard |
| AX-02 | No unjust discriminatory treatment | Disability Act Art 8(1) | live | hard |
| AX-03 | Accommodation/help channel exists | Disability Act | live | indicator |
| AX-04 | Environmental improvement pursued | Disability Act Art 5 | live | indicator |
| AX-05 | JIS X 8341-3:2016 (WCAG 2.0) AA target | JIS X 8341-3:2016 | live | indicator |
| AX-06 | Perceivable (alt, captions, contrast) | JIS / WCAG 2.0 | live | indicator |
| AX-07 | Operable (keyboard, focus) | JIS / WCAG 2.0 | live | indicator |
| AX-08 | Understandable & robust (forms, ARIA) | JIS / WCAG 2.0 | live | indicator |
| AX-09 | Conformance statement published | JIS / MIC guidance | live | indicator |

The **1 April 2024** duty and the **JIS X 8341-3:2016 = WCAG 2.0** mapping are verified by
web search; disability-Act article numbers are from recall — confirm on the JLT text /
cao.go.jp. Each check's `verification` field records this.

---

Not legal advice — verify with counsel.
