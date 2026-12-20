---
name: "a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path"
description: "Before a scoped stamp, find every Spec whose baseline hashes the changed path and name the path on each memlog at once"
metadata:
  type: feedback
---

A scoped spec-surface stamp on one governor of a shared path exposes the next governor's unreconciled drift: the overlap tolerance reads a path as reconciled while any co-governor's memlog has moved, so main can carry latent drift that only surfaces after a stamp (found 2026-10-26: doctor 50.1's pixi.toml task-description change, b59245a8c8, was unnamed on four absorbed governors -- spec-pixi-candidate-currency and herald's spec-deck-family-currency, spec-deck-family-lockstep, spec-pyforge-pages -- and the pyforge-core README had a second governor, spec-pyforge-unifying-strategy; each surfaced one run at a time). Before stamping, enumerate every baseline entry whose files map lists the changed path with a hash other than the live sha1 (scripts/.spec-surface-baseline.json, plain sha1 of file bytes, not git blob ids), name the path on every such Spec's memlog in one pass, then stamp each scoped. An absorbed Spec folder still governs what its surface lists (pixi.toml, pixi.lock on spec-pixi-candidate-currency per steward lesson 28).

Seen again: archive/.claude/memory/feedback/traps-met-renaming-registration-names-across-four-packages-2.md item (5) (2026-11-26, PR #2399).

Seen again: archive/.claude/memory/feedback/traps-met-guarding-the-gitops-branch-before-any-cloud-run-20.md item (6) (2026-11-27, PR #2425).

Seen again: archive/.claude/memory/feedback/traps-met-running-doctor-s-speed-budget-test-alone-in-the-pr.md item (6) (2026-11-27, PR #2423).

Seen again: archive/.claude/memory/feedback/traps-met-extending-one-declaration-across-five-stations-in.md item (7) (2026-11-26, PR #2396).
