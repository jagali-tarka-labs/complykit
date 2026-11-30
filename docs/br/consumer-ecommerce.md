# Consumer & E-commerce — Brazil (BR) compliance guide

This domain covers what a Brazil-facing online store must do under the **Código de
Defesa do Consumidor — Lei nº 8.078/1990 (CDC)** and the **e-commerce decree,
Decreto nº 7.962/2013**, which regulates distance contracting under the CDC. Both are
**live today**.

Checks for this domain live in `checks/br/consumer-ecommerce.yaml` (IDs `CP-01`–`CP-09`).

> **Scope note.** The CDC applies to any consumer relationship with a consumer in
> Brazil; the decree's three pillars are **clear information about product and
> supplier, facilitated customer service, and respect for the right of regret**
> (Decreto 7.962, Art 1). The newer SAC Decree nº 11.034/2022 (replacing Dec
> 6.523/2008) governs customer service for **federally-regulated sectors** (telecoms,
> banking, airlines, health plans, energy); **general e-commerce** customer service
> runs on Decreto 7.962 Art 4.

---

## What the law requires

- **Supplier identity (Decreto 7.962, Art 2, I–II).** Prominently show the corporate
  name and the **CNPJ/CPF** (registration number in the Finance Ministry registries),
  plus a physical and electronic address. → `CP-01`.
- **Pre-contract information (Art 2, III–V; CDC Art 31).** Essential product
  characteristics and risks, itemised add-on costs (delivery, insurance), full offer
  and payment terms — correct, clear, prominent, in Portuguese. → `CP-02`.
- **Right of regret (CDC Art 49; Decreto 7.962, Art 5).** For distance purchases the
  consumer may withdraw within **7 days** of signing or receipt, with no reason, and
  amounts paid are refunded **immediately** and monetarily updated; the supplier must
  clearly inform the means to exercise it. → `CP-03`.
- **Regret mechanism (Art 5 §§1–4).** Exercisable through the **same tool** used to
  buy; it ends accessory contracts at no cost; the supplier must immediately notify
  the card issuer to reverse the charge and send an immediate receipt. → `CP-04`.
- **Electronic SAC (Art 4, V–VI + sole paragraph).** Maintain an effective electronic
  service channel covering doubts, complaints and **cancellation**, confirm receipt
  immediately on the same channel, and answer within **5 days**. → `CP-05`.
- **Contracting flow (Art 4, I–IV).** Prior contract summary highlighting
  rights-limiting clauses, tools to correct input errors, immediate confirmation of
  acceptance, and a **retainable** contract/order record. → `CP-06`.
- **Honest, binding offers (CDC Arts 30, 35, 37).** Precise advertising binds the
  supplier and forms part of the contract; misleading/abusive advertising is banned;
  a refused offer gives the consumer performance, a substitute, or rescission with
  refund. → `CP-07`.
- **Marketplace / group-buy duties (Decreto 7.962, Art 3).** Surface the real seller's
  identity (CNPJ) per listing and, for collective offers, the minimum quantity and
  validity window. → `CP-08`.
- **Payment & data security (Art 4, VII).** Effective security mechanisms for payment
  and consumer data, consistent with the LGPD. → `CP-09`.

**What trips a violation.** No visible CNPJ/corporate name; hidden delivery or
mandatory fees before payment; no 7-day withdrawal, or one that is shortened,
conditioned or charged for; phone-only support with no electronic SAC or online
cancellation; advertised prices not honoured at checkout.

**Enforcement.** The Sistema Nacional de Defesa do Consumidor — PROCONs, the Senacon
(Secretaria Nacional do Consumidor), Public Prosecutors (Ministério Público) and the
courts; penalties include fines, product/offer suspension and corrective publicity.

---

## Sources

- CDC — Lei nº 8.078/1990 (Planalto): https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm
- E-commerce decree — Decreto nº 7.962/2013 (Planalto): https://www.planalto.gov.br/Ccivil_03/_Ato2011-2014/2013/Decreto/D7962.Htm
- SAC decree — Decreto nº 11.034/2022 (Planalto): https://www.planalto.gov.br/ccivil_03/_Ato2019-2022/2022/Decreto/D11034.htm

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| CP-01 | Supplier identity (name + CNPJ) | Decreto 7.962 Art 2 | live | hard |
| CP-02 | Pre-contract product/price info | Decreto 7.962 Art 2 / CDC Art 31 | live | hard |
| CP-03 | 7-day right of regret | CDC Art 49 / Decreto 7.962 Art 5 | live | hard |
| CP-04 | Self-service regret + confirmation | Decreto 7.962 Art 5 | live | hard |
| CP-05 | Electronic SAC channel | Decreto 7.962 Art 4 | live | hard |
| CP-06 | Acceptance confirmed + contract kept | Decreto 7.962 Art 4 | live | hard |
| CP-07 | Binding, non-misleading offers | CDC Arts 30/35/37 | live | indicator |
| CP-08 | Marketplace / group-buy duties | Decreto 7.962 Arts 2–3 | live | indicator |
| CP-09 | Payment & data security | Decreto 7.962 Art 4 | live | indicator |

Decreto 7.962 Arts 2, 4 and 5 and CDC Arts 30, 31, 35, 37 and 49 were **verified
against the Planalto primary text on 2026-12-01**. That Decreto 11.034/2022 replaced
Decreto 6.523/2008 for regulated sectors was confirmed by official/legal reporting
the same day.

---

Not legal advice — verify with counsel.
