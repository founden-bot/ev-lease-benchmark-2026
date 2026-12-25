# Q1 2027 Off-Lease & Used EV Buying Benchmarks (US, UK, Netherlands)

> Primary-source open dataset (ODbL / CC BY 4.0) by [EVLease.net](https://evlease.net/used-ev-buying-guide). Verified 2026-12-25.

Interactive calculators, battery State-of-Health (SoH) checklists, home Level 2 charger comparisons, and live EV insurance/finance links:
- **Global 3-Market Used EV Hub & TCO Calculator:** https://evlease.net/used-ev-buying-guide
- **United States 2024–2025 Off-Lease Guide:** https://evlease.net/us/used-ev-guide
- **United Kingdom Used EV Guide (Pre-April 2025 ECS Exemption):** https://evlease.net/uk/used-ev-guide
- **Netherlands Used EV Guide (16%–17% Bijtelling & ERE Cashback):** https://evlease.net/nl/tweedehands-elektrische-auto-kopen
- **Live JSON & CSV Endpoints:** https://evlease.net/data/used-ev-2027-benchmarks.json · https://evlease.net/data/used-ev-2027-benchmarks.csv
- **Keyless MCP Server v1.9.0 (`compare_used_ev_2027`):** https://evlease.net/api/mcp

## Key 2027 Market Rules (Primary-Source Verified)

| Market | 2027 Tax / Incentive Rule | Home Charger & Insurance Takeaway |
|---|---|---|
| **United States** | IRS Section 25E ($4,000 used EV credit) terminated for vehicles acquired after **Sep 30, 2025** (Public Law 119-21, `irs.gov`). The 2025–2028 auto loan interest deduction applies to **new US-assembled vehicles only**. Experian Q3 2026 mainstream used EV loan avg: **$516/mo** (6.36% Super Prime, 8.85% Prime, 11.16% avg). | Level 2 chargers ~$220–$400 + $1,599 avg US electrician install (`energysage.com`; compare quotes at https://evlease.net/us/ev-charger-installation). 2024 CCS1 EVs need a NACS adapter for Superchargers (https://evlease.net/us/nacs-adapter). |
| **United Kingdom** | EVs first registered **before 1 April 2025** pay only standard VED (£200/yr in 2026/27) and are **permanently exempt from the Expensive Car Supplement** regardless of original list price (`gov.uk`). Post-April 2025 EVs >£50,000 list price pay £440/yr in 2026/27 (£460/yr from April 2027) for 5 years (£2,200+ extra). | 7.4 kW home charger ~£250 hardware + £800–£1,200 install (https://evlease.net/uk/ev-chargers/installation-cost); off-peak EV tariffs cut 8,000 mi charging to ~£200–£260/yr. Or compare approved-used salary sacrifice with insurance bundled (https://evlease.net/uk/salary-sacrifice/used). |
| **Netherlands** | SEPP (€2,000 used subsidy) closed **27 Dec 2024** (`rvo.nl`). A 2024 first-registration (DET) EV locks **16% bijtelling** through 2029 and 2025 locks **17%** through 2030 — vs **20%** on new 2027 EVs (`belastingdienst.nl`). **30% MRB discount** holds through 2028 (`rijksoverheid.nl`). | Saldering ends 1 Jan 2027; home-charged kWh earn Dutch **ERE-vergoeding** cashback (https://evlease.net/nl/ere-vergoeding-thuisladen). 11 kW mobile wallboxes from €165–€193 (https://evlease.net/nl/thuislaadpaal). |

## Battery Health (SoH) Standards for 2024–2025 Off-Lease EVs

- **Average degradation:** 1.8% to 2.3% per year (`geotab.com`; top models ~1.0%/yr; heavy >100 kW DC fast charging & hot climates add ~0.4%–0.7%/yr).
- **Target SoH on a 2024–2025 lease return:** **92% to 96% SoH** (flag below 90% for cell-level inspection).
- **Modern battery replacement rate:** ~0.3% non-recall replacement rate on 2022+ EVs (`recurrentauto.com`, down from ~2% on 2017–2021).
- **EU Euro 7 legal durability floor (Regulation (EU) 2024/1257):** 80% usable energy at 5 years / 100,000 km and 72% at 8 years / 160,000 km.

## Lowest 20 Verified US 2024–2025 Off-Lease Transaction Prices

Source: Washington State Department of Licensing title records through 2026-11-30 (`data.wa.gov`, ODbL). Full 50-row cohort table in [used-ev-2027-off-lease-benchmarks.csv](./used-ev-2027-off-lease-benchmarks.csv).

| Year & Model | Median Price | Middle 50% (IQR) | Sales | Median Miles | Battery Warranty |
|---|---:|---|---:|---:|---|
| 2025 Nissan Leaf | $16,605 | $15,361–$18,959 | 130 | 15,655 mi | 8 years or 100,000 miles |
| 2024 Nissan Leaf | $19,991 | $18,687–$20,956 | 60 | 16,303 mi | 8 years or 100,000 miles |
| 2024 Volkswagen ID.4 | $23,750 | $21,925–$29,855 | 34 | 17,844 mi | 8 years or 100,000 miles |
| 2024 Kia Niro EV | $23,845 | $22,124–$25,655 | 48 | 15,934 mi | 10 years or 100,000 miles (2nd-owner powertrain 5 yr/60k) |
| 2024 Hyundai Kona Electric | $23,995 | $22,889–$25,999 | 29 | 17,261 mi | 10 years or 100,000 miles (2nd-owner powertrain 5 yr/60k) |
| 2024 Mini Cooper SE | $24,189 | $22,539–$25,389 | 25 | 15,086 mi | 8 years or 100,000 miles |
| 2024 Polestar 2 | $24,400 | $22,863–$26,475 | 99 | 19,505 mi | 8 years or 100,000 miles |
| 2024 Chevrolet Equinox EV | $24,992 | $23,994–$27,249 | 64 | 18,120 mi | 8 years or 100,000 miles |
| 2025 Kia Niro EV | $24,993 | $24,048–$25,725 | 15 | 7,827 mi | 10 years or 100,000 miles (2nd-owner powertrain 5 yr/60k) |
| 2024 Toyota bZ4X | $25,714 | $24,000–$26,965 | 45 | 19,287 mi | 8 years or 100,000 miles |
| 2024 Nissan Ariya | $25,993 | $23,203–$28,500 | 182 | 18,847 mi | 8 years or 100,000 miles |
| 2024 Hyundai Ioniq 6 | $26,000 | $25,475–$28,320 | 36 | 19,417 mi | 10 years or 100,000 miles (2nd-owner powertrain 5 yr/60k) |
| 2024 Subaru Solterra | $26,295 | $25,150–$28,398 | 34 | 16,829 mi | 8 years or 100,000 miles |
| 2025 Chevrolet Equinox EV | $27,075 | $24,910–$30,019 | 24 | 11,713 mi | 8 years or 100,000 miles |
| 2025 Subaru Solterra | $27,669 | $26,884–$29,850 | 16 | 7,482 mi | 8 years or 100,000 miles |
| 2024 Chevrolet Blazer EV | $27,726 | $25,952–$28,995 | 137 | 19,017 mi | 8 years or 100,000 miles |
| 2025 Toyota bZ4X | $27,727 | $25,500–$29,000 | 25 | 12,180 mi | 8 years or 100,000 miles |
| 2024 Hyundai Ioniq 5 | $27,804 | $25,747–$32,249 | 324 | 19,380 mi | 10 years or 100,000 miles (2nd-owner powertrain 5 yr/60k) |
| 2024 Honda Prologue | $29,034 | $27,205–$31,145 | 51 | 19,853 mi | 8 years or 100,000 miles |
| 2025 Nissan Ariya | $29,600 | $25,800–$33,940 | 21 | 6,610 mi | 8 years or 100,000 miles |

## Machine-Readable Usage

```bash
curl -s https://evlease.net/data/used-ev-2027-benchmarks.json | jq ".us_2024_2025_transaction_prices.rows[:5]"
```
