# Advertising & Marketing — EU compliance guide

This domain covers fair-marketing law and the new AI-transparency duties for
advertising. Three instruments matter:

- **Unfair Commercial Practices Directive 2005/29/EC (UCPD)** — a **Directive**, via
  national law; the general misleading/aggressive tests plus a **per-se blacklist in
  Annex I**. Live since 2007.
- **Directive (EU) 2024/825 ("Empowering consumers for the green transition")** —
  amends the UCPD/CRD with greenwashing rules; transposition **27 March 2026**,
  national measures **apply from 27 September 2026** (with no transition period).
- **AI Act — Regulation (EU) 2024/1689** — a **Regulation**; the **Article 50**
  transparency duties (AI chatbots, synthetic-content marking, deepfakes) **apply
  from 2 August 2026**.

Checks for this domain live in `checks/eu/advertising.yaml` (IDs `AD-01`–`AD-10`).

---

## Unfair Commercial Practices Directive

- **Misleading actions (Art 6).** False or deceptive information on any material
  point that would move the average consumer's decision. → `AD-01`.
- **Misleading omissions (Art 7).** Hiding material information; in an invitation to
  purchase, the Art 7(4) list (characteristics, identity, tax-inclusive price,
  delivery, withdrawal) must be present. → `AD-02`.
- **Aggressive practices (Arts 8–9).** Harassment, coercion or undue influence that
  impairs free choice. → `AD-03`.
- **Annex I blacklist.** Practices banned in **all** circumstances — false
  closing-down/limited-time claims, bait advertising, false "free", fake trust
  marks, false scarcity countdowns, and, post-Omnibus, **fake reviews and undisclosed
  paid ranking**. No case-by-case test; presence is the violation. → `AD-04`.
- **Identifiable advertising (Annex I No 11; e-Commerce Art 6).** Paid content dressed
  as independent editorial (advertorial) is blacklisted; commercial communications
  must be identifiable. → `AD-05`.
- **Influencer/affiliate disclosure.** Paid or gifted promotion must disclose the
  commercial relationship clearly and up-front — undisclosed influencer marketing is
  a misleading omission / advertorial. → `AD-06`.
- **Comparative advertising (Dir 2006/114/EC Art 4).** Allowed only if non-misleading,
  objective, on like-for-like products, and not denigrating or exploiting a
  competitor's mark. → `AD-10`.

## Greenwashing — Directive (EU) 2024/825

Generic environmental claims ("eco-friendly", "green", "climate neutral") without
recognised excellent performance are banned, as are self-made sustainability labels
not backed by certification and unverifiable future-performance pledges. National
measures **apply from 27 September 2026** — several Member States were still
transposing late in 2026, so the precise national text may lag. → `AD-07`.

## AI Act Article 50 — transparency (from 2 August 2026)

The Commission's own guidance pins the paragraphs:

- **Art 50(1) — chatbots.** Providers must design AI systems that interact with
  people so users are informed they are dealing with AI, unless obvious. → `AD-08`.
- **Art 50(2) — synthetic-content marking.** Providers of generative AI must mark
  audio/image/video/text outputs in a machine-readable, detectable way. Systems
  already on the market before 2 Aug 2026 have until **2 December 2026** for this
  marking duty. → `AD-09`.
- **Art 50(3) — emotion recognition / biometric categorisation.** Deployers inform
  exposed persons (noted for completeness; narrower relevance to ordinary ads).
- **Art 50(4) — deepfakes and public-interest AI text.** Deployers must disclose
  deepfakes and label AI-generated text published to inform the public. → `AD-09`.

**What trips a violation.** False/unqualified claims; hidden material information;
high-pressure tactics; any Annex I practice (fake countdowns, fake reviews, bogus
trust marks); undisclosed sponsored/influencer content; generic green claims; an AI
chatbot posing as human; unlabelled deepfake or AI-generated marketing media.

**Enforcement.** National consumer authorities (UCPD/greenwashing, under the CPC
Regulation) and national AI-Act market-surveillance authorities; AI Act fines for
Art 50 breaches run up to **EUR 15 million or 3% of worldwide annual turnover**.

---

## Sources

- UCPD 2005/29/EC: https://eur-lex.europa.eu/eli/dir/2005/29/oj
- Directive (EU) 2024/825 (empowering consumers / greenwashing): https://eur-lex.europa.eu/eli/dir/2024/825/oj
- AI Act — Regulation (EU) 2024/1689: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- EC FAQ — transparency obligations under Article 50 AI Act: https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act
- Misleading & Comparative Advertising Directive 2006/114/EC: https://eur-lex.europa.eu/eli/dir/2006/114/oj

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| AD-01 | No misleading actions | UCPD Art 6 | live | hard |
| AD-02 | No misleading omissions | UCPD Art 7 | live | hard |
| AD-03 | No aggressive practices | UCPD Arts 8–9 | live | indicator |
| AD-04 | No Annex I blacklisted practice | UCPD Annex I | live | hard |
| AD-05 | Advertising identifiable | UCPD/e-Commerce | live | hard |
| AD-06 | Influencer disclosure | UCPD Art 7(2) | live | indicator |
| AD-07 | No greenwashing | Dir 2024/825 | 2026-09-27 | indicator |
| AD-08 | AI chatbot disclosure | AI Act Art 50(1) | 2026-08-02 | hard |
| AD-09 | AI/synthetic media marking + deepfake disclosure | AI Act Art 50(2)/(4) | 2026-08-02 | indicator |
| AD-10 | Comparative advertising conditions | Dir 2006/114 Art 4 | live | indicator |

The greenwashing date (27 Sep 2026) and the AI Act Art 50 paragraphs and dates
(2 Aug 2026, with the 2 Dec 2026 marking grace period for pre-existing systems) were
**verified 2026-12-01** — the former by web search, the latter by fetching the
Commission's Art 50 FAQ. The UCPD fake-review (Annex I 23b–23c) and paid-ranking
(Annex I 11a) points were **confirmed against Directive (EU) 2019/2161 on EUR-Lex**.
The general UCPD Art 6–9 and Annex I "No 11" advertorial numbers (AD-01–03, 05, 06)
and Dir 2006/114 Art 4 (AD-10) are from recall — confirm on EUR-Lex; each check's
`verification` field marks this.

---

Not legal advice — verify with counsel.
