---
title: "the instructions name the gate switches"
ticket: 3
status: in-review
interactive: false
review: none
baseline_revision: "9c7ac75d4e1d4affda9fa433397efe20fb67dbf9"
---

# 72.3 result

Independent review is a later session. Full `pr-preflight` was not run.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| SCRIBE-CAP-52 flags | `AGENTS.md:114` says each gate sits behind a binary on/off switch read from `main` | `test_agents_md_names_the_binary_gate_switch` | red exit 1, then green exit 0 |
| SCRIBE-CAP-52 triggers | `AGENTS.md:114` says GitHub workflow triggers decide when work runs | `test_agents_md_names_github_workflow_triggers` | red exit 1, then green exit 0 |
| SCRIBE-CAP-52 card flags | `.agents/rules/invariants-card.md:13` and `.cursor/rules/invariants-card.mdc:13` | `test_invariants_card_and_projection_name_the_same_gate_switch_rule` | red exit 1, then green exit 0 |
| SCRIBE-CAP-52 markers | `AGENTS.md:14` and `AGENTS.md:57` keep both markers | `test_agents_md_keeps_the_bmad_context_markers_for_gate_switches` | exit 0; already held on the baseline |
| SCRIBE-CAP-52 flag states | `src/shared/packages/pyforge-scribe/tests/unit/test_instruction_parity_flag.py` | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_instruction_parity_flag.py` | exit 0 |
| first 16 KiB | `AGENTS.md` holds Policy, Dream-first workflow, and the merge bar | `test_agents_md_first_16_kib_holds_policy_dream_first_and_the_merge_bar` | exit 0 |
| D6 cap | `AGENTS.md` is 16360 bytes and 187 lines | `test_agents_md_root_fits_the_d6_cap` | exit 0 |
| station suites | scribe package and live-tree halves | `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` then `pyforge-scribe-live-test` | package re-run exit 0; live-suite re-run after the Enforcement fix exit 0 |

Ruling: the gate-switch sentences sit in Pre-PR item 2, outside the `bmad:context` markers. Ruling D6 left 22 bytes of headroom, so two restatements outside that block were shortened to keep the root under 16384 bytes.
