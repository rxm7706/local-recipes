# Install-class playbook — how each piece of the BMAD suite is installed

For each piece of the suite: the pixi path, the native wire, the steward verb and what `wired-or-not` reads
(STEWRD-CAP-27). `pyforge steward provision --help` points here. The native commands and hazards are **cited from**
`install-matrix.md` (STEWRD-CAP-4), which says what `<ref>` and the Skills CLI are — never invented here. The npm
collision denylist travels with that matrix: never install `bmad-dashboard` (caionormando), `bmad-skills` (bacoco), or
`bmad-method-ui` (lorenzogm) expecting the suite.

A piece whose skills are a row of `docs/governance/bmad-module-set.toml` is provisioned by that row's name:
`pyforge steward provision --list-modules` prints the rows, and `pyforge steward provision --module <row>` installs one.
bmad-loop, Skill Forge and the labs skills are rows too; Skill Forge has been one since 2026-12-24 (steward Story
173.1). Commands run from the repository root in the Guild environment (`pixi run -e pyforge-guild <command>`).

`wired-or-not` (STEWRD-CAP-28) is the class predicate in the rightmost column — not a boolean only `--module` targets
can satisfy. The versions and the present Wired value of each member are in `adoption-register.md`.

| Piece | Install class | Pixi / PATH | Native wire (cited) | Steward surface | wired-or-not predicate |
|---|---|---|---|---|---|
| **bmad-method** | npm CLI installer; five rows of the module set | conda-forge, in `pyforge-guild` | `bmad-method install -m core-tools#<ref>,<code>#<ref> -t claude-code,devin,universal -y --no-telemetry` (matrix) | `pyforge steward upgrade bmad-core --target <ref>` moves the rows, `pyforge steward upgrade prove-landed` judges the move | the module record that lists the `bmad` skill is installed → `present` |
| **bmad-loop** | orchestrator; the row `bmad-loop` | conda-forge, in `pyforge-guild` and `pyforge-marshal` | `uv tool install "bmad-loop[tui] @ git+https://github.com/bmad-code-org/bmad-loop.git@<ref>"` (matrix) — not on PyPI | `pyforge steward provision --module bmad-loop` for its skills; a loop home is marshal's: `marshal init <slug>` | `scripts/bmad-loop-worktree` present → `provisionable` |
| **bmad-module-skill-forge** (skf) | the row `skf` | no package in the lock | the Skills CLI, run by `pyforge steward provision --module skf` (matrix) | `pyforge steward provision --module skf` | `_bmad/skf` or an `skf-*` skill present → `present` |
| **bmad-method-test-architecture-enterprise** (TEA) | the row `tea` | no package in the lock | `bmad-method install -m tea#<ref> -t claude-code,devin,universal -y --no-telemetry` (matrix) | `pyforge steward provision --module tea` | the install record holds `tea` → `wired` |
| **bmad-eval-quality** | bare CLI — no wiring target | conda-forge, in `pyforge-guild` and `pyforge-steward` | `npm install eval-quality` (matrix) | `pyforge steward provision --env pyforge-steward`; the twin-run pilot (Story 45.2) uses the command and wires nothing | `eval-quality` on PATH → `runnable`; else `missing` |
| **bmad-manticore** | studio module, outside this repository | no package in the lock | the two commands and the two setup steps of `docs/how-to/manticore-studio.md`, into `$PYFORGE_STUDIO_ROOT` (default `~/pyforge-studio`, AD-3) | none: `pyforge steward suite pipeline-truth` reads the studio | the studio root holds `_bmad/` and an `mc-*` skill → `wired` |
| **bmad-labs-skills** | the row `labs`, four skills by consent | no package in the lock | the Skills CLI's `add bmad-labs/skills/skills#<ref> -s <name>` (matrix) | `pyforge steward provision --plugin labs --skill <name>`, for exactly four names — `mcp-builder`, `slides-generator`, `multi-repo-git-ops`, `release-please` | all four in `.agents/skills/` → `wired` |
| **bmad-utility-skills** | the row `utility` | no package in the lock | the Skills CLI, run by `pyforge steward provision --module utility` (matrix) | `pyforge steward provision --module utility` | the install record holds `utility` → `wired` |
| **bmad-dashboard** / **mybmad-dashboard** | build / self-host app | none since steward Story 173.2; the recipes build them | dashboard: `corepack prepare pnpm@10.26.2`, then `pnpm install && pnpm build` (matrix); mybmad: `recipes/mybmad-dashboard/build.sh`, and its wielded path was estate Postgres `?schema=mybmad` + `COMPONENT_OIDC_*` (launcher `pg_ctl` + Better Auth is DEV FALLBACK ONLY) | Kedro-Viz via atlas's `viz-publish-stage` and the `kedro-viz-export` workflow artifact (atlas Story 30.1); the operator console is Lane 1 `/console/`. mybmad is a consume sidecar shown from django-pyforge chrome after the same OIDC session — **not** `/console/`, **not** `--module` | its pixi task declared → `runnable`; neither has one now → `missing` |
| **bmad-module-template** | GitHub template scaffold | none | GitHub **template repo** — "Use this template"; not an installable package (matrix) | authoring tool only; **never** `steward provision --module` into `.claude/skills/` | scaffold → `n/a` |

`bmad-builder` and `bmad-creative-intelligence-suite` have no row here: Toolsmith and Creative, inside BMAD-METHOD, took
their places at the move to BMAD v7 (`pyforge steward provision --module toolsmith`,
`pyforge steward provision --module creative`).

## How then (operator path)

1. Read this playbook (`pyforge steward provision --help` points here). Cross-check a native command against
   `install-matrix.md` if a citation has moved.
2. Install the pinned packages with the environment that holds them: `pixi install -e pyforge-guild`. A module's skills
   need no install on a clone, since the tree tracks them; a new row, or a new skill of a row, goes through
   `pyforge steward provision --module <row>` on a committed tree.
3. Move BMAD by its refs with `pyforge steward upgrade bmad-core`, one reviewed change (STEWRD-CAP-196).
4. Confirm `wired-or-not` per the class predicate: `pyforge steward suite pipeline-truth`. The template reports `n/a`
   in this monorepo.

## Fresh-clone class-path (STEWRD-CAP-29) — recorded proof

A fresh clone of this repo already carries the method, bmad-loop, Skill Forge and labs skills in git. Follow this page —
never a chat transcript that drives npm `Installer` classes. Native commands below are **cited** from
`install-matrix.md`. Recorded proof: `pyforge steward provision --prove-class-path`
(CI job `pyforge-steward-fresh-clone`).

Operator console after 30.2: Lane 1 `/console/`. Kedro-Viz is staged under
`docs/dashboard/kedro-viz/` (gitignored since atlas Story 30.1) by
`viz-publish-stage` and reaches Pages as the `kedro-viz-export` workflow
artifact of `kedro-viz-publish.yml`; the Pages build mounts it when present and
skips it when absent (herald Story 42.2). A fresh clone has no export.
The Guildhall generator and its four local-recipes pixi tasks (gen / watch /
check / drift-check) are deleted — do not resurrect them.

1. **bmad-method** — on a clone the install record is present: `skills-lock.json`, and each module's `bmod.toml` under
   `.agents/skills/`. The command itself comes with `pixi install -e pyforge-guild`; its native install,
   `bmad-method install -m core-tools#<ref>,<code>#<ref> -t claude-code,devin,universal -y --no-telemetry`, is for a
   tree that has none. This tree moves by `pyforge steward upgrade bmad-core`.
2. **bmad-loop** — native
   `uv tool install "bmad-loop[tui] @ git+https://github.com/bmad-code-org/bmad-loop.git@<ref>"`; the Guild environment
   holds the package already. Marshal makes a loop home: `marshal init <slug>`. Provisionable predicate: runner home
   `scripts/bmad-loop-worktree`.
3. **bmad-module-skill-forge** — the skills under `.agents/skills/skf-*` and the scripts under `_bmad/skf` are on the
   clone. Its row installs what is missing: `pyforge steward provision --module skf`.
4. **bmad-labs-skills** — the four consented skills are on the clone. The row `labs` installs one that is missing:
   `pyforge steward provision --plugin labs --skill <name>` (46.5) — the operator's 2026-09-06 consent list of exactly
   four: `mcp-builder`, `slides-generator`, `multi-repo-git-ops`, `release-please`.
5. **dashboards** — runnable class path is the Kedro-Viz producer: the
   `viz-publish-stage` pixi task and the `kedro-viz-export` upload in
   `kedro-viz-publish.yml`. Suite UI build-from-source remains
   `corepack prepare pnpm@10.26.2` and `pnpm install && pnpm build`
   (matrix). Not Guildhall `generate.py`.
6. **bmad-module-template** — GitHub **Use this template**. Scaffold N/A
   in this monorepo; do not provision the template into the tree.
7. **bmad-manticore** — entirely outside this repo: the commands of `docs/how-to/manticore-studio.md`, into the studio
   root `$PYFORGE_STUDIO_ROOT` (default `~/pyforge-studio`, AD-3).
