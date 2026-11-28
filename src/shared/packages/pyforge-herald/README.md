# pyforge-herald

General documentation (architecture, operations, how-tos): docs/MAP.md at the repository root.

Herald's CLI (`herald`): the `herald deck` subcommands derive, check,
publish and export the decks tracked under this repo's `presentations/`
tree, each from its own sources; `herald progress`, `success` and `notice`
keep the records an operator updates as work ships.

**Status:** live — the deck pipeline, the error hierarchy, the README
registry, the Moments 2-4 records and the Four Moments dashboard. Story and epic
status live in the ledger,
[`sprint-status-ledger.yaml`](../../../../_bmad-output/projects/pyforge-herald/planning-artifacts/sprint-status-ledger.yaml);
the work is specified in
[`_bmad-output/projects/pyforge-herald/planning-artifacts/`](../../../../_bmad-output/projects/pyforge-herald/planning-artifacts/).

## Develop

Run from the repository root (the parent pixi workspace):

```bash
pixi run -e pyforge-herald herald deck --help  # CLI help
pixi run -e pyforge-herald pyforge-herald-test  # the package half of the test suite
pixi run -e pyforge-herald pyforge-herald-live-test  # the live-tree half
```

The `pyforge-herald` environment is lean by design (`no-default-feature`): it
carries only the built package plus its conda run-dependencies
(`playwright`, `python-pptx` and the rest of the package's own `pixi.toml` list),
the build tooling that produces it (`hatchling`, `python-build`), and a test
runner (`pytest`).

## Operator documentation

For running `herald` day to day (authoring notices, publishing claims,
recording progress) and the web dashboard, see
[How to record progress, claims and notices with Herald](../../../../docs/how-to/record-progress-claims-and-notices-with-herald.md).
For the web app itself, see [`web/README.md`](web/README.md).
