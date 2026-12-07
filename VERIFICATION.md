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
| `partly …` | Partial primary confirmation: either the legal hook was read in primary text but a sub-provision / piece of regulator guidance / not-yet-in-force amendment was not, **or** the substance is confirmed only from a reliable secondary source (law-firm analysis, official summary) with the exact article/rule not pinned to primary text. The stamp says which. | Treat the unpinned part as a lead. |
| `unverified …` | Article numbers/dates from recall, or the official source was unreachable (bot-blocked). The substance may be right; the pinpoint is not confirmed. | Confirm before relying — this is a to-do, not a finding. |

As of 2026-12-07, **615 of 835 checks are `verified`, 160 are `partly`, and 60 are
`unverified`**. That is disclosed in the README and tracked here, not hidden.

The 60 `unverified` split into two causes:
- **27 unreachable / deferred** — the official source was down or lives on a
  portal not yet read (Mexico, Indonesia, four Indian subordinate rules). See the
  **Deferred** table below.
- **33 live-but-not-read** — all Canada checks and several Australia checks where
  the statute is live and the rule well-established, but the provision text has
  **not been read against primary source** (the stamp says so: "statute is live;
  citation from pre-2026 knowledge, not re-read"). These are reachable
  (`laws-lois.justice.gc.ca`, `legislation.gov.au`); they are a to-do, not a
  blocker. An earlier pass over-stamped these `verified`; this is the honest
  correction.

Likewise, the 105 `partly` are checks whose substance rests on a reliable
secondary source (a regulator summary, an official explainer, a law-firm
analysis) or whose primary hook was read but a sub-provision was not — the exact
provision has not been read in primary text. They are leads to confirm, not
findings.

## Deferred — unverified because the source is currently unreachable

These 27 are not "unchecked in principle"; each has a known blocker. Re-run when
the portal is back up (the repo's browser-driven verify method reaches them from a
residential connection; the official sites simply block datacenter IPs or were down
on the verification date).

| Jurisdiction | Checks | Blocker |
|---|---|---|
| 🇲🇽 Mexico | AD-03, AD-05, AD-07, CP-07, CP-09, DP-02, DP-06, DP-07, DP-10, EM-05, EM-06, TX-01, TX-02, TX-03, TX-04, TX-05, TX-06, TX-07, TX-08 | `diputados.gob.mx` (the official consolidated-law PDFs) was unreachable on 2026-12-05 — connection refused to datacenter IPs and timing out to residential. `DOF`/`SIDOF` DNS failing. Six of these (`DP-02/06/07/10`, `EM-05/06`) also need re-mapping from the repealed 2010 LFPDPPP to the 2025 Act. |
| 🇮🇩 Indonesia | AD-04, AD-05, AD-07, AD-08 | `peraturan.go.id` timing out on 2026-12-05. |
| 🇮🇳 India | FD-04, HL-05, TM-03, TX-09 | Subordinate rules (FSS Labelling → FSSAI; Medical Devices Rules → CDSCO; E-Commerce Rules 2020 and the 2026 Amendment → consumeraffairs/eGazette) that are not on indiacode and sit on separate ministry portals; `TX-09` is also a not-yet-in-force 2026 rule. |

The leading word of each stays `unverified` so `freshness.py` keeps surfacing them.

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
