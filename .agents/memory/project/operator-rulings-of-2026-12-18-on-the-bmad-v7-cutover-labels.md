---
name: "operator-rulings-of-2026-12-18-on-the-bmad-v7-cutover-labels"
description: "BMAD v7 cutover: freeze line removed in bmad:context (cy); operator tags and copies Tier-3 before the merge (cz)"
metadata:
  type: project
---

Operator rulings of 2026-12-18 on the BMAD v7 cutover, labels verbatim. (cy) 'Approve one-line removal (Recommended)': the dated planning-freeze line inside the bmad:context block of AGENTS.md is removed by hand in the move's own diff, the way it was added, with the block's provenance comment restamped and a scribe memlog Surface reconcile line. (cz) 'Runbook order (Recommended)': the order in docs/how-to/cut-over-to-bmad-v7.md holds over the earlier standing merge ruling (cx): the operator tags main's last v6 commit pre-bmad-v7, applies the tag ruleset and copies each Tier-3 folder before the merge, and the lead merges only after checking that the tag is main's tip. The move merged into main on 2026-12-18 as abee5b826d (PR #2560), first parent d2eee843f3 = pre-bmad-v7; the way back is a revert of that merge by pull request, and it holds only until the first v7 write on main.
