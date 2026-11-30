# Online Safety — Singapore compliance guide

This domain applies mainly where a service **hosts user-generated content** or is an
**online / e-commerce platform**. A purely first-party brochure or commerce site with
no user content is largely out of scope — so **`OSA-01` is the applicability gate**,
and most later checks are **N/A (SKIP)** unless it is met (and several apply only once
the regulator **designates** the service).

Checks for this domain live in `checks/sg/online-safety.yaml` (IDs `OSA-01`–`OSA-08`).

---

## Three overlapping regimes

**1. Broadcasting Act Part 10A — Online Safety (in force 1 Feb 2023).**
IMDA can direct an **online communication service** (e.g. a social media service)
accessible in Singapore to **disable Singapore users' access to egregious content**
(child sexual abuse material, terrorism, incitement to violence, etc.); ignoring a
direction is an offence (→ `OSA-02`). A social media service **designated under
s. 45K** must additionally comply with IMDA's **Code of Practice for Online Safety** —
user-safety tools, child protection, user reporting/resolution and annual
accountability reporting (→ `OSA-03`, and child focus in `OSA-08`).

**2. Online Criminal Harms Act 2023 (OCHA) — in force 1 Feb 2024.**
The Competent Authority can issue **directions** (disabling, stop-communication,
account-restriction, access-blocking, app-removal) to online services to counter
criminal activity, especially **scams and malicious cyber activity** (→ `OSA-04`).
OCHA also empowers **Codes of Practice** for designated online services — the framework
commenced **24 Jun 2024**, and new **Messaging, Social Media and E-Commerce Codes** were
issued on **17 Aug 2026** (→ `OSA-05`).

**3. Online Safety (Relief and Accountability) Act 2025 (OSRAA).**
Passed **5 Nov 2025**; the **Online Safety Commission (OSC)** became operational
**29 Jun 2026** (partial commencement). The OSC gives victims of online harms
(harassment, doxxing, stalking, intimate-image abuse) a fast, out-of-court route to
**binding directions** — content removal/restriction, account disabling, or platform
blocking — that reach the poster, the group/page admin and the hosting platform
(→ `OSA-07`). A 2025 IMDA study found platforms took ~5+ days to act on valid reports,
which drove the reform; prompt in-service reporting and takedown reduce exposure
(→ `OSA-06`).

---

## How to apply the gate

1. **`OSA-01`** — does the service host user content (posts, messages, reviews) or is
   it a designated platform? If **no**, record it out of scope (OCHA directions and
   OSRAA relief orders can still reach specific hosted content, but the systemic duties
   do not apply) and SKIP `OSA-02`–`OSA-08`.
2. If **yes**, work through the direction-compliance checks (`OSA-02`, `OSA-04`,
   `OSA-07`) and the reporting/child-safety checks (`OSA-06`, `OSA-08`).
3. The **Code-of-Practice** checks (`OSA-03`, `OSA-05`) apply **only once the service is
   designated** — SKIP for a non-designated service, but note designation can be
   extended to platforms with significant reach in Singapore.

---

## Check index

| ID | Title | Statute | From | Type |
|----|-------|---------|------|------|
| OSA-01 | Applicability gate (user content / platform?) | Part 10A + OCHA + OSRAA | live | indicator |
| OSA-02 | Comply with IMDA egregious-content directions | Broadcasting Act Part 10A | 2023-02-01 | indicator |
| OSA-03 | Designated SM service meets Code of Practice | Broadcasting Act s.45K | live | hard |
| OSA-04 | Comply with OCHA directions | OCHA 2023 | 2024-02-01 | indicator |
| OSA-05 | Designated services follow OCHA Codes | OCHA 2023 | 2024-06-24 | indicator |
| OSA-06 | User reporting & timely takedown | IMDA codes + OSRAA | live | indicator |
| OSA-07 | Comply with OSC directions | OSRAA 2025 | 2026-06-29 | indicator |
| OSA-08 | Child-safety measures | Code of Practice for Online Safety | live | indicator |

**Sources.**
- Online Safety Act takes effect 1 Feb 2023: https://www.mddi.gov.sg/newsroom/online-safety-act-takes-effect-on-1-february-2023/
- OCHA (SSO): https://sso.agc.gov.sg/Act/OCHA2023 ; OCHA commencement: https://www.mha.gov.sg/media-room/newsroom/commencement-of-the-online-criminal-harms-act-ocha-on-1-february-2024/
- OCHA Codes issued 17 Aug 2026: https://www.police.gov.sg/media-hub/news/2026/08/20260818_issuance_of_codes_of_practice_under_the_online_criminal_harms_act
- OSRAA / OSC from 29 Jun 2026: https://www.mlaw.gov.sg/online-safety-commission-and-online-safety-relief-and-accountability-act-2025-to-start-on-29-june-2026/

---

Not legal advice — verify with counsel.
