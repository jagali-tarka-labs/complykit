# Data Protection & Privacy — Canada compliance guide

This domain covers the law that governs how a Canada-facing website, app or
platform collects and handles personal data. Canada has a **two-layer** private-
sector privacy regime: a **federal** baseline that applies across the country, and
**provincial** laws that displace it for activity wholly within certain provinces.

- **Federal baseline (LIVE):** the **Personal Information Protection and Electronic
  Documents Act (PIPEDA)**, regulated by the **Office of the Privacy Commissioner
  of Canada (OPC)**. PIPEDA applies to private-sector organisations that collect,
  use or disclose personal information in the course of commercial activity.
- **Provincial laws (LIVE):** **Quebec's Law 25**, and the "substantially similar"
  private-sector laws of **British Columbia** and **Alberta** (PIPA), displace
  PIPEDA for intra-provincial activity. Of these, **Quebec Law 25 is the strictest
  and newest**, so this pack covers PIPEDA + Quebec Law 25 explicitly.

Checks for this domain live in `checks/ca/data-protection.yaml` (IDs `DP-01`–`DP-10`).

---

## The federal reform you must get right — C-27 is DEAD, not "stalled"

A common error is to treat the federal **Consumer Privacy Protection Act (CPPA)**
as incoming law. It is not in force:

- **Bill C-27** (the Digital Charter Implementation Act, which contained the CPPA
  and the AI and Data Act) **died on the Order Paper when Parliament was prorogued
  on 2025-01-06.** It never received a final vote, so the CPPA never became law.
- A successor, **Bill C-36 (Protecting Privacy and Consumer Data Act)**, was tabled
  on **2026-06-15**. Unlike C-27 it would drop the proposed data-protection
  tribunal and vest oversight in a new commission. **As of 2026-12-01 it is not in
  force** — verify its stage on parl.ca before relying on it.

Because `enforceable_from` must be `live` or a date, **no check is written for the
CPPA/C-27/C-36.** The live federal law is **PIPEDA**. When C-36 (or a successor)
commences, this pack will need a revision.

---

## Statute 1 — PIPEDA (the LIVE federal baseline)

PIPEDA is built on **ten fair information principles** (Schedule 1). An
organisation that handles personal data in commercial activity owes each
individual:

- **Accountability.** Designate someone responsible for compliance, including for
  data handed to processors. → `DP-05`.
- **Identifying purposes + Consent.** State purposes at or before collection and
  obtain **meaningful consent** — valid only if the individual can reasonably be
  expected to understand what they are agreeing to. → `DP-01`.
- **Limiting collection / use, disclosure & retention / Safeguards.** Collect only
  what is necessary; keep it no longer than needed; protect it. → `DP-06`.
- **Accuracy + Individual Access.** Let individuals access and correct their data.
  → `DP-03`.
- **Openness.** Make policies and practices **readily available** — the privacy
  policy. → `DP-02`.
- **Breach of security safeguards.** Since **2018-11-01**, report to the OPC and
  notify individuals where a breach poses a **"real risk of significant harm"
  (RROSH)**, and keep records of **every** breach. → `DP-04`.

**Enforcement.** The OPC investigates and can take matters to the Federal Court;
PIPEDA's own fines are limited, which is part of why reform was sought.

**Sources.**
- OPC PIPEDA overview: https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/
- PIPEDA text: https://laws-lois.justice.gc.ca/eng/acts/P-8.6/
- OPC breach guidance: https://www.priv.gc.ca/en/privacy-topics/business-privacy/safeguards-and-breaches/privacy-breaches/respond-to-a-privacy-breach-at-your-business/gd_pb_201810/

---

## Statute 2 — Quebec Law 25 (the strict provincial regime, now in force)

Law 25 (formerly Bill 64) amended Quebec's **Act respecting the protection of
personal information in the private sector**. It rolled out in three phases, **all
now in force**:

- **2022-09-22** — designate a **person in charge** of personal information; keep a
  **confidentiality-incident register** and report incidents posing a risk of
  serious injury. → `DP-08`.
- **2023-09-22** — the major wave: **clear, free and informed consent** with
  heightened rules for sensitive data; **privacy by default** (highest-privacy
  settings out of the box); mandatory **privacy impact assessments (PIAs)**;
  **transfer assessments** before sending data outside Quebec; and **de-indexing /
  cessation** rights. → `DP-07`, `DP-08`, `DP-09`, `DP-10`.
- **2024-09-22** — **data portability**: individuals can obtain computerised
  personal information they provided in a structured, commonly used format. →
  `DP-09`.

Law 25 is enforced by the **Commission d'accès à l'information (CAI)** and carries
heavy penalties (administrative monetary penalties and penal fines up to the
greater of CAD 25M or 4% of worldwide turnover), making it the practical high-water
mark for a Canada-facing business.

**Sources.**
- CAI (private sector): https://www.cai.gouv.qc.ca/protection-renseignements-personnels/
- Quebec private-sector privacy Act (P-39.1, as amended by Law 25): https://www.legisquebec.gouv.qc.ca/en/document/cs/p-39.1

---

## Which law applies?

| Situation | Governing private-sector law |
|-----------|------------------------------|
| Personal data of a Quebec resident | **Quebec Law 25** (strictest) |
| Intra-provincial activity in BC / Alberta | Provincial **PIPA** (substantially similar) |
| Everything else (interprovincial / federal works) | **PIPEDA** |

Serving customers across Canada usually means complying with **PIPEDA and Law 25**
at once; build to the stricter standard.

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| DP-01 | Meaningful consent | PIPEDA | live | hard |
| DP-02 | Ten fair-info principles / openness | PIPEDA | live | hard |
| DP-03 | Access & correction | PIPEDA | live | hard |
| DP-04 | Breach report to OPC (RROSH) | PIPEDA | live | indicator |
| DP-05 | Accountability / privacy officer | PIPEDA | live | indicator |
| DP-06 | Limit collection / retention / safeguards | PIPEDA | live | indicator |
| DP-07 | Strict consent + privacy by default | Law 25 | 2023-09-22 | hard |
| DP-08 | Privacy officer, PIA, incident log | Law 25 | 2023-09-22 | indicator |
| DP-09 | De-indexing, cessation, portability | Law 25 | 2024-09-22 | indicator |
| DP-10 | Transfer-out assessment | Law 25 | 2023-09-22 | indicator |

---

Not legal advice — verify with counsel.
