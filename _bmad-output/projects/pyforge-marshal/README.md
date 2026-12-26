# PyForge station: marshal

Marshal is the PyForge station for dispatch, gates, landing and fleet status of Stories (`marshal factory dispatch`, `marshal gate`, `marshal status`).

This folder holds the project's BMAD config and its execution output:

```
_bmad-output/projects/pyforge-marshal/
├── .bmad-config.toml               team config, tracked
├── .bmad-config.user.toml          user config, gitignored
└── implementation-artifacts/       Tier 3 output, gitignored
```

| What | Where |
|---|---|
| Dream (Tier 0) | `docs/dreams/pyforge-marshal.md` |
| Spec (Tier 2) | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md`, the initiative ticket |
| Decision record | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md` |
| PRD, architecture, test architecture | the same initiative folder |
| Epics, Stories and plans | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/`; a Story's status is in its plan or result file |
| Deferred work | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md` |
| Package and its tests | `src/shared/packages/pyforge-marshal/` |

Run the station's two suites from the repository root:

```bash
pixi run -e pyforge-marshal pyforge-marshal-test
pixi run -e pyforge-marshal pyforge-marshal-live-test
```
