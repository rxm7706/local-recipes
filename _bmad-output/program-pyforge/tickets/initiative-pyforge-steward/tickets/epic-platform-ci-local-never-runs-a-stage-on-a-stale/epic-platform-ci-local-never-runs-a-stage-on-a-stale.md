---
type: epic
title: "`platform-ci-local` never runs a stage on a stale env (fix under CAP-152)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-152]
sources: []
companions: []
after: []
status: done
risk: low
---

# `platform-ci-local` never runs a stage on a stale env (fix under STEWRD-CAP-152)

## Description

Minted 2026-10-11 from the station Dream's entry of that date (platform-ci-local syncs a stale env) and the operator's
ask "Do this task here: Make platform-ci-local sync a stale env". `scripts/platform-ci-local.sh` takes its tools from the
checkout's `platform-ci-test`, `platform-dev` and `pyforge-warden` envs, and installs one only when its `bin/python` is
missing. A worktree whose envs predate a `pixi.lock` change merged from `main` therefore runs its stages, and marshal's
cross-surface check, on the old envs; steward 91.1's verification failed 15 platform tests that way on 2026-10-11. A
defect against STEWRD-CAP-152 (Stories 63.6, 63.7, 89.1), so no CAP is minted; a new epic because Epics 63 and 89 are `done`.
**HARD boundaries:**
- The fix lives in `scripts/platform-ci-local.sh` and steward's tests. Marshal's command, `pixi.toml` and `pixi.lock` do
  not change.
- `pixi install --frozen` only: never `pixi update`, `pixi add`, `pixi lock`, `--locked` or an install that may write
  `pixi.lock`.
- Stories 63.7's and 89.1's lock, reclaim, port refusal, stage flags, step names, overrides and exit codes stay. Their
  tests keep every test function and assertion; only the shared stub-root helper gains a `pixi` stand-in.

## Outcome

Minted 2026-10-11 from the station Dream's entry of that date (platform-ci-local syncs a stale env) and the operator's ask "Do this task here: Make platform-ci-local sync a stale env".

## Requirements

- STEWRD-CAP-152: no station code assumes the `local-recipes` environment at runtime

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-152 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 96` (ledger key `epic-96`: done).
