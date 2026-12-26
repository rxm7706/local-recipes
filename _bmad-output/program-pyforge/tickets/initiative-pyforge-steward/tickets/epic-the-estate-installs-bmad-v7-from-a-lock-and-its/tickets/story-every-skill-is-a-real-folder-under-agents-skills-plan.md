---
title: '164.9: Every skill is a real folder under `.agents/skills/`, and each harness folder holds only links'
type: chore
ticket: 9
created: '2026-12-11'
status: done
story: 164-9-every-skill-is-a-real-folder-under-agents-skills-and-each-harness-folder-holds-only-links
spec: spec-pyforge-steward
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: [".agents/skills/", ".claude/skills/", ".devin/skills/", ".gitignore", ".dockerignore", "docs/governance/estate-skills.toml", "scripts/skill_tree_move.py", "tests/scripts/test_skill_tree_move.py", "scripts/skill_lock_check.py", "tests/scripts/test_skill_lock_check.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py", ".github/workflows/pyforge-station-tests.yml", "src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/cfe_surface.py", "src/shared/packages/pyforge-testing-kit/tests/unit/test_cfe_surface.py", "src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-the-installed-bmad-skills-come-from-one-module-s-plan.md
  - .claude/skills/conda-forge-expert/SKILL.md
warnings: []
deferred:
  - summary: >-
      No harness was run on the moved tree: whether each of the seven loads an estate skill and a locked skill through
      its folder is owed to an operator check.
    evidence: |-
      2026-12-12, steward Story 164.9 build. The folder each harness reads is the module set's
      (`docs/governance/bmad-module-set.toml`, lines 15 and 16): claude-code `.claude/skills/`, devin `.devin/skills/`, cursor,
      antigravity, codex, github-copilot and gemini-cli `.agents/skills/`. From the file system, through each of the
      three folders, `conda-forge-expert/SKILL.md` and `pyforge-steward/SKILL.md` (estate) and
      `bmad-founder-agent-advisor/SKILL.md` (locked) resolve to a SKILL.md under `.agents/skills/` whose `name:` is the
      skill's. Not run, all seven: this build may start no other AI harness, and the Claude Code session that built it
      reads the primary checkout's skills, not this worktree's. Closes when the operator has opened each harness on
      the moved tree and seen one estate skill and one locked skill load, or named the harness that cannot.
    location: docs/governance/bmad-module-set.toml:15
    severity: medium
  - summary: >-
      An existing checkout that updates across the move loses the ignored machine-local files inside each moved skill
      folder, the three mapping caches among them, and keeps two ignored entries that the layout check then reports.
    evidence: |-
      2026-12-12, steward Story 164.9 build, probed on a scratch clone and reproduced by the Story's review: at
      6d820d9063, an ignored `.claude/skills/conda-forge-expert/pypi_conda_mappings/unified.json`, the other two caches,
      an ignored `__pycache__/` there, an ignored `.claude/skills/caveman/` and an ignored
      `.claude/skills/export-skill-result-latest.json` were planted; `git checkout` of the Story's tip exited 0, the
      caches and the `__pycache__/` were gone (git removes ignored files where a tracked path needs the place), and
      `caveman/` and the export result remained, now untracked, so `scripts/skill_lock_check.py` exits 1 with four
      findings (`layout` and `unknown` for each). An untracked file that is not ignored inside a moved folder blocks the
      checkout ("would lose untracked files") and nothing changes. The primary checkout holds `.claude/skills/caveman/`
      today. `scripts/sync_pypi_mappings.py` re-makes the three caches (`unified.json`, `by_pypi_name.json`,
      `by_conda_name.json`).
      The Story's re-review adds: `.gitignore` ignores `.agents/skills/caveman/` alone, so a caveman install that
      writes or links `.claude/skills/caveman` would show as an untracked entry the check reports (no installer was
      run to see it).
      Closes when the operator has re-made the mapping caches after the merge and moved the caveman folder and any
      export result out of `.claude/skills/`, and Story 164.13 has moved the caveman install (named in the Story's And).
    location: .gitignore:786
    severity: medium
  - summary: >-
      The four conda-forge-expert guards refuse a sanctioned `retro(cfe):` commit made before the move, once its branch
      merges the move: the guard looks for the changelog at its new path only.
    evidence: |-
      2026-12-12, found by the review of steward Story 164.9 (one full review, operator ruling (bx)). The kit's surface
      (`src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/cfe_surface.py`, since round 2) matches the old
      folder in commits made before the move, and its `CFE_CHANGELOG_PATH` is the new path alone; the guard
      (`src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/branch_diff_guard.py`, line 273) asks that the
      changelog at that one path moved in the commit. On a scratch clone, a branch cut at 6d820d9063 with a
      `retro(cfe):` commit that moved the old `.claude/skills/conda-forge-expert/CHANGELOG.md` drew "not sanctioned"
      from atlas's, mason's, marshal's and steward's `not_replaced` guards, before and after the move was merged into
      it; rebased onto the move it passed, since git follows the rename. On the tree itself the four guards pass, and
      a commit after the move is judged rightly (an edit with no `retro(cfe):` subject or no changelog is flagged, a
      sanctioned one passes, a changed harness link is flagged). Until it is fixed, a branch cut before the move that
      touches the conda-forge-expert skill is rebased onto the move, not merged with it. Closes when the guard accepts
      the changelog at either path for a commit that touches the old folder: Story 164.11 owns the kit's matcher and
      marshal's Story 139.21 its mirror.
    location: src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/branch_diff_guard.py:273
    severity: medium
  - summary: >-
      The move script does not finish a run that was interrupted after its `git mv` and before it wrote the links.
    evidence: |-
      2026-12-12, found by the review of steward Story 164.9. `scripts/skill_tree_move.py` (`_movers`, line 86, and the
      `git mv` at line 177): on a scratch clone the reviewer stopped a run after the `git mv`; a second run printed
      "moved 64", exited 0 and left the first entry's links absent, and only `scripts/skill_lock_check.py` named them.
      The other partial states are handled: a dirty partial state is refused with exit 2 and nothing changes, and a
      committed partial state (one entry moved) completes to the same tree. The script removes old links only, never
      content. It ran once, for this Story, and the layout check holds the result. Closes when the script writes the
      links of an entry it finds already moved, or is removed once no Story needs it.
    location: scripts/skill_tree_move.py:86
    severity: low
  - summary: >-
      Two mutants of the layout check survive its tests: one that reports only the first dangling link below an entry,
      and one that drops the words "which does not resolve" from the layout finding.
    evidence: |-
      2026-12-12, found by the re-review of steward Story 164.9 (operator ruling (bx)), which ran 38 mutants on the
      check at `3f51575c35`. `tests/scripts/test_skill_lock_check.py` plants no two dangling links in one entry, so a
      mutant of the nested-link rule in `scripts/skill_lock_check.py` (lines 553 to 595) that reports only the first is
      not noticed; and no case asserts the suffix ", which does not resolve" of the `layout` finding (line 458).
      Neither changes a verdict: the check still exits 1 and names a path. Closes with one case that plants two
      dangling links in one estate skill and expects both lines, and the suffix added to the `resolves=False` case of
      `test_a_link_at_the_top_of_the_real_tree_is_named`.
    location: tests/scripts/test_skill_lock_check.py:786
    severity: low
  - summary: >-
      The layout check's walk below a skill folder does not skip a path git ignores there, so an ignored dangling
      link inside a tracked skill folder fails the check.
    evidence: |-
      2026-12-12, found by the re-review of steward Story 164.9. `scripts/skill_lock_check.py` (the nested-link rule,
      lines 553 to 595) walks each entry of `.agents/skills/` on disk and does not ask git whether a path below it is
      ignored; its docstring says only that an entry git ignores is not walked. A dangling link that a nested
      `.gitignore` ignores (the reviewer planted one in a `.venv` below a skill folder) exits 1. The tree holds no such
      link today. Closes when the walk skips a link git ignores, or the docstring states the limit.
    location: scripts/skill_lock_check.py:553
    severity: low
---

<intent-contract>

## Intent

**Problem:** after Story 164.1 the locked BMAD skills are real, tracked folders under `.agents/skills/` with a relative link for each in `.claude/skills/` and `.devin/skills/`, while the estate's own entries are still real folders under `.claude/skills/`, and nine older links under `.agents/skills/` point back into them. The operator ruled one real tree for everything (2026-12-07 (bd): 'One real tree for everything'), for the seven harnesses of (x): 'Several harnesses' and (aa): 'All seven'.

**Approach:** a tracked script moves every entry of `.claude/skills/` to `.agents/skills/<name>` by `git mv`, content unchanged, removes the old link under `.agents/skills/` that each move replaces, and leaves a relative link `../../.agents/skills/<name>` in `.claude/skills/` for every entry and in `.devin/skills/` for every skill (an entry with a top-level `SKILL.md`). The seven `.gitignore` lines and two `.dockerignore` lines that name a `.claude/skills/` path name the path under `.agents/skills/`. The lock check of Story 164.1 is extended into the layout check. The tests come first, red.

Ledger key: `164-9-every-skill-is-a-real-folder-under-agents-skills-and-each-harness-folder-holds-only-links`. Type / Effort / Deps: chore / L / S-164.1 (done). Flag: none (a chore).

### Readings this Story makes

1. **Where the check and the move script live.** The layout check extends `scripts/skill_lock_check.py` of Story 164.1 rather than standing beside it: it reads the same inputs (the three folders, the lock, the module set, the estate's list), its docstring and its two deferred rows (DW-steward-164-1-4, DW-steward-164-1-5) already name this Story, the live-tree case `test_this_repository_passes` already runs it on every pull request through `tests/scripts` (the `detectors` workflow), and Story 165.2's upgrade gate and Story 164.13 call one command, `skill-lock-check`. It stays out of `scripts/detectors.py` (`DETECTOR = None`). The move script is `scripts/skill_tree_move.py`, beside it, with its test `tests/scripts/test_skill_tree_move.py`; stdlib only, so both run in `pyforge-ci`. No pixi task is added for the move script (it runs once in A and is a no-op after), so `pixi.toml` and `pixi.lock` do not change.
2. The lock holds 58 skills, not 41, and the estate's list names exactly the 65 real entries. After the move: 123 links in `.claude/skills/`, 119 in `.devin/skills/` (61 + 58), 123 real entries in `.agents/skills/`, the 9 old links gone. Nothing under `.claude/skills/` is untracked or ignored in the build worktree, and no file there is CRLF in git's eyes (`git ls-files --eol`); the CRLF file the Given names, `bmad-brainstorming/assets/brain-methods.csv`, is a locked skill already under `.agents/skills/` and does not move.
3. **The ignore lines are at different line numbers.** `.gitignore` 786, 787, 788 (the three mapping caches), 820 (the export result files), 955 (`caveman/`), 990 and 991 (the negations that keep the `error_logs` fixtures, `unmatched.log` among them, tracked), not 986 and 987; `.dockerignore` 132 and 287 as the Given says. Each rule names the same path under `.agents/skills/`; the comments around them are not this Story's lines (recorded for the lead).
4. **The rules the check gains.** `layout`: every entry of `.claude/skills/` and `.devin/skills/` is a link, ignored or not, and every entry of `.agents/skills/` that is not locked is real (a top-level link there is named, resolving or not; DW-steward-164-1-4). `link`: every locked skill and every skill of `.agents/skills/` has a tracked relative link in both harness folders that resolves to `.agents/skills/<its name>`, every non-skill entry one in `.claude/skills/`, and every link in either folder resolves to the entry of its own name (a link whose text is the right form but whose entry is absent is named). `untracked`: every entry of `.agents/skills/` that is not locked and not ignored has a tracked file. The `unknown` rule (an entry in neither the lock nor the estate's list) and the `estate` rule (an estate name that a module-set row or the lock names) of Story 164.1 already cover those two failures of the Then; their tests are restated on the new layout. A link git ignores need not be tracked (a machine-local tool's link).
5. **The move commit and the CFE guard.** git reads a pure rename by default (`diff.renames` is unset, git 2.53.0), so `git show --name-only` lists `.agents/skills/conda-forge-expert/CHANGELOG.md` and not the old path. `branch_diff_guard.unsanctioned_commits` takes the CFE CHANGELOG at `.claude/skills/conda-forge-expert/CHANGELOG.md` (`cfe_surface.py`), so the guard may read the move commit as one that touches the CFE surface without moving the CHANGELOG, until Story 164.11 re-points `cfe_surface.py` (and marshal's Story 139.21 its mirror). The commit still carries a `retro(cfe):` subject and moves the CHANGELOG; the guard's result is recorded, and a red there is named to Story 164.11.
6. **Writers that put a real entry back into `.claude/skills/`.** Skill Forge's export and `caveman-install` write real entries into `.claude/skills/`; after the move the check names each as `layout`, and `.claude/skills/caveman/` is no longer ignored. Repairing the writers is Story 164.13's and marshal's seed kit's, not this Story's.
7. **The station skills.** Through `.agents/skills/pyforge-<station>/` a harness now sees the versioned folder (`<version>/`, `active`, a top `SKILL.md` link) where the old link showed the compiled folder; recorded for scribe's lane, not changed here.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-191 (as amended 2026-12-07 for rulings (x), (aa) and (bd)): this Story builds the one real tree, the links and the layout rules of the check. Works with STEWRD-CAP-193 and STEWRD-CAP-197. No AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red, on the untouched check, with the rule removed, or on a planted input.
- Move by `git mv` of whole entries; change no byte inside a skill.
- Run the Skills CLI only on a committed tree, with `DO_NOT_TRACK=1`.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never run setup, the cleanup, `steward estate realize`, `steward provision`, `bmad-tea-install`, `pr-preflight` or `detectors-ci`; never change `_bmad/`.
- Never change a surface glob, a the initiative ticket, a memlog, a ledger, `tickets.toml`, the spec-surface baseline, the roadmap, the docs map or a Dream.
- Never change `scripts/lint_types.py`, `docs/map.yaml`, `docs/foundry/creative/` or `docs/foundry/founder/` (Story 164.2's).
- Never weaken a test of another lane that fails because the tree moved; name the lane and the Story that repairs it.

## Acceptance Criteria

**Given** after Story 164.1 the locked skills are real folders under `.agents/skills/` and the estate's own entries are still real under `.claude/skills/`
**When** a tracked script moves every entry of `.claude/skills/` to `.agents/skills/<name>`, leaves the links, the ignore lines name the new paths, the estate's list names every entry the lock does not hold, and a check reads the three folders, the lock, the module set and the list
**Then** the harness folders hold no real file or folder, and the check exits 1, naming the path, on each planted failure the Story's Then lists; the move script's test holds the digests and a second run changes nothing; the tree is clean after the commit and a fresh clone passes; `git check-ignore` reports the moved caches ignored; a re-run of one locked module through the Skills CLI changes no estate entry
**And** both halves of steward's suite pass in `pyforge-steward` and the layout check passes; the evidence names each other lane still red and the Story named to repair it

**Commands (each verdict read from its exit code):**

- `.pixi/envs/pyforge-ci/bin/python -m pytest -q -p no:cacheprovider tests/scripts/test_skill_lock_check.py tests/scripts/test_skill_tree_move.py` exits 0; each new case is red first on the untouched check, on a stub move script, or with its rule removed on a scratch copy.
- `.pixi/envs/pyforge-ci/bin/python scripts/skill_tree_move.py` exits 0 on the start tree and again, with no change, on the committed tree.
- `pixi run --frozen -e pyforge-guild skill-lock-check` exits 0 on the committed tree and on a fresh `git clone` of it.
- `git status --porcelain` is empty after each commit; `git check-ignore -v` names the three caches, an export result file and `caveman/` under `.agents/skills/`, and `unmatched.log` stays tracked.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` and `pyforge-steward-live-test`, `pixi run --frozen -e pyforge-guild steward-share-tree-test` and `lint-types` exit 0.

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-191 (as amended 2026-12-07 for rulings (x), (aa) and (bd)); FR-65; works with STEWRD-CAP-193 and STEWRD-CAP-197; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-12-07 entries that record rulings (x), (aa) and (bd) and the rehearsal's one-tree report, and the 2026-12-11 entries on the wave and the bundled Skills CLI.
- Epic: Epic 164, wave 1 of the execution branch (`bmad-v7-wave-1-2026-12-11`); this Story's branch is `v7-w1-s164-9`, cut from the wave's branch at `6d820d9063`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)': both halves of steward's suite and the layout check, with each other lane left red named beside the Story that repairs it.
- Round 2 (2026-12-12): a decision of the lead session under operator ruling (cd), not the operator's words, recorded (per the round-2 brief) in steward's Dream on the wave branch as "Story 164.9 takes the station-tests filters, the testing kit's surface and the trigger-map test from Story 164.11": the Surface gains the `on.paths` lists and live-path arrays of `.github/workflows/pyforge-station-tests.yml`, the kit's `cfe_surface.py` and its test, and `test_station_tests_trigger_map.py`, because Story 164.11 waits on the fold and by ruling (p) this Story is not done with steward's suite red.
- Spec surface, ledger key, `tickets.toml` Status line and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

**Built and committed; the bar is met after round 2 (2026-12-12).** Round 1 left steward's live half red on four tests that read the workflow's path arrays, the kit's `cfe_surface.py` and the trigger-map test. Round 2 took those lines (see *Binding*), and on `25676a6b97` both halves of steward's suite, `steward-share-tree-test`, the layout check, `lint-types` and the kit's suite exit 0 (*Round 2* below). The bullets after this paragraph are round 1's, as built.

- **Commits.** `f0495df11c` (the check's layout rules, the move script, both tests, this spec), `f1d5feaf4b` (`retro(cfe):`, the move, the nine ignore rules, the estate's list's comments), `2ac96e4984` (two steward readings re-pointed), and the commit that moves this spec to `in-review`.
- **Tests, red first.** The check's test on the untouched check: 33 failed, 72 passed. The move script's test on a stub that exits 0: 12 failed. After: 116 passed (both files, the live-tree case left out before the move) and, in `tests/scripts` on `2ac96e4984`, 2,018 passed with the live-tree case. On scratch copies, 17 mutants of the extended check (each layout, link, untracked and DW-5 rule loosened in turn) and one with the estate rule removed: each turned at least one case red. The ten mutants the DW-5 row lists all pass Story 164.1's 58 cases (`skill_lock_check.py` at `6d820d9063`) and each fails a new case, which closes DW-steward-164-1-5. Both parameters of the top-link case (a dangling link and a resolving one) fail on the untouched check and pass now, which closes DW-steward-164-1-4.
- **The live tree before the move.** The extended check exits 1 with 83 findings (74 `layout`: the 65 real entries in `.claude/skills/` and the 9 old links under `.agents/skills/`; 9 `link`: no `.devin/skills/` link for `conda-forge-expert` and the eight stations). Story 164.1's check exits 0 on the same tree.
- **The move.** `scripts/skill_tree_move.py` exited 0: 65 entries, 1,099 files and nested links, no hash differing; 9 old links removed; 65 links in `.claude/skills/` and 61 in `.devin/skills/`. The commit holds 1,098 renames at 100% similarity, one type change (`.claude/skills/.export-manifest.json`, file to link, its content added at `.agents/skills/`), 125 links and one real file added (`.agents/skills/.export-manifest.json`), 9 links removed and 3 files changed (the count read "126 links added" until the review; corrected at `done`). After it: `git status --porcelain` empty; 123 links in `.claude/skills/`, 119 in `.devin/skills/`, 123 real entries and no link at the top of `.agents/skills/`; `find .agents/skills .claude/skills .devin/skills -xtype l` prints nothing; `skill-lock-check` exits 0.
- **Ignore readings.** `git check-ignore -v` names `.gitignore:786`, `:787`, `:788` (the three caches), `:820` (an export result file) and `:955` (`caveman/`) at their `.agents/skills/` paths, each exit 0. `unmatched.log` stays tracked (blob `c2e92687`), matched by the negation at `.gitignore:991` (`--no-index`). Under `.claude/skills/` the same paths are now beyond a link (exit 128) or not ignored (exit 1).
- **Fresh clone.** A `git clone` of the worktree at `f1d5feaf4b`: `git status --porcelain` empty, no dangling link, the check exits 0, 58 of 58 lock hashes match, `unmatched.log` present. A second run of the move script there prints "nothing to move", exits 0 and changes nothing.
- **The Skills CLI re-run.** On the committed tree, `DO_NOT_TRACK=1 node <bmad-method>/node_modules/skills/bin/cli.mjs add bmad-code-org/BMAD-METHOD/skills/founder#v7.2.1 -s bmad-founder-agent-advisor -a <the seven> -y --json` exited 0, `installed`, hash `ade80402…` (the lock's). `git status --porcelain` and `git diff` are empty after it, so the diff is empty; every one of the 65 estate entries hashes as moved, and the check exits 0.
- **Setup's status, offline.** `setup.py --status` with every update check refused locally reads the same before and after the move (`diff` exit 0).
- **The CFE guard.** `pixi run -e pyforge-atlas python -m pytest src/shared/packages/pyforge-atlas/tests/meta/test_skf_skill_and_persona.py -k not_replaced`: 1 passed at `6d820d9063`, 1 failed after the move. git reads the CHANGELOG's move as a rename, so `git show --name-only` lists only `.agents/skills/conda-forge-expert/CHANGELOG.md`, and the guard looks for `.claude/skills/conda-forge-expert/CHANGELOG.md`. With the CHANGELOG path and the pathspecs pointed at `.agents/skills/` (a probe, nothing changed), `unsanctioned_commits` returns none. Round 2 moved `cfe_surface.py`; the guards pass again (below).
- **Harnesses.** All seven not run; the file-system readings and the operator check are the first `deferred:` entry. Through `.agents/skills/pyforge-<station>/` a harness now sees the versioned folder (`<version>/`, `active`, a top `SKILL.md` link), recorded for scribe's lane.
- Each was red on the move commit, is green now, and still fails on a planted wrong input (an active `-e local-recipes` line in a staged file under `.agents/skills/conda-forge-expert/`; one oracle-map path put back under `.claude/skills/`).
- **Spec-surface, before and after** (`python -m pyforge.doctor.sources spec-surface`, exit 2 both times). Before: 963 drift-presumed (957 scribe, 6 marshal), 10 stale-surface (marshal), 60 ungoverned (58 `.devin/skills/*`, the check, `skills-lock.json`). After: 571 drift (360 mason, 209 unifying-strategy and, since round 2 changed the kit's `cfe_surface.py` and its test, 2 on `spec-pyforge-testing-charter`; the count read 569 until the review), 2,053 drift-presumed (2,047 scribe, 6 marshal), 25 stale-surface (11 marshal, 2 mason, 1 scribe, 2 steward, 9 unifying-strategy), 122 ungoverned (119 `.devin/skills/*`, the check, the move script, `skills-lock.json`).
- **The bar on `2ac96e4984`.** `pyforge-steward-test` exit 0 (2,736 passed, 4 skipped; 33 passed). `pyforge-steward-live-test` exit 1 (4 failed, 2,122 passed, 4 skipped; its second command did not run): `test_skf_steward_skill.py::test_conda_forge_expert_not_replaced` and three trigger-map tests (`test_the_suite_jobs_are_read_from_the_workflow_not_listed`, `test_every_declared_glob_has_a_tracked_representative`, `test_every_read_and_declared_glob_fires_its_job`), all Story 164.11's (the trigger-map test is also on Story 165.5's Surface). `steward-share-tree-test` exit 0 (4 passed), `skill-lock-check` exit 0, `lint-types` exit 0. At `6d820d9063` the live half exits 0 (2,126 passed, 4 skipped; 74 passed).
- **Other lanes, `6d820d9063` against `2ac96e4984`.** The same at both: `pyforge-doctor-scripts-test` (1 failed: governance-currency's live-tree test, scribe's Stories 44.5 and 44.6), `governance-currency` (exit 1, the same 25 references), `pyforge-doctor-live-test` (doctor's writer-token test, doctor's Story 83.8), `pyforge-marshal-test`, `pyforge-scribe-test`, `pyforge-doctor-test`, herald's and warden's skill readers (107 and 52 passed), `bmad-estate-check`, `bmad-drift-check` and `capability-effect` (exit 0, the same 1,118 lines). New at `2ac96e4984`, each with the Story that repairs it: the CFE guard in atlas and marshal (Story 164.11; marshal's Story 139.21 for its copy); marshal's four kit-artifact tests, the `caveman/` rule and the tracked tree read below the link (marshal's Story 139.21, and Story 164.13 for the writer); scribe's `test_station_skills_reach_claude_code_at_depth_one` (scribe's Story 44.7); the CFE suite's 94 errors and 13 failures, each a test that finds `tools/conda_forge_server.py`, `tools/gemini_server.py` or the wrapper folder by counting parents from its own file's real path, now `.agents/tools/…` (Story 164.12, whose Then holds `pixi run -e cfe test`); `test-ci-meta`'s `test_pixi_toml_tasks_reference_existing_scripts`, which counts parents to the wrapper folder the same way (Story 164.12); and `docs-currency`, where five more pages fail and `agent-instruction-notes.md` gains a stale source, each a `sources:` path below the link (doctor's Story 83.14, which resolves a cited source through a harness folder's link). The CFE suite's two failures at `6d820d9063` (`test_bmad_loop_skills_match_installed`, `test_spec_surface_check_green`) fail at both, the second with more findings after the move (the lead's surface reconcile). No new red is unnamed.

### Round 2 (2026-12-12)

- **Commits.** `d2087ce951` (the kit's surface and its test) and `25676a6b97` (the workflow's live-path arrays and the trigger-map test), then the commit that records this paragraph.
- **The workflow.** Each live-path array that named `.claude/skills` now also names `.agents/skills` and keeps the harness folder (atlas, doctor, herald, mason, steward and warden); marshal's, which names `.claude`, gains `.agents/skills`; scribe's six entries below a link (`'.claude/skills/*/SKILL.md'`, `.claude/skills/bmad-agent-scribe`, `.claude/skills/conda-forge-expert/SKILL.md`, two versioned `SKILL.md` paths and `skill-brief.yaml`) become `.claude/skills`, beside the `.agents/skills` it already had. Both `on.paths` lists already carried `.claude/**` and `.agents/skills/**`, so they are unchanged. No job's steps, permissions or required status changed. `python scripts/docs_github_workflows.py --check` exits 0 with no regeneration: the page lists the `on.paths` filters, which did not change.
- **The trigger-map test.** A read, a declared glob or a task path written below a tracked link is now read on the tracked path the link reaches (`tracked_links`, `through_links`, `resolve_read`, `real_path`), and the job must fire both for that path and for the link. Before, such a read had no tracked representative and was dropped without a word: 173 reads across the eight live halves (346 targets now, a real path and a link each). The mason task's `.claude/skills/conda-forge-expert/tests/meta/test_cli_tool_parity.py` and marshal's declared `.claude/skills/conda-forge-expert/SKILL.md` resolve under `.agents/skills/`; no read was dropped and no other station's test file changed. Three tests are new: the resolution itself, and two mutations on mason's live array (drop `.agents/skills`: the real path no longer fires; drop `.claude/skills`: the link no longer fires).
- **The kit.** The surface is `.agents/skills/conda-forge-expert/` (the CHANGELOG at `.agents/skills/conda-forge-expert/CHANGELOG.md`), `.claude/scripts/conda-forge-expert/`, `.claude/tools/conda_forge_server.py`, and the two harness links `.claude/skills/conda-forge-expert` and `.devin/skills/conda-forge-expert` as files. The links are on the surface because git tracks each as one file at its own path, and retargeting one changes the skill that harness loads; a path below a link is not, since git never reports one there. The wrapper folder and the MCP server did not move. As pathspecs, the links also match the old folder in a commit made before the move.
- **Red first.** At `19b64f9b05`, `test_station_tests_trigger_map.py` and `test_skf_steward_skill.py` (`-n 8`): exit 1, 4 failed, 68 passed (the four of round 1). The new kit test on the old kit: exit 1, 9 failed, 8 passed. The restated trigger-map test on the unchanged workflow: exit 1, 3 failed (`test_every_read_and_declared_glob_fires_its_job`, "174 reads do not fire their job", and both new mutations). With `.agents/skills` planted out of atlas's live array, so that it names only `.claude/skills`: the fire test exits 1, "16 reads do not fire their job" (the workflow restored after, `cmp` equal).
- **Green.** Both steward files: 75 passed. The kit test: 17 passed. `pixi run --frozen -e pyforge-testing-kit pyforge-testing-kit-test`: exit 0 (107 passed, 40 deselected; 40 passed, 107 deselected).
- **The bar on `25676a6b97`.** `pixi run --frozen -e pyforge-steward pyforge-steward-test` exit 0 (2,736 passed, 4 skipped; 33 passed); `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` exit 0, both commands (2,129 passed, 4 skipped; 74 passed); `steward-share-tree-test` exit 0 (4 passed); `skill-lock-check` exit 0; `lint-types` exit 0; `git status --porcelain` empty. Skips, read with `-rs`: package half `test_cutover.py:293` (no `bmad_loop` in the env), `test_deferral_flatten.py:49` (the creative-intelligence share not installed), `test_deploy_nic_packs.py:543` and `:566` (one per state of the pack switch); live half `test_session.py:549` (no marshal CLI in the env) and three at `test_lint_types_platform.py:59` (no ruff on the path; they run in `steward-share-tree-test`, which passed). The scoped preflight's filter code is held by steward's own `test_preflight_ci.py` and `test_preflight_selection.py`, both in these runs; `pr-preflight` was not run.
- **The guards that read the kit, with the kit of `19b64f9b05` and then this round's.** Atlas `test_skf_skill_and_persona.py -k not_replaced`: 1 failed, then 1 passed. Mason `test_skf_mason_skill.py`: 1 failed and 8 passed, then 9 passed; `test_persona_consults_cfe.py`: 1 failed and 18 passed, then 19 passed (both in `pyforge-guild`, which carries mason; no mason environment is installed in this worktree). Marshal `test_skf_domain_skill.py`: 1 failed and 8 passed, then 9 passed. Steward `test_skf_steward_skill.py`: 1 failed and 7 passed, then 8 passed. Marshal's dispatch-commit units (`test_dispatch_cfe_commit.py`, `test_dispatch_cfe_commit_live_tree.py`, `test_dispatch_ruff_format_trees.py`): 51 passed, then 10 failed and 41 passed, each a test that holds marshal's runtime mirror (`core/dispatch_cfe_commit.py`) equal to the kit: marshal's Story 139.21.
- **Marshal's package half.** At `2ac96e4984` (marshal's tree and the kit as at `19b64f9b05`): exit 0, 14,092 passed and 17 skipped, then 27 passed and 4 skipped. At `25676a6b97`: exit 1, 7 failed, 14,085 passed, 17 skipped (the second command, run alone: 27 passed, 4 skipped); the 7 are `test_dispatch_cfe_commit.py`'s mirror tests (`test_marshal_mirrors_the_kits_cfe_surface`, three `test_marshal_classifies_every_path_as_the_kit_does` cases, three `test_marshal_branch_check_agrees_with_branch_diff_guard` cases), marshal's Story 139.21. Marshal's live half goes from 23 to 25 failures: three `test_dispatch_cfe_commit_live_tree.py` tests are new (Story 139.21) and `test_skf_domain_skill.py::test_conda_forge_expert_not_replaced` passes.
- **What stops binding until Story 164.11.** Three scripts still key on `.claude/skills/conda-forge-expert/`. Read with the env's Python: `cfe_rebuild_guard_check.is_cfe_path` and `mason_cfe_surface_check.is_cfe_path` return False for `.agents/skills/conda-forge-expert/scripts/_http.py` and True for the same path below the link, so `pixi run --frozen -e pyforge-guild cfe-rebuild-guard-check` and `pixi run --frozen -e pyforge-guild mason-cfe-surface-check` (both exit 0) see no change to the skill's files. `commit_msg_hook.subject_shape_warning("retro(cfe): v9.0.0", staged=[".agents/skills/conda-forge-expert/CHANGELOG.md"])` returns the Ruling 17 warning, where the same commit at the old path returns `None`, so a changelog-only `retro(cfe):` commit now draws a warning (the hook warns; it does not refuse).
- **Other lanes on `25676a6b97`.** Unchanged from round 1: `pyforge-doctor-scripts-test` (1 failed, 2,018 passed, 110 skipped; the same governance-currency test), `pyforge-scribe-live-test` (the same 5 failed), `governance-currency` and `capability-effect` (the same lines). pyforge-core's three workflow readers (28 passed, in `pyforge-steward`, which carries pyforge-core) and herald's two (30 passed, 28 skipped) pass. `docs-currency` (exit 2, as before) gains `docs/how-to/recipe-testing-and-builds.md`, which cites the workflow: a `deferred:` entry.

## Spec Change Log

- 2026-12-11: minted on branch `v7-w1-s164-9` from the Story's text in `tickets.toml`, released by ruling (cb), 'Release all 75 (Recommended)'. Status `draft`.
- 2026-12-11: readings and commands filled in; `ready-for-dev`, then `in-progress` as the tests were written red.
- 2026-12-12: `in-review`. Moved and committed; the bar is not met (steward's live half, four tests on Story 164.11's Surface); the Result holds the evidence and each red lane's Story.
- 2026-12-12: round 2, on the lead session's decision under ruling (cd): the Surface gains the station-tests workflow's `on.paths` lists and live-path arrays, the kit's `cfe_surface.py` and its test, and the trigger-map test; steward's two halves pass; two `deferred:` entries added and the round-1 entries' evidence names a tracked file; status stays `in-review`.
- 2026-12-12: `done`. **Reviews and `done`.** A first review session stopped two minutes in with nothing measured (the temporary file system ran out of inodes) and was replaced; nothing of it is used. The one full review, on Sonnet and in a separate session (operator ruling (bx)), passed the Story with no finding that sends it back. It compared git blobs at both commits (all 1,082 files that were real under `.claude/skills/` are under `.agents/skills/` with the same mode and blob, and all 17 nested links carry the same target), counted the layout (123 links in `.claude/skills/`, 119 in `.devin/skills/`, each `../../.agents/skills/<its own name>`, none dangling on a fresh clone; the estate's list holds 65 entries and the lock 58, with no overlap), planted each failure the Then lists (12 of 12 exit 1 and name the path on a finding line, with no socket call under `strace`), reproduced the committed tree with the move script on a clone of `6d820d9063`, ran the four `not_replaced` guards on planted commits made after the move (each judged rightly), counted the trigger-map test's reads (920 resolved before, 1,093 now, none dropped), and re-ran three of the red lanes the Result names (they match). It removed 28 rules of the check one at a time: 25 mutants were killed and 3 survived. Round 3 (2026-12-12, built by another session on Sonnet, one commit, `3f51575c35`) fixes three of its findings in `scripts/skill_lock_check.py` and its test: a link below an entry of `.agents/skills/` that does not resolve exits 1 and names its path, and an entry whose `SKILL.md` is such a link is still a skill; a harness link is right only when its text is `../../.agents/skills/<its own name>`; and the `unknown` rule and the two clauses that exempt an ignored entry and an ignored link each have a case that fails without them (33 new cases fail on the unchanged check, on exit 0 where 1 is wanted; 150 cases of the check's test pass now, 105 before). The one re-review, on Sonnet and in a separate session, passed round 3 with no finding that shows a wrong verdict in real use: it measured each of the three on the tip, ran 38 mutants (two survive, a `deferred:` entry), timed the check (about 0.2 s before and after), planted the case of DW-steward-164-1-4 (exit 1, the entry named; the rule is `scripts/skill_lock_check.py:457-466`) and applied each of the ten mutants DW-steward-164-1-5 lists (each is killed by a named test), so the lead session closed both rows as already fixed. The re-review also read the lead session's commit `6c626b8d5e`, which adds to the procedure page the two statements this Story's And asks for (its test run red first: 3 failed, 65 passed; then 68 passed) and rewords four comments that still named the old tree; every changed line outside the page and its test is a comment. The lane merged into the wave's branch as `9d062f138b` and, for round 3, `4275883eae`. On that tree the lead session ran, each read from its exit code: `pyforge-steward-test` (exit 0: 2736 passed, 4 skipped; 33 passed), `pyforge-steward-live-test` (exit 0: 2137 passed, 4 skipped; 74 passed), `steward-share-tree-test` (exit 0, 4 passed), `skill-lock-check`, `lint-types` and `tea-playwright-check` (each exit 0), the testing kit's suite (exit 0: 107 passed; 40 passed), the tests of the check, the move script and the procedure page in `pyforge-ci` (exit 0, 230 passed), the estate's setup step twice with the network closed (exit 0, `git status --porcelain` empty after each) and `bmad-override-check` (exit 0, "10 overrides checked, 5 rendered, 32 disposition rows"). The `deferred:` list is restated at `done`: four entries the build wrote are gone (the two statements on the page and the stale comments are fixed by `6c626b8d5e`; `docs-currency-check` no longer lists `docs/how-to/recipe-testing-and-builds.md` on the wave's tree, since Story 164.2's lane re-verified that page the same day), and the reviews add four (the guards and a `retro(cfe):` commit made before the move, the move script after an interrupted run, two surviving mutants, and the walk below a skill folder). Two counts in the Result are corrected from the review (125 links and one real file, 571 drift). Lanes this Story leaves red, each with the Story that repairs it, are those the Result names: marshal's mirror of the kit's matcher (7 tests of marshal's package half and three of its live half; marshal's Story 139.21), scribe's `test_station_skills_reach_claude_code_at_depth_one` (scribe's Story 44.7), the conda-forge-expert suite's tasks and `test-ci-meta` (Story 164.12), `docs-currency` (doctor's Story 83.14), the two scripts and the commit hook that still key on the old prefix (Story 164.11), and spec-surface (exit 2: Story 164.11's surfaces and stamps, scribe's Story 44.7 and doctor's Story 83.4). The lead session amended STEWRD-CAP-191's success to the link failures the check holds and gave Story 164.11 the guard's changelog path and the two scripts' surface (steward's Dream, the 2026-12-12 entry 'Story 164.9 is built', decisions of the lead session under operator ruling (cd)). The lead session wrote `done` in the wave's pull request, before it merged, through the worktree's own feed on 2026-12-12.
- 2026-12-12: lanes the wave's full preflight found red that this Result did not name (the lead session, after `done`; the run kept going past red lanes on the wave's tree at `79097ec32a`, 12 of 53 lanes red; no code moved). Three follow from this Story's move, each named here with the Story that repairs it. `pyforge-mason-live-test`: `test_portal_last_diagnose.py::test_cfe_not_replaced_and_claude_agents_untouched` (1 failed, 75 passed) refuses the move commit `f1d5feaf4b`, because it passes its own literal `.claude/skills/conda-forge-expert/CHANGELOG.md` to the kit's guard, where the four callers both reviews ran take the kit's constants; steward Story 165.6, whose Surface holds mason's files that name a skill path and whose Then asks both halves of mason's suite to pass. `platform-ci-local-test`: `src/platform/tests/test_warden_fleet_inventory.py::test_leak_guard_scan_roots_exist` (1 failed, 1629 passed, 23 skipped) finds no tracked file for its entry `.claude/skills/pyforge-warden/**`; steward Story 165.11, whose Surface names that file. `pyforge-marshal-live-test`: four cases of `test_kit_artifacts_ignored_not_the_tracked_skills.py` (the caveman skill under `.claude/skills/` is no longer ignored, and `git check-ignore` refuses a path beyond a link, exit 128), among 27 failed and 503 passed; marshal Story 139.21, which has the seed kit write the skill it provisions into `.agents/skills/`. The lane's other 23 failures are named in this Result (the three live-tree dispatch-commit cases) and in the specs of Stories 164.1 (18) and 164.2 (two).
- 2026-12-12: the same run's `docs-currency` (11 failures and one warning) lists three authored pages this Result did not name, each stale because a source it cites under `.claude/skills/` moved with this Story, with no byte changed: `docs/explanation/enterprise-deployment.md` and `docs/explanation/mcp-server-architecture.md` (four sources each under the conda-forge-expert skill), which fall to doctor Story 83.14, whose And asks `docs-currency-check` to exit 0 on the branch after this Story; and `docs/how-to/monitor-the-fleet.md` (its source `.claude/skills/bmad-sprint-ledger-query/SKILL.md`), which steward Story 165.11's Surface names.

## Criteria (Story 164.9)

As the operator who ruled one real skill tree for everything,
I want the estate's own skills moved under `.agents/skills/` beside the locked ones, a relative link left for each in `.claude/skills/` and `.devin/skills/`, and a check that holds the layout,
So that all seven harnesses read one tree, git tracks each skill's content once, and an install cannot replace an estate skill unseen.


## Covers

The entry covers `STEWRD-REQ-64` (FR-65).
