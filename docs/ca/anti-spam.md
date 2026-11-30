# Anti-Spam — Canada compliance guide (CASL)

This domain covers **Canada's Anti-Spam Legislation (CASL)**, which governs
commercial electronic messages (CEMs), the installation of software, and false or
misleading electronic representations. CASL is among the strictest anti-spam
regimes in the world because it is **consent-first**: you generally need consent
*before* you message, and **the sender bears the burden of proving it**.

Checks for this domain live in `checks/ca/anti-spam.yaml` (IDs `CASL-01`–`CASL-08`).

---

## Timeline and who enforces it

- **2014-07-01** — the **CEM provisions** came into force (consent, identification,
  unsubscribe).
- **2015-01-15** — the **software-installation** provisions came into force.
- **2017-06-02** — the **private right of action (PRA)** — which would have let
  individuals sue — was **suspended indefinitely** by Order in Council, days before
  it was due to start (2017-07-01). It **has not been brought into force since**, so
  enforcement today is regulatory, not private.

CASL is enforced primarily by the **CRTC**, with the **Competition Bureau** (false
or misleading messages) and the **OPC** (address harvesting). Penalties are
**administrative monetary penalties (AMPs)** of up to **CAD 10 million per
violation** for an organisation and **CAD 1 million** for an individual, and
officers/directors can be personally liable. → `CASL-08`.

---

## What CASL requires

A **commercial electronic message** is any electronic message (email, SMS, some
social messaging) whose purpose, or one of whose purposes, is to encourage
participation in a commercial activity. To send one lawfully:

1. **Consent.** Express consent, or a recognised basis of **implied consent**. →
   `CASL-01`.
   - Implied consent is narrow: an **existing business relationship** supports CEMs
     for up to **24 months** after a purchase; an **inquiry** for up to **6 months**;
     a **conspicuously published** business address supports relevant messages. →
     `CASL-04`.
2. **Identification.** Clearly identify the sender (and anyone on whose behalf the
   message is sent) with a mailing address and a working contact method valid for
   **at least 60 days**. → `CASL-02`.
3. **Unsubscribe.** A readily usable, no-cost unsubscribe mechanism, given effect
   **within 10 business days**, valid for **at least 60 days**. → `CASL-03`.
4. **Truthful content.** No false or misleading **sender, subject-line** or
   **locator (URL)** information — also a Competition Act matter. → `CASL-05`.

## Installing software

Installing a computer program on someone's device in the course of commercial
activity needs **express consent**, with enhanced disclosure where the program
does things like collect personal data, change settings, or run covertly. This
reaches apps, installers and some SDKs/trackers. → `CASL-06`.

## Proving consent and the due-diligence defence

Because the onus is on the sender, keep **records of consent** — source, wording
and date — for every contact. → `CASL-07`. A **documented compliance program**
(policy, training, consent management, complaint handling) is the foundation of the
statutory **due-diligence defence** to AMPs. → `CASL-08`.

**Sources.**
- Government of Canada CASL hub (CRTC/Competition Bureau/OPC): https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en
- CASL text: https://laws-lois.justice.gc.ca/eng/acts/E-1.6/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| CASL-01 | Consent before sending a CEM | CASL | live | hard |
| CASL-02 | Sender identification + contact | CASL | live | hard |
| CASL-03 | Working unsubscribe (10 business days) | CASL | live | hard |
| CASL-04 | Implied-consent limits respected | CASL | live | indicator |
| CASL-05 | No false/misleading sender or subject | CASL + Competition Act | live | hard |
| CASL-06 | Express consent to install software | CASL | live | indicator |
| CASL-07 | Records of consent kept | CASL | live | indicator |
| CASL-08 | AMP exposure / compliance program | CASL | live | indicator |

---

Not legal advice — verify with counsel.
