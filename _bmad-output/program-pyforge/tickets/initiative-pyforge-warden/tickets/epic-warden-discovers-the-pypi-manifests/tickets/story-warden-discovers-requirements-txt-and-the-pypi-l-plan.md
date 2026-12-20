---
title: "36.1: Warden discovers requirements.txt and the PyPI lockfiles"
type: feature
ticket: 1
created: '2026-11-29'
status: done
difficulty: 'medium'
story: 36-1-warden-discovers-requirements-txt-and-the-pypi-lockfiles
spec: spec-pyforge-warden
flag:
  key: pyforge.warden.pypi_manifests
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "requirements.txt and the PyPI lockfiles are not discovered; the scan reads the fixed manifest kinds, as before"
  cleanup: 90 days after ON in every environment (Q4), due 2027-02-27
surface:
  - src/shared/packages/pyforge-warden/src/pyforge/warden/pypi_manifests.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/discovery.py
  - src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py
  - src/shared/packages/pyforge-warden/tests/unit/test_pypi_manifests.py
  - src/platform/config/flags.json
  - src/platform/config/flag-overlays.json
  - src/shared/packages/pyforge-core/tests/unit/test_flags.py
  - src/platform/tests/test_openfeature_file_flags.py
  - src/platform/tests/test_warden_portal_job_outcomes.py
  - docs/governance/flag-inventory/pyforge-warden.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/proof-map.md
  - presentations/pyforge-warden/**
  - _bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/extraction-contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-warden-scans-the-enterprise-fleet-one-verdict-pe/tickets/story-non-python-lockfiles-scan-through-osv-scanner-s-plan.md
  - docs/dreams/pyforge-warden.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
warnings: []
deferred:
  - summary: >-
      A non-canonically spelled unused dependency in a root requirements.txt draws deptry's DEP002 twice.
    evidence: |-
      deptry reads the root requirements.txt natively (zope.interface) and the synthesized front-door carries the
      PEP 503 name (zope-interface); a scan of requirements.txt holding an unused `zope.interface==5.0` reports both
      hygiene:DEP002:zope.interface and hygiene:DEP002:zope-interface (measured 2026-11-29). Both warn-tier; no
      verdict moves.
    location: >-
      src/shared/packages/pyforge-warden/src/pyforge/warden/hygiene.py
    severity: low
  - summary: >-
      osv-scanner lists a uv.lock project's own editable root package as a dependency.
    evidence: |-
      A uv.lock `[[package]]` with `source = { editable = "." }` comes back from `-L uv.lock:<path>` with its version
      (a `virtual` source and a pylock.toml `directory` entry are filtered); Warden keeps osv-scanner's listing as is,
      so the root reaches the axes as a PyPI component of that name.
    location: >-
      src/shared/packages/pyforge-warden/src/pyforge/warden/pypi_manifests.py
    severity: low
  - summary: >-
      The native-lockfile scan still lets osv-scanner read an osv-scanner.toml beside the lockfile, which can be a symlink out of the target.
    evidence: |-
      Story 36.1's review fix hands the PyPI parse run an empty `--config` of Warden's own, because a target's
      `osv-scanner.toml` is read beside each file osv-scanner parses (measured under strace, osv-scanner 2.4.0): through a
      symlink that is a file outside the target, and its `PackageOverrides` can drop a locked package from the listing.
      Story 16.4's native-lockfile run in `native_lockfiles.py` passes no `--config`, so it still reads the target's file.
      Whether a target's own osv-scanner config may shape Warden's verdict is a ruling, not a mechanical fix.
    location: >-
      src/shared/packages/pyforge-warden/src/pyforge/warden/native_lockfiles.py
    severity: medium
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** WARDEN-CAP-2's success says "Six formats plus lockfiles are supported; PyPI inputs delegate to the engines'
native parsers", but `discovery.py`'s fixed kinds are `pyproject.toml`, `pixi.toml`, `environment.yml`/`.yaml`,
`meta.yaml`, `recipe.yaml`, `pixi.lock` and `conda-lock.yml`. osv-scanner only ever reads a requirements projection
Warden synthesizes from the inventory, and `warden scan <dir holding only requirements.txt and app.py> --warn-only`
exits 2 with `unparsable-manifest` ("no recognized manifest found"). Deferred row `DW-warden-cap2-2026-11-28-1`;
operator ruling of 2026-11-29: "Build the discovery".

**Approach:** Behind the kill switch `pyforge.warden.pypi_manifests`, discovery reads `requirements.txt` and the five
PyPI lockfiles osv-scanner 2.4.0 parses natively, and a new module outside `extract/`, `pypi_manifests.py`, hands each to
osv-scanner's own parser by path (`-L <file name>:<path>`) in a parse-only run: `--offline --no-resolve --all-packages`
against an empty offline database, so osv-scanner lists every package it read and matches none. The components it
lists join the inventory, and every axis assesses them through the engines that already run: the vulnerability axis
through `OsvEngine` (its database, staleness, KEV and EPSS), hygiene through deptry (which also reads a root
`requirements.txt` natively), license and currency as for any PyPI component. A lockfile's versions are exact
(`identity_source=lock`), and a scan that parsed one claims `locked-closure`. For `requirements.txt` Warden keeps a
version only where a line pins it exactly (see the matrix below), because osv-scanner 2.4.0 reads that file loosely.

Ledger key: `36-1-warden-discovers-requirements-txt-and-the-pypi-lockfiles`. Type / Effort / Deps: feature / M / none.

### Living CAP citations

- `spec-pyforge-warden` WARDEN-CAP-2 (realized, no text change; PRD FR-4 already names `requirements.txt` and the
  osv-supported lockfiles); WARDEN-CAP-3 (a line osv-scanner drops stays visible); WARDEN-CAP-8 (typed failures).
- `spec-feature-flag-governance:FTFLAG-CAP-1` (the flag block), FTFLAG-CAP-4 (the two-state test).

## Boundaries & Constraints

**Always:** osv-scanner parses; `extract/` gains no parser and no execution primitive; the subprocess runs through
`engines._engine_env`; the flag is read through `pyforge.core.flags.read_boolean` with default False; flag off leaves
discovery and the report byte-identical; a `pyproject.toml` project keeps its path.

**Never:** add a version osv-scanner did not return, or keep one a `requirements.txt` line does not pin exactly; drop a
requirement line silently; read a file outside the scan target; consult a vulnerability database in the parse run.

## I/O & Edge-Case Matrix

| Input | osv-scanner 2.4.0 returns | Warden keeps |
|---|---|---|
| `poetry.lock`, `pdm.lock`, `uv.lock`, `Pipfile.lock`, `pylock.toml` | each locked package and version | each, exact (`lock`) |
| `requirements.txt` `name==1.0` / `name===1.0` | `1.0` | exact (`native`) |
| `name>=1.0`, `~=1.0`, `<=1.0` | `1.0` (a bound) | the name, withheld `range-only` |
| `name>=1,<2`, `==1.*`, `<2`, a bare name | no version | the name, withheld (`range-only` / `no-version`) |
| `zope.interface==5.0` (a dotted name), `name>1.0` | nothing (dropped) | the name, withheld `no-version` |
| `name @ https://…`, `-e git+…`, a bare URL | nothing | raw-malformed, withheld |
| `-r base.txt` inside the target | the included packages | judged against the included lines |
| `-c`, `--index-url`, `-e .`, `./local` | nothing | nothing (not a dependency) |
| a malformed lockfile | exit 127, no JSON | `unparsable-manifest` (exit 2) |
| an empty lockfile | exit 128 | no component |
| osv-scanner outside `>=2.4.0,<2.5` or missing | — | `engine-unavailable` (exit 2) |

</intent-contract>

## Acceptance Criteria

- **AC1 — Each format is discovered and parsed.** With the flag on, a planted `requirements.txt`, `poetry.lock`,
  `pdm.lock`, `uv.lock`, `Pipfile.lock` and `pylock.toml`, each pinning `pdos-vuln-fixture-high==1.0.0` and
  `pdos-clean-alpha==2.0.0`, each yields those two components, the fixture advisory `PDOS-FIXTURE-0002`, both assessed
  on the vulnerability axis, `locked-closure` for a lockfile and `direct-only` for `requirements.txt`.
- **AC2 — The probe no longer exits 2.** A folder holding only `requirements.txt` and `app.py` exits 2 with the flag
  off and 0 under `--warn-only` with it on, scanning `requirements.txt`.
- **AC3 — Flag off is today.** With the flag off a tree holding all six files reports byte-identically to the same tree
  without them, and `discovered_manifest_names()` leaves them out; a `pyproject.toml` project reports byte-identically
  in both states.
- **AC4 — No guessed version, no silent drop.** A `requirements.txt` bound osv-scanner returns as a version is
  withheld `range-only`; a line it drops is a visible withheld component; a remote requirement is raw-malformed.
- **AC5 — Failures are typed.** A malformed lockfile is `unparsable-manifest`, an untested osv-scanner its refusal, an
  unexpected exit code `engine-execution-failed`, a crash `internal-error`; each exits 2.
- **AC6 — The station's suites pass**, and the flag is registered in the tree, the overlays, core's and the platform's
  flag tests and the flag inventory.

## Binding

- Dream: `docs/dreams/pyforge-warden.md`, the 2026-11-29 entry (warden discovers requirements.txt and the PyPI
  lockfiles).
- Epic: Epic 36. Ledger key `36-1-warden-discovers-requirements-txt-and-the-pypi-lockfiles`.
- Resolves `DW-warden-cap2-2026-11-28-1`.

## Verification

**Commands:**
- `pixi run -e pyforge-warden pyforge-warden-test` — expected: exit 0 (holds
  `src/shared/packages/pyforge-warden/tests/unit/test_pypi_manifests.py`, which runs the flag on and off through two
  flagd trees).
- `pixi run -e pyforge-warden pyforge-warden-live-test` — expected: exit 0.
- `pixi run -e pyforge-core pyforge-core-test` — expected: exit 0 (the shipped flag tree's clocks and values).
- `pixi run -e pyforge-guild flag-gate-check` — expected: exit 0.
- `pixi run -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks:**
- `pixi run -e pyforge-warden warden scan <dir holding only requirements.txt and app.py> --warn-only` exits 0 with the
  flag on (the deferred row's probe).

## Spec Change Log

- 2026-11-29: minted on the operator's "Build the discovery" (DW-warden-cap2-2026-11-28-1).
- 2026-11-29 (build): osv-scanner 2.4.0 / osv-scalibr 0.4.5 parses all six formats with the file name as its parser id
  (measured on planted fixtures, with and without an offline database). Its `requirements.txt` parser returns a single
  `>=`, `~=` or `<=` bound as the version and drops dotted names (`zope.interface`), a `>` bound and URL requirements
  without a word, so the build reads the requirement lines with `packaging` under `extract/pyproject.py`'s exact-pin
  rule only to judge that output (the matrix above); this is the one place the story goes past "hand it to the
  engine", and it adds no version. `requirements*.txt` variants (`requirements-dev.txt`, …) are not discovered:
  discovery checks fixed file names (a kind token equals its file name), and a glob would be a new discovery mode.
  `discover()`'s two other callers (`sources.py`, `manifest_locations.py`) keep their defaults, so evidence ingestion
  and the fix-PR manifest lookup are unchanged; the actuator cannot edit `requirements.txt` or a lockfile and says
  `unsupported manifest kind`. The import into `cli.py` is function-local so the compiled skill's line anchors in
  `cli.py` do not move.
- 2026-11-29 (verified): `pyforge-warden-test` exit 0 (2337 + 264 passed), `pyforge-warden-live-test` exit 0 (149
  passed, after `contract.md` named `pypi_manifests.py` on the `OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY` set-for-engine
  row), `pyforge-core-test` exit 0, `flag-gate-check` exit 0, `lint-types` exit 0; the deferred row's probe exits 0
  under `--warn-only` with the flag on. Status `done`; an independent review has not run (implementation and review
  stay separate).
- 2026-11-29 (review fix, major): the review found osv-scanner itself follows a `requirements.txt` `-r` include, so a
  planted `-r ../outside/secret.txt` put the outside file's package into the report (exit 0) although Warden's own read
  skipped it; this broke the "Never: read a file outside the scan target". Measured under `strace` (osv-scanner 2.4.0 /
  osv-scalibr 0.4.5): it follows `-r` only (not `--requirement`, `-c`, `--constraint`), splits lines on `\n` alone,
  drops a ` #` comment, strips every whitespace character from the path, keeps a leading `=`, joins the path under the
  including file's directory and cleans `..` lexically before following a symlink (an absolute path stays under that
  directory); and it reads an `osv-scanner.toml` beside each file it parses. Fix in `pypi_manifests.py`: before
  osv-scanner runs, Warden walks every include recursively under both pip's reading (`-r`, `--requirement`, `-c`,
  `--constraint`, `=` or a space, an absolute path as is) and osv-scanner's; an include resolving outside the target
  under either (symlinks resolved) refuses the whole manifest as `unparsable-manifest` (exit 2) naming the include, the
  outside file is never opened and osv-scanner never runs on it; an include chain deeper than 8, a non-regular include
  and an include over the 1 MB cap are refused the same way, since the guard cannot vouch for them. Any PyPI manifest
  that is itself a symlink resolving outside the target is refused before it is read. The five lockfile parsers follow
  no path (poetry `directory`/`file` sources, pdm `path`, uv `directory`/`path`/`editable`, Pipfile.lock `path`/`file`,
  pylock.toml `directory`/`archive`/`wheels` paths are listed, never opened: measured), so they get only the symlink
  check. The parse run now passes an empty `--config` of Warden's own, so osv-scanner reads no `osv-scanner.toml` of the
  target's (through a symlink that is an outside file, and its `PackageOverrides` dropped a locked package from the
  listing). Tests in `test_pypi_manifests.py` cover the `..`, absolute, symlinked and nested escapes, eight include
  spellings, the depth, non-regular and size refusals, a symlinked manifest, the config and an inside include chain that
  still parses; every refusal test failed before the fix. `contract.md` unchanged: it lists no reads of discovery.
- 2026-11-29: an independent adversarial review of the follow-up branch read the diff against the Spec after this story was first marked done; its one finding here (osv-scanner following a requirements include out of the scan target) is fixed as the line above records, and its leftover in Story 16.4's native-lockfile run is DW-warden-36-1-3. `pyforge-warden-test`, `pyforge-warden-live-test` and `lint-types` exit 0; status stays done.

## Criteria from v6 epics.md (Story 36.1)

As a developer whose project declares its dependencies in `requirements.txt` or locks them with Poetry, PDM, uv, Pipenv or a PEP 751 lock,
I want `warden scan` to find those files and hand each to osv-scanner's own parser,
So that the scan assesses them instead of exiting 2 with "no recognized manifest found".

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden WARDEN-CAP-2 (realized, no text change), FR-4 (realized, no text change); no AD moves
**Flag:** `pyforge.warden.pypi_manifests` (global; on in every environment from landing, cleanup due 2027-02-27; fallback: `requirements.txt` and the PyPI lockfiles are not discovered, as before)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/pypi_manifests.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/discovery.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `src/shared/packages/pyforge-warden/tests/unit/test_pypi_manifests.py`, `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, `src/platform/tests/test_openfeature_file_flags.py`, `src/platform/tests/test_warden_portal_job_outcomes.py`, `docs/governance/flag-inventory/pyforge-warden.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/contract.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/proof-map.md`, `presentations/pyforge-warden/**`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/deferred-work-ledger.md` (DW-warden-cap2-2026-11-28-1)
**Spec:** `planning-artifacts/specs/spec-36-1-warden-discovers-requirements-txt-and-the-pypi-lockfiles.md`
**Given** discovery reads none of `requirements.txt`, `poetry.lock`, `pdm.lock`, `uv.lock`, `Pipfile.lock` or `pylock.toml`, and a folder holding only `requirements.txt` and `app.py` exits 2
**When** the flag is on and each file goes to osv-scanner's own parser by path, a `requirements.txt` version kept only where a line pins it exactly
**Then** each format's planted fixture yields its two components and the fixture advisory, and the `requirements.txt`-only folder no longer exits 2
**And** with the flag off the report is byte-identical to before, and a line osv-scanner drops stays a visible, withheld component
**Status:** done
