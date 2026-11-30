# E-marketing — Japan compliance guide

This domain covers marketing-email duties for a Japan-facing service under the **Act on
Regulation of Transmission of Specified Electronic Mail (特定電子メール法)**, Act No. 26 of
2002. Japan uses an **opt-in** model: a sender may not transmit "specified electronic mail"
(email sent to advertise or promote) except to someone who **requested it or consented in
advance**, with limited exceptions.

Checks live in `checks/jp/e-marketing.yaml` (IDs `EM-01`–`EM-08`). References: the Ministry
of Internal Affairs and Communications (MIC, soumu.go.jp) and the Japan Data Communications
Association (JADAC), which run the "特定電子メール" complaint and guidance scheme.

---

## The model: opt-in, identify, let people leave

- **Opt-in (prior consent/request).** Build the marketing list from clear, specific
  consent — not pre-ticked boxes or consent bundled into unrelated terms. Keep **records**
  of who consented, when and how. → `EM-01`, `EM-02`.
- **Identify the sender.** Each message must display the **sender's name and address**. →
  `EM-03`.
- **Opt-out.** Each message must display a working **opt-out address/link**, and once a
  recipient opts out the sender must **stop**. → `EM-04`, `EM-05`.
- **No deception.** Sending with **false sender information** or fictitious addresses is
  prohibited. → `EM-06`.
- **Exceptions** (e.g. an address given during a transaction, or a business-published
  address) are narrow and must actually fit before being relied on. → `EM-07`.

A second, overlapping layer: the **Specified Commercial Transactions Act** imposes its own
email/fax-advertising opt-in on **mail-order sellers** — marketing to consumers must satisfy
**both** Acts (see `checks/jp/consumer-ecommerce.yaml`, `CP-05`). → `EM-08`.

---

## Verification note

The article map was **read from the Act's official English translation** and corrected
against it: the **opt-in** works through the consent/request carve-out in **Art 2(ii)(a)**
(the Act has **no standalone opt-in clause**); **Art 3 "Obligation of Labeling"** carries the
display duties — **sender name/address (item (ii))** and the **opt-out address (item (iii))**;
**Art 4** prohibits sending to those who refuse; **Art 5** bars fictitious addresses and
**Art 6** bars false sender information. The Act has **no consent-record article**, so the
record-keeping check (`EM-02`) rests on MIC guidance / good practice, not a statute section.
The SCTA email/fax opt-in (Arts 12-3/12-5, `EM-08`) is from recall and flagged "confirm".
Penalty figures reported in secondary sources differ (individual vs corporate) and are not
relied on here.

---

## Sources

- Act on Regulation of Transmission of Specified Electronic Mail (official translation): https://www.japaneselawtranslation.go.jp/en/laws/view/3767/en
- Ministry of Internal Affairs and Communications (MIC): https://www.soumu.go.jp/
- SCTA (email/fax opt-in, official translation): https://www.japaneselawtranslation.go.jp/en/laws/view/4302/en

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| EM-01 | Opt-in before marketing email | Specified Email Act Art 2(ii)(a) | live | hard |
| EM-02 | Records of consent kept | MIC guidance (no statute article) | live | indicator |
| EM-03 | Sender identification displayed | Specified Email Act Art 3(ii) | live | hard |
| EM-04 | Opt-out address displayed | Specified Email Act Art 3(iii) | live | hard |
| EM-05 | No email after opt-out | Specified Email Act Art 4 | live | hard |
| EM-06 | No false sender information | Specified Email Act Arts 5–6 | live | hard |
| EM-07 | Opt-in exceptions within limits | Specified Email Act Art 2(ii) + MIC Order | live | indicator |
| EM-08 | SCTA email/fax opt-in also met | SCTA Arts 12-3/12-5 | live | indicator |

The opt-in model and the Art 3/4/5/6 duties are verified against the official translation;
`EM-02` (consent records) and `EM-07` (MIC Order exceptions) and the `EM-08` SCTA
cross-reference are flagged in each check's `verification` field.

---

Not legal advice — verify with counsel.
