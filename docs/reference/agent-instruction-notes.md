---
sources:
  - scripts/bmad_resolve_config.py
  - .agents/skills/conda-forge-expert/tests/meta/test_all_scripts_runnable.py
  - docs/reference/library-llms-full.md
  - docs/reference/bmad-v7-agent-card.md
  - docs/reference/bmad-v7-field-guides.md
  - scripts/llms_full_check.py
verified: 2026-12-26
---

# Agent instruction notes

The reason behind a rule of `AGENTS.md`, and the reference notes agents read when a trigger fires. The rules
themselves are in `AGENTS.md`, and each one in full is in `docs/reference/agents-md-on-trigger.md`; open a section
here on the triggers in `AGENTS.md` § *Read on trigger*.

## The reasons behind the rules

Read the section of a rule before you change or remove it: each one says what goes wrong without it.

### The writer lock, the seed and the mode table

Operator ruling 1 of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md` § Realization log). A writes every Dream,
Frame, Spec and capability-ledger row until `pyforge.cutover_root` flips to `foundry`; B reads A at a pinned SHA, and
the flip hands the writer lock to B. One writer is the point: two roots that both write a Dream or a Spec give one
capability two contracts. The seed is the Dream plus the initiative ticket and its memlog. A Frame is a pointer to that
seed, never a second seed. The mode table is `docs/foundry/capability-ledger.yaml`; its rules are
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-capability-ledger/modes.md`.

"Never mint a lasting package under `src/shared/packages/`" means a new package directory. A new file in an existing
station package is not a new path.

### Dates, tags and versions: why a tag is unpadded

Most recipes here build their source URL from `{{ version }}`, some as `/v{{ version }}`. A `v2026.07.30` tag against
a `2026.7.30` version therefore resolves to a URL that 404s.

### Story before code

A capability implemented straight from its requirement line, with no Story, skips the dev and review loop and the retro
trigger, and no record says that it was built. A small fix is not exempt for that reason.

### One chain per station

A feature that arrives as its own Dream and its own Spec sketch brings a second capability namespace: its Story cites
ids nobody defined, and no station's memlog records the decision. The review then has to fold it into the owning
station, as steward's STEWRD-CAP-146 to STEWRD-CAP-149 were. Append to the station's Dream instead.

### A requirement's arrow is traced, not counted

An arrow (`FR-n ← <PREFIX>-CAP-m`) written by counting (`FR-n ← CAP-n`, or one capability for each feature section)
resolves to an id that exists and says nothing true. Trace each arrow from the capability's intent and success.
Operator ruling 2026-10-26: "yes forbid it". A requirement cites defined capabilities only; a Constraint reaches code
through an AD. The rule is § 12 of the chain standard,
`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`; the gate is
doctor's `fr-without-cap`; the review lens is an entry of `workflow.extra_review_lenses` in
`_bmad/custom/bmad-agent-dev.toml`. A change that touches several stations is one pull request with one Story for each
station on its own chain, and one merge subject.

### Plans are tracked

A Story's plan is the contract a build is judged against, so it must survive the worktree that built it. A spec that
lives only in Tier 3 goes with the worktree: that has cost one station 13 of 31 story specs. The plan,
`story-<slug>-plan.md` beside its epic's `tickets.toml`, is tracked from the moment it is written. A harness run's
Tier-3 draft, a `bmad-loop` run's included, is scratch.

### Operator-only asks are written down

An ask only the operator can close (a credential-bound proof, a purge, a retire, a decision) that stays in chat or in
one agent's auto-memory is lost with the session. Write it with `scribe capture --type project` and, where a station
owns it, as a `deferred-work-ledger.md` row.

### The local gate before a push

`pr-preflight` covers the lanes that red a pull request: `detectors-ci`, the conda-forge-expert suite's meta-tests, the
station suites, and the coverage floors of the modules a branch touches. A coverage floor measures only touched
modules, so a module can sit under its floor until an unrelated edit reaches it, and a spec-surface stamp is valid only
until the next edit of a governed file. Neither shows in `detectors` or in one station's suite.

A `pixi.toml` or `pixi.lock` change fires `pyforge-core` and all eight station suites in CI, so run
`pixi run -e pyforge-guild pyforge-station-tests` first. Its `pyforge-core` leg runs first and fails fastest: the
sole-ownership meta-tests there scan every station's tree.

### Parallel agents write by path

A parallel agent that resolves a shared "active project" can write into another station's folder, and the failure is
silent. Pass `BMAD_ACTIVE_PROJECT=pyforge-<station>` on the invocation, write the station's initiative by its physical
path, and check where the file landed.

## Common Commands

Everything runs through pixi; `pixi.toml` is the task registry, and `docs/how-to/pixi-tasks.md` lists every task.
**Laptop install:** `pixi install -e pyforge-foundry-full` (CUTOVR-CAP-12: every station plus `build` and `grayskull`).
**`pyforge-guild` is the session default** for planning-chain work: detectors, surface stamps, `fleet-picture`, marshal
dispatch and loop, the token-economy kit, `scribe capture` and `scribe recall`. **`cfe` (about 1.9 GB)** is the recipe-factory
environment: install it for recipe and atlas factory work only, and run Guild tasks with `-e pyforge-guild`. Only
`scribe graph compile` with its graphify, cocoindex and postgres extras needs `-e pyforge-scribe`. The full
recipe-lifecycle reference is `.agents/skills/conda-forge-expert/quickref/commands-cheatsheet.md`.

**Recipes:**

- Build one recipe natively (the default): `pixi run -e cfe recipe-build recipes/<name>`. It runs rattler-build, detects
  the platform and layers conda-forge-pinning, so `${{ python_min }}` resolves as upstream CI resolves it. Variants:
  `recipe-build-docker`, `recipe-build-cross`.
- Lint all recipes: `pixi run -e cfe lint`. It runs `pixi exec --spec "$CFE_CONDA_SMITHY_SPEC" conda-smithy recipe-lint
  --conda-forge`; the pin is set once in `pixi.toml` `[feature.cfe-tasks.activation.env]`.
- Generate a recipe: `pixi run -e grayskull pypi <pkg>` (v1 format), or `pixi run -e cfe generate-recipe`;
  `generate-npm`, `generate-cran`, `generate-cpan` and `generate-luarocks` for the other ecosystems.
- Staged-recipes-style build of the changed recipes: `python build-locally.py`.

**Tests:**

- The conda-forge-expert suite: `pixi run -e cfe test-skill`. Scope it with `--unit`, `--integration` or `--meta`, and
  pick one test with `--keyword <expr>`; network tests are opt-in (`-m network`).
- A station: `pixi run -e pyforge-<station> pyforge-<station>-test`, for example
  `pixi run -e pyforge-warden pyforge-warden-test`.
- `pyforge-core` and all eight stations, as `.github/workflows/pyforge-station-tests.yml` runs them:
  `pixi run -e pyforge-guild pyforge-station-tests`. It covers `pyforge-core-test` and each station's own `-test` task,
  not atlas's Chromium, DuckDB and WASM setup, herald's browser check or scribe's PostgreSQL (`scribe-pg-up`).
- The dashboard's structural gate: `pixi run -e pyforge-atlas dashboard-dryrun`. It builds the Dashboard object offline,
  then runs the Playwright and ARIA suite, which launches a local server.

**Health and status:**

- All detectors: `pixi run -e pyforge-guild detectors` (the CI subset is `detectors-ci`). Exit 0 is a pass, 1 is
  findings, 2 is could-not-run, never a false green. One doctor-sourced task (`bmad-drift-check`, `story-status-check`,
  `spec-surface-check`, `capability-effect-check` and the rest of `python -m pyforge.doctor.sources <name>`) projects
  through `pyforge.doctor.verdict.exit_code_for`, a **different** exit-code domain: the full table and the `2` inversion
  are in `docs/reference/judgement-vocabulary.md` § *Severity and exit codes*. Read a result from the exit code, never
  through a pipe.
- Fleet progress: `pixi run -e pyforge-guild fleet-picture`. It is read-only and never gates; paste its stdout
  verbatim, never reformatted.

## Library catalog

`docs/reference/library-llms-full.md` lists every library, CLI and framework in the pixi environments: what each does,
its version pin, its import name, the environments that carry it, and what is deliberately not installed. It is derived
from `pixi.toml`. Consult it before you import a library or propose a dependency. `pixi run -e pyforge-guild
llms-full-check` exits non-zero when it drifts from `pixi.toml`; `python scripts/llms_full_check.py --fix-floors`
re-syncs the version floors, and the rest is reconciled by hand.

## BMAD Method Documentation

The BMAD Method is the AI-driven development framework of this repository.

- **How it is used here**: `docs/reference/bmad-v7-agent-card.md`, the harness-neutral card. Read it first, and check
  the installed skill before you act on it.
- **What is installed**: `docs/reference/bmad-estate-llms-full.md`, generated. The skills under
  `.agents/skills/bmad-*/` are the authoritative behaviour of the installed version.
- **The detail behind the card**: `.claude/docs/bmad-v7-knowledge-base.md`.
- **Field guides**: `docs/reference/bmad-v7-field-guides.md`. **Upstream docs**: https://docs.bmad-method.org/.

## Multi-Project Pattern

One BMAD installation serves every station. The planning records sit in one store, `_bmad-output/program-pyforge/`, with
one initiative for each station and the guild's. A station's run output stays in its Tier-3 folder,
`_bmad-output/projects/pyforge-<station>/implementation-artifacts/` (operator ruling 2026-12-07 (ae)).
`BMAD_ACTIVE_PROJECT=pyforge-<station>` names the station (`pyforge.core.planning_store.active_station`). The rule is
`docs/reference/agents-md-on-trigger.md` § *Dream-first workflow* item 6.

At session start with a person, ask which station the work targets before you invoke a BMAD skill that writes. Reading
another station's records needs nothing: read the file by its path.

`scripts/bmad_resolve_config.py` resolves the active project in this order: the `--project <slug>` flag of one call,
then `BMAD_ACTIVE_PROJECT`, then none. With none, only the global layers resolve.

**Six configuration layers** (highest priority last):

| Layer | Path | Scope |
|---|---|---|
| 1 | `_bmad/config.toml` | Installer team (regenerated) |
| 2 | `_bmad/config.user.toml` | Installer user (regenerated) |
| 3 | `_bmad/custom/config.toml` | Global custom team, all projects |
| 4 | `_bmad/custom/config.user.toml` | Global custom user, all projects |
| 5 | `_bmad-output/projects/<slug>/.bmad-config.toml` | Project team, active project only |
| 6 | `_bmad-output/projects/<slug>/.bmad-config.user.toml` | Project user, active project only |

Layers 5 and 6 load only when an active project resolves.

## Keeping the planning documents in step with the repository

Marshal's planning documents, in `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/`, state facts about
the factory that move (the skill's version, the conda-forge atlas schema, the MCP tool and phase counts). Two layers
keep them true:

- **The detector**: `pixi run -e pyforge-guild bmad-drift-check`, which runs `python -m pyforge.doctor.sources
  bmad-drift` (`pyforge.doctor.sources.factory`), and `bmad-groundtruth` for the live facts as JSON. It reports pin
  drift, stale counts and rules, stray files, a project file nobody classified, a file tracked under
  `implementation-artifacts/`, and a surface that changed since the baseline.
- **The reconciler**: the BMAD skills. `bmad-agent-po` changes the initiative ticket, its epics and its Stories;
  `bmad-agent-pm` the PRD; `bmad-agent-architect` the architecture; `bmad-project-context` the verified block of
  `AGENTS.md`. Then re-stamp the baseline: `python scripts/bmad_drift_check.py --write-baseline`, with plain `python`,
  because the pixi task is read-only.

Run it after every conda-forge-expert retro or MINOR bump of that skill, and whenever the detector reports
`surface-changed`. The procedure, finding by finding, is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/SYNC-RUNBOOK.md`.

## Skill Reference

| Skill | Purpose | When to invoke |
|---|---|---|
| `conda-forge-expert` | The conda-forge recipe lifecycle (generate, validate, build, submit) | Creating or updating recipes, fixing build failures, any conda packaging |
| `mason-package` | Mason's package craft (`pyforge mason package build` / `ship`, targets, dry-run, the TestPyPI gate) | Building or shipping library artifacts through Mason; not recipe semantics |
| `mason-environment` | Mason's environment craft (`pyforge mason environment lock` / `check`, manifest discovery, `--platform`, engine provenance) | Locking or verifying dependency sets through Mason; not recipe semantics |
| `mason-feedstock-platform-expansion` | Mason campaign: refresh a feedstock and widen its build matrix in one pull request | Platform expansion on a named feedstock; invoke `conda-forge-expert` first |
| `mason-feedstock-failure-remediation` | Mason campaign: triage failing feedstock pull requests (FLAKE / REAL_FIX / BLOCKED) to merge, push or defer | A red autotick or maintainer pull request; invoke `conda-forge-expert` first |
| `bmad-agent-dev` | Implement a story, a feature or a fix from a plan or a ticket. The measured front door is `marshal factory dispatch` (one Story, one session): journaled, benchmarked, with the substrate and compression layers. `marshal factory loop` (many Stories, through the bmad-loop engine) is parked (`MRS-LOOP-019`). Invoking the skill bare is sanctioned but unmeasured | A direct implementation request when the Story exists |
| `bmad-agent-po` / `bmad-agent-pm` / `bmad-agent-architect` | The planning chain: tickets and Stories, the PRD, the architecture | Starting or changing work in `_bmad-output/program-pyforge/` |
| `bmad-project-context` | The verified agent-instructions block in `AGENTS.md`, or a subtree's own `AGENTS.md` (for example `src/shared/packages/pyforge-atlas/AGENTS.md`) | "Set up / refresh / audit agent instructions"; recording an observed agent mistake |
| `bmad-agent-*` (analyst, architect, dev, pm, po, ux-designer, and one per station) | Persona-led work | "Talk to John / Mary / Winston / …" requests |

### SKF skills block

`AGENTS.md` carries one generated block that lists the eight compiled station skills, `pyforge-mason` among them; the
SKF export writes it there and nowhere else. `pyforge-mason` documents Mason's command grammar and its MCP face only;
recipe semantics stay in the hand-authored `conda-forge-expert`.

## BMAD ↔ conda-forge-expert integration

These three rules govern any BMAD-driven effort that touches conda-forge work here. Rules 1 and 2 apply to every BMAD
skill; Rule 3 applies to the planning skills that scope conda-forge stories (`bmad-agent-po` and persona planning). All
three are **always-on** within their scope.

### Rule 1 — BMAD must invoke `conda-forge-expert` for any conda-forge work

When a BMAD agent's current story, task, or sub-task involves any of:

- creating, editing, validating, optimizing, building, or submitting a conda recipe (`recipe.yaml`, `meta.yaml`,
  multi-output, patches under `recipes/<name>/patches/`)
- responding to a conda-forge build failure or staged-recipes review comment
- packaging a PyPI / npm / CRAN / CPAN / LuaRocks / GitHub source as a conda artifact
- working with `pin_subpackage`, `compiler()`, `stdlib()`, `noarch: python`, conda-forge selectors, or rattler-build
  features
- interacting with `pixi run -e cfe …` recipe-build / autotick / submit-pr tasks
- reading or modifying anything under `.agents/skills/conda-forge-expert/`, `.agents/scripts/conda-forge-expert/`,
  `.claude/data/conda-forge-expert/`

…the agent **must** invoke the `conda-forge-expert` skill before producing recipe code or running recipe-related
tooling. The skill's autonomous loop, Operating Principles, Critical Constraints, and Build Failure Protocol are
authoritative — the BMAD story file does not override them.

If a BMAD story's instructions conflict with `conda-forge-expert`'s guidance, the skill wins and the agent records the
deviation on the story.

### Rule 2 — Every conda-forge BMAD effort ends with a retro that improves the skill

When a BMAD effort that did conda-forge work reaches its closeout (final story complete; pull request merged or final
review comment resolved; or the user marks the effort done), the agent **must** run a retrospective focused on the
`conda-forge-expert` skill itself. The retro:

1. Invokes the `bmad-retrospective` skill (or follows its protocol by hand if BMAD is not loaded).
2. Reviews session logs, build failures encountered, recipe diffs, and reviewer comments to identify:
   - **Corrections** — guidance in the skill that is wrong, stale, or misleading.
   - **Refinements** — guidance that worked but was harder to apply than it should have been (missing examples,
     ambiguous wording, missing edge cases).
   - **Additions** — patterns, constraints, gotchas, or build-failure recipes met for the first time that later efforts
     should benefit from.
3. Lands the findings as edits to:
   - `.agents/skills/conda-forge-expert/SKILL.md` (Operating Principles, Critical Constraints, Recipe Authoring
     Gotchas, Build Failure Protocol)
   - `.agents/skills/conda-forge-expert/reference/*.md` (per-topic deep references)
   - `.agents/skills/conda-forge-expert/guides/*.md` (workflow / troubleshooting guides)
   - `.agents/skills/conda-forge-expert/CHANGELOG.md` (a new dated version entry with a one-line summary per finding)
4. Bumps the skill version per semver (PATCH for fixes and clarifications, MINOR for new gotchas or new sections, MAJOR
   only for breaking workflow changes).
5. Captures a team-memory record only if the finding crosses skill boundaries (for example, how BMAD interacts with
   `conda-forge-expert`); skill-internal findings stay in the skill files.

The retro is not optional and not deferrable. An effort is not "done" until the retro lands. One that finds nothing
still writes a CHANGELOG entry: "no skill changes; verified existing guidance held for: <summary of effort>".

### Rule 3 — Planner constraints for conda-forge stories

These rules reshape **story scope** for `bmad-agent-po` and persona planning whenever the work being scoped is
conda-forge recipe work:

- **`noarch: python` recipes have no per-platform test matrix.** A story that splits test coverage by OS for a noarch
  package is invalid. Either commit to per-platform builds (drop `noarch:`) or write a single test matrix.
- **The submission-ready gate is non-negotiable.** A story that targets "submit PR" cannot complete until
  `validate_recipe` + `optimize_recipe` + `scan_for_vulnerabilities` + a green linux-64 build are all green. Plan the
  four checks as explicit acceptance criteria, not implicit "tests pass."
- **Step 8b is a story boundary.** `prepare_submission_branch` is the natural "done for now" point for a
  recipe-authoring story; `submit_pr` belongs to a separate, human-authorized "publish recipe" story. Don't bundle them.
- **`python_min` floor moves.** When planning a story that pins a Python floor, reference the **current**
  `conda-forge-pinning-feedstock` value at implementation time, not a snapshot recorded at planning time.
- **Cross-platform stories require a named build host.** A story authoring a recipe that ships on `win-64` must name the
  build host (Windows host, Windows VM, or "rely on conda-forge CI") in the acceptance criteria — a Linux host cannot
  validate win-64 binaries.

## Parameterized workflows

Two feedstock workflows and one deck workflow are run again and again with new parameters. Name the page and its
parameters in the request:

| Workflow | What it does |
|---|---|
| `docs/how-to/feedstock-platform-expansion.md` | Refreshes a feedstock's recipe at the latest upstream version and widens its build matrix in the same pull request |
| `docs/how-to/feedstock-failure-remediation.md` | Triages red feedstock pull requests to a merge, a push or a deferral |
| `docs/how-to/presentation-deck.md` | Authors, refreshes and checks a deck under `presentations/<slug>/` |

The bulk refresh of every feedstock the operator can modify is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md`.

## conda-forge-expert layout

- **`.agents/skills/conda-forge-expert/scripts/`** — the canonical implementation. Edit code here.
- **`.agents/scripts/conda-forge-expert/`** — the public CLI layer, thin subprocess wrappers. What `pixi run` calls.
- **`.claude/data/conda-forge-expert/`** — runtime state (`conda_forge_atlas.db`, `vdb/`, `cve/`, mappings, caches).
  Gitignored.
- **`.agents/mcp/conda_forge_server.py`** — the MCP server (the SDK's `MCPServer`) with its recipe-authoring, atlas and
  project-scanning tools, its shell client `mcp_call.py` and the manifest `servers.toml` every harness's MCP file is
  rendered from. A harness starts it from its rendered MCP file; the tool schemas surface at call time.

**Three-place rule for a new CI script:** (1) the implementation at
`.agents/skills/conda-forge-expert/scripts/<name>.py`; (2) a thin CLI wrapper at
`.agents/scripts/conda-forge-expert/<name>.py`; (3) a pixi task (`[feature.cfe-tasks.tasks.<name>]` in `pixi.toml`) plus
an entry in the `SCRIPTS` list in `.agents/skills/conda-forge-expert/tests/meta/test_all_scripts_runnable.py`. Missing
any one breaks that meta-test.

**Atlas intelligence.** Daily-use entry points over `conda_forge_atlas.db`: `detail-conda-forge-atlas`,
`staleness-report`, `feedstock-health`, `whodepends`, `behind-upstream`, `cve-watcher`, `version-downloads`,
`release-cadence`, `find-alternative`, `adoption-stage`, `scan-project`. Every read-side command is offline-safe. See
`.agents/skills/conda-forge-expert/SKILL.md` § "Atlas Intelligence Layer" for the persona-mapped guide.

**Enterprise routing** (JFrog Artifactory, internal mirrors) is resolved at run time by `_http.py`: environment
variables, then the merged pixi configuration, never committed configuration
(`docs/explanation/enterprise-deployment.md`).

**The skill's own documentation**, loaded when it activates:

- `.agents/skills/conda-forge-expert/SKILL.md` — operating principles, the lifecycle loop, the build-failure protocol.
- `.agents/skills/conda-forge-expert/reference/` — one file per topic: the recipe formats, `python_min`, pinning,
  selectors, the MCP tools, the atlas phases (`atlas-phases-overview.md`, `atlas-phase-engineering.md`) and what
  `scan_project` accepts (`dependency-input-formats.md`).
- `.agents/skills/conda-forge-expert/guides/` — the workflow and troubleshooting guides.
- `.agents/skills/conda-forge-expert/quickref/` — `commands-cheatsheet.md` and `bot-commands.md`.
