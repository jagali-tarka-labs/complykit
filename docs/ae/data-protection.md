# Data Protection & Privacy — UAE compliance guide

This domain covers how a UAE-facing website, app or platform must handle personal
data. The UAE has **three overlapping regimes**, and which one applies depends on
**where the entity is established**:

1. **Federal PDPL** — **Federal Decree-Law No. 45 of 2021 on the Protection of
   Personal Data**, in force since **2 January 2022**, supervised by the **UAE Data
   Office**. This applies onshore (mainland) and to most of the UAE.
2. **DIFC** — entities in the Dubai International Financial Centre follow the
   **DIFC Data Protection Law No. 5 of 2020** (Commissioner of Data Protection).
3. **ADGM** — entities in Abu Dhabi Global Market follow the **ADGM Data
   Protection Regulations 2021** (Office of Data Protection).

The two free-zone laws are **GDPR-aligned and fully in force**; they **displace**
the federal PDPL for entities established in those zones.

Checks for this domain live in `checks/ae/data-protection.yaml` (IDs `DP-01`–`DP-10`).

---

## Critical status: the PDPL Executive Regulations appear still pending

There is **no evidence that the PDPL's Executive Regulations have been issued.**
The latest sources checked both report them outstanding — **DLA Piper's UAE chapter
(updated 27 January 2025) states they were not published as of 6 January 2025**, and
the **Chambers *Data Protection & Privacy 2026*** guide likewise treats them as
pending — with no official portal confirming the position either way. This matters
because the PDPL repeatedly defers operational
detail to those regulations — **breach-notification timing, cross-border transfer
mechanics (adequacy list, approved clauses), DPO thresholds, and impact
assessments**. Those duties are stated in the law but are **not yet fully
operational or enforceable in detail**, so the relevant checks (`DP-04`, `DP-05`,
`DP-06`, `DP-08`) are marked **indicator**.

A new **Federal Authority for Artificial Intelligence and Data** was created in
**mid-2026**; commentary expects it may take ownership of finalising the
regulations, but whether it absorbs PDPL enforcement from the UAE Data Office was
still an open question at the time of writing. **Re-verify the regulation status
before certifying PDPL compliance** (`DP-08`).

---

## What the federal PDPL requires

- **Lawful basis (Art 4 / consent Art 6).** Processing needs the data subject's
  consent unless a specific Art 4 case applies (contract performance, protecting
  the data subject's interests, public interest, legal claims, compliance with
  another law). The PDPL has **no general "legitimate interests of the controller"
  basis** in the GDPR sense. Consent must be clear, specific, informed and
  withdrawable. → `DP-01`.
- **Transparency (Art 13 / controller duties Art 7).** The data subject has a
  right to be informed — purposes, recipients, transfers, rights, complaint route.
  → `DP-02`.
- **Data-subject rights (Arts 13–18).** Information/access (13), portability (14),
  correction/erasure (15), restriction (16), objection/stopping processing (17),
  and automated decisions (18). → `DP-03`.
- **Cross-border transfers (Arts 22–23).** Only to adequate countries, or with a
  safeguard/exception; the adequacy list and clauses await the regulations.
  → `DP-04`.
- **Breach notification (Art 9).** Notify the UAE Data Office (and seriously-
  affected individuals); exact timing awaits the regulations. → `DP-05`.
- **DPO (Art 10).** Required for high-risk / large-scale sensitive / systematic
  evaluation processing; thresholds await the regulations. → `DP-06`.
- **Security & records (Art 5 processing controls; Arts 7–8 controller/processor
  duties).** Appropriate technical/organisational measures, accuracy, purpose and
  retention limits, processor safeguards. → `DP-07`.

**What trips a violation.** Processing with no consent and no Art 4 basis; a
notice missing purposes/recipients/transfers/rights; no route to exercise rights;
unsafeguarded overseas transfers; no breach plan naming the UAE Data Office; no
security or retention controls.

**Enforcement.** The UAE Data Office supervises the federal PDPL; the DIFC
Commissioner and the ADGM Office of Data Protection enforce their own laws.

---

## Free-zone regimes (in force, GDPR-aligned)

- **DIFC Data Protection Law No. 5 of 2020** — registration with the Commissioner,
  GDPR-style bases and rights, DPO where required, breach notification to the
  Commissioner, transfer controls. DIFC entities use this **instead of** the PDPL.
  → `DP-09`.
- **ADGM Data Protection Regulations 2021** — registration with the Office of Data
  Protection, GDPR-style bases and rights, transfers, breach notification. ADGM
  entities use this **instead of** the PDPL. → `DP-10`.

---

## Sources

- UAE Government data-protection overview (u.ae): https://u.ae/en/about-the-uae/digital-uae/data/data-protection-laws
- Official PDPL page (Federal Decree-Law 45/2021), UAE AI & Data portal: https://ai.gov.ae/personal-data-protection-law/
- DLA Piper Data Protection Laws of the World — UAE: https://www.dlapiperdataprotection.com/?t=law&c=AE
- Chambers Data Protection & Privacy 2026 — UAE: https://practiceguides.chambers.com/practice-guides/data-protection-privacy-2026/uae
- DIFC Data Protection: https://www.difc.com/business/operating/data-protection
- ADGM Office of Data Protection: https://www.adgm.com/operating-in-adgm/office-of-data-protection

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| DP-01 | Consent / Art 4 basis | PDPL Art 4/6 | 2022-01-02 | hard |
| DP-02 | Transparent notice | PDPL Art 13/7 | 2022-01-02 | hard |
| DP-03 | Data-subject rights | PDPL Arts 13–18 | 2022-01-02 | hard |
| DP-04 | Cross-border transfers | PDPL Arts 22–23 | 2022-01-02 | indicator |
| DP-05 | Breach notification | PDPL Art 9 | 2022-01-02 | indicator |
| DP-06 | DPO where required | PDPL Art 10 | 2022-01-02 | indicator |
| DP-07 | Security & records | PDPL Art 5; Arts 7–8 | 2022-01-02 | indicator |
| DP-08 | Executive Regulations pending | PDPL (general) | 2022-01-02 | indicator |
| DP-09 | DIFC entities → DIFC DP Law 5/2020 | DIFC DP Law 5/2020 | live | indicator |
| DP-10 | ADGM entities → ADGM DP Regs 2021 | ADGM DP Regs 2021 | live | indicator |

Article numbers follow the published PDPL text; the pending status of the
Executive Regulations and the free-zone regimes were verified on 2026-12-01.
Confirm exact PDPL article numbering against the official UAE Legislation portal.

---

Not legal advice — verify with counsel.
