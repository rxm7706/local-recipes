---
id: 8
type: story
title: "the closed list of flag exemptions holds a value for a product that stands alone"
parent: epic-three-guild-rules-hold-for-work-built-under-bmad-v7
after: []
refined: false
hitl: false
risk: low
flag-exempt: flag-infrastructure   # the flag rule's closed list of exemptions, and its tests
---

# the closed list of flag exemptions holds a value for a product that stands alone

## Description

The roster's `flag_exemptions` gains a seventh value, `standalone-product`: the Story builds a product that stands alone and is switched by a flag of its own (operator ruling 58 of `docs/dreams/pyforge-pipeline-workbench.md`; FTFLAG-CAP-1). The roster's comment gives its meaning beside the list, as it does for the sixth, and says seven where it says six. No script changes: the rule, the gate and marshal's dispatch refusal read the list and hold no copy of it. The page on the block, `docs/reference/story-spec-flag-block.md`, says that a value is for a Story that adds nothing a flag could switch; it then says nothing that a flag of the estate's tree could switch.

## Requirements

Verify: `tests/scripts/test_flag_rule.py` is red on the roster as it stood and green after: the list holds the seven in order, the comment gives each value its meaning, and neither the sixth nor the seventh covers a capability in the flag inventory; a test in `tests/scripts/test_flag_gate_check.py` runs the gate's `--spec` with the repository's own list of exemptions on a Story file that carries `flag-exempt: standalone-product`, red before and green after, and on one that carries an unknown value, refused before and after; `flag-gate-check` exits 0 on the live tree; the page on the block no longer says that an exempt Story adds nothing a flag could switch; a search of the tracked files finds no text that lists the values and leaves out the seventh, but for dated records; each docs page that lists a changed file as a source has been read again and dated

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/epic-three-guild-rules-hold-for-work-built-under-bmad-v7.md
