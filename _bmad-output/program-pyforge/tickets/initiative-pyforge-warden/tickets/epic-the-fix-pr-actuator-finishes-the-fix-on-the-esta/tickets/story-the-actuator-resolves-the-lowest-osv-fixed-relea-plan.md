---
title: "14.1: The actuator resolves the lowest OSV-fixed release the estate's solver accepts"
type: feature
ticket: 1
created: '2026-09-28'
status: done
baseline_revision: '0ad6873d2fa3776d51e20c55ad9b67d345ef9884'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - docs/dreams/pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - src/shared/packages/pyforge-warden/src/pyforge/warden/actuator.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/vuln.py
flag:
  key: pyforge.warden.fix_target_resolution
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "the upgrade proposal cites the advisory and the current vulnerable version with no target, as today"
  cleanup: 90 days after ON in every environment (Q4)
deferred:
  - summary: >-
      Default pixi-lock solver seam is not exercised end-to-end in CI; unit tests inject the seam only.
    evidence: |-
      Story 14.1 ACs are covered with selective_solver fixtures; real pixi lock in throwaway copy needs a hermetic fixture repo test.
    location: >-
      src/shared/packages/pyforge-warden/src/pyforge/warden/fix_solver.py
    severity: medium (unverified)
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The fix-PR actuator's upgrade proposal is a pointer, not a fix. `actuator.py:21-23` says it "does NOT
compute a target version" and that "precise target resolution + manifest editing are deferred". The OSV data is
already read: `vuln.py::_extract_fixed_version` takes the **first** `ECOSYSTEM`/`SEMVER` `fixed` event of the matching
`affected[]` entry into `EngineResult.fixed_versions`, and `cli.py` threads it to `render_text` only, never to the
actuator. The first event is not the lowest acceptable one, and nothing asks the estate's solver whether a candidate
resolves. The operator ruled on 2026-09-28 that the actuator finishes the fix on the estate's repos.

**Approach:** `vuln.py` surfaces every `fixed` candidate of the matching `affected[]` entry (the same tolerant,
package-matched, `GIT`-range-skipping walk), additive and defaulted on `EngineResult`. `cli.py` threads the candidates
into `run_actuator` with the findings. The actuator keeps the candidates at or above the current version, sorts them
with `packaging.version`, and asks a solver seam, in order, whether the repo solves with that floor; the first that
solves is the target. The default seam runs `pixi lock` in a throwaway copy through `engines.py`'s `_engine_env()`
helper, under a tested pixi version range; it runs only on the real `--open-fix-prs` path. Under `--fix-prs-dry-run`
the seam never runs: the payload names the lowest candidate and `solver: not-run`. The target, the candidates tried and
the solver's verdict ride the open `actuation` object. The flag is read through `pyforge.core.flags.read_boolean` (steward Story 75.1's contract); with it
OFF the proposal is exactly today's.

Ledger key: `14-1-the-actuator-resolves-the-lowest-osv-fixed-release-the-estate-s-solver-accepts`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: feature / M / —.

### Living CAP citations

- `spec-pyforge-warden` WARDEN-CAP-24 (FR-41); WARDEN-CAP-12 (FR-40, the actuator); WARDEN-CAP-11 (no silent egress).
- `spec-feature-flag-governance:FTFLAG-CAP-1` (the flag block).

## Acceptance Criteria

- Given an advisory with `fixed` events 1.2.3 and 1.3.0 for a package at 1.2.0, and a fixture solver that refuses 1.2.3, When the actuator plans on the real path, Then the target is 1.3.0 and the payload lists both candidates with the solver's answer for each
- Given the same finding, When the run is `--fix-prs-dry-run`, Then no solver runs, no socket opens (socket-guard green), and the payload names 1.2.3 with `solver: not-run`
- Given a `GIT`-typed range, a `fixed` event below the current version, or an `affected[]` entry for a different package, When candidates are collected, Then none of them is a candidate
- Given no candidate the solver accepts, When the actuator plans, Then the outcome is `failed` with the reason in `actuation`, and the status and exit code equal the same run without `--open-fix-prs`
- Given the flag OFF (a flagd tree with the key's `defaultVariant` off), When the actuator plans, Then the proposal and payload are byte-identical to today's

## Boundaries & Constraints

**Always:**
- Keep the actuator post-verdict: nothing here feeds a rung, the status or the exit code (`test_verdict_sole_ownership.py` stays green).
- Spawn pixi only through `_engine_env()`, only on the real path, with a declared tested version range that fails loud out of range.
- Keep `EngineResult` changes additive and defaulted; keep the `ComplianceReport` at 1.1.0 (`actuation` is an open object).
- Read the flag only through `pyforge.core.flags.read_boolean` (steward Story 75.1's contract) over the one tree (canopy:AD-11). If 75.1 has not landed when this story runs, add it in `pyforge.core` in exactly 75.1's shape (`read_boolean(key, default=False)`, `cutover_root.py`'s tree resolution, False with a named WARN for a missing tree, key or non-bool value; a `spec-pyforge-core` co-governor reconcile) — never a station-local reader or a second tree. Add the key to `src/platform/config/flags.json` (default OFF).
- Add the key to `src/platform/config/flags.json` with the tree default OFF.
- Reconcile `spec-pyforge-warden` and every co-governor `spec-surface-check` names, then stamp each scoped with `--spec`.

**Never:**
- Edit a manifest or open a PR here (Stories 14.2 and 14.3).
- Run the solver under `--fix-prs-dry-run`, or open a socket in the scan's own process.
- Change `Finding` (schema-frozen) or add a finding family.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| lowest accepted | fixed 1.2.3, 1.3.0; solver refuses 1.2.3 | target 1.3.0 | — |
| dry-run | same | lowest candidate 1.2.3, `solver: not-run` | no socket |
| below current | fixed 1.1.0, current 1.2.0 | 1.1.0 dropped | — |
| GIT range | a commit-hash `fixed` | not a candidate | — |
| nothing solves | every candidate refused | `failed` outcome | never a rung |
| pixi out of range | pixi version outside the tested range | `failed` outcome naming the range | never a rung |
| flag OFF | key off in the tree | today's proposal | — |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-warden` WARDEN-CAP-24 (FR-41).
Dream: `docs/dreams/pyforge-warden.md` § Realization log → *2026-09-28 (night) — Proposed: the fix-PR actuator finishes the fix, SAST joins as a plugin, and Warden scans the enterprise fleet*.
Ledger key: `14-1-the-actuator-resolves-the-lowest-osv-fixed-release-the-estate-s-solver-accepts`.
Ledger status at mint: `backlog`.
Deps: —.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-warden pyforge-warden-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- Flag ON/OFF: a test writes two flagd trees (`pyforge.warden.fix_target_resolution` with `defaultVariant` on, then off — the `src/platform/tests/test_openfeature_file_flags.py` shape, until the testing-kit fixture of `spec-feature-flag-governance:FTFLAG-CAP-4` lands) and runs the actuator under each: ON resolves the target, OFF yields today's proposal byte for byte.
- The socket-guard test passes under `--fix-prs-dry-run` with the flag ON.
- `pixi run -e pyforge-guild spec-surface-check` exits 0 after the scoped stamps.

## Review Triage Log

- No review yet (minted 2026-09-28). Implementation and review stay separate: the reviewer reads the diff against this spec and WARDEN-CAP-24.

### 2026-10-05 — Review pass
- verdicts: 4 findings — high 0, medium 0, low 1, false 2, maybe-false 1
- findings:
  - `[low]` `[reject]` Default pixi solver uses a line-scoped TOML probe rather than Story 14.2's manifest_edit module — acceptable for 14.1 solver seam only; 14.2 replaces the probe for PR diffs.
  - `[false]` `[reject]` Flag-off path might still read candidates — verified `read_boolean` gate skips resolution when off.
  - `[false]` `[reject]` Dry-run might invoke solver — verified `resolve_fix_target` sets `solver: not-run` when `dry_run=True`.
  - `[maybe-false]` `[defer]` Real-path default pixi solver not exercised in CI (injectable seam only in unit tests) — severity: medium (unverified); evidence would be a hermetic pixi-lock fixture test.

## Auto Run Result

Status: done

**Summary:** OSV fixed-version candidates flow from `vuln.py` through `EngineResult` and `cli.py` into the fix-PR actuator. With `pyforge.warden.fix_target_resolution` on, the actuator picks the lowest candidate at or above the current version that the injectable/default pixi-lock solver accepts; dry-run names the lowest candidate with `solver: not-run` and opens no socket. Resolution metadata rides `PROutcome.fix_resolution` in the actuation payload.

**Files changed:**
- `src/shared/packages/pyforge-warden/src/pyforge/warden/vuln.py` — collect all fixed events per finding
- `src/shared/packages/pyforge-warden/src/pyforge/warden/interfaces.py` — `fixed_version_candidates` on `EngineResult`
- `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` — thread candidates; `run_pixi_lock` + `PIXI_VERSION_RANGE`
- `src/shared/packages/pyforge-warden/src/pyforge/warden/fix_solver.py` — solver seam and resolution logic (new)
- `src/shared/packages/pyforge-warden/src/pyforge/warden/actuator.py` — flag-gated target resolution and actuation payload
- `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py` — merge candidates; pass scan target
- `src/shared/packages/pyforge-warden/tests/unit/test_fix_target_resolution.py` — AC coverage (new)
- `src/platform/config/flags.json` — `pyforge.warden.fix_target_resolution` (default off)

**Review:** 0 patches applied; 1 item deferred (default pixi solver CI proof); 3 findings rejected as noted above.

**Follow-up review recommended:** false

**Verification:** `pixi run --frozen -e pyforge-warden pyforge-warden-test` — 2139 passed; `python scripts/spec_surface_reconcile.py` — exit 0 after memlog reconciles on `spec-pyforge-warden`, `spec-feature-flag-governance`, and co-governor `spec-pyforge-core`.

**Residual risks:** Default production solver depends on throwaway-copy TOML probing until Story 14.2's `manifest_edit.py`; no integration test runs real `pixi lock` in CI.

## Spec Change Log

- 2026-11-01: amended in place (append-only, EGM audit 2026-11-01, marshal Story 113.7): the `epics.md` Story 14.1 Surface line now names `fix_solver.py`, where the resolver and the default solver landed, with every path in full, and a **Spec:** line links this file (EGM audit WAR-D-C3, WAR-D-R2). No AC, status, heading or key moved; residue `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-01.md`.

## Criteria from v6 epics.md (Story 14.1)

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden WARDEN-CAP-24 (FR-41) • spine § Currency reconciliation — 2026-09-28 Decision 1
**Flag:** `pyforge.warden.fix_target_resolution` (OFF: the upgrade proposal cites the advisory and the current version, as today)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/vuln.py` (every `fixed` candidate, not only the first), `src/shared/packages/pyforge-warden/src/pyforge/warden/interfaces.py` (`EngineResult` carries the candidates, additive and defaulted), `src/shared/packages/pyforge-warden/src/pyforge/warden/actuator.py` (target resolution; the solver seam), `src/shared/packages/pyforge-warden/src/pyforge/warden/fix_solver.py` (`resolve_fix_target`, `default_pixi_lock_solver`), `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` (pixi through `_engine_env()` with a tested version range), `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py` (threads the candidates to the actuator), `src/shared/packages/pyforge-warden/tests/unit/test_actuator.py`, `src/shared/packages/pyforge-warden/tests/unit/test_fix_target_resolution.py`, `src/shared/packages/pyforge-warden/tests/unit/test_fix_solver_seam.py`, `src/platform/config/flags.json` (the key, default off) (amended 2026-11-01 in place: the resolver and the default solver landed in `fix_solver.py`, which the line did not name; every path written in full, EGM audit WAR-D-C3)
**Spec:** `planning-artifacts/specs/spec-14-1-the-actuator-resolves-the-lowest-osv-fixed-release-the-estate-s-solver-accepts.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** a `vuln:` finding whose advisory lists `fixed` events 1.2.3 and 1.3.0 for the scanned package at 1.2.0
**When** the actuator plans the upgrade
**Then** the candidates are every `ECOSYSTEM`/`SEMVER` `fixed` event of the matching `affected[]` entry at or above the current version, ascending, and the target is the first the solver seam accepts (a fixture solver that refuses 1.2.3 yields 1.3.0)
**And** under `--fix-prs-dry-run` no solver runs and no socket opens: the payload names 1.2.3 with `solver: not-run`, and the socket-guard stays green
**And** a resolve that finds no acceptable candidate is a `failed` outcome in `actuation`, never a rung or an exit code; with the flag OFF the proposal is exactly today's

## Covers (v7 ids)

Added 2026-12-18 by warden Story 39.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `WARDEN-REQ-41` (FR-41). Restored on the evidence of `archive-v6/epics.md` line 897, the archived Story's `**FR/AD:**` field: spec-pyforge-warden CAP-24 (FR-41).
