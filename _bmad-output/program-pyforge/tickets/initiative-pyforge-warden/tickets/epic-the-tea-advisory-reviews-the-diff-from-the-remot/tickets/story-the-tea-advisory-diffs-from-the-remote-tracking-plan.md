---
title: "13.1: The TEA advisory diffs from the remote-tracking ref"
type: bugfix
ticket: 1
created: '2026-09-27'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - docs/dreams/pyforge-warden.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `pyforge.warden.tea_advisory`'s default runner passes `--base origin/main` to TEA's `tea-test-review`, whose CLI diffs `<base>...HEAD` (`cli/lib/changed-tests.js`, `cli/lib/diff-evidence.js` in the installed package). Git resolves a short name to a local branch or tag of that name before `refs/remotes/<n>`, so a stray `origin/main` at HEAD empties the changed-test set and the advisory reviews nothing. Found by doctor Story 31.1's review (`DW-warden-tea-advisory-short-base-2026-09-27`).

**Approach:** `_DEFAULT_BASE_REF = "refs/remotes/origin/main"`, and the comment that mirrors steward's `tea-test-review` pixi task names the new base (steward Story 70.1 changes the task in the same change). A unit test captures the argv the default runner builds, with `subprocess.run` replaced, and asserts `--base refs/remotes/origin/main`. TEA's own default is upstream's; it is not changed here.

Ledger key: `13-1-the-tea-advisory-diffs-from-the-remote-tracking-ref`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: fix / S / —.

### Living CAP citations

- `spec-pyforge-warden` WARDEN-CAP-23; `pyforge-steward:STEWRD-CAP-158` (the pixi task's half).

## Acceptance Criteria

- Given the default runner When it builds the `tea-test-review` command line Then it passes `--base refs/remotes/origin/main`
- Given TEA absent, erroring, or the roster lacking `tea` When the advisory runs Then its fail-open and fail-closed behaviour is unchanged
- Given any run When the advisory reports Then it is a note, never a finding, a rung or the exit code

## Boundaries & Constraints

**Always:** advisory only.

**Never:** change TEA's upstream default; run a real agent-backed review in the suite.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| default runner | any target | argv carries `--base refs/remotes/origin/main` | — |
| binary absent | roster has `tea` | fail-open, no note | unchanged |
| roster lacks `tea` | — | `TeaRosterMissingError` | unchanged |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-warden` WARDEN-CAP-23.
Dream: `docs/dreams/pyforge-warden.md` § Realization log → *2026-09-27 (night) — Proposed: the TEA advisory reviews the diff from the remote-tracking ref*.
Deferred-work: closes `DW-warden-tea-advisory-short-base-2026-09-27` (with steward Story 70.1's task half).
Ledger key: `13-1-the-tea-advisory-diffs-from-the-remote-tracking-ref`.
Ledger status at mint: `backlog`.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-warden pyforge-warden-test` — expected: pass.

## Review Triage Log

- **Review 1 (2026-09-27, independent agent) — FAIL (on 70.1), then fixed:**
  - [fixed] nit: `_default_runner`'s docstring said it is never exercised in the suite -- the real binary never is;
    the new test calls the function with `subprocess.run` replaced. Verified: TEA 1.27.2 rejects only an empty
    base or one starting with `-`, so the full ref is accepted.
- **Review 2 (2026-09-27, same agent, delta) — PASS.**

## Spec Change Log

- 2026-11-01: amended in place (append-only, EGM audit 2026-11-01, marshal Story 113.7): the `epics.md` Story 13.1 Surface line now names `engines.py` (`_TEA_DEFAULT_BASE_REF`), where Story 11.3 moved the constant from `tea_advisory.py`, and a **Spec:** line links this file (EGM audit WAR-D-C3, WAR-D-R5, WAR-D-R2). No AC, status, heading or key moved; residue `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-01.md`.

## Criteria from v6 epics.md (Story 13.1)

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-warden WARDEN-CAP-23 • pyforge-steward:STEWRD-CAP-158 (the pixi task's half)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` (`_TEA_DEFAULT_BASE_REF`, in `run_tea_test_review_engine`'s argv), `src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py`. (amended 2026-11-01 in place: Story 11.3 moved the constant to `engines.py` as `_TEA_DEFAULT_BASE_REF` (`87cd4ecb5a` added it, `04d05c5d9f` removed it from `tea_advisory.py`); the line was minted naming `tea_advisory.py` (`_DEFAULT_BASE_REF`), EGM audit WAR-D-C3, WAR-D-R5)
**Spec:** `planning-artifacts/specs/spec-13-1-the-tea-advisory-diffs-from-the-remote-tracking-ref.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** the default runner about to shell out to `tea-test-review`
**When** it builds the command line
**Then** it passes `--base refs/remotes/origin/main`, so TEA's `<base>...HEAD` diff reads the remote past a local branch or tag named `origin/main`
**And** the fail-open (binary absent or erroring) and fail-closed (roster lacks `tea`) paths are unchanged, and `pixi run --frozen -e pyforge-warden pyforge-warden-test` is green

## Covers (v7 ids)

Added 2026-12-18 by warden Story 39.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `WARDEN-REQ-50` (FR-50). Restored: `WARDEN-REQ-50` by operator ruling 2026-12-18 (dq), 'Accept, CAP-10 to Epic 5 (Recommended)', on the proposal's evidence: the PRD's FR-50 (`prd-pyforge-warden-2026-07-14.md` line 1369) says it shipped by Epic 13 (Stories 13.1–13.2).
