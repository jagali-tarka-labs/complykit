# ePrivacy & Cookies — EU compliance guide

This domain covers cookies, trackers and electronic marketing under the **ePrivacy
Directive 2002/58/EC** (as amended by **2009/136/EC**). ePrivacy is a **Directive**,
so it applies through each Member State's national implementing law (for example
Germany's TDDDG, France's Code des postes et des communications électroniques
enforced by the CNIL, and equivalent national cookie rules elsewhere). Its consent
standard is **borrowed from the GDPR**, so cookie consent must meet the GDPR
consent bar.

Checks for this domain live in `checks/eu/eprivacy-cookies.yaml` (IDs `EP-01`–`EP-10`).

---

## What the law requires

The operative rule is **Article 5(3)**: storing information on, or reading
information from, a user's device is allowed only with **prior consent after clear
and comprehensive information**, except where strictly necessary for a service the
user explicitly requested. Everything else follows from that plus the GDPR consent
standard and EDPB guidance:

- **Prior consent before non-essential cookies/trackers fire (Art 5(3)).** Nothing
  non-essential may be set or read before opt-in. → `EP-01`, `EP-09` (verify with a
  network trace on first load).
- **Strictly-necessary exemption scoped tightly.** Session/basket, auth, security,
  and the consent-choice cookie are exempt; analytics, advertising, A/B testing and
  social plugins are **not**. → `EP-02`.
- **No cookie wall.** The EDPB position is that access cannot be conditioned on
  accepting non-essential cookies; note some authorities allow "consent or pay"
  under conditions, so this is an indicator. → `EP-03`.
- **Reject as easy as accept.** An equally prominent "Reject all" on the first
  layer — missing/obscured reject buttons have drawn fines (e.g. CNIL). → `EP-04`.
- **Active choice, no pre-ticked boxes.** *Planet49* (CJEU **C-673/17**, 1 Oct
  2019): a pre-ticked default-on checkbox is not valid consent, and "continued
  browsing = consent" does not work. → `EP-05`.
- **Granular, per-purpose consent** with the third parties disclosed. → `EP-06`.
- **Withdrawable at any time, as easily as given** — a persistent "Cookie settings"
  control. → `EP-07`.
- **Clear information before consent** via a cookie policy listing each cookie's
  purpose, duration and third-party recipients. → `EP-08`.
- **Electronic marketing (Art 13).** Email/SMS marketing needs prior consent or the
  narrow **soft opt-in** (own similar products to an existing customer, with an easy
  opt-out at collection and in every message). → `EP-09`.
- **Consent logged and renewed** — be able to demonstrate consent (GDPR Art 7(1))
  and re-prompt periodically; indefinite "consent" is weak. → `EP-10`.

**What trips a violation.** Trackers firing before consent; "analytics is
essential"; a cookie wall; no reject button or a buried one; pre-ticked toggles; a
single bundled "Accept"; no way to withdraw; no cookie policy; marketing email with
no consent/soft opt-in or no unsubscribe.

**Enforcement.** National data-protection / ePrivacy authorities; cookie breaches
are routinely fined under national law, often alongside the GDPR.

---

## Watch item — the "Digital Omnibus" (proposed, not law)

The Commission's **Digital Omnibus** proposal (19 Nov 2025) would move cookie-
consent rules into the GDPR and add new exemptions. As of **December 2026 the
Council has agreed its negotiating position but Parliament has not, and it is not
adopted / not in the Official Journal** (status per web search of Council/Parliament
and legal trackers, Dec 2026) — the Art 5(3) regime above remains current law.

---

## Sources

- ePrivacy Directive 2002/58/EC (consolidated, incl. 2009/136/EC amendments): https://eur-lex.europa.eu/eli/dir/2002/58/oj
- CJEU C-673/17 *Planet49*: https://curia.europa.eu/juris/liste.jsf?num=C-673/17
- EDPB Guidelines 05/2020 on consent: https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-052020-consent-under-regulation-2016679_en
- EDPB Guidelines 03/2022 on deceptive design patterns: https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-032022-deceptive-design-patterns-social-media_en

---

## Check index

| ID | Title | Basis | Live from | Type |
|----|-------|-------|-----------|------|
| EP-01 | Prior consent before non-essential cookies | Art 5(3) / Planet49 | live | hard |
| EP-02 | Strictly-necessary exemption scoped right | Art 5(3) | live | hard |
| EP-03 | No cookie wall | EDPB 05/2020 | live | indicator |
| EP-04 | Reject as easy as accept | Art 5(3) + GDPR 7 | live | hard |
| EP-05 | No pre-ticked boxes | Planet49 | live | hard |
| EP-06 | Granular per-purpose consent | GDPR Art 7 | live | indicator |
| EP-07 | Withdraw consent easily | GDPR Art 7(3) | live | hard |
| EP-08 | Clear cookie information | Art 5(3) | live | hard |
| EP-09 | Email marketing consent / soft opt-in | Art 13 | live | indicator |
| EP-10 | Consent logged and renewed | GDPR Art 7(1) | live | indicator |

The *Planet49* holding (C-673/17) and the Art 5(3)/Art 13 article numbers are **from
recall, not re-read against the primary text/judgment this session** — confirm on
EUR-Lex / CURIA; each check's `verification` field marks this. Only the Digital
Omnibus status was verified by web search on 2026-12-01.

---

Not legal advice — verify with counsel.
