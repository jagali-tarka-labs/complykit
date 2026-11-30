# Advertising (Indonesia)

A field guide to the checks in [`checks/id/advertising.yaml`](../../checks/id/advertising.yaml).
It covers misleading-advertising law, the self-regulatory ethics code, and halal/health claims.
Prefix: **AD-**.

_Last reviewed: 2026-12-01._

## The legal stack

1. **Law No. 8 of 1999 on Consumer Protection ("UUPK")** — the statutory backbone. It prohibits
   **misleading advertising** (arts. 9, 10, 12, 13, 17) and makes both the business actor and the
   **advertising producer** answerable for it (art. 17 on producer conduct; art. 20 on advertiser
   responsibility, read with **Civil Code art. 1365** on unlawful acts).
2. **Etika Pariwara Indonesia (EPI)** — the **self-regulatory advertising ethics code**, administered
   by the **Indonesian Advertising Council (Dewan Periklanan Indonesia / DPI)**. It requires ads to be
   honest, decent and responsible; to be **recognisable as advertising**; to **substantiate**
   superlatives ("No. 1", "best") and testimonials; and to avoid denigration. EPI is **not a statute**
   — breaches are handled through self-regulation, so this pack treats them as **indicators**.
3. **Law No. 33 of 2014 on Halal Product Assurance ("UU JPH")** — mandatory **halal certification**
   (administered by **BPJPH**) for products traded in Indonesia, phased in. A "halal" claim or logo
   without a valid BPJPH certificate is also misleading advertising under the UUPK.

> **Two honesty caveats.** (a) The **EPI** code is well-established self-regulation, but this pass did
> not confirm it against a **primary EPI source** — AD-04, AD-05 and AD-08 are marked **unverified**
> and should be checked against the current EPI edition and DPI guidance. (b) **Sectoral** advertising
> rules (notably **BPOM** for food/drug/cosmetics/supplement claims) apply on top of the UUPK;
> AD-07 flags this but does not cite the specific BPOM regulation.

## Halal: a moving deadline

Mandatory halal certification took effect for the **first group (food & beverage) on 18 October
2024**. For later categories the timeline has shifted: October-2026 reporting pointed to a **further
extension of some categories to October 2028**. Because the sources disagree and the picture is
category-by-category, **AD-06 is an indicator** and the YAML flags the **current deadlines to verify**
against BPJPH. The constant is simple: **claim halal only with a valid BPJPH certificate.**

## The checks

| ID | Check | Type | Verified? |
|----|-------|------|-----------|
| AD-01 | No misleading or false advertising | hard | yes (UUPK 9-10) |
| AD-02 | Discount / 'free' claims are genuine | indicator | yes (UUPK 11, 13) |
| AD-03 | Advertiser answerable for its content | indicator | yes (UUPK 17, 20; CC 1365) |
| AD-04 | Follows the EPI ethics code | indicator | EPI self-reg — verify |
| AD-05 | Paid / sponsored / influencer ads disclosed | indicator | EPI + UUPK — verify |
| AD-06 | Halal claim backed by valid BPJPH certification | indicator | yes (UU 33/2014) |
| AD-07 | Regulated-product / health claims substantiated & lawful | indicator | UUPK + BPOM — verify |
| AD-08 | Comparative / testimonial advertising fair & evidenced | indicator | EPI + UUPK — verify |

Notes:

- **AD-01 is the one hard check.** Arts. 9-10 of the UUPK are the clearest statutory hook — false or
  unsubstantiable claims about price, quality, benefit, guarantee or availability. Keep substantiation
  for every material claim.
- **AD-03.** Responsibility for a misleading ad cannot be disclaimed onto the consumer, the medium,
  or (wholly) an agency/affiliate; the advertiser and the ad producer remain accountable.
- **AD-04 / AD-05 / AD-08 are EPI-anchored.** Superlatives and testimonials must be substantiated;
  paid/influencer content must be **recognisable as advertising**; comparisons must not denigrate.
  Because the anchor is self-regulation (not confirmed here from a primary EPI source), these are
  indicators for DPI/counsel review.
- **AD-06 / AD-07** bring in the sector overlays — halal (BPJPH) and regulated-product advertising
  (BPOM). Both pair the sector rule with the UUPK false-claims prohibition.

## How to run this domain

```bash
.venv/bin/python tools/validate.py validate
.venv/bin/python tools/validate.py checklist --format md > CHECKLIST.md
```

Collect the creatives and the substantiation behind each material claim; for halal and regulated
products, check the certificate/approval before accepting the claim.

## Sources

- Consumer Protection Law (misleading advertising, primary text) — [ASEAN Consumer](https://aseanconsumer.org/file/pdf_file/04%20Law-No.-8-Concerning-Consumer-Protection.pdf);
  [FAO FAOLEX](https://faolex.fao.org/docs/pdf/ins19048.pdf)
- Halal certification — [BPJPH — obligation from 18 Oct 2024](https://bpjph.halal.go.id/en/detail/phasing-period-ends-halal-certification-obligation-takes-effect-starting-october-18-2024/);
  [The Jakarta Post — some deadlines extended to 2028](https://www.thejakartapost.com/business/2026/10/19/government-extends-some-halal-certification-deadlines-to-2028)
- Regulator — Komdigi — [komdigi.go.id](https://www.komdigi.go.id)
- EPI / DPI — self-regulatory advertising code (Dewan Periklanan Indonesia); verify current edition with DPI.

---

Not legal advice — verify with counsel.
