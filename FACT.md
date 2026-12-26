# Fact check: us-degree-days

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged). The national monthly and Jan-Dec series match NCEI Climate at a Glance (code 110) exactly, all months 1895-2026.

Independent checks from `archive/climdiv-*cst-*` (code 110 = contiguous US): mean annual HDD 1901-1930 4,746, 2016-2025 4,007 (-15.6%); CDD 1901-1930 1,165, 2016-2025 1,508 (+29.4%). Lowest HDD year 2024 (3,721); highest CDD year 2024 (1,600). States, 2016-2025 vs 1901-1930: HDD Florida -36%, California -23%, Arizona -22%, Texas -21%, Montana/North Dakota/South Dakota -9%; CDD Florida +915, Arizona +742. 2024 was the record-low HDD year in 10 states. 2026 Jan-Nov CDD 1,640 already exceeds 2024's full-year 1,600; 11 states' Jan-Nov 2026 CDD exceed their full-year record (AZ, AR, CA, CO, MS, NM, OK, TN, TX, UT, WY).

Regions: codes 101-109 are Census divisions. Averages of the state figures weighted by 2010 Census population differ from the file by at most 50 degree days in any year 1895-2025 under the Census divisions, and by up to 6,000 under NOAA's climate regions. Example, 2024 heating: code 104 is 5,569, West North Central states average 5,537, NOAA Southeast states 2,015 (Florida to Virginia range 552 to 3,678).

Claims not in the data: population weighting with 2010 Census and the statistical method (archive/state-readme.txt); licence (US Government work).
