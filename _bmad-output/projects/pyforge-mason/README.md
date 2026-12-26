# PyForge station: mason

Mason is the PyForge station for recipe builds, package shipping, submission and environment locks (`pyforge mason`).

This folder holds the project's BMAD config and its execution output:

```
_bmad-output/projects/pyforge-mason/
├── .bmad-config.toml               team config, tracked
├── .bmad-config.user.toml          user config, gitignored
└── implementation-artifacts/       Tier 3 output, gitignored
```

| What | Where |
|---|---|
| Dream (Tier 0) | `docs/dreams/pyforge-mason.md` |
| Spec (Tier 2) | `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md`, the initiative ticket |
| Decision record | `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md` |
| PRD, architecture, test architecture | the same initiative folder |
| Epics, Stories and plans | `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/`; a Story's status is in its plan or result file |
| Deferred work | `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/deferred-work-ledger.md` |
| Package and its tests | `src/shared/packages/pyforge-mason/` |

Run the station's two suites from the repository root:

```bash
pixi run -e pyforge-mason pyforge-mason-test
pixi run -e pyforge-mason pyforge-mason-live-test
```
