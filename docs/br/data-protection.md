# Data Protection & Privacy — Brazil (BR) compliance guide

This domain covers how a Brazil-facing website, app or platform must handle personal
data under the **Lei Geral de Proteção de Dados Pessoais — Lei nº 13.709/2018
(LGPD)**. The LGPD's substantive duties have applied since **18 September 2020**
(publication of Lei nº 14.058/2020, which dropped the proposed delay), and its
**administrative sanctions (Arts 52–54) since 1 August 2021** (LGPD Art 65, I‑A), so
every duty here is **live today**. The regulator is the **ANPD — Autoridade Nacional
de Proteção de Dados**.

Checks for this domain live in `checks/br/data-protection.yaml` (IDs `DP-01`–`DP-10`).

> **Scope note.** The LGPD applies (Art 3) where processing happens in Brazil, where
> its purpose is to offer goods/services to or process data of people in Brazil, or
> where the data was collected in Brazil — so a foreign operator targeting Brazilian
> users is in scope. Small-sized agents (*agentes de tratamento de pequeno porte*)
> get a lighter regime under **Resolução CD/ANPD nº 2/2022**, but are not exempt from
> the core duties.

---

## What the LGPD requires

- **Legal basis (Art 7; Art 11 for sensitive data).** Every purpose needs a
  *hipótese legal* — consent, legal/regulatory obligation, contract, legitimate
  interest, credit protection, etc. Sensitive data needs an Art 11 basis. → `DP-01`.
- **Transparency (Art 9; Art 6, VI).** Before consent the data subject is entitled to
  clear, conspicuous information on the purpose, form and duration of processing, the
  controller's identity/contact, data sharing, and their rights. → `DP-02`.
- **Valid consent (Arts 5 XII, 8).** Where consent is the basis it must be free,
  informed, unambiguous and specific; generic authorisations are void (Art 8 §4) and
  consent is withdrawable by an easy, free procedure (Art 8 §5; Art 18, IX). → `DP-03`.
- **Data-subject rights (Art 18).** Confirmation, access, correction, anonymisation/
  blocking/deletion, portability, deletion of consent-based data, information on
  sharing, and consent withdrawal — free of charge. → `DP-04`.
- **Encarregado / DPO (Art 41).** The controller must appoint and **publicly name** a
  data-protection officer, whose conduct is regulated by **Res CD/ANPD nº 18/2024**.
  Small agents may be exempt from *appointment* under **Res 2/2022, Art 11** but must
  still offer a communication channel. → `DP-05`.
- **Children & adolescents (Art 14).** Processed in their best interest; children's
  data needs specific, highlighted parental consent. Since **17 Mar 2026** the **ECA
  Digital (Lei nº 15.211/2025)**, enforced by the ANPD, adds age-appropriate duty-of-
  care obligations. → `DP-06`.
- **International transfers (Art 33).** Only to adequate countries or under a
  safeguard — the ANPD **standard contractual clauses (cláusulas-padrão)**, specific
  clauses, global corporate rules or seals. **Res CD/ANPD nº 19/2024** (DOU 23 Aug
  2024) regulates these; the SCC adoption window closed Aug 2025. → `DP-07`.
- **Breach communication (Art 48).** Relevant incidents must be reported to the ANPD
  and affected subjects. **Res CD/ANPD nº 15/2024** sets **3 business days** from
  confirmation (doubled for small agents). → `DP-08`.
- **Security (Arts 46–47).** Technical and administrative measures protecting data
  from unauthorised access and loss/alteration/leakage. → `DP-09`.
- **Accountability & sanctions (Arts 50, 52).** The controller must be able to
  demonstrate compliance. Breaches expose the agent to ANPD sanctions — a simple fine
  of **up to 2% of Brazilian revenue, capped at R$ 50 million per infraction**
  (Art 52, II), graded by **Res CD/ANPD nº 4/2023** (dosimetria). → `DP-10`.

**What trips a violation.** Processing with no legal basis; a notice missing purpose/
controller/sharing/retention/rights; bundled or forced consent with no easy
withdrawal; no rights channel; no publicly named encarregado (outside the small-agent
exemption); unsafeguarded transfers abroad; no breach procedure.

**Enforcement.** The ANPD. Fines up to **2% of revenue in Brazil, limited to
R$ 50,000,000 per infraction** (Art 52, II), plus publicising, blocking and deletion
of data; the dosimetry method is set by Res 4/2023.

---

## Sources

- LGPD — Lei nº 13.709/2018 (Planalto): https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm
- ANPD (regulator hub): https://www.gov.br/anpd/pt-br
- ANPD international transfers (Res 19/2024): https://www.gov.br/anpd/pt-br/assuntos/assuntos-internacionais/transferencia-internacional-de-dados/international-affairs
- ECA Digital (Lei nº 15.211/2025) in force 17 Mar 2026: https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| DP-01 | Valid legal basis per purpose | LGPD Art 7/11 | live | hard |
| DP-02 | Transparent privacy notice | LGPD Art 9 | live | hard |
| DP-03 | Consent quality + withdrawal | LGPD Art 8 / 18 IX | live | hard |
| DP-04 | Data-subject rights exercisable | LGPD Art 18 | live | hard |
| DP-05 | Encarregado (DPO) named | LGPD Art 41 / Res 2/2022 | live | hard |
| DP-06 | Children's & adolescents' data | LGPD Art 14 / ECA Digital | live | indicator |
| DP-07 | International transfers / SCCs | LGPD Art 33 / Res 19/2024 | live | indicator |
| DP-08 | Breach communication (3 days) | LGPD Art 48 / Res 15/2024 | live | indicator |
| DP-09 | Security of processing | LGPD Arts 46–47 | live | indicator |
| DP-10 | Accountability & sanctions | LGPD Arts 50, 52 / Res 4/2023 | live | indicator |

LGPD Arts 5 XII, 6 VI, 7, 8, 9, 11, 14, 18, 33, 41, 46, 48, 50, 52 and the Art 65
vigência clause (general duties from 18 Sep 2020; sanctions from 1 Aug 2021) were
**verified against the Planalto primary text on 2026-12-01**. The ANPD resolution dates
(Res 4/2023 dosimetria — later amended by CD/ANPD 23/2024 & 31/2025 per unverified
reporting; Res 15/2024 breach; Res 18/2024 encarregado; Res 19/2024 transfers), the
small-agent exemption (Res 2/2022) and the ECA Digital in-force date (17 Mar 2026) were
confirmed via official/legal reporting (secondary sources), not primary texts; each
check's `verification` field marks its basis.

---

Not legal advice — verify with counsel.
