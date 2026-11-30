# ePrivacy & Cookies — UK compliance guide

This domain covers cookies, similar tracking technologies and electronic direct
marketing. The governing instrument is the **Privacy and Electronic Communications
(EC Directive) Regulations 2003 (PECR)**, which sits on top of the UK GDPR consent
standard and is regulated by the ICO. PECR was **amended by the Data (Use and
Access) Act 2025 (DUAA)**.

Checks for this domain live in `checks/uk/eprivacy-cookies.yaml` (IDs `EP-01`–`EP-10`).

---

## What's live and what changed

- **PECR (live).** The cookie-consent and electronic-marketing rules have applied
  for years. Consent must meet the **UK GDPR standard** — freely given, specific,
  informed, by clear affirmative action.
- **DUAA amendments (in force; main data/PECR changes from 5 Feb 2026).** The ICO
  confirms all provisions affecting PECR are now in force. Two changes matter most:
  - **Low-risk cookie exceptions (confirmed).** The ICO's cookies guidance (updated
    7 Jul 2025 to reflect the DUAA PECR changes) lists **six** consent exceptions:
    communication, strictly necessary, **statistical purposes** (audience-measurement
    analytics), **appearance**, emergency assistance, and a simple means of
    objecting. These may be used **without consent**, subject to clear information
    and an opt-out. This does **not** exempt advertising or cross-site tracking
    cookies. → `EP-08`.
  - **Fines (reported, not yet source-confirmed here).** DUAA is widely reported to
    raise PECR penalties from the old **£500,000** cap to UK GDPR levels (up to
    **£17.5m or 4%** of global turnover); this was not confirmed on the ICO/GOV.UK
    pages fetched for this pack, so verify against the Act before relying on it. →
    `EP-09`.
  - DUAA is also reported to extend an equivalent **soft opt-in to charities** for
    non-commercial communications (not confirmed on the fetched pages — verify). →
    `EP-06`.

---

## Statute — PECR 2003 (as amended)

**Cookies & tracking.**

- **Consent before non-essential cookies (reg 6).** Strictly-necessary cookies are
  exempt; everything else (analytics beyond the DUAA low-risk exemption,
  advertising, social pixels, fingerprinting) needs prior consent. Non-essential
  tags must not fire before consent. → `EP-01`, `EP-03`.
- **Reject-all parity (ICO guidance).** A first-layer "reject all" of equal
  prominence to "accept all". This is ICO guidance rather than black-letter PECR,
  so it is an **indicator**. → `EP-02`.
- **Cookie information (reg 6(2)).** A clear cookie policy listing purposes,
  durations and third parties, matching the cookies actually set. → `EP-04`.

**Electronic marketing.**

- **Consent to market to individuals (reg 22).** Email/SMS marketing to individual
  subscribers needs prior consent, unless the soft opt-in applies. → `EP-05`.
- **Soft opt-in (reg 22(3)).** Only for existing customers, similar products,
  contact details obtained during a sale, with an opt-out at collection and in
  every message. DUAA extends an equivalent for charities. → `EP-06`.
- **Sender identity + opt-out (reg 23).** No concealed sender; a working
  unsubscribe in every message. → `EP-07`.
- **Live calls (regs 21, 21A).** Screen marketing calls against the **TPS/CTPS**
  and the firm's own do-not-call list. → `EP-10`.

**Sources.**
- ICO cookies guidance: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-cookies-and-similar-technologies/
- ICO direct-marketing guidance: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/direct-marketing-guidance/
- PECR 2003: https://www.legislation.gov.uk/uksi/2003/2426/contents
- ICO DUAA hub: https://ico.org.uk/about-the-ico/what-we-do/legislation-we-cover/data-use-and-access-act-2025/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| EP-01 | Consent before non-essential cookies | PECR reg 6 | live | hard |
| EP-02 | Reject-all parity | PECR/ICO | live | indicator |
| EP-03 | Consent free, specific, withdrawable | PECR/UK GDPR | live | hard |
| EP-04 | Cookie policy lists purposes/duration/3P | PECR reg 6(2) | live | hard |
| EP-05 | Consent to market individuals | PECR reg 22 | live | hard |
| EP-06 | Soft opt-in within strict conditions | PECR/DUAA | live | indicator |
| EP-07 | Sender ID + opt-out in every message | PECR reg 23 | live | hard |
| EP-08 | DUAA low-risk cookie exemptions scope | PECR/DUAA | 2026-02-05 | indicator |
| EP-09 | PECR fines now at UK GDPR levels | PECR/DUAA | 2026-02-05 | indicator |
| EP-10 | TPS/CTPS screening for live calls | PECR reg 21 | live | indicator |

---

Not legal advice — verify with counsel.
