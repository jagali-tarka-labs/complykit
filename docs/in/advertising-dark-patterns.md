# Advertising / Dark Patterns Compliance

Checks for India's dark-pattern and advertising rules. Machine-readable checks:
[`checks/advertising-dark-patterns.yaml`](../checks/advertising-dark-patterns.yaml). ID prefix **AD-**.

> **Naming note.** "CCPA" throughout this domain means the **Central Consumer Protection Authority**
> (India), the regulator under the Consumer Protection Act, 2019 — *not* the California Consumer
> Privacy Act.

## The framework

Four layers apply:

1. **Dark Patterns Guidelines (2023).** The CCPA's *Guidelines for Prevention and Regulation of Dark
   Patterns, 2023* (notified 30 Nov 2023 under s. 18 of the Consumer Protection Act, 2019;
   **Guideline 4** prohibits them) name **13 specified dark patterns** in Annexure 1. They are
   **already enforceable** — the CCPA has penalised platforms (e.g. **FirstCry, ₹2 lakh** for
   hidden/drip charges; actions against PhysicsWallah, SpiceJet, PharmEasy and others).
2. **Consumer Protection (E-Commerce) (Amendment) Rules, 2026.** Notified **9 Sep 2026**, effective
   **1 Jan 2027**. These make dark-pattern compliance binding for e-commerce entities and add an
   **annual self-audit** plus a **prominently displayed compliance certificate** (AD-14), alongside
   price-history display, sponsored-listing disclosure, and a ban on unrelated bundled fees. (The
   Rules prescribe no audit methodology, format or auditor qualification — a noted gap.)
3. **CCPA Misleading Advertisements & Endorsements Guidelines (2022).** Notified **9 Jun 2022**
   under the Consumer Protection Act, 2019: non-misleading claims, substantiation of objectively
   ascertainable claims, disclaimers that do not contradict the claim, and endorser due diligence /
   material-connection disclosure. This is the **statutory** hook behind AD-15 and AD-16.
4. **ASCI Code (self-regulatory).** The Advertising Standards Council of India's code and influencer
   guidelines add detail on influencer disclosure (including **virtual/AI influencers**) and
   disclaimer legibility. ASCI binds its members; the 2022 CCPA Guidelines add statutory force.

## The 13 dark patterns (AD-01 … AD-13)

Each is one check, keyed to Annexure 1 (names below are verbatim from the notified text). All are
enforceable now (`enforceable_from: live`).

| ID | Pattern (Annexure 1) | What to look for |
|----|----------------------|------------------|
| AD-01 | False Urgency | Timers that reset on reload; unverifiable "only N left" / "X viewing" |
| AD-02 | Basket sneaking | Add-ons, donations, insurance or fees pre-added to the cart |
| AD-03 | Confirm shaming | Decline buttons that guilt-trip the user |
| AD-04 | Forced action | Core task gated behind an unrelated purchase, sign-up or data grab |
| AD-05 | Subscription trap | No easy cancel; opaque auto-renewal; silent trial-to-paid conversion |
| AD-06 | Interface interference | Close/decline/cheaper option visually suppressed |
| AD-07 | Bait and switch | Advertised item/price/outcome swapped for another on action |
| AD-08 | Drip pricing | Mandatory fees/taxes revealed only at checkout |
| AD-09 | Disguised advertisement | Ads/sponsored listings not clearly labelled |
| AD-10 | Nagging | Repeated prompts after a decline |
| AD-11 | Trick Question | Double negatives / ambiguous consent wording |
| AD-12 | SaaS billing | Opaque recurring charges with no ongoing disclosure |
| AD-13 | Rogue Malwares | Ad/UI pushing scareware or deceptive installs |

**Naming corrections vs the brief's shorthand:** the officially notified names are **"Trick
Question"** (not "trick wording") and **"Subscription trap"** (singular). **Auto-renewal
transparency** is folded into the subscription-trap test (AD-05) rather than split into its own check.

**`hard` vs `indicator`.** Objectively testable patterns are typed `hard`: False Urgency (timer
resets), Basket sneaking (pre-ticked add-ons), Subscription trap (no cancel path), Drip pricing
(checkout total exceeds displayed price), Disguised advertisement (no ad label). The rest are
`indicator` — they need judgement about tone, intent or substitution and should be routed to counsel.
Rogue Malwares is typed `indicator` but carries **critical** severity because of the security harm.

## Binding e-commerce duty (AD-14)

- **AD-14** — from **1 Jan 2027**, every e-commerce entity must run an **annual dark-pattern
  self-audit** and **prominently display a compliance certificate** (Consumer Protection
  (E-Commerce) (Amendment) Rules, 2026). `enforceable_from: 2027-01-01`. Before that date, treat it
  as a preparedness flag. Because the Rules prescribe no audit format or auditor qualification, the
  check stays an `indicator`. The exact sub-rule number (reported as r. 4(15)) should be confirmed
  against the gazette.

## Advertising duties (AD-15 … AD-16)

- **AD-15** — influencer / paid endorsements must carry a **clear, upfront material-connection
  disclosure** on each post (e.g. `#ad`, `#sponsored`, "paid partnership"). A bio-only disclosure,
  a disclosure buried in hashtags, or reliance on a platform's built-in tag is not sufficient, and a
  **virtual/AI influencer** must also disclose it is not a real human (2022 CCPA Guidelines; ASCI).
- **AD-16** — advertising claims must be **truthful and substantiable**; claims about objectively
  ascertainable facts need evidence if the CCPA asks, and a disclaimer must not contradict the claim,
  hide material information, or cure a fundamentally false claim (2022 CCPA Guidelines; CPA 2019
  s. 2(28) & s. 21; ASCI Code).

## Sources

- Dark Patterns Guidelines 2023 — gazette text on TaxGuru: <https://taxguru.in/corporate-law/guidelines-prevention-regulation-dark-patterns-2023.html>
- Dark-pattern enforcement & FirstCry — Policy Edge: <https://www.policyedge.in/p/ccpa-dark-pattern-cases-bring-20-lakh-in-penalties-and-interface-changes>
- E-Commerce (Amendment) Rules 2026 explained — SCC Online: <https://www.scconline.com/blog/post/2026/09/14/consumer-protection-e-commerce-amendment-rules-2026-explained/>
- Critique of the 2026 certificate duty — Internet Freedom Foundation: <https://internetfreedom.in/a-certificate-is-not-compliance-and-the-e-commerce-amendment-rules-2026-forget-that/>
- CCPA Misleading Advertisements & Endorsements Guidelines 2022 — Mondaq: <https://www.mondaq.com/india/advertising-marketing-branding/1201534/ccpa-releases-guidelines-for-prevention-of-misleading-advertisements-and-endorsements-for-misleading-advertisements-2022>
- Endorsement guidelines for celebrities/influencers — TaxGuru: <https://taxguru.in/corporate-law/centre-releases-endorsement-guidelines-celebs-social-media-influencers.html>
- ASCI Influencer Guidelines (PDF): <https://www.ascionline.in/social/wp-content/uploads/2025/04/ASCI-Influencer-Guidelines.pdf>

Confirm the 2026 Amendment's exact rule numbers against the notified gazette text before relying on them.

Not legal advice — verify with counsel.
