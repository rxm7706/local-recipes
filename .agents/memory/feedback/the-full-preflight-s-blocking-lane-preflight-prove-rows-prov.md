---
name: "the-full-preflight-s-blocking-lane-preflight-prove-rows-prov"
description: "Write a deferral row's fixed: line in the commit that fixes the code; run prove-row right after it"
metadata:
  type: feedback
---

The full preflight's blocking lane preflight-prove-rows proves a fixed row at the commit that wrote its fixed: line: the newest commit in the branch that added a fixed value to the row and changed any file outside tests and planning files. A records commit that re-words the line and also touches a doc, a team-memory record or a policy file becomes that commit, and the lane then reverts the wrong hunks and reads the test as passing without its fix. No later commit repairs it: a commit that touches the fix's files before the fix commit is judged as its preparation and must be pure adds. So: (1) put the row's fixed: line, the code and the test in one commit, and re-cite the row in the same commit as any review follow-up that changes the fix; (2) run pixi run -e pyforge-guild pyforge steward preflight prove-row <DW-id> --station <station> --per-hunk right after that commit, not at the end of the branch; (3) a row another station's work fixed, or one whose line is written after the fix landed, reads already fixed: Story N.M with a path:line, which the lane does not judge. A resolution line cites path:line, never a commit SHA (operator ruling (ep) of 2026-12-19, 'path:line only (Recommended)'). Found 2026-12-06 on branch bmad-v7-addendum-2026-12-06: six rows closed in record commits, the lane exited 2 at the full preflight, and the operator ruled the rows already fixed with by-hand fail-first runs in the story specs. docs/how-to/run-a-deferral-burn-down.md steps 2 and 3 state the rule; read them before closing a row.

Enforcement: detector — hunk-survival
