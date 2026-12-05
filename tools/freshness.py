#!/usr/bin/env python3
"""
compliance-kit freshness detector.

A compliance dataset rots: a check accurate today is wrong once a law's date
passes and nobody re-reads it. This tool DETECTS what needs attention. It never
edits a check — auto-detect, human-confirm. A wrong auto-edit to a compliance
repo is the exact liability we guard against.

Flags each check into:
  unverified — verification status is not 'verified'
  passed     — enforceable_from date has passed but the check was not re-read since
  upcoming   — enforceable_from is a future date within --upcoming-days
  stale      — verified, but the verification date is missing or older than --stale-days

Commands:
  report  — grouped human-readable output (default)
  json    — machine-readable, for CI / the monthly issue

No network, PyYAML only. Reuses the loader + date pattern from validate.py.
"""
from __future__ import annotations
import sys, os, re, json, argparse
from datetime import date, datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate import load_checks, EF_RE  # reuse; do not duplicate

DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
FLAG_ORDER = ["passed", "unverified", "upcoming", "stale"]


def parse_iso(s):
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None


def status_of(verification):
    """verified / partly / unverified from the free-form verification string."""
    v = (verification or "").lower().strip()
    if not v:
        return "unverified"
    # Key on the LEADING state word, per the VERIFICATION.md convention that the
    # verification string starts with its state. A trailing honest caveat that
    # mentions "unverified"/"partly" (e.g. "...later amendments reported but
    # unverified") must NOT flip an otherwise-verified check.
    m = re.match(r"(unverified|partly|verified)\b", v)
    if m:
        return m.group(1)
    # Fallback: words appearing anywhere (older strings without a leading state).
    if "unverified" in v:
        return "unverified"
    if "partly" in v:
        return "partly"
    if "verified" in v:
        return "verified"
    # prose like "reasoned under CPA", "substance confirmed" — not a clean verified
    return "unverified"


def verified_date_of(verification):
    """First YYYY-MM-DD in the verification string, or None."""
    m = DATE_RE.search(verification or "")
    return parse_iso(m.group(0)) if m else None


def classify(checks, today, stale_days, upcoming_days):
    flags = {k: [] for k in FLAG_ORDER}
    for c in checks:
        cid = c.get("id")
        jur = c.get("jurisdiction", "?")
        row = {"id": cid, "jurisdiction": jur, "domain": c.get("domain"),
               "title": c.get("title"), "enforceable_from": c.get("enforceable_from")}
        status = status_of(c.get("verification"))
        vdate = verified_date_of(c.get("verification"))

        if status != "verified":
            flags["unverified"].append({**row, "status": status})

        ef = c.get("enforceable_from")
        efd = parse_iso(ef) if isinstance(ef, str) and EF_RE.match(ef) and DATE_RE.fullmatch(ef) else None
        if efd:
            if efd <= today:
                # a dated rule that is now live; flag if not re-read since it took effect
                if vdate is None or vdate < efd:
                    flags["passed"].append({**row, "verified_date": vdate.isoformat() if vdate else None})
            else:
                if (efd - today).days <= upcoming_days:
                    flags["upcoming"].append({**row, "days": (efd - today).days})

        # staleness only meaningful for checks that claim to be verified
        if status == "verified":
            if vdate is None or (today - vdate).days > stale_days:
                flags["stale"].append({**row,
                                       "verified_date": vdate.isoformat() if vdate else None,
                                       "age_days": (today - vdate).days if vdate else None})
    return flags


def build(today, stale_days, upcoming_days):
    checks, load_errs = load_checks()
    flags = classify(checks, today, stale_days, upcoming_days)
    return {
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "today": today.isoformat(),
        "total_checks": len(checks),
        "load_errors": load_errs,
        "params": {"stale_days": stale_days, "upcoming_days": upcoming_days},
        "counts": {k: len(v) for k, v in flags.items()},
        "flags": flags,
    }


DESC = {
    "passed": "enforceable_from date has PASSED but the check was not re-read since — re-verify",
    "unverified": "verification status is not 'verified' — confirm against primary text",
    "upcoming": "enforceable_from date is coming up — prepare to re-verify",
    "stale": "verified, but the verification date is missing or old — re-confirm",
}


def cmd_report(args):
    r = build(args.today, args.stale_days, args.upcoming_days)
    print(f"# Compliance freshness — {r['today']} ({r['total_checks']} checks)\n")
    if r["load_errors"]:
        print(f"!! {len(r['load_errors'])} load error(s); run `validate` for detail\n")
    print("counts: " + " · ".join(f"{k}={r['counts'][k]}" for k in FLAG_ORDER) + "\n")
    for k in FLAG_ORDER:
        rows = r["flags"][k]
        print(f"## {k.upper()} ({len(rows)}) — {DESC[k]}")
        if not rows:
            print("  none\n"); continue
        by_jur = {}
        for row in rows:
            by_jur.setdefault(row["jurisdiction"], []).append(row)
        for jur in sorted(by_jur):
            ids = ", ".join(sorted({x["id"] for x in by_jur[jur] if x.get("id")}))
            print(f"  {jur}: {ids}")
        print()
    return 0


def cmd_json(args):
    print(json.dumps(build(args.today, args.stale_days, args.upcoming_days),
                     indent=2, ensure_ascii=False))
    return 0


def main():
    p = argparse.ArgumentParser(description="compliance-kit freshness detector")
    # positional command (not subparsers) so option order never matters:
    # both `freshness.py json --today X` and `freshness.py --today X json` work.
    p.add_argument("cmd", nargs="?", choices=["report", "json"], default="report")
    p.add_argument("--stale-days", type=int, default=180)
    p.add_argument("--upcoming-days", type=int, default=60)
    p.add_argument("--today", type=parse_iso, default=date.today(),
                   help="override today (YYYY-MM-DD) for testing")
    p.add_argument("--fail-on", choices=FLAG_ORDER, default=None,
                   help="exit non-zero if this flag is non-empty (default: advisory, always exit 0)")
    args = p.parse_args()
    if args.today is None:
        p.error("--today must be YYYY-MM-DD")
    fn = {"report": cmd_report, "json": cmd_json}[args.cmd]
    rc = fn(args)
    if args.fail_on:
        r = build(args.today, args.stale_days, args.upcoming_days)
        if r["counts"].get(args.fail_on):
            return 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
