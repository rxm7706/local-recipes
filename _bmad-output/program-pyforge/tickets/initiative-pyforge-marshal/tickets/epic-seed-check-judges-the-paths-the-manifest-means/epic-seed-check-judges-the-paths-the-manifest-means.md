---
type: epic
title: "Seed check judges the paths the manifest means (spec-pyforge-marshal CAP-279)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-279, MARSHL-REQ-225]
sources: []
companions: []
after: []
status: done
risk: low
---

# Seed check judges the paths the manifest means (spec-pyforge-marshal MARSHL-CAP-279)

## Description

Minted 2026-09-28 (evening) from the station Dream's entry of the same name. `marshal seed check --json` exits 1 on this
repository: five HARD `artifact-missing` findings are the manifest's own unrendered placeholders (`docs/dreams/{{ slug }}.md`,
`_bmad-output/projects/{{ slug }}/…`, `presentations/{{ slug }}/`) and a sixth is the literal glob `.claude/skills/**`, while all
eight projects carry every rendered path. Only `seed init` renders `{{ slug }}` (Story 10.7 named the gap for `check`). A new
epic because Epic 10 is `done`. **HARD boundaries:** no new state key (the schema has no `slug`, by decision); no repository is
exempted by name — this repository stays SC-02's oracle (Story 12.2); `init`'s behaviour is unchanged; a truly absent rendered
path stays HARD. **Amended 2026-09-28 (operator ruling):** `.bmad-loop/policy.toml` is required in loop homes only, never on a
primary checkout — this repository is the seed's home, not a loop home — and the manifest entry carries that scope
(`required_in: loop-home`), so the check on this repository can pass honestly; a loop home still owes the file.

## Outcome

Minted 2026-09-28 (evening) from the station Dream's entry of the same name.

## Requirements

- MARSHL-CAP-279: `marshal seed check` judges the paths the manifest means, never its unrendered placeholders
- MARSHL-REQ-225 (FR-225): `seed check` shall render `{{ slug }}` with the project it already resolves, so it judges the paths the manifest means ← MARSHL-CAP-279

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-279 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 70` (ledger key `epic-70`: done).
