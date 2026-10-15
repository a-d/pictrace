#!/usr/bin/env python3
"""Compare each location stub's `dates:` value against the EXIF ground truth
(DateTimeOriginal min/max across images/<year>/<NN_Name>/fulls/*.jpg).

Usage: python3 dates_audit.py [repo_dir]  (default: the checkout this script lives in)

Prints one row per location: stub value, EXIF range (year-relative), and a
verdict. Used to decide the ISO 8601 normalisation; no writes.
"""
import re
import subprocess
import sys
from pathlib import Path

# Repo root: first CLI arg, else the checkout this script lives in (tools/..).
REPO = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent


def stub_dates(path: Path):
    m = re.search(r'^dates:\s*"(.*)"\s*$', path.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else None


def exif_range(fulls: Path):
    files = sorted(p for p in fulls.iterdir() if p.suffix.lower() in (".jpg", ".jpeg"))
    if not files:
        return None
    out = subprocess.run(
        ["exiftool", "-q", "-q", "-s3", "-DateTimeOriginal", *map(str, files)],
        capture_output=True, text=True,
    ).stdout.split()
    # exiftool prints "YYYY:MM:DD HH:MM:SS"; keep only the date part. Berlin's
    # jpgs carry several years of stamps (the location spans seasons), so sort
    # on the full date, not on the leading year alone.
    stamps = sorted(s[:10].replace(":", "-") for s in out if len(s) >= 10)
    if not stamps:
        return None
    lo, hi = stamps[0], stamps[-1]
    return lo if lo == hi else f"{lo}..{hi}"


def main():
    rows = []
    for year_dir in sorted(REPO.glob("images/[0-9][0-9][0-9][0-9]")):
        for loc_dir in sorted(year_dir.iterdir()):
            fulls = loc_dir / "fulls"
            if not fulls.is_dir():
                continue
            # stub file is "<year>-<NN_Name>.html" (mklocations.sh convention)
            rel = f"{year_dir.name}-{loc_dir.name}"
            stub = REPO / "_locations" / f"{rel}.html"
            rows.append((f"{year_dir.name}/{loc_dir.name}",
                         stub_dates(stub) if stub.exists() else None,
                         exif_range(fulls)))

    w = max(len(r[0]) for r in rows)
    for rel, sd, xr in rows:
        print(f"{rel:<{w}} | stub={sd!r:<28} | exif={xr}")
    print(f"\n{len(rows)} locations; "
          f"{sum(1 for r in rows if r[1] is None)} stubs without dates", file=sys.stderr)


if __name__ == "__main__":
    main()
