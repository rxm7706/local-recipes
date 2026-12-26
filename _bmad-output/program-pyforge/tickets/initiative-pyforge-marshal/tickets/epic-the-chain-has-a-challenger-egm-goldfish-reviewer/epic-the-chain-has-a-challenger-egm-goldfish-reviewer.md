---
type: epic
title: "The chain has a challenger — EGM goldfish reviewers behind six kill switches (CAP-298..CAP-303)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-298, MARSHL-CAP-299, MARSHL-CAP-300, MARSHL-CAP-301, MARSHL-CAP-302, MARSHL-CAP-303, MARSHL-REQ-240, MARSHL-REQ-241, MARSHL-REQ-242, MARSHL-REQ-243, MARSHL-REQ-244, MARSHL-REQ-245]
sources: []
companions: []
after: []
status: done
risk: low
---

# The chain has a challenger — EGM goldfish reviewers behind six kill switches (MARSHL-CAP-298..MARSHL-CAP-303)

## Description

Minted 2026-11-01 from `spec-pyforge-marshal` MARSHL-CAP-298..MARSHL-CAP-303 (its memlog, 2026-11-01; FR-240..FR-245) and the
station Dream's entry of the same date, *A stranger reads the chain: EGM goldfish as the fleet's challenger*. The
detectors count ids and hashes and never read; the `bmad-review` lenses read with `CLAUDE.md`, `AGENTS.md` and the
memory index already loaded, so a wrong idea the whole house shares is invisible to both. Google's Elephant-Goldfish
Model (`google/elephant-goldfish-model`, Apache-2.0, v0.1.0, a markdown-only Claude Code plugin; nine reviewer personas
with `omitClaudeMd: true` and `tools: [Read, Grep, Glob]`; every `SKILL.md` `disable-model-invocation: true`, so the
harness spawns the registered agents and never uses `Skill`) becomes the chain's challenger. Three run modes (ad hoc,
integrated, audit), all off by default, each hook behind its own `pyforge.marshal.egm_*` kill switch, reversible to
zero. Operator answers 2026-11-01: a fixed different model from the `model_cost_catalog`; plugin pin, no vendoring;
all five stages in v1; a red readiness report only reports in v1. **HARD boundaries:** the challenger never gates
(no CI failure, no ledger write, no `blocked` flip, no `status` move); a reviewer receives the target, the Spec's
`glossary.md`, the cited Dream entry and the stage's standard as absolute paths and never `AGENTS.md`, `CLAUDE.md`,
a memlog, a URL or session text; reports live under Tier 3 `implementation-artifacts/egm/`; `egm-bootstrap` is never
run on this repo; the initiative ticket is never hand-edited (memlog event, then the anchor-asserting script render, both
self-validate passes logged). The doctor advisory source, the steward estate pin row and the scribe
instruction-surface line are Kinship entries on those stations' Dreams, minted when their stories are reached.

## Outcome

Minted 2026-11-01 from `spec-pyforge-marshal` MARSHL-CAP-298..MARSHL-CAP-303 (its memlog, 2026-11-01; FR-240..FR-245) and the station Dream's entry of the same date, *A stranger reads the chain: EGM goldfish as the fleet's challenger*.

## Requirements

- MARSHL-CAP-298: `marshal factory challenge` runs a fresh-context review of one chain artifact
- MARSHL-CAP-299: the `[challenge]` policy block is the one configuration of the challenger, and absent means off
- MARSHL-CAP-300: dispatch asks the challenger whether a story spec is ready before the dev session starts
- MARSHL-CAP-301: the drift stage reads an epic's code against its Spec at retro time
- MARSHL-CAP-302: one audit sweep says where the fleet stands
- MARSHL-CAP-303: an accepted finding travels the chain's only write path
- MARSHL-REQ-240 (FR-240): `marshal factory challenge` shall run a fresh-context review of one chain artifact, for one stage of mint, decompose, readiness, drift or rules ← MARSHL-CAP-298
- MARSHL-REQ-241 (FR-241): `marshal-policy.toml` shall accept a `[challenge]` block that configures the challenger, and an absent block means off ← MARSHL-CAP-299
- MARSHL-REQ-242 (FR-242): WHEN `[challenge].stages` includes `readiness`, `marshal factory dispatch` shall run the `readiness` stage on the Story's plan before the dev session starts ← MARSHL-CAP-300
- MARSHL-REQ-243 (FR-243): `marshal factory challenge --stage drift --epic <n>` shall read an epic's code against its Spec at retro time ← MARSHL-CAP-301
- MARSHL-REQ-244 (FR-244): `marshal factory challenge --audit` shall report in one sweep where the fleet stands ← MARSHL-CAP-302
- MARSHL-REQ-245 (FR-245): `marshal factory challenge resolve` shall carry an accepted finding along the chain's only write path ← MARSHL-CAP-303

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-298, MARSHL-CAP-299, MARSHL-CAP-300, MARSHL-CAP-301, MARSHL-CAP-302, MARSHL-CAP-303 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
