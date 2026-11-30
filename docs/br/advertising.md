# Advertising — Brazil (BR) compliance guide

This domain covers advertising directed at the Brazilian market. The **statutory**
base is the **Código de Defesa do Consumidor — Lei nº 8.078/1990 (CDC)**, Arts 30–38,
which is **live today**. On top of the statute sits **self-regulation**: the **Código
Brasileiro de Autorregulamentação Publicitária** and the **CONAR Guia de Publicidade
por Influenciadores**, enforced by **CONAR** (a private body, not a state regulator).

Checks for this domain live in `checks/br/advertising.yaml` (IDs `AD-01`–`AD-08`).

> **Scope note.** CDC duties (`AD-01`, `AD-07`) carry statutory force. The influencer
> and self-regulatory checks (`AD-05`, `AD-08`) rest on CONAR, whose sanctions are
> **recommendations to alter or suspend an ad**, not statutory fines — so they are
> **indicators**, though they carry reputational and evidentiary weight and overlap
> the CDC's identification duty.

---

## What the law requires

- **Advertising is identifiable (CDC Art 36).** The consumer must *easily and
  immediately* recognise advertising as such; disguised/native advertising with no
  label breaches this. → `AD-01`.
- **No misleading advertising (CDC Art 37 §1, §3).** No wholly or partly false message,
  and no misleading by omission of essential data, about nature, characteristics,
  quality, quantity, price or origin. → `AD-02`.
- **No abusive advertising (CDC Art 37 §2).** No discriminatory advertising, none that
  incites violence, exploits fear/superstition, exploits a child's inexperience, or
  induces harmful behaviour. → `AD-03`.
- **Substantiation (CDC Art 38).** The burden of proving an advertising claim's truth
  and correctness lies with the advertiser — relevant for superlative, comparative and
  performance claims. → `AD-04`.
- **Influencer disclosure (CDC Art 36 + CONAR guide).** Paid/gifted influencer content
  must be clearly marked as advertising; the CONAR influencer guide requires explicit,
  foregrounded labels (e.g. **#publicidade / #publi**), separating advertising,
  activated messages (gifts/experiences) and spontaneous content. An updated edition
  reported in force **mid-2026** adds rules for AI-created influencers (exact date
  unconfirmed — press sources conflicted). → `AD-05`.
- **Price transparency (CDC Art 31; price-display rules).** Price information must be
  correct, clear, precise and prominent in Portuguese, with the cash total and
  instalment conditions clearly shown. → `AD-06`.
- **Binding offers (CDC Arts 30, 35).** Precise advertising binds the supplier and
  forms part of the contract; a refused offer gives the consumer performance, a
  substitute, or rescission with refund. → `AD-07`.
- **CONAR self-regulatory code (Código Brasileiro de Autorregulamentação
  Publicitária).** Truthfulness, respect, social responsibility and special care for
  ads to children, with sector annexes. → `AD-08`.

**What trips a violation.** Sponsored content dressed as editorial or organic; false
"free"/discount claims or inflated reference prices; abusive creative aimed at
children or exploiting fear; unlabelled influencer partnerships; advertised prices not
honoured at checkout; unsubstantiated superlative claims.

**Enforcement.** For the **CDC**: PROCONs, Senacon, the Ministério Público and the
courts (fines, ad suspension, corrective advertising; Art 67 even criminalises
misleading/abusive advertising). For the **code/influencer guide**: CONAR, through
recommendations to alter or suspend the ad.

---

## Sources

- CDC — Lei nº 8.078/1990 (Planalto): https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm
- CONAR — Código Brasileiro de Autorregulamentação Publicitária and influencer guide: http://www.conar.org.br

---

## Check index

| ID | Title | Basis | Live from | Type |
|----|-------|-------|-----------|------|
| AD-01 | Advertising is identifiable | CDC Art 36 | live | hard |
| AD-02 | No misleading advertising | CDC Art 37 §1 | live | indicator |
| AD-03 | No abusive advertising | CDC Art 37 §2 | live | indicator |
| AD-04 | Claims can be substantiated | CDC Art 38 | live | indicator |
| AD-05 | Influencer disclosure (#publi) | CDC Art 36 / CONAR guide | live | indicator |
| AD-06 | Price transparency | CDC Art 31 / price rules | live | indicator |
| AD-07 | Binding offers honoured | CDC Arts 30/35 | live | hard |
| AD-08 | CONAR self-regulatory code | CONAR code | live | indicator |

CDC Arts 30, 31, 35, 36, 37 and 38 were **verified against the Planalto primary text on
2026-12-01**. The CONAR influencer guide (updated edition reported in force mid-2026,
exact date unconfirmed) came from CONAR/industry press, not the primary text; **CONAR is
self-regulation, not statute**. The price-display regulations (Lei nº 10.962/2004,
Decreto nº 5.903/2006) are cited from recall and flagged in the YAML to confirm on
Planalto.

---

Not legal advice — verify with counsel.
