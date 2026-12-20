---
title: "139.25: deploy's spec promotion, recover-spec, refresh-feed and reconcile's promotion half retire or read the ticket tree"
type: chore
ticket: 25
created: '2026-12-17'
status: done
story: 139-25-deploy-s-spec-promotion-recover-spec-refresh-feed-and-reconcile-s-promotion-half-retire-or-read-the-ticket-tree
spec: spec-pyforge-marshal
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/land.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/config.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/promotion.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/schemas/policy.json", "src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py", "src/shared/packages/pyforge-marshal/tests/unit/test_deploy_renderers.py", "src/shared/packages/pyforge-marshal/tests/unit/test_land.py", "src/shared/packages/pyforge-marshal/tests/unit/test_status.py", "src/shared/packages/pyforge-marshal/tests/unit/test_promotion.py", "src/shared/packages/pyforge-marshal/tests/unit/test_findings.py", "src/shared/packages/pyforge-marshal/tests/unit/test_policy.py", "src/shared/packages/pyforge-marshal/tests/unit/test_cli.py", "src/shared/packages/pyforge-marshal/tests/unit/test_deferral_batch_2026_11_29.py", "src/shared/packages/pyforge-marshal/tests/meta/test_ticket_status_literals_stay_in_the_table.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/main.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/retire.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/deferred_work.py", "src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py", "src/shared/packages/pyforge-core/tests/meta/test_verdict_lattice_sole_ownership.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md", "tests/durations/pyforge-marshal.json", "scripts/v6_planning_path_baseline.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/tickets.toml
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-a-landing-marks-the-plan-done-and-reads-no-feed-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md
  - docs/dreams/pyforge-marshal.md
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
warnings: []
deferred:
  - summary: "VcsPort.path_has_uncommitted_changes has no caller in marshal's src once deploy's promotion scan is gone; the port method, its git adapter and the adapter's tests should go together, and the adapter and its tests are in marshal lane a's region"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/vcs.py:386` (the port method), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py:1266` (GitVcs) and `src/shared/packages/pyforge-marshal/tests/unit/test_vcs_git.py:1790` (its tests); its one caller was cli/deploy.py's `_already_promoted_keys`, removed by this Story; the fakes in `tests/unit/test_deploy.py`, `tests/unit/test_init.py` and `tests/meta/test_ad11_write_boundary.py` still define it"
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/vcs.py:386"
    severity: low
  - summary: "cli/land.py's _resync_home_branch docstring still names _run_resync_if_enabled, the feed resync step this Story retired; the line sits beside marshal lane a's edit of _parse_sprint_ledger_statuses, so it is left for the integration"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/land.py:1481` (`the SAME ``landing_resync`` toggle ``_run_resync_if_enabled`` already`); proposed: `the ``landing_resync`` policy toggle (which marshal Story 139.25 kept for this alone)`"
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/land.py:1481"
    severity: low
  - summary: "teardown's AD-29 promotion branches in cli/init.py read a seam that now always answers nothing unreachable: _unreachable_promotions, the --abandon path and the unreachable halves of MRS-TEARDOWN-003, -004 and -005 can retire with a Story that owns cli/init.py"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py:2175` (`_unreachable_promotions`, delegating to `cli/deploy.py`'s `unreachable_promotions_for_slug`, which returns `()` since this Story) and `:2582` (its call in `run_teardown`)"
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py:2175"
    severity: low
  - summary: "docs and inventories outside the Surface still name the retired deploy verbs or their lock: the tier-3 reader inventory, the gitignore entry for the promotion lock, the dossier, the infographic decks, and the generated flag inventory"
    evidence: "`docs/foundry/tier3-readers.toml:399`; `.gitignore:832` (`_bmad-output/projects/*/planning-artifacts/specs.lock`, which nothing creates now); `docs-site/src/content/dossier/dossier.yml:1035`; `presentations/pyforge-marshal/project/PyForge Marshal Infographic standalone.html:763`; `docs/governance/flag-inventory/pyforge-marshal.md:31` (generated)"
    location: "docs/foundry/tier3-readers.toml:399"
    severity: low
  - summary: >-
      Code comments beside the corrected docstrings still name the retired `_gather_claimed_commits`,
      `_scan_promotions` and `run_promote`.
    evidence: |-
      2026-12-17, the narrow re-review of Story 139.25's fixes; the owner is the polish pass that follows marshal Story
      139.20's skill rebuild. `cli/retire.py:258`, `cli/deploy.py:886` and `:1736`, `cli/status.py:1648` and `:2894`,
      and `core/promotion.py:413` hold them.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/retire.py:258
    severity: low
  - summary: >-
      A block comment of `core/status.py` still describes `run_reconcile_completions` reading
      `HarnessPort.ledger_story_statuses` and the ledger's text, and `not_loop_native_completions` has no caller left in
      `src`.
    evidence: |-
      2026-12-17, the narrow re-review of Story 139.25's fixes; the owner is marshal's ledger-retirement Story. The
      comment dates from Story 139.6, not this one; `not_loop_native_completions` is at `core/status.py:1881`.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py:1824
    severity: low
---

# 139.25: deploy's spec promotion, recover-spec, refresh-feed and reconcile's promotion half retire or read the ticket tree

## Intent

`marshal deploy` read or wrote the v6 planning store at four sites and kept a Tier-3 feed verb, so a hand landing
reconciled by `deploy reconcile-completions` ended with a second commit that copied a Tier-3 spec into
`planning-artifacts/specs`. After this Story no verb of `deploy` reads the v6 store or a feed and no second commit
follows a landing. Each verb was judged by the Story's one rule: a verb whose product is a file the ticket tree already
holds retires; a verb that answers a question about a landed ticket reads the plan.

| Verb or site | Outcome | Why |
|---|---|---|
| `deploy promote` (`run_promote`, `_execute_promotion_plan`, the Story 4.9 lock, Story 83.20's orphan rules) | retired | Its product is a tracked copy of a spec; a plan is tracked in the ticket tree from its first write, so there is nothing to copy. |
| `_scan_promotions` (read and write sides) | retired | Its only remaining readers were promote, reconcile-completions' corroboration and teardown; none needs the tracked-archive read on the tree. |
| `deploy recover-spec` | retired, both halves | The snapshot half searches Tier-3 run folders for a spec no v7 session writes there; the fallback rebuilt a spec from `epics.md`, which the store no longer holds, while a ticket with no plan keeps its contract in its `tickets.toml` entry and git holds every version of a plan. No half answers a question the tree does not. |
| `deploy refresh-feed` (`reconcile_feed`, `_gather_claimed_commits`, `_run_resync_commands`) | retired | It reconciled git against bmad-loop run claims and ran the feed-refresh commands; the feed is gone and the loop runs nothing on the tree. |
| `marshal land`'s resync step (`_run_resync_if_enabled`, `data["resynced"]`) | retired | It was refresh-feed's core run in-process. |
| `landing_resync_commands` policy key | retired | Its only reader was refresh-feed's resync step; a project file that sets it now reads `MRS-POLICY-001`, as any key the policy never had. |
| `landing_resync` policy key | kept | It also gates `_resync_home_branch`, the loop home's fast-forward to `origin/<base>`: a git question no plan answers. |
| `deploy reconcile-completions` | kept, reads the tree | Its mark half answers "which ticket landed by hand is not yet done"; it keeps its git merge evidence and takes the ticket's plan join in place of the spec's corroboration; its promotion half is gone. |
| `unreachable_promotions_for_slug` (teardown's AD-29 seam) | kept, answers `()` | `cli/init.py` (outside the Surface) still calls it; a plan is tracked, so no paper trail waits for a promotion. Deferred: the init-side branches. |

## Boundaries & Constraints

- Lane a owns `cli/dispatch.py`, `cli/drain_plan.py`, `core/dispatch_fleet.py`, `cli/land.py` around `:1466` and
  `adapters/vcs_git.py`; this Story changes `cli/land.py` only at its module docstring, the `land` help text, the two
  resync call sites, the local import from `cli/deploy.py`, the retired `_run_resync_if_enabled` (formerly
  `:1617-1648`) and the text renderer. The docstring line of `_resync_home_branch` that names the retired step and the
  orphan `path_has_uncommitted_changes` (whose adapter is in `vcs_git.py`) are deferred to the lead.
- Every `MRS-DEPLOY-*` code stays registered and classified (001, 002, 004, 005, 019, 020, 023 and 028 are emitted by
  nothing now; `MRS-STATUS-001` too); no code is reused or added, no exit code is added, and no verb replaces a retired
  one. `core/findings.py` and `core/verdict.py` are unchanged (the verdict module is cited by line in the compiled
  marshal skill).
- `reconcile-completions` keeps `MRS-DEPLOY-024` (unreadable tree) and `MRS-DEPLOY-026` (a hand-landed ticket of the
  station whose plan the tree does not hold) and its `missing_from_ledger`, `advanced` and `advanced_count` payload keys;
  `promoted`, `promoted_count` and `lock_contended` leave the payload, and `data_version` stays 1. A merged key that no
  ticket of the station carries is silent, as a git match without a corroborating spec was.
- Files changed outside the minted Surface, each needed by the key's retirement or a removed constant:
  `cli/config.py` (two key lists), `tests/unit/test_cli.py` (the printed-key list and count),
  `tests/unit/test_deferral_batch_2026_11_29.py` (it imported the removed `_EVIDENCE_SPEC_COMMITTED`),
  `tests/meta/test_ticket_status_literals_stay_in_the_table.py` (its ratchet asked for `core/status.py`'s pin to drop
  from 6 to 5) and `scripts/v6_planning_path_baseline.toml` (pruned by the check's own `--prune`). Minted Surface files left unchanged:
  `ports/fs.py`, `ports/vcs.py`, `core/findings.py`, `core/verdict.py`, `tests/unit/test_adapters_cli.py`.

## Acceptance Criteria

- Given a kit-built ticket tree whose ticket 5.9 is `in-review` or `built` and landed by a route marshal did not drive,
  with its pre-move Tier-3 spec still on disk, when `deploy reconcile-completions` runs over a recording file port and a
  fake version control port, then it marks the plan `done` through `mark_plan_done_on_origin_main`, makes no write under
  `planning-artifacts` and no commit.
- Given `marshal deploy promote|recover-spec|refresh-feed`, then each is refused as any unknown verb with marshal's usage
  exit code before any handler runs.
- Given a landing with `landing_resync` at its default, then no feed is reconciled and the payload has no `resynced` key.
- Given a project policy that sets `landing_resync_commands`, then compose reports `MRS-POLICY-001` and the effective
  policy has no such field; `landing_resync` still composes `true`.
- Every `MRS-DEPLOY-*` code the retired verbs emitted, and `MRS-STATUS-001`, stays registered at its contract tier.
- `git grep -n -e planning-artifacts -e epics.md` over `cli/deploy.py`, `cli/land.py` and `core/promotion.py` prints
  nothing; `contract.md` lists the surviving deploy verbs only; the removed tests' ids leave
  `tests/durations/pyforge-marshal.json`; `v6-planning-path-check` exits 0 with `cli/deploy.py` and `test_promotion.py`
  pruned from its baseline.

## Binding

- `src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py::test_reconcile_completions_marks_the_plan_and_promotes_no_tier3_spec`
- `src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py::test_a_retired_deploy_verb_is_refused_as_an_unknown_verb`
- `src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py::test_unreachable_promotions_for_slug_reads_nothing_unreachable`
- `src/shared/packages/pyforge-marshal/tests/unit/test_land.py::test_a_landing_runs_no_feed_resync`
- `src/shared/packages/pyforge-marshal/tests/unit/test_land.py::test_an_already_landed_wave_runs_no_feed_resync`
- `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py::test_writer_tokens_still_present_in_cited_sources`
- `src/shared/packages/pyforge-marshal/tests/unit/test_policy.py::test_landing_resync_commands_is_retired_and_reads_as_an_unknown_key`
- `src/shared/packages/pyforge-marshal/tests/unit/test_findings.py::test_the_codes_of_the_retired_deploy_verbs_stay_registered_and_classified`
- `src/shared/packages/pyforge-marshal/tests/meta/test_public_contract.py`, `tests/meta/test_cli_tool_parity.py`

## Verification

- `pytest src/shared/packages/pyforge-marshal/tests/unit/test_deploy.py src/shared/packages/pyforge-marshal/tests/unit/test_land.py src/shared/packages/pyforge-marshal/tests/unit/test_policy.py src/shared/packages/pyforge-marshal/tests/unit/test_findings.py -q` (in `-e pyforge-marshal`)
- `git grep -n -e planning-artifacts -e epics.md -- src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/land.py src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/promotion.py` prints nothing
- `pixi run -e pyforge-guild v6-planning-path-check` exits 0
- both marshal suites (`pyforge-marshal-test`, `pyforge-marshal-live-test`) and `lint-types`

## Result

Built 2026-12-17 on branch `v7-w3-marshal-b` from `6211c987f1` (commits `5a92351e2e`, `cc434248eb`, `f37ef6d637` and this plan).
Closes DW-marshal-139-6-4.

- Red first (logs in the build session's scratch folder): the reconcile test failed on unchanged code on the spec copied
  into `planning-artifacts/specs`; the retired-verb test returned 0 for all three verbs; the land test saw one call of
  the feed core; the policy test saw no `MRS-POLICY-001`; the codes test is green on unchanged code and red with
  `MRS-DEPLOY-023` planted out of the registry.
- Test ids: 196 ids left `tests/durations/pyforge-marshal.json` (156 of tests this Story removed, 40 of tests earlier
  Stories had removed from the same files); the new tests' ids are not added (the file is written by its own timing run).
- `cli/deploy.py` and `tests/unit/test_promotion.py` left the v6 path baseline; `test_deploy.py`, `test_land.py` and
  `test_status.py` still name a v6 path for their fixtures and stay in it.
- Suites, lane code on the lead's environments: the package half 14,149 passed and 17 skipped (unit and meta) plus
  27 passed and 4 skipped at the start, 14,011 passed and 17 skipped plus 27 passed and 4 skipped at the end; the live
  half 639 passed at both; no failing id at either end. Both cross-station ratchets pass at both ends (core 18, steward
  69); the planning-store resolver guard passes (15); `mypy -p pyforge.marshal` reports no issue; `ruff check` and
  `ruff format --check` are clean on every changed Python file; `v6-planning-path-check` exits 0; the Then's `git grep`
  prints nothing. `tickets.py status` on the marshal initiative exits 0 and reads this ticket `in-review`.

## Spec Change Log

- 2026-12-17 (build): capability text for the lead to amend through `bmad-agent-po` with the decision on the
  initiative's memlog: MARSHL-CAP-4's clauses on spec promotion, recovery search and feed refresh, and MARSHL-CAP-162's
  "Story 4.1 spec promotion" and "spec promotion" (proposed sentences in the build hand-back).
- 2026-12-17 (review 1, send-back): (1, blocking) doctor's
  `tests/meta/test_bmad_drift_tier3_marshal_shapes.py` cited `cli/deploy.py`'s `-recovered.md` token as the writer of a
  Tier-3 story spec, which only `deploy recover-spec` wrote, so `test_writer_tokens_still_present_in_cited_sources`
  failed in doctor's live half; the row now cites `cli/spin.py`'s `stem = f"spec-{render_filename_slug(key)}"` and drops
  the recovered-copy shape (red on the previous commit, green after; the lead authorized the out-of-Surface edit).
  (2) `test_land.py::test_an_already_landed_wave_runs_no_feed_resync` covers the already-landed exit (red with the
  surviving mutant M16, `data["resynced"]` planted back there). (3) `schemas/policy.json`'s `landing_resync` text says it
  gates only the loop home's fast-forward. (4) Docstrings and comments naming retired functions were corrected in
  `cli/main.py` (same line count, so no skill anchor moves), `cli/retire.py`, `cli/status.py`, `cli/adapters.py`,
  `cli/land.py` (Story 4.13's lock constant and `_promote_deferred_work`; lane a's region near `:1466-1481` untouched),
  `cli/init.py` (same line count), `core/deferred_work.py`, `core/status.py` and pyforge-core's
  `test_verdict_lattice_sole_ownership.py`.
  Rerun on commit `772bed77c7`: marshal's package half 14,012 passed and 17 skipped plus 27 passed and 4 skipped, its
  live half 639 passed, doctor's live half 1,628 passed (its separate speed-budget run not repeated), both ratchets
  pass (core 18, steward 69), ruff check and format clean on every changed Python file; no failing id.

## Reviews and `done`, 2026-12-17 (the lead session)

- Two rounds by one separate session (operator ruling (bx)). The full review: SEND BACK on one finding, a doctor
  meta-test that cited the retired `-recovered.md` writer and so reddened doctor's live half; every criterion of the
  ticket and the plan met on the code. The narrow re-review of the fixes: PASS. As the reviewers measured: marshal's
  package half 14011 passed, 17 skipped, then 14012 with the new land test; the live half 639 passed; doctor's live
  half 1 failed, then 1628 passed; the three retired verbs each exit 2 as an invalid choice; `reconcile-completions`
  on a scratch clone with its own origin advanced one plan in one commit and reported the merge with no plan
  (`MRS-DEPLOY-026`); 196 durations ids removed, none of a collected test; 17 mutants, 16 killed, and the survivor
  M16 killed by the fix round's test; the docstring fixes are docs only (the code's AST unchanged), and no line the
  compiled skill cites moved.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the builder's seven decisions stand; the out-of-Surface doctor row is fixed now; at
  integration `VcsPort.path_has_uncommitted_changes`, its git adapter, its tests and fakes are removed and
  `cli/land.py`'s resync docstring names the `landing_resync` toggle this Story kept (`190db82d8d`), which settles the
  plan's first two deferrals; the close renders MARSHL-CAP-4 and MARSHL-CAP-162 to what is built and marks the
  requirement lines of FR-30, FR-31 and FR-33 retired (`d469c8e124`).
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `3eae14f084` (lane commits
  `5a92351e2e` to `dfb426376f`), then `190db82d8d`.
- Open: four low deferrals (above): teardown's unreachable promotion branches, the docs and inventories that still
  name the retired verbs, the leftover comments and `core/status.py`'s ledger comment. The flag inventory's report for
  marshal is regenerated by the lead after marshal Story 139.20. DW-marshal-139-6-4 is resolved in the wave's closeout.

## Covers (v7 ids)

Named 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200), so that the plan carries every id its entry covers: `MARSHL-CAP-229`.
