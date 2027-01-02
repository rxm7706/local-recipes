---
type: epic
title: "Every gate sits behind an on-or-off switch (STEWRD-CAP-222)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-222]
sources: [docs/dreams/pyforge-steward.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md]
after: []
risk: high
refined: true
surface: ["src/shared/packages/pyforge-steward/**", "src/shared/packages/pyforge-core/**", "src/shared/packages/pyforge-testing-kit/**", "src/shared/packages/pyforge-marshal/**", "src/shared/packages/pyforge-doctor/**", "src/shared/packages/pyforge-scribe/**", "src/shared/packages/pyforge-herald/**", "src/shared/packages/pyforge-mason/**", ".github/workflows/**", "scripts/**", "tests/scripts/**", "docs/governance/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/platform/tests/test_openfeature_file_flags.py", "src/shared/packages/pyforge-core/tests/unit/test_flags.py", "pixi.toml", ".pre-commit-config.yaml", "docs/how-to/pixi-tasks.md", "docs/reference/github-workflows.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md"]
updated: 2027-01-01
---

# Every gate sits behind an on-or-off switch (STEWRD-CAP-222)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Every gate sits behind a flag, and work that can wait runs after the merge". Amended 2026-12-30: each gate has a binary on/off switch, and GitHub workflow triggers decide when work runs. CI jobs, detectors, preflight lanes, marshal gates, live tests and hooks have no shared switch. This epic is Wave 4 step 5. It follows herald Story 77.3 and marshal Story 146.1.

## Outcome

The operator turns any gate on or off with one switch read from main.

## Requirements

- STEWRD-CAP-222: Steward shall put every gate behind one on-or-off switch read from the tip of main.
- STEWRD-CAP-222: WHEN a gate's switch is off on main, CI, preflight, marshal, pytest and its hook shall skip it, record that skip and exit 0.
- STEWRD-CAP-222: IF a branch edits a gate switch, THEN the gates that judge that branch shall keep the switch values from origin/main.
- STEWRD-CAP-222: IF an agent tries to change a protected gate's switch, THEN Steward shall refuse the change.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 245.1 | every remaining gate reads its switch from main | STEWRD-CAP-222 |
| 245.2 | an agent cannot change a protected gate switch | STEWRD-CAP-222 |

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
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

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
- Decision: 2027-01-01 — operator: 'lets do it - you have my approval - give me what I need to execute'. That approval starts Wave 4 step 5. Epic 245 Stories are minted now. Do not mint Story 211.10. Do not mint Epic 247 Stories.
- Decision: 2027-01-01 — no epic PRD. STEWRD-CAP-222, its companion Success clauses, and the Dream entries of 2026-12-29, 2026-12-30 and Wave 4 step 5 already settle the switch, the origin/main read, the recorded skip, the protected set, PAUSE_* and the parked-loop checks.
- Decision: 2027-01-01 — this epic has no user interface, so no ux-epic companion is written.
- Decision: 2027-01-01 — no arch-epic companion. Doctor Story 96.4 already landed the gate registry and the origin/main reader.
- Decision: 2027-01-01 — two Stories. The lead pick's first slice (registry, remaining keys, overlays and the epic flag) is setup-only, so that work folds into Story 245.1, which also wires every remaining gate. Story 245.2 carries the protected-set refusal; the operator lands the session-hook patch. Stories 245.3, 245.4 and 245.5 are not minted.
- Decision: 2027-01-01 — Stories stay refined: false until the operator approves their wording. The 2027-01-01 approval starts the epic; it does not approve Story wording that was not shown.
- Decision: 2027-01-01 — operator approved Story wording by selecting "Approve 245.1 and 245.2 wording as drafted (Recommended)". Stories 245.1 and 245.2 are refined. The 245.1 keys clause stays as drafted.
- Decision: 2027-01-01 — Story 245.1 waits on Story 241.3, the CI merge gate. The 2026-12-31 ruling dropped the summary-check wait. Stories 241.1 to 241.4 are done.
- Decision: 2027-01-01 — the skip requirement is shortened so it meets ASD-STE100. The later memlog line supersedes the 26-word line.

Stories 245.1 and 245.2 carry the planned scope: one key per gate in the flag tree and the registry; binary on or off; workflow triggers decide when work runs; CI, preflight, marshal, pytest and the hooks read origin/main; off is a recorded skip that exits 0; only the operator changes the protected set; PAUSE_* stays; the parked-loop checks story-status, loop_stall_check, index_freshness_check, missing_preserve_check and bmad_loop_baseline_drift_check are switched off and kept.
