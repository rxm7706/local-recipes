---
title: '67.5: The refresh run re-derives every deck from hashed inputs after a hand merge'
type: feature
ticket: 5
created: '2026-11-28'
status: done
story: 67-5-the-refresh-run-re-derives-every-deck-from-hashed-inputs-after-a-hand-merge
spec: spec-pyforge-herald
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag:
  key: pyforge.herald.deck_refresh
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: 'herald deck sync-all re-derives every step on every run, as before'
  cleanup: '90 days after the flag is on in every environment, by 2027-02-26 (on_everywhere 2026-11-28 + 90 days); herald files the removal story'
surface:
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/sync_all.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/stamps.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py'
  - 'src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py'
  - 'src/shared/packages/pyforge-herald/tests/**'
  - 'scripts/deck_export.py'
  - 'scripts/deck_trio.py'
  - 'scripts/deck_facts.py'
  - 'presentations/*/published.json'
  - 'presentations/_design-systems/*/fonts/**'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md'
  - 'src/platform/config/flags.json'
  - 'src/platform/config/flag-overlays.json'
  - 'docs/governance/flag-inventory/pyforge-herald.md'
  - 'docs-site/src/lib/herald-pages.ts'
  - 'docs-site/src/pages/herald/decks/[...slug].astro'
  - 'docs-site/src/content/dossier/dossier.yml'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-5-the-refresh-run-re-derives-every-deck-from-hashed-inputs-after-a-hand-merge.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/facts-ledger.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** A refresh today re-derives every file on every run, stamps change with every commit, pptx files churn the repository, and nothing records what was last published, so edits made on a published artifact have no way back.

**Approach:** Record each published artifact's url and version id, merge its edits by hand first, then re-derive only where input hashes moved, with a pinned browser and bundled fonts.

Ledger key: `67-5-the-refresh-run-re-derives-every-deck-from-hashed-inputs-after-a-hand-merge`. Type / Effort / Deps: feature / L / S-67.3, S-67.4, S-67.6. Flag: `pyforge.herald.deck_refresh` (global; on in every environment from landing; fallback: `sync-all` re-derives every step on every run, as before; cleanup by 2027-02-26).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-66 (minted), HERALD-CAP-9, HERALD-CAP-21, HERALD-CAP-22, HERALD-CAP-32, HERALD-CAP-33, HERALD-CAP-36, HERALD-CAP-55 (amended 2026-11-28).
- FR-16.4 ← HERALD-CAP-66.
- pyforge-herald:AD-2, AD-3, AD-4 (amended).

## Boundaries & Constraints

**Always:**
- Gate each step on its inputs' hash.
- Track each published artifact's url and version id in `presentations/<slug>/published.json`.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never publish to claude.ai from the run.
- Never force a publish over an unmerged artifact edit.
- Never run `pixi add` or `pixi update`; the headless shell and fonts come from the lock and the tree.
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria

**Given** `sync-all` re-derives every step on every run, stamps name a commit and an etag, and nothing records which artifact version was last published
**When** the run starts with the hand merge from `presentations/<slug>/published.json`, and `herald deck sync-all` re-derives facts, the Infographic Deck and the exports only where an input hash moved, with the pinned Playwright headless shell and the bundled fonts
**Then** a second run on unchanged inputs writes nothing, a pptx is re-exported only when its inputs changed, and each stamp names its input hash and tool versions
**And** publishing to claude.ai stays the operator's act, and a publish the artifact refuses over an unmerged edit stops the run

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-herald pyforge-herald-test` -- expected: exit 0
- `pixi run -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/unit/test_sync_all.py -q` -- expected: exit 0
- `pixi run -e pyforge-guild pytest tests/scripts/test_deck_facts.py tests/scripts/test_deck_trio.py -q` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.5. Ledger key `67-5-the-refresh-run-re-derives-every-deck-from-hashed-inputs-after-a-hand-merge`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: implemented (wave 3, lane L1): hashed-input stamps (`stamps.py`), the derive plan (`refresh.py`: targets, tool versions from the Guild env's conda-meta, the pinned headless shell, the bundled-font manifest), `published.py` with `herald deck hand-merge` / `record-publish`, `sync-all` gated on stale steps behind the flag (`--force` to the scripts when it is off), `deck-trio` / `deck-export` gated on their stamps, `deck-facts` writing nothing for a header-only change. The flag's cleanup date reads 2027-02-26: `pyforge.core.flags` requires `on_everywhere` + 90 days. Not in the tree: the flag's `flags.json` / `flag-overlays.json` rows (src/platform, another lane), the bundled font files (a download needs the operator), and `playwright-chromium-headless-shell` in the Guild env (a `pixi.toml` edit and a lock) -- until then every pptx and Infographic Deck derive reports `derive-skipped: no chrome`.
- 2026-11-28: integration after wave 3. The flag's rows landed in `src/platform/config/flags.json` and every environment of `flag-overlays.json` (defaultVariant `on`, cleanup_by 2027-02-26), `docs/governance/flag-inventory/pyforge-herald.md` regenerated by `flag-inventory`, and `flag-gate-check` exits 0. Steward Story 152.3 put `playwright-chromium-headless-shell` in the Guild environment: `deck-trio pyforge-herald --deck` and `deck-export pyforge-herald deck-pptx`, run on a scratch copy against the worktree's Guild environment, derived in the shell with no `derive-skipped`. The docs site's family pages show each stamp's input hash (`artifactStamp` in `docs-site/src/lib/herald-pages.ts`: one recorded input's sha256, or the sha256 of several inputs' sorted `<path>:<sha256>` lines; no sidecar or the retired tree-and-etag shape reads `unstamped` with the file's own hash; HERALD-CAP-35), and the dossier's herald chips list `hand-merge`, `record-publish` and `currency`. Still not in the tree: the bundled font files (an operator download).
- 2026-11-28: the bundled font set lands at presentations/_design-systems/modernist/fonts/ (Archivo, IBM Plex Mono; OFL), the only families the station decks use besides the system monospace; Source Serif 4 and Inter were used only by retired decks.
- 2026-11-28: adversarial review fixes (review w4, round 1). `published.check_url`: `record_publish` writes only `https://claude.ai/<path>`, refusing a query string, a fragment, credentials, a port or another scheme or host as a `DeckUsageError` (exit 2), since `published.json` is tracked in a public repository. A stamp covers what changes its file's bytes: the Infographic Deck's and the Marp standalone HTML's inputs gain the bundled fonts (`refresh.bundled_font_inputs`: each `fonts.json` and the faces it lists; the Deck also the deck folder's `support.js` when present), and their tools record a hash of each herald module that rewrites their bytes (`pyforge.herald.refresh`; the HTML also `pyforge.herald.twins`) in place of the constant package version (`refresh.target_tools`); a pptx's coverage is unchanged. A new stamp carries no `uncommitted` field (it never cleared after a commit); an older stamp's still reads and its next write drops it. `sync_all.py` imports `refresh.POSTER_SUFFIX` instead of a duplicate; `pixi.toml`'s marp-cli comment no longer names the retired `deck pull`. `deck-trio` writes `<script src="./support.js">` only when the deck's folder has the file.
- 2026-11-28: adversarial review fixes (review w4, round 2). `published.check_url` refuses any whitespace or control character anywhere in the given url, surrounding ones included (`urlsplit` drops a tab, a newline or a carriage return before it parses, so the parts it judged were not the text written), and returns exactly the text it validated; `record-publish` no longer strips a url. `published.check_slug` makes a slug one directory name under `presentations/` (lowercase letters, digits and `-`) before any path is built from it, so `..` can no longer write `<root>/published.json`; `check_artifact_name` holds an artifact name to the same pattern, at `record-publish` (exit 2) and in `parse_record` (exit 1), and `changes_since` refuses a recorded source outside the deck. A Marp pptx renders from the same offline copy as the HTML, with the bundled fonts inlined: its stamp's inputs gain the fonts (`refresh.marp_inputs`) and its tools record `pyforge.herald.refresh` by content hash in place of the package version (`refresh.PPTX_MODULES`), so every pptx reads stale until its next derive. `deck-trio` wraps the slides in the `deck-stage` import only when the deck's folder ships `deck-stage.js`, which is then a trio input (`refresh.DECK_STAGE_JS`). The `deck-export` task description in `pixi.toml` restates what each stamp records.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.5)

As the operator on the laptop,
I want one run that merges artifact edits and re-derives only what changed,
So that a refresh is cheap, repeatable and never loses an edit someone made on a published artifact.

**Type:** feature • **Effort:** L • **Deps:** S-67.3, S-67.4, S-67.6 • **FR/AD:** spec-pyforge-herald HERALD-CAP-66 (minted), HERALD-CAP-9, HERALD-CAP-21, HERALD-CAP-22, HERALD-CAP-32, HERALD-CAP-33, HERALD-CAP-36, HERALD-CAP-55 (amended 2026-11-28); FR-16.4 ← HERALD-CAP-66; pyforge-herald:AD-2, AD-3, AD-4 (amended)
**Flag:** `pyforge.herald.deck_refresh` (global; on in every environment from landing; fallback: `sync-all` re-derives every step on every run, as before; cleanup by 2027-02-26)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/{sync_all.py,stamps.py,deck_pipeline.py,cli.py}`, `src/shared/packages/pyforge-herald/tests/**`, `scripts/deck_export.py`, `scripts/deck_trio.py`, `scripts/deck_facts.py`, `presentations/*/published.json`, `presentations/_design-systems/*/fonts/**`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md`, `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `docs/governance/flag-inventory/pyforge-herald.md`
**Spec:** `planning-artifacts/specs/spec-67-5-the-refresh-run-re-derives-every-deck-from-hashed-inputs-after-a-hand-merge.md`
**Given** `sync-all` re-derives every step on every run, stamps name a commit and an etag, and nothing records which artifact version was last published
**When** the run starts with the hand merge from `presentations/<slug>/published.json`, and `herald deck sync-all` re-derives facts, the Infographic Deck and the exports only where an input hash moved, with the pinned Playwright headless shell and the bundled fonts
**Then** a second run on unchanged inputs writes nothing, a pptx is re-exported only when its inputs changed, and each stamp names its input hash and tool versions
**And** publishing to claude.ai stays the operator's act, and a publish the artifact refuses over an unmerged edit stops the run
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-57` (FR-16.4), `HERALD-CAP-9`, `HERALD-CAP-21`, `HERALD-CAP-22`, `HERALD-CAP-32`, `HERALD-CAP-33` and `HERALD-CAP-36`. Restored on the evidence of `archive-v6/epics.md` line 3234, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-66 (minted), CAP-9, CAP-21, CAP-22, CAP-32, CAP-33, CAP-36, CAP-55 (amended 2026-11-28); FR-16.4 ← CAP-66; pyforge-herald:AD-2, AD-3, AD-4 (amended)
