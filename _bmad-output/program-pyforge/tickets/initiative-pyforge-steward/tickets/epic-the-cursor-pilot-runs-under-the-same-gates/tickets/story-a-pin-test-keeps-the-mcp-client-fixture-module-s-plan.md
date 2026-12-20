---
title: '156.3: a pin test keeps the mcp_client fixture module-scoped'
type: bugfix
ticket: 3
created: '2026-11-29'
status: done
story: 156-3-a-pin-test-keeps-the-mcp-client-fixture-module-scoped
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/platform/tests/test_mcp_host_sidecar.py'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-156-3-a-pin-test-keeps-the-mcp-client-fixture-module-scoped.md'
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

**Problem:** "Do not change a setup that a row says hangs" cannot be enforced in general; the mechanical form is a pin test per hang row (gap analysis section 3, item 5, and section 2: the hang had an upstream data error in the triage's fix line).

**Approach:** Read the fixture's scope through pytest's own fixture definition (`mcp_client._pytestfixturefunction.scope`, or the `FixtureFunctionDefinition` attribute the installed pytest exposes) and assert `module`. Show it fails with the scope flipped to `function` (recorded exit code), then restore. Append the row's dated line by hand (the ledger is tracked planning, not a generated file).

Ledger key: `156-3-a-pin-test-keeps-the-mcp-client-fixture-module-scoped`. Type / Effort / Deps: fix / S / —. Flag: none (`type: fix`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-69, realized with no text change; no AD moves. The file's surface owner is spec-pyforge-unifying-strategy (`src/platform/**`).

## Boundaries & Constraints

**Always:**
- Leave the fixture's scope as it is.
- Run Platform CI's local twin: `pixi run -e pyforge-guild platform-ci-local -- --test`.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never close `DW-steward-87-5-2`: the hang itself is not fixed by a pin.
- Never import `pyforge.*` under `src/platform/`.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `DW-steward-87-5-2` is open, the triage's fix line recommended function scope, Cursor made that change (`496601f322`), it hung at teardown, and the audit's `f6e92c548e` restored module scope (`src/platform/tests/test_mcp_host_sidecar.py:64`)
**When** a test in the same module asserts that the `mcp_client` fixture is module-scoped, citing `DW-steward-87-5-2` in its docstring
**Then** the test fails when the scope is changed to `function` and passes on the module scope
**And** the row stays `open` and gains a dated line naming the pin test; Platform CI's local twin passes

- **AC1 — The pin test passes on module scope.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild platform-ci-local -- --test
  ```

- **AC2 — The row names the pin.** Expected: exit 0.

  ```bash
  python3 -c "import re,sys; t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md').read(); b=t.split('### DW-steward-87-5-2',1)[1].split('\n### ',1)[0]; sys.exit(0 if 'pin test' in b and re.search(r'status: open', b) else 1)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-69 (the host proxies; realized, no text change); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 156, minted with this story.
- Ledger key: `156-3-a-pin-test-keeps-the-mcp-client-fixture-module-scoped`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). The pin test `test_mcp_client_fixture_stays_module_scoped` sits in `src/platform/tests/test_mcp_host_sidecar.py` beside the fixture and cites `DW-steward-87-5-2`. It reads the scope pytest registered: `_fixture_function_marker` (pytest 8.4 and later) or `_pytestfixturefunction` (earlier). Red first, with the fixture's scope flipped to `function`: the test exit 1. Restored to `module`: the whole module exit 0 (15 passed). AC1 `platform-ci-local -- --test` exit 0 (ruff, format, mypy, the policy suite and the full suite: 1626 passed, 23 skipped). AC2 exit 0: the row stays `open` and gains a dated `note:` line naming the pin test. Status `in-review` until the independent code review (Step 4).
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.

## Criteria from v6 epics.md (Story 156.3)

As an agent fixing a deferred row that says a fixture hangs,
I want a test that fails if I change the fixture's scope the way the triage once recommended,
So that the 87-5-2 hang cannot be reintroduced from a row's own fix text.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-69 (the host proxies; realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `src/platform/tests/test_mcp_host_sidecar.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-156-3-a-pin-test-keeps-the-mcp-client-fixture-module-scoped.md`
**Given** `DW-steward-87-5-2` is open, the triage's fix line recommended function scope, Cursor made that change (`496601f322`), it hung at teardown, and the audit's `f6e92c548e` restored module scope (`src/platform/tests/test_mcp_host_sidecar.py:64`)
**When** a test in the same module asserts that the `mcp_client` fixture is module-scoped, citing `DW-steward-87-5-2` in its docstring
**Then** the test fails when the scope is changed to `function` and passes on the module scope
**And** the row stays `open` and gains a dated line naming the pin test; Platform CI's local twin passes
**Status:** done
