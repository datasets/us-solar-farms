US solar farms that began operating in 2024 total a record 29.6 GW AC, and Texas now has slightly more large-scale solar capacity than California. This dataset lists about 6,600 US solar facilities of 1 MW DC or more, with location, capacity, year online and design, from the USGS.

## What stands out

- **A boom since 2020.** Of the 132 GW AC of capacity in the database, 93 GW belongs to facilities that began operating in 2020 or later; those that began in 2024 total 29.6 GW, the largest year.
- **Texas edges out California.** In this database Texas has 23.0 GW AC and California 22.9 GW, followed by Florida (11.6 GW) and North Carolina (6.7 GW).
- **Bigger farms.** The largest single entries are Gemini Solar in Nevada (690 MW AC, 2024), Double Back Diamond in Illinois (593 MW, 2024) and Topaz Solar Farm in California (586 MW, 2014). Some projects are listed in parts and add up to more: the four Sun Streams entries in Arizona come to 823 MW, and the nine Edwards Sanborn ones in California to 809 MW.

## Data

### data/us-solar-farms.csv

One row per facility (6,611): name, state and county, coordinates, year online, capacity (MW AC and DC), panel area, mounting (fixed or tracking), system type (ground, rooftop, canopy), battery storage, site type (greenfield, landfill, superfund), agrivoltaic use, community solar and power region. `archive/version.txt` names the USGS release used.

## Caveats

- **Large sites only**: facilities of at least 1 MW DC (a few large rooftop and canopy systems included); small rooftop and residential solar are not.
- **By year first operating**: capacity is grouped by the year a facility began operating, not by later expansions.
- **Coordinates** are a representative point of each array; area includes inverters and other equipment. One source record (Spencer, NY) has an invalid image date (20240231), kept as given.
- **The latest year is incomplete**: sites are added as imagery and records catch up, so 2025 is not complete in this release.
- **AC versus DC**: capacity is given both ways; totals here use AC.

## Source and licence

Source: US Geological Survey and Lawrence Berkeley National Laboratory, United States Large-Scale Solar Photovoltaic Database (USPVDB) v4.0, 14 April 2026, https://energy.usgs.gov/uspvdb/, downloaded 19 December 2026.

Licence: public domain, a US government database. Please credit the USGS USPVDB.

## Upkeep

Updated annually: a GitHub Actions workflow (`.github/workflows/update.yml`) checks for a new USPVDB release each month, rebuilds the CSV and commits it after the data gate passes; USGS publishes new versions about once a year.
