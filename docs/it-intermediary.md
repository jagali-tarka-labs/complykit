# IT Act / Intermediary Compliance

Checks for the **Information Technology Act, 2000** and the **Information Technology
(Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021**, as amended in 2022
(Grievance Appellate Committee) and again in **2026** (AI/synthetic content; faster takedown and
grievance timelines). Machine-readable checks:
[`checks/it-intermediary.yaml`](../checks/it-intermediary.yaml). ID prefix **IT-**.

> **Timelines moved in 2026.** The IT (Intermediary Guidelines) Amendment Rules, 2026 were notified
> **10 Feb 2026** and took effect **20 Feb 2026**. They cut the lawful-takedown window from **36
> hours to 3 hours**, cut grievance disposal from **15 days to 7 days**, accelerated removal of
> non-consensual intimate/deepfake content (reported as near-immediate / ~2 hours, down from 24
> hours), and added duties on AI-generated content. Any policy still quoting the 2021 figures (36h /
> 24h / 15 days) is out of date.

## Who is an "intermediary"?

Under IT Act s. 2(1)(w), an intermediary is anyone who, on behalf of another person, receives,
stores, or transmits a record, or provides a service with respect to it — web hosts, marketplaces,
social platforms, search engines, and so on.

This matters for e-commerce:

- A **first-party seller** selling its own inventory is generally **not** an intermediary for its
  own listings. The Intermediary Rules are not the right regime for that content.
- The same business **is** an intermediary for the **user-generated content it hosts** — product
  reviews, Q&A, ratings, community posts, and third-party seller listings on a marketplace.
- Getting this wrong cuts both ways: adopting none of the due-diligence duties while hosting user
  content forfeits the **safe harbour** of IT Act s. 79; claiming safe harbour while actually
  selling first-party does not fit the definition. Check **IT-09** first — it decides which of the
  other checks even apply.

Most checks below are gated: *N/A unless the site/app hosts user content.*

## Due diligence (Rule 3)

- **IT-01** — publish the rules/regulations, privacy policy and user agreement, reachable and
  un-gated (r. 3(1)(a)).
- **IT-02** — the rules must tell users the categories of content they may not host — now including
  synthetic content passed off as real — and the consequences (r. 3(1)(b)).
- **IT-03** — publish a **named, India-based Grievance Officer** with working contact details and a
  complaint mechanism (r. 3(2)).
- **IT-04** — the grievance mechanism must acknowledge promptly and **resolve within 7 days** (the
  2026 Amendment cut this from the earlier 15 days).
- **IT-05** — inform users at least once a year, and on significant rule changes, of the rules and
  the consequences of non-compliance (r. 3(1)(f)).
- **IT-06** — remove unlawful content within **3 hours** of a court order or an authorised
  government notification (2026 Amendment; was 36 hours).
- **IT-07** — act on a strongly expedited basis (reported ~2 hours; was 24 hours) on a complaint
  about non-consensual intimate imagery, impersonation, or deepfake/artificially-generated material.
- **IT-08** — retain registration and removed-content records for **180 days** (r. 3(1)(g)–(h)).

## Classification, significant intermediaries, synthetic content

- **IT-09** — assess intermediary-vs-seller classification rather than assuming it (IT Act s.
  2(1)(w), s. 79).
- **IT-10** — a **Significant Social Media Intermediary** (more than **50 lakh** registered users in
  India) owes extra duties under Rule 4: a Chief Compliance Officer, a Nodal Contact Person and a
  Resident Grievance Officer (all India-resident employees), **monthly compliance reports**, and
  lawful first-originator **traceability**. N/A below the threshold.
- **IT-12** — the 2026 Amendment brought **AI / synthetically generated content** into the
  framework: SSMIs and community-facing online-gaming intermediaries must **label or embed traceable
  technical markers/metadata** on synthetic content and deploy detection/flagging so users can tell
  it is AI-generated (reported r. 4(4)).

## Grievance Appellate Committee (2022 amendment)

- **IT-11** — since the 2022 amendment (**Rule 3A**), a user may **appeal a Grievance Officer's
  decision to a Grievance Appellate Committee within 30 days**. The committees were established on
  27 Jan 2023 (S.O. 442(E)) and remain in force in 2026.

## Notes on severity and type

- **hard** checks (IT-01, IT-03) are objectively testable from the public site — a missing Terms
  page or an unnamed Grievance Officer is a clear miss.
- **indicator** checks cover items needing internal process, logs, or classification judgement
  (takedown SLAs, retention, SSMI status, synthetic-content tooling, appeal disclosure) and should
  be routed to counsel.

## Sources

- IT Rules 2021 overview — Trilegal: <https://trilegal.com/knowledge-repository/information-technology-rules-2021/>
- Government FAQ on the Intermediary Rules: <https://static-ai.asianetnews.com/FAQ_Intermediary_Rules_2021.pdf>
- Rules text/summary — Stanford WILMAP: <https://wilmap.stanford.edu/entries/information-technology-intermediary-guidelines-and-digital-media-ethics-code-rules-2021>
- SSMI highlights — Mondaq: <https://www.mondaq.com/india/social-media/1050302/highlights-information-technology-intermediary-guidelines-and-digital-media-ethics-code-rules-2021>
- 2026 Amendment (AI content; faster takedowns) — LiveLaw: <https://www.livelaw.in/articles/ai-generated-content-deepfakes-524064> · Bar & Bench: <https://www.barandbench.com/news/law-policy/centre-amends-it-rules-to-regulate-ai-generated-content-takedown-timelines-reduced> · Mondaq: <https://www.mondaq.com/india/social-media/1747176/meity-notifies-the-it-amendment-rules-2026>
- Grievance Appellate Committee — eGov: <https://egov.eletsonline.com/2022/10/amendments-to-it-rules-2021-notified-provides-for-creation-of-grievance-appellate-committee/> · SFLC: <https://sflc.in/?p=13477>

Verify timelines and exact (post-2026-renumbering) sub-rule citations against the consolidated IT
Rules text on MeitY's website before relying on them; several sub-rule citations above are drawn
from commentary and sources differ after the renumbering.

Not legal advice — verify with counsel.
