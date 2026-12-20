---
title: "25.9: The living factory docs follow conda-forge-expert v8.109.0"
type: chore
ticket: 9
created: '2026-12-06'
status: done
difficulty: 'easy'
story: 25-9-the-living-factory-docs-follow-conda-forge-expert-v8-109-0
spec: spec-pyforge-marshal
surface:
  - docs/dreams/pyforge-marshal.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/.memlog.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/sprint-status-ledger.yaml
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/test-architecture.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture-conda-forge-expert.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture-bmad-infra.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/source-tree-analysis.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/project-overview.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/development-guide.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/project-parts.json
  - _bmad-output/projects/pyforge-marshal/.sync-baseline.json
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-25-9-the-living-factory-docs-follow-conda-forge-expert-v8-109-0.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/projects/pyforge-marshal/SYNC-RUNBOOK.md
  - .claude/skills/conda-forge-expert/CHANGELOG.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-aligned-to-the-installed-bmad-era/tickets/story-the-living-factory-docs-are-re-grounded-and-the-plan.md
warnings: []
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent

**Problem:** Story 25.8 (PR #2520, merged 2026-12-06 as `2082d575c4`) stamped the drift baseline at skill v8.108.0.
Steward Story 100.15 then merged (`d01584aa9d`) with a `retro(cfe):` MINOR bump of the skill to v8.109.0, and
`detectors-ci` again printed:

```
✔ bmad-drift             pass         0.6s  [bmad-drift] surface-changed: warn -- skill_version: baseline 8.108.0 -> live 8.109.0 (out-of-band change since git e12553cc94)
```

**Why it recurred:** a CFE MINOR bump trips `surface-changed` by design. SYNC-RUNBOOK names every CFE retro and skill
MINOR bump as the re-sync trigger, and `AGENTS.md` says: "After a CFE retro, run `pixi run -e pyforge-guild
bmad-drift-check`." The change that makes a `retro(cfe):` MINOR bump should carry the re-sync; 100.15's did not.

**Approach:** Story 25.8's method, one release wide. Read `CHANGELOG.md` v8.109.0: the bmad-suite generator writes the
pin policy's cap beside a held member's floor; `build-bmad-suite` skips only a real built artifact and refuses a member
recipe outside its range; two new test files; the three member recipes moved to their floors; no gotcha. The three
living documents whose subject that touches (`architecture-conda-forge-expert.md`, `architecture-bmad-infra.md`,
`source-tree-analysis.md`) take a dated line and `source_pin` v8.109.0, and so do `project-overview.md` and
`development-guide.md`, whose banners state the test and script figures the release moved (review round 1);
`project-parts.json` takes the re-measured figures. The other six keep their v8.108.0 pin: nothing in their subject
moved. Commit, then stamp the baseline.

Ledger key: `25-9-the-living-factory-docs-follow-conda-forge-expert-v8-109-0`. Type / Effort / Deps: docs / XS / none.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-39 (shipped 2026-09-06); no capability text moves; no AD moves.
- `spec-feature-flag-governance` Q1: a `docs` story needs no flag.

## Boundaries & Constraints

As Story 25.8's: figures measured in the session; earlier banners left as written; the baseline stamped after the
reconcile; no detector, threshold or test changes.

**Carried with doctor Story 21.17 in one PR**, on the main session's ruling of 2026-12-06 (the operator's standing
preference: one PR per effort).

</intent-contract>

## Measured 2026-12-06 at v8.109.0

| Fact | v8.108.0 | v8.109.0 | How measured |
|---|---|---|---|
| Skill version | 8.108.0 | 8.109.0 | `config/skill-config.yaml`, SKILL.md frontmatter |
| Gotchas, schema, MCP tools, phases, environments | G131, v29, 46, 22, 36 | unchanged | `bmad-groundtruth` |
| SKILL.md lines | 4,930 | 4,933 | `wc -l` |
| Skill test files / functions | 148 / 1,874 | 150 / 1,919 | `find`, `grep -E 'def test_'` |
| Script tier lines | 47,422 | 47,671 | `wc -l` over `scripts/*.py` |

## Acceptance Criteria

- **AC1.** `pixi run -e pyforge-guild bmad-drift-check` prints no `surface-changed` line, read from the report.
- **AC2.** `.sync-baseline.json`'s `git_head` is the commit that holds this story's document edits.

## Verification

**Commands:**
- `pixi run -e pyforge-guild bmad-drift-check` -- expected: exit 0, no `surface-changed` line.
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0.

## Spec Change Log

- 2026-12-06: minted from the station Dream's entry of the same date; carried in doctor Story 21.17's PR.
- 2026-12-06: done.
- 2026-12-06: a narrow independent review returned FAIL; the fixes are the commit after it, and the baseline is stamped
  again after that commit.

## Review findings (round 1, 2026-12-06)

- Major, fixed. "The other eight describe nothing the release moved" was false for two: `project-overview.md` and
  `development-guide.md` give the skill's test and script figures in their banners as measured on 2026-12-06, which
  v8.109.0 moved (153 files and 1,874 functions to 155 and 1,919; 47,422 script lines to 47,671). Both take the dated
  line and `source_pin` v8.109.0. The commit message of `e6513e1087` keeps the false sentence; this spec and a memlog
  line correct it.
- Minor, fixed. "1,919 test functions (unit 110, meta 36, integration 4)" read as a split of the functions; it is the
  split of the 150 files. The same wording in the 2026-12-06 banner of `architecture-conda-forge-expert.md` (Story 25.8)
  is corrected with it. `source-tree-analysis.md`'s line also gives the function and script figures.
- Nit, fixed in the memlog. The 25.9 memlog line gave every dated line the whole list; each line names what its
  document's subject moved.

## Criteria from v6 epics.md (Story 25.9)

Minted 2026-12-06 from the station Dream's entry of the same date ("the living factory docs follow conda-forge-expert v8.109.0"), a recurrence of Story 25.8's cadence one release later.

As an agent or operator reading marshal's factory documents,
I want the CFE MINOR that steward Story 100.15's retro shipped reflected in them, and the drift baseline stamped after that,
So that `bmad-drift` prints no `surface-changed` warning on `main`.

**Type:** docs • **Effort:** XS • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-39 (shipped 2026-09-06; no capability text moves); no AD moves
**Flag:** none (a `docs` story, `spec-feature-flag-governance` Q1)
**Surface:** `architecture-conda-forge-expert.md`, `architecture-bmad-infra.md`, `source-tree-analysis.md`, `project-overview.md`, `development-guide.md` and `project-parts.json` under `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/`, `_bmad-output/projects/pyforge-marshal/.sync-baseline.json`
**Spec:** `planning-artifacts/specs/spec-25-9-the-living-factory-docs-follow-conda-forge-expert-v8-109-0.md`
**Given** the baseline Story 25.8 stamped at skill v8.108.0 and the skill at v8.109.0 (steward Story 100.15's retro: the bmad-suite generator's caps and the `build-bmad-suite` repairs)
**When** the five living documents whose subject or banner figures that release moved take a dated line and `project-parts.json` its re-measured figures, and `python scripts/bmad_drift_check.py --write-baseline` runs after those edits are committed
**Then** `pixi run -e pyforge-guild bmad-drift-check` prints no `surface-changed` line
**And** the story records that a `retro(cfe):` MINOR bump trips this warning by design and that the change making it should carry the re-sync
**Status:** done
