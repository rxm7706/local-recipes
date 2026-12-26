# BMAD Projects in this Repository

This repository hosts multiple BMAD projects under one shared installation. Each
project has its own subdirectory under `_bmad-output/projects/<slug>/` containing
its planning artifacts, implementation artifacts, project context, and
project-scoped BMAD config overrides.

> **Planning-artifacts shape:** see **[`EXEMPLAR-STANDARD.md`](EXEMPLAR-STANDARD.md)** for the
> conformance target (bmad-method ≥ 6.10 + bmad-loop) and the per-project conformance table.
> The reference implementation is `program-pyforge/tickets/initiative-pyforge-atlas/`.

## Active project switching

Three mechanisms, in resolution-priority order (highest first):

1. **Per-call CLI flag:** `python3 _bmad/scripts/resolve_config.py --project <slug> ...`
2. **Environment variable:** `BMAD_ACTIVE_PROJECT=<slug>` (per-shell or per-subprocess scope)


```bash
```

When **no** active project resolves, the BMAD config resolver loads only the
four global layers (installer team/user + custom team/user). Skills will then
write to whatever `output_folder` is set in the global layers (default
`_bmad-output`); to keep a single project's outputs from polluting the
multi-project layout, always set an active project before invoking skills.

## Config layering

| Layer | File                                                                       | Scope                            |
|-------|----------------------------------------------------------------------------|----------------------------------|
| 1     | `_bmad/config.toml`                                                        | Installer team (regenerated)     |
| 2     | `_bmad/config.user.toml`                                                   | Installer user (regenerated)     |
| 3     | `_bmad/custom/config.toml`                                                 | **Global custom team, all projects** |
| 4     | `_bmad/custom/config.user.toml`                                            | Global custom user, all projects |
| 5     | `_bmad-output/projects/<slug>/.bmad-config.toml`                           | **Project team, this project only** |
| 6     | `_bmad-output/projects/<slug>/.bmad-config.user.toml`                      | Project user, this project only  |

Higher-numbered layers override lower-numbered layers. Layers 5 and 6 are only
loaded when an active project resolves.

## Projects

| Slug                   | Status | Description                                                                                                                                                                       |
|------------------------|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `pyforge-warden`       | active | Unified dependency-hygiene + vulnerability scanner (deptry + osv-scanner) over Python/Conda/Pixi manifests — schema-validated ComplianceReport + strict CI exit-code gate. In-repo pixi build workspace member at `src/shared/packages/pyforge-warden/` (conda+wheel+sdist). Spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/spec-pyforge-warden/` (public contract: `contract.md`). |
| `pyforge-atlas` | active | Kedro/Dagster/DuckDB migration of the conda_forge_atlas orchestrator (~10k LOC, 23 cataloged phases) with a Vizro/Vizro-AI read surface, Boring Semantic Layer, and MCP/A2A agent interface. Original scope: 22 FRs across waves 0 + A–H, executed via bmad-loop — **waves A–H MERGED (PRs #58–#105); the original 32 stories all done, epics 0–9 done** (spec SHIPPED 2026-07-18, CFE v8.79.0). Impl artifacts reconciled 2026-07-23 after the Jul-19 truncation incident — see `projects/pyforge-atlas/_root-fallback-fork-2026-07-19/README.md`. Spec: `docs/specs/cfe-atlas-datapipeline-kedro-migration.md`. **Scope has since grown well past that original migration** (epics 10–16 added: dashboard provenance, run-admission hardening, kedro-skills adoption, the real DAG publish workflow, the trending-candidates discovery engine and its Mason handoff) — as of 2026-08-15, **55 stories / 15 epics total, 49 stories / 12 epics done**, unsupervised with 6 stories left (`pixi run -e pyforge-guild fleet-picture`). |
| `pyforge-doctor` | active | Doctor — ecosystem health & diagnostics CLI (`doctor check/monitor/diagnose`): pre-flight toolchain verification, continuous fleet/feedstock pulse, ordered prescriptions. Consolidates atlas health/watch CLIs + warden self-check. dist `pyforge-doctor` / module `pyforge.doctor` / CLI `doctor`. Dream: `docs/dreams/pyforge-doctor.md`. |
| `pyforge-scribe` | active | Scribe — team knowledge CLI (`scribe capture/graph/recall`): shared team memory, nightly knowledge graph, recall surfaces. Adopts the legacy `claude-team-memory.md` spec + sentinel's unbuilt core. dist `pyforge-scribe` / module `pyforge.scribe` / CLI `scribe`. Dream: `docs/dreams/pyforge-scribe.md`. |
| `pyforge-steward` | active | Steward — platform/ops CLI (`steward provision/deploy/keys/budget`): runner+env provisioning, service deployment, credential lifecycle, resource ceilings. dist `pyforge-steward` / module `pyforge.steward` / CLI `steward`. Dream: `docs/dreams/pyforge-steward.md`. |
| `pyforge-marshal` | active | Marshal — orchestration CLI productizing the bmad-loop capability (`marshal init/factory/gate/deploy`); wrap-vs-absorb resolved in PRD; adopts the agent-portability legacy specs. dist `pyforge-marshal` / module `pyforge.marshal` / CLI `marshal`. Dream: `docs/dreams/pyforge-marshal.md`. |

## Adding a new project

1. Create the directory tree:
   ```bash
   mkdir -p _bmad-output/projects/<slug>/implementation-artifacts
   ```
   Planning lives in the program tree, not here: the project's initiative is
   `_bmad-output/program-pyforge/tickets/initiative-<slug>/`, laid out as the other initiatives are (`_bmad/method/scripts/tickets.py --help`).
2. Create `_bmad-output/projects/<slug>/.bmad-config.toml` with at minimum:
   ```toml
   output_folder = "_bmad-output/projects/<slug>"

   [project]
   slug = "<slug>"
   description = "..."
   status = "active"
   ```
3. Add a row to the **Projects** table above.
5. Run BMAD skills as normal — they will write under the new project's directory.

## Cutover target (foundry, AD-12)

At the AD-17 cutover flip (Story 44.5, blocked pending solutioning review), `_bmad/`, `_bmad-output/projects/`, and
`docs/dreams/` move into `python-foundry` as one unit — see the architecture spine
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md`
§ AD-12 for the full rule; it is not restated here.

This describes a future state. As of this writing the foundry root does not exist, and the marker
and symlinks still point at `local-recipes`.

## Reading another project's artifacts (without switching)

For read-only cross-project access (e.g., comparing PRDs), just open the file
directly at its path:

```
_bmad-output/program-pyforge/tickets/initiative-<slug>/<filename>
```

No resolver state change needed — only writes go through the active-project
machinery.

## Running a skill against a non-active project (without switching globally)

For one-off cross-project writes:

```bash
BMAD_ACTIVE_PROJECT=<slug> python3 _bmad/scripts/resolve_config.py ...
# or
python3 _bmad/scripts/resolve_config.py --project <slug> ...
```

The marker file is left untouched; only this invocation sees the override.
