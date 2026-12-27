# pyforge-doctor

General documentation (architecture, operations, how-tos): docs/MAP.md at the repository root.

Pre-flight + fleet-watch diagnostics CLI (`doctor check` / `doctor monitor` /
`doctor diagnose`) consolidating [`pyforge-warden`](../pyforge-warden) +
`conda_forge_atlas` signals into one schema-validated `DoctorReport` envelope; findings
stay advisory — not a second PR gate.

**Status:** the verbs (`check`, `monitor`, `diagnose`, `backlog-intake` and `flags kill-switch`), the sources `python -m pyforge.doctor.sources` dispatches for the repo's `detectors` / `detectors-ci` runs, their flags, check codes and exit codes are listed once, in the public contract beside doctor's initiative ticket,
[`contract.md`](../../../../_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md)
— advisory findings, never a gate of their own (see the line above; Warden stays the sole PR verdict). See
[`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/`](../../../../_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/)
for the initiative ticket, the PRD and the architecture.

## Develop

Run from the repository root (the parent pixi workspace):

```bash
pixi run -e pyforge-doctor pyforge-doctor-test  # the package half of the test suite
pixi run -e pyforge-doctor pyforge-doctor-live-test  # the live-tree half
pixi run -e pyforge-doctor doctor --version     # console-script smoke test
```

The `pyforge-doctor` environment is lean by design (`no-default-feature`): it
carries only the built package plus its conda run-dependencies (`python`,
`jsonschema`, `pyyaml`, `mcp`, `pyforge-core`) and a test runner.
