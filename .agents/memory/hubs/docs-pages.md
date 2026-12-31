# Docs pages and the docs site

Read when: a change touches a file a docs page lists under sources:, a generated page, or herald's Astro build.

## Entries

- [a-generated-page-that-captures-a-cli-s-help-is-not-determini](../feedback/a-generated-page-that-captures-a-cli-s-help-is-not-determini.md) — Build the child env of a --help capture: scrub colour and CI variables, pin COLUMNS and NO_COLOR
- [re-verify-every-page-that-lists-a-changed-source](../feedback/re-verify-every-page-that-lists-a-changed-source.md) — After committing a file a docs page lists under sources:, re-read the page, move its verified: date, reconcile doctor
- [regenerate-github-workflows-doc-only-for-trigger-changes](../feedback/regenerate-github-workflows-doc-only-for-trigger-changes.md) — Run docs-github-workflows when a workflow's path triggers change; with no trigger change it writes nothing to revert
- [custom-astro-loaders-digest-entries-and-delete-gone-ids](../feedback/custom-astro-loaders-digest-entries-and-delete-gone-ids.md) — A custom Astro content loader must digest entries to skip work and delete ids it no longer sees
- [key-astro-cachedir-by-build-input-config](../feedback/key-astro-cachedir-by-build-input-config.md) — Give each Astro config variant its own cacheDir; Astro empties its content store whenever the config hash changes
- [reuse-rendered-pages-only-when-render-reads-only-the-page](../feedback/reuse-rendered-pages-only-when-render-reads-only-the-page.md) — Reuse a rendered docs page only when its render reads nothing but the page; PAGES_REUSE_RENDERED_DOCS stays opt-in
- [write-herald-env-reads-as-literal-names](../feedback/write-herald-env-reads-as-literal-names.md) — Write herald env reads as literal names (envFlagOn('X')); a constant argument escapes the public-contract test
- [docs-link-validator-reads-any-md-target-as-a-docs-file](../feedback/docs-link-validator-reads-any-md-target-as-a-docs-file.md) — Link a skill file from docs by its GitHub tree/main directory URL; the link check reads any .md target as a docs file
- [pages-check-npm-ci-removes-node-modules-under-running-lenses](../feedback/pages-check-npm-ci-removes-node-modules-under-running-lenses.md) — Run pages-check and docs-site-validate-sidebar only after every node-driving agent is done; npm ci wipes node_modules
- [pages-flag-export-per-station-not-build-flags](../feedback/pages-flag-export-per-station-not-build-flags.md) — Export a station flag to the Pages build through its own --flag-env line in pages.yml; never read flags.json in TS
- [register-a-new-docs-page-in-docs-map-yaml](../feedback/register-a-new-docs-page-in-docs-map-yaml.md) — Register every new quadrant page under docs/ in docs/map.yaml and re-render docs/MAP.md in the same change
- [a-docs-generator-docs-roadmap-docs-pixi-tasks-stamps-tree-sh](../feedback/a-docs-generator-docs-roadmap-docs-pixi-tasks-stamps-tree-sh.md) — Regenerate a page once, in the change that moved it; a body-equal run writes nothing and no run writes docs/map.yaml
- [a-deck-that-shows-a-capability-the-station-s-spec-now-marks](../feedback/a-deck-that-shows-a-capability-the-station-s-spec-now-marks.md) — A deck showing a retired capability reds herald's deck-history test; fix its source and run herald deck sync-all
- [regenerate-docs-reference-station-cheat-sheet-md-through-its](../feedback/regenerate-docs-reference-station-cheat-sheet-md-through-its.md) — Regenerate the station cheat sheet with its pixi task on a clean tree, never by running its script directly
- [a-docs-generator-that-reads-a-structure-from-source-without](../feedback/a-docs-generator-that-reads-a-structure-from-source-without.md) — A page read statically from source notes each form it cannot read; its live test fails on any note
- [deck-export-format-all-failed-with-a-marp-targetcloseerror-t](../feedback/deck-export-format-all-failed-with-a-marp-targetcloseerror-t.md) — On a host whose kernel refuses Chrome's userns sandbox, run deck-export --format all with CHROME_NO_SANDBOX=1
- [publishing-a-new-deck-s-poster-on-pages-an-include-glob-and](../feedback/publishing-a-new-deck-s-poster-on-pages-an-include-glob-and.md) — Adding a poster to site.yml's infographics moves herald's pinned counts: pages-model, one-generator and STATION_DECKS
- [when-pyforge-herald-gate-roadmap-is-on-a-story-status-change](../feedback/when-pyforge-herald-gate-roadmap-is-on-a-story-status-change.md) — With pyforge.herald.gate.roadmap on, a status change leaves docs/reference/roadmap.md untouched; Pages renders it
- [built-site-fixture-trees-have-no-git-docs-roadmap-py-render](../feedback/built-site-fixture-trees-have-no-git-docs-roadmap-py-render.md) — docs_roadmap.py --render must print the page for a fixture tree with no .git; built-site tests call it that way
- [a-feedback-record-s-enforcement-line-with-tier-detector-name](../feedback/a-feedback-record-s-enforcement-line-with-tier-detector-name.md) — A detector Enforcement line names registered detector ids only; a comma splits the enforcer list
- [a-worktree-git-is-a-file-and-a-checkout-git-is-a-directory-b](../feedback/a-worktree-git-is-a-file-and-a-checkout-git-is-a-directory-b.md) — docs_roadmap.py write still stamps via head_stamp; the no-git stand-in is only for --render
- [story-243-2-made-pixi-derived-pages-render-on-demand-while-p](../feedback/story-243-2-made-pixi-derived-pages-render-on-demand-while-p.md) — While derived registries are on, docs-currency skips the pixi-derived pages so a pixi task edit need not rewrite them
- [a-docs-site-test-build-copies-docs-site-and-symlinks-the-res](../feedback/a-docs-site-test-build-copies-docs-site-and-symlinks-the-res.md) — Run deck_facts station --help from the script checkout when a build tree links .pixi
- [story-77-2-applyderivedstatuses-must-walk-every-nested-objec](../feedback/story-77-2-applyderivedstatuses-must-walk-every-nested-objec.md) — Dossier nested asserts rewrite by walking the whole document at Pages build
