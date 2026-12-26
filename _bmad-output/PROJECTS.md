# BMAD projects in this repository

One BMAD installation serves every project here. Planning lives in one program tree; a project's own folder holds
its BMAD config and its execution output.

| Where | What |
|---|---|
| `_bmad-output/program-pyforge/` | the program: an initiative for each station and one for the guild, each with its ticket (the Spec), its memlog and a ticket tree of epics, Stories and plans; tracked |
| `_bmad-output/projects/<slug>/.bmad-config.toml` | the project's BMAD config; tracked |
| `_bmad-output/projects/<slug>/implementation-artifacts/` | execution output (Tier 3); gitignored, never tracked |

The form of the program tree is the chain standard's:
`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md` § 1.
The operating model the initiatives follow, the one that is the reference and where each stands are in
`_bmad-output/EXEMPLAR-STANDARD.md`.

## Naming the project

A call names its project. In priority order, highest first:

1. **Per-call CLI flag:** `python3 scripts/bmad_resolve_config.py --project <slug> ...`
2. **Environment variable:** `BMAD_ACTIVE_PROJECT=<slug>` (per shell or per subprocess)

With neither, the resolver loads only the four global layers, and a skill writes to the `output_folder` those set. Name
the project on every call, and address its initiative by its path.

## Config layering

| Layer | File | Scope |
|---|---|---|
| 1 | `_bmad/config.toml` | Installer team (regenerated) |
| 2 | `_bmad/config.user.toml` | Installer user (regenerated) |
| 3 | `_bmad/custom/config.toml` | **Global custom team, all projects** |
| 4 | `_bmad/custom/config.user.toml` | Global custom user, all projects |
| 5 | `_bmad-output/projects/<slug>/.bmad-config.toml` | **Project team, this project only** |
| 6 | `_bmad-output/projects/<slug>/.bmad-config.user.toml` | Project user, this project only |

A higher layer overrides a lower one. Layers 5 and 6 load only when a call names a project.

## Projects

Each project's initiative is `_bmad-output/program-pyforge/tickets/initiative-<slug>/`, and its Dream is
`docs/dreams/<slug>.md`.

| Slug | What it is |
|---|---|
| `pyforge-atlas` | Atlas: the conda-forge data factory, on Kedro, Dagster and DuckDB, with a Vizro read surface and MCP tools (`pyforge atlas`) |
| `pyforge-doctor` | Doctor: pre-flight and fleet diagnostics (`doctor check`, `monitor`, `diagnose`) |
| `pyforge-herald` | Herald: derived docs, decks and the docs site (`herald`) |
| `pyforge-marshal` | Marshal: dispatch, gates and landing of Stories (`marshal factory dispatch`, `marshal gate`) |
| `pyforge-mason` | Mason: recipe builds, shipping and submission (`pyforge mason`) |
| `pyforge-scribe` | Scribe: team memory, the knowledge graph and recall (`scribe capture`, `graph`, `recall`) |
| `pyforge-steward` | Steward: the provisioner, the platform host and the estate (`pyforge steward`) |
| `pyforge-warden` | Warden: dependency hygiene and the vulnerability gate (`warden scan`) |

The guild's initiative, `initiative-pyforge-guild`, holds the governance every station shares and has no project folder.

## Adding a new project

1. Create `_bmad-output/projects/<slug>/.bmad-config.toml` with at least:
   ```toml
   output_folder = "_bmad-output/projects/<slug>"

   [project]
   slug = "<slug>"
   description = "..."
   status = "active"
   ```
2. Create its initiative, `_bmad-output/program-pyforge/tickets/initiative-<slug>/`, laid out as the others are
   (`_bmad/method/scripts/tickets.py --help`).
3. Add a row to the **Projects** table above.
4. Name the project on each call; skills then write under its folders.

## Reading and writing across projects

Read another project's planning at its path; no call has to name that project. For a one-off write, name it on the call:

```bash
BMAD_ACTIVE_PROJECT=<slug> python3 scripts/bmad_resolve_config.py ...
# or
python3 scripts/bmad_resolve_config.py --project <slug> ...
```

## Cutover target

At the cutover flip `_bmad/`, `_bmad-output/` and `docs/dreams/` move into `python-foundry` as one unit: AD-12 of
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md`.
