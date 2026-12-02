---
name: "pages-flag-export-per-station-not-build-flags"
description: "Export a station flag to the Pages build through its own --flag-env line in pages.yml; never read flags.json in TS"
metadata:
  type: feedback
---

The Pages build reads flags only through `envFlagOn` in `docs-site/src/lib/flags.ts`, from `PYFORGE_*` lines the "Resolve build env (flags)" step of `.github/workflows/pages.yml` appends to `$GITHUB_ENV`: herald's through `python -m pyforge.herald.pages_env`, steward's through `scripts/pages_artifact_download.py --flag-env` and `python -m pyforge.steward.marketplace_pages --flag-env`. That step sets no `PYFORGE_ENVIRONMENT`, so every deploy resolves the dev overlay; say so wherever a flag's staging or production default is documented.

**Why:** the 2026-10-28 review of PR #2274 found a second reader, a TypeScript script that parsed `flags.json` and its overlays itself, read `off` on an unknown environment where `pyforge.core.flags` raises, and defaulted to dev. No test exercised it, so the Python flag tests proved nothing about the one consumer that publishes. Listing a steward flag in herald's `BUILD_FLAGS` was no fix either: herald's package does not depend on pyforge-steward, and herald does not import other stations.

**How to apply:** for a new station flag that gates part of the Pages artifact, add a `--flag-env` verb to that station's module (one `NAME=1|0` line read from the estate tree), append it in the same workflow step, read it in TypeScript with a literal `envFlagOn('NAME')`, gate the nav section in `FLAG_SECTIONS` in `docs-site/src/lib/nav.ts`, and pin the step in that station's pages test.
