# US E-commerce / Payments Compliance

Checks for United States e-commerce transaction, payment-security, and messaging obligations.
Machine-readable checks: [`checks/us/ecommerce-payments.yaml`](../../checks/us/ecommerce-payments.yaml).
ID prefix **PAY-**.

## Volatile-rule status (verified 2026-12-01)

- **TCPA "one-to-one consent" rule: VACATED.** The Eleventh Circuit, in *Insurance Marketing Coalition
  v. FCC* (**24 Jan 2025**), vacated the FCC's stricter one-to-one consent rule. The **TCPA baseline
  still applies**: prior express **written** consent for autodialed/prerecorded/AI-voice **marketing**
  calls and texts, and the **revocation-of-consent** rules (effective **11 Apr 2025**) requiring
  senders to honor opt-outs through any reasonable means. The one exception is the **"revoke-all"**
  provision (47 CFR 64.1200(a)(10)) — a revocation on one channel must also stop unrelated
  robocalls/robotexts — whose effective date the FCC delayed, most recently (order of 6 Jan 2026) to
  **31 Jan 2027**. (PAY-04.)
- **PCI DSS v4.0.1 is the active version**, and its future-dated requirements became **mandatory on 31
  Mar 2025**. PCI DSS is a **contractual** card-brand standard, not a statute (PAY-01), hence
  `indicator`.

## Checks

| ID | Obligation | Type | Authority |
|---|---|---|---|
| PAY-01 | PCI DSS: protect cardholder data | indicator | PCI DSS v4.0.1 (contractual) |
| PAY-02 | State breach-notification (all 50 states) | hard | state breach-notification statutes |
| PAY-03 | CAN-SPAM: lawful commercial email | hard | 15 U.S.C. 7701-7713; 16 CFR 316 |
| PAY-04 | TCPA: consent for marketing calls/texts + revocation | hard | 47 U.S.C. 227; 47 CFR 64.1200 |
| PAY-05 | State auto-renewal laws (CA ARL, NY, others) | hard | Cal. B&P 17600; NY GBL 527-a |
| PAY-06 | Reasonable data-security safeguards | indicator | FTC s.5; NY SHIELD; MA 201 CMR 17 |
| PAY-07 | Gift cards: no unlawful expiration/fees | indicator | CARD Act; Reg E 12 CFR 1005.20 |
| PAY-08 | Sales-tax economic nexus (post-Wayfair) | indicator | *South Dakota v. Wayfair* (2018) |
| PAY-09 | HTTPS/TLS on checkout and credential pages | hard | PCI DSS Req. 4; s.5 |
| PAY-10 | Accurate total price shown before payment | hard | FTC s.5; state laws; 16 CFR 464 |

## Notes

- **Breach notification (PAY-02).** All 50 states plus D.C. have laws; a multi-state breach triggers
  several at once, with **different** definitions of "personal information," notification windows, and
  AG-notice thresholds. Keep a response plan mapped to the states of affected residents.
- **CAN-SPAM (PAY-03).** No prior consent is needed to send commercial email, but senders must use
  truthful headers/subject lines, a valid **physical postal address**, and a working **unsubscribe**
  honored within **10 business days**.
- **TCPA (PAY-04).** The vacated one-to-one rule means a single clear consent can cover multiple
  sellers again, but the written-consent and core revocation duties remain — so STOP/opt-out handling
  and consent-capture wording are the live compliance points. The stricter "revoke-all" duty is delayed
  to **31 Jan 2027**.
- **Auto-renewal (PAY-05).** California's ARL — strengthened by **AB 2863** (applies to contracts
  entered/amended/extended on or after **1 Jul 2025**): express affirmative consent, cancel by the same
  medium used to enroll (online enroll = online cancel), free-to-pay-conversion coverage, and annual
  notices — and New York's GBL 527-a now carry the load the vacated federal Click-to-Cancel rule would
  have (see [`consumer-ftc.yaml`](../../checks/us/consumer-ftc.yaml) FTC-03).
- **Sales-tax nexus (PAY-08).** After *Wayfair*, states can require remote sellers to collect sales tax
  over an economic-nexus threshold (commonly $100k in sales or 200 transactions, but it varies).
  Registration/collection is a tax-advisor question, hence `indicator`.

## Sources

- PCI Security Standards Council: <https://www.pcisecuritystandards.org/>
- PCI DSS v4.0.1 (published): <https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1>
- NCSL — security breach notification laws: <https://www.ncsl.org/technology-and-communication/security-breach-notification-laws>
- California AG — breach reporting: <https://oag.ca.gov/privacy/databreach/reporting>
- FTC — CAN-SPAM compliance guide: <https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business>
- FCC — telemarketing and robocalls: <https://www.fcc.gov/general/telemarketing-and-robocalls>
- California AG — consumers (auto-renewal): <https://oag.ca.gov/consumers>
- FTC — data security: <https://www.ftc.gov/business-guidance/privacy-security/data-security>
- CFPB — Regulation E s.1005.20 (gift cards): <https://www.consumerfinance.gov/rules-policy/regulations/1005/20/>
- *South Dakota v. Wayfair, Inc.* (2018): <https://www.supremecourt.gov/opinions/17pdf/17-494_j4el.pdf>

Confirm current TCPA/PCI status and your state-by-state obligations against primary sources before
relying on them.

Not legal advice — verify with counsel.
