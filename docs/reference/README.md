# docs/reference — Reference quadrant

Exact CLI/config/schema surfaces, inventories, and policy charters. Part of the
Diátaxis-adapted general docs layer — see [`docs/MAP.md`](../MAP.md) for the full
four-quadrant map and per-file classification.

Architecture-rationale ("why") content lives in [`docs/explanation/`](../explanation/README.md).
Tutorials live at [`docs/tutorials/`](../tutorials/README.md); how-to guides at [`docs/how-to/`](../how-to/README.md).

Descriptions of what exists — never aspirations (`docs/dreams/`) and never BMAD
contracts (`_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`).

## Reference files

- `container-base-layer-convention.md` — base-tag pinning, multi-stage pixi-materialization, and `--mount=type=secret`-only credential rules shared by all four Containerfiles; guard test: `tests/packaging/test_containerfile_base_layer_convention.py`.
- `conda-forge-packaging-inventory-operations_prompt.md` — standalone re-run prompt the inventory runner must obey.
- `conda-forge-packaging-inventory-operations_replay.md` — replay / sync contract for that runner + prompt + curated config.
- `developer-guide.md` — recipe format examples, platform matrix, configuration reference (operational content is in the tutorials and how-to guides).
- `pixi-config-jfrog.example.toml` — JFrog pixi config example.
- `library-llms-full.md` — library catalog derived from `pixi.toml`; the detector `pixi run -e pyforge-guild llms-full-check` reports drift.
- `bmad-estate-llms-full.md` — generated picture of the BMAD estate: installed core/modules, skills by family, the suite roster with wielder + provisioning path, `bmad-*` pins, the marshal harness range, the release cadence (scribe Story 24.1, SCRIBE-CAP-32). Never hand-edited: regenerate with `pixi run -e pyforge-guild scribe catalog bmad-estate --write`; detector `pixi run -e pyforge-guild bmad-estate-check` (structured, prose exempt).
- `github-workflows.md` — generated inventory of `.github/workflows/*.yml` (name, triggers, gating, jobs). Regenerate with `pixi run -e pyforge-guild docs-github-workflows`.
- `test-charter.md` — the fleet's testing charter.
- `station-verify-commands.md` — generated verify-command lookup for PyForge stations, from each station's `marshal-policy.toml`. Regenerate with `pixi run -e pyforge-guild docs-station-verify`.
- `station-cheat-sheet.md` — generated lookup of each station's console script, package and environments.
- `environments.md` — generated list of every pixi environment and the features it composes.
- `detectors.md` — generated list of every detector `detectors` and `detectors-ci` can run.
- `skills-catalog.md` — generated list of every skill under `.agents/skills/`.
- `judgement-vocabulary.md` — what gate, verdict, finding and the other judging words mean, and their exit codes.
- `story-spec-flag-block.md` — the feature-flag block every story spec carries.
- `agent-instruction-notes.md` — the reason behind a rule of `AGENTS.md`, and the reference notes agents read on a trigger.
- `agents-md-on-trigger.md` — each rule of `AGENTS.md` in full, read when its trigger fires.
- `agent-memory-lifecycle.md` — the team-memory schema and the `scribe capture` promotion workflow.
- `herald-web-dashboard.md` — Herald's web dashboard: tabs, filters, states and the snapshot exporters.
- `herald-webhook-endpoint.md` — Herald's webhook: routes, auth, responses, payload rules and deduplication.
- `marshal-seed-findings.md` — every `marshal seed` finding and its remedy.
- `marshal-seed-managed-regions.md` — the managed-region contract `marshal seed` writes and refreshes.
- `sync-jira-github-workflow-templates/` — reusable GitHub Actions workflow templates for the Jira↔GitHub Projects sync.
