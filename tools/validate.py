#!/usr/bin/env python3
"""
compliance-kit validator & runner.

Commands:
  validate   — load every checks/<cc>/*.yaml, enforce the schema contract
               (required fields, allowed fields only, enums, ID pattern, source
               types, enforceable_from format, jurisdiction == directory,
               IDs unique per jurisdiction), AND validate data/privacy-index.yaml.
               Exit non-zero on any problem. Run this in CI.
  checklist  — emit the full catalogue as Markdown or JSON.
  stats      — counts by jurisdiction, domain, severity.

The validator is driven by tools/schema.json (allowed fields, required fields,
enums) so it cannot silently drift from the schema. No network, PyYAML only.
"""
from __future__ import annotations
import sys, os, re, json, glob, argparse

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required:  pip install pyyaml  (see tools/requirements.txt)")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS_DIR = os.path.join(ROOT, "checks")
SCHEMA_PATH = os.path.join(ROOT, "tools", "schema.json")
INDEX_PATH = os.path.join(ROOT, "data", "privacy-index.yaml")

ID_RE = re.compile(r"^[A-Z]{2,4}-[0-9]{2,3}$")
EF_RE = re.compile(r"^(live|not-yet-in-force|\d{4}-\d{2}-\d{2})$")
URL_RE = re.compile(r"^https?://", re.I)
SEV_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}

# index enums
INDEX_STATUS = {"in_force", "partial", "enacted_not_in_force", "draft_bill",
                "sectoral_only", "none"}
INDEX_GDPR = {"eu_member", "adequacy", "aligned", "influenced", "unrelated", "none"}


def load_schema():
    with open(SCHEMA_PATH, encoding="utf-8") as fh:
        s = json.load(fh)
    props = s.get("properties", {})
    allowed = set(props.keys())
    required = list(s.get("required", []))
    # 'verification' is on every check in practice; require it too.
    if "verification" not in required:
        required.append("verification")
    enums = {k: set(v["enum"]) for k, v in props.items() if "enum" in v}
    applies_enum = set()
    ap = props.get("applies_to", {})
    if ap.get("type") == "array" and "enum" in ap.get("items", {}):
        applies_enum = set(ap["items"]["enum"])
    return allowed, required, enums, applies_enum


def load_checks():
    """Return (checks, errors). Each check gets _file (rel path) + _cc (dir code)."""
    checks, errors = [], []
    files = sorted(set(glob.glob(os.path.join(CHECKS_DIR, "**", "*.yaml"), recursive=True)
                       + glob.glob(os.path.join(CHECKS_DIR, "*.yaml"))))
    for path in files:
        base = os.path.basename(path)
        rel = os.path.relpath(path, CHECKS_DIR)
        if base.startswith("_"):      # _EXAMPLE.yaml etc. are format anchors
            continue
        cc = rel.split(os.sep)[0].upper() if os.sep in rel else None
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
            chk["_cc"] = cc
            checks.append(chk)
    return checks, errors


def validate(checks):
    allowed, required, enums, applies_enum = load_schema()
    allowed = allowed | {"_file", "_cc"}
    errors = []
    seen = {}
    for chk in checks:
        cid = chk.get("id")
        where = f"{chk.get('_file', '?')}:{cid if isinstance(cid, str) else '<bad-id>'}"

        # required fields present and non-empty
        for field in required:
            if not chk.get(field):
                errors.append(f"{where}: missing required field '{field}'")

        # no unknown fields (schema additionalProperties: false)
        for k in chk:
            if k not in allowed:
                errors.append(f"{where}: unknown field '{k}' (not in schema)")

        # id must be a string matching the pattern (fail-soft on wrong type)
        if cid is not None:
            if not isinstance(cid, str):
                errors.append(f"{where}: id must be a string, got {type(cid).__name__}")
                cid = None
            elif not ID_RE.match(cid):
                errors.append(f"{where}: id '{cid}' must match PREFIX-NN (e.g. DP-01)")

        # enum fields must be strings in the allowed set
        for field, allowed_vals in enums.items():
            v = chk.get(field)
            if v is None:
                continue
            if not isinstance(v, str):
                errors.append(f"{where}: {field} must be a string, got {type(v).__name__}")
            elif v not in allowed_vals:
                errors.append(f"{where}: {field} '{v}' not in {sorted(allowed_vals)}")

        # jurisdiction must be a string and match its directory
        jur = chk.get("jurisdiction")
        if jur is not None and not isinstance(jur, str):
            errors.append(f"{where}: jurisdiction must be a string")
            jur = None
        if jur and chk.get("_cc") and jur != chk["_cc"]:
            errors.append(f"{where}: jurisdiction '{jur}' != directory '{chk['_cc']}'")

        # enforceable_from format
        ef = chk.get("enforceable_from")
        if ef is not None:
            if not isinstance(ef, str) or not EF_RE.match(ef):
                errors.append(f"{where}: enforceable_from '{ef}' must be 'live', "
                              f"'not-yet-in-force', or YYYY-MM-DD")

        # sources: non-empty list of non-empty strings
        src = chk.get("sources")
        if src is not None:
            if not isinstance(src, list) or not src:
                errors.append(f"{where}: 'sources' must be a non-empty list")
            else:
                for s in src:
                    if not isinstance(s, str) or not s.strip():
                        errors.append(f"{where}: every source must be a non-empty string")
                        break

        # applies_to: list of allowed values
        ap = chk.get("applies_to")
        if ap is not None and applies_enum:
            if not isinstance(ap, list):
                errors.append(f"{where}: applies_to must be a list")
            else:
                bad = [x for x in ap if x not in applies_enum]
                if bad:
                    errors.append(f"{where}: applies_to {bad} not in {sorted(applies_enum)}")

        # IDs unique within a jurisdiction (keyed on the directory, not the field,
        # so a jurisdiction typo cannot smuggle a duplicate past this check)
        key = (chk.get("_cc"), cid)
        if isinstance(cid, str):
            if key in seen:
                errors.append(f"{where}: duplicate id in {key[0]}, also in {seen[key]}")
            else:
                seen[key] = chk.get("_file")
    return errors


def validate_index():
    """Validate data/privacy-index.yaml (not part of checks/, validated here too)."""
    errors = []
    if not os.path.exists(INDEX_PATH):
        return ["data/privacy-index.yaml: missing"]
    try:
        with open(INDEX_PATH, encoding="utf-8") as fh:
            rows = yaml.safe_load(fh)
    except yaml.YAMLError as exc:
        return [f"privacy-index.yaml: YAML parse error: {exc}"]
    if not isinstance(rows, list):
        return ["privacy-index.yaml: top level must be a list"]
    req = ["code", "country", "status", "gdpr_model", "deep_pack", "source"]
    seen = set()
    for i, r in enumerate(rows):
        w = f"privacy-index[{i}]"
        if not isinstance(r, dict):
            errors.append(f"{w}: row must be a mapping"); continue
        code = r.get("code")
        if isinstance(code, str):
            w = f"privacy-index:{code}"
        for f in req:
            if f not in r or r[f] in (None, ""):
                errors.append(f"{w}: missing '{f}'")
        if isinstance(code, str):
            if code in seen:
                errors.append(f"{w}: duplicate code")
            seen.add(code)
        st = r.get("status")
        if st is not None and st not in INDEX_STATUS:
            errors.append(f"{w}: status '{st}' not in {sorted(INDEX_STATUS)}")
        gm = r.get("gdpr_model")
        if gm is not None and gm not in INDEX_GDPR:
            errors.append(f"{w}: gdpr_model '{gm}' not in {sorted(INDEX_GDPR)}")
        # honesty rule: status none => no invented law
        if st == "none" and r.get("law"):
            errors.append(f"{w}: status 'none' but 'law' is set ({r.get('law')!r})")
        src = r.get("source")
        if src is not None and not (isinstance(src, str) and URL_RE.match(src)):
            errors.append(f"{w}: source must be an http(s) URL")
    return errors


def cmd_validate(_args):
    checks, load_errs = load_checks()
    errs = load_errs + validate(checks) + validate_index()
    if errs:
        print(f"FAIL — {len(errs)} problem(s), {len(checks)} checks loaded:\n")
        for e in errs:
            print("  •", e)
        return 1
    juris = sorted({c.get("jurisdiction", "?") for c in checks})
    print(f"OK — {len(checks)} checks across {len({c['_file'] for c in checks})} files "
          f"in {len(juris)} jurisdiction(s) [{', '.join(juris)}], schema-valid, "
          f"IDs unique per jurisdiction; privacy-index.yaml valid.")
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
        out = [{k: v for k, v in c.items() if not k.startswith("_")} for c in checks]
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0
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
    p = argparse.ArgumentParser(description="compliance-kit validator & runner")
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
