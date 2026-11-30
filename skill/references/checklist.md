# Runnable Compliance Checklist — Indian E-Commerce / Jewellery

> **General compliance information, NOT legal advice. Verify every finding with
> qualified Indian counsel before acting, sending, or publishing it.**
> As-of date: 2026-12-01. Re-run the freshness check (SKILL.md Stage 0) before
> you rely on any dated item below — several statutes are mid-transition.

Each item has a stable **ID** (quote it in the report and in findings),
the **evidence** to capture, a **PASS/FAIL test**, the **statute**, a
**severity**, and **Enforceable-from** (when the duty actually bites). When a
duty is "live today" treat FAIL as an active violation; when it is future-dated,
report it as a gap to fix before that date.

Severity key: **Critical** (illegal now / unenforceable clause / active
misrepresentation) · **High** (mandatory disclosure missing) · **Medium**
(quality / consistency / forward-looking) · **Play-blocker** (can block the
Play listing regardless of Indian-law severity). Several items depend on facts
the policy text cannot settle (scheme structure, Aadhaar purpose) — those are
marked **[indicator → escalate to counsel]**, not hard violations.

---

## A. Identity & mandatory disclosures

- **MD-01 — GSTIN present when GST is charged.** Evidence: the GSTIN/GST field
  value; whether any GST (e.g. 3% on gold) is added at cart/invoice. FAIL if GST
  is charged anywhere but the GSTIN field is blank, placeholder, or absent.
  Statute: CGST Act/Rules (tax invoice must carry supplier GSTIN) + Consumer
  Protection (E-Commerce) Rules 2020/2026 r.6(5)(j) (seller must provide GSTIN).
  Severity: **High** (Critical if invoices are issued without a GSTIN while tax
  is collected). Enforceable-from: live today (r.6(5)(j) tightened 2027-01-01).

- **MD-02 — Grievance Officer named and reachable.** Evidence: name, designation,
  physical address, phone, dedicated email, stated resolution timeline — search
  footer, Contact, T&C, Privacy, and the app listing. FAIL if no named officer,
  or no acknowledge-within-48h / resolve-within-1-month commitment. Statute:
  CP (E-Commerce) Rules 2020 r.4(5) (48h ack + 1-month redress — already in the
  2020 Rules; 2026 amendment adds "give complainant a copy of the recorded
  complaint") + IT Rules 2021 r.3(2) (intermediary Grievance Officer). Severity:
  **High**. Enforceable-from: live today.

- **MD-03 — Legal entity identity displayed.** Evidence: legal name, principal
  + branch/geographic address, working customer-care contact. FAIL if absent or
  only a trade name shown. Statute: CP (E-Commerce) Rules r.4(4) + r.5(3).
  Severity: **Medium** (High from 2027-01-01 when r.4(4) display is tightened).

- **MD-04 — Policy metadata is genuine.** Evidence: "effective"/"last updated"
  dates across each policy; the grievance/contact email domain. FAIL if all
  policies carry identical auto-stamped today's dates (suggests never reviewed),
  or the official grievance contact is a personal webmail (gmail/yahoo/outlook)
  rather than a business/domain address. Statute: good-faith disclosure under
  CPA 2019 (misleading-conduct risk) + IT Rules 2021. Severity: **Medium**.

---

## B. Data protection (DPDP / IT Act)

> Transition note: the **DPDP Act 2023** is notified but phased — procedural
> provisions in force since Nov 2025, substantive data-fiduciary duties
> enforceable **~14 May 2027** (verify). Until then the live baseline is
> **IT Act 2000 s.43A + SPDI Rules 2011** and **IT Rules 2021**. Report DPDP
> gaps as "must be ready before May 2027," not "illegal today."

- **DP-01 — Privacy policy reflects DPDP, not only the IT Act.** Evidence: which
  statutes the policy cites; presence of a lawful basis (consent/legitimate use),
  purpose limitation, data-minimisation language. FAIL if it cites only "IT Act
  2000" / SPDI and ignores the DPDP Act 2023 framework. Statute: DPDP Act 2023.
  Severity: **High** (forward-looking). Enforceable-from: ~2027-05 (verify).

- **DP-02 — Data-principal rights + consent mechanics.** Evidence: stated right
  to access, correction, erasure, grievance, nomination; a consent-withdrawal
  method as easy as giving consent; itemised notice of purpose. FAIL if any are
  absent. Statute: DPDP Act 2023 ss.5–14 (verify section). Severity: **High**
  (forward-looking). Enforceable-from: ~2027-05.

- **DP-03 — No contracting-out of breach duties.** Evidence: any clause
  disclaiming liability for breaches "beyond our control" / waiving breach
  notification. FAIL if such a clause exists. Statute: DPDP Act 2023 (breach
  notification is mandatory; it cannot be waived) + IT Act s.43A today.
  Severity: **High**. Enforceable-from: s.43A live today; DPDP breach-notice
  ~2027-05.

- **DP-04 — Data-protection contact.** Evidence: a named contact / DPO / channel
  for data-principal grievances (distinct from the general grievance officer if
  required). FAIL if none. Statute: DPDP Act 2023. Severity: **Medium**
  (forward-looking).

- **DP-05 — Aadhaar / PAN over-collection. [indicator → escalate to counsel]**
  Evidence: whether the site/app collects or stores Aadhaar and/or PAN, and the
  stated purpose. FLAG if a general retailer collects/stores Aadhaar without a
  lawful authentication route, or stores PAN beyond the ₹2 lakh cash-transaction
  rule. Post-Puttaswamy (2018) private entities cannot demand Aadhaar for
  contract-based authentication; e-KYC only via notified routes. Statute: Aadhaar
  Act 2016 + Puttaswamy judgment + DPDP minimisation. Severity: **High**
  (indicator). Enforceable-from: live today.

- **DP-06 — SPDI baseline policy present.** Evidence: body-corporate privacy
  policy covering sensitive personal data, as the live pre-DPDP baseline. FAIL
  if no compliant privacy policy exists at all. Statute: IT Act s.43A + SPDI
  Rules 2011. Severity: **High**. Enforceable-from: live today.

---

## C. Consumer protection & fair trade

- **CP-01 — All-inclusive price display (no drip pricing).** Evidence: headline
  price vs final payable; whether GST/other charges appear only at checkout. FAIL
  if the headline excludes GST and the true payable is higher (CCPA treated this
  as a dark pattern — FirstCry, ₹2 lakh). Statute: CP (E-Commerce) Rules 2020
  (total price inclusive of all taxes shown upfront — reported r.7(1)(e), verify)
  + LMPC Rules r.2(m) (MRP inclusive of all taxes) + Dark Patterns Guidelines
  2023 (drip pricing). Severity: **High**. Enforceable-from: live today.

- **CP-02 — Delivery/shipping claims match the actual policy.** Evidence: every
  storefront claim ("Fast Shipping", "Free Insured Shipping") vs the shipping
  policy text. FAIL on contradiction (e.g. badges promise shipping while policy
  says showroom pickup only). Statute: CPA 2019 s.2(47) unfair trade practice /
  misleading advertisement. Severity: **Critical** (active misrepresentation).
  Enforceable-from: live today.

- **CP-03 — Trust badges / claims are accurate.** Evidence: each footer/badge
  claim ("X-Day Easy Returns", hallmark/purity badges) vs the governing policy
  and product facts. FAIL if a badge contradicts policy (e.g. "15 Days Easy
  Returns" over a non-refundable policy) or states a technically wrong fact.
  Statute: CPA 2019 misleading advertisement + CCPA guidelines. Severity:
  **Critical**. Enforceable-from: live today.

- **CP-04 — Anti-consumer clauses that won't hold.** Evidence: blanket
  "non-refundable"; mandatory arbitration; exclusive/ouster jurisdiction clause;
  liability capped at amount paid. FAIL if present. A consumer can always
  approach the consumer forum regardless of such clauses; blanket no-refund and
  one-sided terms are unfair contracts under CPA 2019 ss.2(46)/49/59. Severity:
  **Critical** (unenforceable + exposure). Enforceable-from: live today.

- **CP-05 — Dark-patterns self-audit + certificate.** Evidence: presence of the
  annual dark-pattern self-audit certificate once required. FAIL if absent.
  Statute: CP (E-Commerce) Amendment Rules 2026 r.4(15) (makes the 2023 Dark
  Patterns Guidelines binding; annual self-audit + displayed certificate).
  Severity: **Medium** (forward-looking). Enforceable-from: **2027-01-01**.

---

## D. Jewellery-specific

- **JW-01 — BIS hallmark + 6-digit HUID on gold.** Evidence: hallmark mark,
  purity grade, and HUID on each gold product/listing. FAIL if gold is sold in a
  mandatory-hallmarking district without hallmark/HUID detail. (Check the current
  BIS mandatory-district list — coverage is still expanding; do not hard-code a
  count.) Statute: BIS Act 2016 + Hallmarking of Gold Jewellery and Gold
  Artefacts QCO (HUID mandatory since 1 Jul 2021; six caratages 14/18/20/22/23/24K).
  Severity: **High**. Enforceable-from: live today (district-dependent).

- **JW-02 — Purity claim is technically correct.** Evidence: stated purity vs
  the metal. FAIL on category errors, e.g. "92.5% BIS Hallmarked" on a 22K/916
  gold store (92.5 = sterling *silver*; 22K gold = 916). Statute: BIS QCO +
  CPA 2019 misleading advertisement. Severity: **Critical** (misrepresentation).
  Enforceable-from: live today.

- **JW-03 — Gold savings / installment scheme regulatory status.
  [indicator → escalate to counsel]** Evidence: scheme terms (monthly payment,
  tenure, redemption, "no cash refund, jewellery only"), and any stated
  regulatory status. FLAG if a deposit-like scheme runs with no disclosed
  regulatory basis. Jeweller schemes can attract the BUDS Act 2019 (ban on
  unregulated deposit schemes), Chit Funds Act 1982 (if chit-structured), and
  Companies Act 2013 deposit rules — lawfulness depends on structure. Statute:
  BUDS Act 2019 / Chit Funds Act 1982 / Companies Act 2013. Severity: **High**
  (indicator). Enforceable-from: live today.

- **JW-04 — Making charges + GST transparency.** Evidence: whether making
  charges and the 3% GST are itemised before purchase. FAIL if the breakdown is
  hidden until checkout (feeds CP-01). Statute: CP (E-Commerce) Rules + LMPC.
  Severity: **Medium**. Enforceable-from: live today.

---

## E. White-label / template residue

- **TM-01 — Policy adapted to the actual channel.** Evidence: whether policies
  say "mobile application" only while the tenant runs a website (or vice-versa).
  FAIL on channel mismatch. Severity: **Medium**. Enforceable-from: n/a (quality
  / misleading-conduct risk under CPA 2019).

- **TM-02 — No copy-paste bleed.** Evidence: stray or duplicated sections (e.g. a
  "Shipping Policy" block inside the Privacy Policy), another brand's name, or a
  foreign jurisdiction left in the template. FAIL if found. Severity: **Medium**.

- **TM-03 — No blank template fields.** Evidence: every policy field populated —
  especially account-cancellation/deletion and FAQ. FAIL on any empty mandatory
  field. (Blank account-deletion also fails PL-01.) Severity: **High** (blank
  deletion/cancellation) / **Medium** (other). Enforceable-from: live today.

- **TM-04 — Merchant data role stated.** Evidence: whether the tenant states its
  role as Data Fiduciary (it decides purposes) vs the SaaS platform as processor.
  FAIL if roles are undefined. Statute: DPDP Act 2023 (fiduciary/processor).
  Severity: **Medium** (forward-looking).

---

## F. Google Play policy (apps)

- **PL-01 — Working account-deletion method/URL.** Evidence: an in-app deletion
  path AND a public web URL to request account + data deletion; that the URL
  loads and names the app/developer. FAIL if the cancellation/deletion field is
  blank or the URL is dead. Statute: Google Play account-deletion requirement
  (support.google.com/googleplay/android-developer/answer/13327111). Severity:
  **Play-blocker** (can block new submissions/updates). Enforceable-from: live.

- **PL-02 — Data safety form consistency.** Evidence: whether the app's Data
  Safety declarations match what the privacy policy says is collected/shared.
  FAIL on mismatch. Statute: Google Play Data safety policy. Severity:
  **Play-blocker / Medium**. Enforceable-from: live.

---

*End of checklist. Not legal advice — verify with counsel.*
