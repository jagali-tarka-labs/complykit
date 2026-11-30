# Internet / Platform — Brazil (BR) compliance guide

This domain covers the civil framework for internet use in Brazil under the **Marco
Civil da Internet — Lei nº 12.965/2014**, in force since 2014 and therefore **live
today**. It sets user rights, data and log-retention rules, and the baseline
civil-liability regime for internet application providers. It operates alongside the
LGPD (see `docs/br/data-protection.md`).

Checks for this domain live in `checks/br/internet.yaml` (IDs `MCI-01`–`MCI-08`).

> **Scope note.** The Marco Civil distinguishes **connection providers** (which keep
> *registros de conexão*) from **application providers** (websites/apps, which may
> keep *registros de acesso a aplicações*). Most e-commerce and content operators are
> application providers; the connection-log duty (`MCI-03`) falls on ISP-type
> operators and is marked N/A for ordinary sites.

---

## What the Marco Civil requires

- **Clear terms and data information (Art 7, VI & VIII).** Users are guaranteed clear,
  complete information in service contracts and on how their personal data and access
  records are collected, used, stored, treated and protected. → `MCI-01`.
- **Express, highlighted consent (Art 7, IX).** Consent to collection, use, storage
  and treatment of personal data must be express and highlighted from other clauses —
  reinforcing the LGPD consent rules. → `MCI-02`.
- **Connection-log retention (Art 13).** Autonomous-system administrators keep
  connection records confidential and secure for **one year**. → `MCI-03`.
- **Application-log retention (Art 15).** Application providers organised as legal
  entities keep access records confidential and secure for **six months**. → `MCI-04`.
- **No excessive retention (Art 16).** No logging of a user's access to *other*
  applications without prior consent, and no storing of personal data excessive to
  the consented purpose. → `MCI-05`.
- **Log confidentiality (Art 10; Arts 13/15).** Stored records are kept confidential
  and disclosed to third parties only on free, express consent or legal/judicial
  requirement. → `MCI-06`.
- **Third-party-content liability (Art 19).** An application provider is civilly
  liable for third-party content only after failing to comply with a **specific court
  order**. See the enforcement note below. → `MCI-07`.
- **Brazilian law applies (Art 11).** Data collected/processed in Brazil is subject to
  Brazilian law and to privacy, data-protection and confidentiality rights, even where
  activity occurs abroad. → `MCI-08`.

**What trips a violation.** No accessible terms or data policy; data-consent buried in
general terms; connection/application logs kept with no retention discipline or beyond
purpose without a basis; records shared with ad-partners absent consent or court order;
no mechanism at all to act on reports of unlawful user content.

**Enforcement.** Courts (civil liability and injunctions), plus the ANPD/consumer
authorities for the data-protection and consumer overlaps. The law has no single
regulator fining under its own terms; liability is adjudicated case by case.

---

## Watch item — STF ruling on Art 19 (2025)

In **June 2025** the Supremo Tribunal Federal (STF), judging **Tema 987 together with
Tema 533**, held **Art 19 partially unconstitutional**. The court replaced the prior
"court-order-only" rule for platform liability with a graded regime: platforms can be
liable for failing to remove certain unlawful content after an **extrajudicial
notice**, while Art 19 is preserved for crimes against honour and for private
messaging/email. The interpretation applies **until Congress updates the legislation**,
and *embargos de declaração* were pending. `MCI-07` is therefore an **indicator** —
confirm the current contours with counsel. (Status per STF/legal reporting, Dec 2026;
note one source carried a conflicting date, so re-verify the acórdão before citing a
precise date.)

---

## Sources

- Marco Civil da Internet — Lei nº 12.965/2014 (Planalto): https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm
- STF — platform-liability ruling (Tema 987/533): https://noticias.stf.jus.br/postsnoticias/stf-define-parametros-para-responsabilizacao-de-plataformas-por-conteudos-de-terceiros

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| MCI-01 | Clear terms + data information | MCI Art 7 VI/VIII | live | hard |
| MCI-02 | Express consent for data | MCI Art 7 IX | live | hard |
| MCI-03 | Connection logs kept 1 year | MCI Art 13 | live | indicator |
| MCI-04 | Application logs kept 6 months | MCI Art 15 | live | indicator |
| MCI-05 | No excessive data retention | MCI Art 16 | live | indicator |
| MCI-06 | Log confidentiality + security | MCI Arts 10/13/15 | live | indicator |
| MCI-07 | Intermediary-liability regime | MCI Art 19 / STF Tema 987 | live | indicator |
| MCI-08 | Brazilian law for BR data | MCI Art 11 | live | indicator |

Marco Civil Arts 7, 10, 11, 13 (1 year), 15 (6 months), 16 and 19 were **verified
against the Planalto primary text on 2026-12-01**; the STF Art 19 ruling (June 2025,
reported concluded 26 Jun 2025) was verified via STF/legal reporting the same day — the
STF page itself returned a bot block, so confirm the acórdão date with counsel.

---

Not legal advice — verify with counsel.
