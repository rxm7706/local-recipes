---
title: '57.1: the kedro-viz prototype mirror is deleted with every reference that keeps it alive'
type: chore
ticket: 1
created: '2026-12-03'
status: done
story: 57-1-the-kedro-viz-prototype-mirror-is-deleted-with-every-reference-that-keeps-it-alive
spec: spec-pyforge-atlas
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
surface:
  - 'src/prototype/packages/pyforge-atlas-kedro-viz/ (deleted, 39 files)'
  - 'pixi.toml'
  - '.github/workflows/pyforge-station-tests.yml'
  - '.dockerignore'
  - '.claude/skills/conda-forge-expert/quickref/commands-cheatsheet.md'
  - 'docs/how-to/pixi-tasks.md'
  - 'docs/reference/github-workflows.md'
  - '_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-57-1-the-kedro-viz-prototype-mirror-is-deleted-with-every-reference-that-keeps-it-alive.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/archive-v6/epics.md
  - docs/dreams/pyforge-atlas.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `src/prototype/packages/pyforge-atlas-kedro-viz/` was a temporary, dependency-free stub mirror of the atlas pipelines, built so kedro-viz could render a DAG before atlas could (moved there 2026-07-18). Since atlas Epic 12 the `kedro-viz-publish` workflow builds the export from the real atlas DAG (ATLAS-CAP-62), so the mirror proves nothing the real export does not. It has drifted: a regeneration on 2026-12-03 added five pipelines atlas has and the mirror lacks. It is 39 tracked files, about 4.7 MB, almost all checked-in images, with four hand-run pixi tasks and references in a workflow, `.dockerignore`, the CFE cheatsheet and the Spec's surface.

**Approach:** Delete the directory and its four `pyforge-atlas` tasks (`kedro-viz-proto`, `capture-kedro-viz-proto`, `kedro-run-proto`, `regenerate-kedro-viz-proto`); drop the two `src/prototype/**` path filters from `pyforge-station-tests.yml`; correct the `.dockerignore` comment that counted the mirror's `conf/` tree; remove the cheatsheet's two prototype lines (CFE v8.107.1, its own `retro(cfe):` commit); drop the glob from `spec-pyforge-atlas`'s surface (memlog decision, script render); regenerate the generated pages. History keeps the mirror. The lab's dependency table, whose comments still name the deleted task, is the operator's and is left as it is.

Ledger key: `57-1-the-kedro-viz-prototype-mirror-is-deleted-with-every-reference-that-keeps-it-alive`. Type / Effort / Deps: chore / S / —. Flag: none (`type: chore`).

### Living CAP citations

- spec-pyforge-atlas ATLAS-CAP-62 (the real DAG's export, which supersedes the mirror), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:** remove every tracked reference that would name a missing path or task; keep `kedro-viz-publish.yml` unchanged.

**Never:** archive the mirror (history keeps it); edit the lab's dependency table; hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the mirror's 39 tracked files, four tasks, two workflow path filters, a `.dockerignore` comment, a cheatsheet entry and a Spec surface glob, none of them read by any build, test or publish
**When** they are deleted or corrected
**Then** `src/prototype/` holds no tracked file; `git grep` finds the mirror's path and task names only in archives, planning records, Dreams, the lab table's comment and the spec-surface baseline's history; `pixi lock --check` exits 0; atlas's package and live-tree suites, `detectors-ci` and a full-scope `pr-preflight` exit 0
**And** the cheatsheet change lands as a `retro(cfe):` commit that moves the skill's `CHANGELOG.md`
</intent-contract>

## Binding

- Capabilities: spec-pyforge-atlas ATLAS-CAP-62 (realized, no text change); no AD moves.
- Dream: `docs/dreams/pyforge-atlas.md`, the 2026-12-03 entry "The kedro-viz prototype mirror retires".
- Instruction: the operator's ruling of 2026-12-03 ("the stale kedro-viz prototype mirror can be deleted ... its dead weight").
- Epic: Epic 57, minted with this story.
- Ledger key: `57-1-the-kedro-viz-prototype-mirror-is-deleted-with-every-reference-that-keeps-it-alive`.

## Verification

**Commands:**
- `pixi lock --check` -- expected: exit 0.
- `pixi run --frozen -e pyforge-atlas pyforge-atlas-test` and `pyforge-atlas-live-test` -- expected: exit 0.
- `pixi run --frozen -e pyforge-guild detectors-ci` -- expected: exit 0.

## Spec Change Log

- 2026-12-03: minted and built from the station Dream's entry of the same date on the operator's ruling.

## Criteria from v6 epics.md (Story 57.1)

As an operator who wants atlas's DAG shown only from the DAG itself,
I want the stale prototype mirror, its tasks and the references to it removed,
So that the tree carries no second, drifting copy of the atlas pipelines.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-atlas ATLAS-CAP-62 (the real DAG's export, which supersedes the mirror; realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/prototype/packages/pyforge-atlas-kedro-viz/` (deleted), `pixi.toml` (the four `*-proto` tasks), `.github/workflows/pyforge-station-tests.yml`, `.dockerignore`, `.claude/skills/conda-forge-expert/quickref/commands-cheatsheet.md`, `docs/how-to/pixi-tasks.md` and `docs/reference/github-workflows.md` (regenerated), the `spec-pyforge-atlas` surface
**Spec:** `planning-artifacts/specs/spec-57-1-the-kedro-viz-prototype-mirror-is-deleted-with-every-reference-that-keeps-it-alive.md`
**Given** the mirror's 39 tracked files, its four hand-run pixi tasks, two workflow path filters, a `.dockerignore` comment, a CFE cheatsheet entry and the Spec's surface glob, while no build, test or publish reads it
**When** the directory and its tasks are deleted and each reference is removed or corrected
**Then** `src/prototype/` holds no tracked file; no task, workflow or tracked configuration names the mirror; `kedro-viz-publish.yml` is unchanged; atlas's package and live-tree suites, `detectors-ci` and a full-scope `pr-preflight` exit 0
**And** the CFE cheatsheet change lands as a `retro(cfe):` commit that moves the skill's `CHANGELOG.md`
**Status:** done
