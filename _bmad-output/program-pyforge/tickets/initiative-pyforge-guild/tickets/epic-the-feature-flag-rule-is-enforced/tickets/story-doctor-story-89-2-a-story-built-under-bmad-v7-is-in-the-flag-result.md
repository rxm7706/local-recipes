---
title: "doctor Story 89.2: A Story built under BMAD v7 is in the flag gate's scope"
ticket: 14
status: done
---

# Result: doctor Story 89.2: A Story built under BMAD v7 is in the flag gate's scope

No guild work was built for this entry: the guild initiative builds nothing itself. The entry exists so that `tickets.py trace` shows the lines below covered by the work that enforces them (operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)').

## Evidence

- Built by: doctor Story 89.2, "A Story built under BMAD v7 is in the flag gate's scope".
- That Story's result file: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-a-story-built-under-bmad-v7-is-in-the-flag-gate-s-scope-result.md` (its status reads `done`).
- The work that enforces the rule: A Story of `type: story` minted from 2026-12-24 is in the flag gate's scope and in marshal's dispatch refusal, the mandates of the author's and the builder's settings say so, and the inventory's eight reports are regenerated from git-tracked files.

## Covers (v7 ids)

- FTFLAG-CAP-1: Every `type: feature` story spec, and every v7 Story of `type: story` minted from 2026-12-24, shall carry a `flag:` block or a `flag-exempt:` value the roster lists.
- FTFLAG-CAP-2: A check in `scripts/` shall red each flag-rule violation: no block or exemption, an unlisted exemption, a stray or unread key, a stale flag.
- FTFLAG-CAP-3: Marshal shall consult the FTFLAG-CAP-2 gate in dispatch preflight and refuse a story the gate would red before any session starts.
- FTFLAG-CAP-6: The `_bmad/custom/` overrides `bmad-agent-po.toml`, `bmad-agent-dev.toml` and `bmad-tea.toml` shall carry the author's, the builder's and TEA's flag mandates.
- FTFLAG-CAP-7: Doctor shall inventory each station's runtime-reachable capabilities against the flag tree, so each Smith can retrofit one flag per capability.
