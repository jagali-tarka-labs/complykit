# Spam & Unsolicited Messages — Singapore compliance guide

This domain covers marketing to Singapore recipients, under two regimes:

- the **Spam Control Act 2007 (SCA)** — an **opt-out** regime for unsolicited
  commercial **electronic** messages (email, SMS, MMS) sent **in bulk**; and
- the **Personal Data Protection Act 2012 Do Not Call (DNC) provisions** — for
  **telemarketing** (voice calls, texts, faxes) to Singapore **telephone numbers**.

Checks for this domain live in `checks/sg/spam.yaml` (IDs `SPAM-01`–`SPAM-07`).

---

## Statute 1 — Spam Control Act 2007 (opt-out, bulk)

Singapore chose an **opt-out** model: the Act controls (rather than prohibits) spam.
Its requirements attach to **unsolicited commercial electronic messages sent in
bulk**. In practice a compliant bulk commercial message must:

- include a **working unsubscribe facility** and stop sending after opt-out
  (→ `SPAM-01`);
- carry the prescribed **"<ADV>" subject marking** and **no false/misleading header**
  (→ `SPAM-02`);
- identify the sender with **accurate contact details** (→ `SPAM-03`);
- not be sent to lists built by **dictionary attacks or address harvesting**
  (→ `SPAM-04`).

**Note on primary sourcing.** The SCA text on SSO
(https://sso.agc.gov.sg/Act/SCA2007) blocked automated retrieval during drafting, and
the IMDA best-practices page returned only navigation. The **"<ADV>" subject-marking**
rule in `SPAM-02` is from general knowledge of the Act — **not** read from a primary or
PDPC/IMDA source — and is flagged `unverified` pending confirmation against the Act's
**Second Schedule**; this pack states **no numeric bulk-threshold figures**. The
unsubscribe-facility duty (`SPAM-01`) is corroborated by PDPC/academic sources; the
sender-identification duty (`SPAM-03`) is standard but likewise unconfirmed from
primary text.

**Sources.**
- Spam Control Act 2007 (SSO): https://sso.agc.gov.sg/Act/SCA2007
- IMDA best practices for organisations: https://imda.gov.sg/infocomm-regulation-and-guides/unsolicited-communications/best-practices-for-organisations

---

## Statute 2 — PDPA Do Not Call provisions (telemarketing)

Before sending a **"specified message"** (telemarketing call, text or fax) to a
Singapore telephone number, an organisation must **check the DNC register** and not
send unless the number is unlisted or the user gave **clear and unambiguous consent**
(**s. 43**). Messages must identify the sender and must not conceal the calling line
identity. → `SPAM-05`. A **consent-seeking message is itself a specified message**, and
vague wording ("for marketing purposes") is not specific enough → `SPAM-06`.

Across both regimes, honour opt-outs and consent withdrawals and keep an internal
**suppression list** so a later campaign does not re-message someone who opted out
(→ `SPAM-07`; PDPA withdrawal of consent is s. 16).

**Sources.**
- PDPC Advisory Guidelines on the DNC Provisions: https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/Advisory-Guidelines-on-the-DNC-Provisions-1-Feb-2021.pdf
- PDPC DNC for business owners: https://pdpc.gov.sg/Overview-of-PDPA/Do-Not-Call-Registry/Business-Owner/Do-Not-Call-Registry-and-Your-Business

`SPAM-05` overlaps `DP-09` in the data-protection pack (the DNC duty is PDPA); the two
cross-reference rather than duplicate — `DP-09` frames it as a data-protection duty,
`SPAM-05` as a marketing-channel control.

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| SPAM-01 | Working unsubscribe facility | SCA 2007 | live | hard |
| SPAM-02 | `<ADV>` marking / honest header | SCA 2007 | live | indicator |
| SPAM-03 | Valid sender identity | SCA 2007 | live | hard |
| SPAM-04 | No harvesting / dictionary attacks | SCA 2007 | live | indicator |
| SPAM-05 | DNC check before telemarketing | PDPA s.43 | live | hard |
| SPAM-06 | Consent message itself complies | PDPA DNC | live | indicator |
| SPAM-07 | Suppression list honoured | SCA + PDPA | live | indicator |

---

Not legal advice — verify with counsel.
