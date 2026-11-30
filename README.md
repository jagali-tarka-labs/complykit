# india-compliance-kit

**A machine-readable compliance checklist for Indian digital businesses — websites, apps, and the SaaS platforms that host them.**

Every law an Indian online business touches, turned into 140 stable-ID checks you can run against a real site or app: each check names the statute, the exact test that trips it, the severity, the enforcement date, and a source. Built from a real white-label jeweller audit, generalized so it runs on any storefront.

> ⚖️ **Not legal advice.** This is general compliance information — a way to find gaps faster and brief counsel better, not a substitute for a lawyer. Every check is a flag to verify against the current Gazette and your facts. See [`DISCLAIMER.md`](DISCLAIMER.md).

[![validate-checks](https://github.com/OWNER/india-compliance-kit/actions/workflows/validate.yml/badge.svg)](.github/workflows/validate.yml)

---

## What's inside

140 checks across 11 domains, each a YAML record obeying [`tools/schema.json`](tools/schema.json):

| Domain | Checks | Key law |
|---|---|---|
| Data protection & privacy | 18 (`DP-`) | DPDP Act 2023 + Rules 2025 · IT Act s.43A/SPDI · Aadhaar |
| Consumer & e-commerce | 19 (`MD-`,`CP-`) | CPA 2019 · E-Commerce Rules 2020 + 2026 Amendment |
| Advertising & dark patterns | 16 (`AD-`) | CCPA Dark Patterns Guidelines 2023 · Misleading Ads 2022 |
| IT & intermediary | 12 (`IT-`) | IT Act 2000 · IT Rules 2021 + 2026 Amendment |
| Tax & GST | 12 (`TX-`) | GST Act · invoice/price display · TCS/TDS |
| Payments & RBI | 12 (`PAY-`) | RBI PA Master Direction 2025 · tokenisation · Digital Lending 2025 |
| App-store & platform | 12 (`PL-`) | Google Play / Apple account-deletion, Data safety |
| Jewellery / BIS | 12 (`JW-`) | BIS Act 2016 · HUID hallmarking · Legal Metrology |
| Accessibility | 8 (`AX-`) | RPwD Act 2016 · IS 17802 · WCAG 2.1 AA |
| Sector: food / health / edtech / deposits | 15 (`FD-`,`HL-`,`ED-`,`DEP-`) | FSSAI · Telemedicine 2020 · BUDS 2019 |
| White-label / template residue | 4 (`TM-`) | CPA 2019 quality of disclosure |

Severity spread: **8 critical · 61 high · 59 medium · 12 low.** Checks are typed `hard` (a clear, testable violation) or `indicator` (a judgement call to escalate to counsel).

## Why it exists

A reverse-engineering audit of one jeweller's storefront (running on a white-label SaaS called SaaSGold) found ~15 compliance defects — a blank GSTIN while charging GST, no grievance officer, a privacy policy that never heard of the DPDP Act, shipping badges that contradicted the shipping policy, "92.5% hallmarked" on 22K gold. Those weren't one shop's mistakes; they were the *template's* mistakes, shipped to every tenant. This kit turns that one audit into a reusable, sourced, dated checklist. The full worked example is in [`examples/jeweller-storefront.md`](examples/jeweller-storefront.md).

## Quickstart

```bash
pip install -r tools/requirements.txt

python3 tools/validate.py validate              # schema + unique-ID check (CI runs this)
python3 tools/validate.py stats                 # counts by domain & severity
python3 tools/validate.py checklist --format md > CHECKLIST.md   # runnable checklist
python3 tools/validate.py checklist --format json               # machine-readable
```

Each check looks like:

```yaml
- id: TX-02
  title: GSTIN displayed when GST is charged
  requirement: A seller charging GST must display its GSTIN and issue tax invoices showing it.
  test: FAIL if products add GST at checkout but no GSTIN is shown on site or invoice.
  statute: CGST Act 2017 + CP (E-Commerce) Amendment Rules 2026 r.6(5)(j)
  severity: high
  enforceable_from: "live"
  type: hard
  sources: [ ... ]
  verification: "verified 2026-12-01"
```

## Run it as a Claude skill

[`skill/`](skill/) is a portable [Claude Code](https://claude.com/claude-code) skill (`india-legal-review`) that drives this checklist against a live site or app — collect inputs → mandatory-disclosures pass → per-statute pass → severity → report. Point Claude at a storefront and ask for an India compliance review. Copy `skill/` into `~/.claude/skills/india-legal-review/` to install it.

## Policy templates

[`templates/`](templates/) has fill-in skeletons (privacy, terms, refund/cancellation, shipping, grievance officer) written to satisfy the checks — placeholders in `[BRACKETS]`, each section tagged with the statute it meets. Starting structures, not finished documents.

## What changed in 2025–26 (verified against primary sources, 2026-12-01)

The agents that built this read the gazette where they could. The moving pieces:

- **DPDP Rules 2025** notified as **G.S.R. 846(E), 13 Nov 2025**. Consent-Manager rule already in force (Nov 2026); substantive data-fiduciary duties enforceable **~13 May 2027**. Until then the live privacy baseline is IT Act s.43A + SPDI Rules 2011.
- **CP (E-Commerce) Amendment Rules 2026** — effective **1 Jan 2027**: binding dark-pattern self-audit + displayed certificate, GSTIN/MSME display duty, 30-day lowest-price rule. (Rule numbers from law-firm analysis — marked "verify against Gazette".)
- **IT Rules Amendment 2026** (eff. 20 Feb 2026) cut lawful-takedown **36h → 3h**, grievance disposal **15d → 7d**, and added synthetic-content / deepfake duties.
- **Dark patterns are enforced now** — CCPA fined FirstCry ₹2 lakh (Sept 2025) for drip pricing; disclaimers didn't cure it.
- **Tax rates moved** — GST TCS now **0.5%** (Jul 2024), TDS s.194-O **0.1%** (Oct 2024, renumbered s.393 under the Income-tax Act 2025); equalisation levy abolished.
- **RBI PA Master Direction 2025** supersedes the 2020 PA/PG guidelines; Digital Lending consolidated into the **RBI (Digital Lending) Directions 2025**.
- **Draft RPwD (Amendment) Rules 2026** would make IS 17802 accessibility standards mandatory for private business on a turnover timeline — still draft.

## Repo layout

```
checks/        140 checks, one YAML file per domain  (the source of truth)
docs/          human-readable guide per domain
templates/     fill-in policy skeletons
skill/         portable Claude "india-legal-review" skill
examples/      worked example (the jeweller-storefront audit)
tools/         schema.json + validate.py
.github/       CI that validates every push
```

## Contributing

PRs that add a check, fix a statute, or update an enforcement date are welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md). The rule is **cite or cut, and date everything**. CI blocks a PR whose checks don't validate.

## License

[MIT](LICENSE). Use it, fork it, build a product on it. The compliance content is provided as information, not advice.
