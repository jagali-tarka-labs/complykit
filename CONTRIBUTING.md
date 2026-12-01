# Contributing

This is a living compliance knowledge base for digital businesses across 16
jurisdictions. PRs that add checks, add a jurisdiction, correct a statute, or
update an enforcement date are welcome.

## Adding or changing a check

1. Checks live in `checks/<cc>/<domain>.yaml` (e.g. `checks/in/data-protection.yaml`)
   as a YAML list. Each check obeys `tools/schema.json` — copy the shape in
   `checks/in/_EXAMPLE.yaml`.
2. Give it a stable ID: `PREFIX-NN` (e.g. `DP-07`). **Never reuse or renumber an
   existing ID** — other docs reference them. Retire, don't recycle.
3. Fill every required field. In particular:
   - `statute` + `citation` — name the Act and the section/rule.
   - `enforceable_from` — `live` or an ISO date.
   - `type` — `hard` (clear violation) or `indicator` (flag for counsel).
   - `sources` — at least one real URL, prefer official `.gov.in` / `indiacode`.
   - `verification` — `verified YYYY-MM-DD` with what you checked.
4. If a rule number comes from secondary analysis, say so in `verification`
   ("verify against Gazette (GSR)").
5. Run the validator before you push:
   ```
   pip install -r tools/requirements.txt
   python3 tools/validate.py validate
   ```
   CI runs the same check; a failing validate blocks the PR.

## Principles

- **Cite or cut.** No check without a source.
- **Date everything.** Statutes move; an undated claim rots.
- **Flag, don't opine.** This repo points at risk; lawyers decide.
- **No scare-mongering.** Severity must match the actual statute and enforcement
  reality, not the worst thing imaginable.

## Multi-jurisdiction notes

- Checks live under `checks/<cc>/<domain>.yaml` where `<cc>` is the jurisdiction
  code (`in`, `eu`, `us`, `uk`, …). Every check needs a `jurisdiction` field.
- IDs are unique **within a jurisdiction** — `DP-01` may exist in both IN and EU.
- Adding a new country: create `checks/<cc>/` + `docs/<cc>/`, follow an existing
  pack's shape, and add the country to `data/privacy-index.yaml` with
  `deep_pack: true`.
- The single most valuable PR: take a check stamped `unverified` and confirm it
  against the primary Gazette/official text, updating `citation` + `verification`.
