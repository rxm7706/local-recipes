# PyForge station: atlas

Atlas is the PyForge station for the conda-forge data factory: Kedro pipelines, Dagster schedules, DuckDB stores, a Vizro read surface and MCP tools (`pyforge atlas`).

This folder holds the project's BMAD config and its execution output:

```
_bmad-output/projects/pyforge-atlas/
├── .bmad-config.toml               team config, tracked
├── .bmad-config.user.toml          user config, gitignored
└── implementation-artifacts/       Tier 3 output, gitignored
```

| What | Where |
|---|---|
| Dream (Tier 0) | `docs/dreams/pyforge-atlas.md` |
| Spec (Tier 2) | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md`, the initiative ticket |
| Decision record | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md` |
| PRD, architecture, test architecture | the same initiative folder |
| Epics, Stories and plans | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/`; a Story's status is in its plan or result file |
| Deferred work | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md` |
| Package and its tests | `src/shared/packages/pyforge-atlas/` |

Run the station's two suites from the repository root:

```bash
pixi run -e pyforge-atlas pyforge-atlas-test
pixi run -e pyforge-atlas pyforge-atlas-live-test
```
