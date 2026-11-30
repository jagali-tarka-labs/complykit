# Cyber — UAE compliance guide

This domain is a short indicator pack covering the data-misuse-adjacent duties of
the **Cybercrime Law — Federal Decree-Law No. 34 of 2021 on Combating Rumours and
Cybercrimes**, in force since **January 2022**. It is deliberately narrow: it
flags areas where an ordinary website/app operation could stray into **criminal**
exposure around data and systems. The substantive data-protection obligations live
in the data-protection pack (PDPL).

Checks for this domain live in `checks/ae/cyber.yaml` (IDs `CY-01`–`CY-02`). Both
are **indicators** — criminal exposure is for counsel, not an automated pass/fail.

---

## What the law covers (relevant slice)

- **Unauthorised access / interception (`CY-01`).** The Cybercrime Law criminalises
  unauthorised access to IT systems, networks, websites or electronic data, and
  unlawful interception of communications. An operator must keep its own testing,
  scraping, credential use and data access within authorised bounds and must not
  facilitate unauthorised access.
- **Unlawful disclosure / misuse of data (`CY-02`).** It criminalises using IT
  means to unlawfully obtain, disclose, republish or misuse personal or
  confidential data (including data obtained through employment), and breaching
  individuals' privacy by electronic means (e.g. publishing personal data or
  photos without consent). Personal data an operator holds must not be disclosed or
  misused beyond its lawful basis.

**What raises a flag.** Relying on unauthorised access or scraping behind
authentication; intercepting third-party communications; selling, sharing or
republishing personal/confidential data without a lawful basis; a product feature
that enables publishing someone's personal data or images without consent.

**Enforcement.** The Cybercrime Law is criminal; offences carry imprisonment
and/or substantial fines, enforced by the public prosecution and courts. Treat any
flag here as a matter for counsel.

---

## Verification note

The Cybercrime Law (Federal Decree-Law 34/2021) and its coverage of unauthorised
access and unlawful data disclosure/privacy breach are well established; exact
article numbers were not pinned here and should be confirmed on the official UAE
Legislation portal before relying on a specific provision.

---

## Sources

- UAE Legislation portal: https://uaelegislation.gov.ae/en/legislations/1526
- UAE Government — cyber safety & digital security (u.ae): https://u.ae/en/Resources/Cyber-laws

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| CY-01 | No unauthorised access/interception | FDL 34/2021 | live | indicator |
| CY-02 | No unlawful data disclosure/misuse | FDL 34/2021 | live | indicator |

Verified 2026-12-01; confirm article numbers on the UAE Legislation portal.

---

Not legal advice — verify with counsel.
