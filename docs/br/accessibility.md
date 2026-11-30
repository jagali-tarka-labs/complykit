# Accessibility — Brazil (BR) compliance guide

This domain covers the duty to make digital services accessible under the **Lei
Brasileira de Inclusão da Pessoa com Deficiência — Lei nº 13.146/2015 (LBI, also
called the Estatuto da Pessoa com Deficiência)**, in force since 2016 and therefore
**live today**.

Checks for this domain live in `checks/br/accessibility.yaml` (IDs `AX-01`–`AX-08`).

> **Private-web applicability — important.** LBI **Art 63** makes web accessibility
> mandatory for internet sites maintained by **companies with their seat or a
> commercial representation in Brazil**, as well as government bodies. This is a legal
> duty on **private businesses**, not only the public sector. Brazil now has a
> dedicated technical standard — **ABNT NBR 17225:2025** (web accessibility, published
> 11 Mar 2025, aligned to **WCAG 2.2**) — but the government act that would make Art 63
> compliance *mandatorily enforceable* is **still not published** (as of 2026 the MPF
> is litigating to force it), so NBR 17225 / eMAG / WCAG conformance is applied as the
> defensible benchmark rather than a decreed rule.

---

## What the law requires

- **Accessibility duty (LBI Art 63).** Accessibility is mandatory for in-scope sites,
  following recognised international practices and guidelines. → `AX-01`.
- **Accessibility symbol (Art 63 §1).** The site must display an accessibility symbol
  in a prominent position. → `AX-02`.
- **NBR 17225 / WCAG / eMAG benchmark (Art 63 "international guidelines").** The
  Brazilian standard **ABNT NBR 17225:2025** (aligned to WCAG 2.2) and, for the public
  reference model, the **eMAG (Modelo de Acessibilidade em Governo Eletrônico)** are
  the practical benchmarks; **WCAG 2.1 AA / NBR 17225** is the defensible target while
  Art 63's mandatory regulation remains pending. → `AX-03`.
- **Keyboard & screen-reader operability (WCAG 2.1 Operable/Robust).** Core journeys
  work by keyboard and expose correct roles/names to assistive technology. → `AX-04`.
- **Text alternatives (WCAG 1.1.1).** Informative images and icon controls carry
  meaningful alternatives. → `AX-05`.
- **Colour contrast (WCAG 1.4.3).** Text and essential controls meet the contrast
  minimum (4.5:1 for normal text). → `AX-06`.
- **Accessible forms (WCAG 3.3).** Fields have programmatic labels, and errors are
  identified and described in text. → `AX-07`.
- **Media alternatives (WCAG 1.2).** Informational audio/video offers captions or a
  transcript. → `AX-08`.

**What trips a violation.** An in-scope commercial site with no meaningful
accessibility provision at all, or no prominent accessibility symbol; beyond that,
material WCAG failures — keyboard traps, missing alt text, low contrast, unlabelled
forms, uncaptioned informational media — are flagged as indicators for remediation.

**Enforcement.** The Ministério Público (civil public actions), consumer and
disability-rights bodies, and the courts; accessibility failures can also surface as a
consumer-law defect. There is no single accessibility regulator issuing fines under
Art 63 while its technical regulation remains pending.

---

## Sources

- LBI — Lei nº 13.146/2015 (Planalto): https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm
- Governo Digital — acessibilidade digital / eMAG: https://www.gov.br/governodigital/pt-br/acessibilidade-e-usuario/acessibilidade-digital
- ABNT NBR 17225:2025 (acessibilidade digital para web) — overview: https://www.gov.br/governodigital/pt-br/acessibilidade-e-usuario/acessibilidade-digital
- WCAG (W3C): https://www.w3.org/WAI/standards-guidelines/wcag/

---

## Check index

| ID | Title | Basis | Live from | Type |
|----|-------|-------|-----------|------|
| AX-01 | Web accessibility duty (private sites) | LBI Art 63 | live | hard |
| AX-02 | Accessibility symbol displayed | LBI Art 63 §1 | live | hard |
| AX-03 | NBR 17225 / WCAG / eMAG conformance | LBI Art 63 / NBR 17225 / WCAG | live | indicator |
| AX-04 | Keyboard + screen-reader operable | WCAG 2.1 | live | indicator |
| AX-05 | Text alternatives for images | WCAG 1.1.1 | live | indicator |
| AX-06 | Colour contrast minimum | WCAG 1.4.3 | live | indicator |
| AX-07 | Form labels + error handling | WCAG 3.3 | live | indicator |
| AX-08 | Captions for media | WCAG 1.2 | live | indicator |

LBI Art 63's **private-web applicability** (companies with a Brazil seat/commercial
representation) and the **accessibility-symbol** duty (§1) were verified against
primary-text/MPF reporting on 2026-12-01. **ABNT NBR 17225:2025** (published 11 Mar
2025, aligned to WCAG 2.2) exists as the Brazilian technical standard, but the act that
would make Art 63 mandatorily enforceable is still pending — verified the same day via
ABNT/CGI.br/MPF reporting. The specific WCAG success-criteria numbers are benchmark
guidance, not a Brazilian decree, and are marked as indicators.

---

Not legal advice — verify with counsel.
