---
title: '155.4: a durable how-to says how a deferral burn-down runs'
type: chore
ticket: 4
created: '2026-11-29'
status: done
story: 155-4-a-durable-how-to-says-how-a-deferral-burn-down-runs
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - 'docs/map.yaml'
  - 'docs/MAP.md'
  - 'docs/how-to/README.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-155-4-a-durable-how-to-says-how-a-deferral-burn-down-runs.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The run rules of the burn-down lived in `CURSOR-RUNBOOK.md` (Tier 3, gap analysis section 3, item 4) and in prose the Cursor run lost to compaction (section 2). Ruling D14 adopts the run shape and says it is written into the new how-to.

**Approach:** Write the page in the how-to quadrant, in the style of `docs/how-to/bootstrap-a-machine-with-steward.md`: frontmatter `sources:` (doctor's `chain.py`, `hunk_survival.py`, steward's `preflight.py`, `docs/governance/machine-readiness.yaml`, `AGENTS.md`) and `verified: <date>`; numbered steps; the commands exactly as they run. Register it in `docs/map.yaml` (quadrant how-to, owner steward, kind authored) and re-render `docs/MAP.md` with `docs-map-render`. Name `prove-row` as the command for the revert-test once Story 156.1 lands, and the by-hand form until then.

Ledger key: `155-4-a-durable-how-to-says-how-a-deferral-burn-down-runs`. Type / Effort / Deps: docs / S / doctor 77.1 (the citation rule it teaches). Flag: none (`spec-feature-flag-governance` Q1: documentation).

### Living CAP citations

- spec-pyforge-doctor:DOCTOR-CAP-84, realized with no text change (the page is authored and verified); no AD moves.

## Boundaries & Constraints

**Always:**
- Commands exactly as they run, each with the exit code that means pass.
- Point to `AGENTS.md` for a rule it states; do not copy it.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never move the dated Tier-3 specifics into the page.
- Never document a skip as a normal step; state the no-skip push rule as a rule, not by omission.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the only burn-down runbook (`CURSOR-RUNBOOK.md`) is Tier 3, gitignored and on one machine, and no `docs/how-to` page covers a burn-down
**When** `docs/how-to/run-a-deferral-burn-down.md` states ruling D14's run shape (one station per session, with a hard stop after that station's two suites; both suites before each commit; one writer per worktree, no parallel writer subagents; no batch closures across stations; no push with `PYFORGE_PREFLIGHT_SKIP=1` on the PR branch), that closures cite evidence (Story 77.1's rule), that each `fixed:` row proves its test fails without its hunk (by hand until `steward preflight prove-row`, Story 156.1), that the reviewer is a fresh session or another harness fed the triage list, that `TMPDIR` is on disk before any push, that the last mile is `ruff-format-fix` then `lint-types`, and the merge bar, and links `docs/how-to/bootstrap-a-machine-with-steward.md`
**Then** the page has its `docs/map.yaml` row with `sources:` and `verified:`, and `docs-currency-check` exits 0
**And** no rule in the page contradicts `AGENTS.md`; the dated specifics of the 2026-11-29 run stay in Tier 3

- **AC1 — The page is current.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild docs-currency-check
  ```

- **AC2 — The map renders.** Expected: exit 0, and `git diff --exit-code docs/MAP.md` exit 0 after commit.

  ```bash
  pixi run -e pyforge-guild docs-map-render
  ```

- **AC3 — The page names every rule of D14 and of section 6.** Expected: prints `[]`, exit 0; each missing rule is printed by name (a line count could pass on seven lines that all say TMPDIR).

  ```bash
  python3 -c "import sys; t=open('docs/how-to/run-a-deferral-burn-down.md').read(); need=('one station per session','hard stop','both suites','one writer','batch closure','PYFORGE_PREFLIGHT_SKIP=1','fresh session','triage list','resolution:','prove-row','TMPDIR','ruff-format-fix','lint-types','merge bar','bootstrap-a-machine-with-steward.md'); miss=[n for n in need if n not in t]; print(miss); sys.exit(1 if miss else 0)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-doctor:DOCTOR-CAP-84 (documentation currency, realized); it teaches spec-pyforge-doctor:DOCTOR-CAP-29 and DOCTOR-CAP-102 and spec-pyforge-steward STEWRD-CAP-186; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 155, minted with this story.
- Ledger key: `155-4-a-durable-how-to-says-how-a-deferral-burn-down-runs`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): the page also states D14's hard stop after each station's two suites and its no-skip push rule; AC3 checks each rule by name instead of counting matching lines.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). Red first: AC3 exit 1 (the page did not exist). Green: AC3 exit 0 (`[]`, every rule named), AC2 `docs-map-render` exit 0, AC1 `docs-currency-check` exit 0. Status `in-review` until the independent code review (Step 4).
  - The page:
    - states D14's run shape, each rule in lowercase prose as AC3 reads it;
    - gives the verdict table of Story 77.1's citation rule;
    - names `steward preflight prove-row` with the by-hand form for a branch without it;
    - names `hunk-survival-check` with its re-cite-or-reopen remedy, and the rule that a test-only row is committed with tests only (Story 77.2's scope check);
    - gives the last mile and the merge bar, the latter by pointing to `AGENTS.md` § *Running and verifying* rather than copying it;
    - links the bootstrap how-to.

    The dated specifics of the 2026-11-29 run stay in Tier 3.
  - AC1 needed more than the new page: the branch's earlier commits had made 21 pages stale. A source they cite moved after their `verified:` date: `pixi.toml`'s new task, `scripts/detectors.py`, doctor's `chain.py`, `sources/__init__.py` and `contract.md`, and steward's `cli.py` help. Each page was read against what moved and re-verified 2026-11-30.
  - Two of those pages gain a sentence: `docs/tutorials/onboard-a-machine.md` (its dated 2026-11-25 capture predates the two new readiness rows) and `docs/how-to/run-and-understand-detectors.md` (the four blocking Detectors steps).
  - `docs/reference/roadmap.md` is regenerated (`docs-roadmap`). Later commits that move those sources again are re-checked before the PR.
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.

## Criteria from v6 epics.md (Story 155.4)

As an agent on any harness asked to burn down deferred rows,
I want one tracked page that says how the run is shaped and what each closure must prove,
So that the rules of the run live in the repository, not in one machine's Tier-3 runbook.

**Type:** docs • **Effort:** S • **Deps:** doctor 77.1 (the citation rule it teaches) • **FR/AD:** spec-pyforge-doctor:DOCTOR-CAP-84 (documentation currency, realized); it teaches spec-pyforge-doctor:DOCTOR-CAP-29 and DOCTOR-CAP-102 and spec-pyforge-steward STEWRD-CAP-186; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `docs/how-to/run-a-deferral-burn-down.md`, `docs/map.yaml`, `docs/MAP.md`, `docs/how-to/README.md`
**Spec:** `planning-artifacts/specs/spec-155-4-a-durable-how-to-says-how-a-deferral-burn-down-runs.md`
**Given** the only burn-down runbook (`CURSOR-RUNBOOK.md`) is Tier 3, gitignored and on one machine, and no `docs/how-to` page covers a burn-down
**When** `docs/how-to/run-a-deferral-burn-down.md` states ruling D14's run shape (one station per session, with a hard stop after that station's two suites; both suites before each commit; one writer per worktree, no parallel writer subagents; no batch closures across stations; no push with `PYFORGE_PREFLIGHT_SKIP=1` on the PR branch), that closures cite evidence (Story 77.1's rule), that each `fixed:` row proves its test fails without its hunk (by hand until `steward preflight prove-row`, Story 156.1), that the reviewer is a fresh session or another harness fed the triage list, that `TMPDIR` is on disk before any push, that the last mile is `ruff-format-fix` then `lint-types`, and the merge bar, and links `docs/how-to/bootstrap-a-machine-with-steward.md`
**Then** the page has its `docs/map.yaml` row with `sources:` and `verified:`, and `docs-currency-check` exits 0
**And** no rule in the page contradicts `AGENTS.md`; the dated specifics of the 2026-11-29 run stay in Tier 3
**Status:** done
