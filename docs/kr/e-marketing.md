# E-marketing / Direct marketing — South Korea compliance guide

This domain covers how a Korea-facing business may send commercial advertising by
electronic means (email, SMS, messenger, app push). The core rule is **Article 50 of the
Act on Promotion of Information and Communications Network Utilization and Information
Protection** (the "**Network Act**"), enforced by Korea's broadcasting/communications
regulator (the **KCC**, under reorganisation in 2026) and **KISA** for spam. Using
**personal data** for marketing is separately
governed by **PIPA Art 22(4)** (separate consent), enforced by the **PIPC**.

Checks for this domain live in `checks/kr/e-marketing.yaml` (IDs `EM-01`–`EM-08`).

> **Scope note.** Two consents are in play: the Network Act opt-in to **send** an ad
> message, and the PIPA consent to **use personal data** for marketing. A compliant
> programme needs both. Purely transactional service messages are generally not
> "advertising information".

---

## What the rules require

- **Prior opt-in (Art 50(1)).** Get explicit, unbundled consent before sending any
  commercial advertising. → `EM-01`.
- **Existing-customer soft opt-in (Art 50(1) proviso).** A narrow exception for the
  seller's own comparable goods to recent customers — not prospects or unrelated
  products. → `EM-02`.
- **Night-time separate consent (Art 50(3)).** Sending between **9 p.m. and 8 a.m.**
  (the hours are stated in the Act body) needs a separate night-time consent. → `EM-03`.
- **Sender identity + opt-out, and the ad label (Art 50(4) + Decree).** The Act requires
  the sender's name/contact and an easy opt-out in the message (Art 50(4)); the
  **"(광고)" advertisement label** is required by the Enforcement Decree. → `EM-04`.
- **Free, effective opt-out (Art 50(2)/(6)).** No sending after refusal/withdrawal
  (Art 50(2)); opting out must cost the recipient nothing (Art 50(6)). → `EM-05`.
- **Anti-evasion (Art 50(5)).** No measures to dodge opt-out, no auto-generated contact
  details, no auto-registered numbers, no hiding the sender, no deceptive reply
  inducement. → `EM-06`.
- **Periodic reconfirmation (Art 50(8)).** Reconfirm marketing consent at the interval
  set by Presidential Decree (commonly cited as **every 2 years**). → `EM-07`.
- **PIPA marketing consent (Art 22(4)).** Using personal data for marketing/profiling
  needs a separate, optional PIPA consent. → `EM-08`.

**What trips a violation.** Sending with no opt-in or on a pre-ticked box; night-time
sends on ordinary consent; messages not labelled as ads or hiding the sender; hard,
paid or ignored opt-outs; machine-harvested lists; indefinite consent with no
reconfirmation; personalising marketing on personal data with no separate PIPA consent.

**Enforcement.** The KCC/KISA can impose penalty surcharges and corrective measures for
illegal advertising transmission; the PIPC enforces the personal-data consent duty.

---

## Watch item — tighter spam surcharges (2026)

Korea has tightened the sanctions around illegal advertising transmission, including a
new **Article 50-9**-type penalty-surcharge mechanism tied to a share of revenue
(reported in draft/commentary as up to ~6%), with changes taking effect in **2026**.
Status and the exact surcharge base were **not confirmed against the primary statute**
this session — treat the figure as unverified and confirm with the KCC/KISA before
relying on it.

---

## Sources

- Network Act — title/text (KLRI): https://elaw.klri.re.kr/eng_service/lawViewTitle.do?hseq=55570
- Korea Law Information Center (English statutes): https://www.law.go.kr/
- PIPC (English, for the PIPA marketing-consent duty): https://www.pipc.go.kr/eng/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| EM-01 | Prior opt-in to commercial ads | Network Act Art 50(1) | live | hard |
| EM-02 | Existing-customer soft opt-in limits | Network Act Art 50(1) proviso | live | indicator |
| EM-03 | Night-time separate consent | Network Act Art 50(3) | live | hard |
| EM-04 | Advertisement labelling + sender identity | Network Act Art 50(4) | live | hard |
| EM-05 | Free, effective opt-out | Network Act Art 50(2)/(6) | live | hard |
| EM-06 | Anti-evasion + no auto-harvested contacts | Network Act Art 50(5) | live | indicator |
| EM-07 | Periodic (2-year) consent reconfirmation | Network Act Art 50(8) | live | indicator |
| EM-08 | Separate PIPA marketing consent | PIPA Art 22(4) | 2023-09-15 | hard |

**Article 50(1)-(8)** — the opt-in, the existing-customer exception, the night-time
**9 p.m. to 8 a.m.** separate consent (hours stated in the Act), the sender-identity +
opt-out contents, the no-sending-after-refusal and no-cost rules, the Art 50(5)
anti-evasion prohibitions, and the periodic-reconfirmation duty — were **verified on
2026-12-01** against the Network Act English text on `elaw.klri.re.kr`. Two items sit in
the **Enforcement Decree, not the Act body**, and were **not** re-read: the **"(광고)"
ad-label** (EM-04) and the **exact reconfirmation interval** (EM-07, commonly 2 years).
PIPA Art 22(4) (EM-08) is verified in substance via PIPC summaries, with the article
number from recall. Confirm the Decree items on `law.go.kr`.

---

Not legal advice — verify with counsel.
