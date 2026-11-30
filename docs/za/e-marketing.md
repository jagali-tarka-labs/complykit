# E-marketing — South Africa compliance guide

This domain covers direct marketing to South African consumers by electronic
means. Three regimes overlap, and the **strictest one governs**:

- **POPIA s.69 — opt-in.** Direct marketing by electronic communication (automated
  calls, SMS, email) is **prohibited without prior consent**, subject to a narrow
  existing-customer exception. POPIA is **fully in force since 1 July 2021** and
  sets the strictest standard.
- **ECTA s.45 — opt-out.** Unsolicited commercial communications must carry an
  **opt-out** and disclose the **data source** on request. In force since 2002.
- **CPA ss.11–12 — consumer control.** A consumer may **pre-emptively block** and
  opt out of direct marketing, and there are **regulated times** for contact.

Because POPIA s.69 opt-in is stricter than ECTA s.45 opt-out, treat **opt-in
consent as the operating rule** for electronic direct marketing.

Checks for this domain live in `checks/za/e-marketing.yaml` (IDs `EM-01`–`EM-08`).

---

## POPIA s.69 — the opt-in rule

- **Default prohibition (s.69(1)).** No electronic direct marketing without the data
  subject's **consent**, unless they are an existing customer within s.69(3). →
  `EM-01`.
- **One-time request (s.69(2), Form 4).** A non-customer who has not previously
  withheld consent may be approached **only once**, in the **prescribed Form 4
  manner**, to request consent. Bought lists are not a lawful basis. → `EM-02`.
- **Existing-customer exception (s.69(3)–(4)).** Allowed only where the details were
  obtained **in the context of a sale**, the marketing is of the responsible party's
  **own similar products/services**, and a **free opt-out** was given at collection
  and in every message. → `EM-03`.

---

## ECTA s.45 and CPA controls

- **Unsolicited communications (ECTA s.45).** Must offer a working **opt-out** and,
  on request, identify the **source** of the personal information. Sending after
  opt-out is an offence. → `EM-04`.
- **Honest sender identity (CPA ss.29–30 / ECTA).** No spoofed headers, fake "RE:"
  threads or disguised marketing. → `EM-05`.
- **Pre-emptive block / opt-out (CPA s.11).** Provide a **free** opt-out; maintain a
  **suppression list**; respect any registered pre-emptive block. → `EM-06`.
- **Regulated times (CPA s.12).** No direct-marketing contact on prohibited days/
  hours (e.g. Sundays, public holidays). → `EM-07`.
- **Accountability (POPIA s.8).** Keep **consent and opt-out records** and a
  cross-channel suppression list to prove lawful basis. → `EM-08`.

**Enforcement.** POPIA s.69 breaches are investigated by the Information Regulator
(enforcement notices; administrative fines up to **R10 million** or prosecution).
CPA breaches go to the NCC/National Consumer Tribunal. ECTA s.45 offences carry
fines and/or imprisonment.

**Sources.**
- POPIA full text: https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf
- ECTA full text: https://www.gov.za/sites/default/files/gcis_document/201409/a25-02.pdf
- CPA full text: https://www.gov.za/sites/default/files/gcis_document/201409/a68-08.pdf
- Information Regulator: https://inforegulator.org.za/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| EM-01 | Electronic marketing opt-in | POPIA s.69(1) | 2021-07-01 | hard |
| EM-02 | One-time consent request (Form 4) | POPIA s.69(2) | 2021-07-01 | indicator |
| EM-03 | Existing-customer similar-products limit | POPIA s.69(3) | 2021-07-01 | indicator |
| EM-04 | Unsolicited opt-out + source disclosure | ECTA s.45 | 2002-08-30 | hard |
| EM-05 | Honest sender identity / not disguised | CPA ss.29-30 / ECTA | 2011-04-01 | hard |
| EM-06 | Pre-emptive block + free opt-out | CPA s.11 | 2011-04-01 | hard |
| EM-07 | Regulated contact times | CPA s.12 | 2011-04-01 | indicator |
| EM-08 | Consent/opt-out records kept | POPIA s.8 | 2021-07-01 | indicator |

---

Not legal advice — verify with counsel.
