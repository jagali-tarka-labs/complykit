# Global Data-Protection / Privacy Law Index

A structured, machine-readable index of data-protection and privacy law across the world —
**208 jurisdictions** (the ~195 UN member states plus major territories such as Hong Kong,
Macau, Taiwan, Gibraltar and the Crown Dependencies). It is a **dataset, not per-country
research**: exactly one honest row per jurisdiction.

> **The YAML is the source of truth.** This table is generated from
> [`../data/privacy-index.yaml`](../data/privacy-index.yaml); if the two ever disagree, trust the YAML.
> This index is **not** validated by `tools/validate.py` (that tool is for the `checks/` compliance
> rules). It is a standalone reference dataset.

## Basis and date

- **Compiled:** 2026-12-01.
- **Basis:** recollection of the two standard global trackers —
  [UNCTAD Data Protection and Privacy Legislation Worldwide](https://unctad.org/page/data-protection-and-privacy-legislation-worldwide) and
  [DLA Piper Data Protection Laws of the World](https://www.dlapiperdataprotection.com/) —
  **through about January 2026**, plus Greenleaf's global survey. The tracker URLs in each
  row's `source` are pointers to where to verify, not pages re-read for this build.
- **Web-verified on 2026-12-01** (tagged `web-verified` in the row notes): India (DPDP phased commencement), Indonesia, Saudi Arabia, UAE (2022 commencement only), Nigeria, Switzerland,
  Thailand, Australia, Vietnam, El Salvador, plus the EU adequacy list (European Commission).
  Rows not in that list rest on tracker recollection and should be reconfirmed before reliance.
- **Honesty over completeness:** where a country has no comprehensive law the row says `none` or
  `sectoral_only` with `law: null` — no statute is invented. Uncertain cases are `draft_bill` or
  carry a verify note.

## The 16 deep packs

Sixteen jurisdictions have a full compliance pack in this repo (`deep_pack: true`): the EU bloc,
IN, US, UK (ISO `GB`), CA, AU, SG, BR, AE, ZA, JP, KR, CN, CH, MX, ID. EU member states appear as
individual rows with `gdpr_model: eu_member` pointing back to the EU pack.

## Legend

**`status`** — is there a comprehensive data-protection law, and is it operative?

| value | meaning |
|---|---|
| `in_force` | Comprehensive law commenced and operative (fully or in substantial part); any pending regulations or authority are noted. |
| `partial` | The statute's own commencement is staged or incomplete (only some provisions proclaimed). |
| `enacted_not_in_force` | Passed but not yet commenced. |
| `draft_bill` | A comprehensive bill is pending; nothing comprehensive is in force yet. |
| `sectoral_only` | No omnibus law — only sector-specific or partial rules. |
| `none` | No comprehensive data-protection law. |

**`gdpr_model`** — relationship to the EU GDPR.

| value | meaning |
|---|---|
| `eu_member` | EU member state; GDPR applies directly. |
| `adequacy` | Third country/territory with an EU adequacy decision. |
| `aligned` | Comprehensive law closely modelled on the GDPR. |
| `influenced` | Law borrows GDPR concepts but diverges materially. |
| `unrelated` | Law not derived from the GDPR tradition. |
| `none` | No comprehensive law to classify. |

## Distribution

| status | count |
|---|---|
| `in_force` | 143 |
| `partial` | 4 |
| `enacted_not_in_force` | 2 |
| `draft_bill` | 15 |
| `sectoral_only` | 7 |
| `none` | 37 |
| **total** | **208** |

## Index

| Code | Country / territory | Law | Status | GDPR model | Regulator | In force | Deep pack |
|---|---|---|---|---|---|---|---|
| AD | Andorra | Qualified Law 29/2021 on Personal Data Protection | `in_force` | `adequacy` | APDA | 2021 |  |
| AE | United Arab Emirates | Federal Decree-Law No. 45 of 2021 (PDPL) + DIFC/ADGM regimes | `in_force` | `aligned` | UAE Data Office (+ DIFC/ADGM Commissioners) | 2022 | yes |
| AF | Afghanistan | — | `none` | `none` | — | — |  |
| AG | Antigua & Barbuda | Data Protection Act 2013 | `in_force` | `influenced` | — | 2013 |  |
| AL | Albania | Law No. 9887/2008 (new GDPR-aligned law 124/2024) | `in_force` | `aligned` | IDP Commissioner | 2008 |  |
| AM | Armenia | Law on Protection of Personal Data 2015 | `in_force` | `aligned` | Personal Data Protection Agency | 2015 |  |
| AO | Angola | Law No. 22/11 (2011) | `in_force` | `influenced` | APD | 2011 |  |
| AR | Argentina | Personal Data Protection Law No. 25.326 (2000) | `in_force` | `adequacy` | AAIP | 2000 |  |
| AT | Austria | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Datenschutzbehörde (DSB) | 2018 |  |
| AU | Australia | Privacy Act 1988 + Privacy and Other Legislation Amendment Act 2024 | `in_force` | `influenced` | OAIC | 1988 | yes |
| AZ | Azerbaijan | Law on Personal Data 2010 | `in_force` | `influenced` | — | 2010 |  |
| BA | Bosnia & Herzegovina | Law on Protection of Personal Data 2006 | `in_force` | `influenced` | Personal Data Protection Agency | 2006 |  |
| BB | Barbados | Data Protection Act 2019 | `in_force` | `aligned` | Data Protection Commissioner | 2021 |  |
| BD | Bangladesh | — | `draft_bill` | `none` | — | — |  |
| BE | Belgium | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Data Protection Authority (APD/GBA) | 2018 |  |
| BF | Burkina Faso | Law No. 010-2004 | `in_force` | `influenced` | CIL | 2004 |  |
| BG | Bulgaria | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Commission for Personal Data Protection (CPDP) | 2018 |  |
| BH | Bahrain | Personal Data Protection Law No. 30 of 2018 | `in_force` | `aligned` | Personal Data Protection Authority | 2019 |  |
| BI | Burundi | — | `none` | `none` | — | — |  |
| BJ | Benin | Digital Code 2017 (Law 2017-20) | `in_force` | `aligned` | APDP | 2018 |  |
| BM | Bermuda | Personal Information Protection Act 2016 (PIPA) | `in_force` | `aligned` | Privacy Commissioner | 2025 |  |
| BN | Brunei | — | `draft_bill` | `none` | — | — |  |
| BO | Bolivia | — | `none` | `none` | — | — |  |
| BR | Brazil | Lei Geral de Proteção de Dados (LGPD, Law 13.709/2018) | `in_force` | `adequacy` | ANPD | 2020 | yes |
| BS | Bahamas | Data Protection (Privacy of Personal Information) Act 2003 | `in_force` | `influenced` | Data Protection Commissioner | 2007 |  |
| BT | Bhutan | — | `none` | `none` | — | — |  |
| BW | Botswana | Data Protection Act 2018 | `in_force` | `aligned` | Information & Data Protection Commission | 2021 |  |
| BY | Belarus | Law on Protection of Personal Data 2021 | `in_force` | `influenced` | National Center for PDP | 2021 |  |
| BZ | Belize | — | `none` | `none` | — | — |  |
| CA | Canada | PIPEDA (+ provincial laws in QC/BC/AB) | `in_force` | `adequacy` | Office of the Privacy Commissioner (OPC) | 2000 | yes |
| CD | Congo (Dem. Rep.) | Digital Code (Ordinance-Law 2023) | `partial` | `influenced` | — | 2023 |  |
| CF | Central African Rep. | — | `none` | `none` | — | — |  |
| CG | Congo (Rep.) | Law No. 29-2019 | `in_force` | `influenced` | — | 2019 |  |
| CH | Switzerland | Revised Federal Act on Data Protection (revFADP/nFADP, SR 235.1) | `in_force` | `adequacy` | FDPIC | 2023-09-01 | yes |
| CI | Côte d'Ivoire | Law No. 2013-450 | `in_force` | `influenced` | ARTCI | 2013 |  |
| CL | Chile | Law 19.628 (1999) + Law 21.719 (2024, comprehensive reform) | `in_force` | `influenced` | (Personal Data Protection Agency, forming under Law 21.719) | 1999 |  |
| CM | Cameroon | — | `sectoral_only` | `none` | — | — |  |
| CN | China | Personal Information Protection Law (PIPL) 2021 | `in_force` | `influenced` | Cyberspace Administration of China (CAC) | 2021-11-01 | yes |
| CO | Colombia | Law 1581 of 2012 | `in_force` | `aligned` | Superintendence of Industry and Commerce (SIC) | 2012 |  |
| CR | Costa Rica | Law No. 8968 (2011) | `in_force` | `aligned` | PRODHAB | 2011 |  |
| CU | Cuba | Law No. 149/2022 on Personal Data Protection | `in_force` | `influenced` | — | 2022 |  |
| CV | Cape Verde | Law No. 133/V/2001 | `in_force` | `influenced` | CNPD | 2001 |  |
| CY | Cyprus | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Commissioner for Personal Data Protection | 2018 |  |
| CZ | Czech Republic | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Office for Personal Data Protection (ÚOOÚ) | 2018 |  |
| DE | Germany | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | BfDI + Länder DPAs | 2018 |  |
| DJ | Djibouti | — | `draft_bill` | `none` | — | — |  |
| DK | Denmark | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Datatilsynet | 2018 |  |
| DM | Dominica | — | `none` | `none` | — | — |  |
| DO | Dominican Republic | Law No. 172-13 (2013) | `in_force` | `influenced` | — | 2013 |  |
| DZ | Algeria | Law No. 18-07 (2018) | `in_force` | `influenced` | National Authority (ANPP) | 2018 |  |
| EC | Ecuador | Organic Law on Protection of Personal Data (LOPDP) 2021 | `in_force` | `aligned` | Superintendence of PDP | 2021 |  |
| EE | Estonia | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Data Protection Inspectorate (AKI) | 2018 |  |
| EG | Egypt | Law No. 151 of 2020 on Personal Data Protection | `in_force` | `influenced` | (Data Protection Centre, pending) | 2020 |  |
| ER | Eritrea | — | `none` | `none` | — | — |  |
| ES | Spain | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | AEPD | 2018 |  |
| ET | Ethiopia | Personal Data Protection Proclamation No. 1321/2024 | `in_force` | `aligned` | — | 2024 |  |
| EU | European Union (bloc) | EU General Data Protection Regulation (Regulation (EU) 2016/679) | `in_force` | `eu_member` | European Data Protection Board (EDPB) + national DPAs | 2018 | yes |
| FI | Finland | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Office of the Data Protection Ombudsman | 2018 |  |
| FJ | Fiji | — | `none` | `none` | — | — |  |
| FM | Micronesia | — | `none` | `none` | — | — |  |
| FO | Faroe Islands | Act on Processing of Personal Data | `in_force` | `adequacy` | Data Protection Authority | 2001 |  |
| FR | France | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | CNIL | 2018 |  |
| GA | Gabon | Law No. 001/2011 | `in_force` | `influenced` | CNPDCP | 2011 |  |
| GB | United Kingdom | UK GDPR + Data Protection Act 2018 | `in_force` | `adequacy` | Information Commissioner's Office (ICO) | 2018 | yes |
| GD | Grenada | — | `none` | `none` | — | — |  |
| GE | Georgia | Law on Personal Data Protection 2023 (GDPR-aligned) | `in_force` | `aligned` | Personal Data Protection Service | 2024 |  |
| GG | Guernsey | Data Protection (Bailiwick of Guernsey) Law 2017 | `in_force` | `adequacy` | ODPA | 2018 |  |
| GH | Ghana | Data Protection Act 2012 (Act 843) | `in_force` | `aligned` | Data Protection Commission | 2012 |  |
| GI | Gibraltar | Gibraltar GDPR + Data Protection Act 2004 | `in_force` | `aligned` | Gibraltar Regulatory Authority | 2018 |  |
| GL | Greenland | Danish Data Protection Act (extended) | `in_force` | `aligned` | Datatilsynet (DK) | 2016 |  |
| GM | Gambia | — | `draft_bill` | `none` | — | — |  |
| GN | Guinea | Law L/2016/037 | `in_force` | `influenced` | Data Protection Authority | 2016 |  |
| GQ | Equatorial Guinea | — | `none` | `none` | — | — |  |
| GR | Greece | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Hellenic DPA (HDPA) | 2018 |  |
| GT | Guatemala | — | `draft_bill` | `none` | — | — |  |
| GW | Guinea-Bissau | — | `none` | `none` | — | — |  |
| GY | Guyana | Data Protection Act 2023 | `in_force` | `aligned` | Data Protection Commissioner | 2023 |  |
| HK | Hong Kong | Personal Data (Privacy) Ordinance (Cap. 486) | `in_force` | `influenced` | PCPD | 1996 |  |
| HN | Honduras | — | `none` | `none` | — | — |  |
| HR | Croatia | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | AZOP | 2018 |  |
| HT | Haiti | — | `none` | `none` | — | — |  |
| HU | Hungary | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | NAIH | 2018 |  |
| ID | Indonesia | Personal Data Protection Law No. 27 of 2022 | `in_force` | `aligned` | (PDP Authority pending) / Ministry of Communication | 2022 | yes |
| IE | Ireland | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Data Protection Commission (DPC) | 2018 |  |
| IL | Israel | Protection of Privacy Law 1981 (amended by Amendment 13, 2024/2025) | `in_force` | `adequacy` | Privacy Protection Authority (PPA) | 1981 |  |
| IM | Isle of Man | Data Protection Act 2018 (applied GDPR) | `in_force` | `adequacy` | Information Commissioner | 2018 |  |
| IN | India | Digital Personal Data Protection Act 2023 + DPDP Rules 2025 | `partial` | `influenced` | Data Protection Board of India | 2025 | yes |
| IQ | Iraq | — | `draft_bill` | `none` | — | — |  |
| IR | Iran | — | `draft_bill` | `none` | — | — |  |
| IS | Iceland | Act on Data Protection No. 90/2018 (GDPR) | `in_force` | `aligned` | Persónuvernd | 2018 |  |
| IT | Italy | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Garante per la protezione dei dati personali | 2018 |  |
| JE | Jersey | Data Protection (Jersey) Law 2018 | `in_force` | `adequacy` | Jersey OIC | 2018 |  |
| JM | Jamaica | Data Protection Act 2020 | `in_force` | `aligned` | Information Commissioner | 2023 |  |
| JO | Jordan | Personal Data Protection Law No. 24 of 2023 | `in_force` | `aligned` | Personal Data Protection Council | 2023 |  |
| JP | Japan | Act on the Protection of Personal Information (APPI, Act 57/2003) | `in_force` | `adequacy` | Personal Information Protection Commission (PPC) | 2005 | yes |
| KE | Kenya | Data Protection Act 2019 | `in_force` | `aligned` | Office of the Data Protection Commissioner (ODPC) | 2019 |  |
| KG | Kyrgyzstan | Law on Personal Information 2008 | `in_force` | `influenced` | — | 2008 |  |
| KH | Cambodia | — | `draft_bill` | `none` | — | — |  |
| KI | Kiribati | — | `none` | `none` | — | — |  |
| KM | Comoros | — | `none` | `none` | — | — |  |
| KN | St Kitts & Nevis | — | `none` | `none` | — | — |  |
| KP | Korea (North) | — | `none` | `none` | — | — |  |
| KR | Korea (South) | Personal Information Protection Act (PIPA) 2011 | `in_force` | `adequacy` | Personal Information Protection Commission (PIPC) | 2011 | yes |
| KW | Kuwait | CITRA Data Privacy Protection Regulation 2021 | `sectoral_only` | `none` | — | 2021 |  |
| KY | Cayman Islands | Data Protection Act 2017 | `in_force` | `aligned` | Ombudsman | 2019 |  |
| KZ | Kazakhstan | Law on Personal Data and its Protection 2013 | `in_force` | `influenced` | Ministry of Digital Development | 2013 |  |
| LA | Laos | Law on Electronic Data Protection 2017 | `in_force` | `influenced` | — | 2017 |  |
| LB | Lebanon | Law No. 81/2018 (e-Transactions and Personal Data) | `in_force` | `influenced` | — | 2018 |  |
| LC | St Lucia | Data Protection Act 2011 | `partial` | `influenced` | — | 2011 |  |
| LI | Liechtenstein | Data Protection Act 2018 (GDPR) | `in_force` | `aligned` | Data Protection Authority | 2018 |  |
| LK | Sri Lanka | Personal Data Protection Act No. 9 of 2022 | `in_force` | `aligned` | Data Protection Authority | 2025 |  |
| LR | Liberia | — | `draft_bill` | `none` | — | — |  |
| LS | Lesotho | Data Protection Act 2011 | `enacted_not_in_force` | `influenced` | — | — |  |
| LT | Lithuania | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | State Data Protection Inspectorate (VDAI) | 2018 |  |
| LU | Luxembourg | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | CNPD | 2018 |  |
| LV | Latvia | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Data State Inspectorate (DVI) | 2018 |  |
| LY | Libya | — | `none` | `none` | — | — |  |
| MA | Morocco | Law No. 09-08 (2009) | `in_force` | `influenced` | CNDP | 2009 |  |
| MC | Monaco | Law No. 1.565 of 2024 on personal data | `in_force` | `influenced` | CCIN/APDP | 2024 |  |
| MD | Moldova | Law No. 133/2011 (new GDPR-aligned law adopted) | `in_force` | `aligned` | National Center for PDP | 2012 |  |
| ME | Montenegro | Law on Personal Data Protection 2008 | `in_force` | `aligned` | AZLP | 2008 |  |
| MG | Madagascar | Law No. 2014-038 | `in_force` | `influenced` | CMIL | 2015 |  |
| MH | Marshall Islands | — | `none` | `none` | — | — |  |
| MK | North Macedonia | Law on Personal Data Protection 2020 (GDPR-aligned) | `in_force` | `aligned` | AZLP | 2020 |  |
| ML | Mali | Law No. 2013-015 | `in_force` | `influenced` | APDP | 2013 |  |
| MM | Myanmar (Burma) | — | `none` | `none` | — | — |  |
| MN | Mongolia | Law on Personal Data Protection 2021 | `in_force` | `aligned` | — | 2021 |  |
| MO | Macau | Personal Data Protection Act (Law 8/2005) | `in_force` | `aligned` | GPDP | 2006 |  |
| MR | Mauritania | Law No. 2017-020 | `in_force` | `influenced` | — | 2017 |  |
| MT | Malta | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | IDPC | 2018 |  |
| MU | Mauritius | Data Protection Act 2017 | `in_force` | `aligned` | Data Protection Office | 2018 |  |
| MV | Maldives | — | `draft_bill` | `none` | — | — |  |
| MW | Malawi | Data Protection Act 2024 | `enacted_not_in_force` | `aligned` | — | — |  |
| MX | Mexico | Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP, 2025) | `in_force` | `influenced` | Secretaría Anticorrupción y Buen Gobierno (SABG) | 2025-03-21 | yes |
| MY | Malaysia | Personal Data Protection Act 2010 (amended 2024) | `in_force` | `aligned` | Personal Data Protection Commissioner | 2013 |  |
| MZ | Mozambique | — | `draft_bill` | `none` | — | — |  |
| NA | Namibia | — | `draft_bill` | `none` | — | — |  |
| NE | Niger | Law No. 2017-28 | `in_force` | `influenced` | HAPDP | 2017 |  |
| NG | Nigeria | Nigeria Data Protection Act 2023 | `in_force` | `aligned` | Nigeria Data Protection Commission (NDPC) | 2023 |  |
| NI | Nicaragua | Law No. 787 (2012) | `in_force` | `influenced` | — | 2012 |  |
| NL | Netherlands | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Autoriteit Persoonsgegevens (AP) | 2018 |  |
| NO | Norway | Personal Data Act 2018 (GDPR) | `in_force` | `aligned` | Datatilsynet | 2018 |  |
| NP | Nepal | Individual Privacy Act 2018 | `in_force` | `influenced` | — | 2018 |  |
| NR | Nauru | — | `none` | `none` | — | — |  |
| NZ | New Zealand | Privacy Act 2020 | `in_force` | `adequacy` | Office of the Privacy Commissioner | 2020 |  |
| OM | Oman | Personal Data Protection Law (Royal Decree 6/2022) | `in_force` | `aligned` | Ministry of Transport, Communications & IT | 2023 |  |
| PA | Panama | Law No. 81 (2019) | `in_force` | `aligned` | ANTAI | 2021 |  |
| PE | Peru | Law No. 29733 (2011) | `in_force` | `aligned` | Autoridad Nacional de Protección de Datos | 2011 |  |
| PG | Papua New Guinea | — | `none` | `none` | — | — |  |
| PH | Philippines | Data Privacy Act of 2012 (RA 10173) | `in_force` | `aligned` | National Privacy Commission (NPC) | 2012 |  |
| PK | Pakistan | — | `draft_bill` | `none` | — | — |  |
| PL | Poland | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | UODO | 2018 |  |
| PR | Puerto Rico | Sectoral only (US territory) | `sectoral_only` | `none` | — | — |  |
| PS | Palestine | — | `draft_bill` | `none` | — | — |  |
| PT | Portugal | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | CNPD | 2018 |  |
| PW | Palau | — | `none` | `none` | — | — |  |
| PY | Paraguay | Law 6534/2020 (credit data only) | `sectoral_only` | `none` | — | 2020 |  |
| QA | Qatar | Law No. 13 of 2016 (PDPPL) | `in_force` | `aligned` | National Cyber Security Agency / Competent Dept. | 2016 |  |
| RO | Romania | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | ANSPDCP | 2018 |  |
| RS | Serbia | Law on Personal Data Protection 2018 (GDPR-aligned) | `in_force` | `aligned` | Commissioner for Information | 2019 |  |
| RU | Russia | Federal Law No. 152-FZ on Personal Data 2006 | `in_force` | `influenced` | Roskomnadzor | 2006 |  |
| RW | Rwanda | Law No. 058/2021 on protection of personal data | `in_force` | `aligned` | National Cyber Security Authority | 2021 |  |
| SA | Saudi Arabia | Personal Data Protection Law (Royal Decree M/19, amended M/148) | `in_force` | `aligned` | SDAIA | 2023-09-14 |  |
| SB | Solomon Islands | — | `none` | `none` | — | — |  |
| SC | Seychelles | Data Protection Act 2003 | `in_force` | `influenced` | — | 2003 |  |
| SD | Sudan | — | `none` | `none` | — | — |  |
| SE | Sweden | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | IMY | 2018 |  |
| SG | Singapore | Personal Data Protection Act 2012 (PDPA) | `in_force` | `aligned` | Personal Data Protection Commission (PDPC) | 2014 | yes |
| SI | Slovenia | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Information Commissioner (IP) | 2018 |  |
| SK | Slovakia | EU General Data Protection Regulation (Regulation (EU) 2016/679) + national implementing law | `in_force` | `eu_member` | Office for Personal Data Protection | 2018 |  |
| SL | Sierra Leone | — | `draft_bill` | `none` | — | — |  |
| SM | San Marino | Law on protection of personal data (2018, GDPR-aligned) | `in_force` | `aligned` | Garante | 2018 |  |
| SN | Senegal | Law No. 2008-12 | `in_force` | `influenced` | Commission de Protection des Données (CDP) | 2008 |  |
| SO | Somalia | Data Protection Act 2023 | `in_force` | `aligned` | National Data Protection Authority | 2023 |  |
| SR | Suriname | — | `none` | `none` | — | — |  |
| SS | South Sudan | — | `none` | `none` | — | — |  |
| ST | Sao Tome & Principe | Law No. 03/2016 | `in_force` | `influenced` | — | 2016 |  |
| SV | El Salvador | Personal Data Protection Law (Decree 144, 2024) | `in_force` | `aligned` | State Cybersecurity Agency | 2024 |  |
| SY | Syria | — | `none` | `none` | — | — |  |
| SZ | Eswatini | Data Protection Act 2022 | `in_force` | `aligned` | Data Protection Authority | 2022 |  |
| TD | Chad | Law No. 007/PR/2015 | `in_force` | `influenced` | ANSICE | 2015 |  |
| TG | Togo | Law No. 2019-014 | `in_force` | `influenced` | Data Protection Authority | 2019 |  |
| TH | Thailand | Personal Data Protection Act B.E. 2562 (2019) | `in_force` | `aligned` | PDPC | 2022 |  |
| TJ | Tajikistan | Law on Personal Data Protection 2018 | `in_force` | `influenced` | — | 2018 |  |
| TL | East Timor (Timor-Leste) | — | `none` | `none` | — | — |  |
| TM | Turkmenistan | Law on Personal Data and its Protection 2017 | `in_force` | `influenced` | — | 2017 |  |
| TN | Tunisia | Organic Law No. 2004-63 | `in_force` | `influenced` | INPDP | 2004 |  |
| TO | Tonga | — | `none` | `none` | — | — |  |
| TR | Turkey | Law No. 6698 on Protection of Personal Data (KVKK) 2016 | `in_force` | `aligned` | KVKK (DPA) | 2016 |  |
| TT | Trinidad & Tobago | Data Protection Act 2011 | `partial` | `influenced` | — | 2012 |  |
| TV | Tuvalu | — | `none` | `none` | — | — |  |
| TW | Taiwan | Personal Data Protection Act 2010 (amended 2023) | `in_force` | `influenced` | Personal Data Protection Commission (est. 2023) | 2012 |  |
| TZ | Tanzania | Personal Data Protection Act 2022 | `in_force` | `aligned` | Personal Data Protection Commission | 2023 |  |
| UA | Ukraine | Law on Protection of Personal Data 2010 | `in_force` | `influenced` | Ombudsman | 2011 |  |
| UG | Uganda | Data Protection and Privacy Act 2019 | `in_force` | `aligned` | Personal Data Protection Office (PDPO) | 2019 |  |
| US | United States | No single federal law — sectoral (COPPA, HIPAA, GLBA) + state comprehensive laws (CCPA, etc.) | `sectoral_only` | `influenced` | FTC + state attorneys general / CPPA (California) | 2020 | yes |
| UY | Uruguay | Law No. 18.331 (2008) | `in_force` | `adequacy` | URCDP | 2008 |  |
| UZ | Uzbekistan | Law on Personal Data 2019 | `in_force` | `influenced` | State Personalization Center | 2019 |  |
| VA | Vatican City | Sectoral/internal rules only | `sectoral_only` | `none` | — | — |  |
| VC | St Vincent | — | `none` | `none` | — | — |  |
| VE | Venezuela | — | `sectoral_only` | `none` | — | — |  |
| VN | Vietnam | Law on Personal Data Protection No. 91/2025/QH15 (PDPL) | `in_force` | `aligned` | Ministry of Public Security | 2026-01-01 |  |
| VU | Vanuatu | — | `none` | `none` | — | — |  |
| WS | Samoa (western) | — | `none` | `none` | — | — |  |
| YE | Yemen | — | `none` | `none` | — | — |  |
| ZA | South Africa | Protection of Personal Information Act (POPIA, Act 4 of 2013) | `in_force` | `aligned` | Information Regulator | 2021 | yes |
| ZM | Zambia | Data Protection Act No. 3 of 2021 | `in_force` | `aligned` | Data Protection Commissioner | 2021 |  |
| ZW | Zimbabwe | Data Protection Act (Cyber and Data Protection Act 2021) | `in_force` | `aligned` | POTRAZ | 2021 |  |

---

Not legal advice — verify with counsel.
