# Digital Services (DSA) — EU compliance guide

This domain covers the **Digital Services Act — Regulation (EU) 2022/2065 (DSA)**.
The DSA is a **Regulation**: directly applicable, with full application to all
in-scope services from **17 February 2024** (the largest platforms, VLOPs/VLOSEs,
were designated earlier and had duties from late August 2023).

Checks for this domain live in `checks/eu/digital-services.yaml` (IDs `DSA-01`–`DSA-12`).

---

## Duties are tiered by role

The DSA applies different duties depending on what kind of service you run, so run
the role test first:

1. **Intermediary services** (mere conduit, caching, hosting) — points of contact,
   legal representative, terms transparency, transparency reporting.
2. **Hosting services** — the above plus notice-and-action and statements of reasons.
3. **Online platforms** (host and disseminate to the public) — the above plus
   internal complaints, out-of-court dispute settlement, trusted flaggers, the
   dark-pattern ban, ad transparency, recommender transparency, minor protection.
4. **Marketplaces** (consumer–trader contracts) — plus trader traceability (KYBC).

**Micro and small enterprises are exempt from the online-platform-specific duties**
(Art 19) unless designated a VLOP. Each check below carries an "N/A if…" scope line
so a reviewer records non-applicability rather than a false fail.

---

## What the DSA requires

- **Trader traceability / KYBC (Arts 30–32).** Marketplaces must collect and
  best-effort-verify trader identity, contact and registration before listing, and
  surface it to consumers. → `DSA-01`.
- **Notice-and-action (Art 16).** Easy electronic mechanism to report illegal
  content, with the required fields; a valid notice can create actual knowledge.
  → `DSA-02`.
- **Statement of reasons (Art 17).** Every moderation action gets a clear reason
  and redress options. → `DSA-03`.
- **T&Cs transparency (Art 14).** Plain-language terms disclosing moderation
  policies and tools (including automation) and the complaint process. → `DSA-04`.
- **No dark patterns (Art 25).** No deceptive/manipulative interface design — with a
  carve-out for practices already covered by the **UCPD or GDPR** (so this check is
  an indicator that complements, not duplicates, those). → `DSA-05`.
- **Ad transparency (Art 26).** Each ad labelled, advertiser/payer named, targeting
  parameters explained; no targeting on special-category data. → `DSA-06`.
- **Recommender transparency (Art 27).** Main parameters and any user controls
  explained in the terms. → `DSA-07`.
- **Complaints & redress (Arts 20–22).** Free internal complaint-handling for six
  months, out-of-court dispute bodies, and trusted-flagger priority. → `DSA-08`.
- **Contact points & legal rep (Arts 11–13).** Published contact points; an EU legal
  representative for non-EU providers. → `DSA-09`.
- **Transparency reporting (Arts 15, 24).** Annual machine-readable moderation
  reports (micro/small exempt). → `DSA-10`.
- **Protection of minors (Art 28).** Proportionate safety measures and **no
  profiling-based ads to known minors**. → `DSA-11`.

**What trips a violation.** A marketplace listing sellers without KYBC; no report
mechanism; moderation with no stated reason; opaque terms; manipulative flows not
otherwise caught by UCPD/GDPR; unlabelled ads; no appeal route; a non-EU provider
with no legal representative; profiling-based ads to minors.

**Enforcement.** National **Digital Services Coordinators** and, for VLOPs/VLOSEs,
the Commission. Fines up to **6% of worldwide annual turnover**.

---

## DMA — only if you are a gatekeeper

The **Digital Markets Act — Regulation (EU) 2022/1925 (DMA)** imposes extra
obligations (no self-preferencing, data-combination consent, interoperability,
anti-steering) **only on undertakings designated as gatekeepers** for a core
platform service. For everyone else this is **N/A**; `DSA-12` captures the check and
its scope condition.

---

## Sources

- Digital Services Act — Regulation (EU) 2022/2065: https://eur-lex.europa.eu/eli/reg/2022/2065/oj
- Digital Markets Act — Regulation (EU) 2022/1925: https://eur-lex.europa.eu/eli/reg/2022/1925/oj
- European Commission DSA hub: https://digital-strategy.ec.europa.eu/en/policies/digital-services-act-package

---

## Check index

| ID | Title | Role | Live from | Type |
|----|-------|------|-----------|------|
| DSA-01 | Trader traceability (KYBC) | marketplace | live | indicator |
| DSA-02 | Notice-and-action | hosting | live | hard |
| DSA-03 | Statement of reasons | hosting | live | indicator |
| DSA-04 | T&Cs transparency | intermediary | live | hard |
| DSA-05 | No dark patterns | online platform | live | indicator |
| DSA-06 | Ad transparency | online platform | live | indicator |
| DSA-07 | Recommender transparency | online platform | live | indicator |
| DSA-08 | Complaints & redress | online platform | live | indicator |
| DSA-09 | Contact points / legal rep | intermediary | live | indicator |
| DSA-10 | Transparency reporting | intermediary | live | indicator |
| DSA-11 | Protection of minors | online platform | live | indicator |
| DSA-12 | DMA gatekeeper duties | gatekeeper only | live | indicator |

The full-application date (17 Feb 2024), the role tiers and all DSA/DMA article
numbers are **from recall, not re-checked against the primary text this session** —
confirm on EUR-Lex; each check's `verification` field marks this. No DSA/DMA date or
article was independently verified by search/fetch in this session.

---

Not legal advice — verify with counsel.
