---
title: "a result file with no `risk` is reviewed in full, and its deferrals reach the ledger"
ticket: 2
status: in-review
---

# 142.2 result

The paths are short: `chain.py` and `store.py` are in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/`, `gate.py`, `spec_low_risk.py` and `dispatch_harness_done.py` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/`. D is `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_bullet_deferrals.py`, I is `tests/scripts/test_deferred_work_intake.py`, and in `src/shared/packages/pyforge-marshal/tests/unit/` C is `test_cli.py`, R is `test_dispatch_reads_the_v7_3_0_result_file.py`, F is `test_dispatch_land_finalize_marks_the_plan_live_tree.py` and B is `test_build_session_rules_render.py`. "Base" is the source of `5e7752a4` with this Story's tests, in a scratch copy.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-REQ-268, a result file with no `risk` is held at full review depth | `gate.py:868`, `spec_low_risk.py:4` | C `:2660`, `gate evaluate --story` on a ticket whose `-result.md` has v7.3.0's keys, a one-file diff | mutant that reads no `risk` as low: exit 1, `(None, 'low', 1) == (None, 'standard', 3)`; this source: `risk` null, tier `standard`, 3 cycles; with `risk: "low"` in the file, tier `low`, 1 cycle |
| MARSHL-REQ-268, no follow-up review by key | `dispatch_harness_done.py:177`, `:199` | R `:921`, a `built` and a `done` result file with and without the key | mutants that read a missing key as true, one for each line: exit 1, `assert True is False` and a candidate that is not `None`; this source: none asked without the key, both with it |
| MARSHL-REQ-269, a deferral in the result file reaches the ledger | `chain.py:3969`, `:4031`, `:4134` | F `:135`, `finalize_dispatch_land` over a real git store and a bare remote, with the item the build settings give as their example | base: exit 1, the ledger on the remote's `main` holds no row (`assert [] == [('DW-marshal-1-1', ...`); this source: the row `DW-marshal-1-1` with its location and severity |
| MARSHL-REQ-269, a review's deferral reaches the ledger | `chain.py:4031`, `:4162`, `store.py:929` | F `:135`, a bullet under `## Deferred from: code review (2026-12-24)` of the initiative's `deferred-work.md`; D `:108` | base: no row; this source: the row `DW-marshal-deferred-work` |
| a deferral in the ledger is not ingested twice | `chain.py:4057` | F `:135`, a second finalize; I `:397`, a second `--fix`; D `:275`, after the named file is deleted and after a sentence is added to the bullet | this source: the ledger text is equal after the second run; the check has no finding |
| a bullet that names no file of the repository is refused | `chain.py:4224`, `:4240` | I `:423`; D `:241`; D `:231`, 18 ways to name a file | this source: exit 1 from the script, `missing resolvable ` with `location:` on stderr, the ledger as it was, and the check still fails on the bullet |
| the frontmatter `deferred:` list reads as before | `chain.py:4134` | D `:290`, the whole ledger row of a `deferred:` item; `test_sources_chain_deferred_work.py` and the 11 earlier tests of I | this source: passed |
| a build is told the form | `_bmad/custom/bmad-agent-dev.toml:48`, `docs/governance/bmad-override-dispositions.toml:256` | B `:92`, `:183`, the rendered session | base settings: exit 1, 2 failed; this source: passed |
| the module text says what v7.3.0 writes | `spec_low_risk.py:4`, `:32`, `gate.py:844` | `git grep -nE "plan template carries\|build step 2\|build's step 2" -- src/shared/packages/pyforge-marshal` | `5e7752a4`: three lines; now: exit 1, no line |
| marshal's two suites exit 0 | | `pyforge-marshal-test`, `pyforge-marshal-live-test`, on `93494a6a` | exit 0, 14339 passed, 17 skipped and 27 passed, 4 skipped; exit 0, 744 passed |

Red runs, each by `red.sh` in the scratch folder, which runs `python -m pytest -q` on the scratch copy's source:

| Log | Source | Tests | Exit | Last line |
| --- | --- | --- | --- | --- |
| `red-doctor.txt` | base | D | 1 | 44 failed |
| `red-fence.txt` | this source without `chain.py:4000` | D | 1 | 1 failed, 43 passed |
| `red-intake.txt` | base | I | 1 | 2 failed, 11 passed |
| `red-finalize.txt` | base, with the new build settings | F | 1 | 1 failed, 2 passed |
| `red-render.txt` | base | B `-k "holds_every_rule or follow-up"` | 1 | 2 failed, 15 deselected |
| `red-risk.txt` | base, `gate.py:868` reading `risk in (LOW_RISK, None)` | C `-k v7_3_0_result_file` | 1 | 1 failed, 1 passed, 193 deselected |
| `red-followup.txt` | base, `dispatch_harness_done.py:199` reading `!= "false"` | R `-k no_follow_up_key` | 1 | 1 failed, 1 passed, 272 deselected |
| `red-candidate.txt` | base, `dispatch_harness_done.py:178` returning `True` | R `-k no_follow_up_key` | 1 | 1 failed, 1 passed, 272 deselected |

Green runs, each `.pixi/envs/<environment>/bin/python -m pytest -q <files>` in the worktree:

| Environment | Files | Exit | Last line |
| --- | --- | --- | --- |
| `pyforge-doctor` | D | 0 | 44 passed |
| `pyforge-guild` | I | 0 | 13 passed |
| `pyforge-marshal` | F | 0 | 3 passed |
| `pyforge-marshal` | B | 0 | 17 passed |
| `pyforge-marshal` | C `-k gate_evaluate` | 0 | 111 passed, 84 deselected |
| `pyforge-marshal` | R, `test_gate.py`, `test_spec_low_risk.py` | 0 | 360 passed |
| `pyforge-marshal` | `test_dispatch_land_finalize.py`, `test_dispatch_verification.py`, `test_dispatch_verification_live_tree.py` | 0 | 159 passed |
| `pyforge-marshal` | `tests/meta/`: `test_planning_graph_skill_contract.py`, `test_flag_mandate_overrides.py`, `test_derived_context_skill_contract.py`, `test_spec_names_live_paths.py`, `test_ad34_egress_registry_completeness.py` | 0 | 289 passed |
| `pyforge-doctor` | `-m "not live_tree"` on `test_sources_chain*.py`, `test_sources_store.py`, `tests/meta/test_store_keeps_one_project_name_helper.py`, `tests/meta/test_no_source_reads_a_retired_planning_path.py` | 0 | 776 passed, 22 deselected |
| `pyforge-doctor` | D, `test_sources_chain_deferred_work.py`, `test_live_sources_chain_deferred_work.py`, after the last edit of `chain.py` and with the two rows in the ledger | 0 | 294 passed |
| `pyforge-guild` | `tests/scripts/`: `test_bmad_agent_dev_override.py`, `test_bmad_override_check.py`, `test_deferred_work_promote.py`, `test_deferred_work_baseline.py` | 0 | 90 passed |

Gates:

| Command | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`, on `93494a6a` | 0 |
| `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`, on `93494a6a` | 0 |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`, on `93494a6a` | 0, 3569 passed |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`, on `93494a6a` | 0, 1698 passed and 4 passed |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0 |
| `python scripts/bmad_override_check.py` | 0 |
| `python scripts/deferred_work_check.py` | 0 |
| `python scripts/deferred_work_intake.py --fix --project marshal` | 0, `all 370 deferral(s) already in tracked ledger` |

`docs-currency` pages whose `sources` name a file this Story changed: `docs/how-to/one-chain-station-ops.md`, `docs/how-to/reconcile-spec-surface.md`, `docs/how-to/run-a-deferral-burn-down.md`, `docs/reference/story-spec-flag-block.md`.

### Not run or not verified

- `detectors-ci`, `pr-preflight` and `spec_surface_check.py`: not run.
- No v7.3.0 build was dispatched: the tests write the result file themselves.
- Forms of markdown the reader takes otherwise than markdown does, from `probe-misread.py` in the scratch folder:
  - Read as no finding, with no message: a finding written as a paragraph, in a table or in a block quote; a heading `## Follow-up`, `## Follow-ups:` or one underlined with dashes; a bullet below a code fence that no line closes.
  - Read as a finding: a bullet inside an HTML comment, a bullet indented four blanks, a bullet below an underlined heading that follows the section, and a bullet after an inner fence line indented eight blanks.
  - Refused, though it names a file: a path between underscores, a path with a blank in it, and a link that starts with `../`.
  - A sentence ends at `etc.`, so a summary can be short.
- The reader looks for a named file on disk: the probe's folder is no git repository, and its `pixi.toml` is accepted. A file git ignores was not tested.

## Follow-ups

- With no active initiative set, a review's deferred findings go to a file the intake does not read. `bmad-code-review` appends them to `deferred-work.md` in the folder that `_bmad/scripts/render_skill.py:550` takes from `core.active_initiative`; no tracked `_bmad/*.toml` sets that key (`git grep` exits 1), and the skill rendered in this worktree names `_bmad-output/deferred-work.md`, not a file in an initiative's folder. Severity: medium
- A `## Follow-ups` section in a plan is not read. `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4161` takes the heading from a `-result.md`, and a v7.3.0 build updates the `-plan.md` where the Story has one (`.agents/skills/bmad-agent-dev/references/finalize.md:6`). Severity: medium

## Review
