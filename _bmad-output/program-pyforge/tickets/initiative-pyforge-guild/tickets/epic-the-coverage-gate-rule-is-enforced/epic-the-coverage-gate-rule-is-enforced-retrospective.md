---
epic: epic-the-coverage-gate-rule-is-enforced
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: guild Epic 2, the coverage-gate independence rule

## Epic summary

- Tickets: four entries, 2.1 to 2.4, all `done` (`tickets.py status`: total 4, done 4). No `built` row and no pending ticket. The epic file carries no `status` key.
- Criteria: declared, the epic file's `## Outcome`, `## Requirements` (GATCOV-CAP-1 to 4) and `## Done when`. The four lines are the same as the initiative ticket's lines 48 to 51.
- Sources checked: the epic file, `tickets.toml` and the four entry plans; the plans of doctor Stories 24.1, 24.2 and 32.1 and marshal Story 63.1 with their review logs; `scripts/coverage_gate.py`, `scripts/coverage_gates_ci.py`, `docs/governance/coverage-thresholds.toml`, `pyforge-marshal/pyproject.toml`, the two meta-test files of the gate, `pixi.toml` and `pyforge-station-tests.yml`; the deferred-work ledgers.
- No epic `.memlog.md` exists. The clone's history starts at `ca9c1759`, so no commit that built the four Stories can be read.

What the work showed: all four station Stories carry a review record, and the reviews found real holes. 24.1 added a missing test for `run_station_coverage_gate.py`. 24.2's review rated one finding high: the new guard ran only when doctor changed, so six stations' changes skipped it, and a companion test in pyforge-core followed. 32.1's first review failed and its second passed.

Read on this tree:

- CAP-1 holds. The evaluator is `scripts/coverage_gate.py`, no file named for it exists under `src/`, no station source imports it, and `pixi.toml` holds eight `pyforge-<station>-coverage-gate` tasks.
- CAP-4 holds. `_normalize_base` (`coverage_gates_ci.py:57-82`) names the full ref, and `tests/scripts/test_workflow_diff_bases_name_full_refs.py` covers the workflows.
- CAP-3's substance holds and its stated mechanism does not exist. The guard is an `ast` scan, `pyforge-doctor/tests/meta/test_coverage_gate_stays_outside_every_station.py`. The guild entry says "An import-linter contract in `src/shared/packages/pyforge-marshal/pyproject.toml` forbids any `pyforge.<station>` module from importing or defining the gate evaluator" (`tickets.toml:20`, and line 20 of the entry's plan). That file sets `root_packages = ["pyforge.marshal"]` (line 92), and no contract in it names the evaluator; lines 113 to 118 are a comment saying the module was removed from one. The sentence is false.
- CAP-2 rests on where the file sits and on a comment in it. I found no check, hook or owners file that asks for another station's verdict when the thresholds or the evaluator change.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a cover's description is not read.** `test_guild_covers_name_enforcing_work.py` passed with the false sentence above in the entry. It checks the Story name and the cited plan's status. Proposed: each guild entry's `verify` names the mechanism's own test or command, and the check runs or at least resolves it.
2. **Automated check or stated convention: the second verdict on a floor.** `b60e7f36` (2026-12-23) took Doctor's vendored spec linter out of the touched-module floor in `scripts/coverage_gate.py`, under doctor Story 87.1. The change may be right; the point is that nothing asked a second station. The Charter counts weakening a gate, not only lowering a number. Proposed: a change to the gate or its thresholds needs a named reviewer from another station on the guild memlog, checked by the surface reconcile line; or CAP-2's line says it is a convention.
3. **Reviewer guidance: a title that names a tool.** 24.2's title and Binding name `import-linter`, the frozen intent did not, the review rejected the finding on that ground, and the guild entry then copied the title's claim. Proposed: a review that rejects such a finding also asks for the title and requirement wording to be fixed.
4. **Automated check: a container with done tickets and no `status`** (`references/board.md:57`). The same gap on all four guild epics.

## Optional code follow-ups

- The `ast` guard matches the name `coverage_gate`; a second evaluator under another name would pass it.

## Verdict

`accepted-with-open-items`. The two `## Done when` lines hold, and each requirement is met as its success text states it.

A closure check will have to weigh:

- The false sentence in entry 2.2 and its plan. The epic's evidence should name the meta-test instead. That edit goes through the product owner, not this run.
- GATCOV-CAP-3's line says "an import-linter contract". The success text ("fails a test") is met; the wording is not. Changing the line is a `bmad-agent-po` act with a memlog decision.
- GATCOV-CAP-2 is enforced by placement and convention only. The initiative's own GLDCHR-CAP-2 says the Charter asserts enforcement only where a detector exists.
- One open medium row bears on the gate's floors: `DW-FU-53-3-5` (marshal ledger, line 7550): a branch that changes only tests re-measures nothing, so a floor can fall unseen. Also open, low: `DW-marshal-118-2-1` (line 9652), the two shared packages have no floor.
- Accepted in 32.1's review and still true: a slash-named bare branch name is not qualified.

## Assumptions

- The scope is the epic alone.
- A requirement was judged by its success text in `capabilities-pyforge-guild.md` where the one-line wording and that text differ.
- No suite and no gate was run. "Holds" means read in the code, apart from `cover_problems`, which I called directly and which returned an empty list.
