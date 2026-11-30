# Consumer & E-Commerce — Canada compliance guide

This domain covers the law a Canada-facing storefront touches when it advertises
prices, makes claims, and sells at a distance. It has **two layers**:

- **Federal (LIVE):** the **Competition Act**, enforced by the **Competition
  Bureau**, which polices deceptive marketing — false or misleading
  representations, drip pricing, greenwashing, and price claims — both civilly
  (s. 74.01) and, for knowing/reckless conduct, criminally (s. 52).
- **Provincial (LIVE):** each province's **consumer-protection act**, which governs
  **internet / distance contracts** — pre-purchase disclosure, cancellation and
  chargeback rights, delivery timeframes, and negative-option billing (ON, QC, BC
  shown here).

Checks live in `checks/ca/consumer-ecommerce.yaml` (IDs `CP-01`–`CP-09`).

---

## Federal — Competition Act deceptive marketing

**The general-impression test.** A representation is judged by both its literal
meaning **and** the general impression it conveys. A technically-true claim that
leaves a misleading overall impression still breaches the Act. → `CP-01`.

**Drip pricing (LIVE since 2022-06-23).** Advertising a price that is not
attainable because of fixed, obligatory charges added later is a reviewable
deceptive practice. Only **government-imposed taxes** may be added after the
advertised price — service, booking and "processing" fees may not. This was added
by the Budget Implementation Act, 2022 and **came into effect 2022-06-23** per the
Competition Bureau; it was further clarified in 2024. → `CP-02`.

**Greenwashing (LIVE since 2024-06-20, amended 2026-03-26).** **Bill C-59** (royal
assent **2024-06-20**) added two new reviewable provisions:
- **s. 74.01(1)(b.1)** — environmental **product** claims must rest on an **adequate
  and proper test** made beforehand. → `CP-03`.
- **s. 74.01(1)(b.2)** — environmental **business / activity** claims must be
  adequately substantiated. → `CP-04`.

Then **Bill C-15** (royal assent **2026-03-26**) amended the business-claims
branch: it **removed the "internationally recognized methodology" wording** from
(b.2) — the general "adequate and proper substantiation" standard now governs — and
**removed private access to the Competition Tribunal for (b.2) business-activity
claims**. Private access remains for product claims (b.1) and for materially false
or misleading claims (s. 74.01(1)(a)). The Bureau has said it will update its
environmental-claims guidelines; **confirm the current guidance before relying on
a specific test.**

**Price claims.** "Regular/was" prices must meet the **volume or time test** (a
price at which a substantial volume sold, or that was offered in good faith for a
substantial time); fake anchors and permanent "sales" are deceptive. → `CP-05`.

**Sources.**
- Competition Bureau deceptive marketing: https://competition-bureau.canada.ca/deceptive-marketing-practices
- Bureau final guidelines on environmental claims (2025-06-05): https://www.canada.ca/en/competition-bureau/news/2025/06/competition-bureau-issues-final-guidelines-regarding-environmental-claims.html
- Bureau 2022 amendments in force: https://www.canada.ca/en/competition-bureau/news/2022/06/important-amendments-to-the-competition-act-come-into-effect.html
- Competition Act text: https://laws-lois.justice.gc.ca/eng/acts/C-34/

---

## Provincial — internet / distance contracts

Each province's consumer-protection act sets rules for contracts formed online:

- **Pre-purchase disclosure** of supplier identity, a full description, the itemised
  total price and all charges, delivery arrangements and cancellation terms, and a
  **copy of the agreement** afterward. → `CP-06`.
- **Cancellation & chargeback** rights where disclosure or delivery fails, and
  delivery timeframes (often 30 days where none is set). → `CP-07`.
- **Negative-option billing / auto-renewal** — no charging for unrequested goods;
  renewals must be clearly disclosed with easy cancellation. → `CP-08`.
- **Quebec** adds specific distance-contract rules **and** French-language
  requirements for commercial communications and contracts. → `CP-09`.

**Status note — Ontario.** The new **Consumer Protection Act, 2023** (Bill 142)
received royal assent **2023-12-06** but, as of **2026-12-01**, had **not yet been
proclaimed in force**; the live Ontario statute is still the **Consumer Protection
Act, 2002 + O. Reg. 17/05**. The checks are anchored to the live law and flagged as
`indicator`, because exact section numbers differ by province — **verify the
operative sections with counsel.**

**Sources.**
- Office of Consumer Affairs (federal portal): https://ised-isde.canada.ca/site/office-consumer-affairs/en/connected-consumer/online-shopping
- Ontario CPA 2002: https://www.ontario.ca/laws/statute/02c30
- Quebec CPA (OPC Québec): https://www.opc.gouv.qc.ca/en/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| CP-01 | No false/misleading representation | Competition Act | live | hard |
| CP-02 | All-in pricing (no drip pricing) | Competition Act | 2022-06-23 | hard |
| CP-03 | Environmental product claims tested | Competition Act (C-59) | 2024-06-20 | indicator |
| CP-04 | Environmental business claims substantiated | Competition Act (C-59/C-15) | 2024-06-20 | indicator |
| CP-05 | Genuine regular/sale price | Competition Act | live | hard |
| CP-06 | Internet-contract disclosure | Provincial CPAs | live | indicator |
| CP-07 | Cancellation & chargeback rights | Provincial CPAs | live | indicator |
| CP-08 | Negative-option / auto-renewal | Competition Act + provincial | live | indicator |
| CP-09 | Quebec distance contract + French | Quebec CPA / Charter | live | indicator |

---

Not legal advice — verify with counsel.
