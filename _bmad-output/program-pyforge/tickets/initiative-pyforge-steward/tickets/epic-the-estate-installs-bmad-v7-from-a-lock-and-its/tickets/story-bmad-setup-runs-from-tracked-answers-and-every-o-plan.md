---
title: "164.2: BMAD setup runs from tracked answers, and every override renders or is rehomed"
type: chore
ticket: 2
created: '2026-12-11'
status: done
story: 164-2-bmad-setup-runs-from-tracked-answers-and-every-override-renders-or-is-rehomed
spec: spec-pyforge-steward
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["_bmad/config.toml", "_bmad/custom/", "_bmad/scripts/", "_bmad/method/scripts/", "docs/governance/bmad-setup-answers.toml", "docs/governance/bmad-estate-scripts.toml", "docs/governance/bmad-override-dispositions.toml", "scripts/bmad_setup.py", "tests/scripts/test_bmad_setup.py", "scripts/bmad_override_check.py", "tests/scripts/test_bmad_override_check.py", "scripts/memlog.py", "scripts/bmad_resolve_config.py", "tests/scripts/test_bmad_resolve_config.py", "scripts/lint_types.py", "tests/scripts/test_lint_types_gate.py", "tests/scripts/scripts-lib-test.txt", "pixi.toml", "docs/how-to/pixi-tasks.md", "docs/foundry/creative/", "docs/foundry/founder/", "src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py", "src/shared/packages/pyforge-steward/tests/unit/test_estate.py", "src/shared/packages/pyforge-steward/tests/meta/test_lint_types_bmad_scripts.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py", "src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py", ".github/workflows/pyforge-station-tests.yml", "docs/how-to/recipe-testing-and-builds.md", "docs/how-to/manticore-studio.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_landing.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_landing_live_tree.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_heal.py", "scripts/memlog_fidelity_check.py", "docs/governance/guild-roster.json", "docs/how-to/one-chain-station-ops.md", "docs/how-to/reconcile-spec-surface.md", "docs/how-to/manage-worktrees-with-bmad.md", "docs/reference/agent-instruction-notes.md", "docs/reference/agents-md-on-trigger.md", "docs/tutorials/getting-started.md", "docs/tutorials/onboard-a-machine.md", "docs/tutorials/local-platform-development.md", "docs/how-to/ai-engine-operations.md", "docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md", "docs/how-to/host-nebari.md", "docs/how-to/presentation-deck.md", "docs/how-to/run-herald-live-backend-locally.md", "docs/how-to/troubleshooting-recipe-builds.md", "docs/how-to/run-and-read-pr-preflight.md", "docs/how-to/run-and-understand-detectors.md", "docs/how-to/use-steward-duties-that-need-operator-consent.md", "docs/reference/judgement-vocabulary.md", "docs/explanation/one-chain-lock-and-mop.md", "docs/explanation/the-detector-framework.md", "docs/explanation/herald-four-moments.md", "docs/how-to/refresh-the-estate.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
  - .claude/docs/bmad-v7-knowledge-base.md
warnings: []
deferred:
  - summary: "Every station's test-architecture.md is stale at the branch point already: `tea-playwright-all` rewrites all eight (each source fingerprint, and steward's test-file count 191 to 192), so the last command of AC6 leaves eight modified files on 6d820d9063 and on this branch alike."
    evidence: "2026-12-12: `_bmad/scripts/bmad_tea_playwright.py --all` run on a `git archive` of 6d820d9063 and on this branch's head writes byte-identical pages for all eight stations, each different from its tracked copy. The fingerprint hashes `tickets.toml` and the station's test-file paths: atlas's `tickets.toml` moved in 359839ae74 after the page's last regeneration (124c3a47d0), and steward's inventory gained `tests/meta/test_bmad_method_pin.py` (Story 164.5). This Story changes no `tickets.toml` and adds or removes no station test file. The regenerated pages are other stations' files, so they were reverted."
    location: "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md:8"
    severity: low
  - summary: "`_bmad/custom/config.toml` `[modules.tea]` still holds five keys the installed TEA module does not read: `ci_platform`, `risk_threshold`, `test_design_output`, `test_review_output` and `trace_output`."
    evidence: "The five are at `_bmad/custom/config.toml` lines 33, 34, 42, 44 and 46; TEA's `migration-1.toml` (`.agents/skills/bmod-tea/`) removes them, and stores three of the table's booleans as strings. Steward's provisioning writes the table (`provision.py` `_module_yaml_answers`), so an edit of the table alone would come back. Nothing fails today: no estate code reads the keys. Fix: change what provisioning writes, then the table."
    location: "_bmad/custom/config.toml:33"
    severity: low
  - summary: "Every `/bmad` session's startup check reads the shared scripts as stale and tells the agent to offer a bare `bmad setup`, which deletes the TEA generator from `_bmad/scripts/`."
    evidence: "The review ran the `bmad` skill's `startup_check.py` on a clone of c779e14895 with the network closed: `local_issues` holds `stale_shared_scripts`, because `_bmad/scripts/bmad_tea_playwright.py`, the one row of `docs/governance/bmad-estate-scripts.toml`, is not one of setup's shared scripts. The skill's `SKILL.md` then says to offer `bmad setup`. `pixi run -e pyforge-guild bmad-setup` or git restores the file. marshal Story 139.16 moves the generator to `scripts/` and removes the row; until then the answer to the offer is the estate's setup step."
    location: "docs/governance/bmad-estate-scripts.toml:13"
    severity: low
  - summary: "The override check runs in no gate, and no test holds that it walks every override of the live tree."
    evidence: "`scripts/bmad_override_check.py` is called only by the pixi task `bmad-override-check`: no workflow and no detector runs it, and on a fresh checkout it exits 2 (could-not-run) until the estate's setup step has written `_bmad/render/.gitignore` (the lead session met this on a fresh worktree). The review dropped `bmad-tea.toml` from the walk by mutation: the 26 cases of `tests/scripts/test_bmad_override_check.py` stayed green and the live check exited 0 with \"9 overrides checked\". Smallest change: one live-tree case that holds the walk's count equal to the override files under `_bmad/custom/`, and the check run after the setup step in a lane. Story 165.11 takes the readers no other Story owned."
    location: "tests/scripts/test_bmad_override_check.py:211"
    severity: medium
  - summary: "The config keys the cleanup and the conversion removed have no row in the disposition table."
    evidence: "A comment in `_bmad/custom/config.toml` records the pins; `docs/governance/bmad-override-dispositions.toml`, one row per rule, holds no row for them. Each key is the installer's or stale on v7, so no rule the estate wrote ends. Smallest change: one row with a reason and an owner. Story 165.11 takes it with the other readers."
    location: "docs/governance/bmad-override-dispositions.toml:1"
    severity: low
  - summary: "The estate's copy of the multi-project resolver has no caller, and a v7 skill resolves no project layer."
    evidence: "With `BMAD_ACTIVE_PROJECT=pyforge-steward`, v7's `_bmad/scripts/resolve_config.py` returns only `core.output_folder = {project-root}/_bmad-output`; the estate's copy adds the project's `output_folder` and `active_project`. The 6.x resolver at 6d820d9063 returned the same unprefixed `core.output_folder`, so no reader lost a value. marshal Story 139.1 gives project addressing its v7 home, and steward Stories 164.3 and 164.4 convert the stores it addresses."
    location: "scripts/bmad_resolve_config.py:1"
    severity: low
  - summary: "`lint-types` treats 17 script names as setup's where setup owns 11."
    evidence: "The review planted a lint-broken `startup_check.py` in `_bmad/scripts/` and `lint-types` exited 0. Setup deletes such a file on its next run, so nothing lasting escapes the lint. Smallest change: read the 11 names from setup's `SHARED_SCRIPTS`. Story 165.11 takes it with the workflow's change filter."
    location: "scripts/lint_types.py:140"
    severity: low
  - summary: "The cases of the installer-tree probe do not tell the `bmad` skill's `SKILL.md` from a bare `bmad/` folder."
    evidence: "The review changed the fallback in `src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py` to test the folder where it tests `SKILL.md`: the eight new cases of `src/shared/packages/pyforge-steward/tests/unit/test_suite_wired_class_predicates.py` stayed green. Story 165.3 replaces the probe with the reading from the lock and the module records."
    location: "src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py:625"
    severity: low
---

# 164.2: BMAD setup runs from tracked answers, and every override renders or is rehomed

## Intent

One tracked answers file drives the `bmad` skill's setup, so `_bmad/` is the same after every run. The estate's
setup step keeps the estate's own scripts that setup removes from `_bmad/scripts/`. Every override in
`_bmad/custom/` renders against its installed skill, and a disposition table gives every override a row and every
rule that is no override a reason and an owner.

Ledger key: `164-2-bmad-setup-runs-from-tracked-answers-and-every-override-renders-or-is-rehomed`. Type / Effort / Deps:
chore / L / S-164.1. Flag: none (a chore).

## What holds

- **The answers.** `docs/governance/bmad-setup-answers.toml` holds the answers setup asks for, as
  `[modules."<code>"]` tables of strings, the form setup's `--module-answers` reads. They are the operator's
  rulings of 2026-12-07, (i) and (ad): the modernist design system, no voice guide, a monorepo, and the record
  folders `docs/foundry/creative/` and `docs/foundry/founder/`, each path written `{project-root}/<path>`.
- **The setup step.** `scripts/bmad_setup.py` (pixi task `bmad-setup`, `pixi.toml:1387`) finds the `bmad` skill by
  name in `.agents/skills/`, `.claude/skills/` or `.devin/skills/`, a link followed; keeps the bytes and mode of
  each script `docs/governance/bmad-estate-scripts.toml` lists, from the working tree, else from `HEAD`; runs the
  skill's `scripts/setup.py` with its own interpreter and `--module-answers` (`scripts/bmad_setup.py:113`), so
  nothing is fetched; and writes each kept script back, whatever setup's exit code. Exit 0: setup exited 0 and
  every listed script is back. Exit 1: setup failed. Exit 2: it could not run.
- **The estate's scripts.** `docs/governance/bmad-estate-scripts.toml` is the list of the estate's own scripts that
  sit in setup's `_bmad/scripts/`; it lists none, since the TEA generator is `scripts/bmad_tea_playwright.py`.
  `scripts/memlog.py` and `scripts/bmad_resolve_config.py` are the estate's own, under `scripts/`.
- **The render check.** `scripts/bmad_override_check.py` (pixi task `bmad-override-check`, `pixi.toml:1391`) judges
  every `_bmad/custom/<skill>.toml` and `<skill>.user.toml` against its installed skill with the `bmad` skill's
  `resolve_customization.py --check`, renders a skill that has a `workflow.md` with `render_skill.py`, and prints
  one line for each finding, naming the file and the key. Exit 0 clean, 1 findings, 2 could-not-run; it reads 2 in
  a worktree where setup has not written `_bmad/render/.gitignore`.
- **The disposition table.** `docs/governance/bmad-override-dispositions.toml` holds one `[[row]]` for each rule:
  an override (a file that exists and a key it sets) or a reason it ends and the owner of what carries it. The
  render check holds every row to that shape and every tracked override to a row.
- **`lint-types`.** `bmad_scripts` (`scripts/lint_types.py:157`) lints the `*.py` files in `_bmad/scripts/` that the
  estate list names, and `setup_shared_scripts` (`:140`) reads setup's own list of shared scripts, which it leaves
  alone.
- **Setup's method scripts are tracked.** `git ls-files _bmad/method/scripts` lists `frontmatter.py`,
  `stage_review.py` and `tickets.py`.

## Boundaries & Constraints

- Setup runs only through the setup step, with the environment's own Python; nothing is fetched.
- A locked skill's bytes are never edited: a rule the estate adds to a skill is an override in `_bmad/custom/`.

## Acceptance Criteria

As the entry's `verify` (`tickets.toml`, entry 2).

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-guild python -m pytest -q tests/scripts/test_bmad_setup.py tests/scripts/test_bmad_override_check.py tests/scripts/test_bmad_resolve_config.py tests/scripts/test_lint_types_gate.py` -- expected: exit 0.
- `git ls-files _bmad/method/scripts` -- expected: `frontmatter.py`, `stage_review.py` and `tickets.py`.

## Result

Closed `done` on 2026-12-12 after one full review in a separate session (`review_loop_iteration: 1`). The eight
`deferred:` items of this plan are rows of the station's deferred-work ledger: `DW-steward-164-2-2`,
`DW-steward-164-2-3`, `DW-steward-164-2-4`, `DW-steward-164-2-5`, `DW-steward-164-2-6`, `DW-steward-164-2-7`,
`DW-steward-164-2-8` and `DW-steward-164-2-9`.

## Covers

`STEWRD-CAP-11`, `STEWRD-CAP-16`, `STEWRD-CAP-153`, `STEWRD-CAP-192`, `MARSHL-CAP-310` and `STEWRD-REQ-65`.
