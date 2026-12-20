---
title: '100.13: The suite generator takes its moves from the lock and never raises a held package'
type: bugfix
ticket: 13
created: '2026-12-06'
status: done
story: 100-13-the-suite-generator-takes-its-moves-from-the-lock-and-never-raises-a-held-package
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.claude/skills/conda-forge-expert/scripts/bmad_suite_metapackage.py'
  - '.claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_lock_diff.py'
  - '.claude/skills/conda-forge-expert/**'
  - 'recipes/bmad-suite/recipe.yaml'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_estate_reconcile.py'
  - 'pixi.toml'
  - 'docs/how-to/pixi-tasks.md'
  - 'docs/map.yaml'
  - 'docs/how-to/upgrade-bmad-core.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-100-13-the-suite-generator-takes-its-moves-from-the-lock-and-never-raises-a-held-package.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/governance/pin-policy.yaml
  - .claude/skills/conda-forge-expert/SKILL.md
  - .claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_batch.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `recipes/bmad-suite/recipe.yaml` still floors `bmad-method` at 6.12.2 and `bmad-module-skill-forge` at 3.0.0 after Stories 100.9 and 100.10 moved the estate to 6.12.4 and 12.0.0 (`DW-steward-100-9-2`). The generator that writes those floors has two modes. With `--journal` it reads the moves of an estate refresh and leaves every other member at its floor; the estate reconcile calls it that way, and only when a journal names a `bmad-*` package (`estate_reconcile.py:122`). The two floors here moved by a reviewed edit, so no journal names them. Without a journal it takes each member's newest upstream release: on 2026-12-06 a dry run offered `bmad-method` 7.2.0, over the cap of Story 100.8, and TEA 4.10.3, `bmad-eval-quality` 10.3.0 and `bmad-manticore` 4.0.0. It does not read the pin policy.

**Approach:** Give the generator a third source of moves, the lock. `--lock-diff <git ref>` reads the version each active member is locked at in `pixi.lock` now and at that ref; a member whose locked version differs is a move to the version locked now, and the journal mode's floor rule (`_batch_floor`) applies unchanged. A lock respects every cap by construction, and the mode needs no network. Separately, close the upstream mode's blind spot: a member that `docs/governance/pin-policy.yaml` holds (any `hold` row) keeps the higher of its suite floor and its locked version, is never raised to an upstream release, and is marked held in the summary. Then run the new mode against the merge base to regenerate the recipe.

Ledger key: `100-13-the-suite-generator-takes-its-moves-from-the-lock-and-never-raises-a-held-package`. Type / Effort / Deps: fix / M / S-100.10. Flag: none (a fix: without it the generator writes a floor the pin policy forbids).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-167 (the pins move on one policy-driven path) and STEWRD-CAP-26 (the suite metapackage and its generator), each realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Read `.claude/skills/conda-forge-expert/SKILL.md` and the script's existing tests before changing the script, and follow the skill's own rules for a script change (its catalogs, its reference pages, its meta-tests).
- Keep the script self-contained: it parses `pixi.lock` and `docs/governance/pin-policy.yaml` itself and imports nothing from `scripts/` or `src/`.
- Take a member's locked version as the highest version of that package any environment of the lock holds.
- Write each new test first and show it red against the script before the fix; tests reach no network.
- Write `recipes/bmad-suite/recipe.yaml` with the generator only.

**Never:**
- Never hand-edit the generated block of the recipe, its version line or `suite-members.yaml`.
- Never change the journal mode's behaviour, the `--json` report's existing keys, or the argv the estate reconcile builds, with one exception the review of 2026-12-06 brought: in every mode a held member is never raised above the higher of its suite floor and its locked version, or above its suite floor alone when the lock does not hold it.
- Never run `pixi add`, `pixi update`, `pixi upgrade` or `pixi lock`.
- Never build or submit the recipe, and never open an outward pull request.
- Never let `--lock-diff` be combined with `--journal` or `--offline`: refuse with a clear message and a non-zero exit.

## Acceptance Criteria

**Given** Stories 100.9 and 100.10 moved `bmad-method` to 6.12.4 and `bmad-module-skill-forge` to 12.0.0 by a reviewed edit, so no refresh journal names them and the estate reconcile did not run the generator; the suite recipe's floors still read `>=6.12.2` and `>=3.0.0`; and the generator, run without a journal, takes each member's newest upstream release and would write `bmad-method >=7.2.0`, over the cap of Story 100.8 (`DW-steward-100-9-2`)
**When** the generator takes a `--lock-diff <git ref>` mode that reads the version each member is locked at now and at that ref, treats a member whose locked version differs as moved, and applies the journal mode's floor rule; and, in the mode that reads upstream, keeps a member the pin policy holds at the higher of its suite floor and its locked version and marks it held
**Then** `--lock-diff` against the merge base writes `bmad-method >=6.12.4` and `bmad-module-skill-forge >=12.0.0` and changes no other run floor, a second run changes nothing, the mode needs no network, and it is refused together with `--journal` or `--offline`; and in every mode a held member is never raised above the higher of its suite floor and its locked version, or above its suite floor alone when the lock does not hold it
**And** the estate reconcile's call is unchanged, and the journal mode differs only where a held member would have been raised past the lock; the generated block is written by the generator only; CFE's pull-request lane passes; `DW-steward-100-9-2` is closed with file:line evidence; and `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass

- **AC1 — The new tests pass, and the script's older tests still do.** Expected: exit 0; each new test fails against the script before the fix (shown red in the Spec Change Log).

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest .claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_lock_diff.py .claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_batch.py .claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_rewrite.py -q -p no:cacheprovider
  ```

- **AC2 — The recipe's two floors moved and no other run floor did.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys,re
  base=subprocess.run(['git','merge-base','refs/remotes/origin/main','HEAD'],capture_output=True,text=True).stdout.strip()
  pins=lambda t: dict(re.findall(r'^\s*- ([a-z0-9-]+) >=(\S+)', t, re.M))
  old=pins(subprocess.run(['git','show',base+':recipes/bmad-suite/recipe.yaml'],capture_output=True,text=True).stdout); new=pins(open('recipes/bmad-suite/recipe.yaml',encoding='utf-8').read())
  moved={k:(old.get(k),v) for k,v in new.items() if old.get(k)!=v}
  print(moved); sys.exit(0 if set(old)==set(new) and moved=={'bmad-method':('6.12.2','6.12.4'),'bmad-module-skill-forge':('3.0.0','12.0.0')} else 1)"
  ```

- **AC3 — A second run of the lock mode changes nothing, with the network out of reach.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys,os,hashlib,pathlib
  p=pathlib.Path('recipes/bmad-suite/recipe.yaml'); h=hashlib.sha1(p.read_bytes()).hexdigest()
  env=dict(os.environ, http_proxy='http://127.0.0.1:9', https_proxy='http://127.0.0.1:9', HTTP_PROXY='http://127.0.0.1:9', HTTPS_PROXY='http://127.0.0.1:9')
  base=subprocess.run(['git','merge-base','refs/remotes/origin/main','HEAD'],capture_output=True,text=True).stdout.strip()
  r=subprocess.run(['.pixi/envs/pyforge-guild/bin/python','.claude/scripts/conda-forge-expert/bmad_suite_metapackage.py','--lock-diff',base],env=env,capture_output=True,text=True)
  print(r.returncode, r.stdout[-300:], r.stderr[-300:]); sys.exit(0 if r.returncode==0 and hashlib.sha1(p.read_bytes()).hexdigest()==h else 1)"
  ```

- **AC4 — The lock mode refuses a journal or the offline switch beside it.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys
  run=lambda *a: subprocess.run(['.pixi/envs/pyforge-guild/bin/python','.claude/scripts/conda-forge-expert/bmad_suite_metapackage.py','--dry-run',*a],capture_output=True,text=True).returncode
  sys.exit(0 if run('--lock-diff','HEAD','--offline')!=0 and run('--lock-diff','HEAD','--journal','/nonexistent.json')!=0 else 1)"
  ```

- **AC5 — CFE's pull-request lane passes.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild test-ci-meta
  ```

- **AC6 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC7 — The repo-scope detectors pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

- **AC8 — The full local gate passes.** Expected: exit 0.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-167 and STEWRD-CAP-26, each realized with no text change; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the third entry dated 2026-12-06.
- Rulings: the operator's words of 2026-12-06, shown the five deferrals of Stories 100.9 and 100.10: "how many of these should we solve here ... we dont want to leave broken windows", and, asked how many, "Solve all five here".
- Epic: Epic 100, done; this Story joins it, and the ledger roll-up reopens and closes the epic key.
- Ledger key: `100-13-the-suite-generator-takes-its-moves-from-the-lock-and-never-raises-a-held-package`.
- Closes: `DW-steward-100-9-2` (reopened 2026-12-06, after the merge; see the change log).
- Landing: branch `bmad-v7-addendum-2026-12-06`, the same PR as Stories 100.8 to 100.10, label `maintenance`. The PR changes `recipes/bmad-suite/recipe.yaml`. No CI job builds that recipe: the recipe build workflows start by hand or by call only (corrected 2026-12-06, see the change log).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-06: minted on branch `bmad-v7-addendum-2026-12-06` from the station Dream's third entry of that date. Status `ready-for-dev`; the ledger key reads `backlog`. The dry run that grounds the Problem ran that day: `generate-bmad-suite -- --dry-run`, exit 0, nothing written.
- 2026-12-06: implemented; status `in-review`. Everything below is uncommitted in the working tree of branch `bmad-v7-addendum-2026-12-06`.
  - **Script** (`.claude/skills/conda-forge-expert/scripts/bmad_suite_metapackage.py`). `--lock-diff <git ref>` reads each active member's locked version (the highest in any environment and platform, from the conda file names) in `pixi.lock` now and in `git show <ref>:pixi.lock`; a member whose version differs is a move to the version locked now, and `_batch_floor` is applied as it stands. A member absent from either lock is not a move. The mode refuses `--journal` or `--offline` beside it, a ref that names no commit, a commit with no `pixi.lock`, and a tree with no `pixi.lock`, each with its own message and exit 1. In the upstream mode (`--offline` included) a member named by any `holds:` row of `docs/governance/pin-policy.yaml` is not looked up: it keeps the higher of its suite floor and its locked version, its row reads `[held]`, and the summary lists the held members with their lock versions. The `--json` rows add keys and lose none: `locked` and `locked_before` in the lock mode, `held` and `locked` in the upstream mode. The journal mode's row keeps its eight keys. `_SCRIPTS_DIR` now resolves `__file__` first, which the skill asks of any script that is touched.
  - **Journal mode unchanged, measured.** The script at `HEAD` and the changed script, each run with `--journal <file> --json --dry-run` on this tree against `.steward/estate-refresh/2026-12-04.json` and `2026-10-14.json`, print byte-identical reports (`cmp`); the plain summary for the first is identical too. `estate_reconcile.py` is not touched.
  - **Tests** (`.claude/skills/conda-forge-expert/tests/unit/test_bmad_suite_metapackage_lock_diff.py`, new, 23 tests, fixture locks in temporary git repositories, no network). Red first, against the script at `HEAD`: 22 failed, 1 passed. Seven lock-mode tests failed on `TypeError: generate() got an unexpected keyword argument 'lock_diff'`, and the one that goes through `main` on `SystemExit: 2` (`error: unrecognized arguments: --lock-diff HEAD`); the two refusal tests on `assert '--lock-diff' in '2'`; the lock reader's test on `AttributeError: module 'bmad_suite_metapackage' has no attribute '_locked_versions'`; the held tests on `assert '7.2.0' == '6.12.4'` (six), `assert '7.2.0' == '6.12.2'` (two), `assert ('6.12.1', 'offline') == ('6.12.4', 'held')` and `assert '[held]' in '  bmad-method ... 6.12.2 -> 7.2.0 [npm] *'`; and the no-policy test on `KeyError: 'held'`. The one that passed is `test_journal_mode_is_untouched_by_a_hold_or_the_lock`, a guard meant to be green before and after; it fails when the hold is applied in journal mode on a scratch copy of the script. Eleven mutations of the script, each on a scratch copy, fail at least one new test.
  - **Skill records.** conda-forge-expert v8.107.2 to v8.108.0 (MINOR): `CHANGELOG.md`, `SKILL.md` (version, two paragraphs in the `cfe-upstream-registry` section, history line), `config/skill-config.yaml`, `MANIFEST.yaml`. No gotcha changed, so `config/failure-catalog.yaml` is not regenerated.
  - **Recipe.** Dry run first (`--lock-diff <merge base f932bb775b> --dry-run`, exit 0): two rows marked, `bmad-method 6.12.2 -> 6.12.4 [lock-move]` and `bmad-module-skill-forge 3.0.0 -> 12.0.0 [lock-move]`, the other eleven `[suite-floor]`, version `2026.12.6`. Then the same command without `--dry-run` wrote `recipes/bmad-suite/recipe.yaml`: three lines differ from `HEAD` (the version line and the two floors).
  - **Upstream mode on the real tree.** `--dry-run --json` once against the registries, after the recipe was written: `bmad-method 6.12.4 [held]` and `bmad-module-skill-forge 12.0.0 [held]`, neither looked up; the unheld members were offered their upstream releases as before (TEA 4.10.3, `bmad-eval-quality` 10.3.0, `bmad-manticore` 4.0.0). Nothing was written.
  - **AC1** exit 0 (39 passed: 23 new, 5 batch, 11 rewrite). **AC2** exit 0. **AC3** exit 0 (`No changes.`). **AC4** exit 0.
  - **AC5** exit 1, run as `pixi run --frozen -e pyforge-guild test-ci-meta`: 2 failed, 8009 passed, 7 skipped. `test_every_skill_source_file_is_tracked` fails because the new test file is not yet added to git. `test_spec_surface_check_green` reports 14 drift findings: four are this story's (`CHANGELOG.md`, `SKILL.md`, `MANIFEST.yaml` and `config/skill-config.yaml` of the skill, under `pyforge-mason/spec-pyforge-mason`, whose memlog has not moved), and ten belong to other work on the branch (eight `skill-brief.yaml` files, `docs/how-to/upgrade-bmad-core.md`, steward's `upgrade.py`). With those two tests deselected the same lane exits 0 (8009 passed, 7 skipped). Both need the planning side: `git add`, a memlog line on each governing Spec, and the scoped stamps.
  - **Also run.** The skill's full net, `pixi run --frozen -e cfe test-ci`: exit 1 on the same two tests; 9752 passed, 30 skipped.
  - **Not run here:** AC6, AC7, AC8, a recipe build, and the edit to `docs/how-to/upgrade-bmad-core.md` (another story holds that file; the paragraph went to the story's owner).
- 2026-12-06: a second pass, on review: the upstream mode never lowers a floor. Status stays `in-review`; still uncommitted.
  - **The defect.** The entry above recorded that `--offline` offered `bmad-loop 0.13.2 -> 0.12.0` for a member that is not held. The same held online: the mode wrote whatever the registry answered, or the member recipe's version after a failed lookup, even under a higher suite floor.
  - **Script.** In the upstream mode, with and without `--offline`, a member that is not held keeps its suite floor when that floor is strictly above what the run would write (`bmad_suite_metapackage.py:605-608`, with `_version_above` at `:194`). The row's `source` reads `suite-floor`, the label the journal and lock modes already use for a floor that stands; `upstream` is unset for it; `fallback` is left as the lookup reported it, so a failed lookup still shows. A release at or above the suite floor is taken as before under its registry's label. Each branch of the member loop now sets `upstream` itself; the journal and lock branches set it as they did.
  - **Tests**, added to the same file (now 29). Red first, against the script as it stood after the first pass: 4 failed, 25 passed. `test_upstream_offline_keeps_a_suite_floor_above_the_member_recipe`: `assert '0.12.0' == '0.13.2'`. `test_upstream_keeps_a_suite_floor_above_the_registry_answer[below-the-suite-floor]`: `assert '0.13.0' == '0.13.2'`; `[below-the-member-recipe]` and `[no-answer]`: `assert '0.12.0' == '0.13.2'`. `test_upstream_still_takes_a_release_at_or_above_the_suite_floor[above]` and `[equal]` are guards, green before and after; the `[equal]` case fails when the comparison is made non-strict on a scratch copy. Eighteen mutations of the script on a scratch copy (the eleven of the first pass and seven more, six of them on this rule) each fail at least one test.
  - **Unchanged, measured again.** Journal mode: the script at `HEAD` and the changed script print byte-identical `--journal <file> --json --dry-run` reports and plain summaries for both `.steward/estate-refresh/` journals. Lock mode: `--lock-diff <merge base> --dry-run` marks no row, keeps version `2026.12.6`, and the recipe's hash is the one written in the first pass (`6e531288be`); the recipe was not rewritten. The held rule's tests pass as written.
  - **Offline dry run on this tree after the fix:** `bmad-loop 0.13.2 -> 0.13.2 [suite-floor]`; no floor differs and the version stays `2026.12.6`.
  - **Skill records.** The v8.108.0 `CHANGELOG.md` entry and `SKILL.md` gain the rule (a third paragraph in the `cfe-upstream-registry` section, and the history line); the version stays 8.108.0.
  - **AC1** exit 0 (45 passed: 29 in the new file, 5 batch, 11 rewrite). **AC2** exit 0. **AC3** exit 0 (`No changes.`). **AC4** exit 0. **AC5** exit 1 on the same two tests, for the same two reasons (2 failed, 8009 passed, 7 skipped; exit 0 with the two deselected). The skill's full net in `cfe`: exit 1 on the same two; 9758 passed, 30 skipped.
- 2026-12-06: a third pass, on the independent review's findings. The two entries above describe the tree before it was committed; that work is now commits `f29dd07eff` (the skill: script, tests, `CHANGELOG.md`, `SKILL.md`, the version files) and `abe7b3aa34` (the recipe). This entry records results at `HEAD` `17b5e072b0` with this pass's edits uncommitted on top. Status stays `in-review`.
  - **Finding 1 (should-fix): a held member could be floored past the lock outside the upstream mode.** `_batch_floor` returns the member recipe's version when it is above the suite floor, and takes a journal move whatever the lock holds; the lock mode called it without reading the policy. Now one rule runs after any mode has computed its floor (`bmad_suite_metapackage.py:631-640`): a member the pin policy holds and the lock holds is never floored past the higher of its suite floor and its locked version, and a row the rule lowers reads `held` with `upstream` unset. The held set is read in every mode; the journal mode reads the lock only when a member is held (`:583`). A held member the lock does not hold is left to the mode's own rule. The journal mode's rows keep their eight keys. The summary's `held by` list now names the rows whose source is `held` (`:705`), so in the journal and lock modes it prints only when the rule lowered a row; in the upstream mode it lists what it listed before.
  - **Finding 2 (nit).** The lock reader's fixture names its `pypi:` and `conda_source:` entries as conda archives (`bmad-loop-9.9.9-py_0.tar.bz2`, `…-py_0.conda`). On a scratch copy, a reader that also takes `pypi:` passes the test as committed and fails it now: it reads `bmad-loop` as 9.9.9 where the test expects 0.12.0.
  - **Finding 3 (nit).** A lock whose `environments`, an environment or its `packages` is not a mapping, or whose entries for a platform are not a list, exits with the script's own message naming the lock (`_lock_mapping`, `:265`); an absent or null level is read as empty, as before. The ref's lock is read as `git show <commit>:./pixi.lock` (`:337`), the lock beside the repo root, so a `--repo-root` below the git toplevel no longer reads the toplevel's lock.
  - **Finding 4 (nit).** The `--lock-diff` help text and both `SKILL.md` paragraphs say a member's locked version is the highest any environment of the lock holds.
  - **Tests**, same file, now 50. Red first against the script at `HEAD`: 11 failed, 39 passed. `test_lock_diff_never_floors_a_held_member_past_the_lock`, `test_journal_never_floors_a_held_member_past_the_lock[floor-at-the-lock]`, `[floor-above-the-lock]`, `[lock-above-the-floor]` and `test_journal_never_follows_a_move_of_a_held_member_past_the_lock`: `assert '7.2.0' == '6.12.4'`. `test_locked_versions_exits_on_a_lock_of_the_wrong_shape[environments-a-list]` and `[packages-a-list]`: `AttributeError: 'list' object has no attribute 'values'`; `[an-environment-a-list]`: `AttributeError: 'list' object has no attribute 'get'`; `[entries-a-mapping]`: `Failed: DID NOT RAISE SystemExit`. `test_lock_diff_reads_the_ref_s_lock_beside_the_repo_root_not_the_git_toplevel[another-lock]`: `assert '9.9.9' == '6.12.2'`; `[no-lock]`: `SystemExit: --lock-diff: commit … (HEAD) holds no pixi.lock`. Ten new cases are guards, green before and after: the unheld member in the held member's shape still follows `_batch_floor` (journal and lock modes), a held member the lock does not hold is left as it was (two), a held member that moved in the lock still reads `lock-move`, and an absent or null level of a lock is empty (five). The earlier journal guard is renamed `test_journal_mode_takes_a_held_member_s_move_below_the_lock_and_keeps_its_keys`; its assertions are unchanged. Thirty-six mutations of the script on a scratch copy each fail at least one test.
  - **Journal mode, measured again.** For both journals under `.steward/estate-refresh/`, the `--journal <file> --json --dry-run` report and the plain summary of the changed script are byte-identical (`cmp`) to those of the script at the merge base `f932bb775b`, which predates the Story, and to those of the script at `HEAD`. `estate_reconcile.py` is not touched.
  - **Lock mode on this tree.** `--lock-diff <merge base> --dry-run` exits 0, marks no row and keeps version `2026.12.6`; its summary is byte-identical to the second pass's, and the recipe's hash is unchanged (`6e531288be`). The recipe was not rewritten.
  - **Skill records.** The v8.108.0 `CHANGELOG.md` entry and the `SKILL.md` paragraphs say all of this; the version stays 8.108.0.
  - **AC1** exit 0 (66 passed: 50 in the new file, 5 batch, 11 rewrite). **AC2** exit 0. **AC3** exit 0 (`No changes.`). **AC4** exit 0.
  - **AC5** exit 1 (`pixi run --frozen -e pyforge-guild test-ci-meta`): 1 failed, 8010 passed, 7 skipped. The new test file is tracked now, so `test_every_skill_source_file_is_tracked` passes. `test_spec_surface_check_green` reports six drift findings: four are this pass's edits under `pyforge-mason/spec-pyforge-mason` (the script, the test file, `CHANGELOG.md`, `SKILL.md`), which need a memlog line and a scoped stamp once committed; two are another story's edits in the same tree (steward's `upgrade.py` and `test_upgrade_apply.py`). Before this pass's edits the same lane at `HEAD` failed on those two alone. With that one test deselected the lane exits 0 (8010 passed, 7 skipped). The skill's full net, `pixi run --frozen -e cfe test-ci`: exit 1 on that one test; 9780 passed, 30 skipped.
  - **Not run here:** AC6, AC7, AC8 and a recipe build.
- 2026-12-06: the session's own entry after the independent review (pass, with findings) and the implementer's third pass.
  - **The boundary on the journal mode is amended.** The review showed the hold could still be passed outside the upstream mode: the journal mode's floor rule, which the lock mode reuses, takes a member recipe's version when it is above the suite floor. The Never line said the journal mode does not change. The operator's standing instruction for this change is to leave no broken window ("we dont want to leave broken windows", 2026-12-06), so the rule is closed in every mode and the Never line now carries that one exception. The journal mode's output for both real refresh journals is byte-identical before and after.
  - **A new way for the journal mode to fail.** It now reads the pin policy, and the lock when a member is held, so a file it cannot parse stops the generator, and with it the estate reconcile, where it never read them before. That is fail-closed and is accepted.
  - **Wording.** The Then line said the upstream mode "never writes a floor for a held member above the version the lock holds"; a suite floor already above the lock is kept, so it now says "never raised above the higher of its suite floor and its locked version", in every mode.
  - **Surface.** `pixi.toml` (the task's description), `docs/how-to/pixi-tasks.md` and `docs/map.yaml` (the generator's output for that description) are added; commit `abe7b3aa34` and the two docs commits after it carry them. The paragraph for `docs/how-to/upgrade-bmad-core.md` that the first entry says was not written here is in that commit, written by the session.
- 2026-12-06: the implementer's fourth pass, on the second independent review's findings. The third-pass entry above describes the tree before commit `1a355089a2`, which now carries that work; at that commit AC5 exits 0 (8016 passed, 7 skipped, the reviewer's run). This entry records results at `HEAD` `77046c46c2` with this pass's edits uncommitted on top. Status stays `in-review`.
  - **Finding 1 (should-fix): the hold failed open on a policy it could not read as one.** A `pin-policy.yaml` whose `holds` was a mapping or a string, or whose rows were not mappings or named no package, read as holding nothing in every mode; `holds: 7` raised `TypeError`; a policy or a lock that is not UTF-8 raised `UnicodeDecodeError`. `_held_packages` (`bmad_suite_metapackage.py:372-402`) now holds nothing for a file that is absent or has no `holds` rows, and exits with the script's own message, naming the file, for one that is present and cannot be read (not UTF-8, or a directory in its place), is not a mapping, or whose `holds` is not a list of mappings that each name a package as a non-blank string. `_read_utf8` (`:267`) reads the policy and the tree's lock; the ref's lock exits the same way (`:349`). The exit comes before anything is written.
  - **Finding 2 (nit): a held member the lock does not hold.** The every-mode rule (`:660`) now holds it at its suite floor alone, as the upstream mode already did; with neither a suite floor nor a locked version the mode's own floor stands. The guard that pinned the old behaviour, `test_journal_leaves_a_held_member_the_lock_does_not_hold_as_it_was`, is replaced by `test_journal_holds_a_held_member_the_lock_does_not_hold_at_its_suite_floor` (four cases) and a lock-mode twin; the unheld-member guards are as they were.
  - **Finding 3 (nit): the sentence.** The `--lock-diff` and `--journal` help texts, the script's docstring, the `SKILL.md` lock paragraph and the `CHANGELOG.md` entry now say: a member that did not move keeps its floor, or rises to its own member recipe's version when that is higher.
  - **Tests**, same file, now 75. Red first against the script at `HEAD`: 22 failed, 53 passed. `test_journal_holds_a_held_member_the_lock_does_not_hold_at_its_suite_floor[recipe-above-absent-member]`, `[recipe-above-no-lock-file]`, `[journal-move-absent-member]`, `[journal-move-no-lock-file]` and `test_lock_diff_holds_a_held_member_the_lock_does_not_hold_at_its_suite_floor`: `assert '7.2.0' == '6.12.4'`. `test_held_packages_exits_on_a_policy_of_the_wrong_shape`: `Failed: DID NOT RAISE SystemExit` for `[holds-a-mapping]`, `[holds-a-string]`, `[a-row-a-string]`, `[a-row-without-a-package]`, `[a-row-with-a-null-package]`, `[a-row-with-a-blank-package]`, `[a-row-with-a-number-for-a-package]`, `[the-document-a-list]` and `[an-empty-file]`, and `TypeError: 'int' object is not iterable` for `[holds-a-number]`. `test_held_packages_exits_on_a_policy_it_cannot_read[not-utf-8]`: `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9`; `[a-directory]`: `Failed: DID NOT RAISE SystemExit`. `test_a_policy_of_the_wrong_shape_stops_every_mode[journal]`, `[lock-diff]`, `[upstream]` (the reviewer's probe, not a dry run): `Failed: DID NOT RAISE SystemExit`. `test_a_lock_that_is_not_utf8_is_the_script_s_own_exit[in-the-tree]` and `[at-the-ref]`: `UnicodeDecodeError`. Five new cases are guards, green before and after: a held member with neither a suite floor nor a locked version follows the mode, and an absent policy, or one with no `holds` key, a null `holds` or an empty list, holds nothing. Forty-eight mutations of the script on a scratch copy each fail at least one test.
  - **Journal mode, measured again.** For both journals under `.steward/estate-refresh/`, the `--journal <file> --json --dry-run` report and the plain summary of the changed script are byte-identical (`cmp`) to those of the script at the merge base `f932bb775b` and at `HEAD`. This pass does not touch `estate_reconcile.py`.
  - **Lock mode on this tree.** `--lock-diff <merge base> --dry-run` exits 0, marks no row and keeps version `2026.12.6`; its summary is byte-identical to the third pass's, and the recipe's hash is unchanged (`6e531288be`). The recipe was not rewritten. The `--offline --dry-run` summary is byte-identical to the third pass's too.
  - **Skill records.** The v8.108.0 `CHANGELOG.md` entry and the `SKILL.md` paragraphs say all of this; the version stays 8.108.0.
  - **AC1** exit 0 (91 passed: 75 in the new file, 5 batch, 11 rewrite). **AC2** exit 0. **AC3** exit 0 (`No changes.`). **AC4** exit 0.
  - **AC5** exit 1 (`pixi run --frozen -e pyforge-guild test-ci-meta`): 1 failed, 8015 passed, 7 skipped. The one failure is `test_spec_surface_check_green`, with ten drift findings: four are this pass's uncommitted edits under `pyforge-mason/spec-pyforge-mason` (the script, the test file, `CHANGELOG.md`, `SKILL.md`), which need a memlog line and a scoped stamp once committed; six are other stories' edits in the same tree (steward's `cli.py`, `upgrade.py` and four of its test files). With that one test deselected the lane exits 0 (8015 passed, 7 skipped). The skill's full net, `pixi run --frozen -e cfe test-ci`: exit 1 on that one test; 9810 passed, 30 skipped.
  - **Not run here:** AC6, AC7, AC8 and a recipe build.
- 2026-12-06: the session's entry after the second independent review (pass, with findings) and the implementer's fourth pass.
  - **The operator could not see why the generator stopped.** The generator now exits when it cannot read the pin policy or the lock, and the estate reconcile recorded such a stop as "non-zero exit" and dropped the generator's message. The reconcile now keeps the last line the generator wrote to stderr in the step and in the summary line (`src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py:256` and `:401`). `test_a_failed_suite_generator_says_why_in_the_summary_and_the_step` failed before the change. One existing assertion moved with the behaviour: `test_108_1_ac5_generate_bmad_suite_still_stops_and_names_an_earlier_failure` expected the bare line and now expects the same line followed by the generator's message. No key of the step is renamed; `stderr` is added when there is something to say.
  - **The how-to** carries the corrected sentence on a member that did not move, and says that a held package is never raised in any mode and that an unreadable policy or lock stops the generator.
  - **The ledger row** `DW-steward-100-9-2` cites the script's lines as they are after the fourth pass.
- 2026-12-06: the session's closing entry after the third independent review (pass) and the other reviewer's reading of the reconcile change.
  - The implementer's fourth entry describes the tree before commit `58e677d7d6`; at that commit AC1 reads 91 passed and AC5 exits 0 (8016 passed, 7 skipped). The Never and Then lines now say that a held member the lock does not hold is held at its suite floor.
  - **Must-fix in the reconcile change: a machine path could reach a tracked journal.** The step kept the generator's line under a new key, `stderr`, which the journal writer does not make portable, and the generator prints the absolute path of the file it could not read. The line is now kept under `output_tail`, the key every other row uses, and is made portable when it is captured, so the summary carries no machine path either. `test_a_parser_error_keeps_the_line_that_names_the_file_and_no_machine_path_reaches_the_journal` reads the written journal.
  - **The kept line was a caret.** For a YAML syntax error the generator's message runs to several lines and ends in `^`; the reconcile kept the last one. It now keeps the first line of a command that exits with its own message, and the last line of a traceback. The test builds the message from a real parser error. The earlier test's message was one the generator never prints; it is replaced by the generator's own wording for a `holds` of the wrong shape.
  - **A choice, recorded.** A pin policy that is present with no `holds`, a null one or an empty list reads as holding nothing, where the policy's own check exits 1 on all three; the generator's guard tests pin that reading. The policy check is what refuses such a file.
  - `DW-steward-100-9-2` names the two later commits as well.
- 2026-12-06: closed. The independent review passed this Story (three passes of the second reviewer); its findings and what each became are in the entries above. Status `done`; the ledger key reads `done`. The repo-scope detectors and the full local `pr-preflight` are read on the branch's head commit before the push.
- 2026-12-06: the independent review's narrow check of commit `9403ca6a29`: pass, with two minor findings on the reconcile's exit line, both fixed, tests first.
  - **An argument error kept the usage line.** argparse prints the usage first and the error last, and `_exit_line` kept the first line, which says nothing about why. It now keeps the last line when the first begins `usage:` (`estate_reconcile.py`, `_exit_line`). Red first: `test_a_usage_error_of_the_suite_generator_keeps_its_last_line` failed with the usage line where `bmad_suite_metapackage.py: error: unrecognized arguments: --bogus` was expected.
  - **A root or a home named with nothing after it reached a tail whole.** `_journal_text` cut each only when a separator followed. Now the root reads `.` and the home `~` there too, and a sibling whose name only begins like either one is left alone (`estate.py`, `_journal_text`; every row's `output_tail` passes through it). Red first: `test_a_journal_tail_names_neither_the_bare_root_nor_the_bare_home` failed on `not a git repository: <the root>`. A path outside both is still kept whole.
- 2026-12-06: the full local `pr-preflight` at `16c64739b5` passed every lane but `preflight-prove-rows`, which exited 2. The lane proves a `fixed` row at the commit that wrote its `fixed:` line, and this branch wrote the lines in record commits after the commits that fixed the code, so the lane read a record commit as the fix (`ba46c08744`) and could not judge the row. The operator, shown this, ruled "Already fixed (Recommended)": the row reads `already fixed`, naming the Story and its commit, and the by-hand fail-first run the how-to describes (`docs/how-to/run-a-deferral-burn-down.md`, step 2) is recorded here.
  - **`DW-steward-100-9-2`, by hand.** A scratch copy of the skill's `scripts/` and of `tests/unit/test_bmad_suite_metapackage_lock_diff.py` with its `conftest.py`, at the branch's head (`git archive`, outside the checkout), run in `pyforge-guild`. With `bmad_suite_metapackage.py` as `origin/main` holds it, `test_upstream_never_raises_a_held_member_past_the_lock` and `test_lock_diff_never_floors_a_held_member_past_the_lock` exit 1 (2 failed; the first on `assert '7.2.0' == '6.12.4'`). With the script of the branch's head: exit 0, 2 passed.
- 2026-12-06: a correction after the merge (PR #2518, merged as `e0be51b02b`), and what the first build of the recipe then showed.
  - **The wrong claim.** This spec's Landing note said "The PR changes a file under `recipes/`, so CI's recipe lanes run for `bmad-suite`"; the PR's description said the same and that a CI recipe lane would be the recipe's first solve; and the `DW-steward-100-9-2` line said "CI's recipe lane is its first solve with the new floors". All three were wrong. The session wrote them without reading the workflows.
  - **What is true.** The four recipe build workflows start by `workflow_dispatch` or `workflow_call` only (`.github/workflows/test-linux.yml:6` and `:41`, `.github/workflows/test-all.yml:5`, and the same in `test-macos.yml` and `test-windows.yml`); their one caller is `test-all.yml`, itself started by hand. So no CI job builds `recipes/bmad-suite`, and none of PR #2518's 63 checks did. One job a pull request starts does build a recipe: `mason-live-test` runs mason's smoke build of `recipes/click-help-colors` (`.github/workflows/pyforge-station-tests.yml:1523`, the task at `pixi.toml:588`). The first text of this correction said no pull-request job builds any recipe; the independent review of the correction found that job.
  - **The lock proves less than the first text of this correction said.** The lock's `bmad-suite-full` environment holds `bmad-method` 6.12.4 and `bmad-module-skill-forge` 12.0.0, both from conda-forge, at the new floors. It also holds `bmad-loop` 0.12.0 under the recipe's `>=0.13.2`, and the published `bmad-suite` 2026.9.26, so it is not a solve of this recipe's run list.
  - **The first build, the same day** (`pixi run -e cfe build-bmad-suite`, linux-64, run in a session of its own; this session read its logs). All thirteen members built and passed their own tests. The metapackage failed its test two ways. Against conda-forge and SelfExplainML the test environment resolved `bmad-method` 7.2.0 from conda-forge, and the anchor `bmad --help` (`recipes/bmad-suite/recipe.yaml:55`) exited 127, command not found. With the in-repo member builds first in the channel order the environment did not solve; the solver named `bmad-loop`, and three member recipes sit below their floors: `recipes/bmad-method/recipe.yaml:6` reads 6.12.1, `recipes/bmad-loop/recipe.yaml:5` reads 0.12.0 and `recipes/bmad-module-skill-forge/recipe.yaml:5` reads 2.2.0. A scratch recipe with `bmad-method >=6.12.4,<7` resolved 6.12.4 and passed every anchor.
  - **What this Story left undone.** The generator keeps a held package's floor at or below the lock and writes no ceiling. `docs/governance/pin-policy.yaml:463` caps `bmad-method` below 7, and the recipe's run requirement does not, so a fresh install of the suite takes BMAD core 7. The floor was already bare before this Story (`>=6.12.2`), so the exposure is as old as core 7 on conda-forge; this Story's acceptance checks did not look for it. The member recipes and the lagging `bmad-loop` lock are older than this Story too.
  - **This Story stays `done` over a reopened row.** Its acceptance asks for the row closed with file:line evidence, which held at the merge and does not hold now. By the estate's rule a fix after the merge goes in a new Story of the same epic and this one is not reopened; whether that reading stands here is the operator's to say.
  - **Corrected and recorded:** the Landing note and the Closes line above; the PR's description; and `DW-steward-100-9-2` is reopened, its resolution line withdrawn as the burn-down how-to says for a line on `main` (`docs/how-to/run-a-deferral-burn-down.md:158`), with a `verified:` line that carries what stands and what does not. Whether the suite carries the cap or its test admits core 7 is the operator's to rule; the fix is a later change, not this one.
- 2026-12-06: this Story stays `done` over the reopened row `DW-steward-100-9-2`. The operator's turn, in full: "keep Story 100.13 done - what is this about what should i do here and why". The session that holds the BMAD v7 research answered the question; the operator did not return to it, neither confirming nor objecting. The fix is steward Story 100.15 (`spec-100-15-the-suite-metapackage-carries-the-pin-policy-s-cap-and-passes-its-own-test.md`), which resolves the row.

## Criteria from v6 epics.md (Story 100.13)

As the operator who moved two BMAD floors by a reviewed edit and capped `bmad-method` below 7,
I want the suite metapackage's floors to follow what the lock holds, and the generator to leave a held package alone,
So that the metapackage states what the estate runs and a regeneration can never write a floor above a cap.

**Type:** fix • **Effort:** M • **Deps:** S-100.10 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-167 (the pins move on one policy-driven path) and STEWRD-CAP-26 (the suite metapackage and its generator), each realized with no text change; no AD moves • Dream 2026-12-06 (the third entry of that date)
**Flag:** none (a fix, spec-feature-flag-governance Q1: without it the generator writes a floor the pin policy forbids)
**Surface:** `.claude/skills/conda-forge-expert/scripts/bmad_suite_metapackage.py`, its unit tests under `.claude/skills/conda-forge-expert/tests/unit/`, `recipes/bmad-suite/recipe.yaml` (the generated block and the version, by the generator only), the conda-forge-expert skill's own reference for the script, `docs/how-to/upgrade-bmad-core.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, the memlog of each Spec the baseline names and `scripts/.spec-surface-baseline.json`
**Spec:** `planning-artifacts/specs/spec-100-13-the-suite-generator-takes-its-moves-from-the-lock-and-never-raises-a-held-package.md`
**Given** Stories 100.9 and 100.10 moved `bmad-method` to 6.12.4 and `bmad-module-skill-forge` to 12.0.0 by a reviewed edit, so no refresh journal names them and the estate reconcile did not run the generator; the suite recipe's floors still read `>=6.12.2` and `>=3.0.0`; and the generator, run without a journal, takes each member's newest upstream release and would write `bmad-method >=7.2.0`, over the cap of Story 100.8 (`DW-steward-100-9-2`)
**When** the generator takes a `--lock-diff <git ref>` mode that reads the version each member is locked at now and at that ref, treats a member whose locked version differs as moved, and applies the journal mode's floor rule; and, in the mode that reads upstream, keeps a member the pin policy holds at the higher of its suite floor and its locked version and marks it held
**Then** `--lock-diff` against the merge base writes `bmad-method >=6.12.4` and `bmad-module-skill-forge >=12.0.0` and changes no other run floor, a second run changes nothing, the mode needs no network, and it is refused together with `--journal` or `--offline`; and in every mode a held member is never raised above the higher of its suite floor and its locked version, or above its suite floor alone when the lock does not hold it
**And** the estate reconcile's call is unchanged, and the journal mode differs only where a held member would have been raised past the lock; the generated block is written by the generator only; CFE's pull-request lane passes; `DW-steward-100-9-2` is closed with file:line evidence; and `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass
**Status:** done
