# EVLease.net open EV lease and tax-cliff benchmarks, 14 December 2026

Twenty tables on what an electric car costs to lease in December 2026 and which tax rules change at the turn of 2026/2027 (United States, Netherlands, Norway, Belgium, United Kingdom, Germany). Free to use under CC BY 4.0: cite "EVLease.net, open EV lease and tax-cliff benchmarks, 14 December 2026".

## What is in it

- **Lease prices:** 534 EV lease offers, each read on the page it links to (catalog run of 2026-12-13): DE 280, CH 138, NL 59, UK 34, US 23. Sources: leasingmarkt.de (280), gowago.ch (138), elektrischeautolease.nl (59), octopusev.com (34), realcartips.com (22), pnd.leasehackr.com (1).
- **Tax rules:** each rule quoted from its source and read on 14 December 2026 (IRS, ANWB, Norwegian government and electrive, BNP Paribas Fortis, HMRC and the Finance Act 2023, the German income tax rule for company cars).
- Markets with no lease price read on a provider's own page yet (Austria, Belgium, Denmark, France, Ireland, Italy, Norway, Spain, Sweden) appear only in the tax-rule tables.

## How the figures are made

- Effective monthly price = monthly payment + upfront payment / term in months, as EVLease.net shows it. USD uses the site's fixed rates (EUR 1.08, GBP 1.27, CHF 1.13).
- German and Dutch business leases are quoted before VAT, private leases with VAT, as each source states them. US OEM lease payments are RealCarTips' figures normalized to $0 due at signing. Octopus EV payments include its stated initial rental spread over the term.
- Model data (list price, range, battery, P11D) comes from the model catalog, itself read from ev-database.org. A reference list price can differ from a market's fiscal value (Dutch fiscale waarde, German Bruttolistenpreis).
- Every table names its source pages and read day. Nothing is estimated except where a column says so (a tax computed from a stated rule).

## Correction to earlier EVLease.net datasets

EVLease.net's catalog also held offers that no provider published: monthly prices generated from list price times a fixed factor under real lessors' names, and car-rental rows whose only source was a homepage. They are left out of every table here. Datasets EVLease.net published on 12 and 13 December 2026 that contained such rows are withdrawn; their records say so. Use these tables instead.

## Tables

| File | Rows | What it answers |
|---|---|---|
| `t01-ev-tax-cliff-register-2026-2027.csv` | 7 | EV tax cliff register 2026 to 2027: US, NL, NO, BE, UK, DE |
| `t02-netherlands-bijtelling-2026-vs-2027-by-ev-model.csv` | 100 | Netherlands EV bijtelling 2026 vs 2027 vs 2028 by model |
| `t03-norway-ev-vat-2026-2027-2028-by-price.csv` | 17 | Norway EV VAT (MVA) if registered in 2026, 2027 or 2028, by car price |
| `t04-uk-ev-bik-2026-27-vs-2027-28-by-model.csv` | 100 | UK EV company car tax 2026/27 (4%) vs 2027/28 (5%) by model |
| `t05-germany-025-percent-dienstwagen-by-ev-model.csv` | 100 | Germany electric company car: 0.25% rule by model with the lowest Gewerbeleasing |
| `t06-belgium-company-ev-deductibility-by-order-year-2026-2031.csv` | 6 | Belgium zero-emission company car: deductible share by order year, 2026 to 2031 |
| `t07-ev-lease-price-spread-shopping-around-by-model-country.csv` | 71 | How much shopping around saves on the same EV lease, by model and country |
| `t08-advertised-vs-effective-ev-lease-cost-upfront-gap.csv` | 6 | Advertised vs effective EV lease price: what upfront payments add each month |
| `t09-cheapest-ev-lease-by-brand-and-country.csv` | 99 | Cheapest live EV lease by brand and country |
| `t10-ev-lease-cost-per-100km-range-and-per-kwh.csv` | 98 | EV lease value index: monthly cost per 100 km of range and per kWh of battery |
| `t11-ev-lease-price-by-term-length-and-country.csv` | 14 | EV lease price by contract length and country |
| `t12-ev-lease-price-by-annual-mileage-and-country.csv` | 6 | EV lease price by annual mileage allowance and country |
| `t13-ev-lease-price-by-body-style-and-country.csv` | 19 | EV lease price by body style (SUV, hatchback, sedan ...) and country |
| `t14-chinese-brand-vs-other-ev-lease-prices-by-country.csv` | 3 | Chinese-brand EVs (BYD, MG, XPENG ...) vs other EV lease prices by country |
| `t15-business-vs-private-ev-lease-by-model-country.csv` | 32 | Business vs private EV lease: lowest price for the same model and country |
| `t16-ev-lease-provider-index.csv` | 91 | EV lease and finance provider index: offers, models and prices per provider |
| `t17-ev-model-lease-availability-matrix-5-markets.csv` | 98 | Where each EV model can be leased: availability and lowest price across 5 markets |
| `t18-ev-lease-price-by-range-bracket-and-country.csv` | 18 | What extra range costs: EV lease price by WLTP range bracket and country |
| `t19-same-ev-model-lease-price-across-markets-usd.csv` | 25 | Where the same EV is cheapest to lease: one model across markets in USD |
| `t20-zero-upfront-ev-leases-10-cheapest-per-country.csv` | 30 | Ten cheapest zero-upfront EV leases in each of 5 markets |

Each table also comes as JSON with its description, method, columns and links; `manifest.json` lists them all.

Live comparison: https://evlease.net (EV lease deals by country and model, calculators for NL bijtelling, UK BiK, German Dienstwagen and Belgian VAA).
