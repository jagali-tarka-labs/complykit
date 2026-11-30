# E-commerce Tax — Mexico (MX) compliance guide

This domain covers the **digital-economy tax** duties a platform or online seller
owes in Mexico. It is deliberately concise; where rates or thresholds move, the
checks are marked `indicator`. The rules are enforced by the **SAT** (Servicio de
Administración Tributaria).

Checks for this domain live in `checks/mx/ecommerce-tax.yaml` (IDs `TX-01`–`TX-08`).

---

## The regime (in force since 1 June 2020)

Mexico taxes the digital economy through two laws:

**IVA (VAT) on foreign digital services — Ley del IVA, arts. 18-B to 18-M.**
A foreign resident **without a permanent establishment** in Mexico that supplies
**digital services to recipients in Mexico** must:

- **Register with the SAT (RFC)** and appoint a **legal representative** and tax
  domicile in Mexico (**art. 18-D**). → `TX-01`.
- **Charge 16% IVA** and show it separately to the customer (**arts. 18-B, 18-D**).
  → `TX-02`.
- **Issue receipts** with IVA, keep records, and file the **monthly IVA return**
  and informative returns (**art. 18-D**). → `TX-03`.

**Intermediation platforms (marketplaces) — IVA art. 18-J and ISR arts. 113-A to
113-D.** A platform that processes payments for sellers must **withhold**:

- **IVA** on sellers' taxed activities — reported as **50%** of the IVA charged,
  **100%** where the seller gives no RFC — and remit it by the **17th** of the
  following month (**art. 18-J**). → `TX-04`.
- **ISR** from **individual** sellers, at rates by activity (reported as **1%** for
  goods/general services, **2.1%** for ground transport/delivery, **4%** for
  lodging), rising to **20%** where the seller gives no RFC (**art. 113-A**). →
  `TX-05`.
- Platforms must issue **constancias**, remit on time, and account for the seller's
  **definitive-payment** option (**arts. 113-B, 113-C**). → `TX-06`.

The specific percentages are `indicator`-level: they are set by the LISR/LIVA and
the annual *Resolución Miscelánea Fiscal* and should be confirmed against the
current SAT schedule.

## 2026 extension to legal entities (unverified)

The **2026 economic package** reportedly extended platform withholding to **legal
entities (personas morales)** selling through platforms — reported as a **4%** ISR
withholding on gross income, **20%** without an RFC. This is carried as an
**`indicator` marked unverified**: the figures come from a single secondary source
(EY) and the enacted text and effective date should be confirmed against the DOF. →
`TX-07`.

## Enforcement: access blocking

Foreign digital-service providers that ignore their Mexican tax duties can, as a
**last resort** after unmet requirements, have their access to the Mexican market
**temporarily blocked** by the SAT (**IVA arts. 18-H Bis to 18-H Quintus**). This
makes registration and filing gaps high-risk. → `TX-08`.

---

## How to use these checks

1. For a **foreign** digital provider, confirm `TX-01`–`TX-03` (register, charge
   16% IVA, file) — the blocking sanction (`TX-08`) makes these non-optional.
2. For a **marketplace/intermediation platform**, confirm IVA and ISR withholding
   and constancias (`TX-04`–`TX-06`).
3. Treat the specific rates and the 2026 entity-withholding rule (`TX-07`) as
   `indicator`s to confirm against the current LISR/LIVA, the *Resolución
   Miscelánea Fiscal* and SAT guidance.

Not legal advice — verify with counsel.
