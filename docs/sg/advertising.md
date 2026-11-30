# Advertising — Singapore compliance guide

This domain covers advertising and marketing claims aimed at Singapore consumers.
Two layers apply:

- the **Singapore Code of Advertising Practice (SCAP)** and the **ASAS Guidelines on
  Interactive Marketing Communications & Social Media (2016)**, administered by the
  **Advertising Standards Authority of Singapore (ASAS)**, a council under CASE — this
  layer is **self-regulatory (no force of law)**: ASAS can require an ad to be amended
  or withdrawn but cannot levy statutory penalties; and
- the **Consumer Protection (Fair Trading) Act 2003 (CPFTA)**, enforced by **CCCS** —
  the **legal backstop**, under which false or misleading advertising is an unfair
  practice.

Checks for this domain live in `checks/sg/advertising.yaml` (IDs `AD-01`–`AD-08`).

---

## Layer 1 — SCAP (self-regulatory)

SCAP's core principle: advertisements should be **legal, decent, honest and truthful**
and prepared with responsibility to consumers and society (→ `AD-01`). The 2016 ASAS
social-media guidelines add the key digital rule: **advertising content and
material/commercial relationships must be made clear**. An influencer or affiliate post
needs a **prominent, platform-appropriate disclosure** (e.g. `#ad` / `#sponsored`) that
is not buried in a hashtag string or behind "see more" (→ `AD-03`). A government
parliamentary reply confirms that posting sponsored content without disclosure
breaches the Code and ASAS will ask for it to be amended or removed.

SCAP also covers **genuine testimonials/reviews** (`AD-04`), **accurate price / "free"
claims** (`AD-05`), **fair comparative advertising** (`AD-07`) and **responsible
advertising to children** (`AD-08`).

**Caveat on sourcing.** The current SCAP / ASAS guideline text was not read from a
primary source during drafting, and a **2025 update to the ASAS guidelines** was
reported — so the SCAP-only checks are marked `unverified` where the precise wording
matters. Confirm the current text on **asas.org.sg**.

---

## Layer 2 — CPFTA (the enforceable backstop)

Regardless of SCAP, a **false claim or misleading representation** about goods or
services is an **unfair practice under CPFTA s. 4 and the Second Schedule**,
enforceable by CCCS. This is where real legal exposure sits, so the hard check in this
pack (`AD-02`) is anchored on the CPFTA, with `AD-04`/`AD-05` cross-referencing it for
fake reviews and misleading price/"free" claims.

**Sources.**
- ASAS: https://asas.org.sg/
- CCCS CPFTA page: https://www.ccs.gov.sg/legislation/consumer-protection-fair-trading-act
- CPFTA (SSO): https://sso.agc.gov.sg/Act/CPFTA2003
- Govt reply on sponsored-content disclosure: https://www.mddi.gov.sg/newsroom/mci-response-to-pq-on-safety-legal-nets-for-social-media/

---

## Sector overlays

Some sectors carry extra advertising controls on top of SCAP — **financial products**
(MAS "finfluencer" conduct standards), **health / therapeutic claims** (HSA),
**alcohol**, and **tobacco/vaping** (prohibited). Apply the relevant regulator's rules
where the business advertises regulated products; mark `AD-06` **N/A** otherwise.

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| AD-01 | Legal, decent, honest, truthful | SCAP | live | indicator |
| AD-02 | No false/misleading claims | CPFTA s.4 | live | hard |
| AD-03 | Influencer / sponsored disclosure | ASAS social-media guidelines | live | indicator |
| AD-04 | Genuine testimonials & reviews | CPFTA + SCAP | live | indicator |
| AD-05 | Accurate price / "free" claims | CPFTA + SCAP | live | indicator |
| AD-06 | Sector-restricted advertising | sector regimes + SCAP | live | indicator |
| AD-07 | Fair comparative advertising | SCAP + CPFTA | live | indicator |
| AD-08 | Responsible advertising to children | SCAP | live | indicator |

Only `AD-02` is a hard, statute-backed check; the rest are self-regulatory or
guidance-based `indicator`s that flag issues for counsel.

---

Not legal advice — verify with counsel.
