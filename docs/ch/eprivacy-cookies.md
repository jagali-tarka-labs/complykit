# ePrivacy & cookies — Switzerland (CH) compliance guide

This domain covers cookies, tracking and electronic marketing in Switzerland. The
headline for anyone arriving from the EU: **Switzerland has no EU-style prior-consent
cookie mandate.** The duties come from two places:

- **revFADP (DSG, SR 235.1)** — tracking/profiling must be **transparent** (the
  information duty, Arts 19–21), and **high-risk profiling** may need consent.
- **Telecommunications Act (FMG / LTC, SR 784.10), Art 45c** — storing or reading
  data on a user's device is allowed provided users are **informed** and told they
  **may refuse** (a transparency / **opt-out** model, not the EU's Art 5(3) prior
  opt-in).

The one place Switzerland **does** require prior consent is **electronic marketing**:
the **Unfair Competition Act (UWG, SR 241) Art 3(1)(o)** demands **explicit prior
consent (opt-in)** for automated mass advertising.

Checks for this domain live in `checks/ch/eprivacy-cookies.yaml` (IDs `EP-01`–`EP-08`).

---

## Cookies: transparency and opt-out, not a consent wall

Unlike the EU (where [`checks/eu/eprivacy-cookies.yaml`] requires prior opt-in,
reject-as-easy-as-accept and no pre-ticked boxes), Swiss law does **not** require you
to block ordinary analytics behind a consent banner. What it requires:

- **An accurate cookie/tracking notice exists and users can refuse.** → `EP-01`.
- **The notice is specific** — categories, purposes, third-party recipients, and how
  to refuse/disable (including browser settings). A bare "we use cookies" is not
  enough. → `EP-04`.
- **High-risk profiling has a basis.** Extensive cross-site or sensitive-data
  profiling is "high-risk profiling" under the revFADP and typically needs **express
  consent**; ordinary first-party analytics usually does not. → `EP-03`.
- **Vendors are covered.** Analytics/ad vendors need processor terms, and exports
  abroad need a transfer mechanism (adequacy / SCCs) disclosed in the notice. →
  `EP-08`.

> **If you also target the EU**, the GDPR + ePrivacy prior-consent regime applies to
> that traffic by territorial scope (GDPR Art 3(2)), and you then need a real
> EU-standard consent banner for EU users. → `EP-02`.

---

## Electronic marketing: opt-in is mandatory (UWG Art 3(1)(o))

This is the sharp contrast with the cookie rules. **Automated mass advertising by
email, SMS, fax or automated call is lawful only with the recipient's explicit prior
consent.** Each message must **identify the sender** and carry an **easy, free
opt-out**. A narrow **existing-customer exception** applies (own similar
goods/services to a customer whose address was obtained in a sale, with an easy
refusal at collection and in each message).

- **Prior opt-in, with the existing-customer exception.** → `EP-05`.
- **Withdrawable** — a working unsubscribe in every message. → `EP-06`.
- **No disguised/forged sender** or subject line engineered to hide the advertising.
  → `EP-07`.

**What trips a violation.** No cookie notice at all, or a bare one with no purposes,
third parties or refusal path; high-risk profiling with no consent; marketing email
to people who never opted in and are not existing customers; a marketing message with
no unsubscribe or a hidden sender.

**Enforcement.** The FDPIC supervises the data-protection side; the UWG marketing
rule is enforced by affected parties and consumer bodies through civil action, with
intentional breaches also criminal under the UWG (prosecuted on complaint). The
telecoms regulator **OFCOM/BAKOM** addresses spam.

---

## Sources

- revFADP / DSG (SR 235.1), Fedlex: https://www.fedlex.admin.ch/eli/cc/2022/491/en
- UWG / LCD (SR 241), Fedlex: https://www.fedlex.admin.ch/eli/cc/1988/223_223_223/en
- OFCOM/BAKOM — when is mass sending allowed: https://www.bakom.admin.ch/en/when-is-mass-sending-allowed
- OFCOM/BAKOM — legal texts (spam): https://www.bakom.admin.ch/en/legal-texts
- FDPIC / EDÖB: https://www.edoeb.admin.ch/en

---

## Check index

| ID | Title | Basis | Live from | Type |
|----|-------|-------|-----------|------|
| EP-01 | Transparent cookie disclosure (no prior-consent mandate) | FMG Art 45c + revFADP | live | hard |
| EP-02 | EU prior-consent regime applies if EU-facing | GDPR Art 3(2) / ePrivacy | live | indicator |
| EP-03 | High-risk profiling has a lawful basis | revFADP Art 5/6 | live | indicator |
| EP-04 | Cookie notice lists purposes, third parties, refusal | revFADP + FMG | live | hard |
| EP-05 | Marketing email/SMS uses prior opt-in | UWG Art 3(1)(o) | live | hard |
| EP-06 | Marketing/profiling consent is withdrawable | UWG 3(1)(o) + revFADP | live | hard |
| EP-07 | No disguised sender in marketing | UWG Art 3(1)(o) | live | indicator |
| EP-08 | Vendors covered by processor terms / transfers | revFADP Arts 9/16-17 | live | indicator |

**Verification.** The **UWG Art 3(1)(o)** marketing opt-in (with sender ID and easy
opt-out) and the **no-prior-consent cookie** position were **verified 2026-12-01**
against bakom.admin.ch and the FDPIC / legal commentary (web search). The
**Telecommunications Act Art 45c** number and several **revFADP article numbers** are
**from recall and flagged "confirm on fedlex"** in each check's `verification` field.

---

Not legal advice — verify with counsel.
