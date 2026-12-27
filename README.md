Where Americans live, the weather now calls for about 16% less heating and 29% more cooling than in the early 1900s. Over 2016-2025 the contiguous US averaged about 4,000 heating degree days a year, down from 4,750 in 1901-1930, and 1,500 cooling degree days, up from 1,150. 2024 had the fewest heating degree days of any full year since 1895 (3,700) and a record 1,600 cooling degree days, a total 2026 had already passed by November (1,640, with December still to come). This dataset has monthly and yearly heating and cooling degree days for each of the lower 48 states, the nine Census divisions and the contiguous US, from NOAA's National Centers for Environmental Information (NCEI).

## What stands out

- **Heating needs fell most, in percentage terms, in Florida, California, Arizona and Texas.** Comparing 2016-2025 with 1901-1930, Florida needs about 36% less heating, California 23%, Arizona 22% and Texas 21%. New Jersey and Rhode Island come next, with 19%; the northern Plains (Montana, the Dakotas) about 9% less.
- **Cooling rose most, in degree days, where it was already hot.** Florida gained about 900 cooling degree days a year and Arizona about 750; in New England, Washington and Oregon cooling at least doubled, from a low base.
- **Records keep falling.** Ten states had their lowest heating degree days of any full year in 2024; by November 2026, 11 states, among them Texas, California and Arizona, had already passed their highest full-year cooling total on record.

## Data

- `data/degree-days-annual.csv`: one row per year and area, 1895-2025 (complete years only).
- `data/degree-days-monthly.csv`: one row per month and area, January 1895 to the latest month (about 92,000 rows).

A degree day measures how far, and for how long, the day's mean temperature sits below 65°F (heating) or above it (cooling). A day averaging 50°F counts 15 heating degree days. Utilities and energy analysts use them to track weather-driven demand.

## Caveats

- **Regions are the nine Census Bureau divisions,** such as New England, Mountain and Pacific. NCEI's own file description and website give these figures the names of its climate regions ("Southeast", "Northwest"), but they match the population-weighted averages of the states in each Census division and not those of the climate regions. Copies of this dataset from before 26 December 2026 carried the wrong names.
- **Weighted by population, not area.** State, regional and national figures weight each place by its 2010 Census population, so they track where people live; the weights are fixed, so the changes come from the weather, not from people moving south.
- **Estimated from monthly temperatures.** NCEI derives degree days from adjusted monthly mean temperatures with a statistical method, for climate monitoring. They can differ from official degree day publications built from daily station data.
- **Recent months get revised.** NCEI updates the last two calendar years each month, and revises the whole record when the dataset version changes.

## Source and licence

NOAA National Centers for Environmental Information, [nClimDiv](https://www.ncei.noaa.gov/pub/data/cirs/climdiv/) statewide, regional and national degree day files (`climdiv-hddcst` and `climdiv-cddcst`; the version in `archive/`, with NCEI's file description, was dated 7 December 2026 at first publication on 19 December 2026). The national figures are the same as NCEI's [Climate at a Glance](https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/national/time-series/110/hdd/1/0/1895-2026) series.

US Government work, public domain in the US. Credit NOAA National Centers for Environmental Information.

Changes made here: fixed-width files reshaped to one row per month and area, heating and cooling joined, state names added from NCEI's code table, regions named as Census divisions (see Caveats), missing months dropped, and yearly totals summed from complete years. Alaska and Hawaii have no degree day values in the source; NCEI's four National Weather Service regions in the same files are left out.

## Upkeep

Living: updated monthly. A GitHub Actions workflow downloads NCEI's newest files on the 12th of each month (after NCEI's monthly release), rebuilds `data/`, checks it with the DataPressr data gate and commits any change.
