---
title: '164.13: Nothing writes a real folder into a harness folder'
type: chore
ticket: 13
created: '2026-12-12'
status: done
story: 164-13-nothing-writes-a-real-folder-into-a-harness-folder
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py", "src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py", "src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_writes_the_one_tree.py", "src/shared/packages/pyforge-steward/tests/unit/test_upgrade_apply.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_module.py", "src/shared/packages/pyforge-steward/tests/unit/test_provision_module_installers.py", "scripts/skill_lock_check.py", ".github/workflows/pyforge-station-tests.yml", "_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md", "_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md", "_bmad/config.toml", "_bmad/custom/config.toml", "_bmad/skf/config.yaml", "_bmad/_config/skf-manifest.yaml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-every-skill-is-a-real-folder-under-agents-skills-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-v7-setup-runs-from-tracked-answers-the-v6-leftov-plan.md
  - scripts/skill_lock_check.py
warnings: []
deferred:
  - summary: >-
      No Skill Forge compile was run, so a compiled skill landing under `.agents/skills/` is read from Skill Forge's
      config, not seen, and no estate step makes its two harness links.
    evidence: |-
      2026-12-12, steward Story 164.13 build. Skill Forge's skills read `skills_output_folder` from
      `_bmad/skf/config.yaml` when they write (now `.agents/skills`), and its 12.0.0 `update`, run offline on a
      scratch copy, kept that file verbatim and wrote the value into `_bmad/_config/skf-manifest.yaml`, so Skill
      Forge can write to a folder other than the one it was installed with. A compile (`skf-create-skill`,
      `skf-quick-skill`) is a workflow an AI harness runs, and this build may start none. A compiled skill would be a
      real folder under `.agents/skills/` with no link in `.claude/skills/` or `.devin/skills/`: Skill Forge makes
      none (`ides: [other]`), and `scripts/skill_tree_move.py` only moves real entries out of `.claude/skills/`. The
      step that makes them is `link_harnesses` in
      `src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py`, which no command calls for a Skill
      Forge output today. Closes when Story 164.7's Skill Forge proof compiles one skill on the v7 tree, sees it
      under `.agents/skills/`, makes its links by a named step, and the layout check exits 0.
    location: _bmad/skf/config.yaml:26
    severity: medium
  - summary: >-
      The upgrade duty's local-customization scan and re-apply (CAP-16) still address `.claude/skills/<name>`, so a
      re-apply writes through a harness link.
    evidence: |-
      2026-12-12, steward Story 164.13 build. `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py`
      keeps `_IDE_SKILLS_RELATIVE_PATH = Path(".claude/skills")` (line 99) for `_skill_customization_findings`
      (line 1071) and `reapply_local_customizations` (line 2291). Since Story 164.9 that folder holds links, so the
      reads resolve and a clean merge lands in the real file under `.agents/skills/` through the link. Left as it is:
      the three-way re-apply against the packaged 6.x sources is what Story 165.1 removes (it amends or retires
      CAP-16), and the v7 package carries no skill source. Closes with Story 165.1.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:99
    severity: low
  - summary: >-
      On this repository `steward provision --module tea`, `--module utility-skills` and `--plugin labs` now refuse,
      since the lock owns skills each would write.
    evidence: |-
      2026-12-12, steward Story 164.13 build. Every steward writer now calls `locked_names` and `estate_findings` of
      `scripts/skill_lock_check.py` before it writes (`refuse_write` in
      `src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py`). `skills-lock.json` holds 58 skills:
      all ten of the `utility-skills` roster and all four of `labs` in `_bmad/custom/config.toml`, and `bmad-tea` of
      the ten-name `tea` roster (the other nine are 6.x names no longer installed); no CIS, BMB or manticore name is
      locked. Read from the code, the lock and the roster; no real provisioning was run. The fixture case
      `test_provisioning_refuses_a_name_a_locked_module_owns_and_writes_nothing` shows the refusal and that nothing
      is written. Closes when Story 165.3 provisions a module by its row in the module set and the Skills CLI, or
      the lead reads the And as judging estate skills only.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1183
    severity: medium
  - summary: >-
      Marshal's seed kit still writes the caveman skill as a real folder into `.claude/skills/`.
    evidence: |-
      2026-12-12, steward Story 164.13 build. `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/model/kit.py`
      line 101 sets `CAVEMAN_SKILL_RELPATH = ".claude/skills/caveman/SKILL.md"`, `seed/detect/kit.py` line 491
      detects it there, and `seed/templates/manifest.yaml` line 384 names `.claude/skills/**`. The Story's And makes
      the seed kit marshal's lane, so nothing of marshal's is changed. Marshal's Story 139.21 ("marshal's skill
      projection takes .agents/skills as the real tree", `_bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md`)
      names these three lines. Closes with marshal's Story 139.21.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/model/kit.py:101
    severity: medium
  - summary: >-
      Two tracked files of `_bmad/skf/` differ from the Skill Forge 12.0.0 package, so a Skill Forge `update` on this
      tree would overwrite them.
    evidence: |-
      2026-12-12, steward Story 164.13 build. `cmp` of `_bmad/skf/shared/scripts/schemas/skill-brief.v1.json` and
      `_bmad/skf/shared/scripts/skf-provenance-gap-dispatch.py` against the same paths under the package's `src/`
      (`.pixi/envs/pyforge-guild/lib/node_modules/bmad-module-skill-forge/`) exits 1 for each. The offline `update`
      clears `_bmad/skf/` and copies the package, so it would replace both; CAP-193 holds that `_bmad/skf/` keeps the
      same tracked files across setup and cleanup. This is why the manifest was taken from a scratch copy and not
      from an update on the tree. Closes when Story 164.7 says which bytes are the estate's and the package and the
      tree agree.
    location: _bmad/skf/shared/scripts/skf-provenance-gap-dispatch.py:1
    severity: low
  - summary: >-
      The fingerprint's walk of the real tree raises on a loop of two links and on a folder it cannot read, where
      the walk it replaced returned the files it could read; the apply's fingerprint of `_bmad/custom` calls it
      with no guard.
    evidence: |-
      2026-12-12, the separate review of Story 164.13, on fixtures. `_walk_files` calls `os.scandir(folder)`
      (line 1414) and `entry.is_dir()` (line 1418) with no handler: `entry.is_dir()` raises `OSError` (ELOOP) on
      the links `a -> b` and `b -> a`, and `os.scandir` raises `PermissionError` on a folder of mode 0; the start
      commit's `rglob` walk returned `['f']` and `['ok.txt']` for those fixtures. A link back into a folder the
      walk is inside is guarded and tested. The apply calls `fingerprint_custom_tree` unguarded (line 2647), so
      such an entry under `_bmad/custom` would stop the apply with a traceback. Smallest fix: catch `OSError`
      around both calls and treat the entry as no file, with a test for each fixture. Closes with Story 165.1,
      which changes the apply.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py:1414
    severity: low
  - summary: >-
      Seven guards of the skill writers behave correctly when driven by hand and are held by no committed test,
      so a regression in any of them would pass both halves of steward's suite.
    evidence: |-
      2026-12-12, the separate review of Story 164.13: one guard removed at a time on a scratch clone (22
      changes). Caught by no test: `.agents` or `.agents/skills` being a link (`skill_tree.py` line 92);
      `.claude/skills` or `.devin/skills` being a link (line 95); a harness link that resolves nowhere being
      replaced (line 139); `refuse_write` on the setup-skill path (`provision.py` line 1075) and on the installer
      path (line 1183); `_remove_tree` unlinking a link without following it (`provision.py` line 749); and the
      fingerprint reading a link to a file (`upgrade.py` line 1422). The two tests of a write through a link each
      rest on two guards and fail only when both go. The Story's Then asks for no test of these. Closes when each
      guard has a test that fails with the guard removed: Story 165.1 for the upgrade duty's and the shared
      module's, Story 165.3 for provisioning's.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py:92
    severity: medium
  - summary: >-
      The refusal of a locked module's name ends with the layout check's `estate` line, "is on the estate's
      list", which is false for a name a provisioning run writes.
    evidence: |-
      2026-12-12, the separate review of Story 164.13. `refuse_write` raises "a locked module owns the name, so
      the Skills CLI writes it and steward does not: " followed by the findings of `estate_findings`
      (`scripts/skill_lock_check.py` line 688: "is on the estate's list and is a skill the module set or the lock
      names"). For `bmad-tea` and the other names a provisioning run writes that clause is false: the name is not
      on `docs/governance/estate-skills.toml`. The lead-in names the reason correctly. Closes when Story 165.3,
      which provisions a module by its row in the module set and retires these refusals, words the line for its
      caller or removes it.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/skill_tree.py:121
    severity: low
---

<intent-contract>

## Intent

**Problem:** after Story 164.9 every skill is a real folder under `.agents/skills/` and `.claude/skills/` and `.devin/skills/` hold only relative links. Steward's two writers of skill folders still wrote `.claude/skills/<name>`: the upgrade duty's lay step replaced the link with a real folder and left `.agents/skills/<name>` old, and module provisioning swapped a real folder in and then failed on the link. The tree fingerprint did not enter a link. Skill Forge's `skills_output_folder` named `.claude/skills` in four files. The operator ruled one real tree for everything (2026-12-07 (bd): 'One real tree for everything').

**Approach:** a new module, `pyforge.steward.skill_tree`, holds what both writers do around a write. Before it, `refuse_write` refuses, with nothing written, a write through a link (the real folder, `.agents/skills/` or `.agents/` a link), a real entry of that name in a harness folder, and a name a locked module owns, judged by the layout check's own `estate` rule through two functions `scripts/skill_lock_check.py` now exposes, `locked_names` and `estate_findings` (its `check()` calls the same function). After it, `link_harnesses` makes each missing link reading `../../.agents/skills/<name>` (in `.claude/skills/` for every entry, in `.devin/skills/` for a skill), never removes a link that resolves and replaces one that resolves nowhere. The lay step lays `.agents/skills/<name>` (`_replace_skill_dir` refuses a link target), and provisioning's three writers (setup skill, installer, plugin) install into `.agents/skills/` (`_install_tree` refuses a link target and no longer `rmtree`s one). The fingerprint walks the real tree through its links, guarded against a link back into a folder it is walking. Skill Forge's output folder is `.agents/skills` in the four files, each by the route measured to survive (Readings 1). Two new tests hold it: the writers' test on a fixture laid as Story 164.9 leaves the tree, run against the layout check as a command, and the four-files test.

Ledger key: `164-13-nothing-writes-a-real-folder-into-a-harness-folder`. Type / Effort / Deps: chore / M / S-164.9 (done), S-164.2 (done). Flag: none (a chore).

### Readings this Story makes

1. **Where each `skills_output_folder` is set, measured on this tree with the network closed.** The Given says v7 setup owns `_bmad/config.toml`, so a hand edit there does not survive. Measured otherwise for this key: setup keeps an existing `[modules.skf]` key, since it does not install Skill Forge, and a value set there stayed through a setup run (`"config": "current"`). The tracked answers file is no route: with `modules.skf.skills_output_folder` added to `docs/governance/bmad-setup-answers.toml`, setup exits 1, "contains modules.skf.skills_output_folder, which is not a pending question". So: `_bmad/config.toml` is set in place (it survives setup); `_bmad/custom/config.toml` is the pin layer (`_bmad/scripts/resolve_config.py --key modules.skf.skills_output_folder` returns its value over the base file); `_bmad/skf/config.yaml` is Skill Forge's own config, what its skills read when they write and what its `update` keeps verbatim, set in place as the estate has set its keys before (C7 of the core-upgrade customization inventory); `_bmad/_config/skf-manifest.yaml` is not edited: its bytes are what Skill Forge 12.0.0's own `update` wrote from the new `config.yaml`, run offline (`unshare -rn`) on a scratch copy of the tree, which moved `installed_at` and `skills_output_folder` and nothing else. The update was not run on the worktree: it clears and re-copies `_bmad/skf/`, and two tracked files there differ from the package (the fifth `deferred:` entry).
2. **Skill Forge can write elsewhere, so the stop condition is not met.** Its skills read `skills_output_folder` from `_bmad/skf/config.yaml` at run time, and its update carries that value into the manifest. Its installer's `claude-code` target is `.claude/skills`, but `ides: [other]` installs no IDE skills.
3. **The fifth line naming `.claude/skills/` stays.** `snippet_skill_root_override: .claude/skills/` in `_bmad/skf/config.yaml` is the root the export writes into `AGENTS.md`'s managed section, not a write folder; it resolves through the links, and changing it would rewrite the `[SKF Skills]` block on the next export. Its comment now says so.
4. **Which names are judged against the lock.** The And checks "a new estate skill's name" against the locked modules' names before it is written. Every name a steward writer writes is read as such a name, so the lay step and every provisioning path call the check first. On this repository that refuses `steward provision --module tea`, `--module utility-skills` and `--plugin labs`, whose skills the lock owns (the third `deferred:` entry).
5. **Refuse, never replace or remove.** A link at the real folder's place was unlinked and laid over (Story 100.12's `test_a_symlinked_folder_is_replaced_and_what_it_pointed_at_is_not_laid_over`); in the real tree it is a write through a link, so it is refused with a note (the lay step's notes are findings, not a gate) and the test is restated. A real entry in a harness folder is refused and left: the Story says never remove a link that resolves and is silent on a real folder, and no writer removes what is there. A harness link that resolves but reads another text is left with a note; one that resolves nowhere is replaced.
6. **The steward live job now fires on the layout check.** The writers' test loads `scripts/skill_lock_check.py`, so the trigger-map test required the path in `steward_live_paths` of `.github/workflows/pyforge-station-tests.yml` (red without it).
7. **Not changed, recorded.** STEWRD-CAP-16's scan and re-apply still address `.claude/skills/<name>` through the link (Story 165.1 retires that path; second `deferred:` entry); `provision.py`'s module-template refusal and its history paragraphs still say `.claude/skills/` (STEWRD-CAP-124's text; the lead's amendment); marshal's seed kit writes `.claude/skills/caveman/` (marshal Story 139.21; fourth `deferred:` entry).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-191 (as amended 2026-12-07 for ruling (bd)): nothing writes a real folder into a harness folder, and an estate entry never carries a locked module's name. Works with STEWRD-CAP-193 (Skill Forge writes under `.agents/skills/`) and amends, by the lead's render, each capability text that names `.claude/skills/` as where a duty writes: STEWRD-CAP-15, STEWRD-CAP-18, STEWRD-CAP-23, STEWRD-CAP-31 and STEWRD-CAP-124. No AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red on the start commit's code, or on a planted wrong input.
- Run every writer only on a fixture tree; read every verdict from its exit code.
- Run Skill Forge only offline, from the installed package, on a scratch copy.

**Never:**
- Never run the real upgrade duty, a real provisioning run or a network step; never change the real skill tree.
- Never edit a Skill Forge file by hand, a `SPEC.md`, a memlog, a ledger, `epics.md`, the spec-surface baseline or a Dream.
- Never change marshal's seed kit or a file Story 164.12 owns.

## Acceptance Criteria

**Given** on the tree Story 164.9 leaves, the lay step replaces a harness link with a real folder and leaves `.agents/skills/<name>` old, provisioning swaps a real folder in and fails with `OSError` on the link, the fingerprint does not enter a link, and Skill Forge's `skills_output_folder` names `.claude/skills` in four files
**When** the lay step and provisioning write `.agents/skills/<name>`, make each missing link in `.claude/skills/` and `.devin/skills/`, never remove a link that resolves, refuse to write through a link and refuse a locked module's name by the layout check's rule; the fingerprint walks the real tree; and the four files name `.agents/skills`
**Then** in the fixture a run of the lay step and of provisioning each leave the harness folders holding only links and the new content under `.agents/skills/`, the layout check exits 0 after each, and a second run changes nothing; a planted writer that puts a real folder in a harness folder fails the test with the check's `[layout]` line; the four values are equal, and a test fails when one names a harness folder or they differ; two runs of the setup step leave `git status --porcelain` empty
**And** `contract.md` names the new read of the tree and no flag changes; both halves of steward's suite pass in `pyforge-steward`; the evidence names each other lane still red and the Story that repairs it

**Commands (each verdict read from its exit code):**

- `PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts .pixi/envs/pyforge-steward/bin/python -m pytest -q -p no:cacheprovider -m live_tree src/shared/packages/pyforge-steward/tests/unit/test_skill_writers_keep_one_tree.py src/shared/packages/pyforge-steward/tests/unit/test_skill_forge_writes_the_one_tree.py` exits 0.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` and `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` exit 0.
- `pixi run --frozen -e pyforge-guild skill-lock-check`, `steward-share-tree-test`, `bmad-override-check` and `lint-types` exit 0.
- `HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 pixi run --frozen -e pyforge-guild bmad-setup`, twice, each exit 0, and `git status --porcelain` is empty after each.

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-191 (as amended 2026-12-07 for ruling (bd)); FR-65; works with STEWRD-CAP-193; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-12-07 entries that record ruling (bd) and the rehearsal's one-tree report.
- Epic: Epic 164, wave 2 of the execution branch (`bmad-v7-wave-2-2026-12-12`); this Story's branch is `v7-w2-s164-13`, cut from the wave's branch at `57b8643cb3`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)': both halves of steward's suite and the writers' test, with each other lane left red named beside the Story that repairs it.
- Spec surface, the `SPEC.md` amendments, ledger key, `epics.md` Status line and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

**Built and committed; handed to review.** On the code-complete commit `d87ebf6f7a` the package half of steward's suite exits 0; the live half exited 1 on the two map tests the new modules trip (`test_oracle_map.py::test_every_steward_test_module_is_named`, `test_cap_citations.py::test_comments_and_docstrings_cite_todays_ids`), and the oracle-map row of STEWRD-CAP-191 now names the two tests and the three modules. The bar is read again on the commit that moves this spec to `in-review`.

- **The Given, measured on the start commit `57b8643cb3`.** A probe on a fixture laid as Story 164.9 leaves the tree: the lay step turned the `.claude/skills/<name>` link into a real folder with the new content and left `.agents/skills/<name>` old, even when the content was equal; `_install_tree` raised `OSError` on `.claude/skills/.<name>.provision-old`, leaving that link and a real folder; two skills whose `active` links point at different versions fingerprinted equal, and a folder of links fingerprinted `{}`.
- **Tests, red first.** `test_skill_writers_keep_one_tree.py` on the start commit's code: 13 failed, 3 passed (the `[layout]` findings for `knowledge`, `shared`, `skf-alpha`, `skf-campaign` after the lay step and `mcp-builder` after provisioning among them); the loop guard's case on a planted walker that follows every link: `OSError: [Errno 40] Too many levels of symbolic links`; the foreign-folder case on the start code: `DID NOT RAISE RuntimeError`. After: 17 passed. `test_skill_forge_writes_the_one_tree.py` on the unchanged configs: 1 failed (four `names a harness folder` lines), 2 passed; after: 3 passed. The trigger-map test without the new path line: 1 failed (`steward_live: read scripts/skill_lock_check.py ... the changes step left output steward_live false`); with it: passed.
- **Steward tests restated (ruling (p)).** `test_upgrade_apply.py`: the custom-module fixture lays the skill dirs real under `.agents/skills/` with their links (the tree Story 164.9 leaves), the fake installer and the core fake write the real tree, and `test_a_symlinked_folder_is_replaced_and_what_it_pointed_at_is_not_laid_over` becomes `test_a_symlinked_folder_is_refused_and_what_it_pointed_at_is_not_laid_over`. `test_provision_module.py::test_provision_module_bmb_target_exists_as_file_raises_named_error` plants the foreign file in the real tree, and `test_provision_module_installers.py::test_provision_installer_missing_non_nested_skill_after_successful_flatten_raises` reads the real tree and asserts no harness link for a failed install. On the start commit's steward code the restated files fail 12 tests (the three restated cases among them); on the new code all pass.
- **The setup step.** `bmad-setup` twice with the network closed (`HTTPS_PROXY`/`HTTP_PROXY` at `127.0.0.1:9`): each exit 0, `"config": "current"`, `git status --porcelain` empty after each; `resolve_config.py --key modules.skf.skills_output_folder` returns `{project-root}/.agents/skills`. `bmad-override-check`: "clean: 10 overrides checked, 5 rendered, 32 disposition rows", as on the start commit.
- **Skill Forge.** Its 12.0.0 `update`, run offline on a scratch copy holding the new `config.yaml`, exits 0, keeps `config.yaml` byte for byte and changes two lines of the manifest (`installed_at`, `skills_output_folder`); those bytes are the committed manifest. No compile was run (the first `deferred:` entry).
- **Lanes on `d87ebf6f7a`** (each from its exit code). `pyforge-steward-test` exit 0 (2,736 passed, 4 skipped, 1 warning; 33 passed). `pyforge-steward-live-test` exit 1 (2 failed, 2,155 passed, 4 skipped), the two map tests above, green since. `steward-share-tree-test` exit 0 (4 passed); `skill-lock-check` exit 0 ("skill-lock-check: ok"); `bmad-override-check` exit 0; `lint-types` exit 0; the setup-step tests (`test_bmad_setup.py`, `test_bmad_override_check.py`, `test_skill_lock_check.py`) exit 0 (162 passed, 1 skipped).
- **Other lanes, start commit against `d87ebf6f7a`.** The same failures at both: `pyforge-marshal-live-test` (27 failed, 503 passed: fifteen skill-contract cases and two flag-mandate cases, marshal's Story 139.9; four kit-artifact cases, two projection cases and three dispatch-commit cases, marshal's Story 139.21; the live-paths case, marshal's Stories 139.12 and 139.9) and `pyforge-scribe-live-test` (5 failed, 288 passed, 1 skipped: four harness-projection cases and the parity case, scribe's Story 44.7).
- **Files outside the Surface the Story named.** `skill_tree.py` (the writers' shared guard), `scripts/skill_lock_check.py` (`locked_names` and `estate_findings`, so the check's rule is called and not copied; its own tests pass, 150), `.github/workflows/pyforge-station-tests.yml` (the steward live job's path), `contract.md` (the read of the tree), `oracle-map.md` (STEWRD-CAP-191's row) and `test_skill_forge_writes_the_one_tree.py`.
- **Review and `done`, 2026-12-12 (the lead session).** One full review, on Sonnet and in a session separate from
  the build session (operator rulings (bx) and (ce)), on the lane's head `3a63f35d75`: PASS, with no finding that
  sends the Story back. It reproduced the Given on the start commit's code in a scratch clone; ran
  `pyforge-steward-test` (exit 0; 2,736 passed, 4 skipped; 33 passed), `pyforge-steward-live-test` (exit 0; 2,157
  passed, 4 skipped; 74 passed), `steward-share-tree-test`, `skill-lock-check`, `bmad-override-check` and
  `lint-types` (each exit 0); put the start commit's `upgrade.py` and `provision.py` back and saw the two new test
  files fail 14 of their 20 cases; removed one guard at a time (22 changes) and found seven that no test holds (the
  seventh `deferred:` entry); and found the failing ids of `pyforge-marshal-live-test` (27) and
  `pyforge-scribe-live-test` (5) the same at the start commit and at the head. Its three findings are `deferred:`
  entries six to eight, owned by Stories 165.1 and 165.3. The lead session keeps reading 4 (every name a steward
  writer writes is judged against the lock), takes the Then's clause on a compile as met by naming
  `link_harnesses`, which Story 164.7 calls and proves, and renders the six sentences of STEWRD-CAP-15, STEWRD-CAP-18, STEWRD-CAP-23,
  STEWRD-CAP-31 and STEWRD-CAP-124 from a memlog decision; each is the lead session's decision under operator ruling (cd),
  recorded on the Dream. Merged into the wave's branch as `ef3d76a337`.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-s164-13` from the Story's text in `epics.md`, released by ruling (cb), 'Release all 75 (Recommended)'. Status `draft`.
- 2026-12-12: `ready-for-dev`, then `in-progress`: the Given measured again on a fixture laid as Story 164.9 leaves the tree (the lay step and module provisioning reproduced as the one-tree report states them).
- 2026-12-12: `in-review`: built on `v7-w2-s164-13`; the writers write the real tree and link the harness folders, the fingerprint walks the links, Skill Forge's output folder is `.agents/skills` in its four files; five `deferred:` entries; handed to a review in another session.
- 2026-12-12: `done`: the separate review passed on `3a63f35d75`; three `deferred:` entries added from it; written `done` by the lead session after the merge into the wave's branch (`ef3d76a337`).

## Criteria from v6 epics.md (Story 164.13)

As a maintainer who runs the upgrade duty, provisions a module or compiles a station skill after the move,
I want every writer of a skill folder that steward owns to write under `.agents/skills/` and leave the links,
So that no run of a duty puts a second real copy of a skill beside the tree every harness reads.

**Type:** chore • **Effort:** M • **Deps:** S-164.9, S-164.2 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-191 (as amended 2026-12-07); FR-65; amends each capability text of `spec-pyforge-steward` that names `.claude/skills/` as where a duty writes (STEWRD-CAP-15 among them), by the route the store has when the Story is built; works with spec-pyforge-steward STEWRD-CAP-193; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py` (the lay step, `_replace_skill_dir` and the tree fingerprint), `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py` (`_install_tree`), their unit tests, `_bmad/config.toml`, `_bmad/custom/config.toml`, `_bmad/skf/config.yaml` and `_bmad/_config/skf-manifest.yaml` (Skill Forge's `skills_output_folder`), the tracked answers file of Story 164.2 (if setup writes that key), and a new test of the writers
**Given** on the moved tree four writers put a real folder back into `.claude/skills/` (the one-tree report; read again at build): steward's upgrade lay step replaces the link with a real folder on every run and leaves `.agents/skills/<name>` with the old content (run on scratch); steward's module provisioning swaps a real folder in and then fails with `OSError` from `shutil.rmtree` on a link (run on scratch); marshal's seed kit writes the caveman skill there; and Skill Forge's `skills_output_folder` names `.claude/skills` in four config lines, so a newly compiled skill would be a real folder there (inferred; Skill Forge was not run); the upgrade duty's tree fingerprint uses `rglob`, which does not enter a link; and v7 setup owns `_bmad/config.toml`, so a hand edit of it does not survive a setup run
**When** the lay step and module provisioning write `.agents/skills/<name>`, make the relative links in `.claude/skills/` and `.devin/skills/` where they are missing and never remove one that resolves; the fingerprint walks the real tree; Skill Forge's output folder is `.agents/skills` in each config file that holds the key, set by the route that survives a setup run (the tracked answers file, an override, or the Skill Forge module's own config; the Story says which for each); and each writer refuses to write through a link
**Then** in a fixture tree laid as Story 164.9 leaves it, a run of the lay step and a run of module provisioning each leave `.claude/skills/` and `.devin/skills/` holding only links and the new content under `.agents/skills/`, the layout check of Story 164.9 exits 0 after each, and a second run changes nothing; a test fails on a planted writer that creates a real folder under a harness folder; a Skill Forge compile of one fixture skill writes under `.agents/skills/`, and a link to it appears in both harness folders or the Story names the step that makes them; the configs' `skills_output_folder` values are equal, and a test fails when one names a harness folder; a second run of the estate's setup step leaves `git status --porcelain` empty
**And** marshal's seed kit is marshal's lane; a new estate skill's name is checked against the locked modules' names by the layout check of Story 164.9 before it is written; `contract.md` lists any flag that changes, and `test_public_contract.py` passes; the Skill Forge proof of Story 164.7 runs after this Story; if Skill Forge 12 cannot write to a folder other than the one it was installed with, the Story stops and asks, and edits no Skill Forge file by hand; by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and the writers' test passes, and its evidence names each other lane still red and the Story named to repair it
**Status:** done (released by the operator on 2026-12-11; built and reviewed in separate sessions on 2026-12-12, and written `done` by the lead session in wave 2's pull request)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-64` (FR-65). Restored on the evidence of `archive-v6/epics.md` line 11902, the archived Story 164.13's `**FR/AD:**` field: spec-pyforge-steward CAP-191 (as amended 2026-12-07); FR-65; amends each capability text of `spec-pyforge-steward` that names `.claude/skil
