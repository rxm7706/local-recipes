# Glossary — Herald (pointers only)

Companion to the initiative ticket, added 2026-11-01 (EGM fleet audit, marshal Story 113.7; finding HER-M-C6). It names the
station terms the audit's fresh-context reviewers met undefined in HERALD-CAP-58..HERALD-CAP-61, one line each, and points at the
place that defines each; it restates nothing defined elsewhere. Fleet terms (station, `CAP-n`, `FR-n`, `AD-n` and its
prefixes, Lane 1, Twin, Tier, the rebase, Path B) are defined in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md` § 0; a qualified `spec-<x>:CAP-n` cite follows its § 2.

Spine below means `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/architecture-pyforge-herald-2026-08-01/architecture-pyforge-herald-2026-08-01.md`.

## The Pages site

- **M3** — the "one Astro generator" configuration the operator chose on 2026-10-13 (beside M1 and M2; M4 rejected), which HERALD-CAP-61 realizes: design-thinking (§ *The record*) § *Generated Ideas* and § *Top Concepts*, row 3.
- **Dev overlay** — the `dev` values of `src/platform/config/flag-overlays.json`, which `.github/workflows/pages.yml` resolves because it sets no `PYFORGE_ENVIRONMENT` (`dev` when unset, `pyforge.core.flags`): that workflow's step *Resolve build env (flags)*; HERALD-CAP-60.
- **herald:AD-21** — one Pages artifact, one owner per path prefix, one deploy caller: spine § *AD-21*, with its 2026-10-14 amendment.
- **The placement rule** — which surfaces live on Pages and which on Lane 1: spine § *AD-21*, amendment of 2026-10-14.
- **AD-21 rule 5 (vendored)** — upstream files kept byte-identical and exempt from the origin check: spine § *AD-21* rule 5; the files are `docs-site/scripts/pages.mts`'s `VENDORED`.
- **herald:AD-23** — one generator renders every prefix; another station's output is data it reads: spine § *AD-23*.
- **One registry** — `docs/map.yaml` `sections:`, the source of every menu: `spec-pyforge-doctor:DOCTOR-CAP-90`; DOCTOR-CAP-58.
- **Section, menu entry** (older text: *nav tile*) — one `docs/map.yaml` `sections:` row and the menu links it yields: HERALD-CAP-58.
- **Mount** — a static tree copied into the artifact unbuilt (Kedro-Viz, Vizro, marketplace): HERALD-CAP-60; `NOT_PAGES` in `docs-site/src/lib/artifact.ts`.
- **`kedro-viz-export` artifact** — atlas's Actions artifact that fills the Kedro-Viz mount: `spec-pyforge-atlas:ATLAS-CAP-62`; ATLAS-CAP-60.
- **Guild step** — a step of steward's `.github/workflows/pages.yml` run in the Guild env: `spec-pyforge-steward:STEWRD-CAP-168`; STEWRD-CAP-60.
- **Build input** — a gitignored file a Guild step writes before the build (`fleet-status.json` and the `/changes/` and `/status/runs/` inputs): HERALD-CAP-60, HERALD-CAP-61; `PAGES_BUILD_INPUTS_DIR` in `docs-site/src/lib/agent-surface.ts`; the unwritten ones are `DW-steward-43-6-1`.
- **Snapshot** — `docs-site/src/content/ci-status.json`, the committed CI status the tile and `/status/ci/` read: HERALD-CAP-59.
- **Built-from line** — the footer naming the build: HERALD-CAP-61; `docs-site/src/lib/built-from.ts`.
- **The URL set** (older text: *every URL the 2026-10-13 artifact held*) — the list `test_one_generator.py`'s AC7 test enumerates: HERALD-CAP-61.

## The dossier

- **The artifact build** — `herald/artifact/dossier.html`, the body-only dossier for the Claude Artifact tool: HERALD-CAP-47; `docs-site/README.md` § *The artifact build*.
- **Block type** — the `type:` of a dossier block, drawn by `renderBlock`: HERALD-CAP-61; `docs-site/src/lib/dossier-blocks.ts`.
- **Token stream** — a rendered block read as its start-tag names and non-blank text runs, in order, which the golden test compares with the frozen `tests/fixtures/dossier-block-goldens-2026-10-15.json`: HERALD-CAP-61; `_TokenParser` in herald's `tests/meta/test_dossier_golden.py`.
- **The measurer** — `docs-site/scripts/verify_claims.py`: HERALD-CAP-46.
- **`check:` stat** (as `check: src_lines`) — a dossier stat the measurer computes at build: HERALD-CAP-46, HERALD-CAP-61; `docs-site/src/content/dossier/dossier.yml`.

## The decks

- **The ten families** — the deck families the gallery shows, one per `site.yml` `infographics` include: HERALD-CAP-35, HERALD-CAP-61.
- **HTML twin** — a deck's self-contained browser copy: HERALD-CAP-55. It is not CHAIN-STANDARD § 0's *Twin*.
- **Design twin** — an HTML page exported from a Design project and kept under `presentations/<slug>/project/` (a poster `site.yml` `infographics` includes, or a deck family's Infographic Deck or Executive Summary), published unmodified but for its font links at `/herald/twins/…`: HERALD-CAP-61; `docs-site/scripts/populate-public.mts`, `docs-site/README.md` § *Adding or removing an infographic*.
- **Poster, fact ledger** — `infographic-standard.md` and `facts-ledger.md` beside this file; **the trio**, HERALD-CAP-20; the six acts, `six-act-framework.md`; how a deck moves between the repository and a published artifact, `bridge-protocol.md`.

## The record

- **This memlog** — `.memlog.md` beside this file, the canonical record the initiative ticket is derived from.
- **Design-thinking § *Target information architecture*** — `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/design-thinking-pyforge-herald-pages-redesign-2026-10-13.md`.
- **The reconcile, the scoped stamp** — `AGENTS.md` § *Pre-PR Pre-flight Checklist* item 5.
- **HER-M-\*, HER-D-\*** — finding ids of the EGM audit of 2026-11-01 (`M` a mint-stage finding on HERALD-CAP-58..HERALD-CAP-61, `D` a decompose-stage one on Epics 39-43), each a row with its decision and reason in `research/egm-audit-2026-11-01.md` § *Findings*.
