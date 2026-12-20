---
title: '155.1: the detectors workflow blocks on the citation and hunk-survival verdicts'
type: feature
ticket: 1
created: '2026-11-29'
status: done
story: 155-1-the-detectors-workflow-blocks-on-the-citation-and-hunk-survival-verdicts
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.github/workflows/detectors.yml'
  - 'src/shared/packages/pyforge-steward/tests/meta/'
  - 'tests/scripts/'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-155-1-the-detectors-workflow-blocks-on-the-citation-and-hunk-survival-verdicts.md'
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

**Problem:** Every gate that existed during the burn-down of PR #2460 was local and could be skipped (gap analysis section 2). CI's sweep posts warnings only (`.github/workflows/detectors.yml`, the `Run repo-scope detectors` step, `exit 0`). Ruling D1: the citation check and hunk survival, with its row-scope test, become blocking steps on all PRs, after the two ruled steps, each source re-run after the advisory sweep with its exit code standing, not gated on a ledger diff.

**Approach:** Add the two steps after the `Doctor's durability verdict on Marshal` step, each a single `run:` of the source through `${{ steps.py.outputs.cmd }}`, with a comment naming ruling D1 of 2026-11-29 and the source's exit domain. The job already fetches full history (`fetch-depth: 0`), which `hunk-survival` needs. Add a meta-test that reads the workflow and asserts both steps exist, run those exact commands, and come after the `ledger-regression` step. Prove each step by running its exact `run:` command, the interpreter substituted, in `tests/scripts/test_detectors_blocking_steps.py`: in a scratch git repository holding a bare post-cutoff closure (Story 77.1's fixture) the citation step exits 2 naming `resolution-line-uncited`, and against the range `29ed526669..870b8c6437` the hunk-survival step exits 2 naming the four rows; on this branch both exit 0 (no `act`).

Ledger key: `155-1-the-detectors-workflow-blocks-on-the-citation-and-hunk-survival-verdicts`. Type / Effort / Deps: feature / S / doctor 77.1, doctor 77.2 (same PR; hand order). Flag: `flag-exempt: detector-or-gate` (a CI job, a test task or a preflight report).

### Living CAP citations

- spec-pyforge-doctor:DOCTOR-CAP-29 and spec-pyforge-doctor:DOCTOR-CAP-102, each realized for the CI clause its success names; spec-pyforge-marshal:MARSHL-CAP-97 unchanged; no AD moves.

## Boundaries & Constraints

**Always:**
- Keep the sweep advisory and its `exit 0`.
- Let each new step's exit code stand: no `|| true`, no `continue-on-error`.
- Read every verdict from its exit code, never through a pipe.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never gate the steps on a path filter or a ledger diff.
- Never push to see what CI says; replay the step commands locally.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `.github/workflows/detectors.yml` runs the repo-scope sweep as advisory and blocks only on two ruled steps, the CFE rebuild guard (`:260`) and `ledger-regression` (`:281`), each re-running its source after the sweep and letting its exit code stand
**When** two steps in the same shape follow `:281`: `python -m pyforge.doctor.sources deferred-work` (Story 77.1's citation rule) and `python -m pyforge.doctor.sources hunk-survival` (Story 77.2), neither gated on a ledger diff
**Then** a replay of each step's command against a fixture with a bare post-cutoff closure, and against the range `29ed526669..870b8c6437`, exits non-zero, and each exits 0 on this branch
**And** the workflow's header comment names ruling D1 beside the two earlier rulings, and a meta-test pins both new steps after the `ledger-regression` step

- **AC1 — The steps are where the ruling puts them.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta -q -k detectors_blocking
  ```

- **AC2 — The citation step is green on this branch.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild python -m pyforge.doctor.sources deferred-work
  ```

- **AC3 — The hunk-survival step is green on this branch.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild python -m pyforge.doctor.sources hunk-survival
  ```

- **AC4 — The step reds the burn-down range.** Expected: exit 0: the source exits 2 with a JSON findings array naming DW-atlas-egm-2026-11-1, DW-FU-53-3, DW-2-9-1 and DW-marshal-87-14 (an argparse refusal of an unknown source also exits 2 but prints no JSON, and fails this check).

  ```bash
  pixi run -e pyforge-guild python -c "import json,subprocess,sys; p=subprocess.run([sys.executable,'-m','pyforge.doctor.sources','hunk-survival','--base','29ed526669','--head','870b8c6437','--json'],capture_output=True,text=True); ids=('DW-atlas-egm-2026-11-1','DW-FU-53-3','DW-2-9-1','DW-marshal-87-14'); ok=p.returncode==2 and isinstance(json.loads(p.stdout or 'null'),list) and all(i in p.stdout for i in ids); sys.exit(0 if ok else 1)"
  ```

- **AC5 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC6 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

- **AC7 — Each step's exact command reds its fixture.** Expected: exit 0, and no `SKIPPED` line: the citation step exits 2 on a bare post-cutoff closure, naming `resolution-line-uncited`, and the hunk-survival step exits 2 on the burn-down range (the done-criterion "reds on a bare closure and on a reverted hunk").

  ```bash
  pixi run --frozen -e pyforge-doctor python -m pytest tests/scripts/test_detectors_blocking_steps.py -q -rs
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-doctor:DOCTOR-CAP-29 (amended 2026-11-29) and spec-pyforge-doctor:DOCTOR-CAP-102 (minted 2026-11-29), each realized for its CI clause; spec-pyforge-marshal:MARSHL-CAP-97 unchanged (the sweep stays advisory); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 155, minted with this story.
- Ledger key: `155-1-the-detectors-workflow-blocks-on-the-citation-and-hunk-survival-verdicts`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): AC7 added (the citation step's own command reds a bare closure, which no AC showed); AC4 asserts the JSON findings, since an argparse refusal also exits 2.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). The two blocking steps follow the `ledger-regression` step, each one `run:` of its source through the job's interpreter, with no `if:`, `continue-on-error` or `|| true`; the header counts three scoped exceptions and names ruling D1.
  - Red first, against the workflow before the steps (the change set aside and restored): AC1 exit 1 (4 failed) and AC7 exit 1 (4 failed). Green: AC1 exit 0 (4 passed), AC2 exit 0, AC3 exit 0, AC4 exit 0, AC7 exit 0 (4 passed, no `SKIPPED`).
  - AC7 runs each step's own `run:` line, read from the workflow, with this interpreter substituted. The citation step runs over a scratch tree whose ledger holds a bare resolution line dated on the cutoff. The hunk-survival step runs in a `--shared --no-checkout` clone of this repository whose `origin/main` is `29ed526669` and whose detached `HEAD` is `870b8c6437`. The file is listed in `tests/scripts/scripts-lib-test.txt`, so CI's `scripts-lib-test` runs it in `pyforge-guild`; it skips in the stdlib-only `pyforge-ci`.
  - The oracle map gains a row for the two tests under `spec-pyforge-doctor:DOCTOR-CAP-29, DOCTOR-CAP-102`. It also gains a `none` row for steward STEWRD-CAP-186, which the chain minted and Story 156.1 realizes.
  - AC5 `pyforge-steward-test` exit 0. AC6 `pyforge-steward-live-test` exit 1, with two failures that belong to later stories of this PR, both from the planning chain:
    - `test_capability_ledger_live.py` reads doctor `spec-pyforge-doctor:DOCTOR-CAP-102`, steward STEWRD-CAP-186 and marshal `spec-pyforge-marshal:MARSHL-CAP-306` as never built until their stories' ledger keys read `done`. The keys are promoted when the PR's stories close.
    - `test_public_contract.py`: steward STEWRD-CAP-186's rendered text names `steward preflight prove-row`, which Story 156.1 adds.

    Both are re-run green before the PR.
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.
- 2026-11-30: `detectors-ci`'s cap-citation reds this file's bare cross-project citations in the change log above; they now read `spec-pyforge-doctor:DOCTOR-CAP-102` and `spec-pyforge-marshal:MARSHL-CAP-306`.

## Criteria from v6 epics.md (Story 155.1)

As an operator who ruled that the new gates block on all PRs,
I want the detectors workflow to red a pull request on a bare closure or a reverted hunk,
So that no harness, machine or skipped push can land one.

**Type:** feature • **Effort:** S • **Deps:** doctor 77.1, doctor 77.2 (same PR; hand order) • **FR/AD:** spec-pyforge-doctor:DOCTOR-CAP-29 (amended 2026-11-29) and spec-pyforge-doctor:DOCTOR-CAP-102 (minted 2026-11-29), each realized for its CI clause; spec-pyforge-marshal:MARSHL-CAP-97 unchanged (the sweep stays advisory); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a CI job, a test task or a preflight report)
**Surface:** `.github/workflows/detectors.yml`, `src/shared/packages/pyforge-steward/tests/meta/`, `tests/scripts/`
**Spec:** `planning-artifacts/specs/spec-155-1-the-detectors-workflow-blocks-on-the-citation-and-hunk-survival-verdicts.md`
**Given** `.github/workflows/detectors.yml` runs the repo-scope sweep as advisory and blocks only on two ruled steps, the CFE rebuild guard (`:260`) and `ledger-regression` (`:281`), each re-running its source after the sweep and letting its exit code stand
**When** two steps in the same shape follow `:281`: `python -m pyforge.doctor.sources deferred-work` (Story 77.1's citation rule) and `python -m pyforge.doctor.sources hunk-survival` (Story 77.2), neither gated on a ledger diff
**Then** a replay of each step's command against a fixture with a bare post-cutoff closure, and against the range `29ed526669..870b8c6437`, exits non-zero, and each exits 0 on this branch
**And** the workflow's header comment names ruling D1 beside the two earlier rulings, and a meta-test pins both new steps after the `ledger-regression` step
**Status:** done
