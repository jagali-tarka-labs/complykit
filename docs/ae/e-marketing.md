# E-marketing — UAE compliance guide

This domain covers rules on sending electronic marketing (SMS, email, push,
messaging apps) and making marketing calls to people in the UAE. The core rules
come from the **Telecommunications and Digital Government Regulatory Authority
(TDRA)**:

- the **Regulation on Unsolicited Electronic Communications ("RUEC")** and the
  **Mobile Spam / unsolicited-communications policy**;
- the **UAE telemarketing regulations** (tightened in **2024**); and
- the **Do Not Call Registry (DNCR)**, launched **September 2022**.

A sector overlay applies to licensed financial institutions under the **Central
Bank of the UAE (CBUAE)** telemarketing regulation. Marketing data use must also
respect the **PDPL** (see the data-protection pack).

Checks for this domain live in `checks/ae/e-marketing.yaml` (IDs `EM-01`–`EM-08`).

---

## What the rules require

- **Prior opt-in consent (`EM-01`).** Marketing is defined broadly (any electronic
  message offering, advertising or promoting goods/services/business
  opportunities) and needs explicit prior opt-in — no harvested lists, no
  pre-ticked boxes.
- **Free unsubscribe in every message (`EM-02`).** A clear, working, free opt-out
  in each marketing message, honoured promptly.
- **Sender identification (`EM-03`).** The sender/advertiser must be identifiable;
  disguised or spoofed sender IDs are prohibited.
- **Do Not Call Registry (`EM-04`).** Screen lists against the DNCR; do not market
  to registered numbers. (Residents can register e.g. by SMS "DNCR" to 2211 —
  verify the current channel.)
- **Permitted hours & frequency (`EM-05`).** The 2024 telemarketing rules restrict
  calling hours, cap frequency, and bar repeated contact after refusal.
- **Consent records (`EM-06`).** Keep auditable records of opt-ins and opt-outs
  for as long as the recipient is being marketed to.
- **CBUAE overlay (`EM-07`).** Licensed financial institutions must also meet the
  Central Bank telemarketing controls (clear opt-out, consent, calling controls).
- **PDPL-aligned targeting (`EM-08`).** Marketing data must have a PDPL basis;
  avoid improper targeting of children.

**What trips a violation.** Messaging without opt-in; no (or paid) unsubscribe;
disguised sender; contacting DNCR-registered numbers; marketing outside permitted
hours or after refusal; no consent records.

**Enforcement.** The TDRA enforces the unsolicited-communications and
telemarketing rules (fines, number suspension); the CBUAE enforces its own
telemarketing regulation for licensed financial institutions.

---

## Verification note

The consent model (opt-in for marketing messages), the mandatory free unsubscribe,
the DNCR launch date and the 2024 tightening are drawn from TDRA material and
reputable legal summaries. Some sources are secondary; **confirm the current RUEC
text, exact permitted hours/frequency caps and the DNCR channel on tdra.gov.ae**
before relying on specifics.

---

## Sources

- TDRA: https://tdra.gov.ae
- UAE Government — cyber safety & digital security (u.ae): https://u.ae/en/Resources/Cyber-laws
- UAE Government — consumer protection / DNCR context: https://u.ae/en/information-and-services/justice-safety-and-the-law/consumer-protection
- Central Bank of the UAE: https://www.centralbank.ae

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| EM-01 | Prior opt-in consent | TDRA RUEC | live | indicator |
| EM-02 | Free unsubscribe each message | TDRA RUEC | live | hard |
| EM-03 | Sender identification | TDRA RUEC | live | indicator |
| EM-04 | Do Not Call Registry | Telemarketing rules / DNCR | live | indicator |
| EM-05 | Permitted hours & frequency | Telemarketing regs 2024 | live | indicator |
| EM-06 | Consent-record retention | TDRA RUEC | live | indicator |
| EM-07 | CBUAE financial overlay | CBUAE telemarketing reg | live | indicator |
| EM-08 | PDPL-aligned targeting | TDRA RUEC + PDPL | live | indicator |

Verified 2026-12-01 against TDRA and secondary legal sources; confirm exact RUEC
provisions and current channels on the official TDRA portal.

---

Not legal advice — verify with counsel.
