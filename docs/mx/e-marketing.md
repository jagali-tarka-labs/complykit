# E-marketing — Mexico (MX) compliance guide

This domain covers direct-marketing compliance for a Mexican business — calls,
SMS and data-driven marketing. Two bodies of law combine: the **Ley Federal de
Protección al Consumidor (LFPC)**, enforced by **PROFECO**, and the 2025 **Ley
Federal de Protección de Datos Personales en Posesión de los Particulares
(LFPDPPP)**.

Checks for this domain live in `checks/mx/e-marketing.yaml` (IDs `EM-01`–`EM-08`).

---

## The REPEP (PROFECO opt-out registry)

**LFPC art. 18** empowers PROFECO to keep a **public registry of consumers who do
not want their data used for marketing or advertising** — the **Registro Público
para Evitar Publicidad (REPEP)**, at `repep.profeco.gob.mx`. **LFPC art. 18 Bis**
then **prohibits** sending advertising to consumers who are registered or who have
said they do not want it, and makes an advertised supplier **co-responsible** for
the handling of consumer data when advertising is sent through third parties.

Scope to get right:

- **REPEP covers phone calls and SMS.** Registered numbers must be suppressed from
  telemarketing campaigns; companies generally have about 30 days from registration
  to stop. → `EM-01`.
- **Do not stretch REPEP to email.** The REPEP is a call/SMS registry. Email
  marketing is governed by the general duties — honour direct opt-outs (`EM-02`)
  and the LFPDPPP consent/opposition rules — rather than by REPEP itself.
- **Financial firms use a different registry.** Banks, insurers and Afores fall
  under **CONDUSEF's Registro Público de Usuarios (REUS)**, not the REPEP. → `EM-07`.

Purpose limitation and third-party co-responsibility under **art. 18 Bis** mean
marketing data may not be repurposed, and lead vendors / agencies must be bound to
the same opt-out and purpose limits. → `EM-03`.

---

## The data-protection layer (LFPDPPP 2025)

Marketing is a **processing purpose**, so the data-protection rules apply on top of
the LFPC:

- **Disclose the marketing purpose** in the aviso de privacidad (**art. 15**), with
  consent handled per the 2025 law (informed tacit consent as the baseline;
  express where required, **art. 7**). → `EM-04`.
- **Offer a refusal of secondary (marketing) use** at or near collection via the
  simplified notice (**art. 16**). → `EM-05`.
- **Honour ARCO opposition** to marketing use, and the right to oppose automated
  processing (**art. 26**; handling under **art. 29**). → `EM-06`.
- **Stop on revocation.** Where marketing relied on consent, revocation must feed
  the suppression list (revocation duty confirmed; exact article unverified). →
  `EM-08`.

> On the 2025 data-protection overhaul — the new LFPDPPP, the abolition of the
> **INAI**, and the new regulator, the **Secretaría Anticorrupción y Buen
> Gobierno** — see `docs/mx/data-protection.md`. A marketing consent flow that
> still references the INAI or the 2010 law is out of date.

---

## How to use these checks

1. Confirm a **REPEP suppression step** exists in every call/SMS campaign
   (`EM-01`) and a working unsubscribe on every channel (`EM-02`).
2. Check vendor contracts bind third-party senders to opt-outs (`EM-03`).
3. Confirm the notice discloses marketing and offers opposition/refusal
   (`EM-04`–`EM-06`, `EM-08`).
4. If the business is financial, verify **REUS** (not just REPEP) suppression
   (`EM-07`).

Not legal advice — verify with counsel.
