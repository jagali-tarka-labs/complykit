#!/usr/bin/env python3
"""Build site/index.html — a single self-contained explorer for complykit.

Reads the canonical checks (same loader as validate.py) + data/privacy-index.yaml,
emits a compact JSON, and injects it into site/template.html at the /*__DATA__*/
token. Output is one static HTML file, hostable on GitHub Pages with no backend.

Usage:  python3 tools/build_site.py
"""
import os, re, sys, json, yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from validate import load_checks   # reuse canonical loader (skips _EXAMPLE etc.)
from freshness import status_of     # authoritative tier fn — never drift from it


def tier_of(verification):
    """The repo's own authoritative tier (verified / partly / unverified)."""
    return status_of(verification)


def build_checks():
    checks, errors = load_checks()
    if errors:
        print("WARN: loader errors:", *errors, sep="\n  ", file=sys.stderr)
    out = []
    for c in checks:
        v = c.get("verification", "")
        srcs = c.get("sources") or []
        if isinstance(srcs, str):
            srcs = [srcs]
        out.append({
            "id": c.get("id", ""),
            "cc": c.get("jurisdiction", c.get("_cc", "")),
            "domain": c.get("domain", ""),
            "title": c.get("title", ""),
            "req": c.get("requirement", ""),
            "test": c.get("test", ""),
            "statute": c.get("statute", ""),
            "sev": c.get("severity", ""),
            "type": c.get("type", ""),
            "ef": str(c.get("enforceable_from", "")),
            "vt": tier_of(v),
            "vtext": v,
            "src": [s for s in srcs if isinstance(s, str) and s.startswith("http")],
        })
    return out


def build_index():
    with open(os.path.join(ROOT, "data", "privacy-index.yaml"), encoding="utf-8") as fh:
        rows = yaml.safe_load(fh)
    keep = ("code", "country", "law", "status", "regulator", "in_force",
            "gdpr_model", "deep_pack", "source", "notes")
    return [{k: r.get(k) for k in keep} for r in rows]


def main():
    checks = build_checks()
    index = build_index()
    from collections import Counter
    sev = Counter(c["sev"] for c in checks)
    tier = Counter(c["vt"] for c in checks)
    status = Counter(r.get("status") for r in index)
    meta = {
        "checks": len(checks),
        "jurisdictions": len(sorted({c["cc"] for c in checks if c["cc"]})),
        "countries": len(index),
        "verified": tier.get("verified", 0),
        "partly": tier.get("partly", 0),
        "unverified": tier.get("unverified", 0),
        "sev": dict(sev),
        "status": dict(status),
    }
    data = {"meta": meta, "checks": checks, "index": index}

    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # Safe to embed inside <script type="application/json">: neutralize < and the
    # closing-tag/ampersand sequences a browser's HTML tokenizer would act on.
    payload = (payload.replace("\\", "\\\\") if False else payload)  # json already escapes backslashes
    payload = payload.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")

    tpl_path = os.path.join(ROOT, "site", "template.html")
    with open(tpl_path, encoding="utf-8") as fh:
        tpl = fh.read()
    html = tpl.replace("/*__DATA__*/", payload)

    out_path = os.path.join(ROOT, "site", "index.html")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(html)

    print(f"built {out_path}")
    print(f"  checks={meta['checks']} jurisdictions={meta['jurisdictions']} "
          f"countries={meta['countries']}")
    print(f"  verified={meta['verified']} partly={meta['partly']} unverified={meta['unverified']}")
    print(f"  severity={meta['sev']}")
    print(f"  status={meta['status']}")
    print(f"  size={len(html)//1024} KiB")


if __name__ == "__main__":
    main()
