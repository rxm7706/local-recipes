# PyForge station: doctor

Doctor is the PyForge station for pre-flight toolchain checks, fleet and feedstock monitoring, and ordered prescriptions (`doctor check`, `monitor`, `diagnose`).

This folder holds the project's BMAD config and its execution output:

```
_bmad-output/projects/pyforge-doctor/
├── .bmad-config.toml               team config, tracked
├── .bmad-config.user.toml          user config, gitignored
└── implementation-artifacts/       Tier 3 output, gitignored
```

| What | Where |
|---|---|
| Dream (Tier 0) | `docs/dreams/pyforge-doctor.md` |
| Spec (Tier 2) | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md`, the initiative ticket |
| Decision record | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md` |
| PRD, architecture, test architecture | the same initiative folder |
| Epics, Stories and plans | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/`; a Story's status is in its plan or result file |
| Deferred work | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md` |
| Package and its tests | `src/shared/packages/pyforge-doctor/` |

Run the station's two suites from the repository root:

```bash
pixi run -e pyforge-doctor pyforge-doctor-test
pixi run -e pyforge-doctor pyforge-doctor-live-test
```
