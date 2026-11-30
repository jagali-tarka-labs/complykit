---
name: india-legal-review
description: "Reviews Indian e-commerce and jewellery websites & apps for statutory compliance (DPDP Act 2023, Consumer Protection / E-Commerce Rules, BIS hallmarking & HUID, GST display, BUDS Act gold schemes, IT Rules, Google Play account-deletion). Use when the user asks to review legal pages, run an India compliance check, do a privacy policy audit, audit footer/terms/refund/shipping pages, or check jewellery / gold-scheme compliance for an Indian storefront or app."
---

# India Legal Review

A staged review method for auditing an Indian e-commerce tenant (jewellery
especially, general e-com too) against current statutory requirements. Built from
a real white-label jeweller audit that found ~15 defect classes. Work the gates
in order; load reference files only at the gate that needs them.

> **This produces general compliance information, NOT legal advice.** Every
> finding must end with a "verify with counsel" caveat. You are flagging risk for
> a lawyer to confirm — you are not giving a legal opinion.

## Stage 0 — Freshness check (do this first, every run)

Indian compliance law is mid-transition. Before reporting, confirm these volatile
items are still current (one or two quick web checks is enough; do not boil the
ocean):

- **DPDP Act 2023 Rules** — phasing/enforcement dates (substantive duties ~May 2027).
- **CP (E-Commerce) Amendment Rules 2026** — effective **1 Jan 2027**; confirm not deferred.
- **BIS mandatory-hallmarking district list** — still expanding; never hard-code a count.
- **Google Play** account-deletion / Data safety policy.

If a date or scope has moved, note it in the report header. Full detail +
sources live in `references/statutes.md` (load it now).

## Stage 1 — Collect inputs

Gather the raw evidence before judging anything. You need the **text**, not a
summary. Capture, with a source location (URL / page / screen) for each:

1. **Policy texts** — Privacy, Terms & Conditions, Refund/Return/Redemption,
   Cancellation, Shipping, FAQ, and any account-deletion page.
2. **GSTIN field** — the value shown, and whether GST is added at cart/invoice.
3. **Footer + trust badges** — every claim (returns, hallmark, purity, shipping,
   insurance).
4. **Product pages** — hallmark / HUID / purity detail; making-charge + GST breakdown.
5. **Price display** — headline price vs final payable at checkout.
6. **Scheme terms** — any gold-savings/installment scheme: payment, tenure,
   redemption, refundability, stated regulatory status.
7. **Grievance / contact details** — named officer, address, phone, email domain,
   policy effective/updated dates.
8. **Channel** — website, app, or both; the Play listing's deletion method + Data
   Safety declarations if an app exists.

For **absence** findings (e.g. "no Grievance Officer"), record *where you looked*:
footer, Contact page, T&C, Privacy, app listing, checkout. An absence claim with
no search trail is not reportable.

## Stage 2 — Mandatory-disclosures pass

Run checklist section **A** (identity/disclosures) and **F** (Play, if an app).
These are the fastest wins and the most common fails: GSTIN, Grievance Officer,
legal entity identity, genuine policy metadata, account-deletion URL. Load
`references/checklist.md`.

## Stage 3 — Per-statute pass

Work the rest of `references/checklist.md` by section:

- **B. Data protection** — DPDP vs IT Act/SPDI, consent + rights, breach duties,
  Aadhaar/PAN over-collection.
- **C. Consumer protection** — all-inclusive pricing/drip pricing, shipping-claim
  contradictions, misleading badges, anti-consumer clauses, dark-pattern audit.
- **D. Jewellery** — BIS hallmark/HUID, purity-claim correctness, gold-scheme
  regulatory status, making-charge/GST transparency. Load `references/jewellery.md`
  for the detailed tests and the 916-vs-92.5 trap.
- **E. White-label residue** — channel mismatch, copy-paste bleed, blank fields,
  undefined data role.

For each hit, cite the **check ID**, quote the offending text (verbatim) or name
the empty field, and name the statute. Cite a section/rule number only if you
confirmed it this session; otherwise cite at Act level and write "verify section".

## Stage 4 — Severity & confidence

Rate each finding with the rubric (also in the checklist):

- **Critical** — illegal/unenforceable now, or an active misrepresentation
  (misleading badge, contradictory shipping claim, blanket no-refund + forced
  arbitration ousting the consumer forum, wrong purity).
- **High** — a mandatory disclosure missing (GSTIN, Grievance Officer, DPDP
  readiness, breach-duty waiver).
- **Medium** — quality/consistency or forward-looking (template residue, channel
  mismatch, items enforceable only from 2027).
- **Play-blocker** — can block the Play listing regardless of Indian-law severity
  (blank/dead account-deletion, Data-Safety mismatch).

Mark **[indicator → escalate to counsel]** where the text alone can't settle it
(gold-scheme BUDS/chit status, Aadhaar purpose, arbitration enforceability). Add
an **enforceable-from** note on any future-dated item — do not call a 2027 duty
"illegal today".

## Stage 5 — Output

Produce the report in this shape:

```
# Legal Compliance Review — <tenant> (<website/app>) — <date>

Scope & freshness: <what was reviewed; any Stage-0 date updates found>

## Summary
<counts by severity; the 3–5 highest-risk items in one line each>

## Findings
For each finding:
- **[ID] Title** — Severity · Enforceable-from
  - Evidence: <verbatim quote OR named empty field OR "searched X,Y,Z — absent">
  - Statute: <Act / Rule — "verify section" if not confirmed this session>
  - Risk: <one line>
  - Fix: <concrete remediation>

## Not assessed / needs counsel
<indicator items, structural/legal questions beyond the page text>

---
This is general compliance information, not legal advice. Confirm every item with
qualified Indian counsel before acting.
```

The disclaimer line is **required** as the last line of every report.

## Reference files

- `references/checklist.md` — the runnable pass/fail list with stable IDs
  (A–F). The backbone; load it from Stage 2.
- `references/statutes.md` — each law: what it requires, the flag that fires a
  violation, source URL, and freshness/verification status. Load at Stage 0.
- `references/jewellery.md` — BIS/HUID, purity traps, gold-scheme / BUDS, making
  charges + GST. Load at Stage 3D.

*Not legal advice — verify with counsel.*
