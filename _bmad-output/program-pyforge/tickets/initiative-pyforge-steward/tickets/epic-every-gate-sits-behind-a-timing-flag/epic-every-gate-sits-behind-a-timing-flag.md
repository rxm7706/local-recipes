---
type: epic
title: "Every gate sits behind an on-or-off switch (STEWRD-CAP-222)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-222]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: false
updated: 2026-12-31
---

# Every gate sits behind an on-or-off switch (STEWRD-CAP-222)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Every gate sits behind a flag, and work that can wait runs after the merge". Amended 2026-12-30: each gate has a binary on/off switch, and GitHub workflow triggers decide when work runs. CI jobs, detectors, preflight lanes, marshal gates, live tests and hooks have no shared switch. This epic is Wave 4 step 5. It follows herald Story 77.3 and marshal Story 146.1.

## Outcome

The operator turns any gate on or off with one switch read from main.

## Done when

- Turning one gate's switch off on main skips that gate in CI, preflight, marshal, pytest and its hook.
- A branch that edits a gate switch does not change the gates that judge it.
- An agent cannot change a protected gate's switch.

## Boundaries

- Non-goal: Removing gates, which Epic 246 carries.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-222
- dream — docs/dreams/pyforge-steward.md, 2026-12-30
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-222

## Notes

- Decision: 2026-12-29 — STEWRD-CAP-222 declares the permanent flag `pyforge.steward.gate_flags`.
- Decision: 2026-12-29 — the operator asked for epics for every phase and detailed Stories only for the flag groundwork and Phase 1. This epic stays at epic level until its phase is taken up.
- Decision: 2026-12-29 — this epic waits on Epic 241 for the CI merge gate and the summary checks.
- Decision: 2026-12-31 — operator ruling: this epic waits on Epic 241 only for the CI merge gate. Story 241.5 is deferred out of Epic 241.
- Decision: 2026-12-29 — by the phase order of the steward Dream, this epic waits on doctor Epic 96. Its Stories carry the matching needs lines when they are cut.
- Decision: 2026-12-29 — the operator lands the session-hook patch that protects the protected gate flags.
- Decision: 2026-12-30 — each gate switch is binary on/off, read from origin/main. GitHub workflow triggers pull_request, push to main and schedule decide when work runs. The five-state timing flag goes.
- Decision: 2026-12-31 — operator ruling: Story 248.1 is the first step of Wave 4, after the preflight profile. This epic is Wave 4 step 2 and follows 248.1.
- Decision: 2026-12-31 — Epic 245 is Wave 4 step 5 and follows Stories 77.3 and 146.1. The earlier step 2 assignment is replaced.

Planned scope, to be cut into Stories when the epic is refined:

- Each gate has one key, pyforge.<owner>.gate.<name> or pyforge.guild.gate.<name>, in the one flag tree, mapped in the gate registry with its capability.
- Each key holds one binary value: on or off.
- GitHub workflow triggers, pull_request, push to main and schedule, decide when work runs.
- CI workflows, local preflight, marshal, pytest and the git hooks read the same key from origin/main.
- A gate whose switch is off is a clean, recorded skip that exits 0, and each run lists what it skipped.
- Only the operator changes the protected set: flag_gate_check, ledger-regression, writer-lock, record_loss_check, the secret scans, lint-types, the station suites, marshal's verification, failed-review and red-CI gates, and the core session denials.
- PAUSE_* stays as the temporary pause.
- The parked-loop checks story-status, loop_stall_check, index_freshness_check, missing_preserve_check and bmad_loop_baseline_drift_check are switched off and kept.
