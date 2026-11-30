# Data protection — Switzerland (CH) compliance guide

This domain covers the duties a Swiss-facing website or app owes under the **revised
Federal Act on Data Protection** (revFADP / nFADP; German **DSG, SR 235.1**) and its
**Data Protection Ordinance** (DPO / DSV, **SR 235.11**). Both have been **in force
since 1 September 2023**. The supervisory authority is the **Federal Data Protection
and Information Commissioner (FDPIC / EDÖB)**.

Checks for this domain live in `checks/ch/data-protection.yaml` (IDs `DP-01`–`DP-10`).

---

## Switzerland is GDPR-flavoured, not GDPR

The revFADP borrows GDPR vocabulary, but three differences change how you comply:

- **No general "legal basis / consent" gate.** For a private controller, processing
  is lawful unless it breaches the data-protection principles or is an unjustified
  breach of personality. You do **not** need a GDPR-style lawful basis for every
  processing. Consent is reserved for specific cases (sensitive-data disclosure to
  third parties, high-risk profiling). Transparency, however, is always required. →
  `DP-02`.
- **Breach notice is "as soon as possible", not 72 hours.** The FDPIC must be
  notified **as soon as possible** where the breach is likely to cause a **high
  risk** to the data subjects' personality or fundamental rights — a **higher
  threshold** than the GDPR's "risk", with **no fixed clock**. → `DP-06`.
- **Criminal fines fall on individuals.** Up to **CHF 250,000** on the **responsible
  person** for intentional breaches; the company is only directly fined up to **CHF
  50,000** and only where identifying the individual would be disproportionate.
  Cantonal authorities prosecute, mostly on complaint. → `DP-10`.

---

## What the law requires

- **Proactive information duty (Arts 19–21).** Inform the data subject at collection
  of the controller's identity/contact, the purposes, recipient categories and any
  export abroad — usually via a privacy policy. → `DP-01`.
- **Principles, not a consent gate (Art 6 / Art 31).** Lawfulness, good faith,
  proportionality, purpose limitation, accuracy, security. → `DP-02`.
- **Right of access (Art 25).** Free, within 30 days; covers the data, purposes,
  retention, origin and recipients. → `DP-03`.
- **Records of processing (Art 12).** Required, with a carve-out for undertakings of
  **fewer than 250 employees** whose processing is **low-risk** — the exemption
  falls away for high-risk/sensitive processing (see the DPO). → `DP-04`.
- **DPIA (Art 22) + prior consultation (Art 23).** For high-risk processing;
  consult the FDPIC if residual high risk remains. → `DP-05`.
- **Breach notification (Art 24).** FDPIC "as soon as possible", high-risk
  threshold; data subjects told where needed. → `DP-06`.
- **Cross-border transfers (Arts 16–17).** Only to an adequate country (the
  **Federal Council's list in Annex 1 to the DPO**), or under SCCs/BCRs, or an Art 17
  exception. The **US is adequate only for Swiss-US Data Privacy Framework-certified
  recipients** (in force **15 September 2024**). → `DP-07`.
- **Swiss representative (Art 14).** A **foreign private controller** must appoint
  one when it processes data of people in Switzerland and the processing is
  **large-scale, regular and high-risk**; publish the representative's name and
  address. → `DP-08`.
- **Privacy by design and by default (Art 7).** → `DP-09`.
- **Individual criminal liability (Arts 60–63).** → `DP-10`.

**What trips a violation.** No/outdated privacy notice; no access channel or one that
charges or drags past 30 days; assuming the small-business records exemption while
running high-risk processing; a breach process built on the GDPR 72-hour clock; an
undocumented export to a non-adequate country or an uncertified US recipient; a
foreign operator that meets the Art 14 conditions but names no Swiss representative.

**Enforcement.** The FDPIC can investigate and issue orders; criminal fines are
imposed by cantonal authorities on individuals, mostly on complaint.

---

## Interplay with the EU GDPR

A Swiss business that **also offers goods/services to, or monitors, people in the
EU** is caught by the **EU GDPR in parallel** (GDPR Art 3(2)) for that activity — it
must then meet the GDPR's lawful-basis, consent and breach-notification rules on top
of the revFADP. Many Swiss firms run a single GDPR-grade programme and layer the
Swiss specifics (Art 14 representative, FDPIC breach route, Annex 1 transfers) on
top. See `checks/eu/data-protection.yaml`.

---

## Sources

- revFADP / DSG (SR 235.1), Fedlex: https://www.fedlex.admin.ch/eli/cc/2022/491/en
- FDPIC / EDÖB: https://www.edoeb.admin.ch/en
- FDPIC — representatives under Art 14 FADP: https://www.edoeb.admin.ch/en/representatives-in-accordance-with-article-14-fadp
- FDPIC — cross-border transfers: https://www.edoeb.admin.ch/en/cross-border-transfer-of-personal-data
- Swiss-US DPF adequacy (Federal Council, 14 Aug 2024 / in force 15 Sep 2024): https://www.admin.ch/gov/en/start/documentation/media-releases.msg-id-102054.html
- New FADP (SME portal): https://www.kmu.admin.ch/kmu/en/home/fakten-und-trends/digitalisierung/datenschutz/neues-datenschutzgesetz-revdsg.html

---

## Check index

| ID | Title | Basis | Live from | Type |
|----|-------|-------|-----------|------|
| DP-01 | Privacy policy meets the information duty | revFADP Arts 19-21 | live | hard |
| DP-02 | Principles, not a general consent gate | revFADP Art 6/31 | live | indicator |
| DP-03 | Right of access (free, 30 days) | revFADP Art 25 | live | hard |
| DP-04 | Records of processing / SME carve-out | revFADP Art 12 + DPO | live | indicator |
| DP-05 | DPIA for high-risk processing | revFADP Art 22/23 | live | indicator |
| DP-06 | Breach notice to FDPIC "as soon as possible" | revFADP Art 24 | live | hard |
| DP-07 | Cross-border transfers (Annex 1 / SCCs / DPF) | revFADP Arts 16-17 | live | hard |
| DP-08 | Swiss representative for foreign controllers | revFADP Art 14 | live | indicator |
| DP-09 | Privacy by design and by default | revFADP Art 7 | live | indicator |
| DP-10 | Individual criminal liability (CHF 250k) | revFADP Arts 60-63 | live | indicator |

**Verification.** The revFADP's **1 September 2023** in-force date, the **Art 24**
breach standard, the **Art 14** representative conditions, the **Annex 1 DPO /
Swiss-US DPF (15 Sep 2024)** transfer position, and the **individual CHF 250,000
criminal fines** were **verified 2026-12-01** against edoeb.admin.ch, admin.ch and
kmu.admin.ch (web search). Several **article numbers** (Arts 6, 7, 12, 19–25, 31) are
cited **from recall and are flagged "confirm on fedlex"** in each check's
`verification` field.

---

Not legal advice — verify with counsel.
