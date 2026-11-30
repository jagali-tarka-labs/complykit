# Accessibility — AU compliance guide

This domain covers digital accessibility for Australian-facing websites and apps.
Unlike the EU or the US public sector, Australia has **no statute that mandates WCAG
for private websites**. Accessibility is instead a **non-discrimination / reasonable-
adjustment duty**, so every check here is an **indicator** — a flag for counsel, not
an automatic breach.

- **Law:** the **Disability Discrimination Act 1992 (Cth) (DDA)** makes it unlawful
  to discriminate on the ground of disability in the provision of goods, services and
  facilities (s. 24). A website or app is a "service".
- **Guidance:** the **Australian Human Rights Commission (AHRC)** — successor to
  HREOC — publishes the **World Wide Web Access: Disability Discrimination Act
  Advisory Notes**, which point to the W3C **WCAG** as the means of meeting the duty.
- **De-facto standard:** **WCAG 2.x Level AA** (WCAG 2.1 AA is the common private-
  sector benchmark; some government guidance now references WCAG 2.2). It is the
  practical yardstick for the DDA duty, not a statute in its own right for private
  websites. (Australian Government services are separately held to a WCAG target
  through government digital-accessibility policy — confirm the current version and
  which bodies it binds before relying on it.)

Checks live in `checks/au/accessibility.yaml` (IDs `AX-01`–`AX-08`).

---

## The duty, and its limit

The headline obligation is `AX-01`: a service must be accessible to people with
disability, and an inaccessible digital service can amount to unlawful discrimination
**unless** making it accessible would impose **unjustifiable hardship** (s. 11). That
defence is why these items are indicators: whether a specific barrier is unlawful
turns on facts (impact, cost, size of business) a reviewer cannot settle alone.

The remaining checks translate the duty into **concrete, testable WCAG 2.1 success
criteria** so a reviewer can actually run them on a real site:

- **AX-02 — text alternatives** (SC 1.1.1, A): alt text on informative images; names
  on icon buttons.
- **AX-03 — colour contrast** (SC 1.4.3 / 1.4.11, AA): text ≥ 4.5:1 (large 3:1), UI
  components ≥ 3:1.
- **AX-04 — keyboard operability** (SC 2.1.1 / 2.1.2 / 2.4.7): everything operable by
  keyboard, no traps, visible focus.
- **AX-05 — labels & errors** (SC 1.3.1 / 3.3.1 / 3.3.2): associated labels, text
  error messages.
- **AX-06 — name/role/value** (SC 4.1.2): custom widgets work with assistive
  technology.
- **AX-07 — captions & media alternatives** (SC 1.2.2 / 1.2.5): captions on speech
  video; transcripts/audio description.
- **AX-08 — accessibility statement & feedback channel**: good practice toward the
  DDA duty.

---

## How to run it

Test core journeys (browse → buy → account → support) three ways: with a **keyboard
only**, with a **screen reader**, and with a **contrast checker**. Then confirm there
is an accessibility statement naming a conformance target (WCAG 2.1 AA) and a channel
to report barriers. Record barriers as indicators for legal review against the DDA.

**Sources.**
- AHRC World Wide Web Access Advisory Notes: https://humanrights.gov.au/our-work/disability-rights/world-wide-web-access-disability-discrimination-act-advisory-notes
- DDA 1992 text: https://www.legislation.gov.au/C2004A04426/latest/text
- WCAG 2.1 (W3C): https://www.w3.org/WAI/WCAG21/Understanding/

Verification: DDA s. 24 (services) and the AHRC Advisory Notes' reference to WCAG are
verified (2026-12-01); the WCAG success-criterion numbers are from the published W3C
standard; the s. 11 unjustifiable-hardship section number is cited from recall.

---

## Check index

| ID | Title | Basis | From | Type |
|----|-------|-------|------|------|
| AX-01 | Accessible service (DDA duty) | DDA s.24 | live | indicator |
| AX-02 | Text alternatives | WCAG 1.1.1 | live | indicator |
| AX-03 | Colour contrast | WCAG 1.4.3/1.4.11 | live | indicator |
| AX-04 | Keyboard operability | WCAG 2.1.1/2.4.7 | live | indicator |
| AX-05 | Labels & error identification | WCAG 1.3.1/3.3.1/3.3.2 | live | indicator |
| AX-06 | Name, role, value | WCAG 4.1.2 | live | indicator |
| AX-07 | Captions & media alternatives | WCAG 1.2.2/1.2.5 | live | indicator |
| AX-08 | Accessibility statement & feedback | AHRC good practice | live | indicator |

---

Not legal advice — verify with counsel.
