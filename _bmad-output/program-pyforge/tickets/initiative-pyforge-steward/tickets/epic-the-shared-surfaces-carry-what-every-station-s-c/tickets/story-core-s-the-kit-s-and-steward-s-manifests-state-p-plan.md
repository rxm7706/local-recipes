---
title: '124.3: Core''s, the kit''s and steward''s manifests state Python 3.14, a check holds every package floor, and the lock follows'
type: feature
ticket: 3
created: '2026-11-10'
status: done
flag-exempt: detector-or-gate
difficulty: medium
story: 124.3
spec: pyforge-steward
surface:
  - src/shared/packages/pyforge-core/pixi.toml
  - src/shared/packages/pyforge-testing-kit/pixi.toml
  - src/shared/packages/pyforge-steward/pixi.toml
  - src/shared/packages/pyforge-marshal/pixi.toml
  - src/shared/packages/pyforge-warden/pixi.toml
  - pixi.lock
  - scripts/target_version_check.py
  - src/shared/packages/pyforge-steward/tests/unit/test_target_version_check_surfaces.py
  - src/platform/uv.lock
  - environment.yaml
context:
  - docs/dreams/pyforge-steward.md
  - docs/dreams/pyforge-unifying-strategy.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
warnings: []
deferred: []
declared_low_risk: false
baseline_revision: 'c7756dfce4a3'
---

<intent-contract>

## Intent

**Problem:** Decision D6: package manifests state a floor the code cannot run on, and the check that claims every floor reads none of them.

**Approach:** The six station stories in the cross-station deps change their own `python` lines; each asked this unit only for the re-lock, so the lock moves once, after all of them (`pixi lock`, never `pixi update`). Lines the re-lock may move are named before it runs: each pyforge-* path record's `python` floor, atlas's and scribe's run-dependency strings, and their hashes. If pixi keeps a stale record, evicting environment blocks is the fallback only after the allowed movement is written in this spec.

Ledger key: `124-3-core-s-the-kit-s-and-steward-s-manifests-state-python-3-14-a-check-holds-every-package-floor-and-the-lock-follows`. Type / Effort / Deps: feature / M / S-124.1, S-124.2.

### Living CAP citations

- **`spec-pyforge-steward` STEWRD-CAP-153** — the floors `target-version-check` holds, as Story 122.1 amends it to include each package `pixi.toml`'s host and run `python`.

## Boundaries & Constraints

**Always:**
- Run `pyforge-station-tests` first: a pixi.lock change fires core and all eight station suites in CI.
- Hold the PostgreSQL 17 caps either way.

**Never:**
- Never run `pixi update` or raise a postgresql/libpq pin or lift a psycopg/pgvector cap.
- Never append a `Surface reconcile` line or run a stamp.

## Acceptance Criteria

- **AC1 — no 3.12 floor in any package manifest.** Expected: exit 1 (no match), once the six station stories in deps have landed.
  ```bash
  grep -nE '^python = ">=3\.12"' src/shared/packages/pyforge-*/pixi.toml
  ```
- **AC2 — the check passes and reads the manifests.** Expected: exit 0.
  ```bash
  pixi run --frozen -e pyforge-guild target-version-check
  ```
- **AC3 — the check can fire.** Expected: exit 0, including a case where a fixture package pixi.toml (under tmp_path) at >=3.12 in host or run dependencies makes the script exit 1 and name the file; the test reads fixtures only, so no workflow path array changes.
  ```bash
  pixi run --frozen -e pyforge-steward env PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts pytest src/shared/packages/pyforge-steward/tests/unit/test_target_version_check_surfaces.py -q
  ```
- **AC4 — the stub is gone.** Expected: prints 0.
  ```bash
  git ls-files src/platform/uv.lock | wc -l
  ```
- **AC5 — the lock matches in a fresh clone.** Expected: exit 0 (a cached local pixi false-greens a drifted path-dependency string; the clean clone is the proof; herald's check moved here from Story 52.2).
  ```bash
  git clone --shared . "$SCRATCH/floors-clone" && for e in pyforge-guild pyforge-herald pyforge-scribe pyforge-atlas pyforge-mason pyforge-warden pyforge-marshal; do pixi install --locked -e $e --manifest-path "$SCRATCH/floors-clone/pixi.toml" || exit 1; done
  ```
- **AC6 — every suite on the new lock.** Expected: exit 0.
  ```bash
  pixi run --frozen -e pyforge-guild pyforge-station-tests
  ```
- **AC7 — no PostgreSQL or psycopg pin moved.** Expected: prints 0 (BASE is the `baseline_revision` in this story's spec frontmatter).
  ```bash
  git diff "$BASE"..HEAD -- pixi.lock | grep -cE '^[+-].*(postgresql|libpq|psycopg|pgvector)'
  ```
- **AC8 — only python floors moved in the lock's path records.** Expected: prints 0, or every remaining line is named in the story spec with its reason before the re-lock ran.
  ```bash
  git diff "$BASE"..HEAD -- pixi.lock | grep -E '^[+-] ' | grep -vcE 'python >=3\.1[24]|sha256|input:|hash:|globs:|bokeh|tornado|starlette'
  ```
- **AC9 — Platform CI's test job on the new lock.** Expected: exit 0.
  ```bash
  pixi run --frozen -e pyforge-guild platform-ci-local -- --test
  ```

</intent-contract>

## Binding

Parent: `spec-pyforge-steward` STEWRD-CAP-153

- Dream: `docs/dreams/pyforge-steward.md` § *2026-11-10 — Cutover readiness: the steward Spec, suite and shared surfaces tell the truth* (subsection *The steward Spec, suite and shared surfaces*) and `docs/dreams/pyforge-unifying-strategy.md` § Realization log (the 2026-11-10 entry, its addendum, its second addendum and the steward-station mint entry).
- Epic: Epic 124.
- Ledger key: `124-3-core-s-the-kit-s-and-steward-s-manifests-state-python-3-14-a-check-holds-every-package-floor-and-the-lock-follows` (`backlog` at mint).
- Deps: S-124.1, S-124.2.
- Surface: `src/shared/packages/pyforge-core/pixi.toml` (the two `python` lines and the comment on :28), `src/shared/packages/pyforge-testing-kit/pixi.toml` (the two `python` lines), `src/shared/packages/pyforge-steward/pixi.toml` (the two `python` lines), `src/shared/packages/pyforge-marshal/pixi.toml` (the two `python` lines; granted by marshal), `src/shared/packages/pyforge-warden/pixi.toml` (the two `python` lines and the comment at :11-12; ceded by warden), `pixi.lock`, `scripts/target_version_check.py`, `src/shared/packages/pyforge-steward/tests/unit/test_target_version_check_surfaces.py`, `src/platform/uv.lock` (removed), `environment.yaml` (only through `pyforge steward estate reconcile` if the re-lock moves it).
- Minted 2026-11-10 by the cutover-readiness mint (steward-station unit), one PR from branch `cutover-readiness-2026-11-10`.

## Verification

**Commands:**
- `grep -nE '^python = ">=3\.12"' src/shared/packages/pyforge-*/pixi.toml` — expected: exit 1 (no match), once the six station stories in deps have landed.
- `pixi run --frozen -e pyforge-guild target-version-check` — expected: exit 0.

## Notes

- Cross-station deps (the stories in which each station changes its own `python` line, and the run-dependency strings): warden:S-25.3, scribe:S-33.2, mason:S-37.3, atlas:S-48.1, atlas:S-48.3, herald:S-52.2, marshal:S-114.2.
- Re-lock procedure: `git clone --shared . "$SCRATCH/relock"`, then `PIXI_CACHE_DIR="$SCRATCH/pixi-cache-empty" pixi lock` in that clone; copy pixi.lock back; verify with `pixi install --locked` in a second fresh clone.
- src/platform/uv.lock came from commit 41c3bdd772 ('wip: 94.1 (auto-checkpoint)'); it is not a .py file, so the src/platform import guard does not fire.
- `$BASE` in the acceptance criteria is the `baseline_revision` the build writes into this spec's frontmatter when it starts (the commit it starts from); it is not set at mint.
- No build story appends a `Surface reconcile` line to another Spec's memlog or runs `spec_surface_check.py --write-baseline`: each Spec's own closer writes its reconcile event from `git diff --name-only origin/main...HEAD` (steward and host: Story 122.5) and doctor Story 58.4 runs every scoped stamp once, after the last edit.

## Re-lock movement (written at build)

Written 2026-11-12, after a trial re-lock and before the landing re-lock, so AC8's remainder is named with its reason
before the lock that lands was written (the Approach's fallback clause; no environment block was evicted).

- **Trial.** A `git clone --shared` of `c7756dfce4a3` (this spec's `baseline_revision`) plus this story's working diff,
  then `PIXI_CACHE_DIR=<empty dir> pixi lock` (pixi 0.81.0). A semantic diff of its output against the base lock: no
  binary package added, no version moved, no `host_packages` entry moved, no `pypi` record moved, no PostgreSQL,
  libpq, psycopg or pgvector line moved (fnd:CUTOVR-CAP-12 holds). Every source record lost its `python >=3.12` depends line
  (core, testing-kit, steward, marshal, warden from this story; herald, mason, scribe from herald:S-52.2,
  mason:S-37.3, scribe:S-33.2), and the three atlas records lost `bokeh >=3.9.2`, `tornado >=6.5.8` and
  `starlette >=1.6.0` (atlas:S-48.3). The doctor records did not move.
- **What AC8's filter leaves, by class, with its reason** (counts from the trial; the landing re-lock must match the
  trial byte for byte, or this section is re-written before it lands):
  1. 444 `conda_source: pyforge-<x>[<8 hex>] @ src/shared/packages/pyforge-<x>` lines: the id pixi derives over each
     path package's metadata ("their hashes" in the Approach). It moves for the 36 source records of core,
     testing-kit, steward, marshal, warden, herald, mason, scribe and atlas, in the record header and in every
     environment that lists the record.
  2. 482 `-` and 482 `+` lines that are one multiset (pure moves): pixi.lock sorts source records by that id, so a
     record whose id moved is written again at its new position with an unchanged body (`variants`, `depends`,
     `license`, `source_depends`, `host_packages`).
  3. 32 removed environment entries, bokeh's dependency closure in the ten environment/platform pairs that reached
     bokeh only through the atlas member (pyforge-atlas on linux-64, osx-arm64-min and win-64; pyforge-container on
     the same three; pyforge-foundry-full on the same three; pyforge-foundry-full-stack on linux-64): `xyzservices`
     (10), `contourpy` (6), `lcms2`, `openjpeg`, `pillow`, `zlib-ng` (3 each, pyforge-atlas), `libxcb`,
     `pthread-stubs`, `xorg-libxau`, `xorg-libxdmcp` (1 each, pyforge-atlas osx-arm64-min). Reason: atlas:S-48.3
     dropped bokeh, tornado and starlette from the member, so the solver drops what only they pulled in.
  4. 18 `-` lines, the body of the binary record `bokeh-3.10.0-pyhd8ed1ab_0` (`md5`, `depends` with its eight entries,
     `constrains`, `license`, `license_family`, `purls`, `run_exports`, `size`, `timestamp`; its `- conda:` header
     line carries `bokeh`, which AC8 already filters). No environment resolves bokeh 3.10.0 once the atlas member
     stops requiring it; `local-recipes` keeps bokeh 3.9.2 from the root pixi.toml.
- `environment.yaml` is exported from the root pixi.toml's `[feature.build]`, which this story does not edit, so the
  re-lock leaves it unchanged; `pyforge steward estate reconcile` is not run (it also stages and stamps, which no
  build story does here).

## Criteria from v6 epics.md (Story 124.3)

As someone installing a pyforge package from its own manifest,
I want every package `pixi.toml` to state the Python 3.14 floor its pyproject already requires, `target-version-check` to read those floors, and the lock re-derived once,
So that no manifest claims a floor the code cannot run on, and the check that claims every floor reads them.

**Type:** feature • **Effort:** M • **Deps:** S-124.1, S-124.2 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-153 (as Story 122.1 amends it: the floors include each package `pixi.toml`'s host and run `python`) • no new CAP, no AD moves
**Flag:** none (`type: feature`, `flag-exempt: detector-or-gate`: the story changes target-version-check)
**Surface:** `src/shared/packages/pyforge-core/pixi.toml` (the two `python` lines and the comment on :28), `src/shared/packages/pyforge-testing-kit/pixi.toml` (the two `python` lines), `src/shared/packages/pyforge-steward/pixi.toml` (the two `python` lines), `src/shared/packages/pyforge-marshal/pixi.toml` (the two `python` lines; granted by marshal), `src/shared/packages/pyforge-warden/pixi.toml` (the two `python` lines and the comment at :11-12; ceded by warden), `pixi.lock`, `scripts/target_version_check.py`, `src/shared/packages/pyforge-steward/tests/unit/test_target_version_check_surfaces.py`, `src/platform/uv.lock` (removed), `environment.yaml` (only through `pyforge steward estate reconcile` if the re-lock moves it)
**Spec:** `planning-artifacts/specs/spec-124-3-core-s-the-kit-s-and-steward-s-manifests-state-python-3-14-a-check-holds-every-package-floor-and-the-lock-follows.md`
**Given** eight package `pixi.toml` files say `>=3.12` while every pyproject requires 3.14, `target-version-check` claims every floor and reads none of these files, and a three-line `src/platform/uv.lock` stub from an auto-checkpoint has no reader
**When** this story changes the five manifests it holds, the check reads `[package.host-dependencies] python` and `[package.run-dependencies] python` of every `src/shared/packages/pyforge-*/pixi.toml`, the stub is removed, and the lock moves once through `pixi lock` on an empty cache in a `git clone --shared` scratch clone
**Then** no package manifest keeps a 3.12 floor; the check passes, reads the manifests and fires on a fixture at `>=3.12`; the stub is gone; the lock installs with `--locked` in a fresh clone; every suite passes on the new lock
**And** no PostgreSQL, libpq, psycopg or pgvector pin moves; only the named lines move in the lock's path records; Platform CI's test job passes on the new lock
**Status:** done
