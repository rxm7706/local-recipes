---
type: epic
title: "The herald Spec says what is true (cutover readiness; spec-pyforge-herald CAP-62)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-1, HERALD-CAP-4, HERALD-CAP-6, HERALD-CAP-8, HERALD-CAP-10, HERALD-CAP-11, HERALD-CAP-15, HERALD-CAP-16, HERALD-CAP-20, HERALD-CAP-46, HERALD-CAP-62, HERALD-REQ-50, HERALD-CAP-21, HERALD-CAP-22, HERALD-CAP-23, HERALD-CAP-24, HERALD-CAP-25, HERALD-CAP-26, HERALD-CAP-27, HERALD-CAP-28, HERALD-CAP-29, HERALD-CAP-30, HERALD-CAP-31, HERALD-CAP-32, HERALD-CAP-33, HERALD-CAP-34, HERALD-CAP-35, HERALD-CAP-36, HERALD-CAP-37, HERALD-CAP-38, HERALD-CAP-39, HERALD-CAP-40, HERALD-CAP-41, HERALD-CAP-42, HERALD-CAP-43, HERALD-CAP-44, HERALD-CAP-45, HERALD-CAP-47, HERALD-CAP-48, HERALD-CAP-49, HERALD-CAP-50, HERALD-CAP-51, HERALD-CAP-52, HERALD-CAP-53, HERALD-CAP-54, HERALD-CAP-55, HERALD-CAP-56, HERALD-CAP-57, HERALD-CAP-58, HERALD-CAP-59, HERALD-CAP-60, HERALD-CAP-61]
sources: []
companions: []
after: []
status: done
risk: low
---

# The herald Spec says what is true (cutover readiness; spec-pyforge-herald HERALD-CAP-62)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of
2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md`, Realization log, the three 2026-11-10 entries: "Accept all",
"Retire both", then "Accept all, run mint"). The fleet audit at `82a2b18828`
(`research/cutover-readiness-audit-2026-11-10.md`) found 42 of the Spec's 61 capability markers stale against a ledger
of 152/152 stories done, seven capability bodies still describing the retired docsite, no Constraints, Non-goals or
Assumptions section, and no CLI flag, MCP tool, flag key, environment variable or exit code named anywhere in the
Spec. Story 50.1 makes every marker and body say what is true. Story 50.3 writes herald's public contract as one
companion that a meta-test holds the code to (HERALD-CAP-62, FR-14.1). Story 50.4 re-keys herald's source citations to the
folded Spec's ids. Story 50.2 closes the chain once the code stories are done. One of the eight station chains of the
2026-11-10 single-PR cutover readiness change (branch `cutover-readiness-2026-11-10`).
**HARD boundaries:**
- the initiative ticket is never hand-edited: memlog entry first, then the anchored script render, both self-validate passes
  logged (operator approval of 2026-11-10 for this PR). At build only Story 50.1 and then Story 50.2 write the Spec.
- A capability marker reads `(ready <date>)`, `(shipped <date>)` or `(retired <date>[: <reason>])`, with a qualifier
  after a semicolon: `not met: <clause>, DW-<id>`, `operator act open, DW-<id>`, `superseded by CAP-n` (ruling 2 of
  the second addendum; CHAIN-STANDARD § 4 as steward Story 120.3 amends it). There is no `(unbuilt)` marker.
- No new behaviour and no new kill switch: an unmet clause is stated and tracked by a deferred-work row (ruling 5).
- No CAP id, order or provenance arrow moves; HERALD-CAP-62 is the one capability minted.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md`, Realization log, the three 2026-11-10 entries: "Accept all", "Retire both", then "Accept all, run mint").

## Requirements

- HERALD-CAP-1: a Dream becomes a deck.
- HERALD-CAP-4: Design-Code-Bridge Framework.
- HERALD-CAP-6: Video-Scripts Framework.
- HERALD-CAP-8: Six-Act Deck Framework.
- HERALD-CAP-10: Station-Specific Customization.
- HERALD-CAP-11: Progress Visibility Surface (Moment 2).
- HERALD-CAP-15: `facts.yaml`: every value a poster shows is re-derived, never remembered
- HERALD-CAP-16: each PyForge poster rebuilt to the standard, at full depth
- HERALD-CAP-20: the trio derives from the standalone
- HERALD-CAP-46: dossier figures are counted from the tree at build
- HERALD-CAP-62: herald's public contract is one companion, and a test holds the code to it
- UNIFY-CAP-20: A start tool does the work it names, from one closed table.
- HERALD-REQ-50 (FR-14.1): Herald shall record every surface a caller can touch in `contract.md` and enforce it with a meta-test that fails on any difference ← HERALD-CAP-62
- HERALD-CAP-21: Herald shall refresh every marked surface of a deck together with `deck-facts <slug> --refresh`, so one ledger move updates all of them.
- HERALD-CAP-22: Herald shall keep the Standard export set current in every format, regenerating both PPTX only when an input hash changed.
- HERALD-CAP-23: Herald shall count the deck family from what `presentations/` holds, where it is shown, and never type it.
- HERALD-CAP-24: Herald shall put at least one deck through a visual pass in the hosted design service and return it through a byte-exact pull (retired 2026-11-28).
- HERALD-CAP-25: The `mcp_transport` module shall import the streamable-HTTP client symbol that the pinned `mcp` SDK exports, with herald's `mcp` floor matching the pin (retired 2026-11-28).
- HERALD-CAP-26: Herald shall provide a headless-render-to-PNG step, callable after any deck build, that screenshots every slide at its native 1920×1080 frame.
- HERALD-CAP-27: Herald shall flag slides that ship with unfilled image slots, catching both the `<image-slot>` source and the dashed `.image-slot` spellings.
- HERALD-CAP-28: Both deck QA gates shall emit into one machine-readable report keyed by gate id, so a new gate registers without reworking the report shape.
- HERALD-CAP-29: Herald shall classify every Design project the operator's login could see and map it to a local twin and a registry section (retired 2026-11-28).
- HERALD-CAP-30: Herald shall hold every presentation as tracked sources under `presentations/<slug>/`, with no Design twin and no registry section that points at a Design project.
- HERALD-CAP-31: One `herald deck sync-all` run shall pull every twin whose Design etag had moved since the last recorded pull, Design's bytes winning wholesale (retired 2026-11-28).
- HERALD-CAP-32: After a hand merge, `deck-facts --refresh` shall re-apply the ledger over every marked surface of a deck and report each literal it overrode.
- HERALD-CAP-33: Herald shall fill a `.potx` deck through `pptx-spec` and `pptx-fill`, and stamp every derived file with its input hash and tool versions.
- HERALD-CAP-34: Herald shall push changed posters and the binary PPTX pair to Design, etag-guarded, and read each back byte-identical (retired 2026-11-28).
- HERALD-CAP-35: The dossier site shall have one family page per deck the family lists, and an index across the family.
- HERALD-CAP-36: `herald deck sync-all` shall be the refresh run's one command, re-deriving each deck's facts, Infographic Deck and exports only when their input hash changed.
- HERALD-CAP-37: Herald shall replace the `.herald` JSON stores with a real database of the same schemas, behind the function seam, leaving the CLI contract unchanged.
- HERALD-CAP-38: Herald's station API shall expose `/on-ship` and `/on-pr-close` webhook endpoints that create progress records and success-claim drafts from a signed landing payload.
- HERALD-CAP-39: Herald shall compose weekly progress aggregation and 7-day evidence re-validation into one cron-shaped pass, `herald scheduler run`.
- HERALD-CAP-40: Herald shall render `add_card`, `add_metric_box`, `add_table` and `add_section_label` calls into the 15.1 pipeline's decks, autofitted by Pillow font measurement.
- HERALD-CAP-41: Herald shall parse a `.potx` or `.pptx` template once into a machine-readable `spec.json` contract, and fill placeholders mechanically from an agent-written `content_plan.json`.
- HERALD-CAP-42: Herald shall render cards, metric boxes, tables and section labels beyond template placeholders, with Pillow real-font-measured autofit, as HERALD-CAP-40 owns.
- HERALD-CAP-43: The dossier YAML shall be the only source of truth: the Pages site, the infographic gallery and the Claude Artifact build are renders of it.
- HERALD-CAP-44: Herald shall deploy the repository's one Pages artifact, built at `docs-site/build/site`, through `pages.yml`, the one `deploy-pages` caller.
- HERALD-CAP-45: Operators shall run a local pixi loop of `pages-build` and `pages-check`, without growing the `build` environment export.
- HERALD-CAP-47: The docs-site build shall cut a body-only render of the dossier for the Claude Artifact host from the same build as the site.
- HERALD-CAP-48: `deck_pipeline._windowed_read` shall refuse a Design server window whose `last_line` did not advance, with `PaginationStalledError` (retired 2026-11-28).
- HERALD-CAP-49: The Pages pull-request build shall run `pages-check` on every pull request touching the Pages paths, so no docs change merges green over a failing build.
- HERALD-CAP-50: An opt-in `deck-sync-proof` task shall run `sync-all` twice against live Design and assert the second report all-`unchanged` (retired 2026-11-28).
- HERALD-CAP-51: The deck pipeline's exporter, facts refresher and trio step shall shell `pixi run -e pyforge-guild`, never `-e local-recipes`.
- HERALD-CAP-52: The Diátaxis shelf under `docs/` shall publish to GitHub Pages the way BMAD-METHOD publishes its own docs, so upstream's validators and deploy shape apply unchanged.
- HERALD-CAP-53: `presentations/` shall keep one current version of each dated export, the newest per kind, with git history keeping the rest.
- HERALD-CAP-54: `herald deck publish` shall stream each current tracked deck export to the platform's object store, as its only writer, while git stays the archive of record.
- HERALD-CAP-55: The django-herald portal shall list Herald's decks and show one in the browser from its self-contained HTML twin.
- HERALD-CAP-56: The one Pages artifact shall also deploy to an internal GitHub Enterprise Pages site without becoming a second artifact.
- HERALD-CAP-57: Herald shall add `pptxgenjs-plus` as a fourth export kind, beside `marp --pptx` and the python-pptx fill, rendering native editable text boxes, tables and notes.
- HERALD-CAP-58: A reader on any page of the Pages artifact shall reach every section of the site in one click, from one menu registry, `docs/map.yaml`.
- HERALD-CAP-59: The dossier's A→B control-plane section shall carry one CI surfaces tile, rendered at build from a committed copy of `pyforge steward ci status --json`.
- HERALD-CAP-60: The Pages build shall add a fleet board at `/status/` and a guild status page at `/status/ci/`, both rendered at build time from tracked inputs.
- HERALD-CAP-61: Astro shall render every prefix of the one Pages artifact: the dossier, the overview, the infographic gallery, the deck family pages and the agent files.

## Done when

- Every story of this epic is done and requirements HERALD-CAP-1, HERALD-CAP-4, HERALD-CAP-6, HERALD-CAP-8, HERALD-CAP-10, HERALD-CAP-11, HERALD-CAP-15, HERALD-CAP-16, HERALD-CAP-20, HERALD-CAP-46, HERALD-CAP-62 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Decision: 2026-12-19 (herald Story 75.2, `tickets.py status` `undeclared_after` and `order_conflict`): Stories 50.2, 50.3 and 50.4 wait on Stories 51.1, 51.2, 52.1 and 52.2, so this Epic waits on Epics 51 and 52 in the initiative's `tickets.toml`, and its table moves after theirs: the build order now puts the Epics a Story waits on first. No id changes.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
