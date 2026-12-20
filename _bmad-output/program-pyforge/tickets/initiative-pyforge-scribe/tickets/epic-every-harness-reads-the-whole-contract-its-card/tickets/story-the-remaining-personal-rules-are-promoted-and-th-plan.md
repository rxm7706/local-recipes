---
title: '43.5: the remaining personal rules are promoted and the stale ones deleted'
type: chore
ticket: 5
created: '2026-11-30'
status: done
story: 43-5-the-remaining-personal-rules-are-promoted-and-the-stale-ones-deleted
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.claude/memory/feedback/'
  - '.claude/memory/project/'
  - '.claude/memory/reference/'
  - '.claude/memory/hubs/'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-5-the-remaining-personal-rules-are-promoted-and-the-stale-ones-deleted.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
  - .claude/memory/README.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling D13: promote the remaining personal rules in one pass (`scribe capture --promote`, one confirmation), and delete the 19 stale entries. The classification of 2026-11-29 (`harness-parity-research/04-memory-classification.md`, Parts 1 and 3) read 181 non-project entries: 23 P, 23 P*, 93 T, 23 O and 19 S. Recounted 2026-11-30 in the operator's personal memory (`~/.claude/projects/-home-rxm7706-UserLocal-Projects-Github-rxm7706-local-recipes/memory/`):

- 340 entries: 166 `feedback_`, 159 `project_`, 12 `reference_`, and one each `user_`, `session_`, `canonical_`.
- The 181 non-project entries are the same set: no entry added, none gone.
- 11 carry `promoted: true`, all from Story 42.1. Eight are T entries, so **85 T entries remain to promote**:
  - the eight already promoted: `a_green_build_does_not_license_a_recipe_fix`, `exit_zero_is_not_a_verdict`, `negative_claims_need_the_systems_own_listing`, `parallel_adversarial_review_validated`, `pre_push_hook_stashes_dirty_tree`, `reviewer_in_a_shared_worktree_commit_first`, `verify_the_detector_not_just_the_artifact`, `your_own_prior_claim_is_not_evidence`.
  - The other three are in Part 3's stale list (`merge_own_prs_when_green`, `open_landing_prs_proactively`, `check_open_prs_every_event`). Part 3 called them stale only because they conflicted with a team record. Rulings D2 and D2a then upheld them, and Story 42.1 promoted them. SCRIBE-CAP-1 says a promoted source "becomes a `promoted: true` pointer stub, never deleted" (SPEC.md:86). So **16 stale entries are to delete, not 19**.
- Part 2 names three operator-only open items that no team record and no ledger holds: the GitHub Support purge of commits served by SHA and the tag that republishes a third-party key; the herald routine and the local backup branch; the ranked list of 2026-11-10. AGENTS.md § *Team memory* says such an item is written with `scribe capture --type project`, never left in one agent's auto-memory.

**Approach:** One pass, the shape Story 42.1 used. Three facts about `--promote` shape it (review C16):

- `--promote` refuses `--description` and every other single-record flag (`cli.py:169-171`). It reads each source file's `description:` frontmatter as the record's description and cuts a longer one at 120 characters (`promote.py:283`). So each scratch file carries a `description:` that fits; nothing is cut.
- The confirmed pass writes its pointer stubs back to the source it scanned (`cli.py:229-230`, `pointer-stub:`), which here is the scratch copy, not the operator's personal originals. Marking the 85 originals is a second write, in the operator's home directory.
- Both writes, and the deletes, touch files outside git. So the personal memory is backed up first.

The steps:

0. Back up the personal memory directory to a dated copy beside it, `memory.backup-<YYYY-MM-DD>/`, outside its index, before any write (AC4 checks it).
1. Re-verify each of the 85 against the tree and the team tier. Part 3 names five that need a repoint or a split first: `cfe_retro_pr_must_mirror_slices_and_crlf_stamp`, `done_epic_key_never_moves_and_installer_owned_skill_files`, `consolidating_ci_lanes_diff_the_trigger_union`, `cursor_session_log_is_not_liveness`, `landing_traps_2026_10_08`. Each must still hold today.
2. Reword each for every harness: no Claude-only mechanism, no home-directory path, one rule per record, and a `description:` of 120 characters or fewer in its scratch file. A trap episode is split into its reusable rules (SCRIBE-CAP-36). Write the rewordings into a scratch source.
3. Write the three Part 2 items as project records, each re-verified open today and carrying no secret value.
4. Run `pixi run --frozen -e pyforge-guild scribe capture --promote --source <scratch>`: the proposal first, answered no. Then show the operator the proposal and the list of the 85 personal originals that step 6 will mark. The operator's one confirmation covers both writes: the promotion, and the stub write-back onto the originals.
5. Move each new hub line from its type hub to the topic hub Part 1 proposes (largest after the move: `landing-ledger`, 23 + 25 = 48 lines; cap 200).
6. Copy each scratch stub's pointer onto its personal original: `promoted: true` plus the pointer, keeping the original's detail.
7. Record the tally in the Spec Change Log as one bullet of its own, `- promoted-records: <n>`, where n counts the records added under `feedback/`, `project/` and `reference/`: 85, plus the three project records, plus the extra records from splits, less any rule not promoted (AC5). Record the rules not promoted on a bullet of their own, `- not-promoted: <names>`, each a personal original's file stem, or `- not-promoted: none`. A rule is not promoted when the operator declines it, or when step 1 finds the tree now contradicts it. AC4 reads that bullet, so a legitimate decline does not red it (re-review, Low).
8. Re-verify each of the 16 stale entries below against today's tree and the team tier, and write its ground and evidence into the Spec Change Log. A file whose ground cannot be shown today is not deleted: it is re-classified (promote, keep personal, or ask) and named on one Change Log bullet of its own, `- kept-stale: <names>` (`- kept-stale: none` when every file goes; AC4 reads it). Then ask the operator, in the session, to delete the files that remain, with their lines in the personal `MEMORY.md`. Offer a move to a dated folder outside the index first.

The 16, each with its ground from the classification of 2026-11-29 (`04-memory-classification.md`, Part 1), to re-verify in step 8 (each `.md`):

| File | Ground (2026-11-29) |
|---|---|
| `feedback_bmad_dev_auto_for_hand_driven_sequences` | names the retired 6.x `bmad-dev-auto`; `marshal factory dispatch` is the front door (AGENTS.md Dream-first item 3) |
| `feedback_cfe_retro_merge_repoints_rebuild_guard` | self-marked SUPERSEDED 2026-09-04 (PR #1043) |
| `feedback_chain_currency_cascade_idle_station_ledger_gap` | self-marked RESOLVED 2026-09-04 (PR #1043) |
| `feedback_check_convergence_before_new_fr` | superseded by the FR ← CAP rule (PR #2322, CHAIN-STANDARD § 12); names a script that no longer exists |
| `feedback_coverage_gates_scribe_needs_postgres_service` | `coverage-gates.yml` is gone; AGENTS.md Known pitfalls covers the scribe Postgres leg |
| `feedback_dispatch_branch_wrong_upstream_blocks_landing` | self-marked FIXED 2026-08-31 (`c39e24e02f`) |
| `feedback_dispatch_merges_past_nonrequired_red_checks` | premise fixed by marshal Story 80.1: landing waits for every PR check |
| `feedback_dream_level_only_consolidation` | completed by the one-chain consolidation and archive mop (2026-10-26/27) |
| `feedback_emit_full_contract_or_nothing` | the dashboard generator it names no longer exists |
| `feedback_factory_spin_does_not_serialize` | guard shipped: `cli/spin.py:1886` refuses a second spin against a live loop home |
| `feedback_infographic_full_depth_acts` | the Claude Design round trip retired 2026-11-28 |
| `feedback_marshal_dispatch_completion_false_positive` | self-marked FIXED 2026-08-28 (PR #900, Story 22.10) |
| `feedback_warden_standalone_is_infographic_exemplar` | a Claude Design exemplar; Design retired 2026-11-28 |
| `reference_design_repo_desync_agentic_sdlc` | Claude Design retired 2026-11-28 |
| `reference_design_write_files_local_path` | Claude Design's write tools; Design retired 2026-11-28 |
| `session_2026-08-02_dashboard_clarity_and_artifact_commit` | a session log of 2026-08-02; the generator it names is gone |

Ledger key: `43-5-the-remaining-personal-rules-are-promoted-and-the-stale-ones-deleted`. Type / Effort / Deps: chore / M / —. Flag: none (`type: chore`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-1 (capture and `--promote`) and SCRIBE-CAP-36 (the hub index), each realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Capture hygiene: no secrets, decision-grade facts only, one reusable rule per record.
- Every record has a description of 120 characters or fewer (its scratch file's `description:`; `--promote` takes no `--description` flag) and a hub.
- Re-verify a rule against today's tree before promoting it. A rule the tree now contradicts is shown to the operator, not promoted.
- Back up the personal memory before the first write (step 0).
- The deletes are irreversible: the personal memory is outside git. Show the operator the 16 paths, each with its re-verified ground, and delete them only on the operator's own yes in this session. A yes in a plan, a ruling row or this spec does not count. Offer the reversible move first.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never cite a home-directory file from a team record.
- Never delete a promoted pointer stub (SCRIBE-CAP-1), and never delete a team record; prune a team record only to the archive.
- Never promote an O entry (operator-personal or Claude-specific).
- Never write a secret value, a token or a key into a record, the Part 2 purge item included.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** 85 team-relevant rules and three operator-only open items live only in the operator's personal memory, and 16 personal entries are stale
**When** the personal memory is backed up, and one `scribe capture --promote --source <scratch>` pass, confirmed once by the operator for both the promotion and the stub write-back, writes each as a team record with a description of at most 120 characters (its scratch file's `description:`) and a topic-hub line, and each of the 16 stale files, re-verified with its ground recorded, is deleted (or moved) on the operator's yes in the session
**Then** the team-memory index meta-test passes with every new record linked from exactly one hub, `scribe recall` on a compiled store cites a record this Story added, the added-record count equals the recorded tally, and no new record names a home-directory path
**And** each personal original that was promoted carries `promoted: true` (the 85, less each one the Change Log's `not-promoted:` line names), every stale file the Change Log does not keep is gone from the personal memory and its index, the backup exists, and the three promoted stubs of Story 42.1 that Part 3 listed are still there

- **AC1 — The index holds its shape.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py -q
  ```

- **AC2 — A rule this Story promoted is found.** `scribe recall` exits 0 on a miss, so compile first, then intersect the cited `[source: …]` paths with the records this branch added (review C16: an old record must not satisfy it). Expected: exit 0 from both.

  ```bash
  pixi run --frozen -e pyforge-scribe scribe graph compile
  ```

  ```bash
  python3 -c "import re,subprocess,sys; o=subprocess.run(['pixi','run','--frozen','-e','pyforge-guild','scribe','recall','measure with the real parser','--mode','memory'],capture_output=True,text=True).stdout; p=set(re.findall(r'\[source: (\.claude/memory/[^\]]+\.md)\]', o)); a=set(subprocess.run(['git','diff','--name-only','--diff-filter=A','origin/main','--','.claude/memory'],capture_output=True,text=True).stdout.split()); sys.exit(0 if p & a else 1)"
  ```

- **AC3 — No new record names a home directory.** Expected: exit 0.

  ```bash
  test -z "$(git diff --name-only --diff-filter=A origin/main -- .claude/memory | xargs -r grep -l -E '/home/|~/\.claude/projects')"
  ```

- **AC4 — The pass is complete in the personal memory** (the operator's machine only; not a CI check). The backup exists; every stale file except those the Change Log's `kept-stale:` line names (`none` when all go) is gone; the three Story 42.1 stubs remain; at least 11 + 85 originals carry `promoted: true`, less one for each name the Change Log's `not-promoted:` line names (`none` when every rule was promoted), and no named one carries it (re-review, Low: a fixed count reds on a legitimate decline). Expected: exit 0.

  ```bash
  python3 -c "import pathlib,re,sys; m=pathlib.Path.home()/'.claude/projects/-home-rxm7706-UserLocal-Projects-Github-rxm7706-local-recipes/memory'; s=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-the-remaining-personal-rules-are-promoted-and-th-plan.md').read(); k=re.search(r'^- kept-stale: (.+)$',s,re.M); keep=set() if not k or k.group(1).strip()=='none' else {x.strip() for x in k.group(1).split(',')}; n=re.search(r'^- not-promoted: (.+)$',s,re.M); np=set() if not n or n.group(1).strip()=='none' else {x.strip() for x in n.group(1).split(',')}; gone=['feedback_bmad_dev_auto_for_hand_driven_sequences','feedback_cfe_retro_merge_repoints_rebuild_guard','feedback_chain_currency_cascade_idle_station_ledger_gap','feedback_check_convergence_before_new_fr','feedback_coverage_gates_scribe_needs_postgres_service','feedback_dispatch_branch_wrong_upstream_blocks_landing','feedback_dispatch_merges_past_nonrequired_red_checks','feedback_dream_level_only_consolidation','feedback_emit_full_contract_or_nothing','feedback_factory_spin_does_not_serialize','feedback_infographic_full_depth_acts','feedback_marshal_dispatch_completion_false_positive','feedback_warden_standalone_is_infographic_exemplar','reference_design_repo_desync_agentic_sdlc','reference_design_write_files_local_path','session_2026-08-02_dashboard_clarity_and_artifact_commit']; stubs=['feedback_merge_own_prs_when_green','feedback_open_landing_prs_proactively','feedback_check_open_prs_every_event']; ok=k is not None and n is not None and not any((m/(x+'.md')).exists() and 'promoted: true' in (m/(x+'.md')).read_text() for x in np) and any(p.is_dir() for p in m.parent.glob('memory.backup-*')) and not any((m/(g+'.md')).exists() for g in gone if g not in keep) and all('promoted: true' in (m/(x+'.md')).read_text() for x in stubs) and len([p for p in m.glob('*.md') if 'promoted: true' in p.read_text()])>=11+85-len(np); sys.exit(0 if ok else 1)"
  ```

- **AC5 — The added records match the recorded tally** (review C16). The Change Log's `promoted-records: <n>` equals the records this branch added under `feedback/`, `project/` and `reference/`. Expected: exit 0.

  ```bash
  python3 -c "import re,subprocess,sys; s=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-the-remaining-personal-rules-are-promoted-and-th-plan.md').read(); t=re.search(r'^- promoted-records: (\d+)$',s,re.M); a=[x for x in subprocess.run(['git','diff','--name-only','--diff-filter=A','origin/main','--','.claude/memory/feedback','.claude/memory/project','.claude/memory/reference'],capture_output=True,text=True).stdout.split() if x.endswith('.md')]; sys.exit(0 if t and int(t.group(1))==len(a)>0 else 1)"
  ```

- **AC6 — Scribe's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe pyforge-scribe-test
  ```

- **AC7 — Scribe's live-tree suite passes, PostgreSQL up first.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe-pg scribe-pg-up && pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe SCRIBE-CAP-1 (realized, no text change); SCRIBE-CAP-36 (the hubs, realized; `MEMORY.md` stays at most 60 lines and each hub at most 200); no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry (D13, "the rest in one later pass") and the 2026-11-30 entry.
- Rulings: D13, D2 and D2a, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 19).
- Epic: Epic 43, minted with this story.
- Ledger key: `43-5-the-remaining-personal-rules-are-promoted-and-the-stale-ones-deleted`.
- Landing: one branch and one PR for the ready Phase 3 Stories (ruling D30 as amended by D37); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entries of 2026-11-29 and 2026-11-30 and the operator's ruling D13. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4). Recounted on 2026-11-30: 85 to promote (93 less the 8 Story 42.1 promoted), 16 to delete (19 less the 3 promoted stubs SCRIBE-CAP-1 keeps).
- 2026-11-30: the Fable review of the Phase 3 chain (`5018d3cb6f`), fixes applied (review C16, and D37 for the landing line). `--promote` takes no `--description` (`cli.py:169-171`) and reads each scratch file's `description:` (`promote.py:283`), so the descriptions live there. The pass writes its stubs to the scratch source (`cli.py:229-230`), so marking the 85 originals is a second write; the operator's one confirmation covers both, and the personal memory is backed up first (step 0). Each of the 16 deletions carries its 2026-11-29 ground and is re-verified before the operator is asked; one that cannot be shown stays, named on a `kept-stale:` line. AC2 now requires a record this branch added; AC5 checks the added-record count against the recorded `promoted-records:` tally. ACs run `--frozen`; the live suite starts PostgreSQL first.
- 2026-11-30: the re-review of the fix commit (`ee376d331d`), fixes applied under the operator's ruling D47 of that day (Low: AC4 hard-coded 11 + 85, which a legitimate decline breaks). Step 7 records a `- not-promoted: <names>` bullet (or `none`) for each rule the operator declined or the tree contradicts. AC4 subtracts those names from the expected count, and checks that none of them carries `promoted: true`. The And clause says "each personal original that was promoted". SCRIBE-CAP-1 and SCRIBE-CAP-36 are realized with no text change, so ruling D46 tags nothing here.
- 2026-12-02: built in the scribe lane of the Phase 3 PR (ruling D70). The operator answered in the coordinating session on 2026-12-02 (labels quoted verbatim): the promotion and the stub write-back, "Yes, promote both"; the 16 stale files, "Move them (Recommended)"; the history-purge record, "Land sanitized (Recommended)"; the 2026-08-22 "always refresh outdated components" ruling, "Still stands". Step 0 copied the personal memory (342 files) to `memory.backup-2026-12-02/`. Step 1 re-verified each of the 85 rules against the tree: 68 are promoted, 9 are already covered by a team record or a doc, and 8 are contradicted by today's code (the evidence for each is below). One confirmed `scribe capture --promote` pass wrote 98 records: 96 rules from the 68 originals (seven folds split, one rule per record) and two project records. The two are the operator-only acts open on 2026-12-02, and the history-purge request, which names no SHA, tag name or key type (the repository is public). The third item Part 2 listed, the herald one, is closed, so it has no record. 84 hub lines moved from their type hub to their topic hub (one, `recover-a-loop-escalation-at-most-once-per-story.md`, to the `reference` hub beside the loop-recovery traps); 14 stay on their type hub. The 68 originals carry `promoted: true`, `promoted_date: 2026-12-02` and a pointer line. The 16 stale files moved to `memory.stale-2026-12-02/` beside the memory directory, and their seven links left the personal `MEMORY.md`. In passing, three team records in this surface were stale and are corrected: `reference/bmad-loop-escalation-and-landing-traps.md` trap (4) (the retired `dashboard-gen`), `feedback/a-pr-from-a-parallel-agent-that-adds-a-station-capability-mu.md` (a fix joins its done epic, doctor 41.5) and `feedback/read-the-checks-then-merge-auto-merge-is-off.md` (the `required-checks-main` ruleset); `feedback/never-run-pixi-manifest-path-of-the-primary-from-a-worktree.md` now points at the two new editable-install records. The tool's whitespace collapse would have broken the `^  \d+-\d+` regex in the real-parser record, so the scratch copy wrote it as `^ {2}\d+-\d+`.
- promoted-records: 98
- not-promoted: feedback_bmad_verifies_spec_cost_claims, feedback_channel_pin_when_conda_forge_shadows_an_estate_build, feedback_dispatch_phantom_live_run_pid_reuse, feedback_followup_review_commits_orphan_after_merge, feedback_hand_land_needs_finalize, feedback_memlog_touch_alone_trips_chain_currency, feedback_memlog_without_frontmatter_append_by_hand, feedback_nkp_packs_on_rootless_kind_traps, feedback_policy_composition_four_layer_chain, feedback_pre_authored_specs_need_verification_commands, feedback_reverify_scope_before_reconciling, feedback_specs_cross_sync, feedback_station_prefixed_branch_name_poisons_story_key, feedback_story_prefix_commit_subject_poisons_dispatch, feedback_story_status_check_route3_false_positives, feedback_suite_member_conda_names_carry_bmad_prefix, reference_live_model_list_sources
- kept-stale: none
- Not promoted, contradicted (8): `dispatch_phantom_live_run_pid_reuse`, liveness checks the pid's start time and process group (marshal `dispatch_verify.py:1311-1343`, Stories 83.1, 92.1); `followup_review_commits_orphan_after_merge`, a follow-up review is its own dispatched run that lands itself (`core/dispatch_harness_done.py:255-258`, Stories 66.1, 73.1), and its diff3 item is carried into a promoted record; `memlog_without_frontmatter_append_by_hand`, the scoped stamp refuses unless the memlog moved and names the path (`scripts/spec_surface_check.py:486-505`); `pre_authored_specs_need_verification_commands`, dispatch refuses an unbindable spec before launch, MRS-DISP-050 (`cli/dispatch.py:3238-3248`, Story 65.2); `specs_cross_sync`, `docs/specs/` was sunset (Story 23.3) and `bmad_drift_check.py` has no `--specs`; `station_prefixed_branch_name_poisons_story_key`, a bare station branch counts only with a `status: done` spec on origin/main (`core/promotion.py:256-330`, Story 51.7); `story_prefix_commit_subject_poisons_dispatch`, `landing_evidence.py:333-360` refuses a `Story N.M:` subject with no corroborating branch (Story 50.4); `story_status_check_route3_false_positives`, Route 3 was rewritten (commit e880dcd8c7; doctor `sources/marshal.py:875-900`).
- Not promoted, covered (9): `bmad_verifies_spec_cost_claims`, conda-forge-expert SKILL.md principle 6; `channel_pin_when_conda_forge_shadows_an_estate_build`, conda-forge-expert G118 and G119; `hand_land_needs_finalize`, team `merge-a-story-pr-with-the-marshal-subject-gh-pr-merge-merge.md`; `memlog_touch_alone_trips_chain_currency`, team `word-bookkeeping-memlog-lines-as-surface-reconcile.md`; `nkp_packs_on_rootless_kind_traps`, `docs/how-to/host-nebari.md` and two team records; `policy_composition_four_layer_chain`, marshal SPEC.md (Story 133.1) and `_bmad-output/policy-defaults.toml`; `reverify_scope_before_reconciling`, team `your-own-prior-claim-is-not-evidence.md` and AGENTS.md pre-PR item 5; `suite_member_conda_names_carry_bmad_prefix`, `docs/dreams/pyforge-steward.md` decisions of 2026-09-05; `live_model_list_sources`, marshal spec-84-1 and `marshal adapters models`.
- Stale, moved (16), each ground re-verified 2026-12-02: `bmad_dev_auto_for_hand_driven_sequences`, AGENTS.md makes `marshal factory dispatch`/`spin` the measured default, and `bmad-dev-auto` is the retired 6.x name; `cfe_retro_merge_repoints_rebuild_guard`, self-marked superseded, the guard walks `--no-merges` (`scripts/cfe_rebuild_guard_check.py`); `chain_currency_cascade_idle_station_ledger_gap`, self-marked resolved, `scripts/fleet_scan.py` excludes the epics-to-sprint edge; `check_convergence_before_new_fr`, `scripts/dream_chain_check.py` is gone and the FR-to-CAP rule is CHAIN-STANDARD § 12; `coverage_gates_scribe_needs_postgres_service`, `.github/workflows/coverage-gates.yml` is gone and AGENTS.md carries the Postgres rule; `dispatch_branch_wrong_upstream_blocks_landing`, self-marked fixed, commit c39e24e02f is an ancestor and `adapters/vcs_git.py` passes `--no-track`; `dispatch_merges_past_nonrequired_red_checks`, marshal 80.1 (87374d063c) waits for every check run; `dream_level_only_consolidation`, done (eight station Dreams, 166 archived); `emit_full_contract_or_nothing`, `docs/dashboard/generate.py` is gone; `factory_spin_does_not_serialize`, marshal `cli/spin.py` refuses a second spin against a live loop home; `infographic_full_depth_acts`, `warden_standalone_is_infographic_exemplar`, `design_repo_desync_agentic_sdlc` and `design_write_files_local_path`, the Claude Design round trip is retired (herald Story 67.3); `marshal_dispatch_completion_false_positive`, self-marked fixed, PR #900's merge 6159cee79b is an ancestor; `session_2026-08-02_dashboard_clarity_and_artifact_commit`, a session log, and `docs/dashboard/generate.py` is gone.

## Criteria from v6 epics.md (Story 43.5)

As an agent on any harness,
I want the rules one operator learned in team memory I can read,
So that a lesson does not live only on one machine.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-1 (realized, no text change); SCRIBE-CAP-36 (the hubs, realized); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.claude/memory/feedback/`, `.claude/memory/project/`, `.claude/memory/reference/`, `.claude/memory/hubs/`
**Spec:** `planning-artifacts/specs/spec-43-5-the-remaining-personal-rules-are-promoted-and-the-stale-ones-deleted.md`
**Given** 85 team-relevant rules and three operator-only open items live only in the operator's personal memory, and 16 personal entries are stale
**When** the personal memory is backed up, and one `scribe capture --promote --source <scratch>` pass, confirmed once by the operator for both the promotion and the stub write-back, writes each as a team record with a description of at most 120 characters (its scratch file's `description:`) and a topic-hub line, and each of the 16 stale files, re-verified with its ground recorded, is deleted (or moved) on the operator's yes in the session
**Then** the team-memory index meta-test passes with every new record linked from exactly one hub, `scribe recall` on a compiled store cites a record this Story added, the added-record count equals the recorded tally, and no new record names a home-directory path
**And** each personal original that was promoted carries `promoted: true` (the 85, less each one the Change Log's `not-promoted:` line names), every stale file the Change Log does not keep is gone from the personal memory and its index, the backup exists, and the three promoted stubs of Story 42.1 that Part 3 listed are still there
**Status:** done
