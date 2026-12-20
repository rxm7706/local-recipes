---
title: "83.17: Doctor's store keeps one project-name helper and one folder-and-prefix pair"
type: chore
ticket: 17
created: '2026-12-17'
status: done
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hunk_survival.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py", "scripts/deferred_work_baseline.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_status_comment.py", "tests/scripts/test_detectors_blocking_steps.py", "src/shared/packages/pyforge-doctor/tests/meta/test_store_keeps_one_project_name_helper.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/tickets.toml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py
warnings:
  - >-
    Marshal Story 139.27 changes this adapter next (reading `TicketRow` fields): `store.initiative_project` and
    `store.deferred_work_project` are gone (call `store.project_slug`), and `store.project_slug` now raises
    `PlanningStoreError` for a name no initiative has. No other public name of `sources/store.py` moved;
    `initiative_prefixes(repo_root)` keeps its signature.
deferred: []
---

# 83.17: Doctor's store keeps one project-name helper and one folder-and-prefix pair

## Intent

`sources/store.py` named an initiative's project three ways: `project_slug` (validated nothing: `nobody` read
`pyforge-nobody`, `pyforge-guild` read `guild`), `deferred_work_project` (raised `PlanningStoreError`) and
`initiative_project` (a one-line alias of the second). A second pair held one fact twice: `initiative_prefixes` and
`initiative_rel` each derived an initiative's folder from `planning_store.initiative_dir`. The store now keeps one
project-name function and derives the folder in one place. The Story covers DOCTOR-CAP-104 (the one adapter; no text
change).

## Boundaries & Constraints

- The name kept is `project_slug` (this Story's choice): it had the most callers (14 call lines in 8 modules, against
  10 and 5), so the fewest renames for marshal Story 139.27's lane, which edits this adapter next.
- The guild case stays: `guild` for the guild's initiative.
- `plan_grep_argv` (Story 6.14's) is untouched; `scripts/fleet_scan.py`'s own spelling is marshal Story 139.14's.
- No finding's text or evidence changes over the live tree (see Result).

## Acceptance Criteria

- Over `store.initiative_names()`, `project_slug` answers `guild` for the guild's initiative and `pyforge-<station>`
  for each station's, in both spellings, and raises `PlanningStoreError` for `nobody` and `pyforge-guild`.
- For each initiative, the folder `initiative_prefixes` lists is the one `initiative_rel` gives.
- A planted caller of a removed name fails the new meta-test naming file and line, and passes once it calls the kept
  one.
- A Dream whose `owner:` names no initiative reads as the test pins it.
- `grep -rnw` for each removed name over `src/`, `scripts/` and `tests/` returns no line.

## Binding

- `project_slug(initiative)`: `planning_store.initiative_dir(Path(), initiative)` validates the name; `guild` answers
  `guild`; a station answers its Tier-3 project, `planning_store.execution_dir(Path(), initiative).parent.name`
  (`pyforge-<station>`), as `deferred_work_project` did.
- `initiative_prefixes(repo_root)` is `{initiative_rel(name): name for name in initiative_names()}`; the folders are
  the same under every root, and the parameter stays for its four callers.
- The free-text `owner:` caller (`status_body_consistency.owning_project_for_doc`, this Story's to decide): an owner
  that names no initiative owns no project (`None`), as a Dream with no `owner:` does; its references resolve through
  the cross-project index. Before, it read `pyforge-<owner>`, which no ledger holds, so the reference took the same
  path; the one other difference is `pyforge-guild`, which read `guild` and now owns no project. On the live tree
  every Dream's `owner:` names an initiative (`atlas`, `doctor`, `guild` 4, `herald`, `marshal`, `mason`, `scribe`,
  `steward` 4, `warden`).
- Renamed calls (`store.initiative_project(` and `store.deferred_work_project(` to `store.project_slug(`):
  `capability_effect.py` 2, `chain.py` 4, `one_chain.py` 5, `hunk_survival.py` 1, `scripts/deferred_work_baseline.py`
  3, and the tests `test_sources_store.py`, `test_sources_chain_deferred_work.py`,
  `tests/scripts/test_detectors_blocking_steps.py`.
- New meta-test `tests/meta/test_store_keeps_one_project_name_helper.py`: an AST scan for an identifier, an imported
  name, a definition or a string constant that is a removed name, over Doctor's package and its tests; it reads
  nothing outside the package (a first cut that also scanned `scripts/` and `tests/` redded steward's trigger-map
  ratchet, and was cut back in `6c64bc9a9c`), so the two callers outside are held by the grep check. The removed
  names are spelled there in parts, so the grep check finds no line in the guard itself.

## Verification

- `python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py
  src/shared/packages/pyforge-doctor/tests/meta -q` (doctor env, lane sources): passes.
- `grep -rnw initiative_project src scripts tests` and the same for `deferred_work_project`: no line.
- The `--json` findings of the sources over the live tree before (`a721086793`) and after are compared (Result).

## Result

Red first, against the store as it stood (`a721086793`), log `~/.cache/pyforge-wave2-work/w3-doctor-b/red-83-17.log`:
10 failed: the kept-and-removed check and the package scan of the new meta-test, `project_slug` raising for `nobody`,
`pyforge-nobody`, `pyforge-guild` and `""` (4), `initiative_prefixes` following `initiative_rel` (monkeypatched),
and a Dream owner of `nobody` and of `pyforge-guild` (2). Green on the store as it stood, and so pins, not red: the
planted-caller tests (they exercise the guard's own detector), the value test that each `initiative_prefixes` folder
is the one `initiative_rel` gives (the two derivations agreed in value), and the valid owners.

Findings unchanged: `python -m pyforge.doctor.sources <source> --json` over the live tree at `a721086793` and at
`9a17134506`, for the 17 sources whose modules call a changed name (`ledger-regression`, `ledger-direction`,
`story-status`, `dream-chain`, `spec-surface`, `deferred-work`, `bmad-output-hygiene`, `due-for-verification`,
`dreams-hygiene`, `capability-effect`, `status-body-consistency`, `chain-sprawl`, `fr-without-cap`,
`fold-complete`, `hunk-survival`, `ticket-trace`, `spec-lint`): 15 equal finding for finding (exit codes equal);
`hunk-survival` equal once the HEAD sha in its range is masked; `spec-surface` holds all 31 earlier findings and 7
more, the `drift` findings for this Story's own changed files (the lead's surface reconcile). The snapshots are in
`json-before/` and `json-after/` of the scratch folder.

`grep -rnw initiative_project src scripts tests` and `grep -rnw deferred_work_project src scripts tests`: no line.

### Reviews and `done`, 2026-12-17 (the lead session)

- Two passes by one separate session (operator ruling (bx)), with Story 83.15 of the same lane. The full review: PASS,
  one low deferral, the untested definition branch of the guard's `_names`. The narrow re-review, which judged Story
  83.15's send-back fixes and this Story's pin of that branch: PASS. As the reviewers measured: no caller of the two
  removed names is left in `src/`, `scripts/` or `tests/`; every `project_slug` call site takes a name the store
  yields, and an instrumented run over doctor's package and live halves raised only for the seven deliberate test
  inputs; nine sources' findings byte-identical before and after the code commit; 13 mutants, 10 killed and 3
  survived, two equivalent and the definition branch, which the fix round's test kills (with its three mutants);
  doctor's package half 3230 passed, live half 1632 passed, `tests/meta` with the store tests 1906 passed after the
  fixes.
- Two of the review's notes are information only and stay so: the two callers outside the package
  (`scripts/deferred_work_baseline.py`, `tests/scripts/test_detectors_blocking_steps.py`) are held by the Story's grep
  command and no test, because the trigger-map ratchet forbids that scan in the package half; and the first line of
  `project_slug` repeats a validation `execution_dir` also makes, which is harmless.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): `project_slug` stays, raising for a name that is not an initiative; `initiative_prefixes` is
  derived from `initiative_rel`; `initiative_project` and `deferred_work_project` go; `StorySurfaceCitation` gains
  `status`. Marshal Story 139.27's lane was cut from this lane's `3863529cdd`, and both merged.
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `6a8cf68320` (lane commits
  `9a17134506`, `6c64bc9a9c`, `3863529cdd`, `bb1921f3fd` and `ccca980523`, with Story 83.15's).
- Open: nothing of this Story's; the one deferral was pinned in the fix round.

## Spec Change Log

- 2026-12-17, after review (passed; fix-now items in `bb1921f3fd`): the guard gained a test that a function, a
  coroutine or a class taking a removed name back is named by its line (its `elif False` mutant fails,
  `red-83-17-review-definition.log`); the plan names DOCTOR-CAP-104 in its text, as the done plans of this epic do
  (plans carry no `covers` field), so `ticket-trace` reads no new gap.
