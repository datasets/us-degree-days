"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
SRC = "https://www.ncei.noaa.gov/pub/data/cirs/climdiv/"
AREA = [F("area", "string", "A state, one of the nine Census Bureau divisions (region), or the Contiguous US (the lower 48 states)."),
        F("area_type", "string", "state, region or nation.", constraints={"enum": ["state", "region", "nation"]})]
HDD = F("heating_degree_days", "integer", "Heating degree days (°F, base 65°F): how far and how long the daily mean temperature fell below 65°F, a measure of heating demand. Population-weighted.")
CDD = F("cooling_degree_days", "integer", "Cooling degree days (°F, base 65°F): how far and how long the daily mean temperature rose above 65°F, a measure of air-conditioning demand. Population-weighted.")
pkg = {
    "name": "us-degree-days",
    "title": "US Heating and Cooling Degree Days by State since 1895",
    "description": "Where Americans live, the weather now calls for about 16% less heating and 29% more cooling than in the early 1900s. 2024 had the fewest heating degree days of any full year since 1895, and 2026 passed 2024's record cooling total by November. Monthly and yearly heating and cooling degree days for each of the lower 48 states, the nine Census divisions and the contiguous US, from NOAA's National Centers for Environmental Information.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "heating degree days", "cooling degree days", "HDD CDD by state", "US degree days since 1895", "heating demand climate change",
        "air conditioning demand US", "population-weighted degree days", "NOAA NCEI nClimDiv", "energy demand weather",
        "degree days 2024 record", "monthly degree days by state", "base 65F degree days",
    ],
    "licenses": [{"name": "other-pd", "title": "US Government work (NOAA NCEI), public domain in the US. Credit NOAA National Centers for Environmental Information.",
                  "path": "https://www.ncei.noaa.gov/pub/data/cirs/climdiv/state-readme.txt"}],
    "sources": [{"title": "NOAA National Centers for Environmental Information (NCEI), nClimDiv statewide, regional and national heating and cooling degree days (climdiv-hddcst, climdiv-cddcst)", "path": SRC},
                {"title": "NOAA NCEI, Climate at a Glance: national time series (same national figures)", "path": "https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/national/time-series/110/hdd/1/0/1895-2026"}],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 75,
               "gate": {"resources": {"monthly": {"key": ["month", "area"], "maxKeyLoss": 0, "minRows": 91000},
                                      "annual": {"key": ["year", "area"], "maxKeyLoss": 0, "minRows": 7500}}}},
    "resources": [
        {"path": "data/degree-days-annual.csv", "name": "annual", "title": "Heating and cooling degree days per year, by state and region, since 1895",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("year", "integer", "Calendar year (complete years only)."), *AREA, HDD, CDD], "primaryKey": ["year", "area"]}},
        {"path": "data/degree-days-monthly.csv", "name": "monthly", "title": "Heating and cooling degree days per month, by state and region, since January 1895",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [F("month", "yearmonth", "Month."), *AREA, HDD, CDD], "primaryKey": ["month", "area"]}},
    ],
    "views": [{
        "name": "heating-cooling",
        "title": "Where Americans live, the weather now calls for about 16% less heating and 29% more cooling than in the early 1900s",
        "description": "Heating degree days (grey) and cooling degree days (black) per year in the contiguous US, population-weighted, 1895 to 2025. 2024 had the fewest heating degree days of any full year; 2026 passed 2024's record cooling total by November.",
        "resourceName": "annual",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 50,
            "x": {"tickFormat": "d", "label": "Year"},
            "y": {"grid": True, "label": "Degree days (°F)", "domain": [0, 5500]},
            "marks": [
                {"type": "line", "x": "year", "y": "heating_degree_days", "stroke": "#8b929d", "strokeWidth": 1.5,
                 "filter": {"field": "area", "eq": "Contiguous US"}},
                {"type": "line", "x": "year", "y": "cooling_degree_days", "stroke": "#111827", "strokeWidth": 1.5,
                 "filter": {"field": "area", "eq": "Contiguous US"}},
                {"type": "text", "staticData": [{"x": 1960, "y": 5150, "t": "Heating"}, {"x": 1960, "y": 1700, "t": "Cooling"}],
                 "x": "x", "y": "y", "text": "t", "fontSize": 11},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
