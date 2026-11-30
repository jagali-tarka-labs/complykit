# Accessibility — Canada compliance guide

This domain covers the duty to make a Canada-facing website or app usable by people
with disabilities. There is **no single national web-accessibility statute**;
instead there are **federal, provincial and human-rights** layers, and which one
binds a given business depends on **what it does** and **where** and **how many
people it employs**.

Checks live in `checks/ca/accessibility.yaml` (IDs `AX-01`–`AX-08`).

---

## Layer 1 — Ontario's AODA (the one with a concrete web standard)

Ontario's **Accessibility for Ontarians with Disabilities Act (AODA)** and its
**Integrated Accessibility Standards Regulation (IASR, O. Reg. 191/11)** set the
clearest numeric obligation in Canada:

- **Who is covered for web content:** **designated public-sector organisations of
  any size**, and **private/non-profit organisations with 50 or more employees**.
  Organisations with **fewer than 50 employees are exempt** from the WCAG web-content
  requirement.
- **The standard:** public websites and web content must conform to **WCAG 2.0
  Level AA** (excluding 1.2.4 live captions and 1.2.5 pre-recorded audio
  description). **Internal sites (intranets/extranets) are excluded.**
- **The deadline has passed:** full WCAG 2.0 AA compliance was required by
  **2021-01-01**, so this obligation is **live** today. → `AX-01`.

AODA also requires large organisations to **publish accessibility policies and a
multi-year plan** (→ `AX-02`), to run an **accessible feedback process and provide
alternate formats on request** (→ `AX-03`), and organisations with **20+
employees** to **file an accessibility compliance report** on the prescribed cycle
(→ `AX-04`). The required WCAG level is **2.0 AA — not 2.1 or 2.2** — though
building to 2.1/2.2 AA is good practice and future-proofs the work.

**Sources.**
- IASR (O. Reg. 191/11): https://www.ontario.ca/laws/regulation/110191
- Ontario accessibility laws: https://www.ontario.ca/page/accessibility-laws

---

## Layer 2 — the federal Accessible Canada Act (federally regulated sector only)

The **Accessible Canada Act (ACA, S.C. 2019, c. 10)** and the **Accessible Canada
Regulations (SOR/2021-241)** apply only to **federally regulated entities** — banks,
telecoms, interprovincial transport, broadcasters, the federal public service, and
similar. Covered entities must **publish an accessibility plan, run a feedback
process, and publish progress reports**, in consultation with persons with
disabilities, and should align digital content with recognised standards (WCAG).
Standards are being developed by **Accessibility Standards Canada**. If a business
is **not** federally regulated, `AX-05` is **N/A**. → `AX-05`.

**Sources.**
- ACA text: https://laws-lois.justice.gc.ca/eng/acts/A-0.6/
- Accessibility Standards Canada: https://accessible.canada.ca/

---

## Layer 3 — human-rights duty to accommodate (everywhere)

Even where no accessibility statute sets a numeric standard, **human-rights law**
— the federal **Canadian Human Rights Act** and provincial human-rights codes —
requires removing barriers and **accommodating persons with disabilities to the
point of undue hardship**. An inaccessible site that denies a service can be a
human-rights violation on its own. → `AX-06`.

Several provinces now have their **own accessibility statutes** (e.g. the Accessible
British Columbia Act, Accessibility for Manitobans Act, Nova Scotia Accessibility
Act) with standards phasing in — track the ones that apply to your operations. →
`AX-07`. Where no threshold currently catches you, **WCAG 2.1 AA is the accepted
baseline** that reduces exposure and anticipates expanding standards. → `AX-08`.

**Sources.**
- Canadian Human Rights Act: https://laws-lois.justice.gc.ca/eng/acts/h-6/
- WCAG (W3C): https://www.w3.org/WAI/standards-guidelines/wcag/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| AX-01 | Public web content meets WCAG 2.0 AA | AODA / IASR | live | hard |
| AX-02 | Accessibility policy + multi-year plan | AODA / IASR | live | indicator |
| AX-03 | Accessible feedback + alternate formats | AODA / IASR | live | indicator |
| AX-04 | Accessibility compliance report filed | AODA | live | indicator |
| AX-05 | ACA plan/feedback/progress (federal sector) | Accessible Canada Act | live | indicator |
| AX-06 | Barrier removal / duty to accommodate | Human-rights law | live | indicator |
| AX-07 | Other provincial accessibility laws | Provincial statutes | live | indicator |
| AX-08 | WCAG AA baseline where no threshold | WCAG (de facto) | live | indicator |

---

Not legal advice — verify with counsel.
