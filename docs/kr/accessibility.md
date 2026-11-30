# Accessibility — South Korea compliance guide

This domain covers digital accessibility for a Korea-facing website or app. The legal
duty comes from the **Act on the Prohibition of Discrimination against Persons with
Disabilities and Remedy against Infringement of their Rights** (the "**Anti-Discrimination
Act**", enacted 2007, in force 2008), which bans disability discrimination and requires
that electronic information and services be provided accessibly. The technical standard
is the **Korean Web Content Accessibility Guidelines (KWCAG 2.1, national standard
KS X OT 0003)**, maintained by the **National Information Society Agency (NIA)** under
MSIT and aligned with the W3C's WCAG; native apps follow the **Korea Mobile Application
Accessibility Guidelines**.

Checks for this domain live in `checks/kr/accessibility.yaml` (IDs `AX-01`–`AX-07`).

> **Scope note.** Accessibility duties are **mandatory for public institutions** and
> have been **phased in for private sectors** by the Enforcement Decree over time, so
> whether a given private site/app is strictly mandated depends on its sector and size.
> Sources disagree on the precise private-sector scope, so those items are flagged as
> indicators to verify with counsel.

---

## What the law and KWCAG require

- **No discrimination in electronic services (Art 20/21).** Provide necessary means for
  disabled users to access information and services on an equal basis. → `AX-01`.
- **KWCAG 2.1 conformance (Art 21 + KS X OT 0003).** Web content should conform to the
  national accessibility standard. → `AX-02`.
- **Perceivable (KWCAG Principle 1).** Text alternatives for non-text content; captions
  for media. → `AX-03`.
- **Operable (KWCAG Principle 2).** Full keyboard operability, visible focus, skip
  links, no traps or unavoidable time limits. → `AX-04`.
- **Understandable + robust (KWCAG Principles 3 & 4).** Labels, error identification,
  consistent navigation, and valid markup exposing name/role/value. → `AX-05`.
- **Mobile apps (Korea Mobile Application Accessibility Guidelines).** Screen-reader
  support, labelled controls, correct focus order. → `AX-06`.
- **Mandatory scope + enforcement (Art 21 + Enforcement Decree).** Know whether your
  sector is within the phased mandate and the corrective-order/fine exposure. → `AX-07`.

**What trips a violation.** Core journeys unusable with assistive technology with no
alternative; systematic KWCAG failures (missing alt text, keyboard traps, poor
contrast, unlabelled inputs); an inaccessible app; operating in a mandated sector with
no accessibility programme.

**Enforcement.** On a complaint the National Human Rights Commission can issue
recommendations and the Minister of Justice a corrective order; failing to comply with a
corrective order can carry a fine (reported up to **KRW 30 million**), and civil damages
are possible.

---

## Watch item — KWCAG version and private-sector scope

Most sources identify **KWCAG 2.1 (KS X OT 0003)** as the current standard, but at least
one names **KWCAG 2.2**; and sources split on how strictly private-sector sites are
mandated versus strongly encouraged. The KWCAG version, the exact phased private-sector
scope, and the fine figure were **not re-read from the primary Decree** this session —
confirm the current standard with the **NIA** and the scope/penalties on `law.go.kr`.

---

## Sources

- Korea Law Information Center (English statutes): https://www.law.go.kr/
- W3C WAI — Republic of Korea policy overview: https://www.w3.org/WAI/policies/republic-of-korea
- National Information Society Agency (NIA) / KWCAG standard (confirm current version).

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| AX-01 | No discrimination in electronic services | Anti-Discrimination Act Art 20/21 | live | indicator |
| AX-02 | KWCAG conformance | Art 21 + KWCAG 2.1 (KS X OT 0003) | live | indicator |
| AX-03 | Perceivable: alt text + captions | KWCAG Principle 1 | live | indicator |
| AX-04 | Operable: keyboard, no traps | KWCAG Principle 2 | live | indicator |
| AX-05 | Understandable + robust | KWCAG Principles 3 & 4 | live | indicator |
| AX-06 | Mobile app accessibility | Korea Mobile App Accessibility Guidelines | live | indicator |
| AX-07 | Mandatory scope by sector + enforcement | Art 21 + Enforcement Decree | live | indicator |

The Anti-Discrimination Act's accessibility duty and the role of **KWCAG 2.1 /
KS X OT 0003** as the national standard were **verified on 2026-12-01** against the W3C
WAI policy page and vendor/advocacy summaries. The **exact article numbering**, the
**KWCAG version** (2.1 vs 2.2), the **phased private-sector scope**, and the
**~KRW 30 million** corrective-order fine come from secondary sources and were **not**
re-read from the primary statute/Decree — each check's `verification` field marks this.
Confirm with the NIA and on `law.go.kr`.

---

Not legal advice — verify with counsel.
