---
name: "operator-ruling-2026-12-27-canonical-follow-up-pr-60-the-loc"
description: "local-recipes keeps its own Python and nodejs pins outside the estate solve-group; its blockers never hold the estate"
metadata:
  type: project
---

Operator ruling 2026-12-27 (canonical follow-up, PR 60): the local-recipes environment is treated separately from the rest of the pixi estate. The estate moved to Python 3.14.11 and nodejs 24.24.0; local-recipes keeps Python 3.14.10 and nodejs 24.22.3 in the lab-interpreter and lab-node features outside the estate solve-group until its blockers clear. Every lab and nodejs 26 blocker is recorded in docs/foundry/upstream-todos.yaml for upstream; nodejs 26 is a later change.
