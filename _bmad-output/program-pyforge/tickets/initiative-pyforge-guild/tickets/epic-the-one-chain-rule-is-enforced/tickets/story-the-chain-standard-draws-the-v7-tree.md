---
id: 15
type: story
title: "the chain standard draws the v7 tree"
parent: epic-the-one-chain-rule-is-enforced
covers: [CHNSTN-CAP-9]
after: []
refined: false
hitl: false
risk: low
---

# the chain standard draws the v7 tree

## Description

`CHAIN-STANDARD.md` draws the v6 tree, tells its reader to run `bmad-spec`, and names `scripts/bmad-switch` and `_bmad/custom/bmad-prd.toml`, none of which exists, while saying it wins over any artifact that disagrees. The page is brought to the tree BMAD v7 holds: the program tree, the initiative ticket, its memlog, epics, Stories, plans and result files, and the skills and scripts that exist. The 33 deferred-work families named by a topic word are tracked by a deferred-work row.

## Requirements

Verify: a test fails on a path, skill or script the standard names that does not exist on the tree, and passes after; the page's drawing of the planning tree matches `_bmad-output/program-pyforge/`; the page names no `bmad-spec`, `scripts/bmad-switch` or `_bmad/custom/bmad-prd.toml`; the deferred-work row for the topic-word families exists; `detectors-ci` shows no new finding for the page

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/tickets/epic-the-one-chain-rule-is-enforced/epic-the-one-chain-rule-is-enforced.md
