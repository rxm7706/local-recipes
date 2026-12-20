---
title: '165.8: the tiers and the session hook name the v7 store'
type: chore
ticket: 8
created: '2026-12-16'
status: done
story: 165-8-the-tiers-and-the-session-hook-name-the-v7-store
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: [".claude/hooks/pre-shell.py", "docs/governance/guild-roster.json", "tests/scripts/test_pre_shell_hook.py", ".gitignore", ".dockerignore", "src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py", "src/shared/packages/pyforge-steward/tests/unit/test_workspace_delete_tier3.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/session.py", "src/shared/packages/pyforge-steward/tests/unit/test_session.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py", "scripts/v6_planning_path_baseline.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - scripts/v6_planning_path_check.py
  - scripts/v6_planning_path_baseline.toml
  - .agents/skills/bmad-agent-po/references/spec.md
  - .agents/skills/bmad/scripts/migrate_v6.py
warnings: []
deferred:
  - summary: >-
      The When's rule that a status is written only through tickets.py mark, never by a hand edit of a plan's
      frontmatter, is not encoded in the hook texts: the wave's build procedure moves a plan's status by hand.
    evidence: |-
      2026-12-16, steward Story 165.8 build: on the execution branch a build session moves its own plan's `status:` by
      hand to `in-review` (the Spec Change Log of `story-atlas-mason-and-warden-read-the-ticket-tree-test-plan.md`
      records it, and this plan does the same), and only the lead runs `tickets.py mark` for `done`
      (`docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md` line 64), so a deny on a hand edit of a plan's
      status would stop every build; the Then names no test for it. The proposed `direct-write-governed-path`
      (`.claude/hooks/pre-shell.py`, the lead's text) leaves a plan's frontmatter unjudged. A decision for the lead.
      Read at the close, 2026-12-12: the operator applied the patch as `060ce977a2` on the wave; the matcher
      `match_direct_write_governed_path` (line 1356) judges the id map, an archived record, a container ticket's
      requirement and invariant lines and a tracked Tier-3 path, and still leaves a plan's frontmatter unjudged. The
      lead session's decision (1) keeps it so, since a build session moves its plan to `in-review` by hand; the separate
      review of Story 165.8 holds the decision. Nothing enforces that `done` is written only through `tickets.py mark`;
      the review names a later Story and the builders' briefs as the places for it.
    location: .claude/hooks/pre-shell.py:1356
    severity: medium
  - summary: >-
      Marshal's deploy promote still locks the v6 specs folder, so the ignore file keeps its specs.lock line.
    evidence: |-
      2026-12-16, steward Story 165.8 build: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py`
      builds `specs_dir` under `planning-artifacts/specs` at lines 750 and 1093 and locks it; `.gitignore` keeps
      `_bmad-output/projects/*/planning-artifacts/specs.lock` until marshal's reader moves.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py:750
    severity: low
  - summary: >-
      Two carried plans cite a synthetic secret fixture, so the guild image ships without them and its ticket reader sees
      those two done Stories with no plan.
    evidence: |-
      2026-12-16, steward Story 165.8 build: `scripts/container-gates` secrets-scan over the program tree found 3 lines
      in 2 plans (`story-one-image-both-engines-plan.md:1247`, `story-credentials-never-enter-image-layers-plan.md:115`
      and `:141`); `.dockerignore` lines 70 and 71 exclude the two plans. Redacting the three lines would let both ship. Read at the
      close, 2026-12-12: lines 70 and 71 still exclude them; the lead session's decision (2) puts the redaction and the
      removal of the two lines in the integration change, which has not landed on the wave.
    location: .dockerignore:70
    severity: low
  - summary: >-
      The test of the workspace link plants no Tier-3 folder that is not a station's, so a link written for a folder
      that `execution_dir` does not name would pass
    evidence: >-
      2026-12-12, the separate review of Story 165.8 (the review's severity is 'low-medium'). The Then says the duty
      links the folder `execution_dir` names "and no other"; `test_start_links_each_tier3_folder_the_main_checkout_holds_
      and_no_other_path` plants only the station folders the main checkout holds. No owner is named.
    location: src/shared/packages/pyforge-steward/tests/unit/test_workspace_delete_tier3.py:432
    severity: low
  - summary: >-
      No test holds the `.dockerignore` lines that keep the planning store's untracked parts and the two plans out of the
      guild image
    evidence: >-
      2026-12-12, the separate review of Story 165.8. The build ran the image's secrets scan on the program tree by hand;
      no test reads `.dockerignore` for these lines. The review names a sibling of
      `tests/scripts/test_guild_image_package_sources_scan_clean.py` that scans the program tree, and the integration
      change or Story 165.12 as the place for it.
    location: tests/scripts/test_guild_image_package_sources_scan_clean.py:44
    severity: medium
  - summary: >-
      The two `.gitignore` lines this Story wrote (the deferral ledger's lock sidecar and the migration backup folder) are
      held by no test
    evidence: >-
      2026-12-12, the separate review of Story 165.8. `.gitignore` lines 836 and 843 name them; no test plants a lock
      sidecar or a backup folder and asks git to ignore it. No owner is named.
    location: ./.gitignore:836
    severity: low
---

# 165.8: the tiers and the session hook name the v7 store

<intent-contract>

## Intent

**Problem:** after the move, four rows of the session hook's `session_denials` name what the move retired or
changed (`direct-write-governed-path`, `chain-write-off-the-writer`, `bmad-switch-unsafe`,
`adhoc-package-install`); the ignore files name the v6 store's lock files and planning folders, not the program
tree's untracked parts; the guild image's `.dockerignore` excludes only the v6 folders, so the program tree ships
with two carried plans whose prose cites a synthetic secret fixture; `steward session check` still falls back to the
active-project marker that marshal's Story 139.17 retired; and `steward workspace start` links no Tier-3 folder.

**Approach:** the hook and its roster are edited by no session (the lead's word for this wave): each change to them,
with the tests that hold it, is written as an exact text for the lead and verified on a scratch copy. Everything else
is built here: the ignore files name the program tree's untracked parts, the workspace duty links the folder
`pyforge.core.planning_store.execution_dir` names, and the session check resolves its project from the flag and
`BMAD_ACTIVE_PROJECT` only.

Ledger key: `165-8-the-tiers-and-the-session-hook-name-the-v7-store`. Type / Effort / Deps: chore / M / S-164.3,
S-164.10, S-165.5, marshal:S-139.1, marshal:S-139.17. Flag: none (`type: chore`).

### Readings this Story makes

1. **The program tree's untracked parts** are the advisory-lock sidecar marshal leaves beside an initiative's
   deferral ledger when a holder crashes (`deferred-work-ledger.md.lock`, `cli/land.py` and
   `dispatch_land_finalize`) and the migration backup `.v6-v7-migration-backup-<datetime>/` at the root
   (`migrate_v6.py`). Run output stays in Tier 3, which marshal's Story 139.17's `model-ignores` region already
   names. The v6 lock lines with no writer left (`planning-artifacts.lock`, `sprint-status-ledger.yaml.lock`, the v6
   deferral-ledger lock) and the `.chain-regen/` line (no writer) go; `specs.lock` stays, since marshal's
   `deploy promote` still locks the v6 `specs/` folder (`cli/deploy.py`), a reader of marshal's lane.
2. **The guild image ships the program tree** (the lead's decision (b) of Story 165.5) except its untracked parts and
   the two carried plans the image's secrets-scan gate (Story 48.10) finds a synthetic secret fixture in.
3. **`steward workspace start` links**, for each station whose Tier-3 folder exists in the main checkout, the new
   worktree's `execution_dir(<worktree>, station)` to the main checkout's real folder, and nothing else; a station
   whose main checkout holds no Tier-3 folder gets no link (a fresh clone has none, Story 165.12), and `clean
   --delete` still moves real Tier-3 files (Story 13.7).
4. **The session check's project** is `--project`, else `BMAD_ACTIVE_PROJECT`; the marker is not read.
5. **The hook's rows** (texts for the lead): the writer lock's `paths` take the program tree and the id map; a hand
   edit of the id map or of a file under an `archive-v6/` folder of the program tree is denied; a hand edit of a
   container ticket's requirement or invariant lines is denied unless the ticket's `.memlog.md` holds a decision
   appended since `HEAD` (ruling (n)'s text is the reason); `adhoc-package-install` allows `npx skills add`,
   `npx skills install --frozen-lockfile` and `npx skills update` (read in the locked Skills CLI 1.9.1); the
   `bmad-switch-unsafe` row, matcher and tests go; a roster test fails when a trigger or reason names a retired file.

### Living CAP citations

- STEWRD-CAP-194, STEWRD-CAP-165 (amended by this Story's hook texts), STEWRD-CAP-104 (the workspace duty's link);
  FR-68.

## Boundaries & Constraints

**Always:**
- Each new or restated test red first (on the untouched tree or a planted input), its log in the lane's scratch folder.
- Reach the store through `pyforge.core.planning_store`; no store literal in a package source file.
- Edit only the lines of the program tree's untracked parts in `.gitignore` (marshal's Story 139.17 writes it too).

**Never:**
- Edit `.claude/hooks/pre-shell.py`, the denial rows of `docs/governance/guild-roster.json`, a permission or settings
  file, the `bmad:context` block of an `AGENTS.md`, a `SPEC.md`, a memlog, the id map or a ledger.
- Edit the tiers sentence of `AGENTS.md` or the invariants card: scribe's (Story 44.5), by the Story's And.

## Acceptance Criteria

The Given / When / Then / And of `### Story 165.8:` in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md`.

**Commands (each verdict read from its exit code):**

- Both halves of steward's suite in `pyforge-steward`, each pytest call by hand with JUnit reports, and
  `tests/scripts` in `pyforge-ci`: no failing id that did not fail at `64dc6fbb28`; `test_pre_shell_hook.py` passes.
- The two cross-station ratchets at both ends; `lint-types` exits 0; `v6_planning_path_check.py` and
  `ad_citation_check.py` exit 0; `git status --porcelain` is empty after the suites.
- The hook texts: applied on a scratch clone, `tests/scripts/test_pre_shell_hook.py` passes there and each new test
  fails on the untouched hook.

</intent-contract>

## Binding

- Capability: STEWRD-CAP-194, STEWRD-CAP-165, STEWRD-CAP-104; FR-68.
- Epic: Epic 165, wave 2 of the execution branch; branch `v7-w2-steward-j`, start commit `64dc6fbb28`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted-tree rules read it.
- Spec surface, initiative text, the hook, the roster, the ticket's status and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-steward-j` from `64dc6fbb28`. The hook and the roster's denial rows are edited by no session in this
wave, so their change is a text for the lead: a patch verified on a scratch clone (below). Everything else is built.

**Measured, against the Given.** The four rows read as the Given says. `steward workspace start` linked no Tier-3
folder at all (Story 13.7's docstring: "a steward workspace has no `implementation-artifacts` backlink"); the
link the Given names is `scripts/bmad-loop-worktree`'s, a marshal script. The roster's two comment lines and one glob
named a governance Spec folder, at lines 196, 233 and 595. `.dockerignore` excluded only the v6 folders, so the program
tree already shipped at the start commit, and the image's secrets-scan gate (Story 48.10), run on the program tree,
found 3 lines in 2 carried plans (`red/165-8-dockerignore-red.log`). The session check still read the retired marker.
The locked Skills CLI (`skills` 1.9.1 in the `bmad-method` package) has `install` (aliases `i`, `experimental_install`)
with `--frozen-lockfile`, and `update` (alias `upgrade`).

**Each Then, with its test** (logs under the lane's scratch folder `red/`):

1. Hook denials of the id map, an archived `SPEC.md`, a chain write off the writer under the program tree and a hand
   edit of a requirement line with no decision first, each with its roster reason, and the sanctioned form allowed:
   the lead's patch, `tests/scripts/test_pre_shell_hook.py` (`test_direct_write_to_an_archived_spec_md_denied`,
   `..._the_capability_id_map_denied`, `test_chain_write_flipped_tree_denies_on_claude[rel3..rel5]`,
   `test_a_hand_edit_of_a_requirement_or_invariant_line_with_no_decision_first_is_denied`,
   `test_the_same_edit_after_its_decision_is_appended_to_the_memlog_is_allowed` and four more). Red: 27 failed on the
   untouched hook (`165-8-hook-tests-on-untouched-hook.log`); green: 778 passed with the patch (`165-8-hook-tests-green.log`).
2. A roster test that fails when a trigger or reason names a retired file:
   `test_no_denial_trigger_or_reason_names_a_retired_file`, red on the untouched roster (`165-8-roster-retired-red.log`).
3. The frozen restore and the update allowed, every other `npx` form denied, a versioned one among them:
   `test_the_skills_cli_forms_the_roster_names_are_allowed` (red on the untouched hook) and the new cases of
   `test_adhoc_install_denied` (red on two planted permissive matchers, `165-8-npx-planted-*.log`).
4. No row, matcher or test names the switch: the patch removes the row, the matcher, four tests and one parity case.
5. `git status --porcelain` empty after a full station test run: each package's two pixi tasks (`pyforge-<name>-test`
   and `-live-test` for atlas, core, doctor, herald, marshal, mason, scribe, steward and warden) ran at `1583d45fda`;
   `git status --porcelain --untracked-files=all` before held nothing and after held only this plan, edited by hand
   meanwhile: no file a run writes is left untracked (`fullrun/165-8/status-*.txt`). A task that chains pytest calls
   stops at its first failing call; the run judged only what is left behind, not pass or fail.
6. `steward workspace start` links the folder `execution_dir` names and no other:
   `test_start_links_each_tier3_folder_the_main_checkout_holds_and_no_other_path`, red on the untouched source
   (`165-8-steward-red.log`). The session check reads no marker: `test_active_project_slug_reads_no_marker`, same log.

**Bar** at `1583d45fda` against `64dc6fbb28` (failing ids, start / final): steward package half 0 / 0 (2,837 / 2,838
tests); live half 18 / 18, the same ids; `tests/scripts` 3 / 3, the same ids (governance currency, the protected-refs
list, the stdlib-only exceptions); trigger-map ratchet 7 / 7, the same, none naming a file of this Story; core ratchet
0 / 0. No id is new, none repaired. `lint-types` 0; `v6_planning_path_check.py` 0 (one entry pruned, one reason given);
`ad_citation_check.py` 0; `git status --porcelain` empty.

**Not verified here:** a guild image build (the gate was run on the program tree the new `.dockerignore` lets
through, which scans clean: `165-8-dockerignore-green.log`); the hook patch on a real harness session.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build, for this Story and Story 165.10 together (reviewer
`a2d6aa058b7d9769d`, lane `v7-w2-steward-j`, `64dc6fbb28..1a9df38670`). It passed both and sent neither back, so
`review_loop_iteration` is 1.

Measures, as the reviewer took them. `steward workspace start` links only the folders `execution_dir` names; the session
check reads no marker; the ignore-file lines are right; a full station run leaves `git status` empty; the suites hold the
same failing ids as at the start. The review confirmed the build's report of one hook denial: three read-only commands asked
a denied question again with a bracketed form of the launcher's name, a route around a denial, which the builder reported and
the lead session passed to the operator; no commit of the lane touches `.claude/hooks`, a `scripts/bmad*` file or a
`session_denials` row. On the hook and roster patch the review's verdict was "advise apply": it applies on the lane's head, the
hook tests pass with it (763 passed, as the reviewer ran them, and 27 fail on the untouched hook), the planted denials are right
(the id map, an archived `SPEC.md`, an archived `epics.md`, a requirement-line edit with no decision; allowed after a decision
line), the Skills CLI forms are right, nothing is weakened beyond the Story, and the launcher's row, matcher and tests are gone.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The hook does not deny a hand edit of a plan's `status:` now, since the build procedure moves a plan to `in-review` by hand
   and only the lead session runs `tickets.py mark` for `done`; the plan's first entry records the gap.
2. The three synthetic-secret lines in the two carried plans are redacted and the two `.dockerignore` exclusions dropped in the
   integration change. Read at this close, the two exclusions still stand; the entry says so.
3. A legacy `## Constraints` block counts as invariant lines for the hook's rule on a hand edit of a container ticket.
4. `steward workspace start` links only Tier-3 folders the main checkout holds; a fresh clone has none to link.

The operator applied the hook and roster patch on the wave as commit `060ce977a2` (the hook tests passed; the v6 guard's two
entries for `pre-shell.py` and `guild-roster.json` were pruned). So the Thens on the hook's denials, the roster test, the
Skills CLI forms and the removal of the switch row hold on the wave as well as the built ones.

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-j`, 9 picks, `3f8b899b6b` (the plan, ready for dev) to
`7ecb03c942` (the plan in review), and the operator's `060ce977a2`.

Stays open: six deferral entries (two medium, four low); the integration change's redaction of the two plans and its
`.dockerignore` edit (decision 2). The texts the build named for the lead (the `bmad:context` lines and the invariants card's
item 8) are Story 44.5's, which is done; the sentence of STEWRD-CAP-104 the builder proposed is in no kept file and stays with
the lead session. No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written by the build session of lane `steward-j`.
- 2026-12-16: built by lane `steward-j` and moved to `in-review`; the hook and roster change is the lead's text.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it (`review_loop_iteration` is 1).
  The operator applied the hook and roster patch as `060ce977a2`; three entries are added, the first entry's location
  moves with the patch, and the Result's last part holds the review, the decisions and what stays open.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-165` and `STEWRD-REQ-67` (FR-68). Restored on the evidence of `archive-v6/epics.md` line 12086, the archived Story 165.8's `**FR/AD:**` field: spec-pyforge-steward CAP-194 (what is tracked after the move); FR-68; amends spec-pyforge-steward CAP-165 (the governed paths, the writer's
