---
name: "a-scoped-spec-surface-stamp-refuses-the-whole-stamp-exit-1-w"
description: "When a Spec holds another change's unnamed drift, name your own paths on its memlog and write no stamp"
metadata:
  type: feedback
---

A scoped spec-surface stamp refuses the whole stamp, exit 1, when any path of the Spec differs from its baseline and no Surface reconcile line names it. On a main that carries another change's unnamed drift you therefore cannot stamp that Spec without accepting paths that are not yours, and pyforge steward estate reconcile stops at its doctor stamp, printing only that the stamp failed.
**Why:** 2026-12-24, pull request 22: main carried 689 presumed-drift findings after pull request 20; the verdict listed two of this change's paths for pyforge-unifying-strategy where the stamp's refusal listed fourteen, one of them another change's.
**How to apply:** append one '(event) Surface reconcile <date> (<initiative>/<spec>, named without a stamp: <why>): <what>. Paths: <each full path>' line a governing Spec, naming only your own paths; read the stamp's refusal list for them, not the verdict alone. spec-surface-check then reports none of them, exit 0. Tell the session that owns the older drift which path stopped the stamp; it stamps last.

Enforcement: detector — spec-surface-check
