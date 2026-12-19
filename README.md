Where Americans live, the weather now calls for about 16% less heating and 29% more cooling than in the early 1900s. Over 2016-2025 the contiguous US averaged about 4,000 heating degree days a year, down from 4,750 in 1901-1930, and 1,500 cooling degree days, up from 1,150. 2024 set both records: the fewest heating degree days (3,700) and the most cooling degree days (1,600) since 1895. This dataset has monthly and yearly heating and cooling degree days for each of the lower 48 states, nine climate regions and the contiguous US, from NOAA's National Centers for Environmental Information (NCEI).

## What stands out

- **The South warmed most in heating terms.** Comparing 2016-2025 with 1901-1930, Florida needs about 36% less heating, California 23%, Arizona 22% and Texas 21%; the northern Plains (Montana, the Dakotas) about 9% less.
- **Cooling rose most where it was already hot.** Florida gained about 900 cooling degree days a year and Arizona about 750.
- **2024 broke records in many states.** Ten states had their lowest heating degree days on record that year, and five their highest cooling degree days.

## Data

- `data/degree-days-annual.csv`: one row per year and area, 1895-2025 (complete years only).
- `data/degree-days-monthly.csv`: one row per month and area, January 1895 to the latest month (about 92,000 rows).

A degree day measures how far, and for how long, the day's mean temperature sits below 65°F (heating) or above it (cooling). A day averaging 50°F counts 15 heating degree days. Utilities and energy analysts use them to track weather-driven demand.

## Caveats

- **Weighted by population, not area.** State, regional and national figures weight each place by its 2010 Census population, so they track where people live; the weights are fixed, so the changes come from the weather, not from people moving south.
- **Estimated from monthly temperatures.** NCEI derives degree days from adjusted monthly mean temperatures with a statistical method, for climate monitoring. They can differ from official degree day publications built from daily station data.
- **Recent months get revised.** NCEI updates the last two calendar years each month.

## Source and licence

NOAA National Centers for Environmental Information, [nClimDiv](https://www.ncei.noaa.gov/pub/data/cirs/climdiv/) statewide, regional and national degree day files (`climdiv-hddcst` and `climdiv-cddcst`, version dated 7 December 2026), retrieved 19 December 2026 and archived in `archive/` with NCEI's file description. The national figures are the same as NCEI's [Climate at a Glance](https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/national/time-series/110/hdd/1/0/1895-2026) series.

US Government work, public domain in the US. Credit NOAA National Centers for Environmental Information.

Changes made here: fixed-width files reshaped to one row per month and area, heating and cooling joined, state and region names added from NCEI's code table, missing months dropped, and yearly totals summed from complete years. Alaska and Hawaii have no degree day values in the source.

## Upkeep

Living: updated monthly. A GitHub Actions workflow downloads NCEI's newest files on the 12th of each month (after NCEI's monthly release), rebuilds `data/`, checks it with the DataPressr data gate and commits any change.
