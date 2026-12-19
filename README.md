83 of the EU's 244 regions had a GDP per person below 75% of the EU average in 2024, after adjusting for price levels; 75% is the line the EU uses to decide which regions get the most cohesion funding. At the other end, the region around Bucharest (Bucureşti-Ilfov) is at 188% of the average, ahead of Noord-Holland and close to Brussels, and Romania as a whole has risen from 35% of the average in 2004, the year of the EU's big eastward enlargement, to 77%. This dataset gives GDP per person in euros and in purchasing power standards, and as a percentage of the EU average, for every NUTS 2 region, country and larger region in the EU, Norway and five candidate countries, each year since 2000, from Eurostat.

## What stands out

- **Eastern Europe has caught up fast**: Poland rose from 52% of the EU average in 2004 to 78% in 2024, and Bulgaria from 35% to 66%, while Greece fell from 95% to 69% and Italy from 114% to 98%.
- **Capital regions pull away**: Prague (192%), Bratislava (153%) and Warsaw (157%) stand far above the rest of their countries.
- **The poorest EU regions are France's overseas departments, Bulgaria's north and the Greek islands of the North Aegean**: Mayotte is at 30% of the EU average, French Guiana at 41%, and north-west Bulgaria and Voreio Aigaio at 42%.

## Data

- `data/eu-regional-gdp.csv`: one row per area and year since 2000: GDP per person in euros, in purchasing power standards (PPS) and as a percentage of the EU average in PPS, with Eurostat's flags. Each row says whether the area is the EU, a country, a NUTS 1 region or a NUTS 2 region.

Purchasing power standards adjust for differences in price levels between countries, so they compare what incomes buy. GDP per person counts output where it is produced but divides by the people who live there, so regions with many commuters coming in (Luxembourg, Brussels, Prague, Hamburg) look richer than their residents are. Ireland's figures, led by Eastern and Midland at 268% of the EU average, are inflated by the profits of multinational companies booked there. Most 2024 regional figures are provisional or estimated and will be revised.

## Source and licence

Eurostat, [Gross domestic product (GDP) at current market prices by NUTS 2 region](https://ec.europa.eu/eurostat/databrowser/view/nama_10r_2gdp/default/table) (nama_10r_2gdp), data updated 10 February 2026. Eurostat data are licensed under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Source: Eurostat.

## Upkeep

Updated annually. Eurostat adds a year of regional GDP each year, usually in February; a GitHub Actions job checks monthly, rebuilds the file from Eurostat's API with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file) and commits to the main branch if it passes. The figures quoted above are for 2024.
