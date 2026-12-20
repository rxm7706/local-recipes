---
type: epic
title: "The preflight and a PR's CI answer within a measured budget, and a station suite runs once (spec-pyforge-steward CAP-175 / FR-49)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-154, STEWRD-CAP-159, STEWRD-CAP-166, STEWRD-CAP-174, STEWRD-CAP-175, STEWRD-REQ-48]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# The preflight and a PR's CI answer within a measured budget, and a station suite runs once (spec-pyforge-steward STEWRD-CAP-175 / FR-49)

## Description

Minted 2026-10-27 from the station Dream's Realization-log entry of the same date (the preflight answers in eleven minutes, a PR's CI in thirteen) and the operator's four rulings on it. Measured 2026-10-27 from every worktree's `.steward/preflight-runs.jsonl` (132 runs) and the Actions API: a full `pr-preflight` is 670 s at the median and 1950 s at worst (Epic 71 had it under a minute); one PR head is 12–13 min of wall and ~126 runner-minutes; `pyforge-steward-test` runs serial at 698 s (19 s on 2026-09-27); coverage gates re-run every touched suite; image builds cost ~1400 runner-s per PR; detectors run serially in CI; and five recent PRs each ran 8–10 of the 10 suite jobs because Story 98.1's arrays are what each suite's tests read. Rulings: (D1) image builds and the CFE regression net leave the PR path for push-to-main plus the nightly canary, the PR keeps the CFE `tests/meta`; (D2) coverage gates merge into the station test job and `coverage-gates.yml` retires; (D3) `preflight-budget` stays warn-only; (D4) fan-out shrinks by splitting live-tree readers from package suites, never by narrowing the arrays. Doctor (`detectors-ci`'s hygiene and chain-currency sources, `pyforge-doctor-test`'s pinned workers), herald, mason (`test-ci`), atlas, scribe and warden take their halves on their own chains and cite the story here they serve. **HARD boundaries:** a lane is skipped only where CI's own rule skips it; verdicts are read from exit codes, never through a pipe; `PYFORGE_PREFLIGHT_SKIP=1` stays the one journaled opt-out; the not-covered list (container, atlas's Chromium/DuckDB/WASM, herald's browser check, scribe's Postgres) does not grow; no test is deleted, skipped or re-marked to meet a budget; a `pixi.toml` edit regenerates `environment.yaml` in the same PR; the CFE suite task changes only through the `conda-forge-expert` skill and its retro; `SPEC.md` is never hand-edited; the station-tests arrays are never narrowed by hand (Story 98.1, rulings 2026-10-12); nothing is paused, disabled or set `continue-on-error`.

Amended 2026-10-27 (later the same day) from the Dream's second entry of the day — the wall is the lanes the waves did not touch (a shared-surface head 764 s and 94 runner-minutes after Waves 1–2; a memory-only head 347 s on an ungated image build; the repository is public, so minutes are free and the wall is the only cost): Stories 117.10–117.12 add sharded station jobs with an N-way gate merge, a shallow `changes` gate and shallow coverage diffs, and the platform suite under xdist. 117.6 and 117.8 (D1) come first in the build order.

## Outcome

Minted 2026-10-27 from the station Dream's Realization-log entry of the same date (the preflight answers in eleven minutes, a PR's CI in thirteen) and the operator's four rulings on it.

## Requirements

- STEWRD-CAP-154: `.pre-commit-config.yaml` shall carry a `commit-msg` hook that refuses `Co-Authored-By:` and AI-attribution trailers and a `pre-push` hook that runs `pr-preflight`.
- STEWRD-CAP-159: `pr-preflight` shall run the lanes CI's own rules select for the branch's diff, concurrently, and answer in under a minute.
- STEWRD-CAP-166: `docs/governance/ci-surfaces.yaml` shall declare every GitHub Actions surface and its local twin with its switch, switch class and owner.
- STEWRD-CAP-174: The `test` job in `platform-ci.yml` shall install Playwright Chromium for the herald viewer check and pull apt packages only when it fails to launch.
- STEWRD-CAP-175: Every pytest lane the preflight and CI run shall go under `pytest-xdist` where its tests allow, the serial remainder running alone after it.
- CORE-CAP-8: The conformance suite, the whole `pyforge-core` `tests/` tree, shall run on every PR that touches the shared surface or any `pyforge-*` package
- SCRIBE-CAP-36: Team memory shall hold a two-tier index, one `MEMORY.md` line per hub and one hub line per record, never a landing receipt.
- STEWRD-REQ-48 (FR-49): The preflight and a PR's CI shall answer within a measured budget, running each station suite once as its package-local and live-tree halves. ← STEWRD-CAP-175

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-154, STEWRD-CAP-159, STEWRD-CAP-166, STEWRD-CAP-174, STEWRD-CAP-175 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 117` (ledger key `epic-117`: in-progress).
- Decision: 2026-12-19 (steward Story 166.2, `tickets.py status` `undeclared_after` and `order_conflict`): Stories of this Epic wait on Stories of Epics 13, 63, 66, 71, 98, 101, 103, 124, 131, 136, 153, 157, so this Epic declares each wait in `after` in the initiative's `tickets.toml` and its table moves after theirs: the build order puts the Epics a Story waits on first. No id changes.
