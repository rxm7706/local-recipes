---
title: '40.1: The Sentinel text lands in the intake archive'
type: chore
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'medium'
story: 40-1-the-sentinel-text-lands-in-the-intake-archive
spec: spec-pyforge-scribe
surface:
  - archive/docs/intake/sentinel/Sentinel-Build-Spec-vlatest.md
  - archive/docs/intake/sentinel/Sentinel-Engineering-Deck-v2026-04-19-2.html
  - archive/docs/intake/sentinel/Sentinel-Stakeholder-Deck-v2026-04-19-2.html
  - archive/docs/intake/sentinel/archive/2026-04-19/ARCHIVE_INDEX.md
  - archive/docs/intake/sentinel/archive/2026-04-19/Sentinel-Build-Spec-v2026-04-19-1.md
  - archive/docs/intake/sentinel/archive/2026-04-19/Sentinel-License-Airgap-Audit-v2026-04-19-1.md
  - archive/docs/intake/sentinel/archive/2026-04-19/Sentinel-WASM-Airgap-Install-v2026-04-19-1.md
  - archive/docs/intake/sentinel/archive/2026-04-19/Sentinel-WASM-AllLocal-Addendum-v2026-04-19-1.md
  - archive/docs/intake/sentinel/archive/2026-04-19/Sentinel-WASM-Analysis-v2026-04-19-1.md
  - archive/docs/intake/sentinel/archive/Sentinel-Build-Spec-Addendum-v1.1.md
  - archive/docs/intake/sentinel/archive/Sentinel-Build-Spec.md
  - archive/docs/intake/sentinel/archive/Sentinel-Spec-v2.0-Review.md
  - archive/docs/intake/sentinel/scripts/commit_v2.1.sh
  - archive/docs/intake/sentinel/scripts/figma-variables-to-tokens.mjs
  - archive/docs/intake/sentinel/scripts/merge-tokens.mjs
  - archive/docs/intake/sentinel/scripts/potx-to-tokens.py
  - archive/docs/intake/sentinel/scripts/tokens-to-figma-variables.mjs
  - archive/docs/intake/sentinel/scripts/tokens-to-potx.py
  - archive/docs/intake/sentinel/tokens/README.md
  - archive/docs/intake/sentinel/tokens/tokens.figma.json
  - archive/docs/intake/sentinel/tokens/tokens.json
  - archive/docs/intake/sentinel/tokens/tokens.light.json
  - archive/docs/intake/sentinel/tokens/tokens.pptx.json
  - archive/docs/intake/sentinel/README.md
  - presentations/llm-knowledge-bases/README.md    # herald-governed: herald's memlog carries its Surface reconcile
  - src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py
  - .github/workflows/pyforge-station-tests.yml    # scribe_live_paths gains archive/docs/intake/sentinel (the guard's reads fire its job)
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-40-1-the-sentinel-text-lands-in-the-intake-archive.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - archive/docs/dreams/sentinel.md
  - archive/docs/intake/sentinel/README.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Standalone Claude Design closes on 2026-12-14. The archived Sentinel Dream and `archive/docs/intake/sentinel/README.md` list the ancestor effort's v2.1 build spec, its engineering and stakeholder decks, its superseded drafts and audits and its design-token tools as "deliberately left at the source (pull on activation)" in the Design project "LLM Knowledge Bases". They were fetched on 2026-11-28 into a harvest outside the repository (`keep/llm-knowledge-bases__fca0375d/`) and are in no repository, so the Dream's evidence ends with the service. CHAIN-STANDARD § 11 admits an archive entry only by `git mv` of a tracked path, and these files never had one.

**Approach:** The operator ruled an exception (2026-11-28: "repatriate the sentinel material into the repo", then "Land the text"): the 23 text files land under `archive/docs/intake/sentinel/` at their harvest-relative paths, beside `COMMIT_MSG.txt` and `PR_BODY.md`; the 26 PNG images of `screenshots/` and `uploads/` do not. The copy is byte for byte, except a removal the story names in its Spec Change Log. The repository is public, so before the commit: (1) every home-directory path (`/home/<name>`, `/Users/<name>`) and e-mail-like string in a landed file is removed (the harvest holds none at 2026-11-28; a public repository owner inside a repository URL, `rxm7706/unity-data-stack` in the two archived build specs, is not a local user name and stays); (2) `pixi run -e pyforge-guild pyforge steward keys audit --secrets archive/docs/intake/sentinel` runs over the staged files and exits 0. The intake `README.md` is rewritten: "Repatriated here" lists every file (the three that were there and the 23 that land), the "Deliberately left at the source" table becomes a "Not repatriated" note for the screenshots and uploads (size, reason) and a pointer from the origin essay deck to `presentations/llm-knowledge-bases/`, and its etag column goes (the files are now the evidence). `presentations/llm-knowledge-bases/README.md` stops calling the Sentinel files "unrelated" and links to the Sentinel Dream. A new meta-test, `tests/meta/test_sentinel_intake.py` (module-level `pytestmark = pytest.mark.live_tree`), holds the manifest of the 23 paths and `intake_findings(intake_root)` returns one finding per fault, naming the path: a listed file absent; an image file present; a home-directory path or an e-mail-like string in a landed file; the README carrying "left at the source" or "pull on activation". Fixture trees plant each case beside a clean twin.

Ledger key: `40-1-the-sentinel-text-lands-in-the-intake-archive`. Type / Effort / Deps: chore / M / none.

### Living CAP citations

- `spec-pyforge-scribe` SCRIBE-CAP-37 (minted 2026-11-28; FR-56): this story builds it; the meta-test and the secrets audit are its success commands.

## Boundaries & Constraints

**Always:** copy from `keep/llm-knowledge-bases__fca0375d/` and leave the harvest unedited; keep the harvest-relative layout (`archive/2026-04-19/`, `scripts/`, `tokens/`); `git add` the files and audit the staged set before the commit; record each removal (path, line, what) in the Spec Change Log; keep the module-level `live_tree` mark on the test.

**Never:** land an image; land anything beyond the 23 files; edit `COMMIT_MSG.txt` or `PR_BODY.md`; delete or move a tracked file; import steward internals from the test (the audit is a command, not a test dependency); touch `archive/docs/dreams/sentinel.md` (a separate, archived Dream) or any other station's files except the one `presentations/llm-knowledge-bases/README.md` line, which herald's memlog reconciles.

</intent-contract>

## Acceptance Criteria

- **AC1 — The 23 files are there and no image is.**
  `test "$(git ls-files archive/docs/intake/sentinel | wc -l)" -eq 26` exits 0 (the 23 files, `COMMIT_MSG.txt`, `PR_BODY.md`, `README.md`), and `! git ls-files archive/docs/intake/sentinel | grep -Eiq '\.(png|jpe?g|gif|webp|svg)$'` exits 0.
- **AC2 — Nothing a public repository must not carry.**
  `pixi run -e pyforge-guild pyforge steward keys audit --secrets archive/docs/intake/sentinel` exits 0 and prints `clean`, and `! grep -rEq '/home/[A-Za-z0-9_.-]+|/Users/[A-Za-z0-9_.-]+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' archive/docs/intake/sentinel` exits 0.
- **AC3 — The README says what is here.**
  The README has a "Repatriated here" section naming every file group and no "left at the source" or "pull on activation" text; the screenshots and uploads appear once, as not repatriated; `presentations/llm-knowledge-bases/README.md` does not call the Sentinel files unrelated.
- **AC4 — The meta-test holds it.**
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py -q` exits 0 on the live tree, one parametrized case per fault SCRIBE-CAP-37 lists, each beside its clean twin.
- **AC5 — Lint and types, and the station's suites.**
  `pixi run --frozen -e pyforge-guild lint-types` exits 0; `pixi run -e pyforge-scribe pyforge-scribe-test` and `pixi run -e pyforge-scribe pyforge-scribe-live-test` exit 0.

## Verification

**Commands:**
- `test "$(git ls-files archive/docs/intake/sentinel | wc -l)" -eq 26` -- expected: exit 0 after `git add` (23 landed files plus the three already tracked).
- `! git ls-files archive/docs/intake/sentinel | grep -Eiq '\.(png|jpe?g|gif|webp|svg)$'` -- expected: exit 0 (no image is tracked there).
- `pixi run -e pyforge-guild pyforge steward keys audit --secrets archive/docs/intake/sentinel` -- expected: exit 0, prints `clean`; run on the staged set, before the commit.
- `! grep -rEq '/home/[A-Za-z0-9_.-]+|/Users/[A-Za-z0-9_.-]+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' archive/docs/intake/sentinel` -- expected: exit 0 (no home-directory path or e-mail-like string).
- `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py -q` -- expected: exit 0; exits 1 naming the path when a listed file is removed, an image is added, a home-directory path is planted or the README regains "left at the source".
- `pixi run -e pyforge-scribe pyforge-scribe-test` and `pixi run -e pyforge-scribe pyforge-scribe-live-test` -- expected: both exit 0.
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run -e pyforge-guild spec-surface-check` -- expected: exit 0 after the memlog's Surface reconcile line and `python scripts/spec_surface_check.py --write-baseline --spec pyforge-scribe/spec-pyforge-scribe` from a clean, `git add`ed tree; herald's Spec reconciles `presentations/llm-knowledge-bases/README.md` in its own memlog and stamp.

## Binding

- Parent capability: `spec-pyforge-scribe` SCRIBE-CAP-37 (minted 2026-11-28); FR-56.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-28 entry *The Sentinel text comes home before Claude Design closes*; the archived ancestor `archive/docs/dreams/sentinel.md`.
- Epic: Epic 40. Ledger key `40-1-the-sentinel-text-lands-in-the-intake-archive`, minted `backlog`.
- Same PR as herald Epic 67 (herald's entry of the same date retires herald's Design verbs; Story 40.2 follows it).

## Spec Change Log

- 2026-11-28: minted with Epic 40. The harvest holds 23 text files, not the 22 the Dream entry counts: the build spec (1), the two decks (2), `archive/` (9: six under `archive/2026-04-19/`, three beside it), `scripts/` (6), `tokens/` (5); all 23 are in the manifest.
- 2026-11-28: implemented. The 23 files were copied byte for byte from the harvest (`cmp` clean); the privacy scan of the landed text found no home-directory path, e-mail-like string or credential, so no landed file was edited and nothing was removed. The three `rxm7706/unity-data-stack` mentions are public repository URLs and stay. The intake `README.md` and `presentations/llm-knowledge-bases/README.md` are rewritten; `tests/meta/test_sentinel_intake.py` is new (14 cases); `steward keys audit --secrets archive/docs/intake/sentinel` exits 0 (clean).
- 2026-11-28: review follow-up (wave 3). The new live-tree guard reads `archive/docs/intake/sentinel/`, which no `scribe_live` trigger declared, so steward's `test_station_tests_trigger_map.py::test_every_read_and_declared_glob_fires_its_job` went red (25 reads firing no job). `.github/workflows/pyforge-station-tests.yml`'s `scribe_live_paths` array gains `archive/docs/intake/sentinel` (`on.pull_request.paths` already carries `archive/**`); the trigger-map module passes (64 tests). This is the one line outside the story's first surface, a steward-owned workflow, taken because the story's own test made the read; the surface list names it.
- 2026-11-28: review follow-up (adversarial review). The story's "Never: land anything beyond the 23 files" had no guard: `intake_findings` gains an unlisted-file fault (a file under the intake root that is neither one of the 23 nor `README.md`, `COMMIT_MSG.txt` or `PR_BODY.md`; an image stays named once, as an image), planted twice (`notes/extra-draft.md`, `scripts/commit_v2.2.sh`) beside the clean twin, and the manifest test pins the 23 plus the intake's own three at AC1's 26; the module passes on the live tree (16 tests).
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 40.1)

As a reader of the archived Sentinel Dream,
I want the ancestor effort's build spec, decks, superseded drafts and design-token tools in the repository,
So that the evidence survives the close of standalone Claude Design on 2026-12-14 and the intake README says what is here.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** FR-56 (SCRIBE-CAP-37); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a chore: checked-in archive files are landed and described; the new meta-test judges them and gates no runtime branch)
**Surface:** `archive/docs/intake/sentinel/Sentinel-Build-Spec-vlatest.md`, `archive/docs/intake/sentinel/Sentinel-Engineering-Deck-v2026-04-19-2.html`, `archive/docs/intake/sentinel/Sentinel-Stakeholder-Deck-v2026-04-19-2.html`, `archive/docs/intake/sentinel/archive/2026-04-19/ARCHIVE_INDEX.md`, `archive/docs/intake/sentinel/archive/2026-04-19/Sentinel-Build-Spec-v2026-04-19-1.md`, `archive/docs/intake/sentinel/archive/2026-04-19/Sentinel-License-Airgap-Audit-v2026-04-19-1.md`, `archive/docs/intake/sentinel/archive/2026-04-19/Sentinel-WASM-Airgap-Install-v2026-04-19-1.md`, `archive/docs/intake/sentinel/archive/2026-04-19/Sentinel-WASM-AllLocal-Addendum-v2026-04-19-1.md`, `archive/docs/intake/sentinel/archive/2026-04-19/Sentinel-WASM-Analysis-v2026-04-19-1.md`, `archive/docs/intake/sentinel/archive/Sentinel-Build-Spec-Addendum-v1.1.md`, `archive/docs/intake/sentinel/archive/Sentinel-Build-Spec.md`, `archive/docs/intake/sentinel/archive/Sentinel-Spec-v2.0-Review.md`, `archive/docs/intake/sentinel/scripts/commit_v2.1.sh`, `archive/docs/intake/sentinel/scripts/figma-variables-to-tokens.mjs`, `archive/docs/intake/sentinel/scripts/merge-tokens.mjs`, `archive/docs/intake/sentinel/scripts/potx-to-tokens.py`, `archive/docs/intake/sentinel/scripts/tokens-to-figma-variables.mjs`, `archive/docs/intake/sentinel/scripts/tokens-to-potx.py`, `archive/docs/intake/sentinel/tokens/README.md`, `archive/docs/intake/sentinel/tokens/tokens.figma.json`, `archive/docs/intake/sentinel/tokens/tokens.json`, `archive/docs/intake/sentinel/tokens/tokens.light.json`, `archive/docs/intake/sentinel/tokens/tokens.pptx.json`, `archive/docs/intake/sentinel/README.md`, `presentations/llm-knowledge-bases/README.md` (herald-governed: herald's memlog carries its Surface reconcile), `src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py`
**Spec:** `planning-artifacts/specs/spec-40-1-the-sentinel-text-lands-in-the-intake-archive.md`
**Given** 23 text files of the Sentinel effort in the harvest outside the repository (the build spec, two decks, nine superseded drafts and audits, six design-token scripts, five token files), and an intake README that lists them as "deliberately left at the source" beside `COMMIT_MSG.txt` and `PR_BODY.md`
**When** the files are copied to `archive/docs/intake/sentinel/` at their harvest-relative paths, each home-directory path and e-mail-like string is removed, the staged diff is audited with `steward keys audit --secrets`, and the README table is rewritten
**Then** `archive/docs/intake/sentinel/` holds the 23 files beside `COMMIT_MSG.txt`, `PR_BODY.md` and `README.md`, and no image
**And** the README names each file as repatriated and no row as left at the source; the screenshots and uploads are listed as not repatriated, with their size and the reason; the origin essay deck is pointed at `presentations/llm-knowledge-bases/`
**And** `presentations/llm-knowledge-bases/README.md` no longer calls the Sentinel files unrelated to this repository and points at the Sentinel Dream
**And** `test_sentinel_intake.py` exits 0 on the live tree and fails, naming the path, for each case SCRIBE-CAP-37's success lists; the secrets audit exits 0
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-CAP-37`. Restored on the evidence of `archive-v6/epics.md` line 1634, the archived Story's `**FR/AD:**` field: FR-56 (CAP-37); no AD moves.

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-23` (FR-56). Restored on the evidence of `archive-v6/epics.md` line 1634, the archived Story's `**FR/AD:**` field: FR-56 (CAP-37); no AD moves.
