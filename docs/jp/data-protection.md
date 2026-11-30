# Data protection — Japan compliance guide

This domain covers the privacy duties a Japan-facing website or app must meet under
the **Act on the Protection of Personal Information (APPI / 個人情報の保護に関する法律)**,
Act No. 57 of 2003, as amended. It applies to a "personal-information-handling business
operator", including foreign operators that handle information on individuals in Japan.

Checks live in `checks/jp/data-protection.yaml` (IDs `DP-01`–`DP-10`). Regulator: the
**Personal Information Protection Commission (PPC)**, ppc.go.jp.

---

## The amendments that matter

- **2022 amendment (in force 1 April 2022).** The headline change: **breach reporting to
  the PPC and notice to affected individuals became mandatory** in four scenarios
  (sensitive data; property-damage risk; malicious/intentional acts such as ransomware;
  or more than 1,000 affected individuals). It also tightened **cross-border transfer**
  and added two new categories — **pseudonymously processed information** and
  **personally referable (personal-related) information**. → `DP-04`, `DP-05`, `DP-06`,
  `DP-08`, `DP-09`.
- **2026 amendment (reported as Act No. 56 of 2026, promulgated 17 July 2026).** The
  triennial-review reform — this is the "2024-25 amendment" the brief asked about; it
  **slipped to 2026**. It tightens children's (under-16) and biometric data, adds an
  **administrative surcharge** for serious large-scale violations, and relaxes consent for
  some statistical/AI uses. It **enters into force within two years of promulgation** on a
  date set by Cabinet Order, with most detail in future rules. The Act number and
  promulgation date come from a **secondary web-search summary**; the source actually
  fetched (Baker McKenzie, May 2026) still describes it as a bill — so `DP-10` is an
  indicator whose `enforceable_from` (~2028) is an **outer-bound estimate, not a set date**.
  When it commences, the APPI article numbers below may shift. → `DP-10`.

---

## What the law requires

- **Purpose of use** must be specified as far as possible and not exceeded without consent,
  and must be **notified or publicly announced on acquisition** (shown at a web form). →
  `DP-01`, `DP-02`.
- **Sensitive ("special care-required") data** needs **prior consent** before acquisition.
  → `DP-03`.
- **Breaches**: report qualifying incidents to the PPC (preliminary report promptly — PPC
  guidance ~3–5 days; definite report within 30 days, 60 in certain cases) and
  **notify affected individuals** promptly. → `DP-04`, `DP-05`.
- **Cross-border transfer** needs informed consent, an **adequacy designation** (reportedly
  the EEA and the UK — confirm the current list), or **APPI-equivalent safeguards with
  monitoring**. → `DP-06`.
- **Data-subject rights**: disclosure, correction and cessation of use of retained personal
  data, answered without delay. → `DP-07`.
- **Ad-tech**: sharing **personally-referable** (cookie/identifier) data with a third party
  who will tie it to a person needs confirmation of the individual's consent. → `DP-09`.

> The APPI article numbers (Art 17, 20(2), 21, 26, 28, 31, 33–35, 41) were **read from the
> PPC's consolidated English translation** (in force 1 April 2023) and are verified. The
> breach deadlines and the EEA/UK adequacy list come from secondary web-search sources —
> confirm against the PPC Enforcement Rules and the current PPC designation list.

---

## Sources

- Personal Information Protection Commission (PPC): https://www.ppc.go.jp/en/
- PPC — laws and policies: https://www.ppc.go.jp/en/legal/
- APPI consolidated English translation: https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en
- 2026 APPI reform overview (secondary): https://www.bakermckenzie.com/en/insight/publications/2026/05/japan-appi-reform-key-changes

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| DP-01 | Purpose of use specified | APPI Art 17/18 | live | hard |
| DP-02 | Purpose notified on acquisition | APPI Art 21 | live | hard |
| DP-03 | Consent for sensitive data | APPI Art 20(2) | live | hard |
| DP-04 | Breach reported to PPC | APPI Art 26(1) | live | hard |
| DP-05 | Affected individuals notified | APPI Art 26(2) | live | hard |
| DP-06 | Cross-border transfer basis | APPI Art 28 | live | hard |
| DP-07 | Disclosure/correction/cessation | APPI Arts 33–35 | live | hard |
| DP-08 | Pseudonymously processed info | APPI Art 41 | live | indicator |
| DP-09 | Personally-referable info transfers | APPI Art 31 | live | indicator |
| DP-10 | 2026 APPI amendment readiness | Act No. 56/2026 | ~2028 (est.) | indicator |

The **2022 mandatory-breach-reporting** change is verified by web search, and the APPI
article numbers are read from the PPC consolidated translation (the 1 April 2023 text). The
**2026 amendment** (Act No. 56 / 17 July 2026 promulgation) is from a **secondary summary**
and its commencement is **not confirmed**. The breach 60-day trigger and the EEA/UK adequacy
list are **not confirmed** — verify on the PPC. Each check's `verification` field records
what was checked against what.

---

Not legal advice — verify with counsel.
