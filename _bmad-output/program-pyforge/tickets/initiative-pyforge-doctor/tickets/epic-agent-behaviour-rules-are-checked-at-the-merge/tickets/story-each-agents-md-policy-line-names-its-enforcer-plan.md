---
title: "86.3: each AGENTS.md Policy line names its enforcer"
type: feature
ticket: 3
created: '2026-12-19'
status: built
story: 86-3-each-agents-md-policy-line-names-its-enforcer
spec: spec-pyforge-doctor
difficulty: 'medium'
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface: ["docs/governance/policy-enforcers.toml", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/policy_enforcers.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/**", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_policy_enforcers.py", "src/shared/packages/pyforge-doctor/tests/**", "scripts/detectors.py", "pixi.toml", "docs/how-to/run-and-understand-detectors.md", "tests/scripts/test_detectors_doctor_sources.py", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md
  - AGENTS.md
  - docs/governance/guild-roster.json
  - scripts/detectors.py
  - src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
warnings: []
---

<intent-contract>

## Intent

**Problem:** AGENTS.md's Policy section holds 15 bullets. The 2026-12-19 audit traced eight to the session hook, two of them in part (the merge rule's `--rebase` and the ledger's `blocked` key are not denied), and seven to no enforcer at all: a capability crossing to B by its mode, never mixing `meta.yaml` and `recipe.yaml`, never writing `done` by hand, `src/platform/` never importing `pyforge.*`, the `maintenance` label with the regenerated `environment.yaml`, the PostgreSQL pin, and new paths fitting the foundry target tree. A Policy line can be added with no enforcer, and nothing says which tier holds each line.

**Approach:** Operator ruling 2026-12-19 (ek), principle P2. A map, `docs/governance/policy-enforcers.toml`, has one row per Policy bullet, keyed by the bullet's text: the enforcers (`hook` with a `session_denials` id, `detector` with a registered detector name, `test` with a test node), or `prose_only` with a written reason, and a `gap` note where an enforcer covers part of the bullet. A doctor source, `policy-enforcers`, reads the bullets of AGENTS.md's `## Policy` section and the map, and fails a bullet with no row, a row whose enforcer does not exist (an id the roster lacks, a detector `scripts/detectors.py` does not register, a test file or function not found), and a row whose bullet AGENTS.md no longer holds, so a reworded bullet moves its row with it. Each of the seven bullets the audit found unenforced is traced again, since the audit traced by name only: an enforcer found is named, else the bullet is `prose_only` with its reason. The line of ruling (er) that steward Story 168.3 adds maps to `prose_only` with the reason that its hook row waits on the operator's patch (Story 168.4), and to that row once it lands. It is registered as a repo-scope row of `detectors-ci`.

Ledger key: `86-3-each-agents-md-policy-line-names-its-enforcer`. Type / Effort / Deps: feature / medium / steward Story 168.3. Lane group: mechanize.

### Living CAP citations

- DOCTOR-CAP-112 (this Story builds it).
- STEWRD-CAP-204 and STEWRD-CAP-205 (the Policy line of ruling (er) and the hook row that enforces it).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe; doctor's sources exit 0, 2 or 130, never 1.
- Work in the Story's own worktree; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Trace each bullet's enforcer by reading the enforcer's own code or test, and cite its path:line in the Result.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`.
- Never add an exemption or a baseline that clears a finding the Story could fix.
- Never edit AGENTS.md in this Story; the map follows the Policy section, never the reverse.

## Acceptance Criteria

1. The source exits 2 on a fixture with a bullet that has no row, a row naming a `session_denials` id the roster lacks, a row naming an unregistered detector, a row naming a missing test node, and a row whose bullet is gone; tests in `test_sources_policy_enforcers.py`, shown failing before the source exists.
2. It exits 0 on the live tree, and the map has exactly one row for each bullet of AGENTS.md's Policy section.
3. Each of the seven bullets the audit found unenforced has an enforcer or a `prose_only` reason, each traced in the Result by path:line.
4. `python scripts/detectors.py --list` shows the source at repo scope and `detectors-ci` runs it.
5. Doctor's two suites and `pyforge-doctor-aggregate-scripts-test` exit 0.
6. DOCTOR-CAP-112's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the fold script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for DOCTOR-CAP-112.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_policy_enforcers.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-aggregate-scripts-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild detectors-ci` -- expected: exit 0

**Manual checks:**
- `lint-types`, `spec-surface-check` and `docs-currency-check` exit 0.

## Result

First-pass build 2026-12-19 on the lane branch `sr-86-3-build` (operator ruling 2026-12-19: build now; tests, reviews, the full
`pr-preflight` and fixes later). Acceptance Criteria 1 to 5 are built and the new tests pass; the full suites of Criterion 5
and `detectors-ci` were not run in full, and Criterion 6's rows were already written (see below).

### What was built

- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/policy_enforcers.py`: the `policy-enforcers` source. It reads the
  bullets of AGENTS.md's `## Policy` section and the map `docs/governance/policy-enforcers.toml`. FAIL `policy-bullet-without-row`,
  `policy-row-without-bullet`, `policy-enforcer-missing` (a hook id the roster lacks, a detector `scripts/detectors.py` does not
  register or no `DETECTOR`-declaring `*_check.py` file names, a test file or function not found), `policy-row-malformed` (a row with
  enforcers and `prose_only`, with neither, with an unknown key or kind, or a second row for one bullet) and `policy-map-unreadable`;
  one OK `policy-enforcers` summary row; no AGENTS.md or no Policy bullet is one `policy-enforcers-unevaluable` WARN.
- Registered as `Source.POLICY_ENFORCERS` (scope `repo`, subject `fleet`, owner `doctor`), dispatched in `sources/__main__.py`, in
  `data/report-schema.json`, in the contract (registry, check-code and input tables), as the pixi task `policy-enforcers-check`, and as
  the `detectors-ci` row `("policy-enforcers", "policy-enforcers-check")` of `scripts/detectors.py`.
  `python scripts/detectors.py --list` prints `repo    policy-enforcers       subject=fleet    owner=doctor`.
- `docs/governance/policy-enforcers.toml`: 16 rows, one for each Policy bullet (the fifteen and ruling (er)'s line), keyed by the bullet's text.
  12 rows name enforcers (18 hook, 4 detector, 1 test references) and 4 are `prose_only`. AGENTS.md is not edited.
- The two doc pages (`docs/how-to/run-and-understand-detectors.md` prose; `docs/how-to/pixi-tasks.md` and `docs/reference/detectors.md`
  regenerated by `docs-pixi-tasks` and `docs-detectors`), steward's station-tests trigger map (the live test's reads, `POLICY_ENFORCERS`),
  and the compiled doctor skill's line anchors (re-anchored in place at 0.1.8: 6 exports moved in `models.py` by 6 lines and `sources/__main__.py` by 4).

### Red first

`pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_policy_enforcers.py -q`
before the source existed: exit 2 (`ImportError: cannot import name 'policy_enforcers'`). After it: 24 passed, exit 0; with the live test
(`test_live_sources_policy_enforcers.py`, 2 tests): 26 passed, exit 0.

### The seven bullets the audit found unenforced, traced by reading the enforcer's own code (path:line)

| Bullet | Result | Trace |
|---|---|---|
| A capability crosses to B by its mode | detector `capability-ledger`, with a `gap` | `sources/capability_ledger.py:502-516` reds a row whose `mode` is not one of rebuild, retire, A-only, B-only; nothing judges that a crossing follows the mode |
| Never mix `meta.yaml` and `recipe.yaml` in one build run | `prose_only` | `build-locally.py` never reads a recipe's format (no `meta.yaml` or `recipe.yaml` in it); `.agents/skills/conda-forge-expert/scripts/recipe_optimizer.py:635-647` (STD-002) judges one recipe folder holding both files, not a build run |
| Never write `done` on a plan by hand | `prose_only` | `_bmad/method/scripts/tickets.py:3784` (`mark`) and `:3107` (the writer of a plan's status) are the sanctioned path; no hook, detector or test reads a status's author |
| `src/platform/` never imports `pyforge.*` | test | `src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py:130`, `test_src_platform_imports_no_pyforge_beyond_the_closed_allowlist`; a `gap` says it allows a closed list and does not judge the `pyforge.core.station_port` route |
| `maintenance` label and regenerated `environment.yaml` | `prose_only` | `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py:1938` labels only the PRs marshal lands; `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:360-365` (`provision --verify`) is run by hand, with no pixi task, workflow or `detectors-ci` row calling it |
| Never raise a `postgresql`/`libpq` pin to 18 | detector `pin_policy_check` | `docs/governance/pin-policy.yaml:169` (`libpq`, `never-move`, CUTOVR-CAP-12) and `:339` (`libpq` `cap: <18`); `scripts/pin_policy_lib.py:333` and `:402-425` (a changed never-move expression is a finding); `scripts/pin_policy_check.py:8` declares it a repo-scope detector |
| New paths fit the foundry target tree | `prose_only` | `docs/foundry/frames/pyforge.frame.md:23` states the rule; no hook, detector or test judges a new path or a package under `src/shared/packages/` |

Found beyond the seven: the implementation-artifacts bullet is also held by detector `bmad-drift` (`sources/factory.py:1623`,
`check_tier_alignment`, FAIL `tracked-impl-artifact`), beside the hook; ruling (er)'s line maps to the hook rows that Story 168.4 landed
(`outside-model-session`, `child-session-spawn`, with `outward-github-write` and `outward-git-push`), so it is not `prose_only`; the merge
bullet's `gap` says `--rebase` is not denied; the ledger bullet's `gap` says no enforcer denies flipping a `blocked` key.

### Acceptance Criteria

1. Built: the unit tests drive a fixture tree through each defect (no row, a hook id the roster lacks, an unregistered detector, a missing
   test file and function, a row whose bullet is gone) and the dispatcher exits 2 on one; shown failing before the source existed.
2. Met: `pixi run --frozen -e pyforge-doctor python -m pyforge.doctor.sources policy-enforcers` exits 0 on the live tree (16 bullets, 16 rows).
3. Met, above.
4. Met: `python scripts/detectors.py --list` shows the source at repo scope; `python scripts/detectors.py --scope repo --json` ran it (rc 0, `pass`).
5. Not run in full. Run once: the new unit and live tests, `test_models.py`, `test_sources_dispatch.py`, `test_sources_registry.py` and
   `tests/meta/test_source_independence.py` (321 passed), doctor's `tests/meta` directory (1875 passed, exit 0),
   `tests/scripts/test_detectors_doctor_sources.py` (52 passed) and steward's `test_station_tests_trigger_map.py` (69 passed). `pyforge-doctor-test`,
   `pyforge-doctor-live-test` and `pyforge-doctor-aggregate-scripts-test` are for the closeout.
6. The capability-ledger row (`mode: B-only`, "never built") and the id-map row for DOCTOR-CAP-112 were already written when the Story was minted;
   `capability-ledger` exits 0 (986 extracts match 986 rows). Moving the row to `rebuild` is the lead's at done, under `modes.md` rule 10, as for DOCTOR-CAP-110 and DOCTOR-CAP-111.

### Left for the closeout

- `detectors-ci` over the repo scope exits 1 on `spec-surface` drift only (33 findings, this Story's new doctor files among them; those and the
  registration files need a `Surface reconcile` line on the doctor memlog and a scoped stamp by the lead; no stamp was run here).
- `pyforge-doctor-test`, `pyforge-doctor-live-test`, `pyforge-doctor-aggregate-scripts-test`, `lint-types` (ruff and mypy were clean on the new source and tests when run by hand),
  `docs-currency-check` and the full `pr-preflight`.

### Review fixes 2026-12-20

An independent review of the first-pass build found two rows that overclaimed their enforcer; the fixes, each under a test that was red first:

- The `postgresql`/`libpq` row and the `implementation-artifacts/` row now carry a `gap` that says what the merge bar does and does not catch:
  `pin_policy_check --check` reds a raised upper bound and passes `>=18` and `18.*` (the never-move diff runs under `estate refresh` only), and
  `bmad-drift` judges the marshal station's `implementation-artifacts/` only (a file force-added under another station's passes).
- A `detector` enforcer must run at the merge bar: a `runtime`-scope `scripts/*_check.py`, a doctor source whose registered scope is not `repo`,
  a source in `_ADVISORY_SOURCES` and a name that is no doctor `Source` each FAIL `policy-enforcer-missing`.
- An AGENTS.md that holds no `- ` bullet under `## Policy` is one FAIL `policy-section-missing` (it was the cannot-evaluate WARN); only an
  AGENTS.md that cannot be read stays that WARN.
- A test node is a module-level function, or a method written directly in a module-level class (it matched any nested function before).
- The capability-crossing row is `prose_only` (the capability-ledger source judges a row's mode, never a crossing); the commit-message row also names
  `tests/scripts/test_commit_msg_hook.py` for the git `commit-msg` hook; the `blocked` row's `gap` says the sync guard reads archived v6 twins.
- The citation above now reads `factory.py:1623`. The live test counts the Policy bullets afresh instead of a typed floor of 16.
