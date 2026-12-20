---
title: '87.22: Every sweep refusal names its next step, and the local path says why it kept a branch'
type: bugfix
ticket: 22
created: '2026-12-04'
status: done
story: 87-22-every-sweep-refusal-names-its-next-step-and-the-local-path-says-why-it-kept-a-branch
spec: spec-pyforge-marshal
difficulty: 'easy'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'scripts/worktree_sweep.py'
  - 'tests/scripts/test_worktree_sweep.py'
  - 'docs/how-to/manage-worktrees-with-bmad.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-87-22-every-sweep-refusal-names-its-next-step-and-the-local-path-says-why-it-kept-a-branch.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-preserved-work-is-a-protected-tag-and-no-cleanup/tickets/story-the-sweeper-names-a-way-out-of-each-refusal-and-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** The independent review of PR #2482 (Story 87.21) passed it with three nits. On 2026-12-04 the operator asked for them to be fixed ("Yes, fix them").

- **N1.** Story 87.21's Then and its Dream entry promised that every refusal names its way out, and that every deleted row names its holding tag. Five findings still named no next step:
  - a content-gate refusal;
  - an unreadable `origin`;
  - a failed `git tag`;
  - a push error;
  - a delete that `origin` refused (`github-delete-refused`).

  A tip already on `origin/main` also leaves `archive_tag` empty, by design.
- **N2.** `delete_merged_local_branches` threw each refusal's reason away, so the local path printed only the kept branch's name. This has been true since Story 87.20.
- **N3.** The how-to named only `--remote --execute` as the run that deletes a dated branch archived by hand. `--retire` reads the same hold.

**Approach:** Tests come first, against real git with a bare `origin`. Seven new tests were red on the Story 87.21 script (`origin/main` `0f8c4503cf`). The review of PR #2483 added an eighth (F1) and tightened two, each red on the first PR head `c1888db6ae` or killing the mutation the review ran (N1, N2).

- **Next steps.** Each of the five findings now ends with its next step. A shared `_delete_refused_message` builds the `github-delete-refused` text for both the remote and the retire paths. It blames a ruleset, branch protection or a permission only when `origin` still lists the branch (`DELETE_REFUSED`); a push that merely failed (`DELETE_FAILED`) says to check that `origin` can be reached and re-run. On `--retire`, a confirmed refusal says to lift the rule or use other credentials, not to hand the branch back to the operator (review of PR #2483, F1 and N3).
- **Local reasons.** `delete_merged_local_branches` takes an optional `reasons` dict and fills it with why each kept branch stays. `main()` reports it as `branches_kept_reasons` in JSON, and as one `kept <branch>: <reason>` line per kept branch in text.
- **How-to.** It names `--retire` beside `--remote --execute`, and says that a tip on `origin/main` leaves `archive_tag` empty.
- **Story 87.21.** It gains a dated note that scopes its Then.

No hold rule changes.

Ledger key: `87-22-every-sweep-refusal-names-its-next-step-and-the-local-path-says-why-it-kept-a-branch`. Type / Effort / Deps: fix / XS / S-87.21. Flag: none (`type: fix`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-287, realized with no text change; AD-81 and AD-47 unchanged.

## Boundaries & Constraints

**Always:**
- Show each new test red on the Story 87.21 script, and read every verdict from its exit code.
- Change only what a finding says and what the local path reports, never whether a branch is deleted.

**Never:**
- Never move or delete a preserve or archive tag, locally or on `origin`.
- Never change `pyforge.core.preserve_refs`, the text of MARSHL-CAP-287, `SPEC.md` or `sprint-status-ledger.yaml` by hand.

## Acceptance Criteria

**Given** a bare `origin`, and a merged branch whose twin or delete is refused
**When** `execute_remote_deletes`, `run_retire_branches` or `main(["--execute", "--delete-merged-local-branches"])` runs
**Then** the branch stays, and each finding ends with its next step:

| Refusal | What the finding says | Test |
|---|---|---|
| Content gate | Names the gate and carries its detail, says to deal with what it names and re-run | `test_a_content_gate_refusal_names_its_next_step` |
| Push error | Keeps the error, says to re-run once the push can succeed | `test_a_push_error_names_its_next_step` |
| Unreadable `origin` | Says to check that `origin` can be read and re-run | `test_an_unreadable_origin_names_its_next_step` |
| Failed `git tag` | Says to check the clone and re-run | `test_a_failed_local_tag_names_its_next_step` |
| Refused delete, remote path | `origin` still lists the branch: names the rule, says to hand the operator the branch, states it once; row reads `REFUSE` | `test_a_refused_remote_delete_names_its_next_step` |
| Refused delete, retire path | Says to lift the rule or use other credentials and re-run `--retire`, never to hand the branch back | `test_a_refused_retire_delete_names_its_next_step` |
| Failed delete, both paths | The sweep could not confirm the branch's state: says to check `origin` and re-run, blames no ruleset | `test_a_delete_that_merely_failed_says_to_re_run_and_blames_no_ruleset` |

**And** the local path records each kept branch's reason. `main()` reports it in JSON and on each text `kept` line (`test_the_local_path_reports_why_it_kept_each_branch`).

**And** the whole `tests/scripts/test_worktree_sweep.py` file passes (87 passed, 2 skipped), and `lint-types` exits 0.
</intent-contract>

## Binding

- **Capabilities:** spec-pyforge-marshal MARSHL-CAP-287 (realized, no text change); AD-81 and AD-47 unchanged.
- **Dream:** `docs/dreams/pyforge-marshal.md`, the entry "2026-12-04, last (every sweep refusal names its next step, and the local path says why it kept a branch)".
- **Instruction:** the operator's "Yes, fix them" of 2026-12-04, on the review of PR #2482.
- **Epic:** Epic 87 (done), joined as a fix-forward story after Story 87.21. Story 87.21's Then gains a dated scoping note.
- **Ledger key:** `87-22-every-sweep-refusal-names-its-next-step-and-the-local-path-says-why-it-kept-a-branch`.
- **Landing:** its own branch off `origin/main` and its own PR with the `maintenance` label. An independent review in another session must pass before merge.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_worktree_sweep.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0.

## Spec Change Log

- 2026-12-04: minted from the station Dream's entry "2026-12-04, last", on the operator's "Yes, fix them".
- 2026-12-04: status done. Seven tests were red on the Story 87.21 script and green after; the file passes whole (86 passed, 2 skipped).
- 2026-12-04: the independent review of PR #2483 (verdict FAIL: F1 should-fix, N1 to N3 nits; delete-or-keep unchanged across 39 probe scenarios) was taken in full. F1: only a confirmed refusal (`DELETE_REFUSED`) is blamed on a rule; a merely failed delete (`DELETE_FAILED`) says to check `origin` and re-run. N3: the refused text states the branch's state once, and on `--retire` names the GitHub-side act. N1 and N2: the content-gate test asserts a unique gate detail and the local text test asserts the reason on the `kept` line; each kills the mutation the review ran. One new test, red on `c1888db6ae`; the file passes whole (87 passed, 2 skipped).

## Criteria from v6 epics.md (Story 87.22)

As the operator who reads a sweep's findings to decide what to do next,
I want every refusal, on every path, to end with the step that clears it,
So that no branch the sweep keeps leaves me guessing why or what to do.

**Type:** fix • **Effort:** XS • **Deps:** S-87.21 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-287 (FR-234; realized, no text change); AD-81 and AD-47 unchanged • Dream 2026-12-04, last (every sweep refusal names its next step, and the local path says why it kept a branch) • the operator's "Yes, fix them" of 2026-12-04 • **Flag:** none (a fix) • **Operator-gated:** none (tests run against a bare `origin`; no real ref moves)
**Surface:** `scripts/worktree_sweep.py` (`delete_merged_local_branches`, `ensure_local_archive_twin`, `write_and_push_archive_twin`, `_delete_refused_message`, `delete_remote_branch`, `execute_remote_deletes`, `run_retire_branches`, `main`), `tests/scripts/test_worktree_sweep.py`, `docs/how-to/manage-worktrees-with-bmad.md`
**Spec:** `planning-artifacts/specs/spec-87-22-every-sweep-refusal-names-its-next-step-and-the-local-path-says-why-it-kept-a-branch.md`
**Given** the review of PR #2482 found three nits:
- N1: a content-gate refusal, an unreadable `origin`, a failed `git tag`, a push error and `github-delete-refused` named no next step, though Story 87.21 and its Dream entry promised every refusal one.
- N2: `delete_merged_local_branches` dropped each refusal's reason.
- N3: the how-to named only `--remote --execute` as the run that deletes a dated branch archived by hand.

**When** each of those findings ends with its next step (a delete is blamed on a rule only when `origin` still lists the branch; a merely failed one says to re-run; a refused `--retire` names the GitHub-side act), `delete_merged_local_branches(reasons=…)` records why each kept branch stays, `main()` reports it (`branches_kept_reasons`, and a `kept <branch>: <reason>` line), and the how-to names `--retire` too and says a tip on `origin/main` leaves `archive_tag` empty
**Then** every `archive-twin-refused` and `github-delete-refused` finding says what to do next, and the local path says why it kept each branch; no hold rule changes
**And** eight new tests in `tests/scripts/test_worktree_sweep.py` fail on the Story 87.21 script and pass on the new one (the eighth from the review of PR #2483, F1); the file passes whole (87 passed, 2 skipped)
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-234` (FR-234). Restored: `MARSHL-REQ-234` from `archive-v6/epics.md` line 9757 (Story 87.22's `**FR/AD:**` line: `FR-234`).
