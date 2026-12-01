# Changelog

## [0.3.0] — 2026-12-01
- **Freshness spine.** `tools/freshness.py` detects checks whose `enforceable_from`
  date has passed, is upcoming (≤60d), is unverified, or is stale (verified >180d
  ago). Advisory by default; `--fail-on <flag>` gates CI; `--today` for testing.
- `.github/workflows/freshness.yml` — monthly sweep posts the flagged set to one
  living tracking issue (auto-detect, human-confirm; never edits a check).
- `VERIFICATION.md` — verification states (verified/partly/unverified), what
  "verified" requires, the no-auto-edit rule, re-verification cadence, and how to
  clear an unverified check.

## [0.2.0] — 2026-12-01
- **Multi-jurisdiction.** Added a required `jurisdiction` field and namespaced
  packs under `checks/<cc>/` + `docs/<cc>/`. Validator loads recursively and
  enforces IDs unique *per jurisdiction*.
- **16 deep jurisdiction packs, 835 checks total:** IN, UK, EU, US, AU, CN, MX,
  ID, JP, ZA, BR, CA, CH, SG, KR, AE — each covering data protection, consumer/
  e-commerce, advertising/dark patterns, marketing, accessibility, and platform/
  sector/tax rules as relevant.
- **Global privacy index** (`data/privacy-index.yaml`, 208 rows) — one honest row
  per country: data-protection law, regulator, in-force date, GDPR-model. 143
  operative laws; `none`/`draft` where no law exists (no invented statutes).
- Framework verified 2026-12-01 against primary sources where reachable; each
  check's `verification` field states what was confirmed. ~150 checks are stamped
  `unverified` (recall / bot-blocked official sites) — flagged in the README.

## [0.1.0] — 2026-12-01
- Initial India-only release: 140 checks, schema + validator + CI, portable
  Claude skill, policy templates, jeweller-storefront worked example.
