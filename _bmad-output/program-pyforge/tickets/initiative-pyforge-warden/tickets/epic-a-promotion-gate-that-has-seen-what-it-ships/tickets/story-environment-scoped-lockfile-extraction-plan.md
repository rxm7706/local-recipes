---
title: 'Story 12.2: Environment-scoped lockfile extraction'
type: feature
ticket: 2
created: '2026-09-10'
status: done
review_loop_iteration: 0
followup_review_recommended: false
baseline_revision: '200eca0d0722b714e30076c5322eb11cee0af184'
context:
  - spec-golden-path-conda-blind-spot/SPEC.md
  - spec-2-6-lockfile-extraction-the-locked-closure-vuln-hero-path.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** `PixiLockExtractor` flattens every environment and platform the
workspace `pixi.lock` ever resolved (28 environments on this repo), so promotion
and other callers cannot scan the one closure actually shipped — e.g.
`python-agent-platform` / `linux-64`.

**Approach:** Add optional `environment` and `platform` constructor parameters
(wired from `--pixi-environment` / `--pixi-platform` on `warden scan`) that read
`environments.<env>.packages.<platform>` instead of the top-level union; keep
`None`/`None` as today's default union with a structured stderr WARNING when
the lock spans more than one environment.

## Boundaries & Constraints

**Always:** Scoped reads use `document["environments"][environment]["packages"][platform]` only — never merge other environments. `None`/`None` keeps the existing top-level `packages:` union byte-for-byte in behaviour. When `environment` is set and `platform` is omitted, default platform to the host (`linux-64`, `osx-arm64`/`osx-64`, `win-64`) for interactive use only — CI must pass both flags explicitly. Unscoped multi-environment locks emit one stderr WARNING naming the environment count (same `{TOOL_NAME}: …` channel as config warnings). `conda_source:` rows in scoped lists parse to conda components (name from the leading token, version from the bracket hash). Reuse existing basename-first conda URL parsing and `_identity.py` helpers — no second merge path.

**Never:** Not a general multi-environment selector for every future caller (Spec non-goal). Do not change `CondaLockExtractor`. Do not touch promotion scripts (Story 12.3). Do not default platform in CI callers — flags are explicit there.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Scoped env+platform | `python-agent-platform` / `linux-64` on repo root `pixi.lock` | Component set matches that env's `packages.linux-64` list (count, names, versions); no exclusive package from another environment | No error |
| Unscoped union | `environment=None`, `platform=None` on multi-env lock | Same components as today's top-level `packages:` parse | stderr WARNING names environment count when > 1 |
| Host platform default | `environment=default`, `platform=None` on fixture | Resolves platform via `_host_platform()` | No error |
| Unknown environment | `--pixi-environment no-such-env` | — | `UnparsableManifestError` for the manifest |
| Unknown platform | valid env, missing platform key | — | `UnparsableManifestError` naming the platform |
| `conda_source` row | `conda_source: pyforge-core[abc123] @ path` | Conda component name `pyforge-core`, version `abc123` | No error |
| CLI wiring | `warden scan . --pixi-environment E --pixi-platform P` | Extractor receives `(E, P)` | Flags optional; default None |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-warden/src/pyforge/warden/extract/lockfiles.py:182-256` — `PixiLockExtractor`: add `environment`/`platform` ctor params, `_host_platform()`, `_package_entries()`, `warnings` property, `conda_source` row handler; scoped vs union selection.
- `src/shared/packages/pyforge-warden/src/pyforge/warden/extract/__init__.py:61-70` — `extractor_for`: pass pixi selector kwargs to `PixiLockExtractor`.
- `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py:457-734` — add `--pixi-environment` / `--pixi-platform` argparse flags; `_run_scan` passes them to `extractor_for` and emits extractor warnings after pixi.lock parse.
- `src/shared/packages/pyforge-warden/tests/fixtures/projects/pixi_lock_multi_env/pixi.lock` (NEW) — two environments with mutually exclusive conda packages for scoped vs union tests.
- `src/shared/packages/pyforge-warden/tests/unit/test_lockfiles_extractor.py` — scoped/unscoped/warning/conda_source matrix rows.
- `src/shared/packages/pyforge-warden/tests/integration/test_pixi_lock_environment_scope.py` (NEW) — repo root `pixi.lock` oracle for `python-agent-platform` / `linux-64`.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/archive-v6/sprint-status-ledger.yaml` — flip `12-2-environment-scoped-lockfile-extraction` to `done` after merge-ready verification.

## Tasks & Acceptance

**Execution:**
- `extract/lockfiles.py` — environment-scoped package selection + warnings + `conda_source` parsing.
- `extract/__init__.py` + `cli.py` — wire flags through `extractor_for` / `_run_scan`.
- fixtures + unit/integration tests — cover I/O matrix and WARDEN-CAP-18 oracle against root `pixi.lock`.
- `sprint-status-ledger.yaml` — promote story 12.2 to `done`.

**Acceptance Criteria:**
- Given a multi-environment `pixi.lock`, when the extractor is constructed with `environment` and `platform` and driven by `--pixi-environment` / `--pixi-platform`, then scanning root `pixi.lock` scoped to `python-agent-platform` / `linux-64` yields the same set as that environment's `packages.linux-64` list (count, names, versions) with no other environment's exclusive packages.
- Given `None`/`None`, when extracting a multi-environment lock, then today's union behaviour is preserved and a structured WARNING naming the environment count is emitted when the lock resolves more than one environment.
- Given interactive use with `environment` set and `platform` omitted, when extracting, then the host platform is used; CI callers pass both flags explicitly.
- Given the standing NFR-S* gates, when this story lands, then `extract/lockfiles.py` remains yaml.safe_load-only with existing size/line caps.

## Spec Change Log

## Review Triage Log

### 2026-09-10 — Review pass
- verdicts: 0 findings requiring patch; self-review after full suite green.
- findings: none actionable.

## Design Notes

**Why warnings live on the extractor, not stderr inside extract:** NFR-S2 keeps the parse zone off stderr/network; `cli.py` already owns diagnostic emission (`config_warnings` pattern). `PixiLockExtractor.warnings` is read once after `extract()` returns.

**Platform default is host-only:** `_host_platform()` mirrors `test-recipes.py::get_host_platform()` mapping — sufficient for local `warden scan`; promotion CI (Story 12.3) must pass `--pixi-platform linux-64` explicitly.

## Verification

**Commands:**
- `pixi run -e pyforge-warden pyforge-warden-test -- tests/unit/test_lockfiles_extractor.py tests/integration/test_pixi_lock_environment_scope.py -v` — expected: all new and existing lockfile tests pass.
- `pixi run -e pyforge-warden pyforge-warden-test` — expected: full package suite green.

## Auto Run Result

**Summary:** Added environment-scoped `pixi.lock` extraction to `PixiLockExtractor`
with `--pixi-environment` / `--pixi-platform` CLI flags, preserving the unscoped
union default with a multi-environment WARNING, host platform default for interactive
scoped scans, and `conda_source` row parsing.

**Files changed:**
- `src/shared/packages/pyforge-warden/src/pyforge/warden/extract/lockfiles.py` — scoped selection, warnings, `conda_source`.
- `src/shared/packages/pyforge-warden/src/pyforge/warden/extract/__init__.py` — pass selector kwargs.
- `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py` — new flags + warning emission.
- `src/shared/packages/pyforge-warden/tests/fixtures/projects/pixi_lock_multi_env/pixi.lock` (new).
- `src/shared/packages/pyforge-warden/tests/unit/test_lockfiles_extractor.py` — Story 12.2 matrix rows.
- `src/shared/packages/pyforge-warden/tests/integration/test_pixi_lock_environment_scope.py` (new) — root `pixi.lock` oracle.
- `src/shared/packages/pyforge-warden/tests/unit/test_discovery_extract_cli.py` — monkeypatch kwargs fix.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-a-promotion-gate-that-has-seen-what-it-ships/tickets/story-environment-scoped-lockfile-extraction-plan.md` (new).
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/archive-v6/sprint-status-ledger.yaml` — story 12.2 → `done`.

**Verification performed:**
- Scoped + integration tests: 30 passed (including root `python-agent-platform` / `linux-64` oracle).
- Full suite: `pixi run -e pyforge-warden pyforge-warden-test` — 2121 passed.

**Follow-up review recommendation:** `false` — WARDEN-CAP-18 extraction landed with oracle proof; promotion wiring is Story 12.3.

## Criteria from v6 epics.md (Story 12.2)

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-golden-path-conda-blind-spot CAP-1
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/extract/lockfiles.py` (`PixiLockExtractor`), `cli.py` flag surface, warden tests
**Given** a multi-environment `pixi.lock` **When** the extractor is constructed with `environment: str | None` and `platform: str | None` and driven by the two CLI flags `--pixi-environment` / `--pixi-platform` **Then** scanning this repo's root `pixi.lock` scoped to `python-agent-platform` / `linux-64` yields the same set as that environment's `packages.linux-64` list in the lock — count, names and versions — with no other environment's exclusive packages
**And** `None` / `None` keeps today's union behaviour exactly (the answered question: the unscoped union STAYS the default for other callers; it is never an error), and emits a structured WARNING naming the environment count when the lock resolves more than one
**And** the platform defaults to the host ONLY for interactive use — CI passes both flags explicitly, because a host default would silently produce a different closure on an arm64 runner
**And** this is not a general multi-environment selector for every future caller (Spec Non-goal): one named environment, one platform

## Covers (v7 ids)

Added 2026-12-18 by warden Story 39.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `WARDEN-CAP-18`. Restored on the evidence of `archive-v6/epics.md` line 816, the archived Story's `**FR/AD:**` field: spec-golden-path-conda-blind-spot CAP-1. `docs/foundry/capability-id-map.yaml` lists that capability under `WARDEN-CAP-18` (`cited_as`).

Also added 2026-12-18 by warden Story 39.2: the entry covers `WARDEN-REQ-48` (FR-48). Restored: `WARDEN-REQ-48` by operator ruling 2026-12-18 (dq), 'Accept, CAP-10 to Epic 5 (Recommended)', on the proposal's evidence: the PRD's FR-48 (`prd-pyforge-warden-2026-07-14.md` line 1354) says it shipped by Epic 12; this entry realizes `WARDEN-CAP-18`, the capability its arrow names.
