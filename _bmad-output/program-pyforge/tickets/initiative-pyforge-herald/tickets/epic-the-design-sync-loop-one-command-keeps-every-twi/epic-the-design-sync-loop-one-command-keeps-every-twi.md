---
type: epic
title: "The Design sync loop — one command keeps every twin and its family true (spec-design-sync-loop)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-33, HERALD-CAP-35, HERALD-CAP-36]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Design sync loop — one command keeps every twin and its family true (spec-design-sync-loop)

## Description

**Spec binding.** `spec-design-sync-loop` CAP-1..8 (herald; Dream `docs/dreams/design-sync-loop.md`,
`specified` 2026-09-14). Minted the afternoon the second manual HERALD-CAP-34 sweep landed (PR #1361) from the
operator's four requirements and four rulings, all recorded on the Dream: presentations *and* design
systems in scope, two retired projects excluded by name; **Design wins, then the ledger re-applies**;
PowerPoints both ways per deck (Marp-derived default, `.potx`-filled where declared); the dossier site
extended with a family page per deck, run on demand from a session.

**Re-scoped the same evening (operator, "duplicate functionality between Herald's epics and stories")
from eight stories to six.** Read against the code, four of the first eight re-described verbs the
kernel already ships or stories Epic 21 already holds: `herald deck pull` *is* Design-wins (etag
short-circuit, otherwise Design's bytes overwrite local, never a merge) and `herald deck watch` is its
continuous form; `herald deck push` already pushes the standalone poster changed-only by content hash;
`deck-facts --refresh` over every marked surface is Story 21.3. So: **23.3 and 23.4 are folded** (holes
kept, not renumbered — the repo's "reserved hole" precedent) — 23.3's `--all` sweep and overwritten-edit
report live in 23.8, 23.4's override report is an AC on 21.3; **23.5 narrows** to the `.potx` path and
the derived-file stamps (the Marp path is 21.5); **23.6 narrows** to what `deck push` lacks — the binary
PPTX push Story 5.1 deferred and the read-back proof as a verb. Every remaining story is a delta over
something that exists, named in its Given. **HARD boundaries (Spec constraints):** git is the archive
of record and the source of facts — `facts.yaml` is never pulled; binds-never-re-mints — the loop
*calls* `deck-facts`, `deck-export`, `deck-trio`, the kernel's bridge verbs, DesignSync and
`docsite/build.py`; one Pages deployment; session-run and therefore idempotent; measure the artifact,
never the container; exclusions by name with a reason, never by heuristic. **Order:** 21.1 → 21.2 →
21.3 first (tooling, serial); then 23.1 ∥ 23.2 beside 21.5; then 23.5 / 23.6 / 23.7; 23.8 last — its
first real run over the ten *is* Story 21.4.

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 23` (ledger key `epic-23`: done).
