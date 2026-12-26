# PyForge station: warden

Warden is the PyForge station for one dependency-hygiene and vulnerability gate over Python, Conda and Pixi manifests, with a schema-validated `ComplianceReport` and a strict exit code (`warden scan`).

This folder holds the project's BMAD config and its execution output:

```
_bmad-output/projects/pyforge-warden/
├── .bmad-config.toml               team config, tracked
├── .bmad-config.user.toml          user config, gitignored
└── implementation-artifacts/       Tier 3 output, gitignored
```

| What | Where |
|---|---|
| Dream (Tier 0) | `docs/dreams/pyforge-warden.md` |
| Spec (Tier 2) | `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md`, the initiative ticket |
| Decision record | `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md` |
| PRD, architecture, test architecture | the same initiative folder |
| Epics, Stories and plans | `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/`; a Story's status is in its plan or result file |
| Deferred work | `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/deferred-work-ledger.md` |
| Package and its tests | `src/shared/packages/pyforge-warden/` |

Run the station's two suites from the repository root:

```bash
pixi run -e pyforge-warden pyforge-warden-test
pixi run -e pyforge-warden pyforge-warden-live-test
```
