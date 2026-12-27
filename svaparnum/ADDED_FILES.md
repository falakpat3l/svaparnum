# Files added or changed in this fork

The project was called aushadhi-drishti, and its folder `drishti/`, until version 3.0.0. Paths below use the new name.

Nothing from God's Eye View has been deleted. Everything new is listed here, by phase.

## Phase 0
- Added `svaparnum/docs/PHASE0_RESEARCH.md`, `svaparnum/DATA_SOURCES.md`

## Phase 1
- Changed `README.md` (top of the repository): added a short section about this app at the top. The original README text below it is unchanged.
- Added `.github/workflows/svaparnum-pages.yml` (build, browser check, GitHub Pages)
- Added `svaparnum/README.md`, `svaparnum/GUIDE.md`, `svaparnum/CHANGELOG.md`, `svaparnum/ADDED_FILES.md`, `svaparnum/LICENSE`
- Added `svaparnum/.gitignore`, `svaparnum/.env.example`
- Added `svaparnum/package.json`, `svaparnum/package-lock.json`, `svaparnum/vite.config.js`, `svaparnum/index.html`
- Added `svaparnum/src/main.js`, `map.js`, `ui.js`, `credits.js`, `cesiumBase.js`, `style.css`, `layers/index.js`
- Added `svaparnum/public/logo.svg`, `svaparnum/scripts/copy-cesium.mjs`
- Added `svaparnum/tests/browser_check.py`, `svaparnum/docs/images/phone-360.png`, `svaparnum/docs/images/desktop-1280.png`
- Settings (no files): switched off the original God's Eye View CI workflow in the Actions tab, turned on GitHub Pages (source: GitHub Actions)

## Phase 2
- Changed `.github/workflows/svaparnum-pages.yml`: runs the data tests and the data build before building the site
- Added `svaparnum/pipeline/` (`build.py`, `config.py`, `fetch.py`, `geo.py`, `geocode.py`, `requirements.txt`, `sources/*.py`, `seeds/*.csv`, `seeds/README.md`)
- Added `svaparnum/src/data.js`, `metrics.js`, `details.js`, `layers/districts.js`, `layers/points.js`, `layers/pincodes.js`
- Changed `svaparnum/src/main.js`, `layers/index.js`, `index.html` styles in `style.css`
- Added `svaparnum/tests/test_pipeline.py`, `tests/phase_checks.py`, `tests/fixtures/overpass_sample.json`
- Changed `svaparnum/README.md`, `GUIDE.md`, `DATA_SOURCES.md`, `CHANGELOG.md`, `.gitignore`, `tests/browser_check.py`
- Added screenshots in `svaparnum/docs/images/`

## Phase 3
- Added `svaparnum/pipeline/insights.py`, `svaparnum/src/insights.js`, `svaparnum/docs/gap-score.md`
- Changed `svaparnum/pipeline/build.py`, `src/details.js`, `src/layers/index.js`, `src/layers/districts.js`
- Changed `svaparnum/tests/test_pipeline.py`, `tests/phase_checks.py`, `README.md`, `CHANGELOG.md`, screenshots

## Phase 4
- Added `svaparnum/pipeline/medicines.py`, `pipeline/places.py`, `pipeline/sources/cdsco.py`, `sources/nppa.py`, `sources/anukalpa.py`
- Added `svaparnum/src/medicine.js`; changed `src/layers/index.js`, `index.html`, `pipeline/build.py`
- Added `svaparnum/tests/fixtures/make_fixtures.py`, `cdsco_sample.pdf`, `nppa_sample.pdf`, `alerts_sample.json`, `medicines_sample.json`; changed `tests/test_pipeline.py`, `tests/phase_checks.py`
- Added `svaparnum/docs/permission-requests.md`, `svaparnum/docs/KNOWN_GAPS.md`; changed `svaparnum/DATA_SOURCES.md`, `README.md`, `CHANGELOG.md`, `src/style.css`

## Phase 5
- Added `svaparnum/src/ask.js`, `src/askRules.js`, `tests/ask.test.mjs`
- Changed `svaparnum/src/main.js`, `src/ui.js`, `src/style.css`, `vite.config.js` (local-only AI helper), `.env.example`, `tests/phase_checks.py`, `docs/KNOWN_GAPS.md`, `README.md`, `GUIDE.md`, `CHANGELOG.md`, `.github/workflows/svaparnum-pages.yml` (runs the ask-rule tests)

## Phase 6
- Changed `.github/workflows/svaparnum-pages.yml`: weekly schedule, manual refresh option, data notes artifact
- Added `svaparnum/docs/design-opt-in-stock-sharing.md`
- Changed `svaparnum/README.md`, `GUIDE.md`, `CHANGELOG.md`, `package.json`

## Phase 7
- Added `svaparnum/pipeline/basemap.py`, `svaparnum/public/basemap/india-basemap.json`, `svaparnum/src/layers/basemap.js`, `svaparnum/pipeline/seeds/district_merges.csv`, `svaparnum/tests/fixtures/osm_sample.osm`, `osm_sample.osm.pbf`
- Changed `svaparnum/pipeline/build.py`, `config.py`, `fetch.py`, `geo.py`, `insights.py`, `medicines.py`, `sources/jak.py`, `sources/osm.py`, `sources/health.py`, `sources/population.py`, `requirements.txt`, `seeds/jak_district_counts.csv`, `seeds/district_aliases.csv`, `seeds/README.md`
- Changed `svaparnum/src/map.js`, `layers/index.js`, `layers/districts.js`, `layers/pincodes.js`, `layers/points.js`, `insights.js`, `details.js`, `metrics.js`, `ask.js`, `askRules.js`
- Changed `svaparnum/tests/test_pipeline.py`, `tests/ask.test.mjs`, `tests/phase_checks.py`, screenshots
- Changed `svaparnum/README.md`, `DATA_SOURCES.md`, `GUIDE.md`, `CHANGELOG.md`, `docs/KNOWN_GAPS.md`, `docs/gap-score.md`, `.gitignore`, `package.json`
- Changed `.github/workflows/svaparnum-pages.yml` (installs osmium-tool)

## Phase 7 fixes
- Changed `svaparnum/pipeline/sources/cdsco.py`, `pipeline/insights.py`, `tests/test_pipeline.py`, `docs/gap-score.md`, `CHANGELOG.md`, `ADDED_FILES.md`

## Phase 8
- Added `svaparnum/src/theme.js`, `svaparnum/public/fonts/` (Noto Sans map glyphs)
- Rewrote `svaparnum/index.html`, `src/style.css`, `src/main.js`, `src/map.js`, `src/layers/index.js`, `layers/basemap.js`, `layers/districts.js`, `layers/pincodes.js`, `layers/points.js`; changed `src/medicine.js`, `src/ui.js`, `pipeline/build.py` (district label points)
- Changed `svaparnum/package.json`, `package-lock.json`: added maplibre-gl, removed cesium and the copy step. `svaparnum/scripts/copy-cesium.mjs` and `svaparnum/src/cesiumBase.js` are kept but no longer used.
- Changed `svaparnum/tests/phase_checks.py`, docs and screenshots

## Phase 8 polish
- Changed `svaparnum/index.html` (Coming soon section), `src/style.css`, `src/theme.js`, `src/insights.js`, `src/medicine.js`, `src/map.js`, `src/layers/index.js`, `layers/districts.js`, `layers/pincodes.js`, `tests/phase_checks.py`, `CHANGELOG.md`, screenshots

## Phase 8 views
- Added `svaparnum/src/layers/states.js`; changed `pipeline/build.py` (writes `states.geojson`), `index.html`, `src/style.css`, `src/ui.js`, `src/metrics.js`, `src/layers/index.js`, `layers/districts.js`, `tests/phase_checks.py`, `CHANGELOG.md`

## Version 0.9
- Merged upstream God's Eye View (57 commits, outside `svaparnum/`; root README kept with our header)
- Added `svaparnum/docs/HOW_THE_CODE_WORKS.md`; changed `src/metrics.js`, `src/layers/index.js`, `layers/districts.js`, `layers/states.js`, `layers/pincodes.js`, `src/style.css`, `src/map.js`, `CHANGELOG.md`; marked `src/cesiumBase.js` and `scripts/copy-cesium.mjs` as not used

## Phase 9
- Added `svaparnum/pipeline/world.py`, `svaparnum/pipeline/seeds/world/` (New Zealand population seed), `svaparnum/src/world.js`
- Changed `svaparnum/src/main.js`, `src/layers/index.js` (country switch), `src/style.css`, `tests/phase_checks.py`, `.github/workflows/svaparnum-pages.yml` (runs world.py), README, DATA_SOURCES, CHANGELOG
- Phase 9 (Australia, Europe): changed `svaparnum/pipeline/world.py`, `src/world.js`, `src/main.js`, DATA_SOURCES, README, CHANGELOG

## Version 0.12
- Added `svaparnum/src/countries.js`, `svaparnum/public/basemap/world-land.json` (Natural Earth 110m land, public domain)
- Changed `src/map.js` (globe, MapLibre 5 CSP build), `src/theme.js`, `src/world.js` (Europe countries level), `src/layers/index.js`, `src/main.js`, `src/style.css`, `pipeline/world.py` (Europe countries), `tests`, `package.json`, `package-lock.json`, CHANGELOG

## Version 0.13
- Added `svaparnum/pipeline/hops.py` and its output `svaparnum/public/basemap/world-countries.json` (country outlines for clicking on the globe: Survey of India outline for India, Natural Earth for the rest)
- Changed `src/countries.js` (seamless flight, clickable countries), `src/main.js`, `src/map.js`, `src/world.js`, `src/layers/index.js`, `src/style.css`, `index.html`, `pipeline/world.py` (Singapore dashes), `tests/test_pipeline.py`, CHANGELOG

## Version 1.1
- Merged upstream God's Eye View (about 7,000 commits, outside `svaparnum/`; root README kept with our header; `ci.yml` and the root `package-lock.json` taken from upstream)
- Added `svaparnum/src/analysis.js` (geometry and numbers for the tools, shared with the MCP server), `svaparnum/src/tools.js` (Search, Nearby, Draw an area, Inspect view), `svaparnum/src/share.js` (share links), `svaparnum/public/llms.txt`, `svaparnum/mcp/` (MCP server, its README, test and package files), `svaparnum/tests/analysis.test.mjs`
- Changed `svaparnum/src/map.js` (MapLibre 6 module build), `src/main.js`, `src/ask.js` (search first), `src/askRules.js` (shared district spellings), `src/layers/index.js` (tool hooks), `src/style.css`, `index.html` (Tools section, tool bar), `pipeline/build.py` (writes `pincodes.json`), `tests/phase_checks.py` (tools check), `package.json`, `package-lock.json`, `.github/workflows/svaparnum-pages.yml` (Node 24, new tests), README, CHANGELOG, screenshots

## Version 1.2
- Added `svaparnum/src/catalog.json` (every country the map covers), `svaparnum/tests/test_world.py`
- Changed `svaparnum/pipeline/world.py` (standard countries: Natural Earth regions, Wikidata population, Geofabrik pharmacies), `pipeline/hops.py` and its output `public/basemap/world-countries.json`, `src/countries.js` (country search instead of tabs), `src/world.js`, `src/main.js`, `src/ask.js`, `src/style.css`, `tests/phase_checks.py`, `package.json`, `package-lock.json`, README, DATA_SOURCES, CHANGELOG, `public/llms.txt`, `docs/HOW_THE_CODE_WORKS.md`
- Added `.github/workflows/svaparnum-osm.yml` (weekly OpenStreetMap job for the standard countries); changed `.github/workflows/svaparnum-pages.yml` (reads its cache, rebuilds after it, shows progress)

## Version 1.2.1
- Added `svaparnum/pipeline/seeds/world/` population tables for 13 countries (`bd`, `lk`, `np`, `sa`, `qa`, `kw`, `om`, `bh`, `my`, `jp`, `gb`, `us`, `ca` `.csv`) and current regions for 4 (`bd`, `np`, `qa`, `bh` `_regions.geojson`, from geoBoundaries)
- Changed `svaparnum/pipeline/world.py` (official population tables instead of Wikidata; UK by region; no-ages scoring), `pipeline/fetch.py` (IPv4 first), `src/world.js` (credits the office), `src/catalog.json` (units), `tests/test_world.py`, `.github/workflows/svaparnum-osm.yml` (reachability check), `package.json`, README, DATA_SOURCES, CHANGELOG

## Version 1.2.2
- Added `svaparnum/pipeline/seeds/world/cn.csv` (China: population, ages and pharmacy counts by province)
- Changed `svaparnum/pipeline/world.py` (official pharmacy counts where there are no map dots), `src/catalog.json` (China), `src/world.js` (counts-only view and credits), `public/basemap/world-countries.json` (China outline on the globe), `tests/test_world.py`, `public/llms.txt`, `package.json`, CHANGELOG, DATA_SOURCES

## Version 1.2.3
- Changed `svaparnum/src/data.js` (shared downloads and a preload that starts them all at once), `src/main.js`, `src/countries.js` (prefetch on hover or tap, shorter flight, quicker arrival), `src/layers/basemap.js`, `src/map.js` (shorter zoom), `src/style.css` (shorter fades), `package.json`, CHANGELOG

## Version 1.3.0
- Added `svaparnum/src/scene.js` (one country on the globe: fades in, fades out, cleans up), `src/fly.js` (camera moves), `src/search.js` (the search box), `src/icons.js`, `pipeline/light.py` (numbers and borders in separate files)
- Rewrote `svaparnum/index.html`, `src/style.css`, `src/main.js`, `src/map.js`, `src/countries.js`, `src/ui.js`, `src/data.js`, `src/credits.js`
- Changed `src/world.js`, `src/tools.js`, `src/share.js`, `src/ask.js`, `src/medicine.js`, `src/insights.js`, `src/theme.js`, `src/catalog.json`, `src/layers/*.js`, `pipeline/build.py`, `pipeline/seeds/world/np.csv`, `tests/phase_checks.py`, `package.json`, README, CHANGELOG, DATA_SOURCES, `docs/HOW_THE_CODE_WORKS.md`, screenshots

## Version 1.4.0
- Added `svaparnum/src/trade.js` (World trade), `src/charts.js` (small charts), `pipeline/trade.py` (its data build), `pipeline/trademap.py` and `public/basemap/world-trade.json` (country shapes), `pipeline/seeds/trade/companies.csv` and `results.csv`, `tests/test_trade.py`
- Changed `index.html`, `src/main.js`, `src/search.js`, `src/countries.js`, `src/data.js`, `src/icons.js`, `src/style.css`, `src/world.js` (Europe's names), `pipeline/requirements.txt`, `tests/phase_checks.py`, `.github/workflows/svaparnum-pages.yml`, `public/llms.txt`, `package.json`, README, CHANGELOG, DATA_SOURCES, `docs/HOW_THE_CODE_WORKS.md`

## Version 1.4.1
- Added `svaparnum/pipeline/seeds/trade/medicines.json` and `filings.json` (checked copies)
- Changed `pipeline/trade.py`, `pipeline/fetch.py`, `src/trade.js`, `tests/test_trade.py`, `package.json`, CHANGELOG, DATA_SOURCES

## Version 1.5.0
- Changed `src/trade.js` (one dashboard), `src/style.css`, `index.html`, `src/main.js`, `src/fly.js`, `tests/phase_checks.py`, `public/llms.txt`, `docs/HOW_THE_CODE_WORKS.md`, `package.json`, CHANGELOG

## Version 2.0.0
- Added `svaparnum/pipeline/atlas.py` (every country by region: people, pharmacies, hospitals, clinics, and WHO figures), `.github/workflows/svaparnum-atlas.yml` (its monthly job), `tests/test_atlas.py`, `src/profile.js` (country figures), `src/compare.js` (two countries side by side), `src/hud.js` (the instruments), `public/manifest.webmanifest`, `public/sw.js`, `public/icon-192.png`, `public/icon-512.png` (installable app)
- Rewrote `src/theme.js` (views), `src/style.css` colours and lettering, `public/logo.svg`
- Changed `index.html`, `src/main.js`, `src/countries.js`, `src/world.js`, `src/trade.js`, `src/data.js`, `src/icons.js`, `pipeline/world.py`, `pipeline/requirements.txt`, `package.json` (JetBrains Mono, SIL Open Font License), `tests/phase_checks.py`, `.github/workflows/svaparnum-pages.yml`, `public/llms.txt`, README, CHANGELOG, DATA_SOURCES, `docs/HOW_THE_CODE_WORKS.md`
- The look (colours, corner marks, scope ring, view modes) follows God's Eye View by Bilawal Sidhu, MIT licence. Its name and logo are not used, and no file was copied.

## Version 2.0.1
- Changed `pipeline/atlas.py`, `tests/test_atlas.py`, `package.json`, CHANGELOG, DATA_SOURCES

## Version 2.1.0
- Added `svaparnum/pipeline/routes.py` (the likely way of every medicine flow), `src/flow.js` (the moving arrows), `tests/test_routes.py`
- Changed `src/trade.js`, `src/style.css`, `pipeline/trade.py`, `pipeline/requirements.txt` (searoute, Apache 2.0), `tests/phase_checks.py`, `package.json`, CHANGELOG, DATA_SOURCES, README, `docs/HOW_THE_CODE_WORKS.md`, `public/llms.txt`

## Version 3.0.0
- Renamed the project, its folder, its three workflows and the MCP server to Svaparnum
- Added `svaparnum/public/share.png` (the picture shown when a link is shared) and `svaparnum/scripts/share_image.py` (makes it, and the icons)
- Added `pipeline/seeds/trade/airports.csv` (main cargo airports)
- Changed colours in `src/style.css`, `src/theme.js`, `src/trade.js`, `src/world.js`, `src/medicine.js`, `src/layers/`, and `pipeline/routes.py`, `pipeline/trade.py`, `tests/test_routes.py` (flows from ports and airports)
- Rewrote `public/logo.svg`, `public/icon-192.png`, `public/icon-512.png`
- Changed every file that named the project, `.github/dependabot.yml`, and `vite.config.js` (the site is served from /svaparnum/)

## Version 3.0.1
- Changed `pipeline/light.py`, `pipeline/requirements.txt`, `src/data.js`, `src/layers/districts.js` (light borders for the opening view, a short wait when the host is busy)
- Changed `public/sw.js` (the kept copy is used when the host is busy), `vite.config.js` (safety lock on the built page), `.github/workflows/svaparnum-pages.yml` (only the deploy job may publish)
- Changed `tests/browser_check.py`, `tests/phase_checks.py`, `tests/test_pipeline.py`, `index.html`, `package.json`, `package-lock.json`, `docs/HOW_THE_CODE_WORKS.md`, CHANGELOG
- Changed `src/ui.js`, `src/medicine.js`, `src/trade.js`, `src/world.js`, `src/layers/index.js` (outside text and links cleaned before they are shown), the three `svaparnum-*.yml` workflows (no GitHub access left behind for later steps)
- Changed the root `package-lock.json` (safe updates only, nothing removed)

## Version 3.0.2
- Changed `src/theme.js`, `src/style.css`, `index.html`, `tests/phase_checks.py`, `README.md`, `docs/HOW_THE_CODE_WORKS.md`, `package.json`, `package-lock.json`, CHANGELOG (three views instead of six)

## Version 3.1.0
- Added `svaparnum/src/picture.js`
- Changed `src/main.js`, `src/flow.js`, `src/icons.js`, `index.html`, `tests/phase_checks.py`, `package.json`, `package-lock.json`, `README.md`, `CHANGELOG.md`
- Changed `pipeline/world.py`, `tests/test_world.py` (weekly download: oldest first, ends in time)
