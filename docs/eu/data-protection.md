# Data Protection & Privacy — EU compliance guide

This domain covers how an EU-facing website, app or platform must handle personal
data under the **General Data Protection Regulation — Regulation (EU) 2016/679
(GDPR)**. The GDPR is a **Regulation**: it is directly applicable in every Member
State and has applied since **25 May 2018**, so no national transposition is
needed and every duty here is **live today**.

Checks for this domain live in `checks/eu/data-protection.yaml` (IDs `DP-01`–`DP-12`).

> **Scope note.** The GDPR applies to controllers/processors established in the EU
> and, under the Art 3(2) "targeting" test, to those outside the EU who offer
> goods/services to, or monitor, people in the EU. A non-EU shop selling to the EU
> is in scope and may need an Art 27 EU representative.

---

## What the GDPR requires

- **Lawful basis (Art 6; Art 9 for special data).** Every purpose needs one of six
  bases — consent, contract, legal obligation, vital interests, public task,
  legitimate interests — fixed before processing. Special-category data (health,
  biometrics, etc.) needs an extra Art 9 condition. → `DP-01`.
- **Valid consent (Art 4(11), Art 7).** Where consent is used it must be freely
  given, specific, informed, unambiguous, unbundled, and as easy to withdraw as to
  give; pre-ticked boxes are invalid. → `DP-02`.
- **Transparency (Arts 12–14).** A privacy notice must state controller identity,
  purposes and lawful basis, recipients, transfers, retention, the rights, and the
  right to complain to a supervisory authority — Art 13 when data is collected from
  the person, Art 14 when it is not. → `DP-03`.
- **Data-subject rights (Arts 15–22).** Access, rectification, erasure,
  restriction, portability and objection, answered within one month. → `DP-04`.
- **Children (Art 8).** For consent-based online services the age is **16 by
  default, which a Member State may lower to no less than 13** — so there is no
  single EU age. Below the threshold, verifiable parental consent is required.
  → `DP-05`.
- **Records of processing (Art 30).** Required, with a narrow carve-out for
  organisations under 250 employees that does not apply to risky, non-occasional, or
  special-category processing — i.e. most e-commerce. → `DP-06`.
- **DPO (Arts 37–39).** Mandatory only on the Art 37(1) triggers (public authority;
  large-scale regular/systematic monitoring; large-scale special-category data).
  → `DP-07`.
- **DPIA (Art 35) + prior consultation (Art 36).** For high-risk processing
  (large-scale profiling, tracking, biometrics). → `DP-08`.
- **Breach notification (Arts 33–34).** Notify the supervisory authority without
  undue delay and, where feasible, **within 72 hours**, unless unlikely to risk
  individuals; notify high-risk-affected individuals too. → `DP-09`.
- **International transfers (Ch V, Arts 44–49).** Only on adequacy, appropriate
  safeguards (2021 SCCs, BCRs) with a post-*Schrems II* transfer-impact assessment,
  or an Art 49 derogation. → `DP-10`.
- **Security (Art 32).** Measures appropriate to risk — encryption, access control,
  resilience, testing. → `DP-11`.
- **Processor contracts (Art 28).** Every processor and authorised sub-processor is
  engaged under a DPA with the Art 28(3) clauses. → `DP-12`.

**What trips a violation.** Processing with no lawful basis; bundled or pre-ticked
consent; a notice missing lawful basis/retention/transfers/complaint route; no
rights route; a single EU-wide child age; no breach plan with the 72-hour window;
unsafeguarded overseas transfers; third parties with no DPA.

**Enforcement.** National supervisory authorities (coordinated by the EDPB) and,
for cross-border cases, a lead authority via the one-stop-shop. Fines up to
**EUR 20 million or 4% of worldwide annual turnover**, whichever is higher (Art 83).

---

## Watch item — the "Digital Omnibus" (proposed, not law)

On **19 November 2025** the Commission proposed a *Digital Omnibus* package that
would amend the GDPR, ePrivacy and the AI Act (among other things), including moving
cookie-consent rules into the GDPR and possibly revisiting the breach-notification
threshold and timing. The package splits into two tracks: the **AI** part was
agreed/approved around **July 2026**, while the **GDPR/ePrivacy "Data Omnibus"** part
is separate — as of **December 2026 the Council has agreed its negotiating position
but Parliament has not, and it is NOT adopted / not in the Official Journal** (status
per web search of Council/Parliament and legal trackers, Dec 2026). These checks
encode current law; re-verify before relying on any Omnibus change.

---

## Sources

- GDPR — Regulation (EU) 2016/679 (EUR-Lex ELI): https://eur-lex.europa.eu/eli/reg/2016/679/oj
- European Commission data-protection hub: https://commission.europa.eu/law/law-topic/data-protection_en
- EDPB guidelines (consent 05/2020, transparency, DPO, DPIA, breach 01/2021): https://www.edpb.europa.eu/our-work-tools/general-guidance/guidelines-recommendations-best-practices_en
- Standard Contractual Clauses (Decision 2021/914): https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/standard-contractual-clauses-scc_en

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| DP-01 | Valid lawful basis per purpose | GDPR Art 6/9 | live | hard |
| DP-02 | Consent quality + withdrawal | GDPR Art 4(11)/7 | live | hard |
| DP-03 | Transparent privacy notice | GDPR Arts 12–14 | live | hard |
| DP-04 | Data-subject rights exercisable | GDPR Arts 15–22 | live | hard |
| DP-05 | Children's consent (age 13–16) | GDPR Art 8 | live | indicator |
| DP-06 | Records of processing | GDPR Art 30 | live | indicator |
| DP-07 | DPO where required | GDPR Arts 37–39 | live | indicator |
| DP-08 | DPIA for high-risk processing | GDPR Arts 35–36 | live | indicator |
| DP-09 | 72-hour breach notification | GDPR Arts 33–34 | live | indicator |
| DP-10 | International transfers / SCCs | GDPR Ch V | live | indicator |
| DP-11 | Security of processing | GDPR Art 32 | live | indicator |
| DP-12 | Processor contracts | GDPR Art 28 | live | indicator |

Article numbers follow the GDPR's standard structure and are **from recall, not
re-checked against the primary text this session** — confirm on EUR-Lex. The GDPR's
live date (25 May 2018), the 72-hour window and the Art 8 age-13–16 mechanism are
well-established but were likewise not re-fetched here; each check's `verification`
field marks it accordingly. Only the Digital Omnibus status was verified by web
search on 2026-12-01.

---

Not legal advice — verify with counsel.
