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
    for kind in ("hddcst", "cddcst"):
        names = sorted(set(re.findall(rf'href="(climdiv-{kind}-v[\d.]+-\d{{8}})"', listing.decode())))
        if not names:
            raise SystemExit(f"no {kind} file in {BASE}")
        _, body = get(base + names[-1])
        if not body.startswith(b"001") or len(body) < 500_000:
            raise SystemExit(f"{names[-1]}: not a degree day file")
        for old in (ROOT / "archive").glob(f"climdiv-{kind}-*"):
            old.unlink()
        (ROOT / "archive" / names[-1]).write_bytes(body)
    _, readme = get(base + "state-readme.txt")
    (ROOT / "archive" / "state-readme.txt").write_bytes(readme)


if __name__ == "__main__":
    main()
