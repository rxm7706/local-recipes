---
title: "25.8: The living factory docs are re-grounded and the drift baseline is stamped after the reconcile"
type: chore
ticket: 8
created: '2026-12-06'
status: done
difficulty: 'easy'
story: 25-8-the-living-factory-docs-are-re-grounded-and-the-drift-baseline-is-stamped-after-the-reconcile
spec: spec-pyforge-marshal
surface:
  - docs/dreams/pyforge-marshal.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/.memlog.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/sprint-status-ledger.yaml
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/test-architecture.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/index.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture-cf-atlas.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture-conda-forge-expert.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture-mcp-server.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture-bmad-infra.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/integration-architecture.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/development-guide.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/deployment-guide.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/source-tree-analysis.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/project-overview.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/project-parts.json
  - _bmad-output/projects/pyforge-marshal/SYNC-RUNBOOK.md
  - _bmad-output/projects/pyforge-marshal/.sync-baseline.json
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-25-8-the-living-factory-docs-are-re-grounded-and-the-drift-baseline-is-stamped-after-the-reconcile.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/projects/pyforge-marshal/SYNC-RUNBOOK.md
  - .claude/skills/conda-forge-expert/CHANGELOG.md
  - .claude/skills/conda-forge-expert/SKILL.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py
  - scripts/bmad_drift_check.py
  - pixi.toml
warnings: []
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent

**Problem:** `pixi run -e pyforge-guild detectors-ci` exits 0 and has printed one warning on its `bmad-drift` row for
two months: `surface-changed: warn -- gotcha_max: baseline 120 -> live 131 (out-of-band change since git
845724cbf9)`. The drift check run alone prints a second, `skill_version: baseline 8.91.8 -> live 8.108.0`.
`_bmad-output/projects/pyforge-marshal/.sync-baseline.json` was stamped on 2026-10-04. Since then the
conda-forge-expert skill shipped seventeen MINOR releases, and the living factory documents still describe the
factory as of v8.91.5. SYNC-RUNBOOK, the procedure for this, names `pixi run -e local-recipes bmad-drift-check`; the
`local-recipes` environment exposes no task since steward Epic 159, so the command fails as written.

**Approach:** follow SYNC-RUNBOOK Steps 0 to 3, in the shape of the 2026-10-04 hand pass (commit `29dba3a148`).

- Read `.claude/skills/conda-forge-expert/CHANGELOG.md` from v8.91.6 to v8.108.0 (the documents were pinned at
  v8.91.5) and measure the live surface: `bmad-groundtruth`, the `pixi.toml` environment, feature, solve-group and
  task tables at the baseline commit and at HEAD, the gotcha headings of `SKILL.md`, the script, wrapper and test
  directories, the MCP server's diff and its launch configs, and the paths that left the tree.
- Give each of the eleven living documents a dated 2026-12-06 banner: the live factory row, G121 to G131 in one
  clause each, the environment roster change, one paragraph on what moved in that document's own subject, and the
  list of statement classes its own body still carries from before the window (§ The sweep). Move
  `source_pin` to `conda-forge-expert v8.108.0` (`BMAD 6.12.4 / conda-forge-expert v8.108.0` on
  `architecture-bmad-infra.md`).
- Restate the body environment rosters of `index.md` and `project-overview.md`, put a dated note with the live
  rows above `integration-architecture.md`'s Family 1 table, and correct in place, each with a dated note, the body
  statements the window made false: the MCP registration (`index.md` item 7, `architecture-mcp-server.md`), the pixi
  config file (`deployment-guide.md` § Configuration Surfaces item 1), and the cf-graph cache rows
  (`architecture.md`).
- Re-derive `project-parts.json`'s `pixi_workspace` block from `pixi.toml`, and its test, config, MCP and cache
  strings from the tree; drop the two source trees that left it.
- Correct SYNC-RUNBOOK's commands to `pyforge-guild` and the `pyforge-marshal` folder, and the four pointers in it
  that no longer resolve (a retired skill id, a test path, the capability id, the Rule 2 citation).
- Commit, then run `python scripts/bmad_drift_check.py --write-baseline`, so the baseline's `git_head` names the
  last commit of the reconcile.

Ledger key: `25-8-the-living-factory-docs-are-re-grounded-and-the-drift-baseline-is-stamped-after-the-reconcile`.
Type / Effort / Deps: docs / S / none.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-39 (living factory docs re-grounded, with a named owner; shipped 2026-09-06). No
  capability text moves: the capability names marshal as the owner of the recurrence, and this is one recurrence.
- No AD moves.
- `spec-feature-flag-governance` Q1: a `docs` story needs no flag.

## Boundaries & Constraints

**Always:**
- State a figure only where it was measured in this session, and say in the banner how it was measured.
- Leave every earlier dated banner and the body text it marks historical as written.
- Stamp the baseline after the reconcile is committed.

**Never:**
- Never change a detector, a threshold or a test to clear the warning.
- Never re-derive what the window did not move: the `pyforge-packages` part of `project-parts.json` keeps its
  2026-07-25 body (the package set is the same at the baseline commit and at HEAD), and says so.
- Never number-patch the two plan documents (`PRD.md`, `epics-regenerable-factory.md`) or the two dated snapshots
  (`implementation-readiness-report.md`, `validation-report-PRD.md`): SYNC-RUNBOOK Step 1 routes each to its own
  skill, and the detector reports no currency finding on the plan documents.
- Never name a retired BMAD skill id in `architecture-bmad-infra.md` or `development-guide.md`
  (`test_no_retired_bmad_skill_ids.py` scans both).

</intent-contract>

## What the window changed

Measured on 2026-12-06 at `e0be51b02b`, against the baseline commit `845724cbf9`:

| Fact | Baseline | Live | How measured |
|---|---|---|---|
| Skill version | 8.91.8 | 8.108.0 | `SKILL.md` frontmatter, `config/skill-config.yaml`, `MANIFEST.yaml` |
| Highest gotcha | G120 | G131 | `^### G<n>` headings of `SKILL.md` |
| Schema, MCP tools, atlas phases | v29, 46, 22 | v29, 46, 22 | `bmad-groundtruth` |
| Environments | 36 | 36 | `tomllib` on `pixi.toml`: `cfe` joined, `conda-smithy` left |
| Features | 36 | 44 | `tomllib` on `pixi.toml` |
| Environments in a solve group | 0 | 33 (`estate` 31, `platform` 2) | `tomllib` on `pixi.toml` |
| `default` against `pyforge-guild` | same features | lacks `openfeature-file-eval` | `tomllib`; `11652db8d9` of 2026-10-09 |
| `wiki-*` tasks | 15 | 0 | `tomllib` on `pixi.toml` |
| Public scripts / private helpers | 66 / 7 | 67 / 9 | `scripts/*.py`, split on a leading underscore |
| CLI wrappers | 60 | 61 | `.claude/scripts/conda-forge-expert/*.py` |
| `SKILL.md` lines | 4,516 | 4,930 | `wc -l` |
| Skill test files / test functions | n/a | 148 / 1,874 (unit 108, meta 36, integration 4) | `find`, `grep -E 'def test_'` |
| Tracked MCP launch configs | 0 | 2 (`.cursor/mcp.json`, `.agents/mcp_config.json`) | `git ls-files` |
| `src/sentinel/`, `src/prototype/`, `docs/specs/`, `.windsurfrules`, `.junie/` | 7, 39, 5, 1, 1 files | 0 | `git ls-tree` at both commits |
| Tasks in `cfe` / `pyforge-guild` / `local-recipes` | n/a | 111 / 116 / 0 | `pixi task list -e <env>` |

Structural changes the banners carry: recipe work moved from the `local-recipes` environment to `cfe` (v8.107.0,
steward Epic 159); `refresh_wave.py` and its wrapper (v8.99.0); the atlas reads the bot's graph through
`_cf_graph_source.py` (v8.102.0); the MCP server reads pinning from its own prefix, launches builds in `cfe`, and
`migrate_to_v1` answers with G84's guidance and runs no process; `validate_recipe_yaml`, `license-checker
--check-source`, `recipe-generator.py` and the negative corpus (v8.94.0 to v8.97.0); BMAD core 6.12.0 to 6.12.4
inside the 6.12 minor.

## Acceptance Criteria

- **AC1 — The warning is gone.** `pixi run -e pyforge-guild bmad-drift-check` prints no `surface-changed` line,
  read from the printed report; `pixi run -e pyforge-guild detectors-ci` exits 0 and its `bmad-drift` row carries
  no warning.
- **AC2 — The reconcile came first.** `.sync-baseline.json`'s `git_head` is the short hash of the last commit that
  edits a living document, and that commit is an ancestor of the commit that holds the baseline.
- **AC3 — Nothing was loosened.** `git diff origin/main...HEAD --stat` names no file under `src/`, `scripts/` or
  `tests/` other than `scripts/.spec-surface-baseline.json`.
- **AC4 — The runbook's commands run.** Each command SYNC-RUNBOOK Step 0 and Step 3 name resolves: the two pixi
  tasks exist in `pyforge-guild`, and the baseline path exists.

## Binding

- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-12-06 entry "the living factory docs are re-grounded to
  conda-forge-expert v8.108.0".
- Epic: Epic 25 (done), the epic of Story 25.7; the story joins it under the operator's ruling of 2026-10-04 on
  fix-forward stories.

## Verification

**Commands:**
- `pixi run -e pyforge-guild bmad-drift-check` -- expected: exit 0 and no `surface-changed` line in the report.
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0.
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` -- expected: exit 0.

## Spec Change Log

- 2026-12-06: minted from the station Dream's entry of the same date; the warning was handed over by the session
  that landed PR #2518.
- 2026-12-06: the reconcile committed as `a4bca1ff62`; an independent review of that commit returned FAIL (below),
  and the fixes are the next commit. The baseline stamped after `a4bca1ff62` was never committed; it is stamped
  again after the fix commit.
- 2026-12-06: the round-1 fixes committed as `51918d5d28`; a second independent review returned FAIL (round 2,
  below) on one pattern, and the fixes are the commit after it (`473b56eb7f`).
- 2026-12-06: `origin/main` (`0579a06595`) merged in; a third independent review of `473b56eb7f` returned FAIL
  (round 3, below) on four classes the sweep lacked, and the fixes are the commit after the merge. The baseline is
  stamped after that commit, in the done commit.
- 2026-12-06: done.
- 2026-12-06: a fourth independent review, of `5455581b18` and `b4007e872b`, found three minor errors in round 3's
  own additions, fixed in the commit after it: `test-packaging` moved to `pyforge-atlas` with steward Story 159.4 on
  2026-12-03, not with the seven of Story 136.8 on 2026-11-25; the `pyforge-atlas` feature is also composed by
  `pyforge-container`, `pyforge-foundry-full` and `pyforge-foundry-full-stack`, so "only as `-e pyforge-atlas`" was
  wrong; and the round-3 sweep had 23 unnamed pairs before the fix, not 20. The baseline is stamped again after that
  commit.

## Review findings (round 1, 2026-12-06)

An independent reviewer read commit `a4bca1ff62` against the tree and returned FAIL: about 115 claims checked, six
major and seven minor findings. Each was re-measured in the session before it was fixed.

- Major, fixed. `deployment-guide.md` said no deployment surface changed, while the body still told a reader to copy
  the JFrog template over `.pixi/config.toml`, a tracked file. Banner and § Configuration Surfaces item 1 corrected.
- Major, fixed. Every banner called `default` an alias of `pyforge-guild`; it lacks `openfeature-file-eval` since
  2026-10-09. Banners and the two restated roster rows corrected.
- Major, fixed. `source-tree-analysis.md` listed new paths only. The banner now names what left the tree
  (`src/sentinel/` with fifteen `wiki-*` tasks, `src/prototype/`, `docs/specs/`, `.windsurfrules`, `.junie/`) and
  the `docsite/` rename; `development-guide.md` and `architecture.md` say so too.
- Major, fixed. `project-parts.json` kept a `pixi_workspace` block of 15 environments and 17 features, test figures
  of 2026-07-25 and the two deleted source trees. The block is re-derived from `pixi.toml`; the test, config, MCP
  and cache strings are re-measured; the deleted trees are dropped.
- Major, fixed. `architecture-mcp-server.md` missed the two tracked launch configs and the session hook on
  `submit_pr`, `prepare_submission_branch` and `migrate_to_v1`; its body and `index.md` item 7 said nothing in the
  repo registers the server. Banner extended, both body statements corrected with a dated note.
- Major, fixed. `architecture.md` said one structural change; the environments also gained solve groups. Stated in
  every banner.
- Minor, fixed. The window read v8.91.9 on, while the documents were pinned at v8.91.5: v8.91.6 and v8.91.7 are now
  covered, and `_cfe_push_strip.py` is attributed to v8.91.7.
- Minor, fixed. BMAD core moved 6.12.0 to 6.12.2 on 2026-10-13 and 6.12.2 to 6.12.4 in PR #2518.
- Minor, fixed. `integration-architecture.md`'s roster was not restated; a dated note above its Family 1 table gives
  the live rows. The Dream entry no longer says `project-parts.json` takes a banner.
- Minor, fixed. SYNC-RUNBOOK still named a retired skill id, a test path that moved, `MARSHL-CAP-7` for what is
  `spec-pyforge-marshal` MARSHL-CAP-39, and `CLAUDE.md` for Rule 2.
- Minor, fixed. Banners omitted `name_resolver.py`'s tier 0 (v8.100.0), Phase J's `test` edges and the four
  `cf-graph-<kind>.tar.gz` cache files (v8.102.0).
- Minor, not fixed here. The marshal Spec memlog's frontmatter does not parse as YAML (an unquoted colon in
  `topic:`). It predates this story, and seven of the fleet's eleven station memlogs read the same way; it is
  named in the PR as a follow-up.
- Minor, closed by the last commit. The first commit carried no ledger key and no matrix row; both land with the
  done flip.

## Review findings (round 2, 2026-12-06)

A second independent reviewer read both commits (`a4bca1ff62`, `51918d5d28`) and returned FAIL: about 310 claims
checked, one major and six minor findings. It confirmed every round-1 fix real, and that `project-parts.json`'s
`pixi_workspace` block and test figures match the tree key by key. Its finding was one pattern: a statement
corrected in one place still stood in others.

- Major, fixed. `project-overview.md`'s banner said its subject had no structural change beyond the recipe
  environment, while its body lists `src/sentinel/`, `src/prototype/`, `docs/specs/` and `.junie/` as present. The
  banner now names the three changes.
- Minor, fixed. The session hook denies `migrate_to_v1` outright, and `submit_pr` and
  `prepare_submission_branch` only unless `dry_run` is true (`.claude/hooks/pre-shell.py`,
  `match_outward_mcp_submission`). Banner and `project-parts.json` say so.
- Minor, fixed. `deployment-guide.md` kept three more instructions to configure the project `.pixi/config.toml`;
  corrected in place. Its banner no longer says the file became tracked in the window (it was tracked before the
  baseline; the window moved the skill's guidance and the reader).
- Minor, fixed. Two more rows called `default` an alias (`project-overview.md`, `integration-architecture.md`).
- Minor, fixed. `integration-architecture.md` said no contract changed while Contract 7b reads "not a repo
  artifact"; the banner and a dated note under the contract say it now holds for Claude Code only.
  `architecture-mcp-server.md`'s registration section carries the same dated note.
- Minor, fixed. `index.md`'s open risk on `src/sentinel/knowledge/` is marked closed.
- Minor, fixed by rule rather than line by line. The old cache name, the hand registration, the removed paths and
  the 2026-07-25 figures stand in many more body lines. Every banner now ends with the list of statement classes
  that its own document's body still carries, built by the sweep below.

### The sweep

One rule, checked by a script over the eleven living documents: a body line (not a banner, not a line carrying a
correction dated 2026-12-06) that matches a class below must have that class named in its document's 2026-12-06
banner. Before the round-2 fixes the sweep reported 33 misses over the first nine classes; after them, 0 misses
over all thirteen (43 document-and-class pairs named).

| Class | A body line matches |
|---|---|
| removed `src/sentinel/` | `src/sentinel`, `sentinel.knowledge`, `sentinel/knowledge`, `wiki-` |
| removed `src/prototype/` | `src/prototype`, `prototype/packages`, `atlas-kedro-viz`, `kedro-viz-proto` |
| retired `docs/specs/` | `docs/specs` not preceded by `archive/` |
| removed tool files | `.junie`, `windsurfrules` |
| MCP registration | `claude.json`, `.mcp.json`, `not a repo artifact`, `Nothing in this repo` / `the repo` |
| cf-graph cache name | `cf-graph-countyfair.tar.gz` |
| per-user pixi config | `.pixi/config.toml` not preceded by `~`, `/` or a word character |
| `default` as an alias | `default` and `alias` within one clause, unless "exact alias" |
| `docsite/` | `docsite` as a word |
| feedrattler | `feedrattler` |
| skill test figures | `1,186` |
| server line count | `2,266` |
| script line count | `41,410` |
| linter workflow (round 3) | `staged-recipes-linter`, `scripts/linter.py` |
| dashboard workflow (round 3) | `dashboard.yml` |
| `bmad-preflight` broken (round 3) | `ensure-bmad-preflight`, or `bmad-preflight` followed within 160 characters by broken, cannot succeed, do not run or does not exist |
| atlas tasks (round 3) | `dashboard-dryrun`, `dashboard-serve`, `vizro-ai-dryrun`, `wasm-build`, `wasm-smoke`, `publish-range`, `test-packaging` as words, or `pixi run publish` |
| removed tasks (round 3) | `site-check`, `site-serve`, `site-verify`, `deck-sync-proof`, `sync-upstream-public-fork` as words, or `pixi run site` |
| herald transport (round 3) | `mcp_transport`, `herald/transport`, `transport/mcp`, `real transport core`, `pyforge-herald (MCP transport)` |

After the round-3 fixes the sweep reports 0 misses over all nineteen classes (66 document-and-class pairs
named); before them, the six new classes had 23 unnamed pairs.

The script is not tracked: it is a one-off for this reconcile, and the table is enough to rerun it by hand.

## Review findings (round 3, 2026-12-06)

A third independent reviewer read `473b56eb7f` and returned FAIL. It confirmed every round-2 fix true and
re-implemented the sweep from the table above (143 document-and-class pairs checked, none unnamed). Its finding was
four classes the table lacked: facts the window changed that body lines still state the old way. Each was
re-measured before it was fixed, and each became a sweep class rather than a line edit.

- Major, fixed. `staged-recipes-linter.yml` described as a gate on every PR: deleted 2026-10-14 (`35344ca194`,
  steward Story 99.7).
- Major, fixed. `dashboard.yml` described as the deploy: deleted 2026-10-14 (`f7a658ccc3`, steward Story 102.1);
  `pages.yml` builds `docs-site/`.
- Major, fixed. `bmad-preflight` described as broken: its command is `pyforge steward session check` since
  2026-11-18 (`3abad607ba`).
- Major, fixed. Eight atlas dashboard, WASM and publish tasks named without an environment, while
  `development-guide.md`'s banner sent such commands to `cfe` or `pyforge-guild`: they moved from the
  `local-recipes` feature to `pyforge-atlas`, seven on 2026-11-25 (`a23007b20d`, steward Story 136.8) and
  `test-packaging` on 2026-12-03 (`31a395654c`, steward Story 159.4). The banner now names `pyforge-atlas`.
  The same task map (every task at both commits) showed six more removed tasks, added as one class.
- Minor, fixed. Herald's `transport/` described as present: deleted 2026-11-28 (`500ec4c562`).
- Minor, fixed. `deployment-guide.md`'s banner credited v8.105.2 with moving the template's header; that was
  `a784a82e80` (2026-11-17, doctor Stories 59.2 and 59.3).
- Minor, fixed. `architecture.md`'s two cache-name corrections carry the 2026-12-06 date.

## Criteria from v6 epics.md (Story 25.8)

Minted 2026-12-06 from the station Dream's entry of the same date ("the living factory docs are re-grounded to conda-forge-expert v8.108.0"), a recurrence of Story 25.7's cadence; the sentence above counts the seven stories of the 2026-08-24 mint.

As an agent or operator reading marshal's factory documents,
I want them re-grounded against what the conda-forge-expert skill shipped since the 2026-10-04 baseline, and the baseline stamped only after that,
So that `bmad-drift` reports no `surface-changed` warning and the next out-of-band change is measured from a true anchor.

**Type:** docs • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-39 (shipped 2026-09-06; no capability text moves); no AD moves
**Flag:** none (a `docs` story, `spec-feature-flag-governance` Q1)
**Surface:** the eleven living documents under `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/` (`index.md`, `architecture.md`, `architecture-cf-atlas.md`, `architecture-conda-forge-expert.md`, `architecture-mcp-server.md`, `architecture-bmad-infra.md`, `integration-architecture.md`, `development-guide.md`, `deployment-guide.md`, `source-tree-analysis.md`, `project-overview.md`) and `project-parts.json`, `_bmad-output/projects/pyforge-marshal/SYNC-RUNBOOK.md`, `_bmad-output/projects/pyforge-marshal/.sync-baseline.json`
**Spec:** `planning-artifacts/specs/spec-25-8-the-living-factory-docs-are-re-grounded-and-the-drift-baseline-is-stamped-after-the-reconcile.md`
**Given** `.sync-baseline.json` stamped on 2026-10-04 at conda-forge-expert v8.91.8 and gotcha G120, the skill at v8.108.0 and G131, and a SYNC-RUNBOOK whose commands name an environment that exposes no task
**When** each living document takes a dated 2026-12-06 banner stating the live factory row and what moved in its own subject, the body environment rosters and the body statements the window made false are corrected in place with a dated note, `project-parts.json` is re-measured, SYNC-RUNBOOK's commands and pointers resolve (`pyforge-guild`, `pyforge-marshal`), and `python scripts/bmad_drift_check.py --write-baseline` runs after those edits are committed
**Then** `pixi run -e pyforge-guild bmad-drift-check` prints no `surface-changed` line, and `detectors-ci` exits 0 with no warning on its `bmad-drift` row
**And** the baseline's `git_head` names the last commit of the reconcile, and no detector, threshold or test changed
**Status:** done

Added 2026-12-27: Story 25.3 is dropped. This entry covers `MARSHL-CAP-35` so Epic 25 still covers it.
