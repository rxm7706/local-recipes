---
title: "a result file with no `risk` is reviewed in full, and its deferrals reach the ledger"
ticket: 2
status: in-review
---

# 142.2 result

The paths are short: `chain.py` and `store.py` are in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/`, `gate.py`, `spec_low_risk.py` and `dispatch_harness_done.py` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/`. D is `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_bullet_deferrals.py`, I is `tests/scripts/test_deferred_work_intake.py`, and in `src/shared/packages/pyforge-marshal/tests/unit/` C is `test_cli.py`, R is `test_dispatch_reads_the_v7_3_0_result_file.py`, F is `test_dispatch_land_finalize_marks_the_plan_live_tree.py` and B is `test_build_session_rules_render.py`. "Base" is the source of `5e7752a4` with this Story's tests, in a scratch copy, and "reviewed" the source of `52a64752` with the tests of the second pass, in another.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-REQ-268, a result file with no `risk` is held at full review depth | `gate.py:868`, `spec_low_risk.py:4` | C `:2660`, `gate evaluate --story` on a ticket whose `-result.md` has v7.3.0's keys, a one-file diff | mutant that reads no `risk` as low: exit 1, `(None, 'low', 1) == (None, 'standard', 3)`; this source: `risk` null, tier `standard`, 3 cycles; with `risk: "low"` in the file, tier `low`, 1 cycle |
| MARSHL-REQ-268, no follow-up review by key | `dispatch_harness_done.py:177`, `:199` | R `:921`, a `built` and a `done` result file with and without the key | mutants that read a missing key as true, one for each line: exit 1, `assert True is False` and a candidate that is not `None`; this source: none asked without the key, both with it |
| MARSHL-REQ-269, a deferral in the result file reaches the ledger | `chain.py:3981`, `:4065`, `:4169` | F `:135`, `finalize_dispatch_land` over a real git store and a bare remote, with the item the build settings give as their example | base: exit 1, the ledger on the remote's `main` holds no row (`assert [] == [('DW-marshal-1-1', ...`); this source: the row `DW-marshal-1-1` with its location and severity |
| MARSHL-REQ-269, a bullet in the initiative's `deferred-work.md` reaches the ledger. A v7.3.0 build or review writes there when `core.active_initiative` is set, which this checkout does not set (`DW-marshal-142-2-1`) | `chain.py:4065`, `:4196`, `store.py:929` | F `:135`, a bullet under `## Deferred from: code review (2026-12-24)`; D `:112`; D `:129`, bullets under no heading, a title, `## Follow-ups` and a level-3 heading | base: no row; reviewed: D `:129` exit 1, `assert [] == ['With no hea...`; this source: the row `DW-marshal-deferred-work`, and four rows |
| a deferral in the ledger is not ingested twice | `chain.py:4079` | F `:135`, a second finalize; I `:397`, a second `--fix`; D `:376`, after the named file is deleted and after the bullet's line breaks and blanks change, 4 files, `Makefile`, `scripts/tool` and `web/Footer.astro` among them | `255d62da`: D `:376` exit 1 for three of the four, the check has a finding again; this source: the ledger text is equal after the second run, and the check has no finding |
| two bullets with one first sentence are two rows, and a bullet written twice is one | `chain.py:4079`, `:4082` | I `:447`, another file and another problem of the same file, each written twice after the first has its row; D `:411`, 28 cases, the second below and above the first, one pair with other words after 8000 characters, and after the first is deleted; D `:429` | `255d62da` and `cb5693a1`: exit 1, the logs under `## Review`; this source: two rows, and one |
| a bullet that names no file of the repository is refused | `chain.py:4259`, `:4275`, `:4293` | I `:423`; D `:287`; D `:277`, 20 ways to name a file | this source: exit 1 from the script, `missing resolvable ` with `location:` on stderr, the ledger as it was, and the check still fails on the bullet |
| a severity is read with marks around it, and one that is none of the three is refused | `chain.py:4038`, `:4293` | D `:322`, 20 endings; D `:345`, 7 last sentences; I `:473`, `Severity: critical` | reviewed: `assert '' == 'medium'`, and the script exits 0 with a row; this source: the value, and exit 1 with the sentence on stderr |
| a thematic break is no bullet | `chain.py:4016` | D `:226`, 8 forms | reviewed: exit 1, a finding `('* *', '')`, or the break in the text of the bullet above it; this source: the two bullets |
| the frontmatter `deferred:` list reads as before | `chain.py:4169` | D `:435`, the whole ledger row of a `deferred:` item; `test_sources_chain_deferred_work.py` and the 11 earlier tests of I | this source: passed |
| a build is told the form | `_bmad/custom/bmad-agent-dev.toml:48`, `docs/governance/bmad-override-dispositions.toml:256` | B `:92`, `:183`, the rendered session | base settings: exit 1, 2 failed; this source: passed |
| the module text says what v7.3.0 writes | `spec_low_risk.py:4`, `:32`, `gate.py:844` | `git grep -nE "plan template carries\|build step 2\|build's step 2" -- src/shared/packages/pyforge-marshal` | `5e7752a4`: three lines; now: exit 1, no line |
| marshal's two suites exit 0 | | `pyforge-marshal-test`, `pyforge-marshal-live-test`, on `93494a6a` | exit 0, 14339 passed, 17 skipped and 27 passed, 4 skipped; exit 0, 744 passed. Not run on the second pass |

Red runs of the first pass, with the tests of `52a64752`, each by `red.sh` in the scratch folder, which runs `python -m pytest -q` on the scratch copy's source:

| Log | Source | Tests | Exit | Last line |
| --- | --- | --- | --- | --- |
| `red-doctor.txt` | base | D | 1 | 44 failed |
| `red-fence.txt` | the first pass's source without the line that is `chain.py:4020` now | D | 1 | 1 failed, 43 passed |
| `red-intake.txt` | base | I | 1 | 2 failed, 11 passed |
| `red-finalize.txt` | base, with the new build settings | F | 1 | 1 failed, 2 passed |
| `red-render.txt` | base | B `-k "holds_every_rule or follow-up"` | 1 | 2 failed, 15 deselected |
| `red-risk.txt` | base, `gate.py:868` reading `risk in (LOW_RISK, None)` | C `-k v7_3_0_result_file` | 1 | 1 failed, 1 passed, 193 deselected |
| `red-followup.txt` | base, `dispatch_harness_done.py:199` reading `!= "false"` | R `-k no_follow_up_key` | 1 | 1 failed, 1 passed, 272 deselected |
| `red-candidate.txt` | base, `dispatch_harness_done.py:178` returning `True` | R `-k no_follow_up_key` | 1 | 1 failed, 1 passed, 272 deselected |

Green runs of the first pass, each `.pixi/envs/<environment>/bin/python -m pytest -q <files>` in the worktree. The second pass's are under `## Review`:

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

Gates of the first pass:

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
- The four station suites on the source of the second and third passes: not run, by the lead's rule; owed.
- No v7.3.0 build was dispatched: the tests write the result file themselves.
- Forms of markdown the reader takes otherwise than markdown does, from `probe-misread.py` in the scratch folder:
  - Read as no finding, with no message: a finding written as a paragraph, in a result file or in `deferred-work.md`, in a table or in a block quote; a heading `## Follow-up`, `## Follow-ups:` or one underlined with dashes; a bullet below a code fence that no line closes.
  - Read as a finding: a bullet inside an HTML comment, a bullet indented four blanks, a bullet below an underlined heading that follows the section, and a bullet after an inner fence line indented eight blanks.
  - Refused, though it names a file: a path between underscores, a path with a blank in it, and a link that starts with `../`.
  - A sentence ends at `etc.`, so a summary can be short.
- Forms the reader takes otherwise than their writer may mean, from `pass2/probe-forms.py` and `pass2/probe.py` in the scratch folder:
  - A severity with a sentence after it is not read, with no message: `Severity: high. Found by hand.`
  - A last sentence that is about severity itself is read as one: `Severity is lost when it is high in ...` gives `high`, and with no value in it the bullet is refused.
  - A bullet whose words change after it has its row is a finding again (D `:390`). The intake adds a second row for it, or refuses it when it then names no file of the repository or its severity cannot be read; the first row stays. A line number is a word.
  - A bullet with the same words in two result files of one initiative is taken for one when the ledger names both files.
- The reader looks for a named file on disk: the probe's folder is no git repository, and its `pixi.toml` is accepted. A file git ignores was not tested.

## Follow-ups

- With no active initiative set, a review's deferred findings go to a file the intake does not read. `bmad-code-review` appends them to `deferred-work.md` in the folder that `_bmad/scripts/render_skill.py:550` takes from `core.active_initiative`; no tracked `_bmad/*.toml` sets that key (`git grep` exits 1), and the skill rendered in this worktree names `_bmad-output/deferred-work.md`, not a file in an initiative's folder. Severity: medium
- A `## Follow-ups` section in a plan is not read. `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:4196` takes the heading from a `-result.md`, and a v7.3.0 build updates the `-plan.md` where the Story has one (`.agents/skills/bmad-agent-dev/references/finalize.md:6`). Read there too, it would bring two findings on the live tree, both from one herald plan of 2026-11-25: one is `DW-herald-54-1-1`, which is resolved, and the other names no file, so the check would fail on it. Severity: medium

## Review

An independent review read `52a64752` and ended with FAIL (code): one major finding and five minor ones. Its report and probes are in `/home/rxm7706/.cache/pyforge-w46/review-142-2`. The lead chose what to do with each.

| Finding | Change |
| --- | --- |
| 1, major: a plain word such as `lock` or `and/or` is taken for the path of the fingerprint, so a second problem is lost | `chain.py:4079`; the docstring of `chain.py:4065` and of D `:376`; the row on a second ingestion above |
| 2, a review's deferral does not reach the ledger in this checkout | the row above, `store.py:929`, `chain.py:3948` and `:4169`, the docstrings of D and of F `:135`. The message of commit `9439488c` stays as it is |
| 3, the build fact says that each item is carried | `_bmad/custom/bmad-agent-dev.toml:48` names what is refused, what is taken for one, that a plan is not read, and which `deferred-work.md` is read |
| 4, a spaced thematic break is read as an item | `chain.py:4016` |
| 5, a severity in emphasis, backticks or parentheses is lost | `chain.py:4038`; `scripts/deferred_work_intake.py` refuses by `chain.py:4293` |
| 6, an item of `deferred-work.md` with no heading is ignored | `chain.py:3981`, `:4065` |

`DW-marshal-142-2-2` stays open: read in plans too, the section brings findings on the live tree. `pass2/would_mint.py` in the scratch folder, on `0a571a77`, exit 0, its lines shortened here:

```text
NEW | accepted | .../story-herald-deck-pull-commit-commits-and-three-cli-de-plan.md | location: .claude/skills/pyforge-herald/0.1.1/pyforge-herald/SKILL.md:90 | ...
NEW | refused | .../story-herald-deck-pull-commit-commits-and-three-cli-de-plan.md | location:  | A ship run from a checkout other than the one the loopback host writes under ...
plans read: 2355; bullets under ## Follow-ups in them: 2; initiatives with a deferred-work.md: 0
```

`git ls-files | grep -E '(^|/)deferred-work\.md$'` exits 1: no tracked file has that name, so finding 6's change mints no row. With the change, the review's `live.py` finds no deferral without a row in any of the nine initiatives (`'new': 0`), and its `e2e.py` prints `rows: ['src/a.py:3', 'src/b.py:9']` where it printed `rows: ['src/a.py:3']`.

Red runs on the reviewed source:

| Log | Tests | Exit | Last line |
| --- | --- | --- | --- |
| `pass2/red-doctor.txt` | D | 1 | 45 failed, 46 passed; 11 of the 45 fail for want of `chain.intake_refusal`, whose behaviour I `:473` shows |
| `pass2/red-intake.txt` | I | 1 | 2 failed, 13 passed |

Green runs and gates of the second pass, on the source of `0a571a77`, by `pass2/checks4.sh` and `pass2/checks5.sh`:

| Environment | Files or command | Exit | Last line |
| --- | --- | --- | --- |
| `pyforge-doctor` | D | 0 | 91 passed |
| `pyforge-guild` | I | 0 | 15 passed |
| `pyforge-marshal` | F, `test_dispatch_land_finalize.py` | 0 | 71 passed |
| `pyforge-marshal` | B | 0 | 17 passed |
| `pyforge-doctor` | `-m "not live_tree"` on `test_sources_*.py`, `test_cutover_parity_chain_and_deps.py`, `tests/meta/test_store_keeps_one_project_name_helper.py`, `tests/meta/test_no_source_reads_a_retired_planning_path.py` | 0 | 2702 passed, 39 deselected |
| `pyforge-doctor` | `test_sources_chain_deferred_work.py`, `test_live_sources_chain_deferred_work.py` | 0 | 251 passed |
| `pyforge-guild` | `tests/scripts/`: `test_bmad_agent_dev_override.py`, `test_bmad_override_check.py`, `test_deferred_work_promote.py`, `test_deferred_work_baseline.py` | 0 | 90 passed |
| `pyforge-steward` | `tests/meta/test_station_tests_trigger_map.py` | 0 | 69 passed |
| `pyforge-guild` | `lint-types` | 0 | |
| `pyforge-guild` | `scripts/bmad_override_check.py` | 0 | `clean: 8 overrides checked, 3 rendered, 37 disposition rows` |
| `pyforge-guild` | `scripts/deferred_work_check.py` | 0 | `ok -- every Tier-3 deferral has a tracked twin` |
| `pyforge-guild` | `scripts/deferred_work_intake.py --fix --project marshal` | 0 | `all 370 deferral(s) already in tracked ledger` |

The first run of the four `tests/scripts/` files exited 1: `test_race_condition_when_the_tracked_ledger_did_not_exist_at_snapshot_time` of `test_deferred_work_promote.py` found a ledger that the first pass's run of the same test had left in the same `TMPDIR`, outside its own `tmp_path` (`test_deferred_work_promote.py:165` and `:1070`). In a new `TMPDIR` it passed. This Story does not change that file.

### Third pass

The same reviewer read `255d62da` and ended with PASS, with four minor findings: two problems with one first sentence could still be one row, the second lost with no message (R1); a row did not outlive a file with an unlisted extension (R2); `Severity: medium, in `spec_low_risk.py`.` is refused (R3); a comment said too much (R4). The lead's first change for R1 and R2, `cb5693a1`, failed the next pass on its wording, and that pass found cases in which a problem was still lost (C1, C3) or a row came back (C2).

| Finding | Change |
| --- | --- |
| R1, R2, C1 to C5: which path of a bullet is its identity | `chain.py:4079`: no path is. The fingerprint is of the bullet's whole text, so two bullets with different words are two rows wherever they stand, and no file on disk changes one. The choice of a path, and the refusal that `cb5693a1` added, are gone |
| R2, the closing line of the script | `scripts/deferred_work_intake.py:233`: "this run wrote no row for a refused deferral" |
| R3 | none: the refusal prints the sentence and the three forms |
| R4 | the comment above `_SEVERITY_START_RE` in `chain.py` |

The rows `DW-marshal-142-2-1` and `DW-marshal-142-2-2` carry the fingerprints of this source; neither had landed.

| Log, in `/home/rxm7706/.cache/pyforge-w46/story-142-2/pass3` | Source of `chain.py` and the script | Tests | Exit | Last line |
| --- | --- | --- | --- | --- |
| `red-255d62da-doctor.log` | `chain.py` of `255d62da` | D | 1 | 17 failed, 91 passed |
| `red-255d62da-intake.log` | `chain.py` of `255d62da`, the script of `cb5693a1` | I | 1 | 2 failed, 14 passed |
| `red-cb5693a1-doctor.log` | `cb5693a1` | D | 1 | 12 failed, 96 passed |
| `red-cb5693a1-intake.log` | `cb5693a1` | I | 1 | 2 failed, 14 passed |
| `green-doctor.log` | this source | D, `test_sources_chain_deferred_work.py` | 0 | 354 passed |
| `green-intake.log` | this source | I | 0 | 16 passed |
| `green-marshal.log` | this source | B, F | 0 | 20 passed |

`python scripts/bmad_override_check.py` and `python scripts/deferred_work_check.py`, on this source: exit 0 each. `lint-types`: not run on this source; `ruff check` and `ruff format --check` with the station's configuration exit 0 on `chain.py` and D.

The fourth pass read `bb257544` and ended with PASS, with two gaps in the tests and one sentence of this file. The lead corrected the sentence and added a case to D for each gap: two bullets that differ after the evidence limit, and a bullet with other blanks.

| Mutant of `chain.py:4079` | D | Exit |
| --- | --- | --- |
| `harvest_fingerprint(_flatten_deferred_scalar(bullet, _EVIDENCE_LIMIT))` | 4 failed, 108 passed | 1 |
| `harvest_fingerprint(bullet)` | 4 failed, 108 passed | 1 |
| none | 112 passed | 0 |

- Verdict: PASS
