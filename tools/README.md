# tools/ — mini-build verification toolbox

Recovered on 2026-10-15 from the sandbox-era work tree (now archived at
`/workspace/projects/pictrace-legacy-20261015/`, `pictrace-work/`) when the repo
was re-cloned fresh. The site has no test suite — these scripts are how rendering
changes were verified during the PT16/PT20 loader work and the PT33/PT34 date
changes, without waiting on full ~1.6 GB builds. All take explicit paths and run
from anywhere.

## build_mini.py — fast synthetic source tree
```
python3 build_mini.py <repo_dir> <mini_src_dir>
```
Builds a tiny Jekyll source tree from the repo's templates and a synthetic
`images/` inventory covering the adversarial cases: same-name locations in
multiple years with different locnums, non-ASCII names, `~` sort keys, an AVIF
pair, and a >5-location year. Runs the repo's own `mklocations.sh` inside it.

## make_fixture.py — file:// fixture for the loader / location pages
```
python3 make_fixture.py <build_dir> <fixture_dir> [only_year]
```
Rewrites absolute URLs to relative (per file depth) and injects a `window.fetch`
stub serving the built location pages, so the async batch loader works from
`file://` — where the browser blocks real fetch. Matches the fixture recipe in
AGENTS.md (PT16).

## compare_builds.py — old-vs-new mini build diff
```
python3 compare_builds.py <old_build> <new_build>
```
Diffs two built trees page-by-page: page sets, spot-popover link equivalence
(new `href` must equal old `data-page`), leftover `data-page` attributes,
per-page byte diffs outside the popover block, and a structural report
(sections, nav links, preloads, titles) for newly added year pages.

## dates_audit.py — stub dates vs EXIF ground truth (read-only)
```
python3 dates_audit.py [repo_dir]
```
Prints, per location: the stub's `dates:` and the EXIF `DateTimeOriginal`
min/max range across its `fulls/*.jpg` (needs `exiftool` on PATH). This is what
surfaced the PT34 London month slip; pairs with `./normdates.sh --check`.

## Typical loop
`build_mini.py` → build both revisions → `compare_builds.py` → `make_fixture.py`
+ manual tap-through for gesture behaviour.
