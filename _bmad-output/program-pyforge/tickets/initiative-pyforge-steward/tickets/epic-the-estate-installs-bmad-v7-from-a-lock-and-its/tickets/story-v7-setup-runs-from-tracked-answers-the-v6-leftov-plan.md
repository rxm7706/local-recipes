---
title: '164.2: v7 setup runs from tracked answers, the v6 leftovers go, and every override renders or is rehomed'
type: chore
ticket: 2
created: '2026-12-11'
status: done
story: 164-2-v7-setup-runs-from-tracked-answers-the-v6-leftovers-go-and-every-override-renders-or-is-rehomed
spec: spec-pyforge-steward
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["_bmad/config.toml", "_bmad/custom/", "_bmad/_config/", "_bmad/core/", "_bmad/bmm/", "_bmad/scripts/", "_bmad/method/scripts/", "docs/governance/bmad-setup-answers.toml", "docs/governance/bmad-estate-scripts.toml", "docs/governance/bmad-override-dispositions.toml", "scripts/bmad_setup.py", "tests/scripts/test_bmad_setup.py", "scripts/bmad_override_check.py", "tests/scripts/test_bmad_override_check.py", "scripts/memlog.py", "scripts/bmad_resolve_config.py", "tests/scripts/test_bmad_resolve_config.py", "scripts/lint_types.py", "tests/scripts/test_lint_types_gate.py", "tests/scripts/scripts-lib-test.txt", "pixi.toml", "docs/how-to/pixi-tasks.md", "docs/foundry/creative/", "docs/foundry/founder/", "src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py", "src/shared/packages/pyforge-steward/tests/unit/test_estate.py", "src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py", ".github/workflows/pyforge-station-tests.yml", "docs/how-to/recipe-testing-and-builds.md", "docs/how-to/manticore-studio.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_landing.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_landing_live_tree.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_heal.py", "scripts/memlog_fidelity_check.py", "scripts/bmad-switch", "docs/governance/guild-roster.json", "docs/how-to/one-chain-station-ops.md", "docs/how-to/reconcile-spec-surface.md", "docs/how-to/manage-worktrees-with-bmad.md", "docs/reference/agent-instruction-notes.md", "docs/reference/agents-md-on-trigger.md", "docs/tutorials/getting-started.md", "docs/tutorials/onboard-a-machine.md", "docs/tutorials/local-platform-development.md", "docs/how-to/ai-engine-operations.md", "docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md", "docs/how-to/host-nebari.md", "docs/how-to/presentation-deck.md", "docs/how-to/run-herald-live-backend-locally.md", "docs/how-to/troubleshooting-recipe-builds.md", "docs/how-to/run-and-read-pr-preflight.md", "docs/how-to/run-and-understand-detectors.md", "docs/how-to/use-steward-duties-that-need-operator-consent.md", "docs/reference/judgement-vocabulary.md", "docs/explanation/one-chain-lock-and-mop.md", "docs/explanation/the-detector-framework.md", "docs/explanation/herald-four-moments.md", "docs/how-to/refresh-the-estate.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
  - .claude/docs/bmad-v7-knowledge-base.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
warnings: []
deferred:
  - summary: >-
      Marshal's flag-mandate meta-test still reads the 6.x override shape: it loads
      `_bmad/custom/bmad-spec.toml`, which this Story removes (its two rules now sit in
      `_bmad/custom/bmad-agent-po.toml` under `[agent] persistent_facts`), and it requires
      `[[workflow.review_layers]]` with id `flag-mandate` in `bmad-build.toml`, which v7 does not declare (the
      layer is now a `quick_lenses` and a `thorough_lenses` entry). Two of its tests fail on this branch and pass
      at the branch point.
    evidence: |-
      2026-12-12: `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` reads 20 failed at this
      branch's head and 18 at 6d820d9063; the two new ones are
      `test_flag_mandate_overrides.py::test_flag_mandates_sit_under_declared_tables_and_do_not_collide_with_config`
      (missing override layer `_bmad/custom/bmad-spec.toml`) and
      `test_flag_mandate_overrides.py::test_builder_mandate_under_agent_in_bmad_build_fails_validation`
      (FileNotFoundError on the same file), both in
      `src/shared/packages/pyforge-marshal/tests/meta/test_flag_mandate_overrides.py`. The test is another
      station's file, so this Story leaves it; its
      reader moves with the overrides it checks, marshal Story 139.9 ("marshal's build-session rules are
      overrides and gates"), which no Story text names for this file today.
    location: src/shared/packages/pyforge-marshal/tests/meta/test_flag_mandate_overrides.py:96
    severity: medium
  - summary: >-
      Every station's test-architecture.md is stale at the branch point already: `tea-playwright-all` rewrites
      all eight (each source fingerprint, and steward's test-file count 191 to 192), so the last command of
      AC6 leaves eight modified files on 6d820d9063 and on this branch alike.
    evidence: |-
      2026-12-12: `_bmad/scripts/bmad_tea_playwright.py --all` run on a `git archive` of 6d820d9063 and on this
      branch's head writes byte-identical pages for all eight stations, each different from its tracked copy.
      The fingerprint hashes `epics.md` and the station's test-file paths: atlas's `epics.md` moved in
      359839ae74 after the page's last regeneration (124c3a47d0), and steward's inventory gained
      `tests/meta/test_bmad_method_pin.py` (Story 164.5). This Story changes no `epics.md` and adds or removes
      no station test file. The regenerated pages are other stations' files, so they were reverted.
    location: _bmad-output/projects/pyforge-steward/planning-artifacts/test-architecture.md:8
    severity: low
  - summary: >-
      `_bmad/custom/config.toml` `[modules.tea]` still holds the five v6 TEA keys TEA v4.10.3's
      `migration-1.toml` removes (`ci_platform`, `risk_threshold`, `test_design_output`, `test_review_output`,
      `trace_output`) and three boolean values where v7 stores strings.
    evidence: |-
      `.agents/skills/bmod-tea/migration-1.toml` (detect, step 4 and the checklist) names these keys; the v7
      core cleanup does not list them (its list-only run is empty). Steward's TEA provisioning wrote them
      (`provision.py` `_module_yaml_answers`, the `bmad-tea-install` path this Story may not run), so editing
      the table alone would be undone by the next provisioning. Nothing fails today: no estate code reads the
      four dropped keys, and TEA's automate step parses booleans and strings alike (`parseBooleanFlag`). TEA's
      migration is interactive (it asks for approval); it fits the Story that moves steward's module
      provisioning to the v7 install record (Story 165.3).
    location: _bmad/custom/config.toml:32
    severity: low
  - summary: >-
      Every `/bmad` session's startup check reads the shared scripts as stale and tells the agent to offer a bare
      `bmad setup`, which deletes the TEA generator from `_bmad/scripts/`.
    evidence: >-
      The review ran the `bmad` skill's `startup_check.py` on a clone of c779e14895 with the network closed:
      `local_issues` holds `stale_shared_scripts`, because `_bmad/scripts/bmad_tea_playwright.py`, the one row of
      `docs/governance/bmad-estate-scripts.toml`, is not one of setup's shared scripts. The skill's `SKILL.md` then
      says to offer `bmad setup`. `pixi run -e pyforge-guild bmad-setup` or git restores the file. marshal Story
      139.16 moves the generator to `scripts/` and removes the row; until then the answer to the offer is the
      estate's setup step.
    location: docs/governance/bmad-estate-scripts.toml:13
    severity: low
  - summary: >-
      The override check runs in no gate, and no test holds that it walks every override of the live tree.
    evidence: >-
      `scripts/bmad_override_check.py` is called only by the pixi task `bmad-override-check`: no workflow and no
      detector runs it, and on a fresh checkout it exits 2 (could-not-run) until the estate's setup step has
      written `_bmad/render/.gitignore` (the lead session met this on a fresh worktree). The review dropped
      `bmad-tea.toml` from the walk by mutation: the 26 cases of `tests/scripts/test_bmad_override_check.py` stayed
      green and the live check exited 0 with "9 overrides checked". Smallest change: one live-tree case that holds
      the walk's count equal to the override files under `_bmad/custom/`, and the check run after the setup step
      in a lane. Story 165.11 takes the readers no other Story owned.
    location: tests/scripts/test_bmad_override_check.py:211
    severity: medium
  - summary: >-
      The config keys the cleanup and the conversion removed have no row in the disposition table.
    evidence: >-
      `_bmad/custom/config.toml` lost `[core] communication_language` and `[modules.bmm] user_skill_level`, and
      `_bmad/config.toml` lost the v6 keys `user_name`, `document_output_language`, `planning_artifacts`,
      `implementation_artifacts` and `project_knowledge`. A comment in `_bmad/custom/config.toml` records the
      pins; `docs/governance/bmad-override-dispositions.toml`, one row per rule, holds no row for them. Each key is
      the installer's or stale on v7, so no rule the estate wrote ends. Smallest change: one row with a reason and
      an owner. Story 165.11 takes it with the other readers.
    location: docs/governance/bmad-override-dispositions.toml:1
    severity: low
  - summary: >-
      The estate's copy of the multi-project resolver has no caller, and a v7 skill resolves no project layer.
    evidence: >-
      `scripts/bmad_resolve_config.py` is named only by docs pages and by the docstring of `scripts/bmad-switch`.
      With `BMAD_ACTIVE_PROJECT=pyforge-steward`, v7's `_bmad/scripts/resolve_config.py` returns only
      `core.output_folder = {project-root}/_bmad-output`; the estate's copy adds the project's `output_folder` and
      `active_project`. The 6.x resolver at 6d820d9063 returned the same unprefixed `core.output_folder`, so no
      reader lost a value. marshal Story 139.1 gives project addressing its v7 home, and steward Stories 164.3
      and 164.4 convert the stores it addresses.
    location: scripts/bmad_resolve_config.py:1
    severity: low
  - summary: >-
      `lint-types` treats 17 script names as setup's where setup owns 11.
    evidence: >-
      `bmad_scripts()` in `scripts/lint_types.py` leaves alone an unlisted file in `_bmad/scripts/` whose name
      equals any `*.py` of the `bmad` skill's `scripts/` folder (17 names, `startup_check.py` and `migrate_v6.py`
      among them); setup's own `SHARED_SCRIPTS` holds 11. The review planted a lint-broken `startup_check.py` in
      `_bmad/scripts/` and `lint-types` exited 0. Setup deletes such a file on its next run, so nothing lasting
      escapes the lint. Smallest change: read the 11 names from setup's `SHARED_SCRIPTS`. Story 165.11 takes it
      with the workflow's change filter.
    location: scripts/lint_types.py:140
    severity: low
  - summary: >-
      The cases of the installer-tree probe do not tell the `bmad` skill's `SKILL.md` from a bare `bmad/` folder.
    evidence: >-
      The review changed the fallback in `src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py` to
      test the folder where it tests `SKILL.md`: the eight new cases of
      `src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py` stayed green. Story
      165.3 replaces the probe with the reading from the lock and the module records.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py:625
    severity: low
---

<intent-contract>

## Intent

**Problem:** Story 164.1 installed the v7 skills, but `_bmad/` is still the 6.x installer's: its manifests, `core/`
and `bmm/` config, the seven v6 keys, and 6.x copies of the shared scripts. v7's `setup` exits 1 without answers,
deletes `_bmad/scripts/memlog.py` and `_bmad/scripts/bmad_tea_playwright.py`, and overwrites the estate's
multi-project `resolve_config.py`. Four overrides target removed skills, `bmad-build.toml` halts the v7 render on
`workflow.review_layers`, ten installer-owned skill files carried local edits that the v7 install replaced, and
`scripts/lint_types.py` tells the estate's scripts from the installer's by a manifest the cleanup deletes.

**Approach:** one tracked answers file drives setup; an estate setup step runs setup from it and then puts back the
estate's own scripts that setup removes from `_bmad/scripts/`; the cleanup runs once with `--clean`; each override
is converted to keys its v7 skill declares or removed with its rules rehomed, and a disposition table records every
override and every edited installer file; a render check judges every override against its skill; `memlog.py` and
the multi-project resolver move to estate-owned paths under `scripts/`; `lint-types` reads an estate-owned list.

Ledger key: `164-2-v7-setup-runs-from-tracked-answers-the-v6-leftovers-go-and-every-override-renders-or-is-rehomed`.
Type / Effort / Deps: chore / L / S-164.1 (done). Flag: none (a chore).

### Readings this Story makes

- **Where the new records live.** `docs/governance/`, beside `bmad-module-set.toml` and `estate-skills.toml`, the
  registries the estate writes by hand and a check holds: `bmad-setup-answers.toml` (the answers, in the exact
  format setup's `--module-answers` reads, which allows nothing but `[modules.<code>]` tables),
  `bmad-estate-scripts.toml` (the estate's own scripts that sit in setup's `_bmad/scripts/`) and
  `bmad-override-dispositions.toml` (the disposition table). Scripts go under `scripts/` with tests under
  `tests/scripts/` (the foundry target tree).
- **The five answers, in v7's form.** Ruling (i): `design_system` is the modernist design system, `voice_guide` is
  empty, `repo_topology` is `monorepo`, and `founder` is installed; ruling (ad): the record folders are
  `docs/foundry/creative/` and `docs/foundry/founder/`. The three paths are written `{project-root}/<path>`, the
  form v7's own defaults use (`{project-root}/creative`): v7's renderer leaves a relative path as written
  (`render_skill.py`, `_resolve_config_value`), so a skill run from another folder would miss it. `voice_guide` is a
  `user`-scope question, so setup writes it to `_bmad/custom/config.user.toml`, which `_bmad/custom/.gitignore`
  ignores; the answers file still holds it, so a fresh clone's setup step answers it too.
- **The estate setup step.** `scripts/bmad_setup.py` (pixi task `bmad-setup`): finds the `bmad` skill by name in
  `.agents/skills/`, `.claude/skills/` or `.devin/skills/` following links, keeps the bytes of each script
  `bmad-estate-scripts.toml` lists (from the working tree, else from `HEAD`), runs setup with the tracked answers,
  and writes each listed script back with its mode. It runs setup with the environment's own Python, never
  `uv run`, so it fetches nothing (setup has no third-party dependency).
- **Why put-back and not a path setup owns.** `setup.py`'s `ensure_scripts` rebuilds `_bmad/scripts/` whenever it
  holds anything beyond its eleven shared scripts, so any estate file there is deleted on every run; the setup step
  puts back what the list names. Setup's status therefore reads `shared_scripts: stale` while the TEA generator is
  carried there, until marshal Story 139.16 moves it to `scripts/`.
- **The render check.** `scripts/bmad_override_check.py` (pixi task `bmad-override-check`): for every
  `_bmad/custom/<skill>.toml` and `.user.toml` it finds the skill by name (links followed), runs the
  installed `_bmad/scripts/resolve_customization.py --check` (v7's own validator of overrides against the skill's
  `customize.toml`) and, where the skill has a `workflow.md`, `_bmad/scripts/render_skill.py`. It prints one line per
  finding naming the file and the key, and it also holds the disposition table: every row names an override (file
  and key, both present) or a reason and the owner of what replaces it. Exit 0 clean, 1 findings, 2 could-not-run.
- **Where the moved scripts go.** `memlog.py` to `scripts/memlog.py`, byte for byte; the multi-project
  `resolve_config.py` to `scripts/bmad_resolve_config.py`, with the 6.x helpers it imported from `config_utils.py`
  copied in, because setup replaces that `config_utils.py` with v7's.
- **What `lint-types` reads.** `bmad-estate-scripts.toml`: the ruff legs check the listed scripts, and a list that
  cannot be read, or a listed script that is missing, is a could-not-run. Setup deletes any unlisted file in
  `_bmad/scripts/` on its next run, so the list is the whole set by construction.
- **TEA and `bmad-tea.toml`.** TEA v4.10.3 ships `migration-1.toml` to `migration-3.toml` under
  `.agents/skills/bmod-tea/`; none names `_bmad/custom/bmad-tea.toml`, and `bmad-tea` is installed, so the cleanup
  never lists it as unused. Its one key, `agent.persistent_facts`, is declared by v7's `bmad-tea`, so it is kept
  as it is; the disposition table says so.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-192 (v7 setup, cleanup and overrides): this Story builds it.
- spec-pyforge-marshal:MARSHL-CAP-310: the four `bmad-build-auto` rows of the disposition table are written from its
  rendered text, and the three overrides it names are written into `_bmad/custom/bmad-build-auto.toml`; marshal
  Story 139.9 builds the rest of it.
- spec-pyforge-steward STEWRD-CAP-11, STEWRD-CAP-16 and STEWRD-CAP-153, and `spec-pyforge-testing-charter` (its surface holds
  `_bmad/scripts/bmad_tea_playwright.py`): surface reconciles, written by the lead session.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red, its log in the lane's scratch folder.
- Commit the work before the first setup run, so setup's change is one readable diff.
- Run setup and the cleanup only in this worktree, only through the steps above.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never run `steward estate realize`, `steward provision`, `bmad-tea-install`, `pr-preflight` or `detectors-ci`.
- Never edit a locked skill's bytes, move a skill folder, or touch the other lane's paths (Story 164.9).
- Never edit a `SPEC.md`, a memlog, a ledger, `epics.md`, the spec-surface baseline, the roadmap, `docs/MAP.md`,
  the capability ledger, a Dream or a deferred-work ledger.
- Never fetch a package: run v7's scripts with the environment's own Python.
- Never skip, mark as expected failure or delete a test; a restated test still fails on planted wrong input.

## Acceptance Criteria

**Given** setup without answers exits 1 on the first pending question; it deletes `_bmad/scripts/memlog.py` and
`_bmad/scripts/bmad_tea_playwright.py` and overwrites the multi-project `resolve_config.py`; the cleanup lists ten
legacy paths and nine stale keys; the `bmad-build` render halts on `workflow.review_layers`; four overrides target
removed skills; ten installer-owned skill files carried local edits; and `lint-types` reads the manifest the cleanup
deletes
**When** the setup step runs setup from the tracked answers file and puts back the estate's scripts, the cleanup runs
with `--clean`, each override is converted or removed with its rules rehomed, each edited file and each override has
a disposition row, `memlog.py` and the multi-project resolver move under `scripts/` with their callers re-pointed,
and `lint-types` reads the estate-owned list
**Then** the checks below hold
**And** both halves of steward's suite pass in `pyforge-steward`, the render check passes and `lint-types` exits 0;
the evidence names each other lane left red and the Story named to repair it

- **AC1 — The setup step exits 0, and a second run leaves the tree clean.** Expected: exit 0 twice, then nothing.

  ```bash
  pixi run --frozen -e pyforge-guild bmad-setup
  pixi run --frozen -e pyforge-guild bmad-setup
  git status --porcelain
  ```

- **AC2 — Setup's status names no unanswered question, no unused override and no retired skill.** Expected: exit 0;
  `pending_questions`, `custom_unused` and `retired_skills` empty.

  ```bash
  .pixi/envs/pyforge-guild/bin/python .agents/skills/bmad/scripts/setup.py --project-root . --skill .agents/skills/bmad --status
  ```

- **AC3 — The cleanup's list-only run reports no legacy path and no stale key.** Expected: exit 0; both lists empty.

  ```bash
  .pixi/envs/pyforge-guild/bin/python .agents/skills/bmad/scripts/migrate_v6.py --project-root . --skill .agents/skills/bmad
  ```

- **AC4 — The render check exits 0 on the tree, and 1 naming file and key on a planted undeclared key; a
  disposition row with neither an override nor a reason fails.** Expected: exit 0, then the test passes (its
  planted cases were red first).

  ```bash
  pixi run --frozen -e pyforge-guild bmad-override-check
  pixi run --frozen -e pyforge-guild python -m pytest -q -p no:cacheprovider tests/scripts/test_bmad_override_check.py
  ```

- **AC5 — The setup step's and the moved scripts' tests pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest -q -p no:cacheprovider tests/scripts/test_bmad_setup.py tests/scripts/test_bmad_resolve_config.py
  ```

- **AC6 — `memlog.py` is at `scripts/memlog.py`, the TEA generator equals the branch point's copy and its tasks exit
  0, and setup's method scripts are tracked.** Expected: the first prints nothing; the next two exit 0; the last
  lists the three files.

  ```bash
  git diff --exit-code "$(git merge-base HEAD bmad-v7-wave-1-2026-12-11)" -- _bmad/scripts/bmad_tea_playwright.py
  pixi run --frozen -e pyforge-guild tea-playwright-check
  pixi run --frozen -e pyforge-guild tea-playwright-all && git status --porcelain
  git ls-files _bmad/method/scripts
  ```

- **AC7 — `lint-types` exits 0 without the manifest, and its gate test passes.** Expected: exit 0 twice.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  pixi run --frozen -e pyforge-guild python -m pytest -q -p no:cacheprovider tests/scripts/test_lint_types_gate.py
  ```

- **AC8 — The backup folder is untracked.** Expected: no output from the first; the second exits 0 (ignored).

  ```bash
  git ls-files | grep -c '^\.v6-v7-migration-backup-' || true
  git check-ignore -q .v6-v7-migration-backup-*/_bmad/config.toml
  ```

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-192; FR-66; works with STEWRD-CAP-11, STEWRD-CAP-16 and STEWRD-CAP-153, spec-pyforge-marshal:MARSHL-CAP-310
  and `spec-pyforge-testing-charter`; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, rulings (i), (ad), (w), (p), (bx) and (cd).
- Epic: Epic 164, wave 1 of the execution branch; this Story's branch is `v7-w1-s164-2`, cut from the wave's branch
  at `6d820d9063`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on branch `v7-w1-s164-2` from `6d820d9063`, in this order: the lint-types list and its gate test, the moves of
`memlog.py` and the resolver, the setup step with the answers and the two record folders, the render check, the
first setup run (one commit holding only setup's change), the cleanup `--clean` (one commit), the conversion of the
overrides with the disposition table, and the re-verification of the docs pages whose listed sources moved.

**The acceptance criteria, read from their exit codes on this branch's final commit:**

- AC1: `bmad-setup` exits 0 on both runs; after the second, `git status --porcelain` prints nothing. Setup's own
  report says `status: repaired` on every run, because it rebuilds `_bmad/scripts/` whenever the TEA generator is
  there; the step writes the generator back with its bytes and mode, so the tree does not move.
- AC2: exit 0; `pending_questions`, `pending_defaults`, `custom_unused` and `retired_skills` are empty.
  `shared_scripts` reads `stale`, `current` false and `next` "bmad setup", for the one reason the readings give (the
  TEA generator in `_bmad/scripts/`, until marshal Story 139.16). The status run fetches each module's `bmod.toml`
  from `raw.githubusercontent.com` to check for updates; run it with `https_proxy=http://127.0.0.1:9` (and
  `HTTPS_PROXY`) to keep it offline, and the update state reads `could-not-check`.
- AC3: exit 0; `legacy_leftovers`, `stale_config_keys` and `unused_customizations` are empty.
- AC4: `bmad-override-check` exits 0 ("10 overrides checked, 5 rendered, 32 disposition rows"); its test file
  passes 26 of 26, red first (26 failed before the check existed, then 3 until the table was written). On a
  scratch copy, a planted `[workflow.not_a_v7_key]` in `bmad-build.toml` exits 1 with
  `FINDING _bmad/custom/bmad-build.toml: workflow.not_a_v7_key: unknown-key`, and a planted key in a `.user.toml`
  is named the same way.
- AC5: 21 passed. AC7: `lint-types` exits 0 and the gate test passes 54 of 54 (13 red first).
- AC6: the TEA generator is byte-equal to 6d820d9063's copy; `tea-playwright-check` exits 0; `tea-playwright-all`
  exits 0 but leaves eight modified pages, on 6d820d9063 as here (the second `deferred` entry); `git ls-files
  _bmad/method/scripts` lists `frontmatter.py`, `spec_lint.py` and `tickets.py`.
- AC8: no backup path is tracked; `git check-ignore` exits 0 (the backup folder's own `.gitignore` holds `*`, so
  no repo ignore line was added).

**Where each 6.x rule went** is `docs/governance/bmad-override-dispositions.toml`, one row per rule: the ten edited
installer files (four in `bmad-build-auto`, written from spec-pyforge-marshal:MARSHL-CAP-310 and saying so), the four
removed overrides and every override that stays. The two `bmad-build` review layers are lenses in both review
sets, wrapped in the stock lenses' "Launch a context-free subagent" line; `bad_spec` is written `bad_plan` (v7's
triage class) and the frontmatter fact names the plan, in both build overrides. `bmad-build-auto.toml` gains the
compression step (`activation_steps_prepend`), the structure-graph fact and the retrieval step
(`activation_steps_append`); a render shows them in that order, all before v7's step 1 and its intent check. The rules of `bmad-spec.toml`, `bmad-prd.toml` and `bmad-architecture.toml` move verbatim to
the Product Owner's, Product Manager's and Architect's overrides; `bmad-cis-design-thinking.toml`'s step ends with
CIS (ruling (aq)). `bmad-tea.toml` is kept unchanged: TEA v4.10.3's migrations never name it, and v7's `bmad-tea`
declares its one key.

**The link shape.** On a scratch copy with `skf-export-skill` moved from `.claude/skills/` to `.agents/skills/` and
linked back, the setup step exits 0 and moves no file under `_bmad/` or `docs/`, the render check exits 0 with the
same counts, the check's test passes 26 of 26, and `lint_types.bmad_scripts` returns the one listed script.

**What differs from the Given.** Setup's status at the branch point already listed no retired skill (Story 164.1
removed them) and five pending questions and thirteen pending TEA defaults. The cleanup listed ten legacy paths and
nine stale keys, as the Given says. In a linked worktree setup seeds the gitignored `_bmad/custom/config.user.toml`
from the main checkout's copy; nothing tracked carries it. `docs/foundry/` is outside the docs map
(`docs/MAP.md` § "Outside this map"; `docs_map_hygiene.py` walks only the four quadrants), so `docs/map.yaml` needed
no row for the two record folders, each of which holds its agent's `record-README.md` as its `README.md`.

**Outside the minted Surface** (named in `surface:`): steward's `estate_reconcile.py` (its memlog argv), with its
unit test and the lint-types meta-test restated (each shown failing on a planted wrong input; the meta-test names
setup's eleven scripts, so it hands no repo root to the code under test); steward's `suite.py`, whose installer-tree
probe read `_bmad/core` and `_bmad/bmm`, which the cleanup removes, and now also reads v7's record of the install,
`_bmad/config.toml` beside the `bmad` skill found by name in a skill root (eight new cases in
`test_suite_wired_class_predicates.py`, four red first; the larger reading from the lock and the module records
stays Story 165.3's); the station-tests workflow's `steward_live` list, which gains `scripts/memlog.py` because
steward's estate test names the moved script (the trigger-map test was red), and the two pages that list those two
files as sources, re-verified (`recipe-testing-and-builds.md` and `manticore-studio.md`; the second was stale at
6d820d9063 on the same source); marshal's
`cli/challenge.py`, `dispatch_land.py`, two docstrings and three tests (the memlog path); `scripts/bmad-switch` and
`scripts/memlog_fidelity_check.py` (text); `docs/governance/guild-roster.json` (the `spec_md` denial's reason); the
five docs pages that named the moved scripts; and the twenty pages whose listed sources this change touched, read
against the diff and re-verified (docs-currency judges a page by its sources' commit dates).

**Lanes left red or warning by this Story** (each read on this branch and on 6d820d9063, one at a time):
`bmad-estate-check` exits 2 (could-not-run: `_bmad/_config/manifest.yaml` is gone), with the two
`scripts-lib-test` cases and the docs-currency `bmad-estate-llms-full.md` warning that follow from it (scribe
Story 44.3); doctor's `bmad-method-version-drift` turns from version warnings into could-not-evaluate (doctor Story
83.9); doctor's `bmad-render-config-ambiguity` adds a warning for `record_folder` at `modules.creative` and
`modules.founder`, which v7 resolves per module (`resolve_config.py --key modules.founder.record_folder`), so the
6.x renderer's rule no longer applies (doctor Stories 83.8 and 83.9); marshal's live-tree half adds two failures
(the first `deferred` entry); the `lint-types` workflow's change filter still names
`_bmad/_config/files-manifest.csv` and not `docs/governance/bmad-estate-scripts.toml` (Story 165.11). The station
personas' meta-tests, steward's pipeline truth, scribe's catalog test, doctor's drift and hygiene sources, the doctor
and scribe package halves and marshal's package half read the same on both commits.

## Spec Change Log

- 2026-12-11: minted on branch `v7-w1-s164-2` from the Story's text in `epics.md`, released by ruling (ca). Status
  `draft`.
- 2026-12-11: `ready-for-dev`. The records' homes, the setup step, the render check and the readings above were
  settled against the tree, setup's and the cleanup's list-only runs, and v7's `--check` of each override.
- 2026-12-11: `in-progress`. Each test first and red, then the code; the work committed before the first setup run.
- 2026-12-12: `in-review`. Built and measured as the Result says; three findings outside the Surface are
  `deferred`, and `_bmad/render/.gitignore` leaves `surface:` (setup writes it, and the repo ignores `_bmad/render/`).
- 2026-12-12: still `in-review`. The bar on that commit found steward's live half red on eight tests the change
  turned red (the installer-tree probe, the trigger map's root handoff and `scripts/memlog.py` read, a CAP citation)
  and a format finding in `lint-types`; each is fixed as the Result says, and `surface:` names the three files and
  the two pages that list two of them as sources.
- 2026-12-12: `done`. **Reviews and `done`.** The one full review, on Sonnet and in a separate session (operator ruling (bx)), passed the Story with no finding that sends it back. It ran the setup step twice (exit 0, tree unchanged), deleted the TEA generator and saw a third run restore it byte for byte, planted an undeclared key in each of the ten override files (each exits 1 and names the file and the key), counted the ten edited installer files again from the 6.x hashes and read every hunk against the 6.x files (each rule has a row), and found no live caller of the old memlog path. Its findings that do not send the Story back are the six `deferred:` entries added at `done`, and one docs line the lead session corrected in the `done` change: `docs/how-to/manticore-studio.md` was re-dated while its prerequisite line still read bmad-method 6.12.2, and it now reads 7.2.1, the version the environment holds. The review also read steward's pipeline truth on both commits: `bmad-method` reads installed 7.2.1 with no drift at this Story's tip, where it read 6.12.4 with two drifts before, so the Result's "reads the same on both commits" holds for the verb's exit and its other members and not for that row. The lane merged into the wave's branch as `e8f2a3d8af`. On that tree the lead session ran, each read from its exit code: the setup step twice with the network closed (exit 0, `git status --porcelain` empty after each), `bmad-override-check` (exit 0, "10 overrides checked, 5 rendered, 32 disposition rows"), `pyforge-steward-test` (exit 0: 2736 passed, 4 skipped; 33 passed), `pyforge-steward-live-test` (exit 0: 2134 passed, 4 skipped; 74 passed), `steward-share-tree-test`, `skill-lock-check`, `lint-types` and `tea-playwright-check` (each exit 0). On a trial tree that holds Story 164.9's lane too, the same commands exit 0 (the live half: 2137 passed, 4 skipped; 74 passed); there the package half's first run met one timing test of `test_preflight_concurrency.py` under machine load, which passes alone and on the second run, and the override check exits 2 on a fresh worktree until the setup step has run (a `deferred:` entry). Lanes this Story leaves red or warning, each with the Story that repairs it: `bmad-estate-check` exits 2, with the two `scripts-lib-test` cases and the docs-currency warning on `docs/reference/bmad-estate-llms-full.md` that follow from it (scribe's Story 44.3, the lane this Story's text names); doctor's `bmad-method-version-drift` and `bmad-render-config-ambiguity` (doctor's Stories 83.8 and 83.9); two more failures in marshal's live half, `test_flag_mandate_overrides.py` (marshal's Story 139.9; the first `deferred:` entry); the `lint-types` workflow's change filter (Story 165.11). The lead session amended STEWRD-CAP-192, STEWRD-CAP-11 and `spec-pyforge-marshal:MARSHL-CAP-303` to what was built, added the four scripts to steward's surface, amended the Story's Surface to the files the build changed, and moved STEWRD-CAP-192's ledger row to rule 10 (steward's Dream, the 2026-12-12 entry 'Story 164.2 is built', decisions of the lead session under operator ruling (cd)). The lead session wrote `done` in the wave's pull request, before it merged, through the worktree's own feed on 2026-12-12.
- 2026-12-12: a lane the wave's full preflight found red that this Result did not name (the lead session, after `done`; on the wave's tree at `79097ec32a`; no code moved). `pyforge-atlas-live-test`: `test_planning_record.py::test_closed_deferred_verified_citations_resolve_to_real_lines` and `::test_design_thinking_custom_override_resolves_project_name_in_title` (2 failed, 377 passed) read `_bmad/custom/bmad-cis-design-thinking.toml`, which this Story's cleanup removed (`e8f1c1f9bd`; the override's step ends with CIS, ruling (aq)); steward Story 165.6, whose Surface holds atlas's files that name a v6 config path and whose Then asks both halves of atlas's suite to pass.
- 2026-12-12: a check the wave's pull request found red in CI that this Result did not name, and that the local preflight has no lane for (the lead session, after `done`; pull request #2549's run on `57b8643cb3`; no code moved). `oracle`, the one job of the `marshal-local-recipes-seed-oracle` workflow: `src/shared/packages/pyforge-marshal/tests/integration/test_local_recipes_empty_plan.py::test_local_recipes_adopt_dry_run_yields_empty_plan_excluding_deferred` and `::test_local_recipes_update_dry_run_yields_empty_plan_with_documented_skips` (2 failed, 7 deselected) raise `PreconditionFailure: managed-content-modified`, because the seed model's recorded hash of the managed launcher `scripts/bmad-switch` (`9f8713cc`) no longer matches its content (`e99a0d2c`): this Story moved the multi-project config overlay out of that launcher to the estate's resolver (`3ce74e3899`). Marshal's Story 139.17, which retires that launcher, the marker and the two links from the seed model, repairs it; recording a new hash here would be undone by that Story.

## Criteria from v6 epics.md (Story 164.2)

As a maintainer who has to run setup again after every BMAD move,
I want setup driven by one tracked answers file, the v6 leftovers cleaned, each override rendering or rehomed, and the local scripts kept where setup does not reach,
So that `_bmad/` is the same after every run and no rule the estate wrote stops applying without a record.

**Type:** chore • **Effort:** L • **Deps:** S-164.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-192; FR-66; works with spec-pyforge-steward STEWRD-CAP-11, STEWRD-CAP-16 and STEWRD-CAP-153, with spec-pyforge-marshal:MARSHL-CAP-310 (whose rendered text names the home of each of the four edited `bmad-build-auto` files) and with `spec-pyforge-testing-charter` (whose surface holds `_bmad/scripts/bmad_tea_playwright.py`), each recorded there as a surface reconcile when the Story is built; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `_bmad/config.toml`, `_bmad/custom/` (its 15 tracked files), `_bmad/_config/` (the four installer manifests), `_bmad/core/`, `_bmad/bmm/`, `_bmad/scripts/memlog.py`, `_bmad/scripts/bmad_tea_playwright.py`, `_bmad/scripts/resolve_config.py`, `scripts/lint_types.py`, `tests/scripts/test_lint_types_gate.py`, `pixi.toml` (the tasks that call the scripts), `_bmad/method/scripts/` (new and tracked: `tickets.py`, `spec_lint.py` and `frontmatter.py`, which setup installs), the tracked answers file, the disposition table and the render check (new), `docs/foundry/creative/` and `docs/foundry/founder/` (new; operator ruling 2026-12-07 (ad): 'Confirm both names (Recommended)'), `docs/map.yaml`; as built (a decision of the lead session of 2026-12-12 under operator ruling (cd); steward's Dream, the entry 'Story 164.2 is built'): `scripts/bmad_setup.py`, `scripts/bmad_override_check.py`, `scripts/bmad_resolve_config.py` and `scripts/memlog.py` with their tests under `tests/scripts/` and `tests/scripts/scripts-lib-test.txt`, `docs/governance/bmad-setup-answers.toml`, `docs/governance/bmad-estate-scripts.toml`, `docs/governance/bmad-override-dispositions.toml`, setup's shared scripts under `_bmad/scripts/`, the callers of the moved memlog script (marshal's `cli/challenge.py`, `dispatch_land.py`, `core/dispatch_landing.py`, `core/findings.py` and three unit tests; `scripts/bmad-switch`; `scripts/memlog_fidelity_check.py`; one reason text in `docs/governance/guild-roster.json`), steward's `estate_reconcile.py` and `suite.py` with `tests/unit/test_estate.py`, `tests/unit/test_suite_wired_class_predicates.py` and `tests/meta/test_lint_types_bmad_scripts.py`, the `steward_live` list of `.github/workflows/pyforge-station-tests.yml`, and the docs pages re-verified against the change; `docs/map.yaml` did not move (the two record folders are outside the docs map)
**Given** setup without answers exits 1 on the first pending question; in the rehearsal it deleted `_bmad/scripts/memlog.py` and `_bmad/scripts/bmad_tea_playwright.py` and overwrote `resolve_config.py` (the multi-project logic), `resolve_customization.py`, `render_skill.py` and `config_utils.py`; the cleanup removed ten legacy paths and nine stale keys and left `_bmad/skf/`, `_bmad/_config/skf-manifest.yaml`, `_bmad/config.yaml` and `_bmad/module-help.csv`; the `bmad-build` render halts on `workflow.review_layers`; four overrides target removed skills (`bmad-spec.toml`, `bmad-prd.toml`, `bmad-architecture.toml`, `bmad-cis-design-thinking.toml`); ten installer-owned skill files carry local edits (four in `bmad-build-auto`, three in `bmad-sprint-planning`, one each in `bmad-retrospective`, `bmad-spec` and `bmad-brainstorming`; the snapshot's count, read again at build); and `scripts/lint_types.py` reads `_bmad/_config/files-manifest.csv`, which the cleanup deletes, to tell the estate's own scripts in `_bmad/scripts/` from the installer's; and setup's list of candidate skill roots names `.agents/skills` first and has no `.devin/skills`; the list is in v7's copy of `config_utils.py` (`.agents/skills/bmad/scripts/config_utils.py`, lines 28 to 39 on the rehearsal clone), which setup writes over today's `_bmad/scripts/config_utils.py` (119 lines when read on 2026-12-10, with no such list), so its status report reads the real tree and the Claude Code links and never the Devin links
**When** the Story's own agent runs setup in its worktree (operator ruling 2026-12-07 (w): 'Story's agent, in its worktree (Recommended)') from a tracked answers file holding the five answers of ruling (i), with the two record folders named as ruling (ad) confirms them, and runs the cleanup with `--clean`, each override is converted to keys the v7 skill declares or removed with its rules rehomed, each of the ten edited files gets a row in a disposition table (re-expressed as an override, or dropped with its reason and the owner of what replaces it), `memlog.py` moves to a path setup does not own with its callers re-pointed, `bmad_tea_playwright.py`, which setup deletes, is restored at its path from the branch point by the estate's setup step after each setup run, and carried so until marshal's Story 139.16 moves it to `scripts/`, the multi-project logic of `resolve_config.py` is kept in an estate-owned copy until marshal's Story 139.1 gives project addressing its v7 home, and `lint-types` tells the estate's scripts from setup's without the manifest
**Then** setup exits 0 and a second run of the estate's setup step (setup, then the restore) leaves `git status --porcelain` empty; its status report names zero questions without an answer, zero unused overrides and zero retired skills; the cleanup's list-only run reports no legacy path and no stale key; a render check exits 0 for every skill with an override and exits 1, naming file and key, on a planted undeclared key; a test fails on a disposition row with neither an override path nor a reason; after the estate's setup step `memlog.py` is at its new tracked path, `_bmad/scripts/bmad_tea_playwright.py` equals the branch point's copy and the tasks that call it exit 0, and `_bmad/method/scripts/` holds the three scripts, tracked; `pixi run -e pyforge-guild lint-types` exits 0
**And** the rules of the four removed overrides (requirements come from capabilities, a constraint becomes a decision, the flag block, the arrow from a requirement to its capability) each have a named v7 home or a named reason they end; the four `bmad-build-auto` rows are written from the rendered text of spec-pyforge-marshal:MARSHL-CAP-310 (marshal's Story 139.9 builds it and depends on this Story) and say so; TEA's own migration of `bmad-tea.toml` runs before the cleanup may list it as unused, and if TEA at its locked ref has no such migration, or leaves a key the v7 skill does not declare, the override is converted like the others or removed with its rules rehomed, and the disposition table says which; the `.v6-v7-migration-backup-*` folder stays untracked; what each script reads after the store conversion is its reader's Story (the matrix generator is marshal's Story 139.16 and the ledger sync its Story 139.6; `memlog.py` stays at its estate-owned path while a Spec memlog exists, and Story 164.10, which folds the last four, retires it or names each caller left); by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward`, the render check passes and `lint-types` exits 0, and its evidence names each other lane still red and the Story named to repair it; the ones known now are the readers of a file the cleanup removes: the station personas' meta-tests (Stories 165.6 and 165.10 and the other lanes' skill Stories), steward's pipeline-truth (Story 165.3), scribe's estate catalog (scribe's Story 44.3), doctor's drift checks (doctor's Stories 83.8 and 83.9) and the `lint-types` workflow's manifest argument (Story 165.11); a steward test that this Story's change makes false is restated in this Story to state what is true of the tree after it, with no test skipped, marked as an expected failure or deleted, the smallest change to steward source that keeps a reader's behaviour on the new tree is this Story's too, and each such file joins its Surface (a decision of the lead session of 2026-12-11 under operator ruling (cd); steward's Dream, the entry 'Stories 164.2 and 164.9 build beside each other')
**Status:** done (released by the operator on 2026-12-11)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-65` (FR-66). Restored on the evidence of `archive-v6/epics.md` line 11737, the archived Story 164.2's `**FR/AD:**` field: spec-pyforge-steward CAP-192; FR-66; works with spec-pyforge-steward CAP-11, CAP-16 and CAP-153, with spec-pyforge-marshal:CAP-310 (whose r
