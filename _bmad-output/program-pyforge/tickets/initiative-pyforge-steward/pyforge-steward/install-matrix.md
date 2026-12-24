# Dual-path install matrix — the tracked contract (STEWRD-CAP-4)

For each package of the BMAD suite: where the estate gets it (the pixi path, or a row of the BMAD module set), the
native method, and the hazards. Written 2026-08-22 from the upstream READMEs; the commands were rewritten on
2026-12-24 for BMAD v7.3.0 (steward Story 173.3), from the packages and the tools this repository's lock holds. What a
row says of a registry or of an upstream repository carries the date it was read.

The versions of the six active members are in `adoption-register.md` § 1, where a test holds each to `pixi.lock`,
`docs/governance/bmad-module-set.toml` and `skills-lock.json`. `pixi run -e pyforge-steward pyforge steward suite
pipeline-truth --json` reads upstream, the recipe, the channel, the environment and the wiring, over the network. One
native path per class is spot-checked by the upgrade verification gate (the last section).

**Two names used below.** `<ref>` is the `ref` of the package's row in `docs/governance/bmad-module-set.toml`. The
Skills CLI is the copy the locked `bmad-method` package carries,
`.pixi/envs/pyforge-guild/lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs`, run with the Guild
environment's `node`. The other commands run in the Guild environment (`pixi run -e pyforge-guild <command>`).

**A module-set row installs one way**, whichever package it is: `pyforge steward provision --module <row>` runs the
Skills CLI's `add <repository>/<path>#<ref> -s <the row's skills> -a claude-code devin universal -y`, on a committed
tree, for the skills the lock does not hold. The skills of each row are tracked in this repository, so a clone has them.

The first table holds the six active members of `recipes/bmad-suite/suite-members.yaml`, the six that
`pyforge steward suite pipeline-truth` reports; the second, the seven that left the suite's active set.

| Package | Where the estate gets it | Native method | Hazards |
|---|---|---|---|
| bmad-method | conda-forge, in `pyforge-guild` and others (`pixi.toml`); its skills are the rows `core-tools`, `method`, `toolsmith`, `creative` and `founder` | `bmad-method install -m core-tools#<ref>,<code>#<ref> -t claude-code,devin,universal -y --no-telemetry` (the module set's own comment; the package's README § Install commands) | a code without `#<ref>`, and the command `bmad-install-all`, install branch heads: neither is run against this tree (STEWRD-CAP-196); the 6.x flags are refused (`--custom-source`: exit 2, run 2026-12-24); needs Node 22 or newer (its README) |
| bmad-loop | conda-forge, in `pyforge-guild` and `pyforge-marshal`; its skills are the row `bmad-loop` | `uv tool install "bmad-loop[tui] @ git+https://github.com/bmad-code-org/bmad-loop.git@<ref>"` (the README in the package's metadata) | resolves over the network; on neither PyPI nor npm (read 2026-08-22); the loop homes are parked, and `marshal init <slug>` makes one |
| TEA | no conda package in the lock; its skills are the row `tea` | `bmad-method install -m tea#<ref> -t claude-code,devin,universal -y --no-telemetry` | its command-line tools, `tea-test-review` among them, are in no environment (steward Story 173.2) |
| bmad-module-skill-forge | no conda package in the lock; its skills are the row `skf` | `pyforge steward provision --module skf` | setup copies its scripts to `_bmad/skf/scripts/`, and the row's `scripts_digest` holds the copy; its own npm installer is in no environment and is not used (steward Story 173.1) |
| bmad-eval-quality | conda-forge, in `pyforge-guild` and `pyforge-steward`, for linux, macOS and Windows | `npm install eval-quality` (the README in the package, § Using it) | a bare CLI: nothing wires into `_bmad`; needs Node 22.20.0 or newer (its README) |
| bmad-manticore | no conda package in the lock and no row: its skills live in Herald's studio, outside this repository | in the studio root, the Skills CLI's `add https://github.com/bmad-code-org/bmad-manticore -s '*' -a claude-code -y`, after `bmad-method install --directory <studio root> --modules core-tools --yes --tools claude-code` (`docs/how-to/manticore-studio.md`) | the skills come from the `main` branch at no pinned ref; the render needs `ffmpeg`, which `pixi.toml` does not declare |

**Left the suite's active set at the move to BMAD v7 (2026-12-11, steward Story 164.6):** the manifest marks these
seven `deprecated: true`. `bmad-dashboard` and `bmad-module-template` leave by the second 2026-12-06 Dream entry's
ruling (b); `mybmad-dashboard`, `bmad-builder` and `bmad-creative-intelligence-suite` by operator ruling 2026-12-07
(aq), with Toolsmith and Creative now inside BMAD-METHOD; the utility and labs packages by operator ruling 2026-12-07
(ar). None is in the lock (steward Story 173.2). Their recipes stay.

| Package | Where the estate gets it | Native method | Hazards |
|---|---|---|---|
| bmad-builder | nowhere: Toolsmith took its place, the row `toolsmith` | `pyforge steward provision --module toolsmith` | npm stale (1.1.0, read 2026-08-22) |
| creative-intelligence-suite | nowhere: Creative took its place, the row `creative` | `pyforge steward provision --module creative` | npm stale (0.1.9, read 2026-08-22) |
| bmad-utility-skills | the row `utility`, pinned to a commit | `pyforge steward provision --module utility` | not on npm, and its repository has no tags (read 2026-08-22) |
| bmad-labs-skills | the row `labs`, pinned to a commit: four of the skills of `bmad-labs/skills`, by the operator's consent | `pyforge steward provision --plugin labs --skill <name>`, the Skills CLI's `add bmad-labs/skills/skills#<ref> -s <name>` | `bmad-skills` on npm is UNRELATED (bacoco, read 2026-08-22) |
| bmad-module-template | nowhere | GitHub **template repo** — "Use this template"; not an installable package | dormant since 2026-04 (read 2026-08-22) |
| bmad-dashboard | nowhere; the recipe builds it | build from source: `corepack prepare pnpm@10.26.2`, then `pnpm install && pnpm build` (`recipes/bmad-dashboard/build.sh`, which passes `--activate` and `--frozen-lockfile`) | npm `bmad-dashboard` is UNRELATED (caionormando, read 2026-08-22) |
| mybmad-dashboard | nowhere; the recipe builds it | build from source: `recipes/mybmad-dashboard/build.sh` (`pnpm install`, `prisma generate` and `next build` in `web/`); it runs on PostgreSQL | `DW-steward-173-2-2` lists what the estate keeps for it |

**Class → gate spot-check (one per class).** `pyforge steward upgrade prove-landed` runs these and reports each as
advisory. None starts a package runner, which downloads a package it does not find and runs it (steward Story 173.1).
A command named without a path is looked up on `PATH`; the Guild environment holds each one, and a test starts them
there (steward Story 173.3):

- npm CLI → `bmad-method --version`, the locked package's own command.
- bare CLI (eval-quality) → `eval-quality --help`.
- own installer (Skill Forge) → its own preflight as setup laid it,
  `python _bmad/skf/scripts/skf-preflight.py --project-root . --config-only`.
- installer-selection → TEA, which the installer takes by its code (`-m tea#<ref>`): `bmad-method install --help`.
- plugin-marketplace → labs and manticore, by the Skills CLI:
  `node .pixi/envs/pyforge-guild/lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs add --help`.
- uv-from-git → `uv tool install --help`: the native command of the bmad-loop row resolves over the network, and
  `uv tool install` has no `--dry-run`.
- build-from-source → dashboards excluded from the gate (build cost), listed check-by-doc.

**Name-collision denylist (never install these expecting the suite; read 2026-08-22):** `bmad-dashboard`
(caionormando), `bmad-skills` (bacoco), `bmad-method-ui` (lorenzogm).
