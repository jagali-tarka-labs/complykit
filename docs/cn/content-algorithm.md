# Content & Algorithm — China (CN, mainland) compliance guide

This domain covers recommendation algorithms and AI/synthetic content for a website
or app operating in **mainland China**, under the **Internet Information Service
Algorithmic Recommendation Management Provisions** (in force **1 March 2022**), the
**Deep Synthesis Provisions** (in force **10 January 2023**), the **Measures for
Labelling AI-Generated Synthetic Content** + mandatory standard **GB 45438-2025**
(in force **1 September 2025**), and **PIPL Art 24** (automated decision-making).

Checks for this domain live in `checks/cn/content-algorithm.yaml` (IDs `ALG-01`–`ALG-08`).

> **Scope note.** Mainland China only. Hong Kong, Macau and Taiwan are separate and
> **out of scope**. Real-name identity also engages the data-security pack (`DS-05`);
> differential pricing engages the e-commerce pack (`CP-06`).

---

## What the content/algorithm regime requires

- **Algorithm filing + displayed number (Algo Provisions Arts 24, 26).** Providers
  with public-opinion/social-mobilization attributes file their algorithm, run a
  self-assessment, and display the filing number. → `ALG-01`.
- **Turn-off option + tag control (Art 17).** A convenient switch to turn off
  algorithmic recommendation, and controls to select/modify/delete interest tags.
  → `ALG-02`.
- **Automated-decision transparency; marketing opt-out (PIPL Art 24).** Non-targeted
  option / opt-out for personalised marketing; explanation for significant automated
  decisions. → `ALG-03`.
- **AI/synthetic content labelling (Labelling Measures + GB 45438-2025).** Both an
  **explicit** (visible) and an **implicit** (metadata) label on generated content;
  platforms verify and surface them. → `ALG-04`.
- **Deep-synthesis provider duties (Deep Synthesis Provisions).** Separate consent to
  edit a person's biometrics; real-name checks; no unlawful content; labelling of
  misleading synthetic media. → `ALG-05`.
- **Real-identity verification (CSL Art 24; Deep Synthesis Provisions).** The
  Algorithm Provisions themselves do not impose a standalone real-identity duty
  (only Art 7 user-registration management). → `ALG-06`.
- **Minors / elderly protection (Arts 18–19).** Minors/youth mode with anti-addiction
  limits; elderly-user protection and accessibility. → `ALG-07`.
- **No unlawful content or manipulation (Arts 6–15).** No ranking/trending
  manipulation, suppression or amplification of unlawful content; content-review and
  model-governance rules. → `ALG-08`.

**Enforcement.** CAC with MIIT, the Ministry of Public Security and SAMR; remedies
include rectification orders, warnings, fines, service suspension and takedown.

> **Note.** The **Deep Synthesis Provisions** are in force from **10 January 2023**
> (verified via secondary sources). Their specific duties and article numbers in
> `ALG-05` are summarised from recall — confirm the articles against the CAC text.

---

## Sources

- Algorithmic Recommendation Provisions (DigiChina translation): https://digichina.stanford.edu/work/translation-internet-information-service-algorithmic-recommendation-management-provisions-effective-march-1-2022/
- AI-content labelling Measures (China Law Translate): https://www.chinalawtranslate.com/en/ai-labeling/
- AI-content governance (official, People's Daily): https://en.people.cn/n3/2025/0326/c90000-20294303.html
- CAC: http://www.cac.gov.cn/

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| ALG-01 | Algorithm filing + displayed number | Algo Provisions Arts 24/26 | 2022-03-01 | indicator |
| ALG-02 | Turn-off option + tag control | Algo Provisions Art 17 | 2022-03-01 | hard |
| ALG-03 | Automated-decision transparency; opt-out | PIPL Art 24 | 2021-11-01 | hard |
| ALG-04 | AI/synthetic content labelling | Labelling Measures + GB 45438-2025 | 2025-09-01 | hard |
| ALG-05 | Deep-synthesis provider duties | Deep Synthesis Provisions | 2023-01-10 | indicator |
| ALG-06 | Real-identity verification | CSL Art 24 + Deep Synthesis Provisions | 2017-06-01 | indicator |
| ALG-07 | Minors / elderly protection | Algo Provisions Arts 18–19 | 2022-03-01 | indicator |
| ALG-08 | No unlawful content / manipulation | Algo Provisions Arts 6–15 | 2022-03-01 | indicator |

The Algorithm Provisions (in force 1 Mar 2022) were cross-checked against the
DigiChina translation this session, confirming Art 17 (turn-off + tags), Art 24
(filing), Art 26 (filing-number display), Art 27 (security assessment), Arts 18–19
(minors/elderly) and Arts 6/13/14 (content governance / no manipulation); the
translation also shows the Provisions impose **no** standalone real-identity duty, so
`ALG-06` was re-grounded on CSL Art 24. The AI-labelling Measures + GB 45438-2025 (in
force 1 Sep 2025) and the Deep Synthesis Provisions (in force 10 Jan 2023) were
verified via secondary sources on 2026-12-01. PIPL Art 24 and the Deep Synthesis
article numbers are **from recall, not re-checked against the primary text this
session** — confirm on the CAC / NPC sites; each check's `verification` field marks its
status.

---

Not legal advice — verify with counsel.
