---
title: "the instructions describe the CI merge gate"
ticket: 1
status: in-review
interactive: false
review: none
baseline_revision: "c15cca2fd05ea0ada6a4fed26cfde9eb36154e80"
---

# 72.1 result

Independent review is a later session. Full `pr-preflight` was not run.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| SCRIBE-CAP-52 gate | `AGENTS.md` Pre-PR item 2 names green required CI checks | `test_agents_md_names_green_required_ci_checks_as_the_merge_bar` | exit 0 |
| SCRIBE-CAP-52 switch | `AGENTS.md` Pre-PR item 2 names `PYFORGE_PREFLIGHT=off\|touched\|full` | `test_agents_md_names_the_local_preflight_switch` | exit 0 |
| SCRIBE-CAP-52 card | `.agents/rules/invariants-card.md` item 6; Cursor projection regenerated | `test_invariants_card_and_projection_name_the_same_bar_and_switch` | exit 0 |
| SCRIBE-CAP-52 howto | the three preflight how-to pages name the switch and the optional receipt | `test_preflight_howto_pages_describe_the_switch_and_the_optional_receipt` | exit 0 |
| SCRIBE-CAP-52 markers | `AGENTS.md` keeps both `bmad:context` markers | `test_agents_md_keeps_the_bmad_context_markers` | exit 0 |
| SCRIBE-CAP-52 flag states | `src/platform/config/flags.json`; `test_instruction_parity_flag.py` | `pixi run --frozen -e pyforge-scribe pytest src/shared/packages/pyforge-scribe/tests/unit/test_instruction_parity_flag.py` | exit 0, on and off |
| first 16 KiB | `AGENTS.md` holds Policy, Dream-first workflow, and the new merge-bar clause | `test_agents_md_first_16_kib_holds_policy_dream_first_and_the_merge_bar` | exit 0 |
| station suites | scribe package and live-tree halves | `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` then `pyforge-scribe-live-test` | exit 0, exit 0 |

Ruling: the merge-bar sentence inside the `bmad:context` block was left for `bmad-project-context`. The new merge bar and switch sit in the Pre-PR checklist outside that block, so the first 16 KiB still holds them. Cost if wrong: a reader of § Running and verifying still sees the old local `detectors-ci` bar until the attended refresh.

## Block refresh still needed

`AGENTS.md` § Running and verifying, inside the markers, still reads: `The merge bar is a local `detectors-ci` exit 0, run by hand or through `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight`; a green CI tick is not evidence.`

Replacement for the attended refresh: `The merge bar is green required CI checks. The local preflight switch is `PYFORGE_PREFLIGHT=off|touched|full`. A green full `pr-preflight` and its `pyforge/preflight-full` receipt are optional local evidence.`
