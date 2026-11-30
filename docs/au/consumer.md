# Consumer & E-Commerce — AU compliance guide

This domain covers the **Australian Consumer Law (ACL)** — Schedule 2 to the
**Competition and Consumer Act 2010 (Cth)** — which governs how an online business
sells to Australian consumers. It is enforced by the **ACCC** and the state/territory
fair-trading offices (and, for financial products/services, by **ASIC** under mirror
provisions in the ASIC Act).

Checks for this domain live in `checks/au/consumer.yaml` (IDs `CP-01`–`CP-10`).

---

## The core prohibitions (LIVE)

- **Misleading or deceptive conduct (s. 18).** The foundational, strict-liability
  norm: judged by the overall impression on the audience, covering claims,
  omissions and presentation. → `CP-01`.
- **False or misleading representations (s. 29).** Specific false claims about
  quality, newness, endorsement, price, testimonials, or warranty/guarantee rights.
  → `CP-02`.
- **Consumer guarantees (ss. 51–59).** Automatic, **non-excludable** guarantees —
  acceptable quality, fitness for purpose, matching description, due care and skill.
  Section 64 voids any attempt to contract out; for a **major failure** the consumer
  chooses refund or replacement. "No refunds" signage is unlawful. → `CP-03`, `CP-08`.
- **Single-price display (s. 48).** Advertise/display a prominent **all-inclusive**
  single price (including GST and unavoidable fees); no late-checkout "drip" fees
  shown more prominently than the total. → `CP-04`.
- **Unconscionable conduct (ss. 20–22).** No exploitation of vulnerability, undue
  pressure, or hidden onerous terms. → `CP-05`.
- **Bait advertising / accepting payment (ss. 35–36).** Advertise only reasonably
  available stock; take payment only with reasonable grounds to supply. → `CP-07`.
- **Country of origin & mandatory standards.** Accurate origin claims; regulated
  goods must meet mandatory safety/information standards. → `CP-09`.

---

## Two dated items — get the timeline right

- **Unfair contract terms (UCT), civil penalties from 9 Nov 2023.** A term in a
  **standard-form** consumer or small-business contract is void if unfair (ss.
  23–28). Since **9 November 2023**, proposing, applying or **relying on** an unfair
  term also attracts **civil penalties** (up to the greater of A$50m / 3× benefit /
  30% of turnover for companies). Penalties bite on contracts entered, renewed or
  varied from that date. Because "unfair" is a court judgement, `CP-06` is an
  **indicator**. Verified against ACCC (2026-12-01). → `CP-06`.

- **Unfair Trading Practices Act 2026 — commences 1 July 2027.** A new reform,
  **enacted in 2026**, introduces a general prohibition on unfair trading practices
  plus specific rules on **dark patterns, drip pricing, "confirm-shaming" and
  subscription traps** (easy cancellation, renewal notices). Treat `CP-10` as a
  **readiness indicator** until 1 Jul 2027. The exact Act citation and section
  numbers are not yet verified against the final text. → `CP-10`.

---

## How to run it

Walk the full purchase journey as a consumer: landing page → product → cart →
checkout → confirmation → returns. Watch for buried qualifications, late-added
fees, "no refund" terms, fake urgency, and warranty language that undersells the
statutory consumer guarantees.

**Sources.**
- ACCC false/misleading claims: https://www.accc.gov.au/business/advertising-and-promotions/false-or-misleading-claims
- ACCC consumer guarantees: https://www.accc.gov.au/consumers/buying-products-and-services/consumer-rights-and-guarantees
- ACCC displaying prices: https://www.accc.gov.au/business/pricing/displaying-prices
- ACCC unfair contract terms: https://www.accc.gov.au/business/business-rights-and-protections/unfair-contract-terms
- ACL text: https://www.legislation.gov.au/C2004A00109/latest/text

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| CP-01 | No misleading/deceptive conduct | ACL s.18 | live | hard |
| CP-02 | No false/misleading representations | ACL s.29 | live | hard |
| CP-03 | Consumer guarantees not excluded | ACL ss.51–59, 64 | live | hard |
| CP-04 | Single all-inclusive price | ACL s.48 | live | hard |
| CP-05 | No unconscionable conduct | ACL ss.20–22 | live | indicator |
| CP-06 | No unfair contract terms (penalties) | ACL ss.23–28 | 2023-11-09 | indicator |
| CP-07 | No bait advertising | ACL ss.35–36 | live | hard |
| CP-08 | Honest repair/refund/warranty | ACL s.259 | live | hard |
| CP-09 | Origin & mandatory-standard claims | ACL Pt 5-4 | live | indicator |
| CP-10 | Unfair Trading Practices Act readiness | UTP Act 2026 | 2027-07-01 | indicator |

---

Not legal advice — verify with counsel.
