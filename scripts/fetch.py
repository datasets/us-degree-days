"""Download NOAA NCEI's latest nClimDiv statewide heating and cooling degree day files into archive/.

    python3 scripts/fetch.py

The file names carry a version date (climdiv-hddcst-v1.0.0-YYYYMMDD), so the newest is found in the directory listing.
Older copies in archive/ are removed so the build reads exactly one of each.
"""
import pathlib, re, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://www.ncei.noaa.gov/pub/data/cirs/climdiv/"
UA = {"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
        return r.geturl(), r.read()


def main():
    base, listing = get(BASE)
    base = base if base.endswith("/") else base + "/"
    got = {}
    for kind in ("hddcst", "cddcst"):
        names = set(re.findall(rf'href="(climdiv-{kind}-v[\d.]+-\d{{8}})"', listing.decode()))
        if not names:
            raise SystemExit(f"no {kind} file in {BASE}")
        newest = max(names, key=lambda n: n[-8:])  # by the version date at the end of the name
        _, body = get(base + newest)
        if not body.startswith(b"001") or len(body) < 500_000:
            raise SystemExit(f"{newest}: not a degree day file")
        got[kind] = (newest, body)
    if got["hddcst"][0][-8:] != got["cddcst"][0][-8:]:
        raise SystemExit(f"heating and cooling files have different dates: {got['hddcst'][0]} {got['cddcst'][0]}")
    for kind, (name, body) in got.items():  # replace only once both are in hand
        for old in (ROOT / "archive").glob(f"climdiv-{kind}-*"):
            old.unlink()
        (ROOT / "archive" / name).write_bytes(body)
    _, readme = get(base + "state-readme.txt")
    (ROOT / "archive" / "state-readme.txt").write_bytes(readme)


if __name__ == "__main__":
    main()
