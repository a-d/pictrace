# projectmem - pictrace

_Last updated: 2026-10-15_

## Project purpose
Replace this placeholder with a concise description of what this project does, who it serves, and the main technologies or runtime assumptions.

## Recent issues
- [DONE] #legacy_d833 Legacy issue: fix(locations): London dates follow the EXIF capture range (2026-02-27/28) -> fix(locations): London dates follow the EXIF capture range (2026-02-27/28) (fixed)
- [DONE] #legacy_c3fa Legacy issue: fix(locations): stop resize.sh from wiping the location dates; normalize them to ISO 8601 -> fix(locations): stop resize.sh from wiping the location dates; normalize them to ISO 8601 (fixed)
- [DONE] #legacy_aa2d Legacy issue: fix(gallery): 30fps video pipeline + recut the Faro clip -> fix(gallery): 30fps video pipeline + recut the Faro clip (fixed)
- [DONE] #legacy_a7f1 Legacy issue: fix(images): rotate Thessaloniki DSCF4468(1) 90 degrees ccw (fulls + thumbs) -> fix(images): rotate Thessaloniki DSCF4468(1) 90 degrees ccw (fulls + thumbs) (fixed)
- [DONE] #legacy_53ff Legacy issue: fix(pipeline): stop AVIFs ballooning past their JPEG siblings -> fix(pipeline): stop AVIFs ballooning past their JPEG siblings (fixed)
- [DONE] #legacy_2b13 Legacy issue: fix(pages): generate the missing Helsinki stub + auto-sync location stubs (PT30) -> fix(pages): generate the missing Helsinki stub + auto-sync location stubs (PT30) (fixed)

## Decisions
- ...37 earlier decisions not shown (`pjm search`, or `search_events(query)` via MCP)
- [2026-09-20] PT15 done — lightbox gestures: horizontal trackpad/wheel (≥45 px cumulative, 220 ms quiet-lock absorbs inertia, ctrl/meta+wheel ignored) + one-finger swipe (≥50 px, 1.5× ratio, single-touch only — pinch/pan & touchcancel safe); both delegate to PT1's `.nav-prev`/`.nav-next`. 24/24 stub-DOM harness tests (`.hermes/plan/PT15-tests.js`); owner phone test pending (rides with PT6). Commit `4d2e376`.
- [2026-09-20] PT9 done — exifr 7.1.3 (MIT) + FontAwesome 4.7.0 woff2 (SIL OFL 1.1) self-hosted (`assets/js/vendor/`, `assets/fonts/`) with license files; both verified byte-identical to upstream (sha256). License check: mirroring allowed (MIT/OFL); the EU GDPR risk (third-party CDN embedding) is removed by this change. Browser check: only first-party requests. Commit `81e7fc6`. New `assets/` files committed via `git add -f` (`/assets/` ignore pending owner decision).
- [2026-09-20] PT15 opened — lightbox gestures: horizontal wheel (PC) + one-finger swipe (mobile) for prev/next, reusing PT1's delegation to the `.nav-prev`/`.nav-next` links. Details: `.hermes/plan/PT15-lightbox-gestures.md`.
- [2026-09-20] PT8 done — dead CSS/HTML stripped (commented ::after block, unmatched #gallery-close rules), 24+0→24n+0 (no visual change), dead form attrs removed. Footer `Design:` credit + `.gitignore /assets/` line flagged for owner decision. Commit `5a0e06b`.
- [2026-09-20] PT7 done — `_site` junk (root 3.7 GB + nested 33 MB) deleted, dead `.travis.yml` removed, build excludes added, `/0/` ignores collapsed, `git gc` packed 6,913 loose objects (4.78 GiB → consolidated). Commit `0944396`.
- [2026-09-20] PT6 done — pinch-zoom is lightbox-only (`user-scalable=no` removed; `touch-action: pan-x pan-y` on the gallery; works on modern iOS; desktop/layout unaffected). Aria labels on prev/next/close; owner phone test pending. Commit `fd5a57486ec1f1c7d1cd6022e0fc2de9b11dba96`.
- [2026-09-20] PT6 scope refined per owner: pinch-zoom is wanted on the opened photo only — overview stays fixed, big-screen layout scaling unchanged. Chosen mechanism: drop `user-scalable=no`, apply `touch-action: pan-x pan-y` to the gallery (works on modern iOS too; see .hermes/plan/PT6).
- [2026-09-20] PT3 done — precomputed AVIF set replaces O(N·M) per-image scans (3,821-path equivalence test, 0 mismatches). Fix commit `5af1685c02ed16f54ae63c6eedcc4f71099b4063`.
- [2026-09-20] PT4 done — thumb preloads guarded (AVIF if present, else JPG; no 404 preloads). Fix commit `aebc45b6327391fb85668502ed68ee2a63b0dc61`.
- [2026-09-20] PT5 done — resize.sh `-d` deletes only successfully processed originals (interrupted runs delete nothing; unknown flags warn). Fix commit `03a2c446377a9c0b9cf40745c4442c80b2ac7c4b`.
- [2026-09-20] Source review completed (templates, JS, CSS, scripts, assets, history). Findings + plans in `.hermes/plan/2026-09-20-source-review.md`; PT3–PT9 opened (quick wins), PT10–PT14 deferred (refactors / higher risk).
- [2026-09-20] PT2 done — nav arrows hidden until the slide image is ready (`img-ready` + opacity fade; `@media (scripting: none)` keeps them visible without JS; links stay clickable while hidden). Fix commit `822ad561eeae1903566feb253587900e5e98ab98`.
- [2026-09-20] PT1 done — keyboard navigation via arrow keys (`1f7d83e7b1a834a36e867cae6107ef47e3895f6f`). Task details moved to `.hermes/plan/` (one file per task).
- [2026-09-20] AGENTS.md + KANBAN.md created; PT1/PT2 opened (P2). Lightbox stays hash/`:target`-based — enhancements go through `main.js` + arrow CSS, no re-architecture.
- [2026-09-20] PT2 direction: fade arrows in on image load (opacity, links stay functional) as the primary approach; viewport-anchored arrows kept as fallback if the fade proves insufficient.

## Notes
- docs(pictrace): PT28-PT30 on the board; stub-sync rules in AGENTS.md/.clinerules
- docs(kanban): open PT31 — lightbox navigation must keep loading location batches
- docs(kanban): log PT32 — Thessaloniki DSCF4468(1) rotated 90° ccw
- feat(lightbox): keep loading location batches when the walk reaches the loaded end (PT31)
- docs(pictrace): PT31 on the board; lightbox-driven loading in AGENTS.md
- Add location dates
- Add Lyon
- docs(kanban): PT34 on the board - stub dates preserved by mklocations.sh, ISO 8601
- docs(kanban): PT34 London follow-up commit hash
- chore(tools): recover the mini-build verification toolbox

## Key files
- `AGENTS.md`
- `KANBAN.md`
- `README.md`
- `_layouts/default2.html`
- `assets/css/main.css`
- `bg-blurred.jpg`
- `blur-bg.sh`
- `resize.sh`
- `images/2026/12_Faro/fulls/dolphin15.avif`
- `images/2026/12_Faro/fulls/dolphin15.jpg`
- `images/2026/12_Faro/thumbs/dolphin15.avif`
- `images/2026/12_Faro/thumbs/dolphin15.jpg`
- `video.sh`
- `.gitignore`
- `images/2025/41_Helsinki/fulls/DSCF1139(1).avif`
- `images/2025/41_Helsinki/fulls/DSCF1139(1).jpg`
- `images/2025/41_Helsinki/fulls/DSCF1294(1).avif`
- `images/2025/41_Helsinki/fulls/DSCF1294(1).jpg`
- `images/2025/41_Helsinki/fulls/DSCF1313(1).avif`
- `images/2025/41_Helsinki/fulls/DSCF1313(1).jpg`

## Open questions
- None logged yet.
