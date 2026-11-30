# App-Store / Platform Policy — India-relevant checks

Scope: Google Play and Apple App Store listing policies that commonly block or
jeopardise an Indian storefront/app listing. Checks carry the **PL-** prefix
(see `checks/app-store.yaml`).

## What "hard" means here

These are **platform policies, not statutes**. In this domain the YAML `statute`
field holds the **policy name**, and `type: hard` means a **clear policy
violation** that risks listing rejection or app removal — a store-blocker — **not**
a breach of law. The `indicator` checks are ones that depend heavily on the app's
nature and are better flagged for review than auto-failed.

## Conditional checks and N/A

Most of these rules only bite for certain apps (apps with accounts, lending apps,
kids apps, apps that track). Every conditional check in the YAML has an explicit
**N/A = pass** branch, so a plain storefront app — e.g. a jewellery catalogue with
no user accounts — is **not false-failed**.

## The real-world trigger for this domain

A live jewellery storefront built on a white-label SaaS shipped with its
`account_cancellation_policy` and FAQ **empty**. Google Play requires **both** a
working **in-app account-deletion method** (PL-01) **and** a **public web URL** for
account/data deletion (PL-02) for any app that supports in-app account creation. A
blank deletion page is a listing risk / Play-blocker, which is why PL-01 and PL-02
are rated **critical** and PL-02 tests the page's **contents** (it must resolve,
show the deletion steps, and name the app/developer), not merely its existence.

Two coupling facts worth remembering:
- The deletion **web URL lives in the Data safety / App content form**, which
  couples PL-02 with **PL-03** (Data safety completeness/consistency).
- The deletion requirement applies **only to apps with in-app account creation**.
  The compliance window has **closed**: the policy went live **7 Dec 2023**, with
  extensions that ran to **31 May 2024**.

## The checks

| ID | Platform | Focus | Type | Severity |
|----|----------|-------|------|----------|
| PL-01 | Play | In-app account deletion | hard | critical |
| PL-02 | Play | Public web deletion URL (must work) | hard | critical |
| PL-03 | Play | Data safety form complete & consistent | hard | high |
| PL-04 | Play | Current target API level | hard | high |
| PL-05 | Play | Sensitive-permission prominent disclosure + consent | hard | high |
| PL-06 | Play | SMS/Call Log default-handler + declaration | hard | high |
| PL-07 | Play | Families / child-directed & content rating | indicator | medium |
| PL-08 | Play | India personal-loan RBI list + NBFC disclosure | hard | high |
| PL-09 | Play | Financial-features / UPI declaration | indicator | medium |
| PL-10 | Apple | In-app account deletion (5.1.1(v)) | hard | high |
| PL-11 | Apple | Accurate App Privacy ("nutrition label") details | hard | high |
| PL-12 | Apple | App Tracking Transparency before tracking | hard | medium |

## Key dates (as of 2026-12-01)

- Play account deletion: live **2023-12-07** (extensions to 31 May 2024).
- Play target API: existing apps **API 35** and new apps/updates **API 36** —
  both **31 Aug 2026**.
- India personal-loan apps on RBI list: new apps **30 Oct 2025**, existing apps
  **28 Jan 2026** — both passed.
- Apple in-app account deletion: effective **30 Jun 2022** (confirmed on Apple's
  news page: deletion required "starting June 30, 2022").
- Apple App Privacy labels: required since **Dec 2020** (date recalled).
- Apple ATT: enforced from iOS 14.5, **Apr 2021** (date recalled).

## Unverified / recalled items

Confirm these against the primary source before relying on them:
- PL-09 (Financial features / UPI declaration) — scope not retrieved; the prior
  help-article id (11609850) now **404s**, so the citation was generalised. Verify
  the current Financial features declaration in Play Console.
- PL-11 / PL-12 effective dates — recalled from memory; the *requirements* are
  confirmed on Apple's pages, but the label mandate (Dec 2020) and ATT (Apr 2021)
  *dates* should be checked against Apple Developer News. (PL-10's 30 Jun 2022
  date is now confirmed.)
- PL-11 / PL-12 Apple guideline sub-numbers were generalised to "5.1 (Privacy)";
  the exact sub-clause should be confirmed against the live Review Guidelines.

## Sources

- Play account deletion: https://support.google.com/googleplay/android-developer/answer/13327111
- Play Data safety: https://support.google.com/googleplay/android-developer/answer/10787469
- Play target API level: https://support.google.com/googleplay/android-developer/answer/11926878
- Play User Data / prominent disclosure: https://support.google.com/googleplay/android-developer/answer/10144311
- Play personal loans (India): https://support.google.com/googleplay/android-developer/answer/9876821
- Apple 5.1.1(v) account deletion: https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion
- Apple App Privacy details: https://developer.apple.com/support/app-privacy-on-the-app-store
- Apple App Tracking Transparency: https://developer.apple.com/documentation/apptrackingtransparency

Not legal advice — verify with counsel.
