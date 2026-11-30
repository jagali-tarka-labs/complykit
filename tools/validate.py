#!/usr/bin/env python3
"""
india-compliance-kit validator & runner.

Two jobs:
  1. validate   — load every checks/*.yaml, verify each check against the schema
                  contract (required fields, enums, ID pattern, global ID
                  uniqueness). Exit non-zero on any problem. Run this in CI.
  2. checklist  — emit the full check catalogue as a flat Markdown or JSON
                  checklist you can run against a site/app by hand.

No network. No third-party deps beyond PyYAML.

Usage:
    python3 tools/validate.py validate
    python3 tools/validate.py checklist --format md   > CHECKLIST.md
    python3 tools/validate.py checklist --format json > checks.json
    python3 tools/validate.py stats
"""
from __future__ import annotations
import sys, os, re, json, glob, argparse

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required:  pip install pyyaml  (see tools/requirements.txt)")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS_DIR = os.path.join(ROOT, "checks")

REQUIRED = ["id", "domain", "jurisdiction", "title", "requirement", "test",
            "statute", "severity", "enforceable_from", "type", "sources"]
SEVERITIES = {"critical", "high", "medium", "low"}
TYPES = {"hard", "indicator"}
ID_RE = re.compile(r"^[A-Z]{2,4}-[0-9]{2,3}$")
SEV_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}


def load_checks():
    """Return (checks, errors). Each check gets a _file key for diagnostics."""
    checks, errors = [], []
    files = sorted(glob.glob(os.path.join(CHECKS_DIR, "**", "*.yaml"), recursive=True)
                   + glob.glob(os.path.join(CHECKS_DIR, "*.yaml")))
    files = sorted(set(files))
    for path in files:
        base = os.path.basename(path)
        rel = os.path.relpath(path, CHECKS_DIR)
        if base.startswith("_"):      # _EXAMPLE.yaml etc. are format anchors
            continue
        try:
            with open(path, encoding="utf-8") as fh:
                data = yaml.safe_load(fh)
        except yaml.YAMLError as exc:
            errors.append(f"{base}: YAML parse error: {exc}")
            continue
        if not isinstance(data, list):
            errors.append(f"{base}: top level must be a list of checks")
            continue
        for i, chk in enumerate(data):
            if not isinstance(chk, dict):
                errors.append(f"{base}[{i}]: check must be a mapping")
                continue
            chk["_file"] = rel
            checks.append(chk)
    return checks, errors


def validate(checks):
    errors = []
    seen = {}
    for chk in checks:
        where = f"{chk.get('_file','?')}:{chk.get('id','<no-id>')}"
        for field in REQUIRED:
            if not chk.get(field):
                errors.append(f"{where}: missing required field '{field}'")
        cid = chk.get("id", "")
        if cid and not ID_RE.match(cid):
            errors.append(f"{where}: id '{cid}' must match PREFIX-NN (e.g. DP-01)")
        # IDs are unique within a jurisdiction (EU may also have a DP-01)
        key = (chk.get("jurisdiction", "?"), cid)
        if cid:
            if key in seen:
                errors.append(f"{where}: duplicate id in jurisdiction "
                              f"'{key[0]}', also in {seen[key]}")
            else:
                seen[key] = chk.get("_file")
        if chk.get("severity") not in SEVERITIES:
            errors.append(f"{where}: severity '{chk.get('severity')}' not in {sorted(SEVERITIES)}")
        if chk.get("type") not in TYPES:
            errors.append(f"{where}: type '{chk.get('type')}' not in {sorted(TYPES)}")
        src = chk.get("sources")
        if not isinstance(src, list) or not src:
            errors.append(f"{where}: 'sources' must be a non-empty list")
    return errors


def cmd_validate(_args):
    checks, load_errs = load_checks()
    errs = load_errs + validate(checks)
    if errs:
        print(f"FAIL — {len(errs)} problem(s), {len(checks)} checks loaded:\n")
        for e in errs:
            print("  •", e)
        return 1
    juris = sorted({c.get("jurisdiction", "?") for c in checks})
    print(f"OK — {len(checks)} checks across "
          f"{len({c['_file'] for c in checks})} files in "
          f"{len(juris)} jurisdiction(s) [{', '.join(juris)}], "
          f"all valid, IDs unique per jurisdiction.")
    return 0


def cmd_stats(_args):
    checks, _ = load_checks()
    by_domain, by_sev, by_jur = {}, {}, {}
    for c in checks:
        by_domain[c.get("domain", "?")] = by_domain.get(c.get("domain", "?"), 0) + 1
        by_sev[c.get("severity", "?")] = by_sev.get(c.get("severity", "?"), 0) + 1
        by_jur[c.get("jurisdiction", "?")] = by_jur.get(c.get("jurisdiction", "?"), 0) + 1
    print(f"{len(checks)} checks total\n")
    print("by jurisdiction:")
    for j, n in sorted(by_jur.items()):
        print(f"  {n:3}  {j}")
    print("\nby domain:")
    for d, n in sorted(by_domain.items()):
        print(f"  {n:3}  {d}")
    print("\nby severity:")
    for s in ["critical", "high", "medium", "low"]:
        if s in by_sev:
            print(f"  {by_sev[s]:3}  {s}")
    return 0


def cmd_checklist(args):
    checks, _ = load_checks()
    checks.sort(key=lambda c: (c.get("jurisdiction", ""), c.get("domain", ""),
                               SEV_ORDER.get(c.get("severity"), 9), c.get("id", "")))
    if args.format == "json":
        out = [{k: v for k, v in c.items() if k != "_file"} for c in checks]
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0
    # markdown
    print("# Compliance Checklist\n")
    print("> Auto-generated from `checks/**/*.yaml`. Not legal advice — verify with counsel.\n")
    cur = None
    for c in checks:
        key = (c.get("jurisdiction"), c.get("domain"))
        if key != cur:
            cur = key
            print(f"\n## {key[0]} — {key[1]}\n")
        sev = c.get("severity", "?").upper()
        ef = c.get("enforceable_from", "?")
        flag = " _(indicator)_" if c.get("type") == "indicator" else ""
        print(f"- [ ] **{c.get('id')}** `{sev}` (from {ef}){flag} — {c.get('title')}")
    return 0


def main():
    p = argparse.ArgumentParser(description="india-compliance-kit validator & runner")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("validate")
    sub.add_parser("stats")
    cl = sub.add_parser("checklist")
    cl.add_argument("--format", choices=["md", "json"], default="md")
    args = p.parse_args()
    fn = {"validate": cmd_validate, "stats": cmd_stats, "checklist": cmd_checklist}.get(args.cmd)
    if not fn:
        p.print_help()
        return 2
    return fn(args)


if __name__ == "__main__":
    sys.exit(main())
