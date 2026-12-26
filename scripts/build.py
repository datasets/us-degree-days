"""Build data/*.csv from the nClimDiv degree day files in archive/.

    python3 scripts/build.py
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"
STATES = ["Alabama", "Arizona", "Arkansas", "California", "Colorado", "Connecticut", "Delaware", "Florida", "Georgia", "Idaho",
          "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky", "Louisiana", "Maine", "Maryland", "Massachusetts", "Michigan",
          "Minnesota", "Mississippi", "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey", "New Mexico",
          "New York", "North Carolina", "North Dakota", "Ohio", "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island",
          "South Carolina", "South Dakota", "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington", "West Virginia",
          "Wisconsin", "Wyoming"]
AREAS = {f"{i:03d}": (s, "state") for i, s in enumerate(STATES, 1)}
# In the degree day files, codes 101-109 are the nine Census Bureau divisions, not the NOAA climate regions the readme
# lists for those codes: only the divisions match the averages of the states, weighted by 2010 population.
DIVISIONS = {
    "101": ("New England", "Connecticut|Maine|Massachusetts|New Hampshire|Rhode Island|Vermont"),
    "102": ("Middle Atlantic", "New Jersey|New York|Pennsylvania"),
    "103": ("East North Central", "Illinois|Indiana|Michigan|Ohio|Wisconsin"),
    "104": ("West North Central", "Iowa|Kansas|Minnesota|Missouri|Nebraska|North Dakota|South Dakota"),
    "105": ("South Atlantic", "Delaware|Florida|Georgia|Maryland|North Carolina|South Carolina|Virginia|West Virginia"),
    "106": ("East South Central", "Alabama|Kentucky|Mississippi|Tennessee"),
    "107": ("West South Central", "Arkansas|Louisiana|Oklahoma|Texas"),
    "108": ("Mountain", "Arizona|Colorado|Idaho|Montana|Nevada|New Mexico|Utah|Wyoming"),
    "109": ("Pacific", "California|Oregon|Washington"),
}
AREAS.update({code: (name, "region") for code, (name, _) in DIVISIONS.items()})
AREAS["110"] = ("Contiguous US", "nation")
MISSING = -9999.0


def load(kind, element):
    files = list(A.glob(f"climdiv-{kind}-*"))
    if len(files) != 1:
        raise SystemExit(f"want one {kind} file in archive/, found {len(files)}")
    out = {}
    for ln in files[0].read_text().splitlines():
        if not ln.strip():
            continue
        code, div, el, year = ln[:3], ln[3], ln[4:6], int(ln[6:10])
        if div != "0" or el != element:
            raise SystemExit(f"{files[0].name}: unexpected record {ln[:10]!r}")
        vals = [float(x) for x in ln[10:].split()]
        if len(vals) != 12:
            raise SystemExit(f"{files[0].name}: {ln[:10]} has {len(vals)} months")
        if code in AREAS:
            out[(code, year)] = vals
    return out, files[0].name


def main():
    hdd, hname = load("hddcst", "25")
    cdd, cname = load("cddcst", "26")
    if set(hdd) != set(cdd):
        raise SystemExit("heating and cooling files cover different areas or years")
    order = list(AREAS)
    monthly, annual = [], []
    for code, year in sorted(hdd, key=lambda k: (k[1], order.index(k[0]))):
        name, kind = AREAS[code]
        h, c = hdd[(code, year)], cdd[(code, year)]
        for m in range(12):
            if (h[m] == MISSING) != (c[m] == MISSING):
                raise SystemExit(f"{name} {year}-{m + 1}: one of heating/cooling missing")
            if h[m] == MISSING:
                continue
            if not (0 <= h[m] <= 3000 and 0 <= c[m] <= 1500):
                raise SystemExit(f"{name} {year}-{m + 1}: out of range {h[m]} {c[m]}")
            monthly.append({"month": f"{year}-{m + 1:02d}", "area": name, "area_type": kind,
                            "heating_degree_days": int(h[m]), "cooling_degree_days": int(c[m])})
        if MISSING not in h:
            annual.append({"year": year, "area": name, "area_type": kind,
                           "heating_degree_days": int(sum(h)), "cooling_degree_days": int(sum(c))})
    # A division's average must lie between its lowest and highest state; stops if NCEI ever changes what the codes mean
    year_of = {(r["year"], r["area"]): r for r in annual}
    for year in {r["year"] for r in annual}:
        for name, members in DIVISIONS.values():
            for col in ("heating_degree_days", "cooling_degree_days"):
                v = [year_of[(year, s)][col] for s in members.split("|")]
                if not min(v) - 12 <= year_of[(year, name)][col] <= max(v) + 12:
                    raise SystemExit(f"{name} {year}: {col} outside the range of its states; check the region codes")
    monthly.sort(key=lambda r: (r["month"], order.index(next(k for k, v in AREAS.items() if v[0] == r["area"]))))
    for path, rows in (("degree-days-monthly.csv", monthly), ("degree-days-annual.csv", annual)):
        with open(ROOT / "data" / path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print(hname, cname, len(monthly), "monthly rows;", len(annual), "annual rows; latest", monthly[-1]["month"])


if __name__ == "__main__":
    main()
