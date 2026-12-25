---
id: 1
type: story
title: "an adopted repository gets the knowledge-pack pattern"
parent: epic-marshal-seed-lays-the-knowledge-pack-pattern
covers: [MARSHL-CAP-315, MARSHL-REQ-271]
after: []
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.marshal.seed_knowledge_packs
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "marshal seed lays and checks the artifacts of its manifest as before; the four knowledge-pack artifacts are neither laid nor reported"
  cleanup: "90 days after the flag is ON in every environment (Q4); marshal files the removal story"
---

# an adopted repository gets the knowledge-pack pattern

## Description

`marshal seed` lays an empty registry, the currency check, the runbook and one template pack in an adopted repository, and `marshal seed check` reports each one that is missing or changed. Builds after scribe Stories 50.2 and 51.2, which bring what it lays.

## Requirements

- **MARSHL-CAP-315 — manifest:** The seed's manifest shall name four artifacts: an empty registry, the currency check, the runbook and a template pack.
- **MARSHL-CAP-315 — adopt:** WHILE the flag is on, WHEN `marshal seed adopt` applies, it shall lay the four artifacts and record them in the state file.
- **MARSHL-CAP-315 — missing:** IF one of the four is missing in an adopted repository, THEN `marshal seed check` shall report it by its artifact id.
- **MARSHL-CAP-315 — changed:** IF one of the four was edited in an adopted repository, THEN `marshal seed check` shall report it as changed.
- **MARSHL-CAP-315 — update:** WHEN the model version moves, `marshal seed update` shall bring the four artifacts to it as it brings the others.
- **MARSHL-CAP-315 — no estate pack:** The seed shall lay no pack of this estate's.
- **MARSHL-CAP-315 — template pack:** The template pack shall pass the pack standard and hold no knowledge of a tool.
- **MARSHL-CAP-315 — flag off:** WHILE the flag is off, the seed shall neither lay nor report the four artifacts.
- **MARSHL-CAP-315 — how-to:** The adoption how-to shall say how an adopted repository adds a pack and how it takes one with the Skills CLI.

## Invariants & Boundaries

- Must not change: the state file's shape; what the seed does with its other artifacts.
- Builds after scribe Stories 50.2 and 51.2, which bring the files the seed lays.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| adopt | a scratch repository, the flag on, an applying adopt | the four artifacts are laid; `marshal seed check` exits 0 | `src/shared/packages/pyforge-marshal/tests/unit/test_seed_knowledge_packs.py` (new) |
| missing or changed | the same repository with one artifact removed, then one edited | `marshal seed check` names that artifact | the same file |
| flag off | a scratch repository, the flag off | none of the four is laid or reported | the same file |
| red first | the tests with the manifest entries removed | fail | shown in the Story's proof before the build |

Verify: on a scratch repository an applying `marshal seed adopt` lays the four artifacts and `marshal seed check` exits 0; with one removed or edited it names that artifact; marshal's seed tests fail with the manifest entries removed

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-seed-lays-the-knowledge-pack-pattern/epic-marshal-seed-lays-the-knowledge-pack-pattern.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md, MARSHL-CAP-315
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, scribe:AD-10
- dream — docs/dreams/pyforge-marshal.md, 2026-12-25

## Notes

- Assumption: the flag's key is the lead's proposal. It is registered in the four places `docs/reference/story-spec-flag-block.md` names.
