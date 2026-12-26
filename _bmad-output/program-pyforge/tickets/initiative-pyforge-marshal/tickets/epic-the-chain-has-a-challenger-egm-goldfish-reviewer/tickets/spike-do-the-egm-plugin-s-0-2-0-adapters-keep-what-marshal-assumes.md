---
id: 20
type: spike
title: "do the EGM plugin's 0.2.0 adapters keep what marshal assumes"
parent: epic-the-chain-has-a-challenger-egm-goldfish-reviewer
covers: [MARSHL-CAP-298]
after: []
refined: true
hitl: true
risk: low
surface: ["docs/dreams/pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md"]
---

# do the EGM plugin's 0.2.0 adapters keep what marshal assumes

## Description

`EGM_PLUGIN_VERSION` in `core/challenge.py` is marshal's default pin for the challenge command and reads "0.1.0"; the plugin installed is 0.2.0. Marshal's ticket assumes the plugin's adapters for pinned versions only. The spike reads the 0.2.0 adapters against those assumptions and puts the move of the pin to the operator. No ticket waits on the answer.

## Approach

1. List what marshal assumes of the plugin's Claude adapters, from the Assumption line of marshal's initiative ticket and `core/challenge.py`.
2. Read the adapters of the installed plugin at the commit `.claude/settings.json` pins, and say for each assumption whether it holds.
3. List what a move of the pin to 0.2.0 would change: the constant, each project's `[challenge]` block, the installs that still hold 0.1.0.
4. Time box: one session. The spike changes no code and starts no challenge run.

## Acceptance Criteria

1. **The assumptions:** each thing marshal assumes of an adapter is listed with where it is written.
   Verify: a dated entry on `docs/dreams/pyforge-marshal.md`.
2. **What 0.2.0 does:** for each assumption the entry says whether the 0.2.0 adapters keep it, with the file read.
   Verify: the same entry.
3. **What a move changes:** the entry lists the constant, the config blocks and the installs a move would touch.
   Verify: the same entry.
4. **The operator's decision:** the entry puts the move of the pin to the operator and records the answer in the operator's words.
   Verify: the entry's ruling line; no constant moves in this spike.

Verify: the station Dream holds a dated entry with each assumption, what the 0.2.0 adapters do, and the operator's ruling on the pin

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-chain-has-a-challenger-egm-goldfish-reviewer/epic-the-chain-has-a-challenger-egm-goldfish-reviewer.md
- dream — docs/dreams/pyforge-marshal.md, 2026-12-25

## Notes

- Decision: entered on 2026-12-25 as a bug; the review of that day found the constant to be a pin, and the operator ruled 'Make it a spike (Recommended)'.
