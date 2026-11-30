# Accessibility (Digital) — India Compliance

Scope: accessibility of websites and mobile apps for persons with disabilities.
Checks in this domain carry the **AX-** prefix (see `checks/accessibility.yaml`).

## Legal spine

- **Rights of Persons with Disabilities Act, 2016 (RPwD Act)** — s.40 directs the
  Central Government to prescribe accessibility standards for information and
  communication technology (ICT); s.42 covers access to information in accessible
  formats; s.46 sets timelines for making service providers' ICT accessible.
- **RPwD Rules, 2017, rule 15** — notifies the standards to be followed. These
  include **IS 17802 Part 1:2021 and Part 2:2022** (the Bureau of Indian Standards
  standard for accessibility of ICT products and services) and the harmonised
  universal-accessibility guidelines.
- **GIGW 3.0 (Guidelines for Indian Government Websites)** — the practical
  conformance framework for government websites and apps; it conforms to
  **WCAG 2.1 Level AA** and now covers mobile apps, not just websites.
- **WCAG 2.1 Level AA** — the international Web Content Accessibility Guidelines.
  This is the practical pass/fail yardstick the AX- checks use (alt text, colour
  contrast, keyboard operability, labels/name-role-value, captions, reflow).

## Enforceability — read this before marking anything "hard"

The legal force of accessibility standards differs by actor:

- **Government / public bodies** — the strongest case: GIGW 3.0 is the mandated
  framework for government websites and apps, and RPwD s.46 sets timelines for
  making existing services accessible. For these the technical checks are, in
  practice, expected.
- **Private sector** — the position is **unsettled**. In *Rajive Raturi v. Union
  of India* (Supreme Court, 8 Nov 2024) the Court directed the Centre to carve
  **non-negotiable, mandatory s.40 rules** out of the softer rule-15 guidelines,
  within three months. In the e-KYC accessibility matter (*Pragya Prasun / Amar
  Jain*, 30 Apr 2025) the Court pushed for websites and apps to comply with
  prescribed accessibility standards. The **Draft RPwD (Amendment) Rules, 2026**
  (draft notification **S.O. 3962(E)** dated 16 Jul 2026, gazetted 20 Jul 2026)
  would make **IS 17802 Parts 1 & 2 mandatory for every establishment**, private
  included, on a turnover-based timeline (≥₹500 cr: one year from publication;
  smaller: 18 months; full s.46 compliance in two years), with penalties under
  s.89 — but, as of **2026-12-01**, those rules are at **draft stage and not yet
  notified**.

**Contrary authority (state this to counsel).** There is a respectable view that
the Act **already** binds private actors without waiting for new rules: the
*Pragya Prasun / Amar Jain* directions treat accessible ICT services as mandatory,
and the Chief Commissioner for Persons with Disabilities (CCPD) has issued
accessibility directions to private platforms (e.g. travel, ride-hailing and
payments apps). We nevertheless type these checks **`indicator`** because the
Centre's own response — framing fresh, non-negotiable s.40 rules, still in draft —
shows the enforceable private-sector **conformance regime** is not yet operational.
This is a judgement call for counsel, not a settled rule.

Because of this, every AX- check is typed **`indicator`** (flag for counsel), not
`hard`. That reflects the current state of the law for private operators. When the
mandatory s.40 rules / 2026 Amendment Rules are notified, the technical checks
(AX-01 to AX-06) should be re-reviewed and may be upgraded to `hard`.

## The checks

| ID | Focus | WCAG anchor | Type |
|----|-------|-------------|------|
| AX-01 | Text alternatives (alt text) | 1.1.1 | indicator |
| AX-02 | Colour contrast | 1.4.3 / 1.4.11 | indicator |
| AX-03 | Keyboard operability & focus | 2.1.1, 2.4.7 | indicator |
| AX-04 | Form labels & name/role/value | 3.3.2, 4.1.2 | indicator |
| AX-05 | Captions & transcripts | 1.2.1, 1.2.2, 1.2.5 | indicator |
| AX-06 | Mobile screen-reader & gestures | 4.1.2, 1.3.4, 1.4.10, 2.5.1 | indicator |
| AX-07 | Accessibility statement & grievance contact | GIGW 3.0 | indicator |
| AX-08 | Overall conformance (private-sector posture) | IS 17802 / WCAG 2.1 AA | indicator |

Note on WCAG levels: AX-06 cites **2.5.1 Pointer Gestures, 1.3.4 Orientation,
1.4.10 Reflow, 4.1.2 Name/Role/Value** — all Level AA. Minimum **touch-target
size (2.5.5) is Level AAA**, so it is not required for AA conformance and is not
treated as a failure here.

## How to run

Combine an automated scan (axe-core / Lighthouse) with manual testing — keyboard-
only navigation, and a screen-reader pass (NVDA/JAWS on desktop, TalkBack on
Android, VoiceOver on iOS). Automated tools only surface a subset of issues;
keyboard and screen-reader testing are needed to catch the rest.

## Sources

- RPwD Act 2016 & Rules 2017 (rule 15 / IS 17802): https://depwd.gov.in/
- GIGW 3.0: https://guidelines.india.gov.in/
- WCAG 2.1: https://www.w3.org/WAI/WCAG21/quickref/
- Rajive Raturi (SC, 8 Nov 2024), summary: https://www.scconline.com/blog/post/2024/11/12/union-mandate-rules-under-rpwd-act-ensure-accessibility-of-public-places-supreme-court/
- Draft RPwD (Amendment) Rules, 2026: https://www.indialaw.in/blog/regulatory/rpwd-amendment-rules-2026/

Not legal advice — verify with counsel.
