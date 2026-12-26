---
title: "141.3: marshal reads no file of the retired build skills"
type: chore
ticket: 3
created: '2026-12-23'
status: done
story: 141-3-marshal-reads-no-file-of-the-retired-build-skills
spec: spec-pyforge-marshal
difficulty: medium
covers: [MARSHL-CAP-44, MARSHL-CAP-159, MARSHL-CAP-309, MARSHL-CAP-310, MARSHL-REQ-260]
surface: ["src/shared/packages/pyforge-marshal/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/**", "docs/dreams/pyforge-marshal.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 141.3 plan

## Intent

The estate carries neither `bmad-agent-dev` nor `bmad-agent-dev` (steward Story 170.5). Marshal's park says so,
and nothing of marshal's reads a file of the two skills.

## Tasks

1. Write a test that holds the park's reason to both causes and to the release that un-parks; run it red.
2. Name the second cause, a build skill the estate no longer carries, and `bmad-agent-dev` as the skill the
   un-parking release drives, in `PARKED_REASON`.
3. Point the flag-mandate tests at `_bmad/custom/bmad-agent-dev.toml`, the file that carries the builder
   mandate and the flag-mandate lens since steward Story 170.3.
4. Drop the two skills' paths from the surfaces of `marshal-policy.toml` and from the tests that name them.
5. Run both halves of the marshal suite in `-e pyforge-marshal`.

## Verification

- `pixi run -e pyforge-marshal pyforge-marshal-test`
- `pixi run -e pyforge-marshal pyforge-marshal-live-test`
- `pixi run -e pyforge-guild detectors-ci`

## Result

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-CAP-309 — the park's reason | `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py:436` names a build skill the estate no longer carries, and adds "and which drives `bmad-agent-dev`" to the first un-park condition, whose earlier words stay whole | `pytest src/shared/packages/pyforge-marshal/tests/unit/test_loop_homes_parked.py`; new cases at `:59` and `:68` | each red first (1 failed), then 19 passed; `marshal factory loop pyforge-doctor` exits 2 and prints the line |
| the quoted condition | the run-watch skill, the compiled skill, `scripts/bmad_v7_cutover.py` and its runbook quote "a released bmad-loop whose ticket mode marshal has verified against its harness range" | `tests/meta/test_skill_follows_the_v7_store.py`; `tests/meta/test_station_persona.py`; the new case above holds the quote against the constant | pass; pass |
| MARSHL-CAP-44, MARSHL-CAP-159, MARSHL-CAP-310, MARSHL-REQ-260 — text | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:349`, `:464`, `:615`, `:299`; a dated amendment in each companion section; the former text of MARSHL-CAP-310 reads as it did, its two old paths on the allow list at `src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py:228` with their reason | `tests/meta/test_spec_names_live_paths.py`; `spec-lint`; `ticket-trace` | pass; no finding; no gap |
| flag-mandate tests | `src/shared/packages/pyforge-marshal/tests/meta/test_flag_mandate_overrides.py` reads `bmad-agent-po.toml`, `bmad-tea.toml` and `bmad-agent-dev.toml` | `pytest` that module, `-m live_tree` | 4 passed (7 failed on the first head of this branch) |
| policy surfaces | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml:246`, `:427`, `:651`, `:933` | `tests/meta/test_policy_globs_follow_the_store.py` | pass |
| suites | both marshal halves | `pyforge-marshal-test`; `pyforge-marshal-live-test` | exit 0; exit 0 (719 passed in the live half) |
| full gate, before the review | head `20ea8a73`, clean tree | `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --jobs 4` | exit 0, 53 of 53 lanes; the run on the final head is recorded on the pull request |

`MRS-LOOP-019` does not spell the old skill's name: marshal's source names it only as history (`tests/meta/test_build_skill_callers.py`).

`marshal adapters smoke` stays unparked, as Story 139.7 left it: it is the tool that verifies a bmad-loop release. Against bmad-loop 0.13.2 it can no longer pass, because bmad-loop's own pre-flight reports the missing build skill (`bmad_loop.install.missing_base_skills` returns `skills.base-missing` on this tree). The verb was not run: it starts a model session.

Not changed: MARSHL-CAP-48, MARSHL-CAP-57 and MARSHL-CAP-155, which still name the old skill; the compiled `pyforge-marshal` skill, whose text a skill rebuild regenerates.

## Review

Reviewed on 2026-12-23 by independent sessions with no shared context, in two passes (pull request 12). Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
