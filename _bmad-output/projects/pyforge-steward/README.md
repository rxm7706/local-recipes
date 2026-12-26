# PyForge station: steward

Steward is the PyForge station for the provisioner, the platform host, keys, budgets and the estate (`pyforge steward`).

This folder holds the project's BMAD config and its execution output:

```
_bmad-output/projects/pyforge-steward/
├── .bmad-config.toml               team config, tracked
├── .bmad-config.user.toml          user config, gitignored
└── implementation-artifacts/       Tier 3 output, gitignored
```

| What | Where |
|---|---|
| Dream (Tier 0) | `docs/dreams/pyforge-steward.md` |
| Spec (Tier 2) | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md`, the initiative ticket |
| Decision record | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md` |
| PRD, architecture, test architecture | the same initiative folder |
| Epics, Stories and plans | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/`; a Story's status is in its plan or result file |
| Deferred work | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md` |
| Package and its tests | `src/shared/packages/pyforge-steward/` |

Run the station's two suites from the repository root:

```bash
pixi run -e pyforge-steward pyforge-steward-test
pixi run -e pyforge-steward pyforge-steward-live-test
```
