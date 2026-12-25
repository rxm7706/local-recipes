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

`marshal seed` lays a registry with one draft row and the template pack that row names, which the adopter then owns, and the currency check and the runbook, which it keeps current. Builds after scribe Stories 50.2, 51.2 and 54.1, which bring what it lays.

## Requirements

- **MARSHL-CAP-315 — manifest:** The seed's manifest shall name four artifacts: a registry, the currency check, the runbook and a template pack.
- **MARSHL-CAP-315 — registry row:** The registry the seed lays shall hold one row, for the template pack.
- **MARSHL-CAP-315 — laid check:** WHEN the four artifacts are laid, the laid check shall exit 0 in the adopted repository.
- **MARSHL-CAP-315 — adopt:** WHILE the flag is on, WHEN `marshal seed adopt` applies, it shall lay the four artifacts and record them in the state file.
- **MARSHL-CAP-315 — missing:** IF one of the four is missing in an adopted repository, THEN `marshal seed check` shall report it by its artifact id.
- **MARSHL-CAP-315 — changed:** IF the check or the runbook was edited in an adopted repository, THEN `marshal seed check` shall report it as changed.
- **MARSHL-CAP-315 — update:** WHEN the model version moves, `marshal seed update` shall bring the check and the runbook to it.
- **MARSHL-CAP-315 — no estate pack:** The seed shall lay no pack of this estate's.
- **MARSHL-CAP-315 — template pack:** The template pack shall be a draft that passes the pack standard and holds no knowledge of a tool.
- **MARSHL-CAP-315 — one template:** IF the seed's template pack differs from `scripts/knowledge_pack_template/`, THEN a marshal meta-test shall fail and name the file.
- **MARSHL-CAP-315 — links:** The adoption how-to shall give the step that links the template pack into each harness's skill folder.
- **MARSHL-CAP-315 — flag off:** WHILE the flag is off, the seed shall neither lay nor report the four artifacts.
- **MARSHL-CAP-315 — how-to:** The adoption how-to shall say how an adopted repository adds a pack and how it takes one with the Skills CLI.
- **MARSHL-CAP-315 — the adopter's files:** The seed shall lay the registry and the template pack once and report no edit to them.
- **MARSHL-CAP-315 — a folder of files:** The seed shall lay the template pack as a folder of several files.

## Invariants & Boundaries

- Must not change: the state file's shape; what the seed does with its other artifacts.
- Builds after scribe Stories 50.2, 51.2 and 54.1, which bring the files the seed lays.
- The seed has no primitive that makes a link (`seed/fs.py`), so the how-to gives the step.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| adopt | a scratch repository, the flag on, an applying adopt | the four artifacts are laid; `marshal seed check` exits 0 | `src/shared/packages/pyforge-marshal/tests/unit/test_seed_knowledge_packs.py` (new) |
| missing or changed | the same repository with one artifact removed, then the check edited, then the registry edited | the first two are named; the edit to the registry is not | the same file |
| flag off | a scratch repository, the flag off | none of the four is laid or reported | the same file |
| laid check | the scratch repository after the adopt | the laid currency check exits 0 and lists the template pack as a draft | the same file |
| update | the same repository, the model version moved | `marshal seed update` brings the check and the runbook to it and leaves the registry and the template pack | the same file |
| what is laid | the laid tree | no pack of this estate's; the template pack is a folder of several files and passes the pack standard as a draft | the same file |
| one template | the seed's template with one file changed | the meta-test fails and names the file | marshal's `tests/meta` |
| how-to | the adoption how-to as landed | it says how to add a pack, how to take one with the Skills CLI and how to link the template | a search in the Story's proof |
| red first | the tests with the manifest entries removed | fail | shown in the Story's proof before the build |

Verify: on a scratch repository an applying `marshal seed adopt` lays the four artifacts, `marshal seed check` exits 0 and the laid currency check exits 0; with one removed, or the check or the runbook edited, it names that artifact; an edit to the registry is not reported; marshal's seed tests fail with the manifest entries removed

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-seed-lays-the-knowledge-pack-pattern/epic-marshal-seed-lays-the-knowledge-pack-pattern.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md, MARSHL-CAP-315
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, scribe:AD-10
- dream — docs/dreams/pyforge-marshal.md, 2026-12-25

## Notes

- Assumption: the flag's key is the lead's proposal. It is registered in the four places `docs/reference/story-spec-flag-block.md` names.
- Unknown: how does the seed lay a folder of several files, and a whole file it does not render? Its manifest has no such kind today (review of 2026-12-25).
- Unknown: have scribe Stories 50.2, 51.2 and 54.1 landed? They bring what the seed lays. The lead removes this line, and the entry's `unknown`, once it has.
- Unknown: does the knowledge-packs product's Spec keep this Story as written? It describes tooling that product would hold, and the operator ruled on 2026-12-25: 'Hold until product Spec (Recommended)'. The lead removes this line, and the question on the entry, when that Spec says what this Story becomes.
