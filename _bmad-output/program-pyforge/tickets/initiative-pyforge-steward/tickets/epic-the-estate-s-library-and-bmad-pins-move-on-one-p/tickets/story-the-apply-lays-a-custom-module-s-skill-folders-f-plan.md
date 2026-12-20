---
title: "100.12: The apply lays a custom module's skill folders from the locked package"
type: bugfix
ticket: 12
created: '2026-12-06'
status: done
story: 100-12-the-apply-lays-a-custom-module-s-skill-folders-from-the-locked-package
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/data/bmad_core_releases/6.12.4.yaml'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py'
  - 'docs/how-to/upgrade-bmad-core.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-100-12-the-apply-lays-a-custom-module-s-skill-folders-from-the-locked-package.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-library-and-bmad-pins-move-on-one-p/tickets/story-skill-forge-moves-to-12-0-0-with-the-core-throug-plan.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/upgrade-bmad-core.md
  - _skf-learn/troubleshooting.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** STEWRD-CAP-15's success line reads "after apply the module's skill dirs equal its packaged source". Two things break it. The 6.12 core installer clones a custom module's repository at the ref its own cache record names and ignores the `--pin` the duty passes, so the operator's apply of 2026-12-06 wrote Skill Forge 12.0.0 skills over a module pinned at 3.0.0 (`DW-steward-100-10`). And no installer writes `.claude/skills/shared/` or `.claude/skills/knowledge/` on this estate (the module's configuration reads `ides: [other]`), while fifteen scripts in seven 12.0.0 skills load helpers from `shared/scripts` beside the skills; the duty's verification reads the `<module>-*` folders only, so those two folders held Skill Forge 2.x files unseen until Story 100.10 replaced them by hand (`DW-steward-100-10-2`).

**Approach:** The lock pins the module's package, and the release catalog already names its `packaged_source`. After the core installer and the module's own installer have run, the apply lays each `<module>-*` skill folder, and each folder the catalog names as loaded from beside the skills, from that packaged source: a folder that differs is replaced whole, a folder that is equal is not touched. The verification reads the named folders too. This needs nothing of the installer: whatever ref it cloned, the tree ends equal to the locked package. Making the installer hold the pin (a versioned or local `--custom-source`) was considered and not taken: a same-version apply is refused as a no-op (STEWRD-CAP-14), so that path could not be proven before the move to v7, which replaces the installer.

Ledger key: `100-12-the-apply-lays-a-custom-module-s-skill-folders-from-the-locked-package`. Type / Effort / Deps: fix / M / S-100.10. Flag: none (a fix: it makes a shipped capability's success line true).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-15 (custom-module awareness), amended in one clause of its intent and in its success line by the memlog decision of 2026-12-06 and the render the operator approved; no AD moves.

## Boundaries & Constraints

**Always:**
- Lay a folder only from the catalog's `packaged_source`, and only when that source holds the folder.
- Replace a differing folder whole; leave an equal folder untouched, so a converged tree sees no write.
- Skip `__pycache__` when comparing and when copying: a helper that ran leaves one beside it, and that is no difference.
- Say in the module's notes which folders were laid, and why.
- Write each new test first and show it red against the code before the fix.

**Never:**
- Never run the apply, `estate realize --yes` or a raw installer from an agent session.
- Never add, rename or remove a key of the duty's JSON report, an exit code or a flag: what the step did goes in the existing notes.
- Never delete a `<module>-*` folder the packaged source does not ship, and never touch a folder outside `.claude/skills/`.
- Never lay a folder when the catalog names no `packaged_source` or the source is absent: report it and leave the tree alone.
- Never change the core installer's argv.

## Acceptance Criteria

**Given** the 6.12 core installer clones a custom module's repository at the ref its own cache record names and ignores the `--pin` the duty passes, so the operator's apply of 2026-12-06 wrote 12.0.0 skills over a 3.0.0 module (`DW-steward-100-10`); no installer writes `.claude/skills/shared/` or `.claude/skills/knowledge/` on this estate, the duty's verification reads the `<module>-*` folders only, and those two folders held Skill Forge 2.x files under 12.0.0 skill scripts until Story 100.10 replaced them by hand (`DW-steward-100-10-2`); the release catalog names each custom module's packaged source, which the lock pins
**When** the release catalog may name, for a custom module, the folders its skill scripts load from beside the skills; after the core installer and the module's own installer have run, the apply replaces whole each `<module>-*` skill folder and each such named folder that differs from the packaged source, and says which it replaced; and the verification reads the named folders as well
**Then** on a tree whose skill folders, `shared` or `knowledge` differ from the packaged source, the custom-module phase leaves each equal to it and its report names each folder it laid; on a tree already equal it writes nothing; a module with no packaged source is reported and left alone; and the verification reports a named folder that differs or is missing
**And** no report key, exit code or flag of the upgrade duty changes; the 6.12.4 catalog names `shared` and `knowledge` for `skf`; the how-to says what the apply lays and that a `--pin` does not hold a custom module's skills; `DW-steward-100-10` and `DW-steward-100-10-2` are closed with file:line evidence; both steward suites, `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass

- **AC1 — The new tests of the custom-module phase pass.** Expected: exit 0; each new test fails against the code before the fix (shown red in the Spec Change Log).

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py -q -p no:cacheprovider -k "lays or laid or beside_the_skills or swap or partial_copy"
  ```

- **AC2 — The whole apply module's tests pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py src/shared/packages/pyforge-steward/tests/unit/test_upgrade_preflight.py -q -p no:cacheprovider
  ```

- **AC3 — The 6.12.4 catalog names the two folders for `skf`, and the duty loads it.** Expected: both exit 0.

  ```bash
  python3 -c "import yaml,sys; c=yaml.safe_load(open('src/shared/packages/pyforge-steward/src/pyforge/steward/data/bmad_core_releases/6.12.4.yaml')); m=[x for x in c['custom_modules'] if x['name']=='skf'][0]; sys.exit(0 if m.get('beside_skills')==['shared','knowledge'] else 1)"
  ```

  ```bash
  pixi run --frozen -e pyforge-guild pyforge steward upgrade bmad-core --target 6.12.4
  ```

- **AC4 — On this tree, the duty's own verification reads the sixteen skill folders and the two named folders as equal to the locked package.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -c "import sys,pathlib; from pyforge.steward import upgrade as u; m=[x for x in u.load_custom_modules(u.load_release_catalog('6.12.4')) if x.name=='skf'][0]; v,notes=u._verify_custom_module_skill_dirs(pathlib.Path('.'),m); print(v, notes); sys.exit(0 if v is not None and v.ok and v.expected==18 and v.equal==18 else 1)"
  ```

- **AC5 — The how-to states what the apply lays and that a pin does not hold a custom module's skills.** Expected: exit 0.

  ```bash
  python3 -c "import sys; t=open('docs/how-to/upgrade-bmad-core.md',encoding='utf-8').read(); sys.exit(0 if 'beside_skills' in t and 'packaged source' in t and 'does not hold' in t else 1)"
  ```

- **AC6 — Both steward suites pass.** Expected: both exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -p no:cacheprovider -n auto
  ```

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta -q -p no:cacheprovider -n auto
  ```

- **AC7 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC8 — The repo-scope detectors pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

- **AC9 — The full local gate passes.** Expected: exit 0.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-15, amended (its intent no longer says a catalog pin stops the cache drift); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the third entry dated 2026-12-06.
- Rulings: the operator's words of 2026-12-06, shown the five deferrals of Stories 100.9 and 100.10: "how many of these should we solve here ... we dont want to leave broken windows", and, asked how many, "Solve all five here".
- Epic: Epic 100, done; this Story joins it, and the ledger roll-up reopens and closes the epic key.
- Ledger key: `100-12-the-apply-lays-a-custom-module-s-skill-folders-from-the-locked-package`.
- Closes: `DW-steward-100-10` and `DW-steward-100-10-2`.
- Landing: branch `bmad-v7-addendum-2026-12-06`, the same PR as Stories 100.8 to 100.10, label `maintenance`.
- Not proven here, and said so: no apply runs for this Story. A same-version apply is refused as a no-op, so the step's first run beside the real installer is the next apply. The unit tests drive the whole custom-module phase on a fixture tree.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-06: minted on branch `bmad-v7-addendum-2026-12-06` from the station Dream's third entry of that date. Status `ready-for-dev`; the ledger key reads `backlog`.
- 2026-12-06: implemented.
  - **Red first.** The seven new tests (twelve cases) were written before the code. Against the code before the fix, eleven cases failed and one passed: `test_apply_lays_nothing_when_the_packaged_source_is_absent` is a guard on a state the fix must not disturb, so it has no red form.
  - **A test whose asserted behaviour this Story changes.** `test_apply_custom_module_skill_dir_mismatch_is_a_finding_not_a_gate` asserted that a skill folder an installer left different from the packaged source stays different and is reported. The apply now repairs that folder, so the test is replaced by `test_apply_lays_a_custom_module_skill_dir_that_differs_from_the_packaged_source` on the same fixture. That the verification is a finding and not a gate is still asserted, by `test_verification_reports_a_folder_beside_the_skills_that_differs_or_is_missing` and by the existing core-failure test, where nothing is laid and `skf-campaign` is still reported missing.
  - **The code** (`src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py`). A custom-module catalog entry may carry `beside_skills`, a list of plain folder names (`:577`, parsed at `:614`; a name with a path separator or a leading dot is refused, `:634`). `_lay_custom_module_skill_dirs` (`:1809`) replaces whole each `<module>-*` folder and each `beside_skills` folder that differs from the packaged source or is missing, copying beside the folder first and swapping (`:1794`), and returns the names it laid. The custom-module phase calls it after a clean run of the module's own installer and before the verification (`:1936`); a failed core or own installer lays nothing. `_verify_custom_module_skill_dirs` (`:1739`) reads the same set of folders. Both compare without `__pycache__` (`:1715`): the fingerprint the verification used before counted a compiled helper as a mismatch.
  - **Boundary line corrected.** The Always line on `__pycache__` said "as the existing fingerprint does"; the existing fingerprint did not skip it. The line now states the rule alone.
  - **No report key, exit code or flag changed.** What the step did is in the module's notes and one line of the report's notes. `CustomModuleDef` gained a field; it is catalog input and is not serialized.
  - **The catalog and the how-to.** `6.12.4.yaml:141` names `shared` and `knowledge` for `skf`. `docs/how-to/upgrade-bmad-core.md` says what the apply lays, that a `--pin` does not hold a custom module's skills, and that the step has not yet run beside the real installer.
  - **AC4's command corrected.** It called a loader the module does not have; it now reads the catalog through `load_release_catalog` and `load_custom_modules`.
  - **Green.** AC1 exit 0 (12 passed); AC2 exit 0 (119 passed); AC3 exit 0 for both; AC4 exit 0 (18 folders expected, 18 equal, on this tree); AC5 exit 0; AC6 exit 0 for both (unit 4,342 passed and 5 skipped; meta 569 passed and 3 skipped). `ruff check` and `ruff format --check` pass on both changed files.
  - **Not proven here.** No apply ran: a same-version apply is refused as a no-op. The next apply is the step's first run beside the real installer.
  - Status `in-review`. AC7 to AC9 are read after the reconcile of the whole change.
- 2026-12-06: the independent review at `17b5e072b0`: fail, one blocker. The session checked each finding before acting on it.
  - **Blocker: the verdict "a mismatch is a finding, not a gate" had lost its only test.** The entry above says it "is still asserted" by two tests. It was not: one checks the function and a note, and the other is the core-failure case, where the module's verdict is false anyway. Making the verification a gate would have passed every test. `test_a_folder_that_cannot_be_laid_is_a_finding_and_not_a_gate` (`test_upgrade_apply.py:1457`) restores it at the level of the apply: clean installers, a lay that fails, the folder as it was, the "could not lay" note, `verification.ok` false, and the module's and the report's verdicts true. It is a guard on behaviour that did not change, so it has no red form against the code; with the verification made a gate in the module it is the one test of 91 that fails, shown by a mutation that was reverted.
  - **Two failure paths misbehaved.** The step fingerprinted the installed folder outside its `try`, so a file it could not read raised out of the step and would have stopped the apply; and it deleted the old copy before renaming the new one in, so a failure in between left the folder half deleted. Now a read, a copy or a swap that fails is a note and the folder is as it was: the old copy is renamed aside, the new one renamed in, and the old one renamed back when that fails (`upgrade.py:1809`). The verification counts a folder it cannot read as mismatched and says so (`:1738`). Both shown red first: `test_an_unreadable_file_is_reported_and_nothing_is_laid_for_its_folder` failed with `PermissionError`, and `test_a_swap_that_fails_midway_leaves_the_folder_as_it_was_and_nothing_is_laid` found the folder emptied.
  - **Scope, probed safe by the reviewer and now tested.** A link at a folder's place is unlinked and never followed; a `<module>-*` folder the package does not ship is neither laid over nor removed; and the no-source test now asserts the tree is as the installers left it. These three are guards.
  - **STEWRD-CAP-15 needed a text change.** Its intent said "an optional catalog pin stops the channel-`next` cache drift", which this change disproved. The citations above said "realized with no text change". Asked, the operator ruled "Amend now (Recommended)"; the clause is corrected on the Spec's memlog and rendered into `SPEC.md` by a script that asserts each anchor once, the route that answer approved.
  - **The caveat was missing in four places.** That the step has not run beside the real installer is now also in the catalog's comment, the Dream's entry, the resolution of `DW-steward-100-10-2` and the knowledge base; the Spec's memlog carries it in the decision line that amends STEWRD-CAP-15's neighbour and in this change's last reconcile line.
  - **Lines.** The step is at `upgrade.py:1845` and its call at `:1975` after these changes; the catalog field is at `6.12.4.yaml:143`.
  - **Green.** AC1 exit 0 (17 passed); AC2 exit 0 (124 passed). AC3 to AC6 are re-read at close-out. `review_loop_iteration` reads 1.
- 2026-12-06: the independent review's fourth pass at `35f03c18df`: pass, with two minor findings on the swap, both fixed, tests first.
  - **"As it was" had two holes.** When the rename of the new copy and the rename back of the old one both failed, the folder was missing, the old copy sat beside it as `.<name>.replaced`, the note said only "could not lay", and the next run deleted that copy before copying. Now the error names where the old copy is kept, and a run that finds that copy and no folder puts it back before anything else, which also covers a run killed between the two renames. `test_a_swap_whose_way_back_also_fails_says_where_the_old_copy_is_and_the_next_run_restores_it` and `test_an_interrupted_swap_is_undone_even_when_the_copy_then_fails` both failed before the change.
  - **Leftovers.** A partial copy that cannot be removed is now named in the error (`.<name>.laying`). Neither leftover name is ignored by git, on purpose: after a failed apply they show in the review branch's status.
  - **The team-memory record** on this step now says it has run in unit tests only.
  - Not verified, as the review says: whether Claude Code's own skill discovery reads a dot folder under `.claude/skills/`.
- 2026-12-06: the independent review's fifth pass at `9a9ece7249`: pass, with two minor findings.
  - **"A partial copy is named" was unpinned.** `test_a_partial_copy_that_cannot_be_removed_after_a_failed_swap_is_named` pins it; it is a guard, the code already said so.
  - **AC1's selector missed the swap tests.** It now selects them as well.
- 2026-12-06: closed. The independent review passed this Story (the fourth and fifth passes); its findings and what each became are in the entries above. Status `done`; the ledger key reads `done`. The repo-scope detectors and the full local `pr-preflight` are read on the branch's head commit before the push.
- 2026-12-06: the full local `pr-preflight` at `16c64739b5` passed every lane but `preflight-prove-rows`, which exited 2. The lane proves a `fixed` row at the commit that wrote its `fixed:` line, and this branch wrote the lines in record commits after the commits that fixed the code, so the lane read a record commit as the fix (`ba46c08744`) and could not judge the row. The operator, shown this, ruled "Already fixed (Recommended)": the row reads `already fixed`, naming the Story and its commit, and the by-hand fail-first run the how-to describes (`docs/how-to/run-a-deferral-burn-down.md`, step 2) is recorded here.
  - **`DW-steward-100-10` and `DW-steward-100-10-2`, by hand.** A scratch copy of the steward package at commit `4857e9a3e1` (`git archive`, outside the checkout), run in `pyforge-steward` with the copy's sources first on `PYTHONPATH`. With `upgrade.py` and `data/bmad_core_releases/6.12.4.yaml` as the commit's parent held them, each of the three nodes exits 1: `test_apply_lays_a_custom_module_skill_dir_that_differs_from_the_packaged_source` on `assert not True` (the file the installer left is still there), `test_apply_lays_the_folders_beside_the_skills_no_installer_writes` on `assert {} == {...}` for `skf-campaign` (nothing was laid), and `test_verification_reports_a_folder_beside_the_skills_that_differs_or_is_missing` on `assert 2 == 4` (the verification read two folders). With the two files as the commit holds them: exit 0, 3 passed.

## Criteria from v6 epics.md (Story 100.12)

As the operator whose apply of core 6.12.4 wrote Skill Forge 12.0.0 skills over a module pinned at 3.0.0,
I want the apply to leave a custom module's skill folders, and the shared folders its scripts load from, equal to the package the lock holds,
So that the pin holds whatever the core installer fetched, and no folder beside the skills goes stale unseen.

**Type:** fix • **Effort:** M • **Deps:** S-100.10 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-15 (custom-module awareness: "after apply the module's skill dirs equal its packaged source", and its shared resources land coherently), amended in one clause by the memlog decision of 2026-12-06: its intent no longer says a catalog pin stops the cache drift; no AD moves • Dream 2026-12-06 (the third entry of that date)
**Flag:** none (a fix, spec-feature-flag-governance Q1: it makes a shipped capability's success line true)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py` (the custom-module phase: the catalog's custom-module entry, a step that lays the folders, the skill-folder verification), `src/shared/packages/pyforge-steward/src/pyforge/steward/data/bmad_core_releases/6.12.4.yaml`, `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py`, `docs/how-to/upgrade-bmad-core.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`, the memlog of each Spec the baseline names and `scripts/.spec-surface-baseline.json`
**Spec:** `planning-artifacts/specs/spec-100-12-the-apply-lays-a-custom-module-s-skill-folders-from-the-locked-package.md`
**Given** the 6.12 core installer clones a custom module's repository at the ref its own cache record names and ignores the `--pin` the duty passes, so the operator's apply of 2026-12-06 wrote 12.0.0 skills over a 3.0.0 module (`DW-steward-100-10`); no installer writes `.claude/skills/shared/` or `.claude/skills/knowledge/` on this estate, the duty's verification reads the `<module>-*` folders only, and those two folders held Skill Forge 2.x files under 12.0.0 skill scripts until Story 100.10 replaced them by hand (`DW-steward-100-10-2`); the release catalog names each custom module's packaged source, which the lock pins
**When** the release catalog may name, for a custom module, the folders its skill scripts load from beside the skills; after the core installer and the module's own installer have run, the apply replaces whole each `<module>-*` skill folder and each such named folder that differs from the packaged source, and says which it replaced; and the verification reads the named folders as well
**Then** on a tree whose skill folders, `shared` or `knowledge` differ from the packaged source, the custom-module phase leaves each equal to it and its report names each folder it laid; on a tree already equal it writes nothing; a module with no packaged source is reported and left alone; and the verification reports a named folder that differs or is missing
**And** no report key, exit code or flag of the upgrade duty changes; the 6.12.4 catalog names `shared` and `knowledge` for `skf`; the how-to says what the apply lays and that a `--pin` does not hold a custom module's skills; `DW-steward-100-10` and `DW-steward-100-10-2` are closed with file:line evidence; both steward suites, `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass
**Status:** done
