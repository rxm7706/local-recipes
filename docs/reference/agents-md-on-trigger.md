---
sources:
  - AGENTS.md
  - .github/workflows/detectors.yml
verified: 2027-01-01
---

# AGENTS.md, read on trigger

The root `AGENTS.md` keeps one line a rule; the text below left it verbatim (scribe Story 43.1, rulings D6, D48
and D52). Open the section the index names when its trigger fires. Since the move to BMAD v7 (scribe Story 44.6)
each section states the v7 form of the root's rule, and what the move made moot is kept on the notes page,
`docs/reference/agent-instruction-notes.md` § *Moved from AGENTS.md*.

## Index

| When | Read |
|---|---|
| Applying a Dream-first rule: its rulings, the `recipes/` carve-out, project addressing | § Dream-first workflow |
| Orienting in A and B: the stations, the cutover and where its state lives | § Orientation |
| Applying a § Policy line: its full wording, carve-outs and reasons | § Policy detail |
| Looking for a skill, a reference page, the cutover state, the BMAD estate or the agent brief template | § Where things are |
| Running lint-types, a push or preflight scope, an env, or the estate catalog check | § Running and verifying |
| Trusting a green drift verdict from a GitHub probe | § Known pitfalls, Unauthenticated GitHub probes fail open |
| Stamping the spec-surface baseline | § Known pitfalls, `--write-baseline` reads the working tree |
| Proving that a story landed | § Known pitfalls, Squash subjects break merge detection |
| Editing a recipe's `build.bat` | § Known pitfalls, `.cmd` shims in `build.bat` need `call` |
| Removing or reinstalling the SKF module | § Known pitfalls, Never run `bmad-module-skill-forge uninstall` |
| Pinning a value in `_bmad/custom/config.toml` | § Known pitfalls, A config pin sits at the installer's own key path |
| Meeting a BMAD v7 name or command, or installing, updating or upgrading BMAD | § Known pitfalls, BMAD v7 is installed; an upgrade goes through steward |
| Checking a claim about rattler-build, pixi, conda-smithy or conda-forge policy, or moving one of their pins | § Known pitfalls, conda-forge upstream facts have a dated snapshot and a card |
| Meeting the retired 6.x dev-skill name in a loop policy | § Known pitfalls, `DevPolicy.skill` is an adapter discriminator |
| Writing a status or a ticket from a worktree | § Known pitfalls, The planning store is per worktree |
| A scribe lane reds while another preflight runs | § Known pitfalls, One full `pr-preflight` at a time per machine |
| Applying a behavioural principle: its full text and rulings | § Behavioural guidelines |
| Capturing, recalling or promoting a team record; the entries every PR author hits | § Team memory |
| Checking how a harness loads `AGENTS.md`, or Claude Code's instruction mode | § How each harness loads this file |
| A command the session hook denies, or a harness's enforcement status | § Session guardrails |
| Opening a worktree or a PR | § Trunk, worktrees, PRs |
| Choosing a recall mode, kind or scope | § Scribe recall |
| Bringing another framework to the Dream or the Spec | § Portability contract |
| Deciding which tier an artifact belongs in | § The tiers |
| Preparing a PR: each checklist item in full | § Pre-PR Pre-flight Checklist |
| Writing a date, a version or a git tag | § Dates, tags and versions |
| After a CFE retro or a `surface-changed` drift report | § Keeping the BMAD planning docs accurate |

## Dream-first workflow

1. **No work without a Dream + Spec — a small fix included; item 5 names the one carve-out.**
   Before implementing a feature, migration, packaging effort, fix or refactor, a **Dream** (the
   raw, pre-technical aspiration) must exist as a dated entry on the owning station's Dream,
   `docs/dreams/pyforge-<station>.md` (a standalone `docs/dreams/<slug>.md` needs a
   `fold-exemption:`, § Pre-PR checklist item 6), and **the Spec** must carry it: the station's
   initiative ticket, `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/initiative-pyforge-<station>.md`,
   whose requirement lines (`<PREFIX>-CAP-<n>: <intent>. Success: <success>`) are the unit of contract
   everything downstream binds to (operator rulings 2026-12-06 (a) and (e), `docs/dreams/pyforge-steward.md`).
   A ticket's requirement and invariant lines change only through `bmad-agent-po`, which records the
   decision in the ticket's `.memlog.md` first (ruling (n)). The four governance Specs are the guild's
   initiative, `initiative-pyforge-guild` (ruling (ai)). A station's PRD, architecture and research sit
   beside its initiative ticket; they decompose the Spec and never stand in for it (Charter § The
   Lexicon §2).
2. **Keep status current, whoever does the work** (Claude, Cursor, Gemini, Devin, Copilot, a human,
   any framework). A Story's only status is the frontmatter `status` of one file beside its epic's
   `tickets.toml`: its plan, `story-<slug>-plan.md`, where it has one, else its result file,
   `story-<slug>-result.md`. It runs `draft → ready-for-dev → in-progress →
   in-review → built → done`, where `built` is a build's last status and marshal marks `done`
   (ruling (b)); marshal's one status table is
   `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py`, and
   `_bmad/method/scripts/tickets.py status` reads the tree. A capability's marker (`(ready <date>)`,
   then `(shipped <date>)` once met) is the `marker` field of its row in
   `docs/foundry/capability-id-map.yaml`. `scripts/bmad_v7_fold.py --ship <id>` moves it once its covering
   Stories are done, and `steward cutover plan --check` fails on one left behind (the chain standard,
   `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md` § 4);
   a status moves as § *Behavioural guidelines* item 6 says.
3. **Autonomy, and the measured front door.** Marshal can drive a ready Story's build unattended
   through `bmad-agent-dev`. The default way to run a story is `marshal factory dispatch`: it
   journals the run and benchmarks it against the shared substrate/compression layers.
   `marshal factory loop`, the multi-story path through `bmad-loop`, is parked and refuses with
   `MRS-LOOP-019` (MARSHL-CAP-309).
   Invoking `bmad-agent-dev` bare is a sanctioned but unmeasured path — it forgoes those layers,
   the journal entry, and the per-harness savings benchmark that reads it.
4. **Gap-closure is not exempt, nor is realization work.** Closing a realization gap, realizing a
   capability, or fixing an effort whose stories already exist still starts with a **Dream seed**
   (a dated entry on the owning station's Dream that names every chain it binds), then the
   station's initiative ticket and that ticket's memlog (ruling (as)), its requirement line written
   through `bmad-agent-po` — never with "draft the plans and dispatch". Operator ruling
   2026-09-12, minted on the UNIFY-CAP-17 run-state gap; that seed,
   `archive/docs/dreams/run-state-one-publisher.md`,
   is the archived pre-fold form (a standalone `status: dreamt` file, which now needs a
   `fold-exemption:`).
5. **Spec → Story before code.** A `ready` requirement line is a contract, not a work order.
   Decompose it into a numbered Story (or Stories): an `[[entry]]` of the station's ticket tree,
   `tickets/epic-<slug>/tickets/tickets.toml` under its initiative, written through
   `bmad-agent-po` — **before** touching any file outside `docs/dreams/` or the initiative's
   ticket and memlog. A mechanically
   well-understood, single-CAP fix is not an exemption: skipping the Story skips the one place
   the dev/review loop and retro triggers this repo relies on actually fire. The one carve-out
   (operator ruling 2026-11-01): a standalone `recipes/` add or version bump, and its CFE retro,
   end at a green local build with no Dream entry or Story; a change to a CFE script, test or MCP
   tool takes the full chain (ruling 2026-09-29).
6. **Address BMAD projects deliberately.** Before a BMAD skill that writes artifacts, know which
   station it targets (ask). Never switch the active project of a checkout: set
   `BMAD_ACTIVE_PROJECT=pyforge-<station>` (the long form; `pyforge.core.planning_store.active_station`
   reads it, marshal Story 139.1) and write the station's initiative by its physical path,
   `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/` (§ Policy). The guild's
   initiative is no project to address: no station's automation runs as it. Tier 3 keeps its path,
   `_bmad-output/projects/pyforge-<station>/implementation-artifacts/` (ruling (ae)). After a BMAD
   write, check the file landed in the intended initiative; a wrong target is silent, never an error.
   Config layers: `_bmad-output/PROJECTS.md`; the v6 marker-and-symlink mechanism, ruled out by
   operator ruling 2026-12-07 (ao): `docs/reference/agent-instruction-notes.md` § *Multi-Project Pattern*.

## Orientation

This is A (`rxm7706/local-recipes`), the PyForge control plane and BMAD Agentic-SDLC host: Dreams in `docs/dreams/`; the planning store, `_bmad-output/program-pyforge/` (one initiative a station and the guild's, each initiative's ticket its Spec, its epics and Stories a ticket tree, its spines and research beside it); a Django + Wagtail host at `src/platform/` and eight `pyforge-<station>` packages with their `django-<station>` portals under `src/shared/packages/`, on Python 3.14 via pixi (`pixi.toml` is the task and dependency registry). The conda-forge recipe factory (`recipes/`, driven by the `conda-forge-expert` skill) is one cell of A, not the product. B (`rxm7706/python-foundry`, private) is the lasting root, its engines rebuilt from the seed: Dream plus memlog, archived memlogs (`archive/**/.memlog.md`) included with no backfill; a Frame is a pointer to that seed, not part of it. A stays the control plane and the oracle, and the root of record until `pyforge.cutover_root` flips to `foundry`; A is never archived. That cutover is under contract (`spec-python-foundry-cutover`, Epic 44; its live state is herald's dossier § A→B and the steward ledger, never restated here) — the estate has not moved.

## Policy detail

- Write each chain artifact on the root that holds the writer lock: A writes every Dream, Frame, Spec and capability-ledger row until `pyforge.cutover_root` flips to `foundry`, and the flip hands the lock to B. B keeps its own repository, epoch, CI and kernel package commits, reads A at a pinned SHA, and writes none of those artifacts; a Frame is a pointer to the seed, never a second seed. A invents the factory, CFE and recipes until a foundry CFE exists.
- A capability crosses to B only by its mode — `rebuild` (B re-derives it; A is its oracle until it is `verified-in-foundry`), `retire` (never appears on B), `A-only` (with an expiry story or date) or `B-only` (named on a Spec before `done`); never `move`, never a package fold or copy of A into B. Each capability's mode is its row in the mode table, `docs/foundry/capability-ledger.yaml`, which A writes like the rest of the chain; the mode rules are `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-capability-ledger/modes.md`.
- Never mix `meta.yaml` and `recipe.yaml` recipes in one build run; the tooling rejects it.
- Never code from a bare prompt: a Dream in `docs/dreams/` and the station's initiative ticket under `_bmad-output/program-pyforge/tickets/` come first.
- Never hand-edit a container ticket's requirement or invariant lines: they change only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first (operator ruling 2026-12-06 (n), "Through bmad-agent-po"). Each v6 `SPEC.md` is archived byte for byte under its initiative's `archive-v6/specs/` and is never edited.
- Never write `done` on a plan by hand: a build ends at `built` and marshal marks `done` (operator ruling 2026-12-06 (b)); a ticket's mark goes through the ticket tree's own script, `_bmad/method/scripts/tickets.py` (`pyforge.core.ticket_tree.mark`). The v6 sprint ledger and its sync are retired with the move.
- Never track anything under `implementation-artifacts/`; it is Tier 3 and gitignored.
- Never switch the active BMAD project of a checkout; set `BMAD_ACTIVE_PROJECT=pyforge-<station>` (the long form) and write the station's initiative, `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`, by its physical path (§ Dream-first workflow item 6).
- Never run a bare `spec_surface_check.py --write-baseline`; stamp scoped with `--spec <project>/<spec>` after `git add`, from a clean tree.
- `src/platform/` never imports `pyforge.*`; reach station code through `pyforge.core.station_port`. One dated carve-out, which only shrinks: `src/platform/ingest/github_projects/` (DW-steward-74-1), allowlisted file by file in steward's `tests/meta/test_object_store_seam_boundaries.py`. No `services/` or `:800x` process tree.
- Any PR touching a path outside `recipes/` gets the `maintenance` label. A `pixi.toml` change regenerates `environment.yaml` in the same PR through `pixi run -e pyforge-steward pyforge steward estate reconcile` (or the exporter it wraps); that check ignores the label.
- Never raise a `postgresql`/`libpq` pin to 18 or lift a psycopg/psycopg2/pgvector cap to clear a solve; the estate holds PostgreSQL 17 (CUTOVR-CAP-12).
- Merge with `gh pr merge --merge`, never `--rebase` (squash is disabled in the repository settings; a rebase merge leaves no merge subject for landing evidence either), and never `--admin` (it bypasses the checks `docs/governance/rulesets/required-checks.json` requires on `main`; ruling D20). Create with `gh pr create --repo rxm7706/local-recipes`.
- Commit messages carry no `Co-Authored-By` line and no AI attribution; the `commit-msg` hook in `.pre-commit-config.yaml` refuses them (`steward setup` installs it; `precommit-config-check` reds the file going missing).
- Never open a feedstock, staged-recipes or upstream PR without an explicit ask; a green local build ends the task.
- Nothing about this repo goes to an outside service, and no other AI harness or model session starts, without the operator's explicit ask (operator ruling 2026-12-19 (er), 'Team rule + hook (Recommended)'; steward Story 168.3). Every brief that starts a session or a subagent carries it through the checked-in template `docs/reference/agent-brief-template.md`; a session-hook denial of the known outside-model tools is the operator's to land (steward Story 168.4).
- Never flip a ledger `blocked` key, and never dispatch outward work (a new repo, an upstream PR, disabling CI) without operator confirmation.
<!-- governance-currency:ignore-start (src/packages/ belongs to the foundry target tree, which is not built on A) -->
- New paths must fit the foundry target tree (`src/packages/`, `factory/`, `skills/{stations,personas,domain}/`, `docs/foundry/`); never mint a lasting `src/shared/packages/` package (a new package directory; files in an existing station package are not new paths). One dated exception (operator ruling 2026-09-28; `docs/dreams/pyforge-mason.md` § Realization log, the 2026-09-27 entry *Mason has its own skills*): `.agents/skills/pyforge-mason/`, Mason's SKF-compiled station skill, is `A-only` until `pyforge.cutover_root` flips to `foundry`; B rebuilds Mason's skills under `skills/stations/`.
<!-- governance-currency:ignore-end -->

## Where things are

- Recipe lifecycle: `.agents/skills/conda-forge-expert/SKILL.md`. Invoke the skill before any conda work, including any edit under `.agents/skills/conda-forge-expert/`, `.agents/scripts/conda-forge-expert/` or `.claude/data/conda-forge-expert/`; where a story conflicts with the skill, the skill wins and the story records the deviation. Every conda-forge effort closes with a retro that edits that skill and its `CHANGELOG.md` with a semver bump — not deferrable; the effort is not done until it lands, and a retro with no findings still writes its CHANGELOG entry.
- Station code: read `.agents/skills/pyforge-<station>/active/pyforge-<station>/SKILL.md` before touching `src/shared/packages/pyforge-<station>/`; use the CLI grammar, never `pyforge.<station>` internals.
- **Workspace-package conventions** (`src/shared/packages/pyforge-*/`): tests live in the package's own `tests/{unit,meta,conformance,integration}/` — never under `_bmad-output/projects/<slug>/tests/`, which holds only planning-scaffold mocks/fixtures. Where a package projects an exit-code verdict, that projection has a single-owner module (`verdict.py`) and, where the report contract is externally consumed, a shipped, frozen JSON Schema under `src/pyforge/<name>/data/report-schema.json` (`$id: urn:local-recipes:pyforge-<name>:report-schema`, additive changes only) — re-verified 2026-09-20: `pyforge-doctor`/`pyforge-warden` ship both; `pyforge-core`/`pyforge-marshal` ship `verdict.py` with no schema yet; the rest have neither. Not yet a universal requirement — the shape to follow where a package needs it.
- Cutover state — A/B roles, modes and the four campaign verbs (Launch the Foundry, Adopt Frames, Build the Intelligence Hub, Wire every BMAD-suite component), each marked done or not done: herald's dossier, `docs-site/src/content/dossier/dossier.yml` § A→B. The contract is the cutover Spec, folded into steward's initiative (its capabilities read `CUTOVR-CAP-<n>`); the capability ledger is `docs/foundry/capability-ledger.yaml`.
- Architecture invariants and naming (station token, `python-<role>-<class>`, id prefixes, ledger keys): `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/ARCHITECTURE-SPINE.md` in steward's initiative; cite `canopy AD-n`, `pap:AD-n` for the host, and `fnd:AD-n` for the cutover ADs (folded into the steward spine 2026-09-08; the prefix remains the citation form).
- Library availability and pins: `docs/reference/library-llms-full.md` before importing or proposing a dependency.
- General documentation map: `docs/MAP.md` — Diátaxis-adapted index (`docs/tutorials/`, `docs/how-to/`, `docs/reference/`, `docs/explanation/`).
- Governance: `docs/governance/`; the chain standard every station conforms to (ids, arrows, statuses, the fold checklist; § 12: a requirement cites defined CAPs only): `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`, in the guild's initiative; each Spec's capability prefix (`<PREFIX>-CAP-<n>`): `docs/foundry/capability-id-map.yaml`; fleet terms (CAP, FR, AD, CFE, Frame, the `canopy:`/`pap:`/`fnd:` prefixes) are defined once in its § 0; Dream status vocabulary: `docs/dreams/README.md`; dates versus versions: § Dates below.
- The incident behind a rule in this file, and the reference material `CLAUDE.md` used to carry: `docs/reference/agent-instruction-notes.md` (§ *Read on trigger* below names when).
- pyforge-atlas subtree-exclusive rules (Kedro/Dagster/DuckDB internals — testing contract, AD-1 import boundaries, exit-code convention, code-grounded patterns): `src/shared/packages/pyforge-atlas/AGENTS.md`.
- bmad-suite member wiring (which member is adopted, its wielding station, its provisioning path): `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/adoption-register.md` § 2 is the one durable home (AD-2) — routing detail lives in each wielding station's own `bmad-agent-<station>` persona skill, never restated here.
- The BMAD estate — installed core and modules, every skill by family, the suite roster with wielder and provisioning path, `bmad-*` pins, the marshal↔bmad-loop harness range, the release cadence: `docs/reference/bmad-estate-llms-full.md`, generated by `scribe catalog bmad-estate --write` and kept current by `bmad-estate-check`; never restate a version or a verdict from it here.
- Briefing, starting or coordinating a session or subagent: `docs/reference/agent-brief-template.md`, the one checked-in template every brief follows (steward Story 168.3; the coordination rules it cites are the team-memory hub `orchestration`; run `scribe hub orchestration` for the listing. The hub file `.agents/memory/hubs/orchestration.md` keeps the title and `Read when:`).

## Running and verifying

- CI's Detectors sweep is the merge enforcement (steward Story 241.3): a finding or a detector that could not run fails the Detectors job (`.github/workflows/detectors.yml`). Behind `pyforge.steward.gate.detectors_sweep`, off records the skipped sweep and the job passes. Dedicated blocking steps still re-run the sources earlier rulings named (`docs/how-to/run-and-understand-detectors.md` lists them). A green full `pr-preflight` and its `pyforge/preflight-full` receipt are optional local evidence. The pre-push hook honors `PYFORGE_PREFLIGHT=off|touched|full`, `touched` by default (steward Story 241.4). `main` has been green since PR #1072 (2026-09-06), so a red run is yours.
- Planning edits keep the ticket tree whole: `uv run _bmad/method/scripts/tickets.py status`, run from the initiative's folder (offline, `UV_OFFLINE=1`), exits 0 and names no problem, and `dream-chain-check`, `dreams-hygiene-check` and `deferred-work-check` stay green. A Story lands with its entry and its plan, or its result file, in the same commit.
- To open a landing worktree, prefer `pyforge steward workspace start` / `status` / `clean` over hand-run `git worktree add` (see `spec-scratch-worktree-lifecycle`).
- Lint and types: `pixi run -e pyforge-guild lint-types` (ruff and `ruff format --check` over the ten `pyforge-*` packages and the nine `django-*` portal packages — each from its own `[tool.ruff]` — over the repository's own scripts in `_bmad/scripts/`, the ones `docs/governance/bmad-estate-scripts.toml` lists, and over `src/platform` from inside it, read with its own `[tool.ruff]` as Platform CI runs it; the `NOT_YET_CLEAN` list in `scripts/lint_types.py` is empty today and stays empty — plus mypy over the ten `pyforge-*` packages from each package's `[tool.mypy]` on py314, mypy strict for `pyforge-core`; `target-version-check` reds a target or `requires-python` floor drifting from the interpreter across the ten `pyforge-*` packages, nine django-* portal packages, and `src/platform`) — the same task `.github/workflows/lint-types.yml` and `pr-preflight`'s first leg run. The 2026-09-20 mypy baseline is disabled per module, per error code (`[[tool.mypy.overrides]]`), never `ignore_errors`; tighten the entry when you touch its module. `src/platform`'s mypy, system checks and suite stay with its own `platform-ci` lane, whose registered local twin `platform-ci-local-test` is a `pr-preflight` lane: a full run runs it whenever Platform CI's own rules would run its `checks` and `test` jobs (a `src/platform`, `pixi.toml`, steward, core or django-* diff); a touched run keeps it, and the `lint-types` legs, only when the diff touches `src/platform` (the jobs' working directory) and leaves a steward, core or django-* diff's twin to CI. (ruff and mypy read `py314` / `3.14` from its `pyproject.toml`.)
- BMAD skill renders need `PYTHONPATH="$PWD/_bmad/scripts:$PYTHONPATH"` in this shell.
- Pushes run `pr-preflight` through the `pre-push` hook (`.pre-commit-config.yaml`); `pyforge-station-tests` + `detectors-ci` alone miss the touched-module coverage floors (PR #1551 went red that way on 2026-09-20). `PYFORGE_PREFLIGHT=off` is the journaled opt-out, and `PYFORGE_PREFLIGHT_SKIP=1` stays as its alias; both write `.steward/preflight-skips.log` and come first. `dispatch/*` branches are supervisor-gated and skip it, journaled. The hook exports `PYFORGE_PREFLIGHT_SCOPE=touched` when the pusher sets no `PYFORGE_PREFLIGHT`, so a push runs the lanes the diff touches. `PYFORGE_PREFLIGHT=full` runs every lane CI selects for the diff. `PYFORGE_PREFLIGHT_SCOPE=touched` (`full` is every lane CI selects for the diff; unset follows the flag `pyforge.steward.preflight_ci_arbitrates`, on in dev) runs only the lanes the diff touches and five planning detectors, and journals the rest as deferred: CI arbitrates them. `pyforge steward preflight verify-deferred [--since YYYY-MM-DD]` lists what was deferred or skipped and runs the full preflight on HEAD. A full run that exits 0 on a clean tree still posts the commit status `pyforge/preflight-full` on HEAD as optional evidence (steward Story 241.3); the Detectors job no longer waits for it. `pyforge steward preflight receipt post --sha <sha>` posts a recorded receipt a push outran.
- `pyforge-guild` is the session default: station code, the tasks it shells to, and docs name `-e pyforge-guild`, never `-e local-recipes` (the operator's personal lab, which runs no task) — steward's `test_no_station_assumes_local_recipes.py` reds a station `src/` that does. It carries core and all eight stations, atlas as its front alone without the `kedro` extra (atlas Story 33.3): atlas's verbs run in `-e pyforge-atlas` (`pyforge atlas …` from the guild runs them there when that environment is installed), and each station's suite runs in its own `-e pyforge-<station>`. On a laptop install `pyforge-foundry-full`, the SBOM and default laptop install (CUTOVR-CAP-12): every station feature plus `build`/`grayskull`, on linux-64, osx-arm64 and win-64; add `pyforge-foundry-full-stack` for the platform's local stack (PostgreSQL 17, redis-server, object storage; linux-64). Its conda-recipe-manager resolves only to 0.5.0 and it has no feedrattler: run current crm/feedrattler with `-e grayskull`.
- Recipe-factory work is the one exception to the line above and runs in `-e cfe` (steward Epic 159; `-e local-recipes` until 2026-12-03); `-e pyforge-scribe` is only for `scribe graph compile` with its graphify / cocoindex / postgres extras. `pixi run -e pyforge-guild llms-full-check` exits non-zero when the library catalog drifts from `pixi.toml`.
- `bmad-estate-check` (repo scope, in `detectors-ci`) reds when `docs/reference/bmad-estate-llms-full.md` no longer matches its sources — reconcile with `pixi run -e pyforge-guild scribe catalog bmad-estate --write`, never by hand; `bmad-method-version-drift-check` (installed core vs the `pixi.toml` floor and upstream, warn-only) runs alone by name; TEA's test review (advisory, never a gate) is the lens `tea-test-review` of `bmad-review`, in `_bmad/custom/bmad-review.toml`.
- Estate pin refresh (policy, six verbs, landing a batch): `docs/how-to/refresh-the-estate.md`; cadence gate: `pixi run -e pyforge-steward pyforge steward estate plan --due`.
- CI pause registry and switches: `docs/how-to/pause-ci.md`; live inventory: `pixi run -e pyforge-steward pyforge steward ci status`.

## Known pitfalls

### Unauthenticated GitHub probes fail open

- Unauthenticated GitHub probes fail open (`ok` at a 0/60 rate limit); check `gh api rate_limit` before trusting a green drift verdict.

### `--write-baseline` reads the working tree

- `--write-baseline` reads the working tree; a dirty checkout bakes uncommitted content into the baseline.

### Squash subjects break merge detection

- Squash subjects break merge detection; `git merge-base --is-ancestor` is the proof a story landed.

### `.cmd` shims in `build.bat` need `call`

- `.cmd` shims in `build.bat` need `call`, or the parent script exits.

### Never run `bmad-module-skill-forge uninstall`

- Never run `bmad-module-skill-forge uninstall`: its manifest lists every file under the skills folder, so it removes every skill dir, not only the skf ones (found 2026-09-06 on the 6.x layout; since the move to BMAD v7 every skill is a real folder under `.agents/skills/` (operator ruling 2026-12-07 (bd)), so don't restate a count here — `find .agents/skills -maxdepth 1 -mindepth 1 -type d | wc -l` gets the live one).

### A config pin sits at the installer's own key path

- A config pin in `_bmad/custom/config.toml` must sit at the installer's own key path (`[core] communication_language`, `[modules.bmm] user_skill_level`); the same key at a second path makes `render_skill.py` HALT with "ambiguous config value" and every rendering skill stops (caught 2026-09-06 after the 6.12 apply).

### BMAD v7 is installed; an upgrade goes through steward

- BMAD v7 is installed here: what and by which route is the snapshot's addendum of 2026-12-16, `.claude/docs/bmad-v7-knowledge-base.md` section 15 (its refs are that day's, v7.2.1), and the versions and refs today are the estate catalog's, `docs/reference/bmad-estate-llms-full.md`. An install, an update or a module change goes only through steward: the setup step from the tracked answers (`pixi run -e pyforge-guild bmad-setup`) and the Skills CLI the locked `bmad-method` package carries, never an unpinned `npx bmad-method`, a bare `bmad setup` or `bmad migrate` in a worktree or a loop home. The v6 store is archived, not live: each initiative's `archive-v6/` holds its v6 `epics.md` and Specs. What v7 is and how it is used: the harness-neutral card `docs/reference/bmad-v7-agent-card.md`, the snapshot's section 17 (the addendum of 2026-12-23 for v7.3.0, which replaces five rows of section 12.2), then section 12 and section 16's addendum of 2026-12-22, with section 12.4's map from the v6 names.

### conda-forge upstream facts have a dated snapshot and a card

- What rattler-build, pixi, conda-smithy and the conda-forge docs say was read against the conda-forge-expert skill on 2026-12-23. The skill comes first for any recipe work, `.agents/skills/conda-forge-expert/SKILL.md`; then the harness-neutral card `docs/reference/cfe-upstream-agent-card.md`, which names where each version is read and the upstream facts that are easy to get wrong; then the snapshot `.claude/docs/cfe-upstream-knowledge-base.md`, whose sections 2 to 5 hold the facts and section 6 the 145 findings with their status. A pin that moves past the snapshot's `verified-against:` record turns `.agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py` red: read what changed upstream and correct the snapshot and the card before moving the record.

### `DevPolicy.skill` is an adapter discriminator

- `bmad_loop`'s `DevPolicy.skill` (the `[dev] skill` value in the harness template and every loop-home `policy.toml`) is a permanent adapter discriminator, not the invoked skill name — never rename it or build a guard against its presence; `bmad_loop.policy` already refuses a bad value at render time (caught 2026-09-06: CAP-9's now-removed refuse-check assumed the opposite).

### The planning store is per worktree

- Only `implementation-artifacts/` is the backlinked Tier-3 store shared across a station's worktrees. The planning store, `_bmad-output/program-pyforge/` — every ticket, `tickets.toml`, plan and memlog — is an ordinary per-worktree tracked tree; never point a status write or a ticket edit at another worktree's copy or the primary checkout. Caught twice independently on the v6 store (2026-09-06/07, parallel build dispatches): an agent told its own implementation subagent the ledger was backlinked, and the subagent wrote the status flip into the shared primary checkout instead of its own worktree.

### One full `pr-preflight` at a time per machine

- Run one full `pr-preflight` at a time per machine: every session's scribe live-tree lane (`pyforge-scribe-live-test`, and the coverage gates' scribe leg; `pyforge-scribe-test`, the package half, needs no PostgreSQL) talks to the one shared Postgres cluster on `127.0.0.1:5433`, so two preflights running together fail each other's scribe lane on the other run's rows and schema (`column "stale" does not exist`, PR #2319, 2026-10-25). When a scribe lane reds under a parallel run, re-run it alone (`pixi run -e pyforge-scribe pyforge-scribe-live-test`, after `pixi run -e pyforge-scribe-pg scribe-pg-up`) before reading it as a real failure.

## Behavioural guidelines

1. **Think before coding** — state assumptions; for an ambiguous ask, present the interpretations,
   never pick one silently.
2. **Simplicity first** — the minimum change that solves the problem; nothing speculative.
3. **Surgical changes, healed tissue** — touch only what the task requires and match the
   surrounding style; but a broken window in what you touch (a lint or type error, a stale doc
   line, an obvious bug) is fixed now. "Pre-existing" says why a finding is not yours, never why it
   stays; defer only for a Dream-sized effort or a named blocker
   (`.agents/memory/feedback/pre-existing-findings-fix-now-is-the-default.md`). Whether the fix
   needs a Story of its own turns on whether one already carries it: inside the surface of the
   Story you are carrying, it rides that Story's PR with a line on each governing initiative's memlog
   (§ Pre-PR checklist item 5); a fix no Story carries mints its own Story first (operator ruling
   2026-09-29, `.agents/memory/project/2026-09-29-operator-ruling-a-test-only-cfe-fix-that-was-alre.md`),
   and so does any fix to repo tooling (a detector, a check script), under the initiative that owns it.
4. **Goal-driven execution** — turn the task into verifiable goals and loop until they are verified
   locally; GitHub Actions is the arbiter, not the debugger. A new test fails with its fix reverted,
   shown red first; a row closes only on file:line evidence read in this session, and your own
   earlier claim is not evidence.
5. **Dream to code, always** — every effort enters as a Dream seed, a dated entry on its station's
   `docs/dreams/pyforge-<station>.md` (§ Pre-PR checklist item 6), the station's initiative ticket
   carries it as a requirement line written through `bmad-agent-po`, and a numbered Story, an entry
   of the ticket tree, precedes code (§ *Dream-first workflow* below). Gap-closure and small fixes are
   not exempt; a standalone `recipes/` change is the one carve-out (§ *Dream-first workflow* item 5).
6. **State over action** — when a harness drives (`marshal factory dispatch`, `bmad-loop`,
   `bmad-agent-dev`, or `marshal factory loop`, which is parked), report progress by moving the Story's
   frontmatter `status`, in its plan where it has one, else in its result file, through
   `draft → ready-for-dev → in-progress → in-review → built`, where a build stops, and marshal marks
   `done` (operator ruling 2026-12-06 (b)); or `blocked`, with its blocking condition; not by narrating
   in chat. That is the ladder of marshal's one status table,
   `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py`.
7. **Harness-owned ledgers are read-only** — inside a harness run, never write what it writes (the
   run's own state under Tier 3, and a plan's `done`); change the Story's plan where it has one, else
   its result file, and let the harness reconcile. Outside a run, a ticket's mark goes through the
   ticket tree's own script (§ Policy detail).
8. **Implementation and review stay separate** — implementation and adversarial review never run as
   one persona in one session: the reviewer reads the diff against the Spec, not the implementer's
   summary, and a failed review sends the story back with its failures recorded in its plan or result file.

## Team memory

`.agents/memory/` is the checked-in **team** memory (owner: scribe; schema and promotion workflow in
`.agents/memory/README.md`). It is not any one operator's Claude Code auto-memory
(`~/.claude/projects/<encoded-path>/memory/`), which lives outside the repo and is invisible to every
other tool and person.

**The session-close ritual, in every harness, is `scribe capture` and `marshal context advisory`
— stated once, here.** Capture
hygiene: no secrets, decision-grade facts only. See "Add to it" below for the command.

- **At session start** read `.agents/memory/MEMORY.md` — one line per hub, each saying when to read
  it; run `scribe hub <name>` when its trigger fires (the listing is derived from the records, one line
  per rule, ruling or reference), or run `scribe recall "…" --mode memory`. Every harness but Codex is given the index by its own
  always-on surface (an `@` import line in `CLAUDE.md` or `GEMINI.md`, a generated Cursor rule that Devin also reads, a
  generated block of `.github/copilot-instructions.md`; `scripts/harness_projection.py` renders and checks them, and
  `docs/how-to/configure-your-coding-agent.md` § *The team-memory index in every harness* lists each); Codex reads the file.
- **Add to it** with `pixi run -e pyforge-guild scribe capture --type <feedback|project|reference>
  --text "…" --description "<the rule, ≤120 chars>" [--hub <topic>] [--enforcement "<detector|hook|prose> — <enforcer>"]` at the moment a decision is made (`--description` is optional to the CLI but always pass it: without it the hub line is the start of the text) — one reusable rule per record, never
  a landing receipt or a "traps met" episode (git, the ticket tree and the plan hold those) — or promote a personal auto-memory entry with
  `scribe capture --promote` (proposal, then confirmation). Never cite a home-directory file from a
  repo document — cite the promoted `.agents/memory/<type>/<slug>.md`.
- **Before a session ends,** anything only the operator can close (a credential-bound proof, a
  purge, a retire, a decision) is written with `scribe capture --type project` and, where a
  station owns it, as a `deferred-work-ledger.md` row — never left in chat or in one agent's
  auto-memory.
- **Entries every PR author hits:**
  `.agents/memory/feedback/a-pr-from-a-parallel-agent-that-adds-a-station-capability-mu.md`
  (a capability PR carries the whole chain),
  `.agents/memory/feedback/spec-surface-check-py-s-write-baseline-reads-git-ls-files-so.md`
  (`git add` before a scoped stamp),
  `.agents/memory/feedback/before-pushing-a-non-recipe-branch-replicate-every-ci-lane-t.md`
  (replicate every triggered lane locally; exit codes, never pipes),
  `.agents/memory/feedback/coverage-gates-run-per-station-in-that-station-s-own-pixi-en.md`
  (coverage floors per station, in that station's env),
  `.agents/memory/feedback/pre-existing-findings-fix-now-is-the-default.md`.

## How each harness loads this file

`AGENTS.md` is the one place the cross-tool contract is written; per-tool files carry only
tool-specific addenda, and `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`
reds a missing pointer or a duplicated section (SCRIBE-CAP-27; research:
`_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/multi-harness-instruction-surface-2026-09-19.md`).
Agentic frameworks (BMAD, Agno, CrewAI, LangGraph) start from the Dream in `docs/dreams/`.

The invariants card, `.agents/rules/invariants-card.md` (at most 2,048 bytes; each clause a rule this file
states), is re-read after compaction: Claude Code prints it from a `SessionStart` hook matched on `compact`
(documented); Cursor (the generated `.cursor/rules/invariants-card.mdc`) and Antigravity load it as an
always-on rule, unverified after compaction.

| Harness | How it reaches `AGENTS.md` |
|---|---|
| Claude Code | `CLAUDE.md` imports it (`@AGENTS.md`) — the floor on every runtime. **≥ 2.1.277** (2026-09-18) also ships a built-in `agents-md` mod; its default mode `claude-md-or-agents-md` *stays out of any project that has a `CLAUDE.md`*, so this repo pins `instructionFiles: claude-md-and-agents-md` (operator user settings; marshal's dispatch launch passes it via `--settings`, Story 46.11) — then every `AGENTS.md` loads beside `CLAUDE.md`, deduped by path (the import never double-loads), and a nested `AGENTS.md` (e.g. `src/shared/packages/pyforge-atlas/AGENTS.md`) attaches on `Read`. Below 2.1.277 and on Bedrock / Vertex / Foundry only the import applies. Currency: `python scripts/claude_instruction_mode_check.py` (runtime, advisory). |
| Gemini CLI / Antigravity | `.gemini/settings.json` → `context.fileName: ["AGENTS.md", "GEMINI.md"]`; `GEMINI.md` is the Gemini-only addendum |
| Cursor | native (root and nested `AGENTS.md`); `.cursor/rules/*.mdc` add glob-scoped rules only |
| GitHub Copilot cloud agent / CLI | native (root + nested; nearest wins); `.github/copilot-instructions.md` is the Copilot-only addendum; `.github/workflows/copilot-setup-steps.yml` installs the Guild env |
| VS Code Copilot chat | `.vscode/settings.json` → `chat.useAgentsMdFile: true` |
| Devin | native (Knowledge also ingests `CLAUDE.md` and `.mdc` rules — which is why they must not duplicate this file) |
| Codex, Jules, Zed, Warp, Aider, goose, Windsurf, Amp, Factory | native (`AGENTS.md` open format; closest file wins) |

## Session guardrails

Nineteen of this file's own rules — an ad hoc `pip`/`conda`/`npx`
install, a live `pixi add`/`pixi update`, a `git commit` on `main`/the primary checkout or carrying
`Co-Authored-By`/AI attribution, `gh pr merge --squash`, `--admin` or a REST merge, a `gh pr create` missing `--repo
rxm7706/local-recipes`, `uv run` off the repo root, a bare `spec_surface_check.py
--write-baseline`, a direct write to the capability id map, to a file under an `archive-v6/` folder of the planning
store, to a container ticket's requirement or invariant lines with no decision appended first to the ticket's
`.memlog.md`, or to a tracked `implementation-artifacts/` path, an Edit or Write to a Dream, a Frame, the capability
ledger or the planning store in a checkout that is not the root of record `pyforge.cutover_root` names
(`chain-write-off-the-writer`), deleting every protected ref form and any loop home (under `~/.bmad-loops/`, or under `BMAD_LOOP_HOME_ROOT` when it is set), deleting a branch or tag whose tip would orphan commits, outward `git push` / foreign `git remote` in this checkout, outward `gh` writes on other repositories, a hand-posted `pyforge/preflight-full` commit status, a `git push` that skips the pre-push hook, a `git push` or API write that moves `main` without a pull request, outward package and feedstock submission (including mason `--yes`, CFE submit without `--dry-run`, feedrattler, conda-smithy register/token subcommands), and the conda_forge_server MCP submission tools when `dry_run` is not true — are additionally enforced by a repo-level `PreToolUse` hook,
`.agents/hooks/pre-shell.py`. It is registered on `Bash`, on `Edit`/`Write`/`NotebookEdit` and on every `mcp__` tool (it
allows an MCP tool no rule governs) in `.claude/settings.json` (Claude Code) and on
`beforeShellExecution` and on `preToolUse` for edits, deletes and MCP calls, both of which deny, in
`.cursor/hooks.json` (Cursor), and on `PreToolUse` for `run_command`, `write_file`, `edit_file` and `call_mcp_tool` in
`.agents/hooks.json` (Antigravity). **One script serves every harness that registers it.** The same hook also denies three
steward operator-consent actions, and these are rules too: never run `pyforge steward estate refresh
--transitive` (`pixi update` is operator-only; run `estate refresh` without it, in a worktree that
lands through a PR); never run `pyforge steward estate realize --yes` (agents run `--plan`); never run
`deploy nic up --yes` on any provider but local kind (agents run `pyforge steward deploy nic validate
--config <cfg>`, and kind's local up needs no `--yes`). Four more bind at the moment of the call (steward Story 168.4,
rulings (ek), (er) and (ev) to (ey) of 2026-12-19): an outside model's MCP tool or a shell launch of a harness's
command-line agent, with no ask path, its read-only forms (version, help, status, auth status, mcp list, models)
allowed (`outside-model-session`); in every session, an edit or shell write of the guard, of the roster's
`session_denials` rows or of a file that registers the guard, `.claude/settings.local.json` and
`.claude/hooks/session-start.sh` among them, in this repository or any worktree of it (`session-guard-write`); the
landing finalize after a merge on one line with anything but `&&` between them (`gh-pr-merge-finalize-unchained`); and,
on Claude Code only, a session start (`start_session`, `hand_off_to_session`, `move_to_cloud`, a scheduled task's
create or run) made inside a subagent or, read advisorily from the transcript's head, inside a session another session
launched, nested `Agent` calls allowed (`child-session-spawn`), since Cursor and Antigravity send no field that tells a
child session from its parent.

The closed list of what it denies, and the one-line reason it gives for each — naming the
sanctioned form — lives in `docs/governance/guild-roster.json`'s `session_denials` array, the ONE
declared source; adding to it is a governance act, never a bare code change to the hook alone. The
script asserts its matchers are exactly that list at every run (a drift between the two is a loud
failure, not a silent gap) and never denies anything not on the list, outside its failure posture,
which adds no id: it fails closed on a hook payload it does not recognise on a gated tool, and when
it cannot import what it needs, denying the call with a message naming the hook.

**Gemini CLI, GitHub Copilot CLI, and Devin have no verified deny surface for this hook.** For
them these nineteen rules, the three steward denials and the four above remain instruction-only, exactly as written elsewhere in this file — do not
assume they are enforced there.

**Cursor** registers the same script on `beforeShellExecution` and `preToolUse` (edits, deletes and
MCP calls), both of which deny, and runs the hooks it imports from `.claude/settings.json` through
the same script (steward Story 156.5); `gh api graphql` stays instruction-only on Cursor, as do
`curl`, scripts that call GitHub's API directly, git aliases, and harnesses with no hook.

**Antigravity** (`agy`) registers the same script as one hook, `pyforge-session-guardrails`, on `PreToolUse` in
`.agents/hooks.json`, for `run_command`, `write_file`, `edit_file` and `call_mcp_tool`, and the hook denies in
Antigravity's own shape; a call whose arguments it cannot read on one of those tools is denied, naming the hook
(steward Story 158.2, live-verified with agy 1.5.22). The matcher also names `agy`'s model-facing `sed_file`,
`notebook_edit`, `send_command_input` and `notebook_execution`: a call that reaches the hook under one of those names
is read (its `Path` or `CommandLine`) or denied, naming the hook, but their hook-facing names are unverified
(`DW-steward-158-2-review-2026-12-02-1`).

The hook matchers are a command-line denylist only — git config such as `fetch.pruneTags=true` can
still prune protected tags without passing through Bash, so the server rulesets in
`docs/governance/rulesets/protected-refs.json` remain the guarantee; the hook is defence in depth.

## Trunk, worktrees, PRs

Trunk-based: branch from `origin/main`, live hours not weeks, merge back to
`main`. Every agent and subagent works in its own worktree and lands through
a PR. Prefer `pixi run -e pyforge-steward pyforge steward workspace start
<slug>` over hand `git worktree add` (`spec-scratch-worktree-lifecycle`).
The worktree branch is `<slug>`, not `main` — Git will refuse `checkout
main` there because the primary checkout already holds it.
Never commit on the shared checkout. Project addressing, `gh pr create` and the merge form are in
§ Policy. Cursor loads the same contract from `.cursor/rules/trunk-worktree-pr.mdc`.

## Scribe recall

When you need a **team decision**, an active Dream or initiative ticket, or a Herald fact
ledger number — not a guess from chat memory — run:

`pixi run -e pyforge-guild scribe recall "…" --mode planning`

Default recall omits `kind=code` graphify AST nodes. Use `--mode planning`
(docs/memlogs), `--mode memory`, or `--mode code` when you want one
surface — or `--kind` for an explicit bag. `--mode` and `--kind` are
exclusive. Scoped retrieve (`--scope <slug>`, including
Marshal planning-graph) also admits that slug's
`presentations/<slug>/facts.yaml`. Marshal `codegraph`
(`.codegraph/codegraph.db`) owns symbol navigation. Do not use `scribe recall --mode code` for symbols. Do not treat the
compiled graph as a substitute for this file or a station `SKILL.md`.

## Portability contract

BMAD *produces* the spec, but the spec stays portable — you are **not locked to BMAD**. The
neutral / framework-specific line runs *through* the spec:

- **Shared, portable layers:** the **Dream** (`docs/dreams/`, the WHY) and the **neutral
  Spec** (the station's initiative ticket and its requirement lines — the WHAT + machine-checkable success criteria, i.e. the
  verification oracle). Both are framework-agnostic by construction.
- **Per-framework layers:** decomposition (BMAD epics/stories vs. CrewAI crews vs. LangGraph
  nodes) and execution (orchestration, sprints, run traces) belong to whichever framework runs —
  BMAD, CrewAI, Agno, LangGraph, Devin, ….

So another framework has **two entry points**: (1) start from the **Dream** and do everything its
own way, or (2) consume the **neutral Spec** and diverge only at decomposition/execution —
which also lets you verify (and compare) any framework's build against the *same* oracle.

**The one property to protect:** the Spec's acceptance criteria must stay
framework-agnostic and machine-checkable (behavior + oracle — never "BMAD story 3.2 passed").
Keeping the Dream → spec handoff portable across agents is **Marshal's** job.

## The tiers

| Tier | Location | Purpose | Git |
|---|---|---|---|
| **0 — Dream** | `docs/dreams/*.md` | The raw human aspiration / starting point (BMAD — *Build More Architect Dreams*); Herald renders it into a deck, and BMAD turns it into the spec | tracked, permanent |
| **2 — Spec & planning (BMAD)** | `_bmad-output/program-pyforge/` (one initiative a station, and the guild's) | Each initiative's ticket (the Spec) and its memlog, the ticket tree of epics and Stories with each Story's plan or result file, PRD, architecture, API/interface specs, gate reports — produced from the Dream. **The active spec lives here.** | tracked, permanent |
| **3 — Execution output** | `_bmad-output/projects/pyforge-<station>/implementation-artifacts/` (BMAD; it keeps its path, ruling (ae)); your own tool dir for others | run state, test outputs, retros | **local-only / gitignored** |

**Rules:**
- The **active spec is a BMAD artifact in Tier 2** — produced from a Tier-0 Dream. Never drop one
  into a Tier-3 output dir.
- Each tool writes its working output into **its own** area (BMAD → `implementation-artifacts/`;
  Cursor → `.cursor/`; etc.) and **reads the spec from the planning store** (Tier 2).
- `implementation-artifacts/` is gitignored/local-only — **nothing there should be git-tracked.**
- **Plans are durable, not Tier 3.** A Story's tracked plan, `story-<slug>-plan.md` beside its epic's
  `tickets.toml`, or its result file, `story-<slug>-result.md`, where it has no plan, is the source of record. A harness run's Tier-3 draft is scratch: carry it into the
  plan only if no tracked plan exists, once the story merges.

## Pre-PR Pre-flight Checklist

Before creating or pushing any PR touching `src/shared/packages/pyforge-<station>` or governance artifacts, agents **must** complete the following verification steps:

1. **Station suites — Station Test Suite Verification**:
   Run both halves of the station's suite. The package half, every module not marked `live_tree`:
   `pixi run -e pyforge-<station> pyforge-<station>-test`; the live-tree half, the modules that read the repository
   outside the package: `pixi run -e pyforge-<station> pyforge-<station>-live-test`. All eight stations have both; the kernel
   packages (`<x>` is `core` or `testing-kit`) name theirs `pyforge-<x>-package-test` and `pyforge-<x>-live-test`,
   and their `pyforge-<x>-test` runs the two. `pixi run -e pyforge-guild target-version-check` also holds the `python`
   floors of each `src/shared/packages/pyforge-*/pixi.toml` (host and run dependencies) to the interpreter
   `pixi.toml` pins. Pitfall: 20 import guards across the eight station suites
   (19 `test_story_does_not_add_pyforge_under_src_platform` and marshal's one `test_src_platform_diff_has_no_pyforge_import`)
   red on any `.py` under `src/platform/` that the branch changes against `origin/main` and that imports `pyforge`,
   with no carve-out: editing a file of `src/platform/ingest/github_projects/` reds them, though steward's seam test
   allowlists it.
2. **The merge bar — Detector & Merge Gate Audit**:
   The merge bar is green required CI checks. The local preflight switch is
   `PYFORGE_PREFLIGHT=off|touched|full` (`touched` by default). Each gate sits
   behind a binary on/off switch read from `main`. GitHub workflow triggers
   decide when work runs. A full run is
   `PYFORGE_PREFLIGHT=full` or `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight`
   (`pyforge steward preflight verify-deferred` runs the full one too). A green full run and its
   `pyforge/preflight-full` receipt are optional local evidence. `detectors-ci` alone misses the `test-ci`
   spec-surface meta-test, the station suites and the touched-module coverage floors. Read
   every verdict from the exit code (`$?`, or write output to a file and read it back) — never
   through a pipe (`cmd | tail`, `cmd | grep`), which reports the pipe's status and false-greens
   (`docs/reference/judgement-vocabulary.md` § *Severity and exit codes*; the doctor sources use
   a different exit-code domain than the aggregator). Never push to `origin` to see what CI says:
   one push per batch of locally green fixes. `pr-preflight` does not cover container /
   `guild-container` (Docker/podman), atlas's Chromium/DuckDB/WASM gate (required under `CI=1`),
   herald's browser check or scribe's Postgres (`scribe-pg-up` first) — run those by hand when
   your diff touches them. Before a full run, put `TMPDIR` on disk (`~/.cache/pyforge-preflight-tmp`),
   never on a tmpfs `/tmp`.
3. **Django Models & Migration Invariants**:
   When creating or modifying Django models in `src/shared/packages/pyforge-<station>/src/pyforge/<station>/dashboard/models.py`:
   - Generate the corresponding Django migration file (`000x_*.py`).
   - Run `test_dashboard_audit.py` to ensure `makemigrations --check` succeeds.
   - Update the `dashboard/__init__.py` split docstrings and pinned module assertions in `tests/meta/test_invariants.py`.
   - Add unit tests covering model creation, admin registrations (`admin.py`), and HTMX view handlers (`views_htmx.py`).
4. **Steward duties — Station CLI Duty Count Invariant**:
   When registering a new CLI duty in steward's `cli.py`, update the duty-count assertions in steward's `tests/unit/test_cli.py` and `tests/unit/test_restore_duty.py` (no other station counts its duties).
5. **Spec Surface Reconcile, then a scoped stamp — never a stamp alone**:
   A governed file may only move with a line on its owning initiative's `.memlog.md` naming the
   path (and the reason; operator ruling 2026-12-07 (ak)) — that line is what `spec-surface` reads
   as the reconcile; a stamp without it
   launders drift, and a bare `--write-baseline` (no `--spec`) accepts every other Spec's
   pending drift as correct. Sequence, from a clean tree: (a) append the line to the memlog of the
   owning initiative and of every co-governor the detector names (`python scripts/memlog.py
   append --workspace _bmad-output/program-pyforge/tickets/initiative-pyforge-<station> --type event --text "Surface reconcile <date>: <path> …"`);
   (b) `git add` (the stamp reads `git ls-files`); (c) `python scripts/spec_surface_check.py
   --write-baseline --spec <project>/<spec>` for exactly those Specs; (d) re-run
   `pixi run -e pyforge-guild spec-surface-check` and read its exit code. A stamp is only valid
   until the next edit of any file in that Spec's surface — re-stamp after your last edit.
   Never re-stamp a Spec your change did not touch. A cross-package edit usually has a
   co-governor (core's Spec governs every station's `src/`): reconcile and stamp **every**
   Spec the detector names, one `--spec` each.
6. **One chain per station — a new capability is a Dream APPEND, not a new Dream**:
   - A station-owned feature (steward's, marshal's, …) enters as a dated entry on that station's
     Dream (`docs/dreams/pyforge-<station>.md`), then `bmad-agent-po` writes its `<PREFIX>-CAP-<n>`
     requirement line on the station's initiative ticket, recording the decision in the ticket's
     memlog first, then a numbered Story, an entry of the station's ticket tree, then its plan beside
     the epic's `tickets.toml` — before any file outside `docs/dreams/` or the initiative's ticket
     and memlog changes (§ *Dream-first workflow*; the chain standard,
     `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/`).
     "It exports into another station's tree" does not make a capability cross-station: the
     station that owns the code owns the chain.
   - A standalone `docs/dreams/<slug>.md` needs a `fold-exemption:` from the
     **closed** list (`different-owner` · `different-lifecycle` · `cross-station-seam` ·
     `governance`); `cross-station-seam` is reserved for kernel / testing-kit seams every station
     imports (`spec-pyforge-core`, the testing kit), never a convenience for a feature that reads
     other stations' files. `chain-sprawl-check` reds an unexempted Dream.
   - Qualify cross-project architecture citations using `canopy:AD-n` or `pap:AD-n`.
   - A PRD requirement names the capability that realizes it — `FR-n ← <PREFIX>-CAP-m`,
     traced from that CAP's intent and success, never numbered in sequence. A Spec Constraint reaches code
     through an AD, never through a requirement's arrow
     (`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md` § 2; `fr-without-cap`).
7. **Non-recipe PRs — their mechanics** (the rules are in § Policy):
   - Any change outside `recipes/` → `gh pr edit <n> --repo rxm7706/local-recipes --add-label maintenance`.
   - `pixi.toml` or `pixi.lock` changed → run `pixi run -e pyforge-guild pyforge-station-tests`
     first: the shared-surface rule fires `pyforge-core` and all 8 station suites in CI, not just
     the station you touched.
   - A hand-landed story merges with `--subject "Merge <slug>/<key> into main"` so
     `landing_evidence` can read the key.
   - One PR may carry stories from several stations (#2240, #2319): each story still lives in its own
     station's ticket tree with its own plan or result file; the merge subject names one key; marshal
     marks each landed Story `done`.
8. **New Dreams — Dream Registry & Doctor Hygiene Tests**:
   - When creating a new Tier-0 Dream in `docs/dreams/<slug>.md`, add its table row to `docs/dreams/README.md`.
   - Run `pixi run -e pyforge-doctor pyforge-doctor-test` to ensure `test_live_tree_dream_readme_missing_count` and `dreams-hygiene` pass.
9. **Django stays in `dashboard/` — the `dashboard/` extra is the only place Django lives** (steward `tests/meta/test_invariants.py`,
   Story 9.1; atlas carries the same split):
   - No module outside `src/shared/packages/pyforge-<station>/src/pyforge/<station>/dashboard/`
     imports `django`, `channels` or `pyforge.<station>.dashboard` at module level — the base
     package must import and run its CLI without the `[dashboard]` extra installed.
   - The one sanctioned reach is a function-local `importlib.import_module("pyforge.<station>.dashboard.<module>")`
     that refuses (never falls back silently) when the extra is absent, and the meta-test pins it
     by name. `django.apps.apps.get_model` belongs to `src/platform/` migrations, not station code.
10. **Instruction files: one `AGENTS.md`, pointers elsewhere** (SCRIBE-CAP-27):
   - Cross-tool rules go in this file, outside the `bmad:context` block (that block is
     `bmad-project-context`'s — refresh it with the skill, never by hand). `GEMINI.md`,
     `.github/copilot-instructions.md` and `.cursor/rules/*.mdc` carry tool-specific addenda only;
     `scribe`'s parity meta-test reds a duplicated section, a missing `@AGENTS.md` import in
     `CLAUDE.md`, a missing Gemini / VS Code setting, or a memory path this file cites that does
     not exist.
   - `governance-currency` reds a skill, script or path named here that no longer resolves. It is a
     repo-scope detector, so `detectors-ci` and a full-scope `pr-preflight` run it; `pixi run -e pyforge-guild
     governance-currency` runs it alone. Mark a deliberately historical name with
     `governance-currency:ignore-start/end`, never leave it bare.
   - An incident note leaves this file only after its text lands in
     `docs/reference/agent-instruction-notes.md`.

## Dates, tags and versions

Two formats that sort alike but can never be confused for one another. The distinction is
load-bearing — the Fleet console extracts dates with `\d{4}-\d{2}-\d{2}`, so a dotted
version string cannot be mistaken for a date, and vice versa.

| It is a… | Format | Where |
|---|---|---|
| **date** | `YYYY-MM-DD` — hyphenated ISO, zero-padded | filenames (`…-research-2026-07-25.md`), directory names (`prd-<chain>-2026-07-25/`), frontmatter (`created:`, `updated:`, `date:`), changelog date lines |
| **version** | `YYYY.MM.DD` CalVer, declared **unpadded** (`2026.7.30`) | the estate's own recipes that version by date today (`recipes/bmad-suite`, `recipes/pyforge-estate-catalog`), and any `pyproject.toml`, package metadata or git tag that adopts CalVer; none does yet. Not CalVer: the `src/shared/packages/` packages declare `0.1.x`, and skills are semver |

**Dates are zero-padded** and therefore sort correctly as plain text — that property belongs
to the date format only, and several tools here rely on it.

**Versions are declared unpadded** because PEP 440 normalization strips leading zeros
whatever you write: `2026.07.30` becomes `2026.7.30` in the wheel filename, the metadata and
on PyPI. Declaring the normalized form keeps declared == displayed. The consequence is that a
normalized version does **not** text-sort correctly (`2026.10.1` sorts before `2026.7.9`), so
**never text-sort a version** — use `sort -V`, or `packaging.version.Version` as the key.
A second release on one day takes a fourth segment: `2026.7.30.1`.

**A git tag is a version alias, not a date** — unpadded, byte-identical to the version.
Do not pad it: most recipes here build their source URL from `{{ version }}` (some as
`/v{{ version }}`), so a `v2026.07.30` tag against a `2026.7.30` version resolves to a URL
that 404s.

**Chain-scoped artifacts carry both** the chain and the date in the filename **and** declare
them in frontmatter (`chain:`, `created:`, `updated:`). Redundant on purpose: the filename is
greppable and sortable with no parsing, the frontmatter is authoritative, and a detector
cross-checks them — so a rename that forgets the frontmatter, or an edit that forgets the
rename, becomes visible instead of silently drifting.

## Keeping the BMAD planning docs accurate

Marshal's planning documents, in its initiative (`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/`),
are kept in sync with the live repo by a detector + reconciler loop. After every CFE retro or skill MINOR bump, and whenever the detector
reports `surface-changed`, run `pixi run -e pyforge-guild bmad-drift-check` and follow
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/SYNC-RUNBOOK.md`. The detector also enforces the tier rules
above (it HARD-fails if a spec is git-tracked under `implementation-artifacts/`).
