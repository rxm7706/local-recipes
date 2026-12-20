---
title: '44.9: the team-memory rules that name a retired artifact are re-pointed or archived'
type: chore
ticket: 9
created: '2026-12-17'
status: done
story: 44-9-the-team-memory-rules-that-name-a-retired-artifact-are-re-pointed-or-archived
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: [".claude/memory/feedback/", ".claude/memory/reference/", ".claude/memory/hubs/chain-planning.md", ".claude/memory/hubs/landing-ledger.md", ".claude/memory/hubs/reference.md", ".claude/memory/hubs/skills-tooling.md", ".claude/memory/README.md", "archive/.claude/memory/", "docs/reference/agent-memory-lifecycle.md", "src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_retired_names.toml", "src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py", "scripts/v6_planning_path_baseline.toml"]
context:
  - src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_retired_names.toml
  - .claude/memory/README.md
  - scripts/v6_planning_path_check.py
  - scripts/v6_planning_path_baseline.toml
  - docs/foundry/capability-id-map.yaml
warnings:
  - >-
    The scribe CLI has no verb that edits a record in place or archives one (Story 44.10's plan says the same): the
    17 in-place edits and the six archive moves are hand edits and `git mv`, as `.claude/memory/README.md` § When to
    prune allows; the two recaptures ran through `scribe capture --hub --description`.
  - >-
    The suites ran in the lead's `pyforge-scribe` environment without `-n auto`: that environment carries no
    pytest-xdist (the guild and ci environments do). Same command, serial.
deferred:
  - summary: >-
      Twenty team-memory records outside Story 44.9's literal list name a retired artifact in their rule paragraph or
      *How to apply* and are classed only provisionally; none is edited
    evidence: |-
      2026-12-17, Story 44.9's phase 1 table, tier C of `/home/rxm7706/.cache/pyforge-wave2-work/w3-scribe-44-9/classes.md`
      (12 re-point in place, 2 archive held for the Tier-3 feed, 6 keep text), found by `scripts/v6_planning_path_check.py`
      and by the closed list; the lead session's decision of 2026-12-17 ruled tiers A and B only. Each stays in the scribe
      lane of `scripts/v6_planning_path_baseline.toml` with the reason 'waits on the follow-up Story'. A reading of the
      table's two memlog rows (`a-union-merge-of-a-memlog-keeps-both-sides-frontmatter-updat`, `agents-record-memlog-entries-as-their-own`)
      is due first: `docs/reference/agents-md-on-trigger.md:461` shows `scripts/memlog.py append --workspace` is still the
      v7 route, so the table's 'memlog.py retires' reading for them was wrong and they may need no edit. Named follow-up
      Story, not minted here: 'the tier C team-memory rules that name a retired artifact are re-pointed, held or archived'
      (scribe, after 44.9).
    location: .claude/memory/feedback/parallel-mint-agents-brief.md:8
    severity: low
  - summary: >-
      Four team-memory records that govern the Tier-3 feed or the loop home stay as written until marshal retires the feed
    evidence: |-
      2026-12-17, the lead session's decision and Story 44.9's Phase 2 reads. `copy-tier-3-feeds-between-worktree-and-primary-by-exact-key`
      and `keep-chain-keys-out-of-the-feed-until-the-chain-merges` (kept-list rows, class 3 for now) and, outside the kept
      list, `flip-the-story-to-done-before-asking-to-merge` and `feed-reports-intent-run-reports-fact`, because the task
      `sprint-ledger-sync` (`pixi.toml:1918`) and `scripts/promote_sprint_status.py` still exist at this tip and the feed
      retires with marshal Stories 139.24 (a bmad-loop release that adds a ticket mode) and 139.26. The loop-home
      record `a-loop-home-needs-the-top-level-bmad-output-implementation-a` is held too: its reason names the removed
      `_bmad/bmm/config.yaml`, and `marshal init` still writes the link (`cli/init.py`), so what a v7 loop reads there is
      marshal 139.24's to settle (Phase 2 read, class changed from re-point to held). Each is archived or reworded when
      those Stories land; the two kept-list rows then go and `KEPT_ROW_LIMIT` falls with them.
    location: .claude/memory/feedback/copy-tier-3-feeds-between-worktree-and-primary-by-exact-key.md:8
    severity: low
  - summary: >-
      The record `spec-md-renders-need-operator-approval-in-session` was archived on one observation, a render of two
      status tags into a ticket's requirement line that met no refusal; a write to a ticket's requirement lines under
      the permission classifier was not measured, so the rule may need recapturing for tickets.
    evidence: |-
      2026-12-17, the separate review of Story 44.9 (its fifth deferral, a watch); the owner is scribe. The observation
      is the close of steward Story 164.16 (`initiative-pyforge-steward.md`, STEWRD-CAP-151's two tags); the v7 gate on
      those lines is `.claude/hooks/pre-shell.py` (a decision entry in the memlog first) and the policy of `AGENTS.md`.
      If a classifier refusal shows up, the rule is recaptured for tickets.
    location: archive/.claude/memory/feedback/spec-md-renders-need-operator-approval-in-session.md:8
    severity: low
  - summary: >-
      No test holds that each hub line of the team memory equals its record's description; scribe's index test passed
      with a hub line edited to differ.
    evidence: |-
      2026-12-17, the separate review of Story 44.9 (a note older than the Story, a gap in Story 44.8's index test);
      the owner is scribe. With one hub line edited, `test_team_memory_index.py` still passed (18); the reviewer's own
      script found 0 mismatches over 332 hub lines and 332 records.
    location: src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py:132
    severity: low
---

## Intent

**Problem:** the retired-name test (Story 44.8) holds 19 files on a kept list because their rule line or *How to apply*
names an artifact the v6-to-v7 move retired. Every one of them sends a session to a file, a command or a skill path that
no longer resolves in v7, and the kept list may only shrink.

**Approach:** classify each listed record once, as the Story's When defines the classes, show the operator the table, and, on
the operator's yes, apply it.

- **Class 1, re-point.** 1a: an edit in place where only a path or a command name moves (the precedent is Story 24.5; a
  record that names a skill's file by a `.claude/skills/` path goes to `.agents/skills/`, ruling (bd)). 1b: a new record
  captured with `scribe capture` and the old one archived, where the rule itself changes; its *Why* keeps its dates and old
  names.
- **Class 2, archive.** `git mv` to `archive/.claude/memory/<type>/` and the hub line removed, only where the rule has no v7
  form: the thing it governs is gone in v7 with no counterpart (ruling (bk), 'Only where the rule has no v7 form
  (Recommended)').
- **Class 3, keep.** An operator ruling or a project state keeps its text; its kept row stays, with its reason.
- **No class.** A name that sits only in a *Why* paragraph or a dated history sentence stays as written (README § When to
  prune); it is not judged by the test.

**Scope read.** (A) the 19 files of the kept list, 15 of them records; (B) the Given's additions: the records naming a
path below `.claude/skills/`, the one naming the project switch script, the capability ids in the v6 form, and the record
the 2026-12-12 amendment names; (C) the other records `scripts/v6_planning_path_check.py` finds in team memory, beyond
the Story's literal list, shown so the operator can decide whether they join. Every v7 form a proposal relies on was read in
the tree and is named beside it in the table.

**Phase 2 (applied 2026-12-17, ruling (cv) 'Pre-approve as classified (Recommended)', with the lead session's decisions).**
Tiers A and B only (26 records), plus the record that v7 is not installed. The lead's decisions: the Tier-3 feed records and
`feed-reports-intent-run-reports-fact` are held as written; `spec-md-renders-need-operator-approval-in-session` is archived
(v7 has no SPEC.md; the lead rendered two status tags into `initiative-pyforge-steward.md` by an anchored script on
2026-12-17, commit `490870de55`, with no refusal); the amendment record is rewritten in place; the not-installed record is
archived. Tier C is not edited (a `deferred:` entry names a follow-up Story).

## Boundaries & Constraints

**Always:**
- Phase 2 started on the operator's yes (ruling (cv), 'Pre-approve as classified (Recommended)'); the table and the diff go to the operator in the pull request.
- Read each verdict from an exit code; `test_team_memory_retired_names.py` and `test_team_memory_index.py` exit 0 at the end.
- A record a live surface cites keeps its path or the citing line moves in the same change; no record is deleted; each new
  record states one rule, with its description given (at most 120 characters).

**Never:**
- Never edit a tier C record in this Story, and never move a record the lead session held.
- Never capture a capability citation in the prefixed form here; steward Story 165.13 owns it, and the table names each
  citation that Story has not moved.

## Acceptance Criteria

**Given** the kept list of Story 44.8 and the Story's additions
**When** each listed record is read once and put in one of the three classes, the table is shown to the operator, and, on the
operator's yes, each class 1 record is re-pointed, each class 2 record is moved with `git mv` and its hub line removed, and
each class 3 record keeps its text
**Then** the kept list is empty or holds only class 3 rows, each with its reason; `test_team_memory_retired_names.py` and
`test_team_memory_index.py` exit 0; every hub line equals its record's description and every new or re-pointed description is
at most 120 characters; `MEMORY.md` stays within 60 lines and each hub within 200; `git diff --stat` shows no change under
`archive/.claude/memory/` other than the moved files
**And** the Story stops and asks before the first move if the operator's yes is not given in the session

## Verification

Each verdict is read from its exit code, in the lane `v7-w3-scribe-44-9`, with the lead's `pyforge-scribe` environment and
`PYTHONPATH` set to the lane's `pyforge-scribe/src`, `pyforge-core/src` and `scripts/`.

- `pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py`: exit 0, 76 passed (the 73 of Story 44.8 and the three floor cases below).
- `python scripts/v6_planning_path_check.py`: exit 0 ('ok'), with the 18 stale team-memory rows pruned and each remaining team-memory row (25) holding a written reason.
- Scribe's package half (`tests/unit tests/meta -m "not slow and not live_tree"`) and live half (`-m "live_tree and not slow"`), at the start commit `59fec72643` and at the end: package 573 passed, 5 skipped, 0 failed, both times; live 434 passed, 1 skipped, 0 failed at the start and 437 passed, 1 skipped, 0 failed at the end (the three new floor cases). No failing id at either end, so no new failing id.
- The two cross-station ratchets at the end: `pyforge-core/tests/meta/test_station_exclusions_only_shrink.py` (core env) 18 passed; `pyforge-steward/tests/meta/test_station_tests_trigger_map.py` (steward env) 69 passed.
- `ruff check` and `ruff format --check` on the changed Python file: clean; `mypy` on it: no issues.

**Red first** (logs under `/home/rxm7706/.cache/pyforge-wave2-work/w3-scribe-44-9/`):
- The Then 'the kept list holds only class 3 rows', judged on the unedited tree with the 7-row list it ends on: `red-kept-before.log`, exit 1, 21 findings (each re-pointed or archived record named); the same judgement after the edits is the live test, green.
- The floor and the bound, against a stub: `red-floor-and-bound.log`, 3 failed and 55 passed (`test_the_floor_names_a_folder_that_holds_no_hub_and_no_record`, `test_the_floor_names_each_shortfall_on_a_tree_that_holds_less`, `test_the_kept_list_stays_within_its_bound`); green after: `green-floor-and-bound.log`, 76 passed.

Not run here, by the brief: `pr-preflight`, `detectors-ci`, `docs-currency-check` and the regeneration of a generated page (the lead's).

## Result

**Built and committed; ready for review.** Commits on `v7-w3-scribe-44-9`: `59fec72643` (the draft plan), `d910156d58` (the records, hubs, archive moves and kept list), `0a61f90407` (the test's bound and floor), `a52b6f9d44` (the baseline), and the one that writes this section.

**The class table, final counts** (tier A is the kept list's 15 records, tier B the Given's and the amendment's additions; tier C was not edited, except the one record the lead ruled archived):

| Class | Applied | Records |
|---|---|---|
| 1a re-point in place | 17 | A (8): `a-fix-forward-story-joins-its-done-epic`, `a-stamp-cannot-clear-an-ungoverned-finding`, `grep-the-chain-for-every-renamed-literal`, `merge-a-story-pr-with-the-marshal-subject-gh-pr-merge-merge`, `point-cfe-scripts-at-a-worktree-with-cfe-recipes-root`, `put-run-wide-bmad-skill-facts-in-bmad-custom-toml`, `renumber-a-cfe-retro-that-lands-second-on-one-version`, `verify-every-project-a-command-mutates`. B (9): `upgrade-bmad-core-and-the-skf-custom-module-only-through-pix` (the amendment), `after-a-station-skill-is-updated-or-rebuilt-set-the-version`, `bmad-runs-cfe-retro`, `commit-cfe-surface-changes-alone-under-a-retro-subject`, `deleting-or-adding-lines-in-a-module-that-a-compiled-station`, `mason-cfe-surface-check-judges-every-commit`, `running-skf-update-skill-skill-forge-3-0-0-on-a-station-skil`, `bmad-skill-customization-mechanics-verified-live-2026-09-10`, `docs-link-validator-reads-any-md-target-as-a-docs-file` |
| 1b recapture, old archived | 2 | `word-bookkeeping-memlog-lines-as-surface-reconcile` (A), `the-bmad-6-12-core-installer-clones-a-custom-module-s-reposi` (B); new records `a-memlog-event-line-that-begins-surface-reconcile-or-story-n` and `a-bmad-apply-lays-skill-forge-s-skills-skf-and-the-shared-an`, captured with `scribe capture --hub` |
| 2 archive (`git mv`, R100) | 4 | `add-story-to-existing-epic-no-skill-fits`, `cap-block-under-constraints-breaks-ad-citation`, `spec-md-renders-need-operator-approval-in-session` (A); `bmad-v7-is-not-installed-here-before-any-work-that-names-v7` (tier C, the lead's item 5). With the two recaptured, six files moved |
| 3 keep text | 4 | `operator-ruling-d27-of-2026-11-29-harness-parity-and-burn-do` (a ruling); held, class 3 for now: `copy-tier-3-feeds-between-worktree-and-primary-by-exact-key`, `keep-chain-keys-out-of-the-feed-until-the-chain-merges`, and `a-loop-home-needs-the-top-level-bmad-output-implementation-a` (a Phase 2 read changed its class: its reason names the removed `_bmad/bmm/config.yaml` and `marshal init` still writes the link) |

The kept list falls from 19 files to 7: `MEMORY.md`, `hubs/chain-planning.md`, `hubs/landing-ledger.md` and `hubs/project.md` (each for one line that carries a held or ruled record's description), and the three class 3 records `copy-tier-3-feeds-...`, `keep-chain-keys-...` and the D27 ruling, each with its reason. `KEPT_ROW_LIMIT` is 7 and a floor (10 hubs, 200 records) closes the vacuous pass; both close the two `deferred:` entries of Story 44.8's review.

**Held as written (no edit):** the feed records above and, outside the kept list, `flip-the-story-to-done-before-asking-to-merge` and `feed-reports-intent-run-reports-fact`: the task `sprint-ledger-sync` and `scripts/promote_sprint_status.py` still exist at this tip, and the feed retires with marshal Stories 139.24 (gated on a bmad-loop release that adds a ticket mode) and 139.26. Tier C (20 records not edited, provisionally classed) and the 12 records that name a retired artifact only in a *Why* or a dated history sentence stay as written; each of them that has a baseline row carries a written reason. Both go to the two `deferred:` entries above.

**Phase 2 reads, and what each changed.**
- `tickets.py add <epic folder>` on a scratch copy of a done epic (`epic-team-memory-capture-promotion`): accepted the entry (5 done, 1 planned), so the fix-forward rule's v7 form holds.
- `spec_surface_check.py:20-22`: a Spec is folded into its initiative ticket, which keeps `surface` as a mapping by Spec slug, so the `surface:` claim is the ticket's; a `surface:` edit is frontmatter, not a requirement or invariant line.
- `dispatch_land.py:1761-1790` and `mark_plan_done_on_origin_main`: a UI-default merge subject matches no shape, so marshal does not corroborate the landing and the plan's `done` mark is not written; the record's repair is re-run the landing or `tickets.py mark` in a follow-up PR.
- `agents-md-on-trigger.md:461` and `test_spec_not_behind_memlog.py:268`: the v7 test is `test_live_tree_no_initiative_ticket_is_behind_its_memlog`, and `scripts/memlog.py append --workspace` is still the v7 append route (the phase 1 table's 'memlog.py retires' reading for two tier C records was wrong; their deferred entry says so). `chain_currency_sweep_check.py` still judges a feeds edge whose two ends are files of their own, which the recaptured record says.
- `upgrade.py:1-30, 561, 646` and `.agents/skills/pyforge-steward/SKILL.md:112-119, 426`: the steward duty is `pixi run -e pyforge-guild pyforge steward upgrade bmad-core --target <ref>`; the apply still lays Skill Forge's `skf-*` folders and `shared`, `knowledge` from the package `pixi.lock` pins (`SKILL_FORGE_MODULE`).
- `cli/init.py`: `marshal init` still writes the `implementation-artifacts` symlink; `_bmad/bmm/` does not exist and `_bmad/config.toml` has no `implementation_artifacts` key.

**Files changed (for the lead's spec-surface reconcile).** `.claude/memory/`: 17 records edited, 2 captured, 4 moved to `archive/.claude/memory/` (6 files with the recaptured pair), the hubs `chain-planning.md`, `landing-ledger.md`, `reference.md` and `skills-tooling.md`, `README.md`; `docs/reference/agent-memory-lifecycle.md` (outside the Surface, as Story 44.8 did: one sentence on the kept list; its `verified:` date, 2026-12-17, already stood); `src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_retired_names.toml`; `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py`; `scripts/v6_planning_path_baseline.toml`. No capability text moves; no `SPEC.md`, memlog, Dream, ledger, `tickets.toml` or generated page is touched.

**Decisions for the lead.** (1) Two newly captured records carry the slugs the CLI derives from their text (`a-memlog-event-line-that-begins-surface-reconcile-or-story-n`), long but unique; rename is a `git mv` plus a hub-line edit if wanted. (2) The `landing-ledger.md` hub keeps its title and `MEMORY.md` line 19 unchanged, because the held feed records still live there. (3) The follow-up Story for tier C should start by re-reading the two memlog rows. (4) The docs page's `verified:` date was not moved; `docs-currency-check` is the lead's to run.

**What was not verified.** `pr-preflight`, `detectors-ci` and `docs-currency-check` (the lead's); the new records' wording against a second reader (the separate review's); the scribe suite under `-n auto` (no xdist in that environment).

### Reviews and `done`, 2026-12-17 (the lead session)

- One full review, by a separate session (operator ruling (bx)): PASS, no send-back, five deferrals. As the reviewer
  measured: package half 573 passed, 5 skipped; live half 437 passed, 1 skipped; the retired-name and index tests 76
  passed; the two cross-station ratchets 18 and 69 passed; `v6_planning_path_check.py` exit 0 with the baseline at 768
  rows (786 before, 18 removed, none added); every hub line equals its record's description (332 of 332, by the
  reviewer's script); six `R100` moves into `archive/` and no record deleted; each planted regression (an eighth or a
  sixth kept row, too few hubs or records, `epics.md` planted in a How to apply) fails the test it should.
- Applied under operator ruling (cv), 'Pre-approve as classified (Recommended)'.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): tiers A and B are applied (26 records) and tier C goes to a deferral; the feed and ledger
  records are held while `sprint-ledger-sync` and the promote script still exist; `spec-md-renders` and
  `bmad-v7-is-not-installed` are archived; `upgrade-bmad-core` is rewritten in place; `scripts/memlog.py append` stays
  the v7 append route, so the follow-up re-reads tier C's two memlog records; the long slugs the CLI derived are kept.
  At integration (`675abd1716`) the review's first and third deferrals were fixed rather than deferred: two records
  point at the live bookkeeping-line record, and that record cites `docs/reference/agents-md-on-trigger.md:461` for
  the append command. The review's fourth, the "Capability ids in the v6 form" section of the build's class table
  (corrected for the capability Story 14.8 cites, which keeps its bare v6 form in a dated sentence), goes in the pull request's body.
  DW-scribe-44-10-2, which this Story's archive closed, is resolved in the wave's closeout.
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `29f66d9492` (lane commits
  `59fec72643` to `481a616e6f`), then `675abd1716`.
- Open: four low deferrals (above): tier C's twenty records, the four held feed records, the archived render record
  on one observation, and no test of hub line against description.

## Spec Change Log

- 2026-12-17: minted as a draft with the classification method (phase 1); the class table was shown to the operator.
- 2026-12-17: `in-review`. Phase 2 applied on the operator's ruling (cv) and the lead session's decisions; the Result holds the evidence.

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-CAP-38`. The entry's `covers` in the ticket tree names it; the v7 trace reads the plan for each id its ticket covers.

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-24` (FR-57). Restored on the evidence of `archive-v6/epics.md` line 2097, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-38 (minted 2026-12-06; amended 2026-12-07); CAP-1 and CAP-36 realized, with CAP-36's clause on where a landing is recorded re-worded; FR-57; no AD moves.
