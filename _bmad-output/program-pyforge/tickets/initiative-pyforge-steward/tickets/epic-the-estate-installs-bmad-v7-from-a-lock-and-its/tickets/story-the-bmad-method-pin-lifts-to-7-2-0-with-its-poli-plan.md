---
title: '164.5: The bmad-method pin lifts to 7.2.0 with its policy row, the lock and environment.yaml'
type: chore
ticket: 5
created: '2026-12-11'
status: done
story: 164-5-the-bmad-method-pin-lifts-to-7-2-0-with-its-policy-row-the-lock-and-environment-yaml
spec: spec-pyforge-steward
difficulty: 'low'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["pixi.toml", "pixi.lock", "environment.yaml", "docs/governance/pin-policy.yaml", "docs/reference/library-llms-full.md", "docs/reference/bmad-estate-llms-full.md", "docs/how-to/refresh-the-estate.md", "docs/reference/agent-instruction-notes.md", "src/shared/packages/pyforge-steward/tests/meta/test_bmad_method_pin.py", "_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md", "src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - docs/governance/pin-policy.yaml
  - scripts/pin_policy_lib.py
warnings: []
deferred:
  - summary: >-
      `pin-policy-check` asks only that a capped declaration has a policy row. It does not compare the row's `cap`
      with the declaration's upper bound, so a row left at `<7` under a declaration of `<8` passes.
    evidence: |-
      2026-12-11. Found building Story 164.5. With both `bmad-method` declarations at `>=7.2.1,<8` and the row still
      at `cap: <7`, `pin_policy_check.py --check` exited 0 and `--diff` against the branch point exited 0 with no
      finding. `check_static` (`scripts/pin_policy_lib.py:228`) looks up a row for each declaration that carries a
      cap, a channel or an exact pin and reports only a missing one (`undeclared-hold`). The suite generator stops on
      a floor its cap excludes, and this Story's test holds the equality for `bmad-method` alone. Closes when the
      static check reports a `cap` row whose clause is not the upper bound of each declaration it covers, its test
      shown red first.
    location: scripts/pin_policy_lib.py:228
    severity: low
  - summary: >-
      The how-to page on upgrading BMAD core still says the move to core 7 drops the cap from the suite recipe,
      while Story 164.5 set the cap to below 8 and the generator's dry run writes `>=7.2.1,<8`.
    evidence: |-
      2026-12-11. Found by the review of Story 164.5 (one full review, operator ruling (bx)). The sentence is not
      added by Story 164.5 and the page is outside its Surface; Story 165.1's Surface lists the page. The page's
      `sources:` list neither `pixi.toml` nor the pin policy, so no detector reports it. Closes when the page states
      the cap below 8, in Story 165.1 or before.
    location: docs/how-to/upgrade-bmad-core.md:118
    severity: low
  - summary: >-
      Two marshal sites hold a `bmad-method >=6.11.0` floor that no Story of the move names: the seed templates'
      manifest and the map in its unit test.
    evidence: |-
      2026-12-11. Found building Story 164.5 (`steward upgrade pin-fan-out --package bmad-method --from 6.12.4 --to
      7.2.1` exited 0 and listed both as not moved) and confirmed by its review. Both floors were already below the
      estate's `>=6.12.4` before the move and carry no ceiling, so 7.2.1 satisfies them and nothing is red. The
      second site is `src/shared/packages/pyforge-marshal/tests/unit/test_seed_templates_manifest.py:393`. Closes
      when marshal's lane of the move either lifts both floors to the estate's floor or records why a seeded
      project keeps a lower one.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml:66
    severity: low
  - summary: >-
      No fixture test plants two shapes of the installer-tree stage: no manifest with no environment, and a
      manifest and an environment that agree.
    evidence: |-
      2026-12-11. Found by the re-review of Story 164.5's second build (operator ruling (bx)). Four mutants of
      `_installer_tree_installed_stage` in those two branches survive the three fixture tests, and survive the live
      test on a machine that is not in that shape. The gap is older than Story 164.5. Steward's Dream (the fourth
      2026-12-11 entry) gives the stage's v7 form and the tests that plant no manifest to Story 165.3. Closes when
      a fixture test plants each of the two shapes, in Story 165.3 or before.
    location: src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py:292
    severity: low
  - summary: >-
      The CI `detectors` job cannot run `pin-policy-check`: its `detectors` environment holds no `packaging` module,
      which `scripts/pin_policy_lib.py` imports, so the check prints a traceback as its finding on every run.
    evidence: |-
      2026-12-12. Found by the CI run of wave 1's pull request (#2549, Detectors run 48977926481): `pin_policy_check`
      reads `ModuleNotFoundError: No module named 'packaging'` at `scripts/pin_policy_lib.py:15`. The same line is on
      `main` (Detectors run 48897086365, which concluded success), so Story 164.5 did not cause it. On this tree the
      check exits 0 when run in `pyforge-guild`, which holds the module. Closes when the `detectors` environment of
      `pixi.toml` carries `packaging`, with the lock and `environment.yaml`, or the check answers "could not run" by
      name, and the CI line reads pass.
    location: scripts/pin_policy_lib.py:15
    severity: low
---

<intent-contract>

## Intent

**Problem:** `pixi.toml` declares `bmad-method >=6.12.4,<7` at two sites, the `python` feature and the `local-recipes` feature, and `docs/governance/pin-policy.yaml` holds the package in those two features as a `cap` below 7 "until the change that moves the estate to BMAD core 7 lifts the cap" (Story 100.8). conda-forge publishes 7.1.0, 7.2.0 and 7.2.1. While the cap stands no environment can install the v7 installer, so Story 164.1 cannot install v7's skills with the package the lock names. The operator ruled that the move lifts the cap and that the pin then carries a ceiling below 8 (ruling 2026-12-07 (ac), 'Yes, cap below 8 (Recommended)'), and on 2026-12-11 that the move targets 7.2.1 (ruling (by)).

**Approach:** Both declarations read `>=7.2.1,<8`, with their comments brought current. In the same change the policy row becomes a `cap` hold below 8 with this Story as its authority. `pixi.lock` is solved again by `pixi lock` alone, run with the pixi version the workspace pins, and its records are compared with the branch point's for every environment and platform. `environment.yaml` is the exporter's output. The two `bmad-method` rows of the library catalog follow the declarations. A test in the live-tree half of steward's suite holds the two declarations, the policy row and the lock together, and steward's oracle map gives STEWRD-CAP-196 its own row for it. Nothing is installed: no Skills CLI run, no setup, no `steward estate realize`.

Ledger key: `164-5-the-bmad-method-pin-lifts-to-7-2-0-with-its-policy-row-the-lock-and-environment-yaml`. Type / Effort / Deps: chore / S / S-164.8 (done). Flag: none (a chore: a pin and its registry row).

### Readings this Story makes

- **The heading says 7.2.0 and the target is 7.2.1.** The Story's heading keeps the text it was minted with, since its ledger key and this file's name are derived from it. Its body, amended for ruling (by), states the target: the floor is 7.2.1 and the range is `>=7.2.1,<8`.
- **Which environments.** "Every environment that composes the `python` feature" is every entry of `[environments]` whose feature list names `python`. Each is judged on every platform the lock holds for it: some lock fewer than three (`osx` and `win` lock one platform each, `gcloud` two, `pyforge-foundry-full-stack` one). The three platforms the Story names must each be held by at least one of them.
- **What "reports the one move as declared" means.** `pin_policy_check.py --diff <base>` reports a move the policy does not allow: a lost cap, a lowered floor, a flattened channel table, a changed `never-move` expression. This move raises the floor and keeps a ceiling, so the check prints no finding and exits 0, and `git diff <base> -- pixi.toml` shows the two declaration lines and no other dependency line. The static check asks only that a capped declaration has a row; whether the row's clause equals the declaration's ceiling is held by this Story's test for `bmad-method`.
- **The lock's writer.** The lock is written with pixi 0.85.0, the version every workflow pins (`pixi exec --spec pixi=0.85.0 pixi lock`), not with the newer pixi on this machine. It is still `pixi lock` alone.
- **The generator of `environment.yaml`.** It is `pixi project export conda-environment -e build`, the exporter `steward estate reconcile` wraps. Reconcile is not run here: it also appends memlog events and stamps the spec-surface baseline, which the lead session writes for a wave.
- **A lasting test, not a snapshot.** The test holds what stays true after a later move inside 7.x: two declarations with one clause, a floor of 7.2.1 or above, a ceiling below 8, a policy row with the same ceiling and this Story as its authority, and one locked version inside the declared range on every platform. That the locked version is 7.2.1 today is AC4's to show.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-196 (a BMAD move on v7 is a change of pinned refs): this Story builds the pin and its policy row, the first clause of its success; the upgrade duty, prove-landed, realize and provisioning are Stories 165.1 to 165.3's. Its success names `>=7.2.0,<8`; ruling (by) moved the floor to 7.2.1, and the text takes the new target through a render the operator approves (the station Dream's last entry).
- spec-pyforge-steward STEWRD-CAP-167 (the pin policy declares every held package once), realized with no text change here; its BMAD table is Story 165.2's. No AD moves.

## Boundaries & Constraints

**Always:**
- Write the test first and show it red.
- Change the declarations and the policy row in one commit, so no commit holds a ceiling the policy does not declare.
- Write `pixi.lock` only with the pixi version the workspace pins, and compare its records with the branch point's for every environment and platform before committing it.
- Regenerate `environment.yaml` with the real exporter, never by hand.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never run `pixi add`, `pixi update` or `pixi upgrade`, and never lower or hold another pin to make the solve pass.
- Never run `steward estate realize`, a BMAD install, the Skills CLI or setup (Stories 164.1 and 164.2).
- Never change a file under `_bmad/`, `.claude/skills/`, `.agents/` or `recipes/`: the suite recipe's generated block is Story 164.6's.
- Never weaken a test of another lane that fails because the tree is 6.x while the pin is 7.x; name the lane and the Story that repairs it.
- Never edit a ledger, `epics.md`, a `SPEC.md`, a memlog or the spec-surface baseline: the lead session reconciles those for the wave.

## Acceptance Criteria

**Given** `pixi.toml` reads `bmad-method >=6.12.4,<7` at two sites, in the `python` feature and in the `local-recipes` feature; the pin policy holds the package in those two features as a `cap` below 7; and conda-forge publishes 7.1.0, 7.2.0 and 7.2.1
**When** both sites read `>=7.2.1,<8` (operator ruling 2026-12-11 (by)), the policy row is a `cap` hold below 8 (operator ruling 2026-12-07 (ac): 'Yes, cap below 8 (Recommended)') with this Story as its authority, the lock is solved again by `pixi lock`, and `environment.yaml` is regenerated
**Then** `pixi lock --check` passes; `pin_policy_check.py` exits 0 and, under `--diff` against the branch point, reports the one move as declared; the locked `bmad-method` is 7.2.1 on linux-64, osx-arm64-min and win-64 in every environment that composes the `python` feature; `bmad-method --help` exits 0 in `pyforge-guild`; no other package's version moves except what the solver needs for this one, each named in the Story's evidence
**And** `steward estate realize` is not run; both halves of steward's suite pass in `pyforge-steward` and `pin_policy_check.py` exits 0; the evidence names each other lane still red and the Story named to repair it

The base of each comparison is the merge base of this branch and the execution branch (`f0da0684c5`). The wave's branch, which this Story's branch was cut from at `860384056f`, adds one commit over it, and that commit changes only `epics.md` and the station Dream:

```bash
BASE="$(git merge-base HEAD refs/remotes/origin/bmad-v7-execution-2026-12-11)"
```

- **AC1 — The Story's test passes, and failed before the change.** Expected: exit 0; exit 1 on the tree before the change (shown red in the Result).

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest -q -p no:cacheprovider src/shared/packages/pyforge-steward/tests/meta/test_bmad_method_pin.py
  ```

- **AC2 — The lock is current.** Expected: exit 0.

  ```bash
  pixi exec --spec pixi=0.85.0 pixi lock --check
  ```

- **AC3 — The policy declares the move, statically and against the base.** Expected: both exit 0, the second with no finding; the third prints the two declaration lines of each side and nothing else.

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/pin_policy_check.py --check
  pixi run --frozen -e pyforge-guild python scripts/pin_policy_check.py --diff "$BASE"
  git diff -U0 "$BASE" -- pixi.toml | grep -E '^[+-][^+-]' | cut -c1-60
  ```

- **AC4 — Every environment that composes `python` locks 7.2.1 on every platform it locks.** Expected: exit 0, one line per environment and platform.

  ```bash
  pixi run --frozen -e pyforge-steward python -c "
  import re, sys, tomllib, yaml
  envs = tomllib.load(open('pixi.toml', 'rb'))['environments']
  want = sorted(n for n, e in envs.items() if 'python' in (e['features'] if isinstance(e, dict) else e))
  lock = yaml.safe_load(open('pixi.lock', encoding='utf-8').read().split('\npackages:\n', 1)[0])['environments']
  bad, seen = [], set()
  for name in want:
      for plat, pkgs in lock[name]['packages'].items():
          hits = [u.rsplit('/', 1)[1] for u in (p.get('conda', '') for p in pkgs) if re.search(r'/bmad-method-\d', u)]
          print(f'{name:28} {plat:14} {hits}')
          seen.add(plat)
          if len(hits) != 1 or not hits[0].startswith('bmad-method-7.2.1-'):
              bad.append((name, plat, hits))
  sys.exit(1 if bad or not want or seen != {'linux-64', 'osx-arm64-min', 'win-64'} else 0)"
  ```

- **AC5 — The installed package runs.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild bmad-method --help
  ```

- **AC6 — `environment.yaml` is the exporter's output and carries the new clause.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys; out=subprocess.run(['pixi','project','export','conda-environment','-e','build'],capture_output=True,text=True); cur=open('environment.yaml',encoding='utf-8').read(); sys.exit(0 if out.returncode==0 and out.stdout==cur and '- bmad-method >=7.2.1,<8\n' in cur else 1)"
  ```

- **AC7 — The library catalog follows the declarations.** Expected: both exit 0; the second prints two rows.

  ```bash
  pixi run --frozen -e pyforge-guild llms-full-check
  grep -n '^- \*\*bmad-method\*\* (>=7.2.1,<8)' docs/reference/library-llms-full.md
  ```

- **AC8 — No record but `bmad-method`'s moved, in any environment or platform.** Expected: exit 0. With every `bmad-method` record's version and build masked, the lock's `environments:` block equals the base's line for line; the only records one lock names and the other does not are `bmad-method`'s; and a record both locks name has the same body, but for the `source` qualifier of a purl line, which `pixi lock` rewrites from its name mapping. It prints each record that differs.

  ```bash
  python3 -c "
  import re, subprocess, sys
  base = subprocess.run(['git', 'merge-base', 'HEAD', 'refs/remotes/origin/bmad-v7-execution-2026-12-11'], capture_output=True, text=True, check=True).stdout.strip()
  old = subprocess.run(['git', 'show', base + ':pixi.lock'], capture_output=True, text=True, check=True).stdout
  new = open('pixi.lock', encoding='utf-8').read()
  mask = lambda t: re.sub(r'/bmad-method-\d[^/\s]*\.conda', '/bmad-method-X.conda', t)
  head = lambda t: mask(t.split('\npackages:\n', 1)[0])
  recs = lambda t: {c.split('\n', 1)[0]: c for c in re.split(r'(?m)^(?=- (?:conda|pypi): )', t.split('\npackages:\n', 1)[1]) if c.strip()}
  quiet = lambda body: re.sub(r'(?m)^(  - pkg:[^?\s]+[?]source=)\S+', r'\1X', body)
  o, n = recs(old), recs(new)
  moved = sorted(set(o) ^ set(n))
  changed = sorted(k for k in set(o) & set(n) if o[k] != n[k])
  print('\n'.join(moved + ['purl source only: ' + k for k in changed]))
  sys.exit(0 if head(old) == head(new) and all('/bmad-method-' in k for k in moved) and all(quiet(o[k]) == quiet(n[k]) for k in changed) else 1)"
  ```

- **AC9 — Steward's suite passes.** Expected: each exits 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

- **AC10 — No installer-owned tree and no recipe changed.** Expected: exit 0.

  ```bash
  git diff --quiet "$BASE" -- _bmad .claude/skills .agents recipes
  ```

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-196 (the pin and its row) and STEWRD-CAP-167 (realized); FR-70; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the entry of 2026-12-11 "The move targets 7.2.1, lands in waves, and its Stories before the cutover are released" (rulings (by), (bz) and (ca)), and the entries of 2026-12-06 and 2026-12-07 that decompose the move and record ruling (ac).
- Epic: Epic 164, wave 1 of the execution branch (`bmad-v7-wave-1-2026-12-11`); this Story's branch is `v7-w1-s164-5`, cut from the wave's branch at `860384056f`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)': both halves of steward's suite and `pin_policy_check.py`, with each other lane left red named beside the Story that repairs it.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built 2026-12-11 on `refs/heads/v7-w1-s164-5`, cut from the wave's branch at `860384056f`. This session built the Story and did not review it.

- **Red first.** On the untouched tree the Story's test exited 1, `3 failed`: `the declarations' ceiling is <7, not <8 (operator ruling (ac))`; `assert '<7' == '<8'` on the policy row; `the locked bmad-method (6, 12, 4) is below 7.2.1 (operator ruling (by))`. The lock test's first draft passed on the untouched tree, because it read the range from the declarations alone; it now also holds the Story's floor, and ran red before the change. `llms-full-check` exited 1 before the catalog rows moved: `bmad-method: catalog says (>=6.12.4,<7) but pixi.toml pins >=7.2.1,<8`.
- **Green.** AC1 exits 0, `3 passed`.
- **One mutation pass**, on a scratch copy of the manifest, the policy, the lock and the test: eleven mutants, none survived. One declaration back at `>=6.12.4,<7`; both with a ceiling below 9; both with a floor of 7.2.0; a third declaration in another feature; the row's cap back at `<7`; its authority naming Story 100.8; its features without `python`; its `until` not naming core 8; the branch point's lock; one environment's record back at 6.12.4; one environment's record removed. Each turned its own test red.
- **AC2.** `pixi exec --spec pixi=0.85.0 pixi lock --check` exits 0. This machine's pixi 0.86.0 also exits 0 on `pixi lock --check`.
- **AC3.** `pin_policy_check.py --check` exits 0; its 19 lines are `until-unknown` warnings and none names `bmad-method`. `--diff` against the base exits 0 and prints nothing. The `pixi.toml` diff is the two declaration lines, each from `>=6.12.4,<7` to `>=7.2.1,<8`.
- **AC4.** Exit 0 over 35 pairs of environment and platform, in the 14 environments that compose `python` (`build`, `cfe`, `default`, `gcloud`, `grayskull`, `linux`, `local-recipes`, `osx`, `pyforge-ci`, `pyforge-foundry-full`, `pyforge-foundry-full-stack`, `pyforge-guild`, `vuln-db`, `win`): `bmad-method-7.2.1-hb68f8a3_0` on linux-64 and osx-arm64-min, `bmad-method-7.2.1-h3ae0c29_0` on win-64.
- **AC5.** `bmad-method --help` exits 0 in `pyforge-guild` (`bmad-method [install|update|status] [flags]`); `bmad-method --version` prints `7.2.1`.
- **AC6, AC7, AC10.** Each exits 0. The exporter's output differs from the base's `environment.yaml` in one line, `- bmad-method >=7.2.1,<8`.
- **AC8, and what else the solve changed.** `pixi exec --spec pixi=0.85.0 pixi lock` exited 0. No other package's version, build or hash moved, so the Story names no package the solver needed. The lock holds 3145 records on each side: the two 6.12.4 records left and the two 7.2.1 records came. One environment outside the 14 moved with them, `bmad-suite-full` on linux-64: it gets the package through `bmad-suite` and shares the `estate` solve-group, which makes 36 pairs in all. Two records the locks share differ in one line each, the `source` qualifier of a purl, `compressed-mapping` before and `hash-mapping` now: `openai-3.63.0-pyh5ded981_0` and win-64's `regex-2026.11.25-py314hccb96ef_0`. `pixi lock` writes that qualifier from its name mapping; version, build, hash and the purl's name are the same. AC8 first compared record names only; it now compares each record's body, exits 1 on a planted change of a size, a version, a purl's name or an environment's list, and prints those two records.
- **What the 7.2.1 package is**, read from the lock and from the installed `pyforge-guild`: its conda `depends` are `nodejs`, `uv >=0.13.4` and `__unix` or `__win` (6.12.4's were `nodejs >=20`); its license reads `MIT AND Apache-2.0 AND ISC AND BlueOak-1.0.0` (6.12.4's read `MIT`); it ships `bin/bmad-method` and no `bmad`; it carries no skill sources. The Skills CLI is not a conda dependency. It is the npm package `skills` 1.9.1, pinned exactly in the package's `package.json` and bundled under `lib/node_modules/bmad-method/node_modules/skills`, so `pixi.lock` fixes it through the record's hash and names no Skills CLI version.
- **AC9, with one exception.** `pyforge-steward-live-test` exits 0 (2124 passed, 4 skipped; 74 passed). `pyforge-steward-test` exits 0 (2735 passed, 4 skipped; 33 passed) where no installed environment holds `bmad-method`, which is the shape of the station-tests job: `pyforge-steward` does not compose `python`. Where an installed environment holds 7.2.1, as `pyforge-guild` does here for AC5, it exits 1 on one test, `tests/unit/test_suite_pipeline_truth.py::test_installer_tree_installed_stage_live_repo_is_a_noop_today` (1 failed, 2734 passed): `applied 6.12.4 / env 7.2.1 -- core-applied-env-drift`. The test reads `_bmad/_config/manifest.yaml`, which says 6.12.4, beside the newest `bmad-method` in any `.pixi/envs/*/conda-meta`, and asserts they agree. It fails because the tree is 6.x while the pin is 7.x, so round 1 did not change it; round 2, below, did. Story 164.2 does not repair the stage: the review measured that removing the 6.x manifest only moves the red to checkouts that have no environment holding the package (no manifest and no environment gives `probe returned nothing`). Story 165.3 owns the stage's v7 form and the tests that plant no manifest.
- **Other lanes red or warning after this change, and the Story that repairs each.**
  - doctor's `spec-surface` source exits 2 with eight drift lines on the committed tree (`c916a6d76a`): `spec-pyforge-steward` (`docs/governance/pin-policy.yaml`, `pixi.lock`, this Story's test), `spec-pyforge-marshal` (`docs/reference/library-llms-full.md`, `environment.yaml`), `spec-pyforge-core` (`pixi.toml`), `spec-pyforge-doctor` (`docs/how-to/refresh-the-estate.md`) and `spec-pyforge-scribe` (`docs/reference/agent-instruction-notes.md`). The lead session reconciles the Specs and stamps them for the wave.
  - doctor's `deferred-work` source exits 2 with `spec-frontmatter-only-deferral`: this story spec's one deferral has no row yet in steward's deferred-work ledger. `python scripts/deferred_work_intake.py --fix` writes the row; a build session changes its story spec and no ledger, so the row is left to the lead session with the wave's other ledger work.
  - doctor's `bmad-method-version-drift` source exits 0 with a new warning, `installed bmad-method 6.12.4 is behind pixi.toml's declared floor >=7.2.1`. Story 164.2 moves the tree; doctor's Story 83.9 makes the check read the skills lock and the module records.
  - doctor's `bmad-drift` source exits 0 with `pixi-env-matrix-stale`: the measured environment matrix in `docs/dreams/pyforge-unifying-strategy.md` is older than `pixi.lock`. Its remedy writes a Dream, which is the lead session's.
  - `recipes/bmad-suite/recipe.yaml` still reads `bmad-method >=6.12.4,<7`. No test or detector reds on it; a dry run of the suite generator against this lock shows `6.12.4 -> 7.2.1 [lock-move]` under `<8`. Story 164.6 regenerates it. `docs/how-to/upgrade-bmad-core.md:118` quotes that clause and says the move to core 7 drops the cap from the recipe; the move sets one below 8 instead. Story 164.6 changes the recipe and Story 165.1 rewrites the page.
  - `steward upgrade pin-fan-out --package bmad-method --from 6.12.4 --to 7.2.1` exits 0 and reports two sites of marshal's that did not move, both at `>=6.11.0`: the seed manifest (`pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml`) and the map in `tests/unit/test_seed_templates_manifest.py`. Steward never edits them. Both are floors with no ceiling, so 7.2.1 satisfies them; no Story of the move names that floor.
- **Run and green after the change.** Both halves of doctor's suite and both halves of marshal's, each in its own environment; scribe's `test_catalog_bmad_estate.py`; `tests/packaging`; the six `tests/scripts` modules that read the pin or the policy; the seven conda-forge-expert test modules that read the suite or the core pin; `lint-types`; and the script detectors `lock_parity_check`, `pixi_version_check`, `target_version_check`, `solve_group_edge_check`, `realization_register_check`, `platform_ci_test_requirements_check`, `governance_currency_check`, `mason_cfe_surface_check`, `cfe_rebuild_guard_check`, `tea_playwright_check` and `upstream_todos_check`. `pr-preflight`, `detectors-ci` and the other stations' suites were not run here.
- **Knock-on files.** `bmad-estate-check` exited 1 on the `pins` and `suite` sections, so `docs/reference/bmad-estate-llms-full.md` was regenerated by `scribe catalog bmad-estate --write`, and the check exits 0. Two authored pages list a changed file under `sources:` and carried an earlier date: `docs/how-to/refresh-the-estate.md` (the pin policy) and `docs/reference/agent-instruction-notes.md` (the library catalog). Each was read against the change, needed no text change, and its `verified` date moved. No page lists either of them as a source, and doctor's `docs-currency` source exits 0 on the committed tree. The oracle map gives STEWRD-CAP-196 its own row, which splits the `STEWRD-CAP-191..STEWRD-CAP-198` row in three; a Story of the same wave that fills another of those rows will meet it at the merge.
- **Not done here, by the brief.** `steward estate realize`, a BMAD install, the Skills CLI and setup were not run. No ledger, `epics.md`, `SPEC.md`, memlog, baseline, roadmap, map or Dream was edited: this Story's ledger key and its `**Status:**` line still read `blocked` on this branch, and STEWRD-CAP-196's success text still names `>=7.2.0,<8`.
- **Round 2 (2026-12-11): the one live-tree test follows the tree's two reads.** The lead session decided it under operator ruling (cd) (the station Dream's last entry): the test no longer asserts that the applied tree and the installed environment agree. `test_installer_tree_installed_stage_live_repo_is_a_noop_today` is now `test_installer_tree_installed_stage_live_repo_follows_the_trees_two_reads`, still a live test of this repository's real manifest and real conda-meta records, with no skip, no expected failure, no switch, and `suite.py` unchanged. It reads the two inputs with `read_applied_core_version` and `read_installed_version`, runs `_installer_tree_installed_stage`, and asserts the stage that follows, as the helper's contract and the fixture tests above it state it: both present and different, the applied version with `ok` true and the detail exactly `applied <applied> / env <env> -- core-applied-env-drift`; both equal or only one present, that version with `ok` true and no detail; neither present, `ok` false with the detail `probe returned nothing`. The drift shape keeps `ok` true because the helper reports a disagreement in its `detail`, not by failing the stage (the existing fixture test `applied_wins_on_disagreement` holds that), so the test asserts that and not a failed stage.
  - **Red first.** In this worktree, with `pyforge-guild` installed (`bmad-method --version` prints 7.2.1), the test as round 1 left it exited 1: `assert 'applied 6.12.4 / env 7.2.1 -- core-applied-env-drift' is None`, `1 failed, 21 deselected`.
  - **Green.** The same `-k` run under the new name exits 0 (`1 passed, 21 deselected`) on that tree, which is the drift shape; the whole file exits 0 (`22 passed`).
  - **Every shape, and nine mutations.** The committed test function was run against five planted trees (the manifest at 6.12.4 beside an environment at 6.12.4, at 7.2.1, or none; no manifest beside an environment at 7.2.1, or none), by pointing `pyforge.steward.suite.repo_root` at each, and against this worktree. On the unmutated helper all six passed. On nine mutants of `_installer_tree_installed_stage`, each in a scratch copy of the package put first on `PYTHONPATH` (the tracked `suite.py` was not touched), each failed in at least one shape: the drift branch returns `ok` false (drift, live); the drift branch drops its detail (drift, live); the environment read ignored (drift, environment only, live); the applied read ignored (drift, manifest only, live); the drift branch returns the environment's version (drift, live); a missing manifest returns `ok` true even when no environment is there either (neither); agreeing reads carry a detail (equal, manifest only); the sentinel reworded (drift, live); an absent environment counted as drift (manifest only).
  - **Bar.** `pyforge-steward-test` exits 0 (2735 passed, 4 skipped; 33 passed) and `pyforge-steward-live-test` exits 0 (2124 passed, 4 skipped; 74 passed), both with `pyforge-guild` installed at 7.2.1 in this worktree, which is the run that was red in round 1. `lint-types` exits 0.
  - **The drift is still reported where an operator reads it:** `steward suite pipeline-truth` and doctor's version-drift check. Story 165.3 still owns the stage's v7 form.

## Spec Change Log

- 2026-12-11: minted on branch `v7-w1-s164-5` from the Story's text in `epics.md` as amended for ruling (by), released by ruling (ca), 'Release all three (Recommended)'. Status `draft`.
- 2026-12-11: `ready-for-dev`. The readings and each acceptance command were settled against the tree; the base is the merge base with the execution branch.
- 2026-12-11: `in-progress`. The test first and red, then the declarations, the policy row, the lock, `environment.yaml` and the catalog rows.
- 2026-12-11: AC8 now compares each record's body, after the lock's diff showed the purl qualifier of two other records changed. `surface` gained the estate catalog and the two pages whose `verified` date moved. One deferral recorded: the pin-policy check does not compare a `cap` row's clause with the declaration.
- 2026-12-11: `in-review`. Handed back to the lead session with one exception to AC9 named in the Result: a pipeline-truth test fails where an installed environment holds `bmad-method` 7.2.1, until Story 164.2 removes the 6.x manifest.
- 2026-12-11: the Result names what doctor's sources report on the committed tree `c916a6d76a`: eight spec-surface lines, the deferral's missing ledger row, and a current docs shelf.
- 2026-12-11: round 2, `in-review`. The Story's one live-tree test of the installer-tree stage asserts the stage that follows from the tree's two reads; the Result's AC9 sentence on what Story 164.2 repairs is corrected, and the round 2 paragraph holds the evidence.
- **Reviews and `done`.** The one full review, on Sonnet and in a separate session (operator ruling (bx)), passed the first build with nothing that sends the Story back: its own comparison of all 3,181 lock records found only the `bmad-method` records moved, `environment.yaml` equals the exporter's output, and the pin test fails on the base tree. It measured that the live test of the installer-tree stage followed which environments a checkout has installed, so the lead session, under operator ruling (cd), added that test to this Story's Surface (steward's Dream, the fourth 2026-12-11 entry). The second build, in its own session, made that test follow the tree's two reads; its separate re-review, the budget's one, passed it with nothing that sends the Story back: the committed test passed 17 planted install shapes on the unchanged helper, and every mutant of the helper's combine step failed the test in the shape that exercises it. The lead session moved the renamed test's key in `tests/durations/pyforge-steward.json`, the re-review's first deferred finding, in the same commit as `done`. The lanes merged into the wave's branch as `f6a4cc87bf` and `62cd4e7197`. The review's other findings are this story spec's `deferred:` entries and the steward deferred-work ledger's rows; the suite recipe's `<7` clause is Story 164.6's own work. The lead session wrote `done` in the wave's pull request, before it merged, through the worktree's own feed on 2026-12-11.

## Criteria from v6 epics.md (Story 164.5)

As the operator who ruled that the change which moves the estate to v7 lifts the cap,
I want the `bmad-method` pin, its policy row, the lock and `environment.yaml` moved together on the execution branch,
So that the conda package the estate installs is the v7 installer in the same change that installs v7's skills.

**Type:** chore • **Effort:** S • **Deps:** S-164.8 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-196 (the pin and its row) and spec-pyforge-steward STEWRD-CAP-167 (realized; its BMAD table is amended by Story 165.2); FR-70; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `pixi.toml` (the two `bmad-method` declarations and their comments), `pixi.lock`, `environment.yaml`, `docs/governance/pin-policy.yaml`, `docs/reference/library-llms-full.md` (if its floor row moves), `tests/packaging/test_bmad_suite_full_feature.py` (if it pins the floor), `src/shared/packages/pyforge-steward/tests/meta/test_bmad_method_pin.py` (new), `src/shared/packages/pyforge-steward/tests/unit/test_suite_pipeline_truth.py` (its one live-tree test of the installer-tree stage)
**Given** `pixi.toml` reads `bmad-method >=6.12.4,<7` at two sites, in the `python` feature and in the `local-recipes` feature; the pin policy holds the package in those two features as a `cap` below 7 "until the change that moves the estate to BMAD core 7 lifts the cap"; conda-forge publishes 7.1.0, 7.2.0 and 7.2.1; and the 7.2.1 package is the installer alone, with `nodejs` and `uv` as its conda dependencies and the Skills CLI inside it as the npm package `skills` 1.9.1 (the snapshot's section 14.4, written of 7.2.0; the two packages declare the same dependencies; the third 2026-12-11 Dream entry holds what Story 164.5's lane measured)
**When** both sites read `>=7.2.1,<8` (operator ruling 2026-12-11 (by): "bmad-method 7.2.1 is available now - we should just upgrade to that"; the heading keeps the text it was minted with, since the ledger key is derived from it), the policy row is a `cap` hold below 8 (operator ruling 2026-12-07 (ac): 'Yes, cap below 8 (Recommended)') with this Story as its authority, the lock is solved again by `pixi lock`, and `environment.yaml` is regenerated
**Then** `pixi lock --check` passes; `pin_policy_check.py` exits 0 and, under `--diff` against the branch point, reports the one move as declared; the locked `bmad-method` is 7.2.1 on linux-64, osx-arm64-min and win-64 in every environment that composes the `python` feature; `bmad-method --help` exits 0 in `pyforge-guild`; no other package's version moves except what the solver needs for this one, each named in the Story's evidence
**And** doctor's version-drift check reads a 7.x pin over a 6.x tree as drift from this Story until Story 164.2, and doctor's Story 83.9 points it at the lock; `steward estate realize` is not run; by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and `pin_policy_check.py` exits 0, and its evidence names each other lane still red and the Story named to repair it; the one known now is doctor's version-drift check; steward's own live-tree test of the installer-tree stage assumed that the applied tree and the installed environment agree, so its verdict followed which environments a checkout has installed, and this Story makes it assert the stage that follows from the tree's two reads in every install shape, with no skip, no expected failure and no change to `suite.py` (the fourth 2026-12-11 Dream entry, a decision of the lead session under operator ruling (cd), 'Pre-approve, keep final gate (Recommended)'); the drift stays reported by `steward suite pipeline-truth` and by doctor's version-drift check, and Story 165.3 still owns the stage's v7 form
**Status:** done (released by the operator on 2026-12-11)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-69` (FR-70). Restored on the evidence of `archive-v6/epics.md` line 11782, the archived Story 164.5's `**FR/AD:**` field: spec-pyforge-steward CAP-196 (the pin and its row) and spec-pyforge-steward CAP-167 (realized; its BMAD table is amended by Story 165.2); F
