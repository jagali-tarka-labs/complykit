# Data Protection & Privacy — South Korea compliance guide

This domain covers how a Korea-facing website, app or platform must handle personal
data under the **Personal Information Protection Act (PIPA)**. PIPA is Korea's single
comprehensive data-protection statute, enforced by the **Personal Information
Protection Commission (PIPC)**. A **major amendment took effect on 15 September 2023**
(most provisions): it **merged the online-service special provisions formerly in the
Network Act into PIPA**, tied administrative fines to **total revenue (up to 3%)**, and
added new data-subject rights phased in by Enforcement Decree.

Checks for this domain live in `checks/kr/data-protection.yaml` (IDs `DP-01`–`DP-10`).

> **Scope note.** PIPA applies to any "personal information controller" that processes
> the personal data of people in Korea. Overseas businesses that target the Korean
> market are treated as in scope and may need a **domestic representative** where
> thresholds are met. The former Network Act online-privacy duties now sit inside PIPA.

---

## What PIPA requires

- **Legal basis + notice at collection (Art 15).** Collect/use on a valid basis —
  usually prior consent, after disclosing purpose, items, retention period and the
  right to refuse. → `DP-01`.
- **Separate, unbundled consent (Arts 16(3), 22, 23).** Marketing, sensitive data and
  third-party provision need their own consent, and the service cannot be withheld for
  declining optional consent. → `DP-02`.
- **Privacy policy (Art 30).** A published "personal information processing policy"
  with purposes, retention, third-party/overseas transfer, outsourcing, rights route
  and the privacy officer's contact. → `DP-03`.
- **Data-subject rights (Arts 35–37).** Access, correction, deletion, and suspension of
  processing / consent withdrawal, acted on without delay. → `DP-04`.
- **Automated-decision rights (Art 37-2).** The right to object to, and get an
  explanation of, fully automated decisions — **effective 15 March 2024**. → `DP-05`.
- **Data portability / "MyData" (Art 35-2).** A right to have data transmitted to
  oneself or another controller, **phased in by Enforcement Decree** sector by sector.
  → `DP-06`.
- **Breach notification (Art 34).** Notify affected individuals **within 72 hours**, and
  report to the **PIPC within 72 hours** where **1,000+ subjects** are affected, where
  sensitive/unique-identifying data is involved, or where the leak came from external
  unauthorised access. → `DP-07`.
- **Cross-border transfers (Art 28-8).** A valid ground beyond consent — law/treaty,
  privacy-policy disclosure of a contract-necessary transfer, a recognised
  certification, or PIPC adequacy recognition. → `DP-08`.
- **Resident registration numbers (Arts 24, 24-2).** RRN processing is **prohibited even
  with consent** unless a statute requires/permits it; other unique IDs need a statutory
  basis or separate consent. → `DP-09`.
- **Privacy officer + safeguards (Arts 29, 31).** Designate a CPO and apply technical/
  managerial/physical safety measures. → `DP-10`.

**What trips a violation.** Collecting data with no Art 15 basis; bundled consent;
a policy missing retention/transfers/CPO; no rights route; no 72-hour breach plan;
overseas transfers with no Art 28-8 ground; collecting an RRN on consent alone.

**Enforcement.** The PIPC investigates and sanctions. Administrative fines run up to
**3% of total revenue** (2023 amendment), and a later amendment (see Watch item) raises
the ceiling to **up to 10%** for the most serious breaches. Non-designation of a CPO can
draw a fine up to **KRW 10 million**, failure to obey a corrective order up to
**KRW 30 million**, and courts may award **punitive damages up to 5×** the loss.

---

## Recent change (in force) — the 2026 PIPA amendment (higher fines)

A further PIPA amendment (promulgated **March 2026**, most provisions in force around
**11 September 2026**, so **in force as of this writing**) raises the top administrative
fine to **up to 10% of total revenue** in high-severity cases — for example breaches affecting **10 million or more**
data subjects, repeated willful/grossly-negligent violations within three years, or
failure to comply with a PIPC corrective order. It also widens breach-notification
triggers to the "possibility of a breach". `DP-07` and `DP-10` are written to current
duties; re-verify the fine ceiling and breach triggers against PIPC before relying on
precise figures.

---

## Sources

- PIPC (English): https://www.pipc.go.kr/eng/
- Korea Law Information Center (English statutes): https://www.law.go.kr/
- PIPC amended-PIPA notice: https://www.pipc.go.kr/eng/user/ltn/new/noticeDetail.do?nttId=2331

---

## Check index

| ID | Title | Statute | Live from | Type |
|----|-------|---------|-----------|------|
| DP-01 | Valid legal basis + notice at collection | PIPA Art 15 | 2023-09-15 | hard |
| DP-02 | Separate, unbundled consent | PIPA Arts 16/22/23 | 2023-09-15 | hard |
| DP-03 | Published privacy policy (Art 30) | PIPA Art 30 | 2023-09-15 | hard |
| DP-04 | Data-subject rights exercisable | PIPA Arts 35–37 | 2023-09-15 | hard |
| DP-05 | Automated-decision objection/explanation | PIPA Art 37-2 | 2024-03-15 | indicator |
| DP-06 | Data portability ("MyData") | PIPA Art 35-2 | 2026-08-20 (phased) | indicator |
| DP-07 | 72-hour breach notification | PIPA Art 34 | 2023-09-15 | hard |
| DP-08 | Cross-border transfer grounds | PIPA Art 28-8 | 2023-09-15 | hard |
| DP-09 | RRN / unique-identifier limits | PIPA Arts 24, 24-2 | 2023-09-15 | hard |
| DP-10 | Privacy officer (CPO) + safeguards | PIPA Arts 29, 31 | 2023-09-15 | indicator |

The **duties** — the 15 Sep 2023 amendment, the 72-hour breach rule and thresholds, the
cross-border transfer grounds, the RRN ban and the fine caps — were **verified on
2026-12-01** against the PIPC and DLA Piper summaries read this session. The **PIPA
primary text was not fetched**, so every **PIPA article number** here (Arts 15, 16(3),
22, 23, 24-2, 28-8, 29, 30, 31, 34, 35-2, 37-2) is **from recall** and each check's
`verification` field says so — confirm them on `law.go.kr`. The Art 37-2 effective date
(15 Mar 2024) is the commonly cited date but sources differ on the statutory trigger,
and the Art 35-2 portability date (~20 Aug 2026 framework decree) is a phased roll-out
still in progress.

---

Not legal advice — verify with counsel.
