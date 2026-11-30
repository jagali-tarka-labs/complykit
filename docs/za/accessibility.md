# Accessibility — South Africa compliance guide

This domain covers whether a South Africa-facing website or app is usable by people
with disabilities.

**There is no South African statute that mandates WCAG for private-sector
websites.** The legal duty flows instead from **anti-discrimination law**, and
**WCAG is used as the practical engineering standard** to meet that duty. For this
reason, the WCAG-based checks here are marked **`indicator`** — flags for counsel
and UX rather than clear statutory violations — while the underlying
non-discrimination duty is the hard backstop.

- **Promotion of Equality and Prevention of Unfair Discrimination Act 4 of 2000
  (PEPUDA / the Equality Act).** Prohibits **unfair discrimination on the ground of
  disability** and requires **reasonable accommodation**. A digital service that is
  effectively unusable by disabled people, with no accessible alternative, risks
  being unfair discrimination, enforceable in the **Equality Courts**.
- **UN Convention on the Rights of Persons with Disabilities (CRPD).** South Africa
  ratified the CRPD, whose **Article 9** commits the state to promoting access to
  ICT; this informs best practice but is not a direct private-web obligation.
- **WCAG 2.1 / 2.2 Level AA** — the W3C standard used worldwide as the benchmark for
  "accessible", and the practical target for these checks.

Checks for this domain live in `checks/za/accessibility.yaml` (IDs `AX-01`–`AX-08`).

---

## The duty and the standard

- **Non-discrimination + reasonable accommodation (AX-01).** The legal anchor:
  disabled users must be able to complete core journeys, or be offered a genuine
  accessible alternative. *PEPUDA s.9.*
- **POUR via WCAG AA (AX-02–AX-05).** The four WCAG principles applied as the
  practical standard:
  - **Perceivable (AX-02)** — alt text, captions/transcripts, AA contrast, resizable text.
  - **Operable (AX-03)** — keyboard access, visible focus, no traps, adjustable timeouts.
  - **Understandable (AX-04)** — labels, consistent navigation, clear error help.
  - **Robust (AX-05)** — valid markup, correct name/role/value, correct ARIA.
- **Accessibility statement + feedback (AX-06).** Publish a conformance statement
  and an accessible way to report barriers and request accommodation.
- **Accessible checkout/forms (AX-07).** The transaction journeys that most affect
  whether a disabled consumer can buy — keyboard/screen-reader operable, accessible
  CAPTCHA alternative, clear error recovery.
- **Mobile app accessibility (AX-08).** Support TalkBack/VoiceOver, dynamic type and
  adequate touch targets. *SKIP for web-only products.*

---

## How to treat results

Because none of the WCAG items is a stand-alone statutory violation for a private
website, treat `AX-02`–`AX-08` as **indicators**: evidence that, taken together,
shows whether the **PEPUDA non-discrimination duty (`AX-01`)** is met. A pattern of
WCAG failures that locks disabled users out of core journeys is the real risk — and
the practical fix is to meet **WCAG 2.2 AA**.

**Sources.**
- PEPUDA (Equality Act) full text: https://www.justice.gov.za/legislation/acts/2000-004.pdf
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- W3C accessibility statements guidance: https://www.w3.org/WAI/planning/statements/

---

## Check index

| ID | Title | Basis | Live from | Type |
|----|-------|-------|-----------|------|
| AX-01 | No disability discrimination; accommodation | PEPUDA s.9 | live | indicator |
| AX-02 | Perceivable (alt text, captions, contrast) | WCAG AA | live | indicator |
| AX-03 | Operable (keyboard, focus, navigation) | WCAG AA | live | indicator |
| AX-04 | Understandable (labels, errors) | WCAG AA | live | indicator |
| AX-05 | Robust (valid markup, ARIA) | WCAG AA | live | indicator |
| AX-06 | Accessibility statement + feedback | PEPUDA practice | live | indicator |
| AX-07 | Accessible checkout/forms | WCAG AA + PEPUDA | live | indicator |
| AX-08 | Mobile app accessibility | WCAG AA + PEPUDA | live | indicator |

---

Not legal advice — verify with counsel.
