# EVLease.net | Cash due, lease payments and home charging

**14 December 2026 · Edition 2 · CC BY 4.0**

What does a low monthly payment leave out? Of 645 vehicle listings across 14 markets, 187 specify an initial amount and a payment schedule we can use. Just one quotes an explicit zero initial amount. Fees can still apply. The other 458 listings lack a comparable schedule, including 22 US estimates already standardized to zero down. Six charger prices are separate.

A Dacia Spring advertised at £229 a month illustrates the difference. Its £687 initial rental replaces the first of 48 payments. The remaining 47 payments bring the sum to £11,450, or £238.54 per month. See listing live-octo-pch-dacia-spring. Among listings with matching market, product, pricing basis, upfront convention, term and annual allowance, 77 change rank after spreading upfront cash. This compares payment schedules only. Vehicles and included services can differ.

## What to open

- Start with [manifest.csv](manifest.csv) for 25 questions, table sizes and comparison links.
- Join any listing ID to [observations.csv](observations.csv) to see the captured terms, publication source and UTC reading time. Grouped tables use all matching rows from that file, with one vote per listing. Example IDs mark endpoints. There is no sales weighting or currency conversion.
- Tables 01 to 17 cover advertised terms, payment schedules, availability, expiries and hardware. Tables 18 to 22 illustrate tax bases. Tables 23 to 25 cover home charging incentives, invoice scenarios and lease bundles.
- Run `python3 build.py` in the extracted folder to rebuild every study and the manifest from the observations and policy inputs. No network or third-party packages are required.

For current options, compare [private leases](https://evlease.net/private-lease), [business leases](https://evlease.net/business-lease), [salary sacrifice](https://evlease.net/salary-sacrifice) and [home chargers](https://evlease.net/ev-chargers). Results change as providers update their pages.

## Reading the prices

This is a point-in-time sample of publicly advertised listings. A listing represents one captured source offer. Different listings may describe similar vehicles. Used and new cars, trim, seller fees, loan approval, tax basis, subsidies, employer terms and vehicle condition can differ. The notes column preserves conditions including the longest illustrated term for flexible offers, used vehicles and grant assumptions. A blank date means no expiry was captured. A source may change after the reading.

Amounts use local currency. Advertised is the monthly amount for vehicles and the one-time or starting amount for hardware. Read pricing and notes before comparing. Blank fields mean unknown or inapplicable. Annual km can be converted or rounded from the published mileage or contract total. The allowance metric uses the recorded annual distance and assumes it is fully used. It excludes running costs.

- **additional** adds the stated initial amount to all scheduled rents.
- **first_included** adds only the remaining rents to the quoted initial amount.
- **unknown** preserves an advertised price or scheme illustration without inferring an initial amount, even when a percentage is quoted without a cash value.
- **normalized** is a source's adjusted illustration. It does not establish cash due at signing.
- **hardware** excludes the listing from vehicle calculations. The advertised amount alone does not establish installation cost or rebate qualification.

Payment sum divided by months gives effective monthly payment, rounded to the nearest cent. Separate or undisclosed charges are outside this calculation. Rank one is the lowest figure in its pool, with equal amounts tied. A positive change means fewer offers are cheaper. Table 08 holds the model label constant too. Differences are descriptive, with no inference about savings or the effect of term or mileage.

## Policy assumptions

All policy tables cite the underlying authorities. Inputs are illustrative. No model list price, tax bracket, qualifying purchase or grant award is inferred from a lease quote.

- NL uses ordinary zero-emission battery cars first admitted in the specified year. The taxable annual addition is 18% in 2026 or 20% in 2027 on the first €30,000, plus 22% on the balance. See also the [Dutch Tax Administration](https://www.belastingdienst.nl/wps/wcm/connect/nl/personeel-en-loon/content/reizen-werk-privegebruik-werknemer-wat-is-mijn-bijtelling).
- UK uses a full tax year at 4% then 5% of P11D value for zero-emission company cars. NL and UK figures are additions to taxable income. Personal tax depends on the individual.
- Belgium shows a ceiling per €1,000 in otherwise qualifying zero-emission business costs. Germany uses the lump-sum method for private use of an eligible pure electric company car, excluding commuting. The gross list price is a multiple of €400 for every example to avoid rounding issues. The German threshold is a price boundary, with no January increase assumed.
- Norway illustrates purchase VAT at 25% above NOK 300,000 in 2026 against a proposed NOK 150,000 threshold. State-aid permission and passage of a threshold are separate. No lease-instalment calculation or prediction for 2028 is implied.
- Charger examples apply one local scheme at a time, before any other aid, within each program's dates. Enhanced caps include the standard benefit. Examples assume qualifying documented costs and show upper bounds. Confirm eligibility, local funding, required approvals, contractor and current product list before ordering. No rebate is deducted from the six observed prices.

## Correction and reuse

This edition supersedes the [earlier five-market release](https://doi.org/10.5281/zenodo.25200385). Do not use its zero-upfront list or derived rankings. Missing upfront amounts had been treated as zero, some initial rentals were added to all monthly payments and earlier reads were mixed with newer listings. This edition uses one December 14 capture per listing and omits unsupported effective costs. Changes between editions measure a change of sample and method.

Credit EVLease.net, *Cash due, lease payments and home charging*, 14 December 2026, edition 2. [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) applies to the compilation and original analysis. Third-party pages and marks remain with their owners.
