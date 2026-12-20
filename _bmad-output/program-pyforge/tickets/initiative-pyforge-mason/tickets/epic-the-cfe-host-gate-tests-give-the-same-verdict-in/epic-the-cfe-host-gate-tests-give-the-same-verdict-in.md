---
type: epic
title: "The CFE host-gate tests give the same verdict in any developer shell (spec-pyforge-mason CAP-34)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-34, MASON-REQ-56]
sources: []
companions: []
after: []
status: done
risk: low
---

# The CFE host-gate tests give the same verdict in any developer shell (spec-pyforge-mason MASON-CAP-34)

## Description

Minted 2026-09-29 from the station Dream's entry of the same name and the operator's ruling of that day. A local
`pr-preflight` failed one CFE test that CI passed, because the credential host gate derives its allowlist from every
`*_BASE_URL` var the shell exports, and a Claude Code shell exports `ANTHROPIC_BASE_URL`. The fix was already implemented
(CFE v8.91.1, PR #1669) when the operator ruled that it take the whole chain before it merges, so the epic's one story
is minted at `done` and lands with this chain. **HARD boundaries:**
- The story goes through `conda-forge-expert` (Rule 1).
- Its code, tests, `CHANGELOG.md` entry and version carriers land in one `retro(cfe):` commit (Rule 2; the Story 16.3
  and 22.2 path).
- It changes no runtime behaviour: `_http.py` and `inventory_channel.py` are untouched.
- It touches no `src/shared/packages/pyforge-mason/`, `pixi.toml`, `pixi.lock` or `recipes/**` file.
- 24.1 is a fix and carries no flag (`spec-feature-flag-governance` FTFLAG-CAP-1, Q1).

## Outcome

Minted 2026-09-29 from the station Dream's entry of the same name and the operator's ruling of that day.

## Requirements

- MASON-CAP-34: The CFE host-gate tests give the same verdict in any developer shell
- MASON-REQ-56 (FR-56): The CFE host-gate tests shall give the same verdict whichever mirror or tool environment variables a developer's shell exports. ← MASON-CAP-34

## Done when

- Every story of this epic is done and requirements MASON-CAP-34 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 24` (ledger key `epic-24`: done).
