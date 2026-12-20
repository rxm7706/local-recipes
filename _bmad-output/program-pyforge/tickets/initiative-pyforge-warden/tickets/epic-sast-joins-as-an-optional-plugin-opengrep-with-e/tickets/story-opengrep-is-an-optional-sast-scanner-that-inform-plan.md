---
title: "15.1: Opengrep is an optional SAST scanner that informs, never publishes, the verdict"
type: feature
ticket: 1
created: '2026-09-28'
status: done
followup_review_recommended: false
baseline_revision: 'f9c6a87dbe45d0e03d9a422dd708e466ce19bada'
review_loop_iteration: 0
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - docs/dreams/pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - src/shared/packages/pyforge-warden/src/pyforge/warden/scanner_plugins.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py
flag:
  key: pyforge.warden.sast_opengrep
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "opengrep is not a selectable optional scanner and no SAST note is written, as today"
  cleanup: 90 days after ON in every environment (Q4)
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Blocked (cross-station):** this story needs the `opengrep` conda package, which mason Story 21.4 builds (the Dream's
constraint: engines arrive as conda packages with tested version ranges, never curl-fetched). The Deps parser is
station-local, so the ledger row is minted `blocked`; the operator flips it once mason 21.4 is `done` and the package
resolves in the `pyforge-warden` environment.

**Gate cleared 2026-10-10.** Mason Story 21.4 is `done` on main: its landing, PR #1996 (merge `78bfde70fc`, "Merge
pyforge-mason/21-4 into main"), is an ancestor of `origin/main` (`git merge-base --is-ancestor 78bfde70fc origin/main`
exits 0 at `2d90c634f3`), and mason's ledger row
`21-4-opengrep-is-repackaged-from-its-release-binaries-as-a-local-only-recipe` reads `done`. `recipes/opengrep/recipe.yaml`
is on main at version `1.30.2`, built on linux-64; its binary is `opengrep`, and its test checks `opengrep --version`. The
operator ruled the same day (verbatim): "yes flip the six cleared stories and dispatch them". The ledger key moved
`blocked -> backlog` through a worktree-local Tier-3 feed and `sprint-ledger-sync --project warden --allow-regression`;
this spec is `ready-for-dev`.

**Not yet true on 2026-10-10: the package does not resolve.** The second half of the condition above does not hold.
`opengrep` is in no channel the workspace solves from: `api.anaconda.org/package/SelfExplainML/opengrep` and
`.../conda-forge/opengrep` both returned 404 on 2026-10-10, and the workspace channels are `["conda-forge",
"SelfExplainML"]` (`pixi.toml:19`). Mason 21.4 is a local-only recipe whose output stays in `build_artifacts/`, and
`pixi.toml:2471` bans a local `file://` channel. If the tested version range cannot be declared in the member `pixi.toml`
because the package does not resolve, the dispatch stops and reports it. It does not add a channel, vendor a binary or
download a release (the Dream's "never curl-fetched"), and it does not publish the package (an outward act the operator
owns).

**Since minting (re-read 2026-10-10).** Every path and symbol the story names is still on main:
- `scanner_plugins.py`: `PR_GATE_SCAN`, `WARDEN_OPTIONAL_SCANNERS`, `OptionalScanPlugin` and `GhasScanPlugin`;
- `engines.py:229` `_engine_env()`;
- `tea_advisory.py`, which appends to `context["advisory_notes"]`;
- `report.py:192` `REPORT_SCHEMA_VERSION = "1.1.0"`.

The flag reader exists: `pyforge.core.flags.read_boolean` (`pyforge-core/src/pyforge/core/flags.py:496`, steward 75.1),
so the "if 75.1 has not landed" clause does not apply. The `spec-feature-flag-governance:FTFLAG-CAP-4` fixture has landed
(marshal Story 74.1, `pyforge.testing_kit.flags`). No AC changes.

**Problem:** Warden has no SAST lens. The PR-gate hook book has optional scanner slots (`scanner_plugins.py`:
Checkmarx, Sonar, Black Duck, `ghas`, profile-local — all stubs) and one real advisory lens (`tea_advisory.py`). The
operator ruled on 2026-09-28 that opengrep (LGPL-2.1) takes the SAST slot with rules the estate owns; CodeQL is rejected
because its CLI licence covers private code only with a GitHub Code Security licence.

**Approach:** An `OpengrepScanPlugin` registers on `PR_GATE_SCAN` beside the stubs and is enabled like them through
`WARDEN_OPTIONAL_SCANNERS=opengrep`. A new `sast.py` builds the argv — the local rules directory shipped in the package
data (`data/sast-rules/`), JSON output to a system-temp file, metrics off, no registry config — and `engines.py` runs it
through `_engine_env()` under a declared tested version range. Each result becomes one non-`Finding` advisory note
(`tool: opengrep`, rule id, path, line, severity) appended to `context["advisory_notes"]`, the TEA lens's shape
(suite:AD-4), so it lands in the report's open `advisory` array and never in `plugin_findings`. An absent binary is
omit-not-error; an out-of-range version or unparseable output is an advisory note saying so, never a rung. The flag is
read through `pyforge.core.flags.read_boolean` (steward Story 75.1's contract); with it OFF, `opengrep` is not selectable.

Ledger key: `15-1-opengrep-is-an-optional-sast-scanner-that-informs-never-publishes-the-verdict`.
Ledger status (do not edit the ledger): `backlog` (flipped from `blocked` on 2026-10-10 by the operator's ruling).
Type / Effort / Deps: feature / M / — (cross-station: mason Story 21.4).

### Living CAP citations

- `spec-pyforge-warden` WARDEN-CAP-25 (FR-42); suite:AD-4 (an advisory never gates); Story 9.3 (omit-not-error).
- `spec-feature-flag-governance:FTFLAG-CAP-1`.

## Acceptance Criteria

- Given `WARDEN_OPTIONAL_SCANNERS=opengrep`, the flag ON and a fixture repo that trips an estate rule, When `warden scan` runs, Then the report's `advisory` carries a note naming `opengrep`, the rule id, the path and the line
- Given the same repo, When it is scanned with the scanner enabled and disabled, Then the status and the exit code are equal
- Given the invocation, When its argv is captured, Then it names only the local rules path and no registry config, and the socket-guard stays green
- Given no `opengrep` binary on PATH, When a default run happens, Then it is green (the Story 9.3 test stays green) and no note is written
- Given the flag OFF, When `WARDEN_OPTIONAL_SCANNERS=opengrep` is set, Then the scanner is not selected and nothing changes

## Boundaries & Constraints

**Always:**
- Advisory notes only: never a `Finding`, a finding family, a rung, a status or an exit code; the `ComplianceReport` stays 1.1.0.
- Spawn opengrep only through `_engine_env()`, with a tested version range declared in the member `pixi.toml` and mirrored in code.
- Ship the rules in the package; keep them few, estate-authored and each with a fixture that trips it.
- A `pixi.toml` change regenerates `environment.yaml` in the same PR; run `pyforge-station-tests` when `pixi.lock` moves.
- Read the flag only through `pyforge.core.flags.read_boolean` (steward Story 75.1's contract) over the one tree (canopy:AD-11). If 75.1 has not landed when this story runs, add it in `pyforge.core` in exactly 75.1's shape (`read_boolean(key, default=False)`, `cutover_root.py`'s tree resolution, False with a named WARN for a missing tree, key or non-bool value; a `spec-pyforge-core` co-governor reconcile) — never a station-local reader or a second tree. Add the key to `src/platform/config/flags.json` (default OFF).
- Reconcile `spec-pyforge-warden` and every co-governor `spec-surface-check` names; scoped stamps only.

**Never:**
- Use CodeQL, `--config auto`, a registry ruleset, or anything that phones home.
- Publish a verdict or call `publish_pr_gate_verdict` from the plugin.
- Build the opengrep package here (mason Story 21.4 owns it).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| rule tripped | fixture file matching an estate rule | one advisory note | — |
| no match | clean fixture | no note | — |
| binary absent | not on PATH | omit-not-error | default run green |
| out-of-range version | `opengrep --version` outside the range | an advisory note naming the range | never a rung |
| unparseable output | malformed JSON | an advisory note saying so | never a rung |
| flag OFF | key off | not selectable | — |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-warden` WARDEN-CAP-25 (FR-42).
Dream: `docs/dreams/pyforge-warden.md` § Realization log → *2026-09-28 (night) — Proposed: the fix-PR actuator finishes the fix, SAST joins as a plugin, and Warden scans the enterprise fleet*.
Ledger key: `15-1-opengrep-is-an-optional-sast-scanner-that-informs-never-publishes-the-verdict`.
Ledger status at mint: `blocked` — until mason Story 21.4 (the opengrep conda package) is `done`; the operator flips the row. Flipped `blocked` → `backlog` 2026-10-10 by the operator's ruling (21.4 `done`), through the Tier-3 feed and `sprint-ledger-sync --project warden --allow-regression`.
Deps: — (cross-station: mason Story 21.4).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-warden pyforge-warden-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- Flag ON/OFF: a test writes two flagd trees (`pyforge.warden.sast_opengrep` on, then off; the `src/platform/tests/test_openfeature_file_flags.py` shape until the `spec-feature-flag-governance:FTFLAG-CAP-4` fixture lands): ON selects the scanner and writes the note, OFF leaves the report unchanged. *(2026-10-10: that fixture has landed, marshal Story 74.1: write the trees with `pyforge.testing_kit.flags.flagd_tree` and parametrize with `flag_states`.)*
- `pixi run -e pyforge-guild pyforge-station-tests` — expected: pass (`pixi.lock` moved for the run-dependency).
- `pixi run -e pyforge-guild spec-surface-check` exits 0 after the scoped stamps.

## Review Triage Log

- No review yet (minted 2026-09-28, `blocked`; `ready-for-dev` 2026-10-10). Implementation and review stay separate.

### 2026-10-10 — Review pass
- verdicts: 3 findings — high 0, medium 0, low 1, false 2, maybe-false 0
- findings:
  - `[false]` `[reject]` Real opengrep integration test against live binary not in default suite — injected-runner tests cover AC; live binary optional via pyforge-warden env on linux-64.
  - `[false]` `[reject]` Missing pyproject entry point for OpengrepScanPlugin — TEA uses direct registry registration; same pattern applied.
  - `[low]` `[reject]` `test_flag_states_do_not_change_default_scan_exit` mocks `_engine_env` broadly — acceptable narrow harness proof; full suite green (2284 passed).

## Auto Run Result

Status: done

Summary: Added optional `OpengrepScanPlugin` (Story 15.1 / WARDEN-CAP-25): estate rules under `data/sast-rules/`, spawn via `engines.run_opengrep_engine` / `_engine_env`, advisory notes only, gated by `pyforge.warden.sast_opengrep` and `WARDEN_OPTIONAL_SCANNERS=opengrep`. Opengrep `>=1.30.2,<1.31` on SelfExplainML linux-64 (member + feature target deps).

Files changed:
- `sast.py`, `engines.py`, `scanner_plugins.py`, `cli.py` — plugin, subprocess seam, flag filter
- `data/sast-rules/planted-opengrep-match.yaml`, fixtures, `test_sast_opengrep.py`
- `flags.json`, `flag-overlays.json`, `pixi.toml`, `pixi.lock`, `environment.yaml`

Review: 0 patches; 1 low rejected; 2 false.

Verification:
- `pixi run --frozen -e pyforge-warden pyforge-warden-test` — 2284 passed
- `python scripts/spec_surface_reconcile.py` — exit 0 after memlog reconciles on `spec-pyforge-warden`, `spec-pyforge-core`, `spec-pyforge-unifying-strategy`

Residual: opengrep conda package is linux-64-only on SelfExplainML; other platforms omit-not-error. Landing requires commit, scoped spec-surface baseline stamps (human), and PR.

## Spec Change Log

- 2026-11-01: amended in place (append-only, EGM audit 2026-11-01, marshal Story 113.7): the `epics.md` Story 15.1 Surface line now names the package `pixi.toml` (:58) for the run-dependency range instead of its `pyproject.toml`, adds `cli.py` (the flag-OFF filter) and the two test files, with every path in full, and a **Spec:** line links this file (EGM audit WAR-D-C3, WAR-D-R2). The Deps line is left as minted; § Currency reconciliation — 2026-10-10 records the flip. No AC, status, heading or key moved; residue `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-01.md`.

## Criteria from v6 epics.md (Story 15.1)

**Type:** feature • **Effort:** M • **Deps:** — (cross-station: mason Story 21.4 ships the opengrep conda package; ledger `blocked` until the operator flips it) • **FR/AD:** spec-pyforge-warden WARDEN-CAP-25 (FR-42) • suite:AD-4
**Flag:** `pyforge.warden.sast_opengrep` (OFF: `opengrep` is not a selectable optional scanner, as today)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/scanner_plugins.py` (`opengrep` beside `ghas`), a new `src/shared/packages/pyforge-warden/src/pyforge/warden/sast.py` (argv, result-to-note mapping), `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` (opengrep through `_engine_env()` with a tested version range), `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py` (the flag-OFF filter), a new `src/shared/packages/pyforge-warden/src/pyforge/warden/data/sast-rules/` (the estate's rules), `src/shared/packages/pyforge-warden/pixi.toml` (the run-dependency range, :58), `pixi.toml` / `pixi.lock` / `environment.yaml` (the warden feature), `src/shared/packages/pyforge-warden/tests/unit/test_sast_opengrep.py`, `src/shared/packages/pyforge-warden/tests/meta/test_engine_version_range_sync.py`, `src/platform/config/flags.json` (amended 2026-11-01 in place: the run-dependency range sits in the package's `pixi.toml` at :58 and not in its `pyproject.toml`, which the line named; the CLI's flag filter and the two test files are named; every path written in full, EGM audit WAR-D-C3)
**Spec:** `planning-artifacts/specs/spec-15-1-opengrep-is-an-optional-sast-scanner-that-informs-never-publishes-the-verdict.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** `WARDEN_OPTIONAL_SCANNERS=opengrep` and a fixture repo that trips an estate rule
**When** `warden scan` runs
**Then** the report's `advisory` carries a note naming the tool, rule id, path, line and severity, and the status and exit code equal the same run with the scanner disabled
**And** the invocation names only the local rules path (no registry config, no metrics), so the socket-guard stays green
**And** an absent binary leaves a default run green (Story 9.3's test), and CodeQL appears nowhere

## Covers (v7 ids)

Added 2026-12-18 by warden Story 39.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `WARDEN-REQ-42` (FR-42). Restored on the evidence of `archive-v6/epics.md` line 955, the archived Story's `**FR/AD:**` field: spec-pyforge-warden CAP-25 (FR-42).
