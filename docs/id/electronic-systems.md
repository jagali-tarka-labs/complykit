# Electronic Systems (Indonesia)

A field guide to the checks in [`checks/id/electronic-systems.yaml`](../../checks/id/electronic-systems.yaml).
It covers what an electronic-system operator ("PSE") serving Indonesian users must do —
above all, **registration with Komdigi**. Prefix: **ESO-**.

_Last reviewed: 2026-12-01._

## The legal stack

1. **Electronic Information and Transactions Law ("EIT Law" / "UU ITE")** — **Law No. 11 of 2008**,
   amended by **Law No. 19 of 2016** (first amendment) and **Law No. 1 of 2024** (second amendment).
   It governs electronic transactions, electronic contracts and signatures, and prohibited content.
2. **Government Regulation No. 71 of 2019 (GR 71/2019)** on the Organization of Electronic Systems
   and Transactions — the operative rulebook. It replaced GR 82/2012, split operators into
   **public-scope** and **private-scope** PSEs, and set registration, reliability, security,
   takedown and (for public-scope PSEs only) **data-localisation** duties.
3. **Minister of Communication & Informatics Regulation No. 5 of 2020** (as amended by **Reg. No. 10
   of 2021**) on **Private-Scope PSEs** — the detailed registration-and-sanctions regime, including
   the warning → **access-blocking** sanction ladder.

Regulator: the **Ministry of Communication and Digital Affairs (Komdigi**, formerly **Kominfo)**.

> **The "third amendment" framing is off by one.** UU 1/2024 is the **second** amendment to the EIT
> Law (the first was UU 19/2016). The YAML and this doc use the correct lineage.

## PSE registration is the headline duty

**Every private-scope PSE serving Indonesia must register with Komdigi before it operates** —
**domestic and foreign alike**. The duty does not depend on a local establishment; it bites on any
electronic system **used in Indonesia** (Indonesian-language service, IDR pricing, Indonesian users).

**Enforcement is live, not theoretical.** In **September 2026** Komdigi notified **25 private-scope
PSEs** — including well-known global platforms (reports named OpenAI and Duolingo) — over alleged
non-registration, set a deadline of **22 September 2026**, and issued **written warnings to 7**
providers on **27 September 2026** with the threat of **access blocking**. When Kominfo first ran a
nationwide deadline in mid-2022, it blocked platforms that missed it. Treat **ESO-01 as critical**.

## Data localisation: narrower than people assume

Under GR 71/2019, **only public-scope PSEs** (state institutions and bodies they appoint) **must**
place their electronic systems and data in Indonesia. **Private-scope PSEs may host inside or
outside Indonesia**, unless a **sectoral** rule (e.g. financial-services data) requires onshore
processing. So a private e-commerce or SaaS operator is generally free to host abroad — **ESO-04**
is an indicator that turns on scope classification and any sector overlay.

## The checks

| ID | Check | Type |
|----|-------|------|
| ESO-01 | Private-scope PSE registered with Komdigi | hard |
| ESO-02 | Foreign PSE appoints an Indonesian contact person | indicator |
| ESO-03 | Notice-and-takedown for prohibited content | indicator |
| ESO-04 | Public-scope PSE data localisation | indicator |
| ESO-05 | Electronic certification by a recognised PSrE | indicator |
| ESO-06 | Electronic terms bind under Indonesian law | indicator |
| ESO-07 | System reliability, security, accountability | indicator |
| ESO-08 | Lawful-access requests can be met | indicator |
| ESO-09 | No unregistered operation after a warning (blocking risk) | indicator |

Notes:

- **ESO-05 (electronic certification).** UU 1/2024 requires certified electronic-signature
  providers (PSrE) to be **Indonesian legal entities domiciled in Indonesia**. Uncertified
  e-signatures remain valid but carry weaker evidential weight.
- **ESO-09 escalates ESO-01.** Once a Komdigi warning has issued, continued unregistered operation
  risks the next rung — temporary **access blocking** of the service in Indonesia.
- Several GR 71/2019 article numbers (takedown, reliability, lawful access) are cited by their
  subject and flagged to **verify the exact article** against the regulation text.

## How to run this domain

```bash
.venv/bin/python tools/validate.py validate
.venv/bin/python tools/validate.py checklist --format md > CHECKLIST.md
```

Start by classifying the operator (public vs private scope) and confirming PSE registration on the
public Komdigi register; most other checks follow from that.

## Sources

- PSE registration enforcement (25 PSEs) — [VOI](https://voi.id/en/amp/534594);
  [RRI](https://rri.co.id/en/national/2737064/ministry-calls-25-private-pses-to-complete-registration);
  [VOI — 7 warned](https://voi.id/en/amp/489699)
- GR 71/2019 overview — [Global Compliance News](https://www.globalcompliancenews.com/2019/11/07/indonesia-new-regulation-electronic-systems-transactions-20191028/);
  [ABNR](https://www.abnrlaw.com/en/news/indonesia-issues-important-new-regulation-on-electronic-network-and-information-systems)
- Data localisation (public vs private) — [Baker McKenzie Global Data & Cyber Handbook](https://resourcehub.bakermckenzie.com/en/resources/global-data-privacy-and-cybersecurity-handbook/asia-pacific/indonesia/topics/data-localizationresidency)
- EIT second amendment (UU 1/2024) — [Makarim & Taira](https://www.makarim.com/news/second-amendment-to-indonesia-s-ite-law-what-s-changed);
  [Conventus Law](https://conventuslaw.com/report/indonesia-the-revamped-electronic-information-and-transaction-law)
- Foreign-PSE registration guide — [xpnd.co.id](https://xpnd.co.id/guides/pse-registration-foreign-digital-companies-2026/);
  Komdigi — [komdigi.go.id](https://www.komdigi.go.id)

---

Not legal advice — verify with counsel.
