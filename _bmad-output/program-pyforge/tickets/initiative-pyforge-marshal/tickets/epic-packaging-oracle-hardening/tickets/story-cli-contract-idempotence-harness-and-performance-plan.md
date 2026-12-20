---
title: CLI contract, idempotence harness, and performance gates
type: chore
ticket: 5
created: '2026-08-23'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: []
warnings: []
baseline_revision: 7e8631433f
---

<intent-contract>

## Intent

**Problem:** Genesis seed verbs lack a locked CLI contract (flags, JSON schema, exit codes), idempotence proof, and runtime gates — unattended use is unpredictable (FR-123/124/126, NFR-P1–P3, AD-51/60).

**Approach:** Integration/contract suite under `tests/integration/` plus CLI assertions: `--json`/`--quiet` on all verbs; mutating verbs `--dry-run` (adopt/update default dry-run); exit-code taxonomy per S-7.2; zero typer/rich imports; AD-60 idempotence harness (run → detect+plan → zero actions) for init/adopt/update; performance gates check <5s, adopt --dry-run <10s, init <5min on local-recipes-sized fixture.

## Acceptance Criteria

- All verbs accept `--json` and `--quiet`; `--json` schema-stable across verbs.
- Mutating verbs accept `--dry-run`; `adopt`/`update` default to dry-run.
- Exit codes match S-7.2 taxonomy case by case.
- Import test: zero `typer`/`rich` under `src/`.
- Idempotence harness covers `init`, `adopt`, `update`.
- Performance: `check` < 5 s; `adopt --dry-run` < 10 s; `init` < 5 min (fixture-sized).

## Boundaries & Constraints

**Never:** Reintroduce typer/rich (AD-51). No docs story (12.6).

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-marshal/tests/integration/` — contract + idempotence + perf
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/seed.py` — flags if gaps

## Verification

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`
- Integration/slow markers as established for perf gates

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `728fc697db` (2026-08-23, "Merge pull request #653 from rxm7706/marshal/12-5-cli-contract-gates"); also `c208eb830a` (2026-08-23, "Merge pull request #652 from rxm7706/marshal/12-5-cli-contract-gates"). Ledger row `12-5-cli-contract-idempotence-harness-and-performance-gates: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/referenced_deps.py`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 12.5)

As a machine and as a human,
I want consistent flags, stable JSON, correct exit codes, and bounded runtimes,
So that Genesis is usable unattended and predictable interactively.

**Type:** test • **Effort:** M • **Deps:** S-10.7, S-11.6 • **FR/AD:** FR-123, FR-124, FR-126, NFR-P1,
NFR-P2, NFR-P3, NFR-12, AD-51, AD-60, SC-03, SC-09
**Surface:** `tests/integration/`, `cli/seed.py` — all under `src/shared/packages/pyforge-marshal/` (`src/pyforge/marshal/` prefix for modules)

**Acceptance Criteria:**

**Given** every verb
**When** the contract suite runs
**Then** all verbs accept `--json` and `--quiet`, and `--json` output is schema-stable across
verbs (FR-123, NFR-12)
**And** all mutating verbs accept `--dry-run` explicitly, and `adopt` / `update` default to it
(FR-124)
**And** exit codes match S-7.2's taxonomy for every failure mode, asserted case by case (FR-126)
**And** the CLI stays argparse-only per the amended AD-51 (2026-08-08): an import test asserts **zero** `typer`/`rich` imports anywhere under `src/` — the superseded typer+rich rule is never reintroduced
**And** the **idempotence harness** applies AD-60's universal shape to every verb: run, then
detect+plan, assert zero actions — covering `init`, `adopt` (SC-03), and `update`
**And** performance gates: `check` < 5 s (NFR-P1) and `adopt --dry-run` < 10 s (NFR-P2) on a
`local-recipes`-sized fixture; `init` end-to-end < 5 min (NFR-P3, SC-09)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-145` (FR-123), `MARSHL-REQ-146` (FR-124) and `MARSHL-REQ-148` (FR-126). Restored: `MARSHL-REQ-145` from `archive-v6/epics.md` line 2856 (Story 12.5's `**FR/AD:**` line: `FR-123`); `MARSHL-REQ-146` from `archive-v6/epics.md` line 2856 (Story 12.5's `**FR/AD:**` line: `FR-124`); `MARSHL-REQ-148` from `archive-v6/epics.md` line 2856 (Story 12.5's `**FR/AD:**` line: `FR-126`).
