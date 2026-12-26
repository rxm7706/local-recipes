---
type: epic
title: "`marshal seed` lays the knowledge-pack pattern (MARSHL-CAP-315)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-315, MARSHL-REQ-271]
sources: [docs/dreams/pyforge-marshal.md]
companions: []
after: []
risk: medium
refined: true
---

# `marshal seed` lays the knowledge-pack pattern (MARSHL-CAP-315)

## Description

Minted 2026-12-25 from the station Dream's entry of that date, "`marshal seed` lays the knowledge-pack pattern, and a spike reads the plugin version the challenge command pins". The operator ruled that another repository adopts the knowledge-pack pattern through the Skills CLI and `marshal seed`. The seed's manifest holds nothing about knowledge packs. This epic adds a registry and a template pack the seed lays once, and the check and the runbook it keeps current.

## Outcome

A repository adopted with `marshal seed` is told of `pyforge-knowledge-packs` and the command that lays its first pack, with no file copied by hand.

## Requirements

- MARSHL-CAP-315: `marshal seed` shall verify `pyforge-knowledge-packs` without installing it, tell an adopter its first command, and lay no registry, template, check or runbook
- MARSHL-REQ-271 (FR-271): `marshal seed` shall verify `pyforge-knowledge-packs` without installing it, tell an adopter its first command, and lay no registry, template, check or runbook ← MARSHL-CAP-315

## Done when

- Story 143.1 is done and MARSHL-CAP-315 holds.

## Boundaries

- Non-goal: laying a pack of this estate's. A pack is taken with the Skills CLI.
- Non-goal: the pattern's own files; they are scribe's (Epics 50 and 51 of scribe's initiative).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, MARSHL-CAP-315
- dream — docs/dreams/pyforge-marshal.md, 2026-12-25
