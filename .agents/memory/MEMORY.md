# Team Memory Index

Checked-in team memory (`.agents/memory/`), written with the `scribe` CLI. This index lists hubs: open
a hub with `pixi run -e pyforge-guild scribe hub <name>` when its trigger fires; the listing is derived
from the records, one line each. `pixi run -e pyforge-guild scribe recall "…" --mode memory` searches every record. Capture one
reusable rule per record, under its topic's hub, and always name the rule (`--description` is optional to
the CLI, never to you)
(`scribe capture --type … --text … --description "<rule>" --hub <name> --enforcement "<detector|hook|prose> — <enforcer>"`, default `prose` for feedback); a landing receipt or a "traps met" episode is not a record. Schema, the two tiers and pruning: `README.md`.

## Feedback

- [Spec-surface stamps](hubs/spec-surface.md) — before a scoped stamp, or when spec-surface-check reports drift
- [Chain and planning detectors](hubs/chain-planning.md) — writing a memlog line or minting a CAP, Epic or Story
- [Docs pages and the docs site](hubs/docs-pages.md) — touching a file a docs page cites, a generated page, or the Astro site
- [pixi environments and the lock](hubs/pixi-envs.md) — editing pixi.toml, pixi.lock or package deps; moving pixi, Python or nodejs
- [CI workflows](hubs/ci-workflows.md) — editing a workflow or reading a CI run's timing
- [CI shards and durations files](hubs/ci-sharding-durations.md) — sharding a CI suite or writing tests/durations/*.json
- [Local pr-preflight](hubs/preflight-gates.md) — running, reading or changing the local pr-preflight
- [Landing and the sprint ledger](hubs/landing-ledger.md) — merging a story PR, landing a dispatch, or moving Tier-3 feeds
- [Git, worktrees and the session hook](hubs/git-worktree-hooks.md) — committing, merging or deleting branches under the session hook
- [Station contracts and their meta-tests](hubs/station-contracts.md) — adding or renaming a station command, exit code, flag or output
- [Writing and debugging tests](hubs/test-design.md) — writing a test, or one that is red in only one environment
- [Measuring and speeding up code](hubs/perf-measurement.md) — profiling, benchmarking or speeding up code or a suite
- [Deploy, platform and secret scans](hubs/deploy-platform-security.md) — NKP on kind, secret patterns and redaction, or Langflow platform tests
- [Skills, BMAD and lint tooling](hubs/skills-tooling.md) — skill rebuilds, a BMAD upgrade or a BMAD v7 name, a conda-forge retro, a claim about rattler-build, pixi or conda-smithy, Kedro, Kedro-Viz, Vizro or an EGM review, or ruff/mypy by hand
- [Orchestration: sessions, subagents and briefs](hubs/orchestration.md) — briefing, starting or coordinating another session or subagent, or acting on its report
- [General feedback](hubs/feedback.md) — no topic hub above fits

## Project

- [Operator inbox and rulings](hubs/project.md) — work touches an operator-owned act, an open operator ask or a standing ruling

## Reference

- [Reference](hubs/reference.md) — checking a loop run's liveness (fleet-landing-pass-liveness), recovering an escalation, editing a BMAD skill
