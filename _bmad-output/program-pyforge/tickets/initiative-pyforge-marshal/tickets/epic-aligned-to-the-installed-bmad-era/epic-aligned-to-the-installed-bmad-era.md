---
type: epic
title: "Aligned to the installed BMAD era"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-39, MARSHL-CAP-33, MARSHL-CAP-34, MARSHL-CAP-36, MARSHL-CAP-38, MARSHL-CAP-43]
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
current — and guards it.

## Outcome

Goal: decomposes `spec-bmad-611-era-alignment` CAP-1..7 (Spec landed 2026-08-22 from `docs/dreams/bmad-611-era-alignment.md`; `alignment-inventory.md` carries the verified findings each story closes, `horizon-watches.md` the named watch-don't-build triggers).

## Requirements

- MARSHL-CAP-39: Living factory docs re-grounded, with a named owner
- MARSHL-CAP-33: A meta-test shall red any reintroduction of a retired skill ID into live docs, seed templates, memory or code
- MARSHL-CAP-34: `.claude/skills/bmad-loop-{setup,resolve,sweep}` shall match the installed package's canon in `bmad_loop/data/skills/`
- MARSHL-CAP-36: Marshal shall make the five bmad-loop 0.10 and 0.11 knobs governable through the AD-16 defaults-to-flags chain
- MARSHL-CAP-38: Marshal shall carry a hand-driven build's plan-frontmatter `deferred:` list to the initiative's deferred-work ledger without a human relay
- MARSHL-CAP-43: Marshal shall refresh `.claude/skills/bmad-loop-setup` and add a meta-test that diffs the three repo skills against the installed `bmad_loop/data/skills`

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-39, MARSHL-CAP-43 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
