# Consumer & E-commerce — Mexico (MX) compliance guide

This domain covers the consumer-protection rules a Mexican online storefront,
marketplace or app must meet. The governing law is the **Ley Federal de Protección
al Consumidor (LFPC)**, enforced by **PROFECO** (Procuraduría Federal del
Consumidor).

Checks for this domain live in `checks/mx/consumer-ecommerce.yaml` (IDs
`CP-01`–`CP-10`).

---

## Correction to a common assumption: NOM-247 is not an e-commerce rule

A widespread mistake — repeated in this project's brief — is to treat
**NOM-247-SE-2021** as the online-commerce standard. It is **not**.
**NOM-247-SE-2021** governs the **commercial information and advertising of
residential real estate** and the minimum contents of those contracts (published
in the DOF on 22 March 2022). These checks therefore **do not** rely on NOM-247.

The instruments that actually apply to e-commerce are:

- **LFPC art. 76 Bis** (and **art. 76 Bis 1**) — the mandatory chapter on
  transactions through electronic, optical or other technological means.
- **NMX-COE-001-SCFI-2018** — the Mexican *standard* on e-commerce, referenced by
  art. 76 Bis 1, **voluntary** to adopt.
- **Código de Ética en materia de Comercio Electrónico** and PROFECO's **Distintivo
  Digital** — both **voluntary** self-regulatory instruments; binding only once
  adopted.

The voluntary instruments appear as `indicator` checks (`CP-10`); the mandatory
LFPC rules are `hard` checks.

---

## What LFPC art. 76 Bis requires of an online supplier

- **Supplier identity and contact (art. 76 Bis, fr. III).** Before closing, give
  the trading entity's physical address (*domicilio*), phone and means for the
  consumer to make claims. → `CP-01`.
- **Full price and terms before commitment (art. 76 Bis, fr. V).** The consumer
  may know all terms, conditions, costs, additional charges and payment methods —
  so show the all-in price before they confirm. → `CP-02`, `CP-03`.
- **Confidentiality and security (art. 76 Bis, fr. I–II).** Keep consumer data
  confidential and do not share it with other suppliers without express
  authorisation (fr. I), and apply technical security elements to it (fr. II). →
  `CP-06`.

The article's fraction map was confirmed against the `sdv.com.mx` article-by-
article compendium of the statute: **fr. I** confidentiality, **fr. II** security,
**fr. III** supplier address/contact, **fr. V** right to know all costs and terms,
**fr. VI** respecting the consumer's choice not to receive commercial notices,
**fr. VII** clear information (with special care for vulnerable groups), and the new
**fr. VIII–IX** below.

## The December 2025 subscription reform

A decree published in the **DOF on 12 December 2025** added **fractions VIII and
IX** to art. 76 Bis (entry into force reported as the day after publication,
~13 December 2025; the exact transitory is **unverified**):

- **Fr. VIII — recurring charges.** Automatic recurring charges must be disclosed
  clearly (frequency, amount, date) with the consumer's **express, informed**
  authorisation; auto-renewing contracts need **at least five calendar days'**
  advance notice and penalty-free cancellation. → `CP-04`.
- **Fr. IX — immediate cancellation.** Suppliers must offer mechanisms to cancel
  services, subscriptions or memberships **immediately** (*de manera inmediata*). →
  `CP-05`.

These are the clearest new obligations for Mexican SaaS and subscription
businesses — treat a hard-to-cancel subscription or a buried auto-renewal as a
live violation.

## General LFPC duties that reach e-commerce

- **Adhesion contracts (arts. 85–90).** Terms must be in clear Spanish, free of
  abusive clauses (void under art. 90), and registered with PROFECO where the
  contract type requires it. → `CP-07`.
- **Honour advertised terms; truthful information (arts. 7 and 32).** Charge the
  advertised price and honour promotions; do not mislead. → `CP-08`.
- **Warranties, returns and cancellation (arts. 92–93; art. 56).** Disclose
  warranty, return and cancellation rights; statutory remedies cannot be excluded.
  → `CP-09`.

---

## How to use these checks

1. Run `CP-01`–`CP-03` and `CP-06` against a real checkout — identity, all-in
   price, confirmation, data security.
2. For any subscription product, `CP-04` and `CP-05` are the 2025 priority.
3. Treat the voluntary-standard check (`CP-10`) as a trust-mark integrity check: a
   displayed **Distintivo Digital** must be backed by the real practices.
4. Confirm the December 2025 reform's exact commencement against the DOF decree
   (codigo 5775999).

Not legal advice — verify with counsel.
