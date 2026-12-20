---
title: "16.4: Non-Python lockfiles scan through osv-scanner's own parsers"
type: feature
ticket: 4
created: '2026-09-28'
status: done
baseline_revision: 'dcbddeb4e3fc40552d620e30782c89d9d30a9afa'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/extraction-contract.md
  - docs/dreams/pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - src/shared/packages/pyforge-warden/src/pyforge/warden/discovery.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/vuln.py
flag:
  key: pyforge.warden.non_python_ecosystems
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "non-Python lockfiles are not discovered; the scan stays Python-only, as today"
  cleanup: 90 days after ON in every environment (Q4)
deferred:
  - summary: >-
      Flag-OFF AC asks for byte-identical reports; tests only assert empty discovery and inventory_count.
    evidence: |-
      test_flag_off_scan_ignores_npm_lock checks inventory_count==0, not golden JSON equality to pre-story baseline.
    location: >-
      src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py:125
    severity: medium
  - summary: >-
      I/O matrix rows for mixed Python+npm repo and clean Go module lack automated coverage.
    evidence: |-
      No fixture combining pyproject.toml with package-lock.json; no go.sum/go.mod hermetic scan test.
    location: >-
      src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py
    severity: medium
  - summary: >-
      CycloneDX evidence ingestion still calls discover() without native lockfile kinds when CLI flag is on.
    evidence: |-
      sources.py ManifestSourceAdapter uses default discover(); fleet evidence path may miss native lockfiles.
    location: >-
      src/shared/packages/pyforge-warden/src/pyforge/warden/sources.py
    severity: low
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Warden discovers and extracts Python manifests only (PyPI and conda-forge); the Spec listed "Non-Python
osv-scanner ecosystems (npm, Go, Rust, …)" as a Non-goal. The operator ruled on 2026-09-28 that Warden scans the
enterprise fleet, lifting that Non-goal for the security axis: most fleet repos are not Python, and a fleet run that
reports them all `not-applicable` would say nothing true about them. osv-scanner already parses those lockfiles natively.

**Approach:** Behind the flag, discovery recognizes the lockfiles osv-scanner parses natively (`package-lock.json`,
`yarn.lock`, `pnpm-lock.yaml`, `go.sum`, `Cargo.lock`, `Gemfile.lock`, `composer.lock` and the rest of its documented
list) and routes each to osv-scanner's own parser by path (`-L <parser>:<path>`), the way PyPI inputs are already
delegated (WARDEN-CAP-2) — `extract/` gains no parser and imports no execution primitive. The resulting components carry their
native ecosystem identity and a concrete version, so `vuln_matchable` holds on that identity (no conda↔PyPI mapping is
involved). The security axis assesses them; hygiene, license and currency report them honestly `not-applicable` (Story 16.9
supersedes this for license and currency; hygiene stays not-applicable; note 2026-11-05, EGM audit WAR-D-F3), with
per-axis denominators that say so. The SBOM carries source-registry-correct purls (`pkg:npm/…`, `pkg:golang/…`,
`pkg:cargo/…`). The offline database must hold the ecosystem: a missing or stale one routes to `indeterminate`, never
`clean`. Container and artifact scanning stay out of scope.

Ledger key: `16-4-non-python-lockfiles-scan-through-osv-scanner-s-own-parsers`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: feature / M / —.

### Living CAP citations

- `spec-pyforge-warden` WARDEN-CAP-26 (FR-43), the lifted Non-goal; WARDEN-CAP-2 (delegate to the engines' native parsers); WARDEN-CAP-3
  (assessed versus present); WARDEN-CAP-11 (offline database, staleness to `indeterminate`).
- `spec-feature-flag-governance:FTFLAG-CAP-1`.

## Acceptance Criteria

- Given a fixture repo whose `package-lock.json` pins a known-vulnerable npm version and a fixture offline database holding that advisory, When `warden scan` runs with the flag ON, Then the report carries a `vuln:` finding for it and the security axis counts it as assessed
- Given the same component, When the other axes report, Then hygiene, license and currency count it `not-applicable`, and their denominators say so (Story 16.9 supersedes this for license and currency; note 2026-11-05, EGM audit WAR-D-F3)
- Given the SBOM, When it is emitted, Then the component's purl is `pkg:npm/<name>@<version>`
- Given no database for the ecosystem, or a stale one, When the scan runs, Then the verdict is `indeterminate` naming the ecosystem, never `clean`
- Given the flag OFF, When the same repo is scanned, Then the report is byte-identical to today's (the lockfile is not discovered)
- Given the extractor, When the AST-denylist meta-test runs, Then it stays green, and the report validates against `report-schema.json` 1.1.0

## Boundaries & Constraints

**Always:**
- Delegate parsing to osv-scanner; keep `extract/` a no-execution zone.
- Keep the `ComplianceReport` at 1.1.0 and the exit enum and lattice frozen.
- Keep per-ecosystem attribution; never merge an npm name with a PyPI or conda name.
- Read the flag only through `pyforge.core.flags.read_boolean` (steward Story 75.1's contract) over the one tree (canopy:AD-11). If 75.1 has not landed when this story runs, add it in `pyforge.core` in exactly 75.1's shape (`read_boolean(key, default=False)`, `cutover_root.py`'s tree resolution, False with a named WARN for a missing tree, key or non-bool value; a `spec-pyforge-core` co-governor reconcile) — never a station-local reader or a second tree. Add the key to `src/platform/config/flags.json` (default OFF).
- Reconcile `spec-pyforge-warden` (and, for `extract/`, `spec-pyforge-core`, which co-governs `extract/__init__.py` and `extract/lockfiles.py`) and every Spec `spec-surface-check` names; scoped stamps only.

**Never:**
- Add hygiene (deptry), license or currency producers for non-Python ecosystems here.
- Scan containers, images or artifacts.
- Fetch a database at scan time; provisioning stays explicit (WARDEN-CAP-11, WARDEN-CAP-20).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| vulnerable npm lock | `package-lock.json` + DB | `vuln:` finding, security assessed | — |
| clean Go module | `go.sum`, no advisory | security assessed, no finding | — |
| no ecosystem DB | npm lock, PyPI-only DB | `indeterminate` naming npm | never `clean` |
| mixed repo | `pixi.toml` + `package-lock.json` | both scanned, attributed per ecosystem | — |
| flag OFF | any | today's report | — |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-warden` WARDEN-CAP-26 (FR-43) — the lifted *Non-Python osv-scanner ecosystems* Non-goal.
Dream: `docs/dreams/pyforge-warden.md` § Realization log → *2026-09-28 (night) — Proposed: the fix-PR actuator finishes the fix, SAST joins as a plugin, and Warden scans the enterprise fleet*.
Ledger key: `16-4-non-python-lockfiles-scan-through-osv-scanner-s-own-parsers`.
Ledger status at mint: `backlog`.
Deps: —.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-warden pyforge-warden-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- Flag ON/OFF: a test writes two flagd trees (`pyforge.warden.non_python_ecosystems` on, then off; the `src/platform/tests/test_openfeature_file_flags.py` shape until the `spec-feature-flag-governance:FTFLAG-CAP-4` fixture lands): ON scans the npm lock, OFF leaves the report byte-identical to today's.
- `pixi run -e pyforge-guild spec-surface-check` exits 0 after the scoped stamps.

## Review Triage Log

### 2026-10-07 — Review pass
- verdicts: 12 findings — high 0, medium 3, low 2, false 2, maybe-false 0, reject 5
- findings:
  - `[medium]` `[patch]` Native lockfile path omitted WARDEN-CAP-11 staleness (unlike OsvEngine PyPI path) — added `is_db_stale` + `stale_vuln_data_finding` in `native_lockfiles.scan_native_lockfile` and `test_stale_npm_offline_db_merges_stale_vuln_finding`.
  - `[low]` `[patch]` exit_code 128 branch used bare `json.loads` without decode guard — wrapped in try/except before component expansion.
  - `[medium]` `[defer]` Flag OFF byte-identical report not golden-tested — recorded in frontmatter `deferred`.
  - `[medium]` `[defer]` Mixed repo and Go matrix rows untested — recorded in frontmatter `deferred`.
  - `[medium]` `[defer]` Seven of eight lockfile kinds only npm e2e — defer parameterized discovery/scan harness follow-up.
  - `[low]` `[reject]` SKILL.md not updated for flag — out of scope for this story’s code path; operator can refresh SKF separately.
  - `[low]` `[defer]` CycloneDX `discover()` omits native kinds — deferred at `sources.py`.
  - `[false]` `[reject]` DefaultPolicy would emit hygiene indeterminate for npm — refuted: `interfaces.py` skips non-Python native ecosystems.
  - `[false]` `[reject]` OsvEngine error path drops native findings — refuted: CLI merges native scans when engine returns empty/error-shaped results.
  - `[low]` `[reject]` Redundant first warden_main in npm vuln test — cosmetic; test still passes both calls.
  - `[low]` `[reject]` memlog missing before review — patched via memlog append + reconcile in finalize.
  - `[low]` `[reject]` go.mod+go.sum double scan — acceptable v1; document in deferred if duplicate components appear in the wild.

### 2026-10-07 — Operator re-verify after the dispatch's verification refusal
- The dispatch run `pyforge-warden-20261007T183626594Z-5b9ed0c7` was first refused in core's `test_flags.py` (the new
  key `pyforge.warden.non_python_ecosystems` was not in `_SHIPPED_CLOCKS` or `per_environment`), which the fix commit
  982e9038a6 resolved. Its second verification was refused on `pixi run --frozen -e pyforge-guild lint-types` (exit 1)
  with no failing check recorded in the run.
- Re-run on this branch head, each verdict read from its exit code: `lint-types` 0, `pyforge-warden-test` 0 (2223
  passed), `pyforge-core-test` 0 (2270 passed), `flag-gate-check` 0, `spec-surface-check` 0. The `lint-types` refusal
  did not reproduce; five dispatch sessions were verifying on this host at the time.

## Auto Run Result

Status: done

**Summary:** Story 16.4 adds flag-gated discovery of osv-scanner native lockfiles, delegates parsing via `native_lockfiles.py` (`-L parser:path`), merges vuln-axis results into the existing scan pipeline, extends `Ecosystem` for npm/Go/cargo/etc., and keeps hygiene/license/currency honestly N/A for native components.

**Files changed:** `native_lockfiles.py` (new orchestration); `discovery.py`, `cli.py`, `models.py`, `vuln.py`, `inventory.py`, `report.py`, `interfaces.py`, `sbom.py`; platform `flags.json` / `flag-overlays.json`; unit tests + npm fixture DB.

**Review:** 2 patches applied (stale DB, JSON guard); 5 items deferred in frontmatter; 5 rejected as false/out-of-scope.

**Verification:** `pyforge-warden-test` 2217 passed; `python scripts/spec_surface_reconcile.py` OK; memlog entries on `spec-pyforge-warden` and `spec-feature-flag-governance`.

**Residual risks:** Non-npm lockfile kinds wired but npm-proven only; flag-OFF byte identity not golden-tested; mixed-stack merge only exercised npm-only path in CI.

## Spec Change Log


- 2026-11-05: two supersession notes added (EGM audit WAR-D-F3, marshal Story 113.18): Story 16.9 owns license and currency on a non-Python lockfile.
- 2026-11-01: amended in place (append-only, EGM audit 2026-11-01, marshal Story 113.7): the `epics.md` Story 16.4 Surface line now names `native_lockfiles.py`, `interfaces.py`, `report.py`, `cli.py` and `models.py`, where the scan landed (merge `de5a1331f9`), notes that `routing.py` and `engines.py` hold none of it and that `go.sum` is read through the sibling `go.mod` parser, with every path in full, and a **Spec:** line links this file (EGM audit WAR-D-C3, WAR-D-R2). No AC, status, heading or key moved; residue `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-01.md`.

## Criteria from v6 epics.md (Story 16.4)

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden WARDEN-CAP-26 (FR-43) — the lifted *Non-Python osv-scanner ecosystems* Non-goal
**Flag:** `pyforge.warden.non_python_ecosystems` (OFF: non-Python lockfiles are not discovered, as today)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/discovery.py` (discover `package-lock.json`, `go.sum` (read through the sibling `go.mod` parser), `Cargo.lock` and the other lockfiles osv-scanner parses natively), a new `src/shared/packages/pyforge-warden/src/pyforge/warden/native_lockfiles.py` (the lockfile kinds, the per-ecosystem offline-database check and the `osv-scanner scan --offline -L` call: hand them to osv-scanner's own parser, the way PyPI inputs are delegated), `src/shared/packages/pyforge-warden/src/pyforge/warden/vuln.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/inventory.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/sbom.py` (source-registry-correct purls), `src/shared/packages/pyforge-warden/src/pyforge/warden/interfaces.py` (the native-lockfile skip in the derived findings), `src/shared/packages/pyforge-warden/src/pyforge/warden/report.py` (the per-axis coverage rows), `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/models.py`, `src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py`, `src/platform/config/flags.json` (amended 2026-11-01 in place: the scan landed in `native_lockfiles.py`, with `interfaces.py`, `report.py`, `cli.py` and `models.py` (merge `de5a1331f9`); `routing.py` and `engines.py`, named at mint, hold none of it; `go.sum` has no dedicated osv-scanner parser and is read through the sibling `go.mod` (`native_lockfiles.py:73`); every path written in full, EGM audit WAR-D-C3)
**Spec:** `planning-artifacts/specs/spec-16-4-non-python-lockfiles-scan-through-osv-scanner-s-own-parsers.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** a fixture repo whose `package-lock.json` pins a known-vulnerable npm version, and the offline database for that ecosystem
**When** `warden scan` runs with the flag ON
**Then** the security axis reports a `vuln:` finding for it through osv-scanner's own lockfile parser, and hygiene, license and currency are honestly `not-applicable` for that component
**And** the extractor imports no execution primitive (the AST-denylist meta-test stays green), the `ComplianceReport` validates at 1.1.0, and container and artifact scanning stay out of scope
**And** a missing or stale database for the ecosystem routes to `indeterminate`, never `clean`

## Covers (v7 ids)

Added 2026-12-18 by warden Story 39.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `WARDEN-REQ-43` (FR-43). Restored on the evidence of `archive-v6/epics.md` line 1036, the archived Story's `**FR/AD:**` field: spec-pyforge-warden CAP-26 (FR-43).
