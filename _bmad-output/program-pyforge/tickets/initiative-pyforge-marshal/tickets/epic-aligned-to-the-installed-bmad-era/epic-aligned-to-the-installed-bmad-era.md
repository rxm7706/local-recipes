---
type: epic
title: "Aligned to the installed BMAD era"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-39, MARSHL-CAP-33, MARSHL-CAP-34, MARSHL-CAP-35, MARSHL-CAP-36, MARSHL-CAP-38]
sources: []
companions: []
after: []
status: done
risk: low
---

# Aligned to the installed BMAD era

## Description

**Goal:** decomposes `spec-bmad-611-era-alignment` CAP-1..7 (Spec landed 2026-08-22 from
`docs/dreams/bmad-611-era-alignment.md`; `alignment-inventory.md` carries the verified
findings each story closes, `horizon-watches.md` the named watch-don't-build triggers).
The 2026-08-21/22 upgrade made the stack RUN current; this epic makes the fleet BE
current — and guards it. **HARD boundaries carried from the Spec:** never adopt what
upstream is removing (no stories.yaml / folder+id / `{spec-folder}/stories/`), HOLD the
AGENTS.md managed block, watch-don't-build the TOML cutover and bmad-ticket tree, exact
TOML scalar types in policy work, `[dev] skill = "bmad-dev-auto"` stays, shims stay
installed until 25.1's guard is green.

## Outcome

Goal: decomposes `spec-bmad-611-era-alignment` CAP-1..7 (Spec landed 2026-08-22 from `docs/dreams/bmad-611-era-alignment.md`; `alignment-inventory.md` carries the verified findings each story closes, `horizon-watches.md` the named watch-don't-build triggers).

## Requirements

- MARSHL-CAP-39: Living factory docs re-grounded, with a named owner
- MARSHL-CAP-33: A meta-test shall red any reintroduction of a retired skill ID into live docs, seed templates, memory or code
- MARSHL-CAP-34: `.claude/skills/bmad-loop-{setup,resolve,sweep}` shall match the installed package's canon in `bmad_loop/data/skills/`
- MARSHL-CAP-35: Every spec folder shall accept a 6.11 `bmad-spec` update
- MARSHL-CAP-36: Marshal shall make the five bmad-loop 0.10 and 0.11 knobs governable through the AD-16 defaults-to-flags chain
- MARSHL-CAP-38: Marshal shall carry a hand-driven build-auto run's spec-frontmatter `deferred:` list to the tracked ledger without a human relay

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-39 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 25` (ledger key `epic-25`: done).
- Dropped: Story 25.3, `25-3-every-spec-folder-accepts-a-6-11-bmad-spec-update`. Operator ruling 2026-12-27: retire only this Story as spent one-time work. MARSHL-CAP-35 stays, and Story 25.8 now covers it.
