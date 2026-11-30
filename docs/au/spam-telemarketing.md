# Spam & Telemarketing — AU compliance guide

This domain covers direct electronic and voice marketing to Australians. Two statutes
apply, both regulated by the **Australian Communications and Media Authority (ACMA)**:

- the **Spam Act 2003 (Cth)** — commercial electronic messages (email, SMS, MMS, IM);
- the **Do Not Call Register Act 2006 (Cth)** plus the **Telecommunications
  (Telemarketing and Research Calls) Industry Standard** — voice and fax
  telemarketing.

Both regimes are **live**. Checks live in `checks/au/spam-telemarketing.yaml`
(IDs `SPAM-01`–`SPAM-08`).

> Note on overlap with the Privacy Act: APP 7 restricts direct marketing **only to
> the extent the Spam Act and DNCR Act do not apply** (APP 7.8). So email/SMS
> marketing is governed by the Spam Act here; APP 7 (see
> `checks/au/data-protection.yaml`, `DP-04`) catches other direct marketing. Match
> each channel to the regime that actually governs it.

---

## The Spam Act — three rules for every commercial message

A commercial electronic message to an Australian-linked address must satisfy all
three (the "consent, identify, unsubscribe" trio):

1. **Consent (s. 16).** Send only with **express** consent or consent **reasonably
   inferred** from an existing business relationship. No harvested, bought or
   pre-ticked lists. → `SPAM-01`.
2. **Identify (s. 17).** Clearly identify the authorising business and include
   accurate contact details valid for at least 30 days. → `SPAM-02`.
3. **Unsubscribe (s. 18).** Provide a **free, functional unsubscribe**, operational
   for 30 days, and **honour it within 5 business days**. → `SPAM-03`.

Plus: no **address-harvesting** software or harvested lists (Part 3) → `SPAM-04`;
**designated commercial electronic messages** (limited exemptions) still need their
required elements → `SPAM-07`; and keep **consent records** with cross-channel
opt-out → `SPAM-08`.

---

## Telemarketing — Do Not Call Register + Industry Standard

- **Do Not Call Register (DNCR Act 2006).** Do not make unsolicited telemarketing
  calls (or marketing faxes) to numbers on the **Do Not Call Register** without
  consent or a designated exception. **Wash every call list against the DNCR** before
  a campaign. → `SPAM-05`.
- **Industry Standard.** Telemarketing calls must obey **permitted hours** (generally
  9am–8pm weekdays, 9am–5pm Saturdays, none on Sundays/public holidays), present
  **caller-line identification**, identify the caller and purpose, and **end on
  request**. → `SPAM-06`.

---

## Verification notes

Section numbers for the Spam Act (ss. 16–18) and the three-rule structure are
verified against ACMA guidance (2026-12-01). Some finer references — Schedule 1
(designated messages), Schedule 2 (meaning of consent), Part 3 (harvesting),
DNCR Act s. 11/s. 12A, and the Industry Standard clause numbers — are cited from
recall at Act/Part level and should be confirmed against the current text before
relied on.

**Sources.**
- ACMA avoid sending spam: https://www.acma.gov.au/avoid-sending-spam
- ACMA telemarketing/e-marketing common mistakes: https://www.acma.gov.au/telemarketing-and-e-marketing-common-issues-and-mistakes
- business.gov.au email/text marketing: https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages
- Do Not Call Register: https://www.donotcall.gov.au/
- Spam Act text: https://www.legislation.gov.au/C2004A01214/latest/text

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| SPAM-01 | Consent before commercial messages | Spam Act s.16 | live | hard |
| SPAM-02 | Clear sender identification | Spam Act s.17 | live | hard |
| SPAM-03 | Functional unsubscribe (5 bus. days) | Spam Act s.18 | live | hard |
| SPAM-04 | No address harvesting | Spam Act Pt 3 | live | indicator |
| SPAM-05 | Respect the Do Not Call Register | DNCR Act 2006 | live | hard |
| SPAM-06 | Call hours + caller ID | Industry Standard | live | hard |
| SPAM-07 | Designated-message elements kept | Spam Act Sch 1 | live | indicator |
| SPAM-08 | Consent records + cross-channel opt-out | Spam Act / DNCR Act | live | indicator |

---

Not legal advice — verify with counsel.
