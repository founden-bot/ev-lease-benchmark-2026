# EV Lease & Company-Car Tax Benchmark Dataset (December 2026)

Open machine-readable dataset of **2026/27 electric vehicle lease benchmarks, company-car tax rules, and model specifications** across **14 Western markets** (US, UK, Netherlands, Germany, France, Belgium, Norway, Sweden, Denmark, Spain, Italy, Austria, Switzerland, Ireland).

Maintained by **[EVLease.net](https://evlease.net)**: compare all 1022+ live offers with amortized upfront deposits and interactive local tax calculators at [https://evlease.net](https://evlease.net).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25129955.svg)](https://doi.org/10.5281/zenodo.25129955)

Cite as: EVLease.net (2026). *EV Lease and Company-Car Tax Benchmark, December 2026* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25129955

## What is inside

- `countries-ev-tax-2026.csv` / `.json`: Official 2026/27 EV benefit-in-kind and lease tax rules across 14 Western countries (NL 18%/22% bijtelling, UK 4% BiK salary sacrifice, DE 0.25% Dienstwagen up to €100k, US no federal EV credit since 30 Sep 2025, BE 100% deductibility, AT 0% Sachbezug, NO 0% MVA) with official government sources and lowest tracked monthly lease rates.
- `ev-models-lease-benchmarks-2026.csv` / `.json`: 100 electric vehicles with WLTP range, battery kWh, DC peak charging speed, EU catalogue & UK P11D prices, and lowest tracked effective monthly lease cost.

## Highlights (December 2026)

| Country | Key 2026/27 EV Tax Rule | Lowest Tracked Monthly EV Offer | Live Hub |
|---|---|---|---|
| Netherlands (NL) | 18% bijtelling up to €30k (2026) | Dacia Spring, €223/mo (JustLease) | [Compare NL](https://evlease.net/countries/nl) |
| United Kingdom (UK) | 4% BiK (2026/27) · Salary Sacrifice | BYD Dolphin, £170/mo (loveelectric) | [Compare UK](https://evlease.net/countries/uk) |
| Germany (DE) | 0.25% Dienstwagen rule up to €100k | Dacia Spring, €125/mo (LeasingMarkt.de) | [Compare DE](https://evlease.net/countries/de) |
| France (FR) | 70% AEN abatement · Zero CO2 TVS | Citroen e-C3, €235/mo (Beev) | [Compare FR](https://evlease.net/countries/fr) |
| Belgium (BE) | 100% corporate deductibility (2026) · 4% VAA | Renault 5 E-Tech, €312/mo (DirectLease) | [Compare BE](https://evlease.net/countries/be) |
| United States (US) | No federal EV credit since 30 Sep 2025 · EV loan refinance | Chevrolet Equinox EV, $423/mo (Autopay) | [Compare US](https://evlease.net/countries/us) |
| Norway (NO) | 0% MVA up to NOK 500k | Tesla Model 3, 5,763 NOK/mo (Ayvens (LeasePlan / ALD)) | [Compare NO](https://evlease.net/countries/no) |
| Sweden (SE) | 50% förmånsvärde reduction (up to 350k SEK) | MG MG4 Electric, 3,062 SEK/mo (Carla) | [Compare SE](https://evlease.net/countries/se) |
| Denmark (DK) | Reduced BEV registration tax | Tesla Model 3, 3,533 DKK/mo (Ayvens (LeasePlan / ALD)) | [Compare DK](https://evlease.net/countries/dk) |
| Spain (ES) | 30% IRPF benefit-in-kind reduction | BYD Dolphin, €264/mo (Arval (BNP Paribas)) | [Compare ES](https://evlease.net/countries/es) |
| Italy (IT) | 10% EV fringe benefit (vs 50% ICE) | Citroen e-C3, €235/mo (Leasys (Stellantis / Crédit Agricole)) | [Compare IT](https://evlease.net/countries/it) |
| Austria (AT) | 0% Sachbezug · Full VAT deduction ≤ €40k | Skoda Elroq, €381/mo (Porsche Bank Austria) | [Compare AT](https://evlease.net/countries/at) |
| Switzerland (CH) | Cantonal EV tax discounts · 0.9%/mo private share | Jeep Avenger Electric, CHF 291/mo (Gowago.ch) | [Compare CH](https://evlease.net/countries/ch) |
| Ireland (IE) | BIK OMV relief + 0%–22.5% banded rate | Renault 5 E-Tech, €295/mo (Ayvens (LeasePlan / ALD)) | [Compare IE](https://evlease.net/countries/ie) |

## Live Tools & Guides

- [Business EV Lease Comparison](https://evlease.net/business-lease)
- [UK 4% BiK Salary Sacrifice Comparison](https://evlease.net/salary-sacrifice)
- [Private EV Lease Comparison](https://evlease.net/private-lease)
- [US & UK EV Auto Loans & Refinancing](https://evlease.net/ev-loans)
- [Home EV Chargers & NACS Adapters](https://evlease.net/ev-chargers)
- [Machine-Readable Catalog (llms.txt)](https://evlease.net/llms.txt)

## License

Data published under CC BY 4.0 with attribution to [EVLease.net](https://evlease.net).
## December 15-31, 2026 Year-End EV Lease Clearance, Comparisons & Home EV Chargers

Updated **2026-12-14** with 44 new comparison, shortlist, and home EV charger benchmark pages across the US, UK, Germany, Netherlands, Belgium, Switzerland, France, Spain, and Italy:

- Full structured Markdown index (14 regional/tax shortlists, 12 head-to-head EV comparisons, 10 home Level 2 / Type 2 EV charger guides): [`december-2026-ev-lease-clearance-and-chargers.md`](./december-2026-ev-lease-clearance-and-chargers.md)
- Verified Home Level 2 & Type 2 EV Chargers dataset (72 verified hardware entries across US, UK, DE, NL, BE, FR, ES, IT, CH): [`datasets/december-2026-home-ev-chargers-us-uk-eu-ch.csv`](./datasets/december-2026-home-ev-chargers-us-uk-eu-ch.csv) · [JSON](./datasets/december-2026-home-ev-chargers-us-uk-eu-ch.json)
- Live comparison hubs on EVLease.net:
  - Year-End EV Lease Shortlists (US $0-down & Section 179, UK 4% BiK, DE 0.25% Dienstwagen, NL Dec 31 Bijtelling lock, BE 100% Dec 31 cutoff, CH CHF 450): https://evlease.net/deals
  - Head-to-Head EV Lease Comparisons (Model Y vs IONIQ 5, Model 3 vs BYD Seal, Volvo EX40 vs BMW iX1, Kia EV9 vs Rivian R1S, VW ID.4 vs Skoda Enyaq & more): https://evlease.net/compare
  - Home Level 2 & Type 2 EV Chargers (Lectron, Autel Energy, EVIQO, EVDANCE, VEVOR, Mustart Power, A2Z EV, Juice Technology, EcoFlow, Wallbox, myenergi, Silla): https://evlease.net/ev-chargers

## 2026-2027 Localized EV Tax-Cliff & Home Charger Rebate Guides (38 Reports)

- Full index table: [`2027-ev-tax-cliff-and-home-charger-rebates.md`](./2027-ev-tax-cliff-and-home-charger-rebates.md)
- Machine-readable datasets: [`datasets/ev-2027-tax-cliff-and-charger-rebates-guides.csv`](./datasets/ev-2027-tax-cliff-and-charger-rebates-guides.csv) | [`datasets/ev-2027-tax-cliff-and-charger-rebates-guides.json`](./datasets/ev-2027-tax-cliff-and-charger-rebates-guides.json)
- Interactive hub on EVLease.net: [https://evlease.net/guides](https://evlease.net/guides)
- Covers US IRS Section 30C + 9 state utility EV charger rebate guides, UK 4% BiK salary-sacrifice matchups, Netherlands 2026 (18%) vs 2027 (22%) bijtelling & 3x25A laadpalen, Germany 0.25% Dienstwagen & §14a EnWG wallboxes, Switzerland Juice Booster & Tiefgarage charging, and localized France, Norway, Spain, and Italy EV lease & charger guides.
