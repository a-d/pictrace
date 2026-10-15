# Pictrace — Kanban

> Board seeded 2026-09-20. Priorities: **P1** core · **P2** important · **P3** nice-to-have · **P4** later.
> Site: https://pictrace.de (GitHub Pages, deploys from `master`). Conventions & current state: [AGENTS.md](AGENTS.md).
> ⚠️ The working tree may carry unrelated WIP (see AGENTS.md) — commit only explicitly named files.

## 📋 Open

| ID | Prio | Task |
|---|---|---|
| PT33 | P3 | Lyon: create `_locations/` stub + `images/` folder — no images yet, location missing entirely |

## 🔵 In progress

_(empty)_

## ⛔ Blocked

_(empty)_

## ⏸️ Deferred

| ID | Prio | Task |
|---|---|---|
| PT10 | P3 | Build via GitHub Actions (Jekyll 4 + plugins) — parked 2026-09-20: keep the default Pages build (trigger-based escape hatch, see plan) |
| PT13 | P4 | Framework evaluation spike: Astro vs Eleventy vs Jekyll-4 (prototype first) — dormant 2026-09-20: gated by the PT10 decision — every outcome except staying on Jekyll requires reopening the deploy question (see plan) |

## ✅ Done

| ID | Prio | Task |
|---|---|---|
| PT1 | P2 | Lightbox: navigate with ← / → arrow keys — ✅ done 2026-09-20 (commit `1f7d83e7b1a834a36e867cae6107ef47e3895f6f`) |
| PT2 | P2 | Lightbox: arrows revealed only once the slide image is ready — ✅ done 2026-09-20 (commit `822ad561eeae1903566feb253587900e5e98ab98`) |
| PT5 | P2 | resize.sh: `-d` deletes only originals whose outputs were created — ✅ done 2026-09-20 (commit `03a2c446377a9c0b9cf40745c4442c80b2ac7c4b`) |
| PT3 | P2 | Build: precomputed AVIF path set replaces per-image scans — ✅ done 2026-09-20 (commit `5af1685c02ed16f54ae63c6eedcc4f71099b4063`) |
| PT4 | P2 | Preload: thumbs preload AVIF when present, else JPG — ✅ done 2026-09-20 (commit `aebc45b6327391fb85668502ed68ee2a63b0dc61`) |
| PT6 | P2 | Zoom: pinch-zoom in the lightbox only; lightbox controls labeled — ✅ done 2026-09-20 (commit `fd5a57486ec1f1c7d1cd6022e0fc2de9b11dba96`); owner phone test 2026-09-20: pinch was blocked by the `.gallery` touch-action (PT12 merge nested the slide inside it) - fixed (commit `c29150f`) |
| PT7 | P3 | Housekeeping: `_site` junk deleted (−3.7 GB), `.travis.yml` removed, Jekyll excludes added, `/0/` ignores collapsed, `git gc` — ✅ done 2026-09-20 (commit `09443960cbdec69e0c1efc8e9f8dd506a9895465`) |
| PT8 | P3 | CSS/HTML hygiene: dead `::after` block + unmatched `#gallery-close` rules removed, `24+0`→`24n+0`, dead form attrs — ✅ done 2026-09-20 (commit `5a0e06b5878c1334a075c74bf946d339df19fba7`) |
| PT9 | P3 | Self-host exifr + FontAwesome: exifr 7.1.3 (MIT) + FA 4.7.0 webfont (SIL OFL 1.1) vendored to `assets/js/vendor/` + `assets/fonts/` with license files; CDN refs removed — ✅ done 2026-09-20 (commit `81e7fc63c38804e73c2fab99c4b38bec1215ac37`) |
| PT15 | P2 | Lightbox gestures: horizontal wheel/trackpad + swipe for prev/next (delegates to PT1's `.nav-prev`/`.nav-next`) — ✅ done 2026-09-20 (commit `4d2e37692e7df2037b95d22aed8e2f7cfae5a750`); owner phone test 2026-09-20: swipe was swallowed by the oversized ::before zones - fixed (commit `bced596`) |
| PT16 | P3 | Per-location pages + progressive single-page loading — ✅ done 2026-09-20 (commits `3fe8a82`, `91b36ad`): index **86.6 KB raw / 10.9 KB gzip** (was 1.34 MB / 72.4 KB), 56 pages + sitemap, `mklocations.sh` generator; loader, boundary arrows, deep-link hop, no-JS path and `content-visibility` heights verified locally. **Unpushed — owner push pending** |
| PT14 | P4 | Repo history: rescue + prune + rewrite executed and **pushed 2026-09-20** — `.git` 3.6 → **1.2 GB**; 170 source files rescued to `pictrace-morocco-sources/`; old `images/fulls/` stripped from history; origin branches deleted; Pages rebuilt — ✅ done 2026-09-20 (commit `c0a35d6`) |
| PT11 | P3 | Image pipeline: AVIF backfill (1468 photos; coverage **1907/1907** fulls+thumbs), parallel `resize.sh` (+`--backfill`/`--coverage`), quality re-tune; AVIFs carry baked orientation + kept metadata (see the 2026-09-20 EXIF correction) — ✅ done 2026-09-20 (commits `8b9470b`, `47a7b1c`, `722208a`; correction `ecd2613`, `ab907c7`). **Unpushed — owner push pending** |
| PT12 | P4 | Scaling: single-page payload — ✅ done 2026-09-20 (commits `1f1b98c`, `69ad0b1`, `4681a48`; follow-up lightbox fix `a6d226d`): merged slides (one `<article>` per photo), micro-trims + whitespace collapse, fragment compaction, baked backdrop, `content-visibility` — −20 % raw / −12.6 % gzip on the single page; the follow-up restored the lightbox stacking after the merge (the fade-in stacking context trapped the overlay: later items above the backdrop, `.close` catcher above the arrows) and the ≤899 px tile-filter re-anchoring; split strategy → PT16. **Fix commit unpushed — owner push pending** |
| PT17 | P2 | Lightbox: tap-to-close on phones (the tap no longer advances; swipes keep prev/next) — owner report: the highlighted image could not be closed — ✅ done 2026-09-20 (commit `49d533b`) |
| PT18 | P2 | Lightbox: pinch-zoom resets when the highlight closes — the gallery blocks pinch, so a leftover zoom was stuck — ✅ done 2026-09-20 (commit `714c9b6`) |
| PT19 | P2 | Lightbox: the X close button paints above the blurred backdrop (owner report: the X sat behind the blur) — the `.close` link is the click-anywhere catcher and must stay below the raised slide item, so the slide paints the glyph — ✅ done 2026-09-20 (commit `42fd7ab`) |
| PT20 | P2 | Quick-links: locations → their page, years → new `/{year}/` pages (lazy like the index) — owner report: the Select popover mixed in-page anchors (`#p-…`) with `/year/location/` fallbacks, and year links landed on a single location — ✅ done 2026-09-20 (commit `98c53b3`) |
| PT21 | P2 | Lightbox: the dark blurred backdrop stays steady across prev/next steps (owner report: it reset with a distracting flash on every step) — ✅ done 2026-09-20 (commit `baf8324`) |
| PT22 | P2 | HTML meta tags: description + canonical + Open Graph/Twitter on all 60 pages (hand-rolled, no plugin) — ✅ done 2026-09-24 (commit `fae4646`) |
| PT23 | P2 | JS minification: committed terser build (`main.min.js`) + `minify.sh` drift check — −4,436 B gzip per first visit — ✅ done 2026-09-24 (commit `854d656`) |
| PT24 | P3 | Drop `class="image"` from tile links (structure-based CSS `.gallery-item > a > picture > img` + JS wiring) — ✅ done 2026-09-24 (commit `dec1fa4`) |
| PT25 | P3 | Tile `<img>`: dropped the inert `width`/`height` (kept `alt=""`) — layout proven identical @1280/800/375 — ✅ done 2026-09-24 (commit `48c07a5`) |
| PT26 | P3 | Drop structural classes (`gallery-item`, `location`, `year`, `lightbox-container`; arrows → `rel="prev"/"next"`) — byte-proven + full browser matrix — ✅ done 2026-09-24 (commit `23f4a1e`) |
| PT27 | P2 | Deep links: eager batch loading until the anchor exists, then the slide opens (hash re-assert; hop = fallback) — ✅ done 2026-09-24 (commit `3fb3c8e`) |
| PT28 | P2 | Video gallery: animated-AVIF video items via `video.sh` (gallery assets only — no template change); Faro dolphin clip recut at 30 fps — ✅ done 2026-09-27 (commits `894711b`, `421afa1`); retro-logged 2026-10-03 |
| PT29 | P2 | Commit attribution: the 2026-09-20…10-03 agent-era commits (98) rewritten from `Hermes Agent <hermes-agent@local>` to `Alexander Dümont <alexander_duemont@web.de>` (owner report) — ✅ done 2026-10-03 (history rewritten; new tip `dc041b43`, **force-push pending**) |
| PT30 | P2 | Helsinki 404: `images/2025/41_Helsinki/` existed but its `_locations/` stub was never generated (owner report) — fix + stub-sync automation (`mklocations.sh --check`, `resize.sh` auto-run, commit guard) — ✅ done 2026-10-03 (commit `2b135f4`) |
| PT31 | P2 | Lightbox: forward navigation keeps loading location batches (prefetch ahead on steps + load-then-continue on the boundary slide; owner report) — ✅ done 2026-10-03 (commit `cf572d5`) |
| PT34 | P2 | Location `dates:` metadata wiped by every `resize.sh` run — `mklocations.sh` rewrote each stub from a fixed heredoc with no `dates:` key; preserve all non-generated keys + normalize the values to ISO 8601 — ✅ done 2026-10-05 (commit `c3fa59d`) |

## Task details

Per-task details live in `.hermes/plan/` — one file per task (local-only, not committed):

| Task | Details |
|---|---|
| PT1 | [`.hermes/plan/PT1.md`](.hermes/plan/PT1.md) — ✅ done 2026-09-20 |
| PT2 | [`.hermes/plan/PT2.md`](.hermes/plan/PT2.md) — ✅ done 2026-09-20 |
| PT3 | [`.hermes/plan/PT3-build-time-liquid-avif-lookup.md`](.hermes/plan/PT3-build-time-liquid-avif-lookup.md) — ✅ done 2026-09-20 |
| PT4 | [`.hermes/plan/PT4-preload-avif-guard.md`](.hermes/plan/PT4-preload-avif-guard.md) — ✅ done 2026-09-20 |
| PT5 | [`.hermes/plan/PT5-resize-sh-delete-safety.md`](.hermes/plan/PT5-resize-sh-delete-safety.md) — ✅ done 2026-09-20 |
| PT6 | [`.hermes/plan/PT6-a11y-quick-wins.md`](.hermes/plan/PT6-a11y-quick-wins.md) — ✅ done 2026-09-20; pinch-overlay fix `c29150f` |
| PT7 | [`.hermes/plan/PT7-housekeeping.md`](.hermes/plan/PT7-housekeeping.md) — ✅ done 2026-09-20 |
| PT8 | [`.hermes/plan/PT8-css-html-hygiene.md`](.hermes/plan/PT8-css-html-hygiene.md) — ✅ done 2026-09-20 |
| PT9 | [`.hermes/plan/PT9-self-host-external-assets.md`](.hermes/plan/PT9-self-host-external-assets.md) — ✅ done 2026-09-20 |
| PT10 | [`.hermes/plan/PT10-github-actions-build.md`](.hermes/plan/PT10-github-actions-build.md) — parked (decision 2026-09-20) |
| PT11 | [`.hermes/plan/PT11-image-pipeline-modernization.md`](.hermes/plan/PT11-image-pipeline-modernization.md) — ✅ done 2026-09-20 (commits `8b9470b`, `47a7b1c`, `722208a`) |
| PT12 | [`.hermes/plan/PT12-scaling-architecture.md`](.hermes/plan/PT12-scaling-architecture.md) — ✅ done 2026-09-20 (commits `1f1b98c`, `69ad0b1`, `4681a48`; lightbox fix `a6d226d`; split strategy → PT16) |
| PT16 | [`.hermes/plan/PT16-per-location-pages.md`](.hermes/plan/PT16-per-location-pages.md) — ✅ done 2026-09-20 (commits `3fe8a82`, `91b36ad`; unpushed) |
| PT13 | [`.hermes/plan/PT13-framework-spike.md`](.hermes/plan/PT13-framework-spike.md) — dormant (gated by PT10, 2026-09-20) |
| PT14 | [`.hermes/plan/PT14-repo-history-size.md`](.hermes/plan/PT14-repo-history-size.md) — ✅ done 2026-09-20 (push verified) |
| PT15 | [`.hermes/plan/PT15-lightbox-gestures.md`](.hermes/plan/PT15-lightbox-gestures.md) — ✅ done 2026-09-20; swipe-over-zone fix `bced596` |
| PT17 | [`.hermes/plan/PT17-mobile-tap-close.md`](.hermes/plan/PT17-mobile-tap-close.md) — ✅ done 2026-09-20 (commit `49d533b`) |
| PT18 | [`.hermes/plan/PT18-zoom-reset.md`](.hermes/plan/PT18-zoom-reset.md) — ✅ done 2026-09-20 (commit `714c9b6`) |
| PT19 | [`.hermes/plan/PT19-lightbox-close-front.md`](.hermes/plan/PT19-lightbox-close-front.md) — ✅ done 2026-09-20 (commit `42fd7ab`) |
| PT20 | [`.hermes/plan/PT20-quick-links.md`](.hermes/plan/PT20-quick-links.md) — ✅ done 2026-09-20 (commit `98c53b3`) |
| PT21 | [`.hermes/plan/PT21-lightbox-backdrop-steady.md`](.hermes/plan/PT21-lightbox-backdrop-steady.md) — ✅ done 2026-09-20 (commit `baf8324`) |
| PT22 | [`.hermes/plan/PT22-html-meta-tags.md`](.hermes/plan/PT22-html-meta-tags.md) — ✅ done 2026-09-24 |
| PT23 | [`.hermes/plan/PT23-js-minification.md`](.hermes/plan/PT23-js-minification.md) — ✅ done 2026-09-24 |
| PT24 | [`.hermes/plan/PT24-image-class-removal.md`](.hermes/plan/PT24-image-class-removal.md) — ✅ done 2026-09-24 |
| PT25 | [`.hermes/plan/PT25-tile-img-attributes.md`](.hermes/plan/PT25-tile-img-attributes.md) — ✅ done 2026-09-24 |
| PT26 | [`.hermes/plan/PT26-class-removal.md`](.hermes/plan/PT26-class-removal.md) — ✅ done 2026-09-24 |
| PT27 | [`.hermes/plan/PT27-deeplink-eager-load.md`](.hermes/plan/PT27-deeplink-eager-load.md) — ✅ done 2026-09-24 |
| PT28 | [`.hermes/plan/PT28-video-gallery.md`](.hermes/plan/PT28-video-gallery.md) — ✅ done 2026-09-27 (retro-logged 2026-10-03) |
| PT29 | [`.hermes/plan/PT29-author-identity.md`](.hermes/plan/PT29-author-identity.md) — ✅ done 2026-10-03 |
| PT30 | [`.hermes/plan/PT30-location-stub-sync.md`](.hermes/plan/PT30-location-stub-sync.md) — ✅ done 2026-10-03 |
| PT31 | [`.hermes/plan/PT31-lightbox-load-ahead.md`](.hermes/plan/PT31-lightbox-load-ahead.md) — ✅ done 2026-10-03 |
| PT32 | [`.hermes/plan/PT32-dscf4468-rotation.md`](.hermes/plan/PT32-dscf4468-rotation.md) — ✅ done 2026-10-03 |

## Decisions log

_The decision log lives in projectmem now (52 entries, 2026-09-20 → 2026-10-05): query with `pjm search` / `pjm brief`, or the MCP tools (`search_events`). The full pre-flush log stays in this file's git history. New decisions: record via `pjm decision` / MCP `add_decision` — add here only as an intake note until recorded._

## Working agreement

- Move tasks between lanes only when actually started/finished; log moves in the Decisions log (intake — recorded decisions live in projectmem).
- This board is the single source of truth for tasks; per-task details live in `.hermes/plan/` (one file per task, local-only) — keep them in sync when a task moves to Done (note the commit hash).
- Never bulk-commit: the tree carries WIP; commit only explicitly named files (`git commit --only -- <paths>`).
- JS comments `/* … */` only; all CSS/JS goes in `assets/css/main.css` / `assets/js/main.js` (new files under `assets/` are gitignored — see AGENTS.md).
- Verify visually with `jekyll serve`; for loading behavior test cold cache; check mobile breakpoints.
- Never invent facts in docs/boards — mark unknowns as open questions.
