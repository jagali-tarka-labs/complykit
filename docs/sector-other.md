# Sector pack: Deposits, Food, Health, Edtech

Checks in `checks/sector-other.yaml`, grouped by prefix:

- **DEP-** — gold savings / instalment / deposit schemes
- **FD-** — food (FSSAI)
- **HL-** — health, telemedicine, online pharmacy
- **ED-** — edtech

Most of these are the common online cases. Where no hard statute squarely
applies, the check is an **indicator** — a flag for counsel, not an automatic
violation.

## DEP — gold savings / deposit schemes

A "pay instalments, redeem only as jewellery, no cash refund" scheme is a money
collection whose lawfulness is **structure-dependent**. Depending on how it is
built it may fall under the **BUDS Act 2019** (banning unregulated deposits), the
**Companies (Acceptance of Deposits) Rules**, or the **Chit Funds Act 1982**.
Red flags that push a scheme toward an *unregulated deposit*: guaranteed
returns/bonuses, tenure beyond ~12 months, and bars on cash refunds. These are
all **indicators** — escalate to counsel; do not treat as settled.

| ID | Title | Type | Severity |
|----|-------|------|----------|
| DEP-01 | Scheme states its regulatory status | indicator | high |
| DEP-02 | Chit-structured schemes registered under Chit Funds Act | indicator | high |
| DEP-03 | Deposit red flags (guarantees, tenure, no refund) | indicator | high |

## FD — food (FSSAI)

- **Licence/registration (FSS Act 2006 s. 31).** No food business may operate
  without an FSSAI licence or registration — **hard**.
- **14-digit number on bills.** FSSAI's October 2021 order requires the 14-digit
  number on receipts, invoices and cash memos — **hard**.
- **E-commerce.** Platforms must list only FSSAI-licensed sellers and have been
  directed to display sellers' FSSAI numbers — **hard** for the licence check.
- **Labelling.** Pre-packaged food must carry the mandatory FSS (Labelling and
  Display) Regulations 2020 declarations — **hard** (confirm exact clauses on
  fssai.gov.in; marked unverified against primary text).

| ID | Title | Type | Severity |
|----|-------|------|----------|
| FD-01 | Valid FSSAI licence/registration | hard | critical |
| FD-02 | 14-digit FSSAI number on bills | hard | high |
| FD-03 | E-commerce lists only licensed sellers | hard | high |
| FD-04 | Pre-packaged labelling declarations | hard | high |

## HL — health / telemedicine / pharmacy

- **Telemedicine Practice Guidelines 2020.** Only a **registered medical
  practitioner** may consult and prescribe; AI/software platforms may assist but
  not consult or prescribe — **hard**.
- **Prescription drugs.** Schedule H/H1/X drugs are sold only against a valid
  prescription, and all retail drug sale needs a licence under the Drugs and
  Cosmetics Act/Rules. There is **no dedicated e-pharmacy statute** — the
  existing D&C regime applies — **hard**.
- **Health data today.** Medical/health records are **sensitive personal data**
  under the SPDI Rules 2011 (IT Act s. 43A) — a **live** obligation (consent,
  privacy policy, security practices). Note the DPDP Act **has no separate
  "sensitive" tier**; health data is ordinary personal data under it.
- **Health data under DPDP.** DPDP notice/consent and verifiable parental consent
  for under-18 users layer on once DPDP duties are enforceable (~May 2027) —
  **indicator** until then.

| ID | Title | Type | Severity |
|----|-------|------|----------|
| HL-01 | RMP (not AI) consults and prescribes | hard | high |
| HL-02 | Prescription-only drugs need a prescription + licence | hard | critical |
| HL-03 | Health data handled as sensitive (SPDI/IT Act) | hard | high |
| HL-04 | DPDP consent & children's-data duties | hard (from 2027-05-14) | high |
| HL-05 | Medical devices sold under CDSCO licence | indicator | high |

HL-04 is grounded in the DPDP Act (a hard statute), dated to ~14 May 2027; verify
any healthcare carve-out in the DPDP Rules 2025. HL-05 (Medical Devices Rules
2017; CDSCO sale-premises registration, G.S.R. 754(E) dt 30.09.2022) is an
indicator — the rule text was not read against primary source.

## ED — edtech

Edtech has **no dedicated Act**; it is governed by consumer-protection and
self-regulatory norms.

- **Misleading claims (hard).** "100% selection", guaranteed rank/placement and
  similar are misleading advertisements — a **live** bar under the **Consumer
  Protection Act 2019** (s. 2(28)), supported by the **CCPA coaching-sector
  guidelines (Nov 2024)** under which penalties have already been imposed. The
  coaching-specific ">50 students" scope was not independently confirmed for
  pure-online edtech, so ED-01 rests on the general CPA misleading-ad rule.
- **Refund/exit (indicator).** Fee, duration, faculty and exit/refund terms
  should be fair and accurate — the MoE's 2024 coaching framework is a **model
  for states**, and ASCI education guidelines are self-regulatory, so these are
  indicators.
- **Children's data (hard, from 2027-05-14).** DPDP s. 9 is a hard statutory duty
  — verifiable parental consent for under-18 users and no child tracking/targeted
  ads except as the DPDP Rules 2025 permit. Verify any education carve-out.

| ID | Title | Type | Severity |
|----|-------|------|----------|
| ED-01 | No false/guaranteed-outcome claims | hard | high |
| ED-02 | Fair fee-refund / exit policy | indicator | medium |
| ED-03 | Children's data with verifiable parental consent | hard (from 2027-05-14) | high |

## Sources

- BUDS Act 2019 (India Code) — https://www.indiacode.nic.in/handle/123456789/11641
- Jewellery gold savings schemes analysis (LiveLaw) — https://www.livelaw.in/amp/articles/law-relating-to-jewellery-brands-gold-savings-schemes-279580
- FSSAI order — licence number on bills (01.10.2021) — https://mail.fssai.gov.in/upload/advisories/2021/10/6156936ac80bbOrder_License_Number_Print_01_10_2021.pdf
- FSSAI e-commerce advisory (Vikaspedia) — https://en.vikaspedia.in/viewcontent/health/nutrition/advisory-for-e-commerce-food-business-operators-on-strengthening-food-safety-compliance
- E-commerce FSSAI registration (ClearTax) — https://cleartax.in/s/e-commerce-fssai-food-license-registration
- FSSAI — https://www.fssai.gov.in/
- Telemedicine Practice Guidelines 2020 (MoHFW PDF) — https://covid19dashboard.mohfw.gov.in/pdf/Telemedicine.pdf
- India's telemedicine guidelines (IBA) — https://www.ibanet.org/article/15234243-b534-45f6-b303-4919cfe9a2dc
- E-pharmacy committee report (CDSCO) — https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2018/UploadCommitteeFiles/CommitteeReport_e-pharmacy_14.pdf
- Regulation of online pharmacies (SCC Online) — https://www.scconline.com/blog/post/2023/11/02/regulation-of-online-pharmacies-in-india/
- SPDI Rules vs DPDP Act (Taxmann) — https://www.taxmann.com/post/blog/spdi-rules-vs-dpdp-act
- Data protection framework (MeitY) — https://www.meity.gov.in/data-protection-framework
- CCPA coaching misleading-ad guidelines (PIB) — https://pib.gov.in/PressReleasePage.aspx?PRID=2073013
- Coaching-sector guidelines 2024 (LiveLaw PDF) — https://livelaw.in/pdf_upload/guidelines-for-prevention-of-misleading-advertisement-in-coaching-sector-2024-571711.pdf
- ASCI education-advertising guidelines — https://www.ascionline.in/wp-content/uploads/2023/05/ASCI-GUIDELINES-FOR-EDUCATIONAL-INSTITUTIONS-PROGRAMMES-AND-PLATFORMS.pdf

## Caveats

- DEP checks are structure-dependent and all indicators — a lawyer must classify
  the specific scheme.
- Chit Funds Act registration specifics and the FSSAI 2020 labelling clauses were
  not read against primary text (marked unverified in the YAML).
- DPDP duties (HL-04, ED-03) are dated to ~14 May 2027; SPDI/IT Act obligations
  (HL-03) are live now.

Not legal advice — verify with counsel.
