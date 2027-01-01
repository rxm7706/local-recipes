---
type: initiative
title: "pyforge-herald"
parent: program-pyforge
sources: [_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/prd-pyforge-herald-2026-08-01/prd-pyforge-herald-2026-08-01.md, ../../../../../../docs/dreams/pyforge-herald.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/architecture-pyforge-herald-2026-08-01/architecture-pyforge-herald-2026-08-01.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/artifact-tracking-matrix.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/workflow-stages.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/six-act-framework.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/station-roster.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/bridge-protocol.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/epic-structure.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/facts-ledger.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/glossary.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md]
after: []
status: in-progress
risk: low
surface:
  pyforge-herald: [src/shared/packages/pyforge-herald/**, presentations/**, presentations/pyforge-*/project/* Infographic standalone.html, presentations/pyforge-*/facts.yaml, presentations/pyforge-*/README.md, presentations/README.md, scripts/deck_facts.py, presentations/pyforge-*/project/*.dc.html, presentations/pyforge-*/src/marp/**, presentations/pyforge-*/src/pptx/**, scripts/deck_trio.py, scripts/deck_currency.py, scripts/docs_roadmap.py, tests/scripts/test_deck_currency.py, scripts/deck_export.py, src/shared/packages/pyforge-herald/pyproject.toml, src/shared/packages/pyforge-herald/, src/shared/packages/pyforge-herald/src/pyforge/herald/**, docs-site/**, docs/index.md, docs/404.md, .gitignore]
surface-drift-exclude:
  pyforge-herald: [src/shared/packages/pyforge-herald/src/pyforge/herald/station_api.py, presentations/pyforge-atlas/facts.yaml, presentations/pyforge-atlas/project/PyForge Atlas Infographic standalone.html, presentations/pyforge-atlas/README.md, presentations/pyforge-doctor/facts.yaml, presentations/pyforge-doctor/project/PyForge Doctor Infographic standalone.html, presentations/pyforge-doctor/README.md, presentations/pyforge-herald/facts.yaml, presentations/pyforge-herald/project/PyForge Herald Infographic standalone.html, presentations/pyforge-herald/README.md, presentations/pyforge-marshal/facts.yaml, presentations/pyforge-marshal/project/PyForge Marshal Infographic standalone.html, presentations/pyforge-marshal/README.md, presentations/pyforge-mason/facts.yaml, presentations/pyforge-mason/project/PyForge Mason Infographic standalone.html, presentations/pyforge-mason/README.md, presentations/pyforge-scribe/facts.yaml, presentations/pyforge-scribe/project/PyForge Scribe Infographic standalone.html, presentations/pyforge-scribe/README.md, presentations/pyforge-steward/facts.yaml, presentations/pyforge-steward/project/PyForge Steward Infographic standalone.html, presentations/pyforge-steward/README.md, presentations/pyforge-warden/facts.yaml, presentations/pyforge-warden/project/Warden Infographic standalone.html, presentations/pyforge-warden/README.md, presentations/pyforge-genesis/facts.yaml, presentations/pyforge-genesis/project/PyForge Genesis Infographic standalone.html, presentations/pyforge-genesis/README.md, presentations/pyforge-unifying-strategy/facts.yaml, presentations/pyforge-unifying-strategy/project/PyForge Unifying Strategy Infographic standalone.html, presentations/pyforge-unifying-strategy/README.md, presentations/README.md]
owner-dream:
  pyforge-herald: docs/dreams/pyforge-herald.md
covers-dreams:
  pyforge-herald: [archive/docs/dreams/deck-family-currency.md, archive/docs/dreams/deck-family-lockstep.md, archive/docs/dreams/deck-visual-qa.md, archive/docs/dreams/design-sync-loop.md, archive/docs/dreams/herald-moments-2-4-live-backend.md, archive/docs/dreams/herald-moments-2-4-missing-surface.md, archive/docs/dreams/herald-pitch.md, archive/docs/dreams/pptx-custom-shapes.md, archive/docs/dreams/pptx-deck-generation.md, docs/dreams/pyforge-herald.md, archive/docs/dreams/pyforge-pages.md]
---

# pyforge-herald

## Description

Herald's Four Moments of Proclamation framework guides all factory communications. Moment 1 (Pitch) is production-ready with the deck family specification. **This PRD delivers Moments 2–4** — three missing surfaces that complete the proclamation cycle:

## Outcome

Herald's Four Moments of Proclamation framework guides all factory communications.

## Requirements

- HERALD-REQ-1 (FR-1.1): The herald CLI shall route the `progress`, `success` and `notice` subcommands through one unified `herald` command dispatcher ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- HERALD-REQ-2 (FR-1.2): Every herald subcommand shall share one set of argument conventions: `--json`, date-range selection, station and project filters, and consistent error messages ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- HERALD-REQ-3 (FR-1.3): The herald CLI shall require operator-role confirmation for write operations and leave read operations public ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- HERALD-REQ-4 (FR-2.1): The herald web surface shall give its four tabs one navigation, one layout and the Modernist design system ← HERALD-CAP-3, HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- HERALD-REQ-5 (FR-2.2): The herald web surface shall show a header with Herald branding and Moment tabs, and a footer with the snapshot timestamp ← HERALD-CAP-3
- HERALD-REQ-6 (FR-2.3): The herald web surface shall show all three Moments in one app, with the same pagination, sorting and filtering on every tab ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- HERALD-REQ-7 (FR-3.1): Herald shall record each progress entry with its station, date, shipped capabilities, cost and unblock narrative ← HERALD-CAP-11
- HERALD-REQ-8 (FR-3.2): Herald shall create a progress record from each on-ship event, and from a weekly cron aggregate when a week has none ← HERALD-CAP-11, HERALD-CAP-38, HERALD-CAP-39
- HERALD-REQ-9 (FR-3.3): The `herald progress` command shall show, update and list progress records by station and filter ← HERALD-CAP-11
- HERALD-REQ-10 (FR-3.4): The herald web surface shall show the latest progress of each station in a Progress tab with filters, detail and sorting ← HERALD-CAP-11
- HERALD-REQ-11 (FR-4.1): Herald shall record each success claim with its project name, shipped date, thesis and a list of typed evidence links ← HERALD-CAP-12
- HERALD-REQ-12 (FR-4.2): Herald shall extract a draft success claim from each PR-close event whose gate suite passed, for operator review ← HERALD-CAP-12, HERALD-CAP-38
- HERALD-REQ-13 (FR-4.3): The `herald success` command shall review, publish, list and get success claims ← HERALD-CAP-12
- HERALD-REQ-14 (FR-4.4): The herald web surface shall list published success claims newest first, with evidence badges, filters and search ← HERALD-CAP-12
- HERALD-REQ-15 (FR-4.5): Herald shall validate each evidence link at publish time and again every week ← HERALD-CAP-12, HERALD-CAP-39
- HERALD-REQ-16 (FR-5.1): Herald shall record each notice with its type, component, reason, migration path, deadline, permanent URL and edit history ← HERALD-CAP-13
- HERALD-REQ-17 (FR-5.2): The `herald notice author` command shall draft a notice from flags and prompts, and publish it once the operator confirms ← HERALD-CAP-13
- HERALD-REQ-18 (FR-5.3): Herald shall file each notice by month and category under a permanent URL, and leave search to the browser's find ← HERALD-CAP-13
- HERALD-REQ-19 (FR-5.4): Herald shall hold each notice in one of three states, draft, published or closed, and allow edits only to a draft ← HERALD-CAP-13
- HERALD-REQ-20 (FR-5.5): Herald shall generate a redirect rule when a notice's component name or URL changes, and persist it once the operator confirms ← HERALD-CAP-13
- HERALD-REQ-21 (FR-5.6): The `herald notice` command shall author, list, archive and get notices ← HERALD-CAP-13
- HERALD-REQ-22 (FR-6.1): Herald shall give every evidence link one schema of type, URL and label, shared by success claims and notices ← HERALD-CAP-12, HERALD-CAP-13
- HERALD-REQ-23 (FR-6.2): Herald shall validate evidence links at publish time and weekly, following up to three redirect hops ← HERALD-CAP-12, HERALD-CAP-13, HERALD-CAP-39
- HERALD-REQ-24 (FR-6.3): Herald shall retrieve each evidence link by claim ID and link ID, allow unlinking, and keep an audit trail of changes ← HERALD-CAP-12, HERALD-CAP-13
- HERALD-REQ-25 (FR-7.1): Herald shall accept on-ship and on-PR-close webhooks that carry the PR URL, commit SHA, test job URL and timestamp ← HERALD-CAP-38
- HERALD-REQ-26 (FR-7.2): Herald shall run a weekly scheduler that aggregates the past week's shipping events into one progress record ← HERALD-CAP-39
- HERALD-REQ-27 (FR-7.3): Herald shall auto-extract a success claim only from a PR-close event that carries the all-gates-passed signal, and never auto-author a notice ← HERALD-CAP-38
- HERALD-REQ-28 (FR-7.4): Herald shall require the operator to author each unblock narrative, success thesis and notice ← HERALD-CAP-11, HERALD-CAP-12, HERALD-CAP-13
- HERALD-REQ-29 (FR-8.1): The docs site shall build the Diátaxis shelf in place, reading `docs/` through a symlink and moving no page ← HERALD-CAP-52
- HERALD-REQ-30 (FR-8.2): One workflow shall deploy a single Pages artifact that holds the docs site at the root, herald under `/herald/` and dashboards under `/dashboard/` ← HERALD-CAP-52
- HERALD-REQ-31 (FR-8.3): The docs site shall generate its sidebar from `docs/map.yaml`, listing every mapped page once, in map order ← HERALD-CAP-52
- HERALD-REQ-32 (FR-8.4): The pull-request build and `pr-preflight` shall run upstream's link and sidebar validators unchanged over the docs, and fail on a finding ← HERALD-CAP-52
- HERALD-REQ-33 (FR-8.5): `pr-preflight` shall run `pages-check` only when a diff touches the Pages workflow's own paths ← HERALD-CAP-52
- HERALD-REQ-34 (FR-8.6): The docs site shall give every docs page and herald page one menu, drawn from the `docs/map.yaml` sections ← HERALD-CAP-58
- HERALD-REQ-35 (FR-12.4): One Astro generator shall render every prefix of the Pages artifact: the dossier, the overview, the gallery and the deck family pages ← HERALD-CAP-61
- HERALD-REQ-36 (FR-9.1): Herald shall keep exactly one dated file, the newest, of each export kind under `presentations/` and delete the superseded versions ← HERALD-CAP-53
- HERALD-REQ-37 (FR-9.2): Each writer of a dated export shall retire the older versions of its kind after a successful write, never deleting another kind ← HERALD-CAP-53
- HERALD-REQ-38 (FR-10.1): `herald deck publish` shall stream each current export to object storage under its sha256 key, and never upload an unchanged export twice ← HERALD-CAP-54
- HERALD-REQ-39 (FR-10.2): Herald's station API shall list the published exports and stream one by its sha256, only to a caller with the herald role ← HERALD-CAP-54
- HERALD-REQ-40 (FR-10.3): Herald shall vendor fonts, scripts and images into each deck HTML twin, and refuse to publish a twin that names another origin ← HERALD-CAP-55
- HERALD-REQ-41 (FR-10.4): The django-herald portal shall list decks and show each twin in a sandboxed frame under the portal's origin, to callers with the herald role ← HERALD-CAP-55
- HERALD-REQ-42 (FR-10.5): The Pages build shall deploy the same artifact to a second host, taking the site URL and base path from `actions/configure-pages` ← HERALD-CAP-56
- HERALD-REQ-43 (FR-10.6): `herald deck pptx-native` shall render a deck's Marp source into a native, editable `.pptx` with no slide rendered as an image ← HERALD-CAP-57
- HERALD-REQ-44 (FR-11.1): The dossier shall show every CI surface that is not live, read from steward's committed status snapshot ← HERALD-CAP-59
- HERALD-REQ-45 (FR-12.1): The Pages build shall render the fleet board and the guild status page at build time from their build inputs ← HERALD-CAP-60
- HERALD-REQ-46 (FR-12.2): The Pages build shall fill the Kedro-Viz mount from atlas's export artifact and, with no artifact, exit 0 and hide the nav tile ← HERALD-CAP-60
- HERALD-REQ-47 (FR-12.3): The Pages build shall take the site URL from `actions/configure-pages` on every host, with no flag ← HERALD-CAP-60
- HERALD-REQ-48 (FR-12.5): The docs-site build shall count every dossier figure, name its build on every page it owns and publish `/llms.txt` for agents ← HERALD-CAP-61, HERALD-CAP-46
- HERALD-REQ-49 (FR-14.2): The PRD shall hold FR-14.2 as the next free functional-requirement id.
- HERALD-REQ-50 (FR-14.1): Herald shall record every surface a caller can touch in `contract.md` and enforce it with a meta-test that fails on any difference ← HERALD-CAP-62
- HERALD-REQ-51 (FR-15.1): Every page that herald renders or mounts shall carry one header, and default to the dark theme for a reader with no stored theme ← HERALD-CAP-63
- HERALD-REQ-52 (FR-15.2): Every page shall read at phone width without sideways scrolling, and name itself with a title and a description ← HERALD-CAP-63
- HERALD-REQ-53 (FR-12.6): The dossier shall state what the tree is today, to one outline, and name no earlier read of it ← HERALD-CAP-64
- HERALD-REQ-54 (FR-16.1): Herald's outputs shall state the present and name no Story, Epic or pull-request id and no dated narrative ← HERALD-CAP-65
- HERALD-REQ-55 (FR-16.2): The roadmap generator shall write one page that shows the capabilities shipped per quarter beside now, next and blocked ← HERALD-CAP-65
- HERALD-REQ-56 (FR-16.3): The currency check shall judge structural drift of a deck tree from a blobless clone and report a verdict of `current` or `drifted` ← HERALD-CAP-66
- HERALD-REQ-57 (FR-16.4): The refresh run shall merge published-artifact edits into the sources by hand, then re-derive each deck from hashed inputs ← HERALD-CAP-66
- HERALD-REQ-58 (FR-16.5): Herald shall hold every deck as tracked sources under `presentations/<slug>/`, with no Design twin ← HERALD-CAP-1, HERALD-CAP-30
- HERALD-REQ-59 (FR-16.6): Each station deck's `facts.yaml` shall carry `guild_stations`, the station's verb or duty list and its Spec's capability counts ← HERALD-CAP-15, HERALD-CAP-66
- HERALD-REQ-60 (FR-16.7): `herald deck history` shall list every commit that changed a deck's outputs, and write the outputs as they were at a chosen commit ← HERALD-CAP-67
- HERALD-REQ-61 (FR-17.1): The roadmap generator shall count capabilities and story statuses from the ticket tree through the one store-path resolver ← HERALD-CAP-65
- HERALD-REQ-62 (FR-17.2): The dossier measurer and the fleet board shall count statuses from the ticket tree, never counting `built` or `dropped` stories as done ← HERALD-CAP-46, HERALD-CAP-60
- HERALD-REQ-63 (FR-17.3): The `deck-facts` and `deck-currency` scripts shall read each station's story, epic and capability counts from the ticket tree ← HERALD-CAP-15, HERALD-CAP-66
- HERALD-REQ-64 (FR-17.4): Herald's contract test shall find `contract.md` in herald's initiative folder through the one store-path resolver, and fail naming the path when it is absent ← HERALD-CAP-62
- HERALD-REQ-65 (FR-18.1): The `deck-facts` script shall write the `pyforge-pipeline-workbench` ledger from tracked files: the Dream's status, the unit's capability lines by marker and its own epics ← HERALD-CAP-68
- HERALD-REQ-66 (FR-18.2): The `pyforge-pipeline-workbench` deck shall tell a reader what the product is for and what of it exists today, every figure a marked fact ← HERALD-CAP-68
- HERALD-REQ-67 (FR-18.3): The `pyforge-pipeline-workbench` poster shall meet each floor of `infographic-standard.md`, with the Infographic Deck derived from it ← HERALD-CAP-68
- HERALD-REQ-68 (FR-18.4): The `deck-export` script shall write the product's ledger rows into the `pyforge-pipeline-workbench` summary and Marp sources, and derive the export set from those sources ← HERALD-CAP-68
- HERALD-REQ-69 (FR-18.5): Two docs pages and one dossier entry shall explain the `pyforge-pipeline-workbench` product, how to read its plan and how far it has come ← HERALD-CAP-68
- HERALD-CAP-1: An operator shall turn a Dream into a designed deck in the repository, every deck source tracked under `presentations/<slug>/`.
- HERALD-CAP-2: Herald shall announce what shipped from the ticket tree and the run journals, never hand-written, so every release notable traces to its story.
- HERALD-CAP-3: Herald shall draw every surface it produces, decks, infographics and the Guildhall, on one design vocabulary, so a reader recognizes the factory's work across formats.
- HERALD-CAP-4: Herald shall automate the round trip between Claude Design and the repository with `deck seed`, `pull`, `push`, `watch` and `status` (retired 2026-11-28).
- HERALD-CAP-5: Herald shall generate editable PowerPoint from Markdown sources without sacrificing manual refinement.
- HERALD-CAP-6: Herald shall extract narration scripts from decks and feed them into a video production pipeline (retired 2026-11-10).
- HERALD-CAP-7: Herald shall apply one visual language, the Modernist design system, across all PyForge surfaces: decks, dashboards, docs, exports and videos.
- HERALD-CAP-8: Herald shall give every pitch deck one canonical structure of eight sections, with a six-act arc and a persona appendix, for consistency and narrative clarity.
- HERALD-CAP-9: Herald shall deliver each station's formats from its tracked repository sources (HERALD-CAP-1).
- HERALD-CAP-10: Herald shall apply the framework consistently across nine pyforge stations, each with domain-appropriate content.
- HERALD-CAP-11: Herald shall make factory motion visible: what shipped, what it cost and what it unblocked.
- HERALD-CAP-12: Herald shall create a public claim backed by retrievable evidence, so that shipping also means being known to ship.
- HERALD-CAP-13: Herald shall publish deprecations, security fixes and end-of-life notices, the unglamorous tail that protects users but nobody announces.
- HERALD-CAP-14: Herald shall hold one codified infographic standard, which any author or reviewer can check a poster against.
- HERALD-CAP-15: Herald shall trace every count, version, status and name a poster shows to a live source through a per-deck fact ledger, `facts.yaml`.
- HERALD-CAP-16: Herald shall rebuild each PyForge-branded poster to the standard from its fact ledger, repo-side and at full depth.
- HERALD-CAP-17: Herald shall push each rebuilt poster to its Design project and check its read-back byte-identical (retired 2026-11-28).
- HERALD-CAP-18: Herald shall detect poster staleness with an advisory check that compares each poster's fact tokens against a fresh derivation and names the stale rows.
- HERALD-CAP-19: Herald shall refresh a stale marked literal mechanically from the ledger with `deck-facts <slug> --refresh`, preserving the literal's shape.
- HERALD-CAP-20: Herald shall derive the Infographic Deck from the standalone poster, re-laying its numbered sections as 1920×1080 slides with the `deck-trio` verb.
- HERALD-CAP-21: Herald shall refresh every marked surface of a deck together with `deck-facts <slug> --refresh`, so one ledger move updates all of them.
- HERALD-CAP-22: Herald shall keep the Standard export set current in every format, regenerating both PPTX only when an input hash changed.
- HERALD-CAP-23: Herald shall count the deck family from what `presentations/` holds, where it is shown, and never type it.
- HERALD-CAP-24: Herald shall put at least one deck through a visual pass in Claude Design and return it through a byte-exact pull (retired 2026-11-28).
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
- HERALD-CAP-42: Herald shall render cards, metric boxes, tables and section labels beyond template placeholders, with Pillow real-font-measured autofit, as `spec-pptx-custom-shapes` owns.
- HERALD-CAP-43: The dossier YAML shall be the only source of truth: the Pages site, the infographic gallery and the Claude Artifact build are renders of it.
- HERALD-CAP-44: Herald shall deploy the repository's one Pages artifact, built at `docs-site/build/site`, through `pages.yml`, the one `deploy-pages` caller.
- HERALD-CAP-45: Operators shall run a local pixi loop of `pages-build` and `pages-check`, without growing the `build` environment export.
- HERALD-CAP-46: Herald's build shall count every figure in a dossier stats band and every scale-table row at build with `verify_claims.py --emit`, never typed.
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
- HERALD-CAP-62: A reader who rebuilds herald from its Spec shall find every surface a caller can touch in one companion, `contract.md`.
- HERALD-CAP-63: A reader shall move through the whole Pages site without the site changing under them, every page carrying the one header.
- HERALD-CAP-64: The dossier shall say what the tree is on the day it was read, and nothing about earlier reads of it.
- HERALD-CAP-65: Every output herald keeps current shall say what the tree is on the day it was last refreshed, and nothing about earlier states of it.
- HERALD-CAP-66: Herald shall keep its outputs current through two acts: the structural currency check `scripts/deck_currency.py` and the refresh run.
- HERALD-CAP-67: A reader shall see and download any version of a deck's outputs that the repository ever held, with git as the history.
- HERALD-CAP-68: A reader shall learn what the `pyforge-pipeline-workbench` product is, and how far it has come, from its deck, poster, summary and docs pages.
- HERALD-CAP-69: Herald shall render the roadmap, dossier statuses and deck facts at build time, so no branch commits them.

## Constraints

- **The Dream is Tier 0 and this Spec is Tier 2** (2026-07-29, station-level; restored 2026-11-12). Where they differ, the Dream (`docs/dreams/pyforge-herald.md`) is the intent and this contract is what was agreed to build from it.
- **Ownership does not move with the work** (2026-07-29, station-level; restored 2026-11-12). Chains stay filed with the owning station (Charter §5), whatever surface the work touches.
- **Track the source and the deliverables; gitignore what regenerates** (2026-08-02). Build outputs (`dist/`, `node_modules/`) are gitignored per deck, and no `fragments.json` or `.mp4` is tracked. The 2026-08-02 plan sized the tracked set at about 144 files for nine stations (companion `artifact-tracking-matrix.md`, a record of that day); on 2026-11-12, 915 files are tracked under `presentations/`.
- **Multi-surface readiness** (2026-08-02; restored 2026-11-12, narrowed past HERALD-CAP-6). Decks ship as interactive HTML (the React/JSX deck's Vite bundle and the standalone Marp HTML, HERALD-CAP-55), editable PPTX (the Marp export, and the python-pptx fill and the native pptxgenjs-plus kind where they are run, HERALD-CAP-40..HERALD-CAP-42 and HERALD-CAP-57) and static infographics drawn as inline SVG in each deck's standalone poster (HERALD-CAP-14..HERALD-CAP-16). Every format is production-ready; nothing ships in a "preview" or "draft" state. The 2026-08-02 text named a fourth format, video scripts, which left with HERALD-CAP-6 on 2026-11-10; the narration extracts no longer ship as a format of their own, and each is rewritten with its deck (HERALD-CAP-65, amended 2026-11-28).
- **The three proclamation Moments are reached through the herald CLI and one web surface** (2026-08-02, HER-11..HER-13): `herald progress`, `herald success` and `herald notice` (`contract.md`), and the Progress, Success and Operations panels of `src/shared/packages/pyforge-herald/web/`. No Moment gets a platform of its own.
- **Moment 3 and Moment 4 claims are backed by retrievable evidence** (2026-08-02); no claim stands without a proof link. A success claim publishes only once each of its evidence links validates (`claims.publish`, through `evidence.validate_for_publish`), and a claim's evidence can cite an operations notice.
- **Herald reads steward's CI-surfaces answer only through `pyforge steward ci status --json`, as a committed snapshot** (2026-10-14, HERALD-CAP-59). It never imports `pyforge.steward`, never calls `gh`, and writes `docs-site/src/content/ci-status.json` only by running that command; a herald test may read steward's shipped schema file as data, since it is the frozen, externally consumed contract. The verdict is steward's: herald renders it and never re-derives drift, stuck or overdue from the other fields. The flag is read in herald's package through `pyforge.core.flags.read_boolean` and handed to the site build as an environment line (`pages_env.py`), so the site env gains no pyforge dependency. The entry's docsite-era mechanics (`docsite/tools/pages_second_host.py`, the Jinja macro, `dashboard.yml` as the one deploy caller) retired on 2026-10-15 with Story 43.7; one renderer under `docs-site/` serves the site and the artifact build (HERALD-CAP-61).
- **One header, read by every layout and given at assembly to mounted pages** (2026-11-22, HERALD-CAP-63). The header is one component; the pages other stations mount (the Vizro export, the marketplace) receive it from the build's assembly step, never a copy of the menu. Authored posters and deck twins are not rewritten: a light poster opens light.
- **The dossier rewrite keeps the A→B claims bound** (2026-11-26, HERALD-CAP-64). The A→B section and § 10 keep their `asserts:` grammar and their one date (HERALD-CAP-46, Story 51.2), and the tests that resolve them are not loosened. No flag: it is documentation, and one more counted figure on a page that already shows counted figures.
- **The repository is the source of every deck** (2026-11-28, HERALD-CAP-1, HERALD-CAP-30; replaces the 2026-08-02 constraint that one Design prototype per station was the source of truth). Every deck source is tracked under `presentations/<slug>/` and every derived file derives from it in the repository. Deck sources stay tracked so B regenerates any deck from them.
- **An artifact edit reaches the repository only by a hand merge** (2026-11-28, HERALD-CAP-66; replaces the 2026-08-02 constraint that every Design ↔ Code transfer was etagged). A refresh run reads each published artifact's comments and its edits since the version id `presentations/<slug>/published.json` records, re-applies each wanted edit to the source by hand, and only then regenerates. A publish the artifact refuses over an unmerged edit stops the run, which merges first and never forces.
- **Publishing to claude.ai is the operator's act** (2026-11-28, HERALD-CAP-66; HERALD-CAP-47's rule). Nothing herald runs writes to the operator's claude.ai account: the operator publishes, or an operator-owned routine does, and nothing in the repository installs a schedule.
- **The currency check is advisory, and doctor judges** (2026-11-28, HERALD-CAP-66; Charter §5). The check never gates a pull request; doctor's source runs the script from doctor's own checkout and never imports `pyforge.herald`.
- **The infographic pptx and Marp pair stay, and a pptx is re-exported only when its inputs change** (2026-11-28, HERALD-CAP-9, HERALD-CAP-22). The refresh run derives with the pinned Playwright headless shell and the bundled fonts from the lock, with no `pixi add` or `pixi update`.
- WHEN a test run derives deck facts, Herald shall derive them once for that run.

## Boundaries

- Non-goal: **Owning the console** (2026-07-29, station-level; restored 2026-11-12). The Guildhall is Marshal's ([[factory-console]]); Herald supplies its conviction and its look, not its machinery. The referent is pending a Charter amendment (2026-09-09): the substance holds (the hall is not Herald's), but `[[factory-console]]` is no longer a live Spec and the Pages console is retired; see the dependency in § Assumptions. Deliberately left un-reworded until the Charter rules.
- Non-goal: **Infrastructure** (2026-07-29, station-level; restored 2026-11-12). Moved to Marshal in the 2026-07-23 re-scope: BMAD monorepo and multi-project machinery and cross-agent portability belong to pyforge-marshal (the Dream, § The Dream), and Herald keeps their communication face only.
- Non-goal: **New deck-authoring infrastructure** (2026-08-02; amended 2026-11-28). Decks are authored in the repository as the files they already are; herald builds no authoring tool or editor of its own. The refresh run derives, exports and reports, and published artifacts are the review surface (HERALD-CAP-66).
- Non-goal: **A video pipeline** (2026-08-02). bmad-manticore is upstream, and herald implements no renderer. Since HERALD-CAP-6 retired on 2026-11-10, herald feeds it nothing; each narration extract is rewritten with its deck (HERALD-CAP-65, amended 2026-11-28).
- Non-goal: **Real-time collaboration** (2026-08-02; amended 2026-11-28). Nothing syncs live: an edit made on a published artifact reaches the repository by a hand merge at the start of the next refresh run, slide by slide, and the run's pull request shows each merged edit.
- Non-goal: **Replacing Moment 1** (2026-08-02; restored 2026-11-12). The deck family (Moment 1, the pitch: `herald deck`, HERALD-CAP-1 and HERALD-CAP-5..HERALD-CAP-10, of which HERALD-CAP-6 retired on 2026-11-10; HERALD-CAP-4, the Design bridge, retired on 2026-11-28) is complete and separate; the proclamation surfaces (Moments 2–4: `herald progress`, `herald success` and `herald notice`, HERALD-CAP-11..HERALD-CAP-13) complete the remaining Moments and do not reimplement it.
- Non-goal: **Marketing proclamation** (2026-08-02; restored 2026-11-12). Moments 2–4 (`herald progress`, `herald success` and `herald notice`, HERALD-CAP-11..HERALD-CAP-13) are internal visibility (what shipped, what changed, what is deprecated), not external marketing content; the deck family (Moment 1, the pitch, HERALD-CAP-1 and HERALD-CAP-5..HERALD-CAP-10) handles that.
- Non-goal: **Restyling Kedro-Viz or re-theming the standalone posters** (2026-11-22, HERALD-CAP-63). Kedro-Viz is upstream's app and its mounted export is never patched (it is framed, Story 53.3, never edited); the posters publish as committed.
- Non-goal: **A redesign of the dossier, or a page that keeps its removed history** (2026-11-26, HERALD-CAP-64). The dossier's components and look do not change, and the history of earlier reads gets no second page.
- Non-goal: **Byte-identical derivation across machines** (2026-11-28, HERALD-CAP-66). The pinned headless shell and the bundled fonts keep the operator's laptop's derivation stable; identical bytes on another machine are not a goal.
- Non-goal: **Migrating the Design deck projects into Claude** (2026-11-28). The Design projects are not converted one for one; the operator publishes the repository's sources as artifacts.
- Non-goal: **A hand-kept roadmap** (2026-11-28, HERALD-CAP-65; restated the same day). The roadmap is generated, never typed: one `kind: generated` docs page, shown by the docs site's `/status/` page and the dossier's campaign verbs, and a roadmap deck from the same data; there is no other roadmap page.

## References

- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/prd-pyforge-herald-2026-08-01/
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/architecture-pyforge-herald-2026-08-01/
- companion — artifact-tracking-matrix.md
- companion — workflow-stages.md
- companion — six-act-framework.md
- companion — station-roster.md
- companion — bridge-protocol.md
- companion — epic-structure.md
- companion — facts-ledger.md
- companion — infographic-standard.md
- companion — glossary.md
- companion — contract.md
- companion — capabilities-pyforge-herald/capabilities-pyforge-herald.md, each capability's former line text, intent and Success

## Notes

- Converted from `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/` by `scripts/bmad_v7_convert.py` (steward Story 164.3); the v6 tracking sources are in `archive-v6/`.
- Assumption: **The Modernist design system is tokenized and bound to the exports** (2026-08-02). The native `.pptx` export reads it as `ModernistDesignTokens` (`pptx_native.py`, HERALD-CAP-57); its video binding left with HERALD-CAP-6 on 2026-11-10.
- Assumption: **Each station's domain has a visual metaphor** (2026-08-02): warden lattices and gates, marshal policy composition, atlas pipeline stages. The station decks draw on them (companion `station-roster.md`, a record of that day).
- Assumption: **The 'Owning the console' non-goal waits on a Charter amendment** (2026-09-09, from the dropped § Residual dependencies; restored 2026-11-12). The Guildhall referent is the Charter's open question (`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md`, `open_questions`, still open on 2026-11-12), with one owner there, so this Spec's `open_questions` stays empty. Until the amendment lands, the non-goal's `[[factory-console]]` citation is known-stale, not a herald decision: on 2026-11-12 factory-console's Dream is archived and its Spec absorbed, and the retired GitHub-Pages console is guarded by `retired-console-check`. When the amendment lands, the referent is replaced in the same pass.
- Assumption: **The design-system mirrors live at `presentations/_design-systems/<name>/`** (2026-09-14, from spec-design-sync-loop; restored 2026-11-12). This is the design-system home HERALD-CAP-30's success names. It is a sibling of the deck twins that no deck glob matches (`scripts/fleet_scan.py` excludes it by name in `_NOT_A_DECK`), so no currency or Pages surface picks the mirrors up; `pptx_native.py` reads `_design-systems/modernist/` by its path (HERALD-CAP-57). On 2026-11-12 it holds `broadsheet`, `modernist` and `nocturne`, 84 tracked files. Moving the home to a top-level sibling is a one-line surface edit. From 2026-11-28 the mirror is the design systems' only source: the Design System artifacts the operator keeps are regenerated from it by a committed generator, and the photos the Design copies held land beside it (herald Story 67.1).
- Assumption: **The operator refreshes the CI-surfaces snapshot at each CI pause and resume** (the operator's ruling of 2026-11-01, carried in HERALD-CAP-59's intent and by `DW-herald-egm-2026-11-01-1`). It does not hold in fact: on 2026-11-12 `docs-site/src/content/ci-status.json` reads `fetched_at` 2026-10-14, while every surface resumed on 2026-10-16 (#2247). A stale snapshot is shown with its capture-time line (Story 42.4), never prevented; doctor Story 58.4 refreshes it once at this change's head (operator ruling 2026-11-10).
- Assumption: **The oracle tests this Spec names for HERALD-CAP-47 and HERALD-CAP-58..HERALD-CAP-61 run only where docs-site's npm install runs first: in `pyforge-herald-test-built`, and in the named-module coverage report `pyforge-herald-test-coverage`.** Their built-site tests need node and docs-site's npm install. `pyforge-herald-test-built` runs `docs-site-install` in the `site` env first, then both halves of herald's suite; in either half alone those tests skip, and CI's herald job runs the task with `HERALD_DOCS_SITE_REQUIRED=1`, under which a missing install fails them. `pyforge-herald-test-coverage`, an operator report, installs first and sets that variable too; `pyforge-herald-coverage-gate`, the PR gate, has no install, on purpose. A green `pyforge-herald-test` is no proof of those five capabilities.
- Assumption: **The dossier block goldens cannot be regenerated.** `tests/fixtures/dossier-block-goldens-2026-10-15.json` was frozen from the Jinja generator that Story 43.7 deleted, and `tests/meta/test_dossier_golden.py` holds the one renderer, `docs-site/src/lib/dossier-blocks.ts`, to it. A golden changes only by review, in the pull request that changes the renderer (HERALD-CAP-61's success names the file).
- Assumption: **Two herald surfaces are run by hand.** `scripts/export_notices_snapshot.py` (under `src/shared/packages/pyforge-herald/`) is wired to no pixi task, and the React app under `src/shared/packages/pyforge-herald/web/` is built by no workflow; no build checks either.
- Assumption: **`docs-site/src/lib/marketplace.ts` realizes `spec-pyforge-steward:STEWRD-CAP-171`** (the marketplace mount, steward Story 109.3) inside herald's surface. The file is under `docs-site/**`, which this Spec governs, so a change to it is reconciled on this Spec's memlog and judged against steward's capability.
- Assumption: **Standalone Claude Design closes on 2026-12-14** (2026-11-28). Its projects and design systems were inventoried and their files fetched and diffed against git by blob hash on 2026-11-28; the files herald keeps that exist in no git history land with Story 67.1, and the rest, Design's chats among them, are let go (operator, 2026-11-28).
- Assumption: **Published Slides and HTML artifacts keep versions** (2026-11-28, HERALD-CAP-66). The version id recorded at publish names what changed since. A Slides edit is saved as inline styles or a flat slide with no reverse path, so the hand merge works slide by slide.
- Assumption: **A scheduled routine can republish one of its owner's private artifacts, and herald's CLI cannot run from a clean clone** (2026-11-28, HERALD-CAP-66; the Claude Code routines documentation of that day). Herald's CLI imports third-party packages (among them PIL, `python-pptx` and FastAPI), which is why the check is a standalone script.
- Open question: Closed 2026-12-10: OQ-CAP-66-2 (whether and when the ten station posters are republished as Claude Artifacts after the refresh of Story 74.6), by operator ruling 2026-12-10 (bi): 'You republish all ten after 74.6 (Recommended)'. The operator republishes them once Story 74.6's pull request has merged and `deck_currency.py` reports current (the choice's text, the session's); publishing to the operator's claude.ai account stays the operator's act (HERALD-CAP-47's rule, HERALD-CAP-66) (`.memlog.md` decision of 2026-12-10).
- Open question: Closed 2026-12-07: OQ-CAP-66-1 (where Story 74.6's refresh lands), by operator ruling 2026-12-07 (av): 'Own run after the merge (Recommended)'; and OQ-CAP-60-1 (how a story at `built` is shown), by operator ruling 2026-12-07 (aw): 'Its own count, never done (Recommended)' (`.memlog.md` decisions of 2026-12-07).
- Open question: Closed earlier: HERALD-CAP-59's refresh question of 2026-10-14 (a scheduled job that runs `steward ci status` and opens a pull request, or an operator act at each pause and resume) was answered by the operator on 2026-11-01: an operator refresh at each pause and resume, no scheduled job (HERALD-CAP-59; `.memlog.md` decision of 2026-11-01; deferred-work row `DW-herald-egm-2026-11-01-1`).
- Dropped: HERALD-REQ-49 — the fold wrote it from the tail of a PRD sentence ('FR-14.2 is the next free id'), which the PRD never defines as a requirement, so no Story realizes it and its clause only records the next free id (`prd-pyforge-herald-2026-08-01.md` lines 1603 and 1715); operator ruling 2026-12-19 (ed), recorded on `docs/dreams/pyforge-steward.md`.
- Decision: 2026-12-26 — canonical alignment: the ticket's lines take the ruled names; the memlog holds the decision.
- Decision: 2026-12-29 — HERALD-CAP-69 minted with Epic 77 for the parallel-work effort; the operator selected the recommended option on cards 1 to 22 and A plus C on card 23. The memlog holds the decisions.
- Decision: 2026-12-31 — Wave 4 step 4a is herald Story 77.3. Herald derives deck facts once per test run. The Constraints line follows. The memlog holds the decision.
