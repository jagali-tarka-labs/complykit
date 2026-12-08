# complykit

**A machine-readable digital-business compliance checklist for 16 jurisdictions — plus a 208-country privacy-law index.**

Every law a website, app, or SaaS platform touches in a market, turned into a stable-ID check that names the statute, the exact test that trips it, the severity, the enforcement date, and a source. **835 checks across 16 deep jurisdictions**, and a **208-row index** of data-protection law for essentially every country on earth. Built from a real reverse-engineering audit, generalized so it runs on any storefront, anywhere.

> ⚖️ **Not legal advice.** This is general compliance information — a way to find gaps faster and brief counsel better, not a substitute for a lawyer. Every check is a flag to verify against the current law and your facts. See [`DISCLAIMER.md`](DISCLAIMER.md).

[![validate-checks](https://github.com/jagali-tarka-labs/complykit/actions/workflows/validate.yml/badge.svg)](https://github.com/jagali-tarka-labs/complykit/actions/workflows/validate.yml)

**▶ [Explore all 835 checks + the 208-country privacy map, in your browser →](https://jagali-tarka-labs.github.io/complykit/)** (no install; filter, search, and screen your own policy text)

---

## Coverage

### Deep packs — 835 checks, 16 jurisdictions

Each is a full set of checks across that market's core digital-business law (data protection, consumer/e-commerce, advertising/dark patterns, marketing, accessibility, platform policy, and sector/tax where relevant).

| Jurisdiction | Checks | Anchor laws |
|---|---:|---|
| 🇮🇳 India `IN` | 140 | DPDP Act 2023 + Rules 2025 · CPA + E-Commerce Rules · BIS/HUID · GST · RBI |
| 🇬🇧 United Kingdom `UK` | 68 | UK GDPR/DPA 2018 · PECR · CRA + DMCCA 2024 · Online Safety Act · CAP |
| 🇪🇺 European Union `EU` | 65 | GDPR · ePrivacy · Consumer Rights + Omnibus · DSA · UCPD · EAA |
| 🇺🇸 United States `US` | 47 | CCPA/CPRA + state laws · FTC/ROSCA · Endorsement Guides · ADA · PCI/TCPA |
| 🇦🇺 Australia `AU` | 45 | Privacy Act + APPs · ACL · Spam Act · AANA · DDA |
| 🇨🇳 China `CN` | 45 | PIPL · DSL/CSL · E-Commerce Law · Advertising Law · algorithm rules |
| 🇲🇽 Mexico `MX` | 45 | new LFPDPPP 2025 (SABG) · LFPC + art.76 Bis · LIVA digital tax |
| 🇮🇩 Indonesia `ID` | 44 | PDP Law (UU 27/2022) · EIT/PSE registration · e-commerce |
| 🇯🇵 Japan `JP` | 44 | APPI · SCTA · stealth-marketing ban · disability-accommodation duty |
| 🇿🇦 South Africa `ZA` | 44 | POPIA · ECTA/CPA · ARB · PEPUDA |
| 🇧🇷 Brazil `BR` | 43 | LGPD · CDC + e-commerce decree · Marco Civil · LBI |
| 🇨🇦 Canada `CA` | 43 | PIPEDA + Quebec Law 25 · CASL · Competition Act · AODA |
| 🇨🇭 Switzerland `CH` | 43 | revFADP · UWG · price-indication ordinance |
| 🇸🇬 Singapore `SG` | 42 | PDPA · CPFTA · Spam Control · OSA/OCHA · ASAS |
| 🇰🇷 South Korea `KR` | 40 | PIPA · E-Commerce Act · Network Act · FLAA · KWCAG |
| 🇦🇪 UAE `AE` | 37 | federal PDPL + DIFC/ADGM · CPL · TDRA · Cybercrime Law |

Severity across all deep checks: **20 critical · 345 high · 372 medium · 98 low.** Each check is typed `hard` (a clear, testable violation) or `indicator` (a judgement call to escalate to counsel).

### Global privacy index — 208 jurisdictions

[`data/privacy-index.yaml`](data/privacy-index.yaml) (rendered in [`docs/privacy-index.md`](docs/privacy-index.md)) is one honest row per country/territory: its data-protection law, regulator, in-force date, and GDPR-model relationship. **143 have an operative comprehensive law; 59 have none/draft/sectoral** — and where a country has no law, the row says so (`status: none`) rather than inventing one. This is your near-global coverage on the privacy axis without fabricating 165 fake deep packs.

## Why it exists

A reverse-engineering audit of one Indian jeweller's storefront (running on a white-label SaaS) found ~15 compliance defects — a blank GSTIN while charging GST, no grievance officer, a privacy policy that never heard of the DPDP Act, shipping badges contradicting the shipping policy. Those were the *template's* defects, shipped to every tenant. This kit generalizes that one audit into a sourced, dated, multi-jurisdiction checklist. Worked example: [`examples/jeweller-storefront.md`](examples/jeweller-storefront.md).

## Quickstart

```bash
python3 -m venv .venv && source .venv/bin/activate   # recommended (avoids PEP 668 on recent Python)
pip install -r tools/requirements.txt

python3 tools/validate.py validate              # schema + per-jurisdiction unique-ID check (CI runs this)
python3 tools/validate.py stats                 # counts by jurisdiction, domain, severity
python3 tools/validate.py checklist --format md > CHECKLIST.md   # runnable checklist, grouped by jurisdiction
python3 tools/validate.py checklist --format json               # machine-readable
```

A check:

```yaml
- id: DP-01
  domain: data-protection
  jurisdiction: IN
  title: Privacy policy reflects the DPDP Act 2023, not only the IT Act
  requirement: A data fiduciary must give a DPDP notice (purpose, rights, withdrawal, grievance).
  test: FAIL if the policy cites only the IT Act / SPDI and omits DPDP consent basis and a data-protection contact.
  statute: Digital Personal Data Protection Act, 2023
  severity: high
  enforceable_from: "2027-05-13"
  type: hard
  sources: [ ... ]
  verification: "verified 2026-12-01 (Rules notified Nov 2025, duties phased to ~May 2027)"
```

## Verification status — read this

Every check carries a `verification` field recording exactly what was confirmed, against which source, and when. **As of 2026-12-07: 615 of 835 checks are `verified` against primary or official text** — the Act, the Gazette/GSR, the regulator's own page, or an official translation, each read with a pinpoint citation. **160 are `partly`** (the substance was confirmed from a reliable secondary source — a regulator summary or explainer, an official-language compendium, or law-firm analysis — but the exact provision was not read in primary text, or the hook was read in primary text while a sub-provision / piece of guidance / not-yet-in-force amendment was not). **60 remain `unverified`**, from two distinct causes: **27** because the official source is currently unreachable (Mexico's *diputados* and Indonesia's *peraturan* portals, plus 4 Indian subordinate-rule portals — see the **Deferred** table in [`VERIFICATION.md`](VERIFICATION.md)); and **33** (all Canada checks and several Australia checks) where the statute is live and the rule well-established but the provision text has **not yet been read against primary source** — those are honest to-dos, reachable and simply not done, not findings.

Two honest caveats: six Mexico privacy checks (`DP-02/06/07/10`, `EM-05/06`) still cite the **repealed 2010 LFPDPPP**; re-mapping them to the 2025 Act is pending while *diputados* is unreachable. And `verified` means *the cited provision was read in primary/official text* — still verify it against the current text for your own facts. **Treat `unverified`/`partly` as leads to confirm, and verify every `enforceable_from` date against the current Gazette/official text before relying on it.** Dates move fast — the repo is a starting map, not a compliance certificate.

## Freshness & updates

A compliance dataset rots: a check accurate today is wrong once a law's date passes and nobody re-reads it (dates here cluster in 2026-2027). `tools/freshness.py` detects what needs attention — checks whose `enforceable_from` date has **passed**, is **upcoming** (≤60 days), is **unverified**, or is **stale** (verified >180 days ago):

```bash
python3 tools/freshness.py report      # grouped, human-readable
python3 tools/freshness.py json        # machine-readable
```

`.github/workflows/freshness.yml` runs this monthly and posts the flagged set to one living tracking issue. **The one rule: auto-detect, human-confirm — nothing automated ever edits a check's legal content.** Cadence, verification states, and how to clear an `unverified` check are in [`VERIFICATION.md`](VERIFICATION.md).

## Run it as a Claude skill

[`skill/`](skill/) is a portable [Claude Code](https://claude.com/claude-code) skill (`india-legal-review`) that drives the India checklist against a live site or app. The same pattern extends to other jurisdictions. Copy `skill/` into `~/.claude/skills/`.

## Policy templates

[`templates/`](templates/) has India-focused fill-in policy skeletons (privacy, terms, refund, shipping, grievance officer) tied to the statutes they satisfy. Other jurisdictions' templates are a good first contribution.

## What changed in 2024–26 (highlights the build verified)

- **India** — DPDP Rules notified Nov 2025 (duties ~May 2027); CP E-Commerce Amendment 2026 (dark-pattern self-audit, GSTIN duty, eff. Jan 2027); IT Rules takedown cut 36h→3h.
- **UK** — DMCCA 2024 consumer regime + fake-review/drip-pricing ban live 6 Apr 2025; DUAA 2025 staged.
- **EU** — EAA accessibility in force 28 Jun 2025; AI Act Art 50 transparency from Aug 2026; Omnibus/greenwashing directives.
- **US** — FTC Click-to-Cancel rule **vacated** Jul 2025; junk-fees rule live but narrow; ADA Title II web deadlines 2027–28.
- **Mexico** — INAI abolished (Dec 2024); brand-new LFPDPPP in force 21 Mar 2025 under the SABG.
- **China** — cross-border data relaxation (Mar 2024); AI content-labelling from Sep 2025.
- **Australia** — statutory privacy tort live Jun 2025; automated-decision transparency Dec 2026; Unfair Trading Practices Act from Jul 2027.

(See each `docs/<cc>/` guide for the full, sourced detail.)

## Repo layout

```
checks/<cc>/     835 checks, one YAML per domain per jurisdiction  (source of truth)
docs/<cc>/       human-readable guide per domain
data/            privacy-index.yaml — 208-country data-protection index
templates/       fill-in policy skeletons (India)
skill/           portable Claude "india-legal-review" skill
examples/        worked example (the jeweller-storefront audit)
tools/           schema.json + validate.py
.github/         CI that validates every push
```

## Contributing

PRs that add a jurisdiction, add a check, **verify an `unverified` check against primary text**, or update an enforcement date are the most valuable thing you can send — see [`CONTRIBUTING.md`](CONTRIBUTING.md). The rule is **cite or cut, and date everything.** CI blocks a PR whose checks don't validate.

## License

[MIT](LICENSE). Use it, fork it, build a product on it. The compliance content is information, not advice.
