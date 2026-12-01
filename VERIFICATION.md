# Verification & freshness policy

A compliance dataset is only worth the trust behind each claim, and claims rot as
laws change. This policy says what a check's `verification` means, how the repo
stays current, and the one rule that protects it.

> **Not legal advice.** See [`DISCLAIMER.md`](DISCLAIMER.md). This policy governs
> how checks are sourced and kept fresh, not whether you are compliant.

## The one rule: auto-detect, human-confirm

Automation (CI, the `freshness` tool, the monthly issue) only ever **detects and
flags** checks that need attention. **Nothing automated edits a check's legal
content** — not a date, not a citation, not a requirement. A wrong automated edit
to a compliance repo is the exact liability the repo exists to help people avoid.
Every legal change lands as a human-reviewed PR.

## Verification states

Each check's `verification` field records what was actually confirmed, and when.

| State | Meaning | Safe to rely on? |
|---|---|---|
| `verified YYYY-MM-DD …` | Primary/official text (the Act, Gazette/GSR, regulator page, or official translation) was read, and the `citation` points at the exact provision, on that date. | Still verify against current text for your facts, but this is the strongest tier. |
| `partly …` | Substance confirmed from a reliable secondary source (law-firm analysis, official summary); exact article/rule number not pinned to primary text. | Treat the citation as a lead. |
| `unverified …` | Article numbers/dates from recall, or the official source was unreachable (bot-blocked). The substance may be right; the pinpoint is not confirmed. | Confirm before relying — this is a to-do, not a finding. |

As of the last build, ~150 of 835 checks are `unverified` or `partly`. That is
disclosed in the README and tracked, not hidden.

## What "verified" requires

To stamp a check `verified`:
1. Read the **primary or official** text (Act / Gazette / regulator / official
   translation). A law-firm summary alone is `partly`, not `verified`.
2. Put the exact section/rule in `citation`.
3. Set `verification: "verified YYYY-MM-DD (<what you read>)"`.
4. Confirm `enforceable_from` against that text (`live`, a date, or `not-yet-in-force`).

## Staying current — the freshness spine

`tools/freshness.py` reads every check and flags four things (no network, no edits):

- **passed** — an `enforceable_from` date that has gone by but the check was not
  re-read since. Highest priority: a rule is now live and the text may have moved.
- **upcoming** — a date arriving within 60 days. Prepare.
- **unverified** — status not `verified`.
- **stale** — `verified`, but the verification date is missing or older than 180 days.

```bash
python3 tools/freshness.py report               # grouped, human-readable
python3 tools/freshness.py json                 # machine-readable (CI)
python3 tools/freshness.py report --today 2027-02-01   # simulate a future date
python3 tools/freshness.py json --fail-on passed       # non-zero if any passed (opt-in gate)
```

## Cadence

| When | What | How |
|---|---|---|
| Every CI run | staleness math | `freshness.py` (advisory; add `--fail-on` to gate) |
| Monthly | post the flagged set to one tracking issue | `.github/workflows/freshness.yml` |
| Quarterly | re-verify fast-movers **IN · EU · US · UK** against primary text | human / verify-agent → PR |
| Semi-annual | re-verify slower movers (CH · ZA · AE · others) | human / verify-agent → PR |
| Event-driven | when a known date lands (e.g. 2027-01-01 CP Amendment, ~2027-05-13 DPDP) | re-verify that jurisdiction |

The 2026-2027 window is dense with commencement dates, so the monthly sweep earns
its keep now.

## Clearing an `unverified` check (the most valuable PR)

1. Find it: `python3 tools/freshness.py report` → the `UNVERIFIED` section.
2. Read the primary/official text for that provision.
3. Update `citation` to the exact section/rule and `verification` to
   `verified YYYY-MM-DD (<source read>)`; correct `enforceable_from` if needed.
4. `python3 tools/validate.py validate`, then open the PR.
