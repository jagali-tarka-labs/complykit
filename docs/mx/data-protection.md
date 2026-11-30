# Data Protection & Privacy — Mexico (MX) compliance guide

This domain covers the law that governs how a Mexican website, app or platform
collects and handles personal data in the **private sector**. Mexico **overhauled
this regime in 2025**, so the first thing to get right is which law — and which
regulator — actually applies now.

Checks for this domain live in `checks/mx/data-protection.yaml` (IDs `DP-01`–`DP-11`).

---

## What changed in 2025 (read this first)

**1. A new law replaced the old one.** A new **Ley Federal de Protección de Datos
Personales en Posesión de los Particulares (LFPDPPP)** was published in the
*Diario Oficial de la Federación* (DOF) on **20 March 2025** and entered into
force on **21 March 2025**. It **abrogated** the 2010 law of the same name. A
privacy notice that still cites the 2010 LFPDPPP is out of date.

**2. The INAI was abolished.** The old data-protection authority — the **Instituto
Nacional de Transparencia, Acceso a la Información y Protección de Datos Personales
(INAI)** — was eliminated by the **constitutional reform on autonomous bodies
published in the DOF on 20 December 2024**. Any notice, policy or help page that
still tells data subjects to complain to the INAI is pointing at a body that no
longer exists.

**3. A new regulator.** Private-sector data-protection oversight, complaints and
sanctioning now sit with the **Secretaría Anticorrupción y Buen Gobierno (SABG)**.
The former powers of the **Secretaría de Economía** in data matters were also
removed. → `DP-11`.

**4. Secondary legislation is still pending.** As of early 2026, commentators
(e.g. the Chambers *Data Protection & Privacy 2026* guide) reported that
organisations were **still awaiting the new Reglamento** (implementing
regulations). The status of the 2010 Reglamento under the new law is **unverified**
here — treat detailed procedural points as subject to the forthcoming regulation
and confirm with counsel.

**Verification note on article numbers.** This repo could not reach the Cámara de
Diputados primary PDF from its environment. Article **text** was therefore
confirmed against the **`mley.mx` article-by-article compendium**, which
reproduces the statute wording: **art. 7** (consent, tacit vs express, and
revocation), **art. 8** (sensitive data = express written consent), **art. 15**
(aviso integral contents), **art. 18** (administrative/technical/physical security
measures), **art. 19** (immediate breach notification to affected subjects) and
**art. 20** (confidentiality). These already differ from the 2010 law's numbering.
A few numbers come from **secondary legal sources only** (EY, KPMG, GT Law, Baker
McKenzie, Chambers, IAPP, usercentrics) and are **not** read in statute text —
**arts. 11, 16, 26, 29, 31, 35, 36** — each flagged in its check's `verification`
field. Confirm all citations against the DOF text; `mley.mx` itself notes its copy
is pending official collation.

---

## The core duties under the 2025 LFPDPPP

**Privacy notice (aviso de privacidad).** The controller (*responsable*) must give
a full notice (**aviso integral, art. 15**) stating its identity and address, the
data processed (flagging sensitive data), each purpose, the means to limit use,
how to exercise ARCO rights, and how changes are communicated. At the point of
direct or electronic collection a **simplified notice (aviso simplificado, art.
16)** must be available, linking to the full notice. → `DP-01`, `DP-02`.

**Consent (consentimiento).** **Tacit consent (art. 7)** is the general rule once
the notice is available, but it must be informed and tied to the stated purposes;
**express** consent is required where the law demands it. A key 2025 change: the
controller can **no longer** rely on purposes merely "compatible or analogous"
with the notice — a **new purpose needs fresh consent (art. 11)**. → `DP-03`.

**Sensitive data (datos personales sensibles).** Processing requires **express and
written consent (art. 8)** — handwritten signature, electronic signature or an
authentication mechanism — and sensitive databases need a justified, legitimate
purpose. → `DP-04`.

**Revocation.** Consent is revocable at any time, without retroactive effect; the
controller must set out the revocation mechanism in the privacy notice (**art. 7**,
final paragraph). → `DP-05`.

**ARCO rights.** Data subjects have the rights of **Acceso, Rectificación,
Cancelación y Oposición**. The controller must name a person or department to
handle requests (**art. 29**) and meet the response deadlines (**art. 31**,
reported as 20 days to respond with a further period to act). → `DP-06`.

**Automated decisions.** The 2025 law adds a right to **oppose automated
processing** that produces legal effects or significantly affects the subject
(**art. 26**). → `DP-07`.

**Security and breaches.** The controller must establish and maintain
**administrative, technical and physical security measures** sized to the risk,
the possible consequences for subjects, the sensitivity of the data and the state
of technology (**art. 18**), keep the data confidential at every stage (**art.
20**), and **notify affected data subjects immediately** (*de forma inmediata*) of
a security breach (*vulneración*) that significantly affects their property or
moral rights (**art. 19**). → `DP-08`, `DP-09`.

**Transfers.** For transfers to third parties, domestic or cross-border, the
controller must pass the privacy notice and consented purposes to the recipient,
who assumes the transferor's obligations (**art. 35**); certain transfers are
exempt from fresh consent (**art. 36**). → `DP-10`.

**Sanctions.** Administrative fines run up to **320,000 UMA** (reported, able to
double for sensitive-data breaches), with criminal sanctions for serious misuse.
Enforcement is by the **SABG**.

---

## How to use these checks

1. Start with `DP-01` and `DP-11`: a notice citing the 2010 law or the INAI is the
   clearest sign the business has not refreshed for the 2025 regime.
2. Walk the collection points (`DP-02`), consent flow (`DP-03`, `DP-04`) and the
   ARCO / revocation / opposition channels (`DP-05`–`DP-07`).
3. Map security and data flows for `DP-08`–`DP-10`.
4. Because the **Reglamento is pending** and some articles are secondary-sourced,
   treat the `indicator` checks and the "unverified" article notes as prompts to
   confirm against the DOF text and counsel.

Not legal advice — verify with counsel.
