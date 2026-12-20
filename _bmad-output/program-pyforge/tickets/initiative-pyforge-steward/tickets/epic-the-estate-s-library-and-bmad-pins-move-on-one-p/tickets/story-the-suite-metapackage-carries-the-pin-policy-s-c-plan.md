---
title: '100.15: The suite metapackage carries the pin policy''s cap and passes its own test'
type: bugfix
ticket: 15
created: '2026-12-06'
status: done
story: 100-15-the-suite-metapackage-carries-the-pin-policy-s-cap-and-passes-its-own-test
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.claude/skills/conda-forge-expert/scripts/bmad_suite_metapackage.py'
  - '.claude/skills/conda-forge-expert/scripts/build_bmad_suite.py'
  - '.claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_cap.py'
  - '.claude/skills/conda-forge-expert/tests/unit/test_build_bmad_suite.py'
  - '.claude/skills/conda-forge-expert/**'
  - 'recipes/bmad-suite/recipe.yaml'
  - 'recipes/bmad-method/recipe.yaml'
  - 'recipes/bmad-loop/recipe.yaml'
  - 'recipes/bmad-module-skill-forge/recipe.yaml'
  - 'docs/how-to/upgrade-bmad-core.md'
  - 'docs/map.yaml'
  - 'docs/reference/roadmap.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-100-13-the-suite-generator-takes-its-moves-from-the-lock-and-never-raises-a-held-package.md'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-100-15-the-suite-metapackage-carries-the-pin-policy-s-cap-and-passes-its-own-test.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/governance/pin-policy.yaml
  - .claude/skills/conda-forge-expert/SKILL.md
  - .claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_lock_diff.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-library-and-bmad-pins-move-on-one-p/tickets/story-the-suite-generator-takes-its-moves-from-the-loc-plan.md
warnings: []
deferred:
  - summary: >-
      Of the five `noarch_platforms` the suite recipe lists, only linux-64 was built and tested for bmad-suite 2026.12.6
      and its three moved members; osx-64, osx-arm64, linux-aarch64 and win-64 are unbuilt.
    evidence: |-
      2026-12-06. Story 100.15 built the chain locally on linux-64 only (`pixi run -e cfe build-bmad-suite`,
      rattler-build 0.81.0) and tested the metapackage there against conda-forge and SelfExplainML. No CI job builds a
      recipe on a pull request: `.github/workflows/test-linux.yml`, `test-macos.yml`, `test-windows.yml` and
      `test-all.yml` start by `workflow_dispatch` or `workflow_call` only. Closes when a hand-run of those workflows
      builds and tests `recipes/bmad-suite` on its five listed platforms (linux-64, linux-aarch64, osx-64, osx-arm64,
      win-64), and each moved member on the platforms its own `conda-forge.yml` lists (`recipes/bmad-method` two,
      `recipes/bmad-loop` six, `recipes/bmad-module-skill-forge` built per platform). `test-all.yml` passes
      `architecture: 'linux-64'` to `test-linux.yml`, so linux-aarch64 needs `test-linux.yml` dispatched with
      `architecture: linux-aarch64` or `both`; bmad-loop's `linux_ppc64le` has no workflow here and is outside this
      row. Starting the hand-run workflows is the operator's act.
    location: recipes/bmad-suite/conda-forge.yml:7
    severity: low
  - summary: >-
      The estate's `estate` solve-group cannot take bmad-suite 2026.12.6: it requires `bmad-loop >=0.13.2`, while
      `pyforge-marshal` requires `bmad-loop >=0.11.0,<0.13`, so `bmad-suite-full` stays on the published 2026.9.26.
    evidence: |-
      2026-12-06. `pixi lock --dry-run` on a `git archive` copy of `d01584aa9d`, with `bmad-suite >=2026.12.6` pinned to
      a local channel holding the built package, exits 1: "failed to solve requirements of environment 'estate' for
      platform 'linux-64'"; "pyforge-marshal 0.1.0 would require bmad-loop >=0.11.0,<0.13"; "bmad-suite 2026.12.6 would
      require bmad-loop >=0.13.2". The suite floor `bmad-loop >=0.13.2` predates PR #2518. The cause: the generator
      takes a member's locked version as the highest any environment of the lock holds, and the `local-recipes`
      environment, outside solve-group `estate`, locks bmad-loop 0.13.2 while every `estate` environment locks 0.12.0;
      the same can happen for any member `local-recipes` takes past a cap the `estate` group holds. Closes when marshal verifies
      bmad-loop 0.13.2 and widens its cap below 0.14 (marshal's own Story, as `DW-marshal-bmad-loop-0-12-cap-2026-09-26`
      did for 0.12), the operator uploads bmad-suite 2026.12.6 to SelfExplainML, and the `bmad-suite-full` floor then
      moves through the lock; or when the suite's floor for a member the `estate` group caps is taken from that group's
      lock, which is a change to the generator (a conda-forge-expert script a steward Story changes, under CAP-26).
    location: src/shared/packages/pyforge-marshal/pyproject.toml:37
    severity: medium
  - summary: >-
      conda-forge's `bmad-loop` 0.13.2 dropped `textual`, `tomlkit`, `pyte`, `rich` and `httpx` from its run
      requirements while upstream's pyproject at v0.13.2 still declares the `tui` and `opencode` extras; the in-repo
      recipe keeps them.
    evidence: |-
      2026-12-06. Feedstock commit `dc16cc7385` on `conda-forge/bmad-loop-feedstock` (the autotick bot's PR #5, "updated
      v0.13.2") removes the five; upstream `pyproject.toml` at tag v0.13.2 declares `tui = [textual>=8.0,<9,
      tomlkit>=0.13, pyte>=0.8.2, rich>=14.2]` and `opencode = [httpx>=0.28]`. A conda-forge install of bmad-loop 0.13.2
      has no TUI dependencies. The feedstock's `conda-forge.yml` sets `bot: inspection: update-grayskull` and
      `run_deps_from_wheel: true`, so each autotick update rebuilds the run list from the wheel's base requirements,
      which is how they went; `recipes/bmad-loop/conda-forge.yml` carries the same two keys. Closes when a feedstock
      PR restores the five run requirements and stops the bot rewriting them (`inspection: hint-all` without
      `run_deps_from_wheel`, or the extras in an output of their own), and its build is served by conda-forge.
      Opening that PR is the operator's to ask for.
    location: recipes/bmad-loop/recipe.yaml:40
    severity: low
  - summary: >-
      `pixi.toml`'s `bmad-drift-check` task description says the check "Exits non-zero on drift", but drift findings
      are warnings and the task exits 0 on them; only a HARD finding makes it exit non-zero (2).
    evidence: |-
      2026-12-06. `pixi.toml:1373` describes the task; it runs `python -m pyforge.doctor.sources bmad-drift`.
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:224-228` maps a DRIFT finding
      (`surface-changed`, a behind pin, a stale rule) to WARN and only HARD to FAIL, and
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/verdict.py:51-63` exits 2 only on a FAIL finding. Seen
      by the session that cleared two standing detector warnings (its run printed two warn findings and exited 0), and
      checked here against the code. Closes when the description says the task exits 2 on a HARD finding and 0 when it
      reports only drift warnings. That is a `pixi.toml` edit, so the same PR regenerates `environment.yaml` and
      `docs/how-to/pixi-tasks.md`. The same claim heads marshal's living
      `_bmad-output/projects/pyforge-marshal/planning-artifacts/development-guide.md:246` ("all exit non-zero on drift",
      over the table that lists `bmad-drift-check` at `:250`), to correct in the same change. Doctor owns the detector's
      wording; steward owns `pixi.toml`; marshal owns the guide.
    location: pixi.toml:1373
    severity: low
---

<intent-contract>

## Intent

**Problem:** `recipes/bmad-suite/recipe.yaml` at 2026.12.6 fails its own test. Its first build (2026-12-06, `build-bmad-suite`, linux-64) built all thirteen members and then failed two ways. Against conda-forge and SelfExplainML the test environment solved with `bmad-method` 7.2.0, because the generator writes a floor and no ceiling while `docs/governance/pin-policy.yaml` caps `bmad-method` below 7; core 7 ships `bmad-method` and no `bmad`, so the anchor `bmad --help` exited 127. A fresh install of the suite would take BMAD core 7. Through the local chain the test environment did not solve: the member recipes of `bmad-method` (6.12.1), `bmad-loop` (0.12.0) and `bmad-module-skill-forge` (2.2.0) sat below their floors, and their local builds, first in the channel order under strict priority, shadowed the published builds that meet the floors. The chain's `--skip-existing` then hid the failure: it counted the metapackage rattler-build had moved to `broken/`, skipped all fourteen recipes and printed the chain as complete. Its glob for `bmad-method` also matched the `bmad-method-test-architecture-enterprise` artifact, and it ignored version and build number.

**Approach:** Four parts, one change. (1) The generator writes, in every mode, the cap the pin policy gives an active member held with `hold: cap` beside that member's floor (`bmad-method >=6.12.4,<7`, `bmad-module-skill-forge >=12.0.0,<13`); it reads a capped line's floor as the floor, moves the version stamp when a cap appears, changes or goes, and stops on a cap row it cannot use. (2) The recipe's anchor for the core becomes `bmad-method --help`, which the 6.12.4 and 7.2.0 builds both ship on every platform. (3) The three member recipes move to their floors, mirroring the conda-forge feedstocks. (4) The build chain skips a recipe only when a package of its own name, version and build number sits in a channel subdir, and stops before the first build when a member recipe is below its suite floor.

Ledger key: `100-15-the-suite-metapackage-carries-the-pin-policy-s-cap-and-passes-its-own-test`. Type / Effort / Deps: fix / M / S-100.13. Flag: none (a fix: without it a fresh install of the suite takes BMAD core 7 and the metapackage fails its own test).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-167 (the pins move on one policy-driven path) and STEWRD-CAP-26 (the suite metapackage and its generator), each realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Read `.claude/skills/conda-forge-expert/SKILL.md` and each script's existing tests before changing the script, and follow the skill's own rules for a script change (its version carriers, its changelog, its meta-tests).
- Keep both scripts self-contained: each parses the files it reads itself and imports nothing from `scripts/` or `src/`.
- Write each new test first and show it red against the script before the fix; tests reach no network and run no build.
- Write the generated block of `recipes/bmad-suite/recipe.yaml` and its version line with the generator only.
- Take each member recipe's new version from its upstream at the suite floor, and compare the recipe with the conda-forge feedstock that serves that version; re-read the upstream `bin` map, engines and dependencies on each bump.
- Put the `fixed:` line of `DW-steward-100-9-2` in the commit that changes the generator, naming a test node for each judged hunk, and run `prove-row --per-hunk` right after that commit.
- Read every build verdict from the report rattler-build prints, never from an exit code alone.

**Never:**
- Never hand-edit the generated block of the recipe, its version line or `suite-members.yaml`.
- Never change the journal mode's `--json` keys or the argv the estate reconcile builds.
- Never run `pixi add`, `pixi update`, `pixi upgrade` or `pixi lock`, and never change `pixi.toml`.
- Never upload a package to a channel, and never open a feedstock, staged-recipes or upstream pull request.
- Never mix `meta.yaml` and `recipe.yaml` recipes in one build run.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the first build of `recipes/bmad-suite` at 2026.12.6 built all thirteen members and failed the metapackage's own test two ways: against conda-forge and SelfExplainML the bare floor `bmad-method >=6.12.4` resolved to 7.2.0, which ships no `bmad`, and the anchor `bmad --help` exited 127; through the local chain the test environment did not solve, because the member recipes of `bmad-method`, `bmad-loop` and `bmad-module-skill-forge` sat below their floors and their local builds shadowed the published ones; a second run with `--skip-existing` skipped all fourteen recipes and printed the chain as complete (`DW-steward-100-9-2`, reopened); and the operator ruled on 2026-12-06 "Yes, cap it" and "Cap and new anchor"
**When** the generator writes, in every mode, the cap `docs/governance/pin-policy.yaml` gives an active member held with `hold: cap` beside that member's floor; the recipe's anchor for the core becomes `bmad-method --help`; the three member recipes move to their floors; and the build chain skips a recipe only when a package of its own name, version and build number sits in a channel subdir, and stops before the first build when a member recipe is below its floor
**Then** the run block reads `bmad-method >=6.12.4,<7` and `bmad-module-skill-forge >=12.0.0,<13`, no floor moves and no other member gains a cap; a second run of the generator changes nothing; a cap that appears, changes or goes moves the version stamp; a `hold: cap` row with no cap, two caps for one member, or a floor at or above its cap stops the generator; a local `build-bmad-suite` run from an empty local channel reports every member's tests and the metapackage's own test passed; and a test of the built metapackage against conda-forge and SelfExplainML alone passes with `bmad-method` below 7
**And** the journal mode's report keeps its eight keys and the estate reconcile's call is unchanged; the generated block is written by the generator only; nothing is uploaded and no feedstock pull request is opened; CFE's pull-request lane passes; `DW-steward-100-9-2` is closed in the commit that fixes it, with a test node for each judged hunk; and `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass

- **AC1 — The new tests pass, and the two scripts' older tests still do.** Expected: exit 0; each new test fails against its script before the fix (shown red in the Spec Change Log).

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest .claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_cap.py .claude/skills/conda-forge-expert/tests/unit/test_build_bmad_suite.py .claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_lock_diff.py .claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_batch.py .claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_rewrite.py -q -p no:cacheprovider
  ```

- **AC2 — The run block carries the two caps, and no floor moved.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys,re
  base=subprocess.run(['git','merge-base','refs/remotes/origin/main','HEAD'],capture_output=True,text=True).stdout.strip()
  specs=lambda t: dict(re.findall(r'^\s*- ([a-z0-9-]+) (>=\S+)', t, re.M))
  old=specs(subprocess.run(['git','show',base+':recipes/bmad-suite/recipe.yaml'],capture_output=True,text=True).stdout); new=specs(open('recipes/bmad-suite/recipe.yaml',encoding='utf-8').read())
  moved={k:(old.get(k),v) for k,v in new.items() if old.get(k)!=v}
  print(moved); sys.exit(0 if set(old)==set(new) and moved=={'bmad-method':('>=6.12.4','>=6.12.4,<7'),'bmad-module-skill-forge':('>=12.0.0','>=12.0.0,<13')} else 1)"
  ```

- **AC3 — A second run of the generator changes nothing, with the network out of reach.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys,os,hashlib,pathlib
  p=pathlib.Path('recipes/bmad-suite/recipe.yaml'); h=hashlib.sha1(p.read_bytes()).hexdigest()
  env=dict(os.environ, http_proxy='http://127.0.0.1:9', https_proxy='http://127.0.0.1:9', HTTP_PROXY='http://127.0.0.1:9', HTTPS_PROXY='http://127.0.0.1:9')
  base=subprocess.run(['git','merge-base','refs/remotes/origin/main','HEAD'],capture_output=True,text=True).stdout.strip()
  r=subprocess.run(['.pixi/envs/pyforge-guild/bin/python','.claude/scripts/conda-forge-expert/bmad_suite_metapackage.py','--lock-diff',base],env=env,capture_output=True,text=True)
  print(r.returncode, r.stdout[-300:], r.stderr[-300:]); sys.exit(0 if r.returncode==0 and hashlib.sha1(p.read_bytes()).hexdigest()==h else 1)"
  ```

- **AC4 — The recipe's anchor for the core is `bmad-method --help` on every platform.** Expected: exit 0.

  ```bash
  python3 -c "import sys,re
  t=open('recipes/bmad-suite/recipe.yaml',encoding='utf-8').read(); tests=t[t.index('\ntests:'):t.index('\nabout:')]
  sys.exit(0 if '- bmad-method --help' in tests and '- bmad-method.bat --help' in tests and not re.search(r'- bmad(\.bat)? --help', tests) else 1)"
  ```

- **AC5 — No member recipe is below its floor, read by the chain's own check.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python .claude/scripts/conda-forge-expert/build_bmad_suite.py --dry-run
  ```

- **AC6 — The local chain, from an empty local channel, reports every member's tests and the metapackage's own test passed.** Run with no `build_artifacts/` in the tree. Expected: both commands exit 0. The second reads the verdicts from the report.

  ```bash
  pixi run -e cfe build-bmad-suite > "${TMPDIR:-/tmp}/build-bmad-suite.log" 2>&1
  ```

  ```bash
  python3 -c "import os,sys,re
  t=open(os.path.join(os.environ.get('TMPDIR','/tmp'),'build-bmad-suite.log'),encoding='utf-8',errors='replace').read()
  parts=re.split(r'^→ bash \S+ recipes/(\S+)$', t, flags=re.M)
  verdicts={parts[i]:('all tests passed' in parts[i+1] and 'Test failed' not in parts[i+1]) for i in range(1,len(parts),2)}
  print(verdicts); sys.exit(0 if len(verdicts)==14 and all(verdicts.values()) else 1)"
  ```

- **AC7 — The built metapackage passes its test against conda-forge and SelfExplainML alone, with `bmad-method` below 7.** Expected: both commands exit 0.

  ```bash
  pixi run -e cfe rattler-build test --package-file "$(ls build_artifacts/linux64/noarch/bmad-suite-*.conda)" -c conda-forge -c SelfExplainML --output-dir "${TMPDIR:-/tmp}/bmad-suite-published-test" > "${TMPDIR:-/tmp}/bmad-suite-published-test.log" 2>&1
  ```

  ```bash
  python3 -c "import os,sys,re
  t=open(os.path.join(os.environ.get('TMPDIR','/tmp'),'bmad-suite-published-test.log'),encoding='utf-8',errors='replace').read()
  m=re.search(r'bmad-method\s+┆\s+(\S+)\s+┆\s+\S+\s+┆\s+(\S+)', t)
  print(m.groups() if m else None); sys.exit(0 if m and m.group(1).startswith('6.') and m.group(2)=='conda-forge' and 'all tests passed' in t else 1)"
  ```

- **AC8 — CFE's pull-request lane passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild test-ci-meta
  ```

- **AC9 — The row is proved at its fix commit, hunk by hunk.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-steward-100-9-2 --station pyforge-steward --per-hunk
  ```

- **AC10 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC11 — The repo-scope detectors pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

- **AC12 — The full local gate passes.** Expected: exit 0.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-167 and STEWRD-CAP-26, each realized with no text change; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the fourth entry dated 2026-12-06.
- Rulings: the operator's words of 2026-12-06. In the session that holds the BMAD v7 research, asked "Should the suite recipe carry the `<7` cap on `bmad-method`, as the estate does?": "Yes, cap it". In this session, to the task card "Make bmad-suite 2026.12.6 build and test green": "Do this task here"; and, asked "What should the suite do about BMAD core 7?": "Cap and new anchor". The Dream entry says which parts of this Story are the session's readings.
- Epic: Epic 100, done; this Story joins it, and the ledger roll-up reopens and closes the epic key.
- Ledger key: `100-15-the-suite-metapackage-carries-the-pin-policy-s-cap-and-passes-its-own-test`.
- Closes: `DW-steward-100-9-2`, reopened by PR #2519.
- Story 100.13 stays `done`: the operator's turn of 2026-12-06, "keep Story 100.13 done - what is this about what should i do here and why", a ruling given together with a question that the research session answered and the operator did not return to; recorded in the Dream entry and in Story 100.13's change log. This Story carries the fix.
- Landing: branch `bmad-suite-green-2026-12-06`, one pull request, label `maintenance`. No CI job builds `recipes/bmad-suite`, so AC6 and AC7 are local runs and the pull request says what was built and on which platform.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code; AC6 and AC7 also from the report the second command of each reads.

## Spec Change Log

- 2026-12-06: minted on branch `bmad-suite-green-2026-12-06` from the station Dream's fourth entry of that date. Status `ready-for-dev`; the ledger key reads `backlog`. What grounds the Problem ran that day in a session of its own on the primary checkout: `pixi run -e cfe build-bmad-suite -- --skip-existing --continue-on-error` (exit 1: thirteen members passed, the metapackage's test environment did not solve), `rattler-build test` of the built metapackage against conda-forge and SelfExplainML (exit 1: `bmad-method` 7.2.0, `bmad: command not found`), and `build-bmad-suite -- --skip-existing --dry-run` after it (exit 0, all fourteen skipped, `✓ bmad-suite build chain complete`).
- 2026-12-06: implemented; status `in-review`. Commits on branch `bmad-suite-green-2026-12-06`: `a89e85eac1` (the three member recipes), `57fb9ae97d` (the build chain), `9629e44445` (the generator, the regenerated recipe and the row's `fixed:` line), `61b91814b5` (the how-to) and the reconcile commit after it.
  - **Member recipes** (`a89e85eac1`). `recipes/bmad-method` 6.12.1 to 6.12.4 build 1, mirroring `conda-forge/bmad-method-feedstock` at `8a356f35d4` (the `uv >=0.13.4` run floor and a `uv --version` test); the CFE GitHub updater offered only 7.2.0, the feedstock's main, so the mirror was taken from the feedstock commit and the sha256 re-hashed from the v6.12.4 tag archive. `recipes/bmad-loop` 0.12.0 to 0.13.2 (`github_updater.py`) and `recipes/bmad-module-skill-forge` 2.2.0 to 12.0.0 (`npm_updater.py`), each sha256 equal to its feedstock's. Upstream's bin map, engines and dependencies are unchanged across each bump (package.json at the two tags for `bmad-method`, the npm metadata for Skill Forge, pyproject at v0.13.2 for `bmad-loop`). Two differences from the feedstocks, kept on purpose and noted in each recipe: `bmad-loop` keeps the flattened tui and opencode extras the autotick bot's PR #5 dropped from the feedstock while upstream still declares them; Skill Forge keeps the `nodejs >=22` floor and its `ignore_run_exports`, and gains the feedstock's `python` and `uv`. Each built and passed its own tests on linux-64 through `native-build.sh` (rattler-build 0.81.0). `validate_recipe.py`: `bmad-method` and Skill Forge pass; `bmad-loop` fails conda-smithy's "two recipe configuration files" lint on `variants.yaml`, as it does on `main` and as its own CFE comment records.
  - **Build chain** (`57fb9ae97d`, `tests/unit/test_build_bmad_suite.py`, 24 tests). Red first, against the script at `a0124ee13a`: 15 failed, 9 passed. `test_a_metapackage_left_in_broken_is_built_again`: `assert [] == ['bmad-suite']`; `test_a_member_left_in_broken_is_built_again`, the four `test_an_artifact_of_another_version_or_build_is_not_the_recipes` cases, `test_an_artifact_outside_a_channel_subdir_is_not_built` and `test_a_recipe_whose_version_is_not_a_literal_is_built`: `assert [] == ['bmad-loop']`; `test_a_longer_package_name_does_not_stand_in_for_a_member`: `assert [] == ['bmad-method']`; the five below-floor tests: `assert 0 == 1`; `test_members_only_builds_a_member_below_its_floor_and_says_so` on its note. The 9 that passed are guards.
  - **Generator** (`9629e44445`, `tests/unit/test_bmad_suite_metapackage_cap.py`, 37 tests). Red first, against the generator at `57fb9ae97d`: 31 failed, 6 passed; the 6 are the guards of `test_no_cap_hold_on_a_member_leaves_the_recipe_as_it_was`. The writing tests failed on `assert '- bmad-method >=6.12.4,<7' in [...]`, the stamp tests on `assert '2026.10.1' == '2099.1.1'`, the refusal tests on `the generator wrote a recipe from a cap it cannot use`, the summary tests on the missing `capped by` heading. Every test goes through `generate` or `main` and asserts first that it did not crash. One Story 100.13 guard, `test_a_held_member_with_no_suite_floor_and_no_locked_version_follows_the_mode`, failed against the fix: its journal moved a member new to the suite to 7.2.0 under the `<7` cap, which this Story refuses. Its fixture moves to 6.13.0, keeping what it guards, and `test_a_journal_move_past_the_cap_stops_the_run` pins the refusal.
  - **Proof hunk by hunk.** `prove-row DW-steward-100-9-2 --station pyforge-steward --per-hunk`, run right after `9629e44445`: exit 0. Without the fix the node fails, with it it passes, and `origin/main` reads `absent`. Of the generator's ten hunks the docstring is `inert`, the three pure adds (`_held_caps`, `_run_spec`, `_parse_existing_caps`) read `name-error`, each covered by a pinned hunk that uses it, and the six others are pinned. The recipe, `CHANGELOG.md` and `SKILL.md` hunks are `not-python`.
  - **Recipe.** `--lock-diff <merge base 0579a06595> --dry-run` first: no floor moved, the two caps marked `*`, version `2026.12.6`. Then the same without `--dry-run` wrote it; a third run printed `No changes.` The anchor lines (`bmad-method --help`, `bmad-method.bat --help`) and their comment are the recipe's own, edited by hand outside the generated block. `validate_recipe.py` passes (conda-smithy lint passed).
  - **AC1** exit 0 (152 passed: 37 cap, 24 build chain, 75 lock-diff, 5 batch, 11 rewrite). **AC2** exit 0. **AC3** exit 0 (`No changes.`). **AC4** exit 0. **AC5** exit 0.
  - **AC6** (linux-64, `pixi run -e cfe build-bmad-suite` with no `build_artifacts/` in the worktree; rattler-build 0.81.0): exit 0, and the report shows `all tests passed` for each of the fourteen recipes (`mybmad-dashboard` four times, one per Python variant). The metapackage's test environment took `bmad-method` 6.12.4, `bmad-loop` 0.13.2 and `bmad-module-skill-forge` 12.0.0 from the local channel and ran all six anchors. The verdict parser exits 0.
  - **AC7**: `rattler-build test` of `bmad-suite-2026.12.6-h242dfdc_0.conda` with `-c conda-forge -c SelfExplainML` only: exit 0, `all tests passed`. It solved `bmad-method` 6.12.4 (`h98f672e_1`), `bmad-loop` 0.13.2 (`pyhfa0c392_0`) and `bmad-module-skill-forge` 12.0.0 (`hd412ae8_0`) from conda-forge; the other ten members from SelfExplainML, each at its floor; `python` 3.15.2 and `nodejs` 26.13.1. The parser exits 0.
  - **AC9** exit 0 (above). **AC10** exit 0 after the reconcile commit.
  - **Not covered here:** only linux-64 was built and tested, though the recipe lists five `noarch_platforms`; nothing was uploaded, so SelfExplainML still serves `bmad-suite` 2026.9.26; and the estate's `bmad-suite-full` environment was not re-solved: whether a suite with the floor `bmad-loop >=0.13.2` co-solves with marshal's `bmad-loop <0.13` in the `estate` solve-group is not known.
- 2026-12-06: the independent review, in a session of its own (`review-100-15`; its notes in the session group's shared notes folder, `review-100-15.md`): pass with findings, 0 must-fix, 2 should-fix, 3 nits. It reproduced the red-first counts on `origin/main`'s skill tree, reverted each generator hunk alone against the row's six nodes, checked the three member recipes against their feedstocks and upstream, and checked every path:line of the row's `fixed:` line at the head it read (`2f04156313`). What each finding became:
  - **S1 (should-fix), the chain ignored the cap.** A member recipe above its cap (`recipes/bmad-method` at 7.2.0 under `>=6.12.4,<7`) passed the floor check, and its local build would have shadowed the published 6.12.4. Fixed in commit `d252c99152`: the chain reads each member's floor and cap and stops on a member below the one or not under the other. Four of seven new cases in `tests/unit/test_build_bmad_suite.py` were red before the fix (`assert 0 == 1`, `assert (0, False) == (1, True)` twice, and the `--members-only` note); the three others are guards.
  - **S2 (should-fix), AC8, AC11 and AC12 unrecorded.** AC8 and AC11 are recorded below; AC12 is recorded when the full preflight has run.
  - **N1 (nit), a same-day regeneration keeps the stamp, and `--skip-existing` reads no hash.** Stated, not changed: the build chain's docstring and `docs/how-to/upgrade-bmad-core.md` say to build without `--skip-existing` after such a regeneration (commits `d252c99152`, `05cb15e7ce`). Moving `build.number` from the generator would put a second number under its control for one day's case.
  - **N2 (nit), `estate reconcile` prints no line for a cap change.** Stated, not changed: the how-to says the reconcile summary lists floor moves and that a cap change shows in the generator's summary and the recipe's diff (`05cb15e7ce`). A report key for caps would move steward's reconcile and its suites for a case the operator makes by editing the pin policy.
  - **N3 (nit), two spellings of one cap stopped the generator.** Fixed in commit `ddf2483962`: `<7` and `<7.0` are one cap and the first is written; a different bound still stops it. `test_two_spellings_of_one_cap_are_one_cap` was red on its three cases before the fix. The commit re-cites `DW-steward-100-9-2` with a `fixed:` line naming a node for each judged hunk, and corrects the row's first `fixed:` line to the generator's lines as they now stand. `prove-row DW-steward-100-9-2 --station pyforge-steward --per-hunk`, run right after it: exit 0, the same verdicts as before (the docstring `inert`, the three pure adds `name-error` and covered, the rest pinned).
- 2026-12-06: Story 100.13 stays `done`, on the operator's turn relayed by the session that holds the BMAD v7 research. Recorded in the Dream entry's second bullet and in one dated line of Story 100.13's change log; nothing else in Story 100.13 changes. (The entry after the re-check corrects the quote.)
  - **AC1** exit 0 (164 passed: 42 cap, 31 build chain, 75 lock-diff, 5 batch, 11 rewrite). **AC5** exit 0 after the S1 fix.
  - **AC8** exit 0, run twice at `2f04156313` (`pixi run --frozen -e pyforge-guild test-ci-meta`: 8018 passed, 7 skipped). It is run again in the full preflight.
  - **AC11** exit 0 at `2f04156313` (`pixi run --frozen -e pyforge-guild detectors-ci`). Its first run, at `4e51bd1008`, failed only `docs-currency`: `docs/reference/roadmap.md` and `docs/reference/bmad-estate-llms-full.md` were stale against their generators after the row and the member recipes moved; both were regenerated in `08fa3667d2` and the roadmap's clean stamp is `abc1f17c89`.
- 2026-12-06: the reviewer's narrow re-check of `2f04156313..fc2d2f537b` (appended to `review-100-15.md`): pass with findings, 0 must-fix, 1 should-fix, 2 nits. It reproduced the follow-ups' red-first runs (7 failed, 66 passed against the skill tree at `2f04156313`) and checked each re-cited line of the row at `fc2d2f537b`.
  - **R1 (should-fix), the Story 100.13 quote cut off a question.** The operator's turn reads in full: "keep Story 100.13 done - what is this about what should i do here and why". The research session answered it, and the operator's next turn did not return to it. The Dream bullet, the Binding line above and Story 100.13's change-log line now quote the whole turn and say so; none says the operator confirmed.
  - **R2 (nit), the count of the cap check's cases.** Seven, four red and three guards: corrected here and in `CHANGELOG.md` (commit `7c7c2eab82`).
  - **R3 (nit), a spec with a clause after its floor that is not a cap dropped out of the check.** Fixed in `7c7c2eab82`: the floor is read whatever follows it, and the cap is the one `<N` or `<=N` clause when there is exactly one. Three of four new cases were red before the fix; the fourth is a guard.
  - **Merge.** PR #2520 merged first, so `origin/main` (`2082d575c4`) was merged in (`e7f39d42d5`) with no conflict; no file is changed on both sides.
  - **AC1** exit 0 (168 passed: 42 cap, 35 build chain, 75 lock-diff, 5 batch, 11 rewrite). **AC5** exit 0.
  - **AC12** exit 0 at `fc2d2f537b` (the full local `pr-preflight` as its own `systemd-run --user` unit, `TMPDIR` on disk; 5 min 50 s; `preflight-prove-rows` proved `DW-steward-100-9-2`). The repo-scope detectors and the full preflight are read again on the branch's head before the push.
- 2026-12-06: closed. The independent review passed this Story, and its re-check passed the follow-ups; every finding and what it became is in the two entries above. Status `done`; the ledger key reads `done`.
- 2026-12-06: after the merge (PR #2521, `d01584aa9d`), three deferrals recorded in this spec's frontmatter and ingested by `scripts/deferred_work_intake.py --fix --project steward`: `DW-steward-100-15` (only linux-64 of the five listed platforms was built), `DW-steward-100-15-2` (the `estate` solve-group cannot take the suite at 2026.12.6 while `pyforge-marshal` caps `bmad-loop` below 0.13; the dry solve ran on a scratch copy of `d01584aa9d` and exited 1) and `DW-steward-100-15-3` (conda-forge's `bmad-loop` 0.13.2 dropped five run requirements upstream still declares). Each row's evidence says what closes it and whose act that is. The Story's status does not change.
- 2026-12-06: the close-out's review findings C1 to C3 and D1 are in the rows' evidence (row -1 also says bmad-loop's `linux_ppc64le` has no workflow here; row -2 names the owner of its second way to close). The session that cleared two standing detector warnings reported three defects it left untracked; each was checked here. (1) Seven `spec-pyforge-*` memlogs whose frontmatter does not parse as YAML: not a defect. A memlog's frontmatter is plain `key: value` by its writer's contract (`_bmad/scripts/memlog.py:90-91`), every reader splits on the first colon (`scripts/fleet_scan.py:1809`, marshal's `dispatch_landing.py:281`), and the one YAML frontmatter detector reads story specs only; no row. (2) `pixi.toml`'s `bmad-drift-check` description says it exits non-zero on drift, while drift findings are warnings and it exits 0 on them: holds; `DW-steward-100-15-4`, recorded in this spec's frontmatter and ingested (a `pixi.toml` edit regenerates `environment.yaml`, so it is not made here). (3) marshal's `epics.md` frontmatter counts (121 epics, 555 stories) against 136 and 589 headings: holds; `DW-marshal-25-8`, a finding no Story of this change carries, written as an id-less entry in a worktree-local copy of marshal's Tier-3 `deferred-work.md` and promoted by `scripts/deferred_work_promote.py --fix --project marshal`, which minted the id from the `source_spec:` of marshal Story 25.8, whose run surfaced it. The promoter also re-stamped marshal's grandfather baseline in `scripts/.deferred-work-baseline.json` from that local copy (225 to 1); the change was not kept, since the baseline counts the primary's Tier-3 file. Each of the two rows carries a `fix:` line.

## Criteria from v6 epics.md (Story 100.15)

As the operator who capped `bmad-method` below 7 and publishes one metapackage for the whole suite,
I want the metapackage to carry the cap the estate runs under, and its local build to end in a test that passed,
So that a fresh install of the suite stays on the release line the estate is on, and a build that failed is never reported as complete.

**Type:** fix • **Effort:** M • **Deps:** S-100.13 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-167 (the pins move on one policy-driven path) and STEWRD-CAP-26 (the suite metapackage and its generator), each realized with no text change; no AD moves • Dream 2026-12-06 (the fourth entry of that date)
**Flag:** none (a fix, spec-feature-flag-governance Q1: without it a fresh install of the suite takes BMAD core 7 and the metapackage fails its own test)
**Surface:** `.claude/skills/conda-forge-expert/scripts/bmad_suite_metapackage.py` and `.claude/skills/conda-forge-expert/scripts/build_bmad_suite.py`, their unit tests under `.claude/skills/conda-forge-expert/tests/unit/`, the conda-forge-expert skill's own records for the two scripts, `recipes/bmad-suite/recipe.yaml` (the generated block and the version by the generator only; the test anchor by hand), `recipes/bmad-method/recipe.yaml`, `recipes/bmad-loop/recipe.yaml`, `recipes/bmad-module-skill-forge/recipe.yaml`, `docs/how-to/upgrade-bmad-core.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, the memlog of each Spec the baseline names and `scripts/.spec-surface-baseline.json`
**Spec:** `planning-artifacts/specs/spec-100-15-the-suite-metapackage-carries-the-pin-policy-s-cap-and-passes-its-own-test.md`
**Given** the first build of `recipes/bmad-suite` at 2026.12.6 built all thirteen members and failed the metapackage's own test two ways: against conda-forge and SelfExplainML the bare floor `bmad-method >=6.12.4` resolved to 7.2.0, which ships no `bmad`, and the anchor `bmad --help` exited 127; through the local chain the test environment did not solve, because the member recipes of `bmad-method`, `bmad-loop` and `bmad-module-skill-forge` sat below their floors and their local builds shadowed the published ones; a second run with `--skip-existing` skipped all fourteen recipes and printed the chain as complete (`DW-steward-100-9-2`, reopened); and the operator ruled on 2026-12-06 "Yes, cap it" and "Cap and new anchor"
**When** the generator writes, in every mode, the cap `docs/governance/pin-policy.yaml` gives an active member held with `hold: cap` beside that member's floor; the recipe's anchor for the core becomes `bmad-method --help`; the three member recipes move to their floors; and the build chain skips a recipe only when a package of its own name, version and build number sits in a channel subdir, and stops before the first build when a member recipe is below its floor
**Then** the run block reads `bmad-method >=6.12.4,<7` and `bmad-module-skill-forge >=12.0.0,<13`, no floor moves and no other member gains a cap; a second run of the generator changes nothing; a cap that appears, changes or goes moves the version stamp; a `hold: cap` row with no cap, two caps for one member, or a floor at or above its cap stops the generator; a local `build-bmad-suite` run from an empty local channel reports every member's tests and the metapackage's own test passed; and a test of the built metapackage against conda-forge and SelfExplainML alone passes with `bmad-method` below 7
**And** the journal mode's report keeps its eight keys and the estate reconcile's call is unchanged; the generated block is written by the generator only; nothing is uploaded and no feedstock pull request is opened; CFE's pull-request lane passes; `DW-steward-100-9-2` is closed in the commit that fixes it, with a test node for each judged hunk; and `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass
**Status:** done
