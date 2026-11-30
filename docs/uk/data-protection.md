# Data Protection & Privacy — UK compliance guide

This domain covers the law that governs how a UK-facing website, app or platform
collects and handles personal data. The core regime has been **live since 2018/
2021**, and was **amended in 2025–2026** by a major reform act, so a reviewer must
read both the baseline and the amendments:

- **Live baseline:** the **UK GDPR** (the retained EU GDPR as incorporated into UK
  law) plus the **Data Protection Act 2018 (DPA 2018)**, regulated by the ICO.
- **Reform:** the **Data (Use and Access) Act 2025 (DUAA)**, which received Royal
  Assent on **19 June 2025** and amends the UK GDPR, DPA 2018 and PECR in stages.

Checks for this domain live in `checks/uk/data-protection.yaml` (IDs `DP-01`–`DP-15`).

---

## Timeline you must get right — the DUAA rollout

DUAA commences in stages set by commencement regulations. The dates confirmed on
GOV.UK's commencement page (verified 2026-12-01):

- **20 Aug 2025** — Stage 1: technical provisions and new ICO statutory objectives.
- **1 Dec 2025** — most of Part 2 (digital verification services).
- **5 Feb 2026** — **most of Part 5 (data protection)**: this is the key date. The
  substantive data-protection amendments — recognised legitimate interests,
  relaxed solely-automated decision-making, DSAR "stop the clock", international-
  transfer simplification, the new children's-data duty — came into force here.
- **~mid-2026** — the data-subject **complaints-handling duty** (GOV.UK says it was
  expected roughly 12 months after Royal Assent; the exact commencement day is not
  confirmed on the primary pages — the ICO states all data-protection provisions are
  now in force, so treat it as live and confirm the SI).
- **30 Sep 2026** — the ICO is reconstituted as the Information Commission.

The ICO states that **all provisions affecting data-protection law and PECR are
now in force**. Because the UK GDPR/DPA baseline was already live, most core duties
(lawful basis, transparency, DSAR, breach notification, transfers) are marked
`live`; only the genuinely new DUAA items carry the `2026-02-05` (or later)
commencement.

---

## Statute 1 — UK GDPR + DPA 2018 (the LIVE core)

**What it requires.** A *controller* (whoever decides why and how personal data is
processed) owes duties to each data subject:

- **Lawful basis (Art 6).** Every purpose needs one of the six bases, decided and
  recorded up front; legitimate interests needs a balancing test. → `DP-01`.
- **Transparency (Arts 12–14).** A privacy notice covering identity, purposes and
  lawful basis, recipients, retention, rights, the ICO complaint route and
  transfers. → `DP-02`.
- **Subject access (Art 15).** Respond within one month; DUAA confirms a
  stop-the-clock where clarification is needed and a reasonable-search standard.
  → `DP-03`.
- **Special-category / offence data (Arts 9–10).** An extra condition (and often a
  DPA Sch 1 appropriate policy document). → `DP-04`.
- **DPO (Arts 37–39)** where core activities involve large-scale monitoring or
  special-category data, or a public authority. → `DP-05`.
- **UK representative (Art 27)** for controllers outside the UK that target UK
  users. → `DP-06`.
- **DPIA (Art 35)** before high-risk processing. → `DP-07`.
- **Breach notification (Arts 33–34).** Notify the ICO within **72 hours**; inform
  individuals where high risk. → `DP-08`.
- **International transfers (Arts 44–49).** Adequacy, the UK **IDTA** or the **UK
  Addendum** to the EU SCCs, plus a transfer risk assessment. → `DP-09`.
- **Minimisation & retention (Art 5).** Collect only what's needed; keep a
  retention schedule; honour erasure. → `DP-11`.
- **ICO registration + data protection fee** (DPA 2018 s.137; SI 2018/480). →
  `DP-15`.

**Enforcement.** Live now; ICO fines up to **£17.5m or 4%** of global turnover.

**Sources.**
- ICO UK GDPR guidance: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/
- UK GDPR text: https://www.legislation.gov.uk/eur/2016/679/contents
- DPA 2018: https://www.legislation.gov.uk/ukpga/2018/12/contents

---

## Statute 2 — Data (Use and Access) Act 2025 (the amendments)

**What changed (and when).**

- **Recognised legitimate interests (from 5 Feb 2026).** A new Art 6 basis with no
  balancing test, but limited to a listed set of purposes (crime prevention,
  safeguarding, emergencies, national security). Not for ordinary marketing. →
  `DP-12`.
- **Automated decision-making (from 5 Feb 2026).** More permissive, but with
  safeguards — notice, human intervention, the right to contest. → `DP-14`.
- **Complaints-handling duty (now in force; exact day unconfirmed).** Controllers
  must facilitate and respond to data-protection complaints before individuals
  escalate to the ICO. → `DP-13`.
- **Children's-data duty (from 5 Feb 2026).** Certain services likely accessed by
  children must consider how they protect and support them — reinforcing the ICO
  **Age Appropriate Design Code** (live since 2 Sept 2021). → `DP-10`.
- Also: DSAR clock clarifications, transfer simplification, and (in PECR) cookie
  and marketing changes covered in the `eprivacy-cookies` guide.

**Sources.**
- GOV.UK DUAA data-protection changes: https://www.gov.uk/guidance/data-use-and-access-act-2025-data-protection-and-privacy-changes
- GOV.UK DUAA commencement plans: https://www.gov.uk/guidance/data-use-and-access-act-2025-plans-for-commencement
- ICO DUAA hub: https://ico.org.uk/about-the-ico/what-we-do/legislation-we-cover/data-use-and-access-act-2025/

---

## Children — the Age Appropriate Design Code

A service **likely to be accessed by children** should conform to the ICO
Children's Code: high-privacy defaults, data minimisation, no detrimental use,
age-appropriate transparency and no privacy-undermining nudges. DUAA adds a
statutory children's-data duty on top. Mark `DP-10` **N/A** where children are not
likely to access the service. → `DP-10`.

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| DP-01 | Lawful basis per purpose | UK GDPR | live | hard |
| DP-02 | Transparent Art 13/14 notice | UK GDPR | live | hard |
| DP-03 | DSAR within one month (DUAA clock) | UK GDPR/DUAA | live | hard |
| DP-04 | Special-category / offence condition | UK GDPR/DPA | live | indicator |
| DP-05 | DPO where Art 37 triggered | UK GDPR | live | indicator |
| DP-06 | UK representative (non-UK controllers) | UK GDPR | live | indicator |
| DP-07 | DPIA for high-risk processing | UK GDPR | live | indicator |
| DP-08 | Breach to ICO within 72h | UK GDPR | live | hard |
| DP-09 | Transfers use IDTA/Addendum/adequacy | UK GDPR | live | hard |
| DP-10 | Children's Code + DUAA children duty | DPA/DUAA | live | indicator |
| DP-11 | Minimisation & retention schedule | UK GDPR | live | indicator |
| DP-12 | Recognised legitimate interests scope | DUAA | 2026-02-05 | indicator |
| DP-13 | Complaints-handling duty | DUAA | live | indicator |
| DP-14 | Automated-decision safeguards | DUAA | 2026-02-05 | indicator |
| DP-15 | ICO registration + fee | DPA 2018 | live | hard |

---

Not legal advice — verify with counsel.
