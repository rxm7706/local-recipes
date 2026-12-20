---
type: epic
title: "Scribe in effect — the compile runs on a schedule the estate owns"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-6, SCRIBE-CAP-7, SCRIBE-CAP-8, SCRIBE-CAP-11, SCRIBE-CAP-14, SCRIBE-CAP-15]
sources: []
companions: []
after: []
status: done
risk: low
---

# Scribe in effect — the compile runs on a schedule the estate owns

## Description

**Spec binding.** The scribe satellite of the **realization gate** — a capability is in effect
when its named success criterion is exercised in the running estate, not when its story merges
(`spec-pyforge-unifying-strategy`; fleet-readiness decision batch 2026-09-09, row **C6**).
Scribe is the healthiest station in that pass — 19/19 stories `done` and the code behind them
real — and it has exactly one capability that is built and not in effect: **nothing triggers the
compile.** `.claude/data/pyforge-scribe/graph.json` was last written 2026-08-27, `graph compile
--nightly` is unattended-safe and `flock -n`-safe, and the documented trigger is an opt-in
operator `crontab` line nobody installed. `spec-pyforge-scribe`'s own success signal asks for
"nightly compile completes unattended across at least 4 consecutive scheduled runs" — today that
is unverifiable, because there are no scheduled runs. Steward **Epic 49** carries one index row
pointing here. **HARD boundaries:** no new capability is built — Story 3.3 already shipped the
bounds, the lock and the unattended mode; **never a GitHub Actions workflow** (the runbook's
standing reason holds: a GitHub-hosted runner has none of the three surfaces — this checkout's
`.claude/memory/`, the per-user `~/.claude/projects/<encoded-repo>/*.jsonl` transcripts, and the
gitignored graph store — so a scheduled workflow would faithfully compile an empty machine every
night and prove nothing); the graph stays a derived artifact, never a source of record.

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 8` (ledger key `epic-8`: done).
