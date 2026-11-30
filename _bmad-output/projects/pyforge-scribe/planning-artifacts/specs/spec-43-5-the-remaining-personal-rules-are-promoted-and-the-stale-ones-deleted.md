---
title: '43.5: the remaining personal rules are promoted and the stale ones deleted'
type: 'chore'
created: '2026-11-30'
status: 'draft'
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
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/SPEC.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/epics.md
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
  - The other three are in Part 3's stale list (`merge_own_prs_when_green`, `open_landing_prs_proactively`, `check_open_prs_every_event`). Part 3 called them stale only because they conflicted with a team record. Rulings D2 and D2a then upheld them, and Story 42.1 promoted them. CAP-1 says a promoted source "becomes a `promoted: true` pointer stub, never deleted" (SPEC.md:86). So **16 stale entries are to delete, not 19**.
- Part 2 names three operator-only open items that no team record and no ledger holds: the GitHub Support purge of commits served by SHA and the tag that republishes a third-party key; the herald routine and the local backup branch; the ranked list of 2026-11-10. AGENTS.md § *Team memory* says such an item is written with `scribe capture --type project`, never left in one agent's auto-memory.

**Approach:** One pass, the shape Story 42.1 used.

1. Re-verify each of the 85 against the tree and the team tier. Part 3 names five that need a repoint or a split first: `cfe_retro_pr_must_mirror_slices_and_crlf_stamp`, `done_epic_key_never_moves_and_installer_owned_skill_files`, `consolidating_ci_lanes_diff_the_trigger_union`, `cursor_session_log_is_not_liveness`, `landing_traps_2026_10_08`. Each must still hold today.
2. Reword each for every harness: no Claude-only mechanism, no home-directory path, one rule per record, a `--description` of 120 characters or fewer. A trap episode is split into its reusable rules (CAP-36). Write the rewordings into a scratch source.
3. Write the three Part 2 items as project records, each re-verified open today and carrying no secret value.
4. Run `pixi run -e pyforge-guild scribe capture --promote --source <scratch>`: the proposal first, answered no. Show the operator, then one confirmation.
5. Move each new hub line from its type hub to the topic hub Part 1 proposes (largest after the move: `landing-ledger`, 23 + 25 = 48 lines; cap 200).
6. Mark each of the 85 personal originals `promoted: true` with a pointer, keeping its detail.
7. Ask the operator, in the session, to delete the 16 stale files listed below and their lines in the personal `MEMORY.md`. Offer a move to a dated folder outside the index instead.

The 16: `feedback_bmad_dev_auto_for_hand_driven_sequences`, `feedback_cfe_retro_merge_repoints_rebuild_guard`, `feedback_chain_currency_cascade_idle_station_ledger_gap`, `feedback_check_convergence_before_new_fr`, `feedback_coverage_gates_scribe_needs_postgres_service`, `feedback_dispatch_branch_wrong_upstream_blocks_landing`, `feedback_dispatch_merges_past_nonrequired_red_checks`, `feedback_dream_level_only_consolidation`, `feedback_emit_full_contract_or_nothing`, `feedback_factory_spin_does_not_serialize`, `feedback_infographic_full_depth_acts`, `feedback_marshal_dispatch_completion_false_positive`, `feedback_warden_standalone_is_infographic_exemplar`, `reference_design_repo_desync_agentic_sdlc`, `reference_design_write_files_local_path`, `session_2026-08-02_dashboard_clarity_and_artifact_commit` (each `.md`).

Ledger key: `43-5-the-remaining-personal-rules-are-promoted-and-the-stale-ones-deleted`. Type / Effort / Deps: chore / M / —. Flag: none (`type: chore`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-scribe CAP-1 (capture and `--promote`) and CAP-36 (the hub index), each realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Capture hygiene: no secrets, decision-grade facts only, one reusable rule per record.
- Every record has a `--description` of 120 characters or fewer and a hub.
- Re-verify a rule against today's tree before promoting it. A rule the tree now contradicts is shown to the operator, not promoted.
- The deletes are irreversible: the personal memory is outside git. Show the operator the 16 paths, and delete them only on the operator's own yes in this session. A yes in a plan, a ruling row or this spec does not count. Offer the reversible move first.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never cite a home-directory file from a team record.
- Never delete a promoted pointer stub (CAP-1), and never delete a team record; prune a team record only to the archive.
- Never promote an O entry (operator-personal or Claude-specific).
- Never write a secret value, a token or a key into a record, the Part 2 purge item included.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** 85 team-relevant rules and three operator-only open items live only in the operator's personal memory, and 16 personal entries are stale
**When** one `scribe capture --promote --source <scratch>` pass, confirmed once by the operator, writes each as a team record with a `--description` and a topic-hub line, and the 16 stale files are deleted (or moved) on the operator's yes in the session
**Then** the team-memory index meta-test passes with every new record linked from exactly one hub, `scribe recall` on a compiled store cites a newly promoted record, and no new record names a home-directory path
**And** each of the 85 personal originals carries `promoted: true`, the 16 stale files are gone from the personal memory and its index, and the three promoted stubs of Story 42.1 that Part 3 listed are still there

- **AC1 — The index holds its shape.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py -q
  ```

- **AC2 — A promoted rule is found.** `scribe recall` exits 0 on a miss, so compile first and read the cited `[source: …]` paths. Expected: exit 0 from both.

  ```bash
  pixi run --frozen -e pyforge-scribe scribe graph compile
  ```

  ```bash
  python3 -c "import re,subprocess,sys; o=subprocess.run(['pixi','run','--frozen','-e','pyforge-guild','scribe','recall','measure with the real parser','--mode','memory'],capture_output=True,text=True).stdout; p=re.findall(r'\[source: (\.claude/memory/[^\]]+\.md)\]', o); sys.exit(0 if p else 1)"
  ```

- **AC3 — No new record names a home directory.** Expected: exit 0.

  ```bash
  test -z "$(git diff --name-only --diff-filter=A origin/main -- .claude/memory | xargs -r grep -l -E '/home/|~/\.claude/projects')"
  ```

- **AC4 — The pass is complete in the personal memory** (the operator's machine only; not a CI check). Expected: exit 0.

  ```bash
  python3 -c "import pathlib,sys; m=pathlib.Path.home()/'.claude/projects/-home-rxm7706-UserLocal-Projects-Github-rxm7706-local-recipes/memory'; gone=['feedback_bmad_dev_auto_for_hand_driven_sequences','feedback_cfe_retro_merge_repoints_rebuild_guard','feedback_chain_currency_cascade_idle_station_ledger_gap','feedback_check_convergence_before_new_fr','feedback_coverage_gates_scribe_needs_postgres_service','feedback_dispatch_branch_wrong_upstream_blocks_landing','feedback_dispatch_merges_past_nonrequired_red_checks','feedback_dream_level_only_consolidation','feedback_emit_full_contract_or_nothing','feedback_factory_spin_does_not_serialize','feedback_infographic_full_depth_acts','feedback_marshal_dispatch_completion_false_positive','feedback_warden_standalone_is_infographic_exemplar','reference_design_repo_desync_agentic_sdlc','reference_design_write_files_local_path','session_2026-08-02_dashboard_clarity_and_artifact_commit']; kept=['feedback_merge_own_prs_when_green','feedback_open_landing_prs_proactively','feedback_check_open_prs_every_event']; ok=not any((m/(g+'.md')).exists() for g in gone) and all('promoted: true' in (m/(k+'.md')).read_text() for k in kept) and len([p for p in m.glob('*.md') if 'promoted: true' in p.read_text()])>=11+85; sys.exit(0 if ok else 1)"
  ```

- **AC5 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-test
  ```

- **AC6 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe CAP-1 (realized, no text change); CAP-36 (the hubs, realized; `MEMORY.md` stays at most 60 lines and each hub at most 200); no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry (D13, "the rest in one later pass") and the 2026-11-30 entry.
- Rulings: D13, D2 and D2a, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 19).
- Epic: Epic 43, minted with this story.
- Ledger key: `43-5-the-remaining-personal-rules-are-promoted-and-the-stale-ones-deleted`.
- Landing: one branch and one PR for all of Phase 3 (ruling D30); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entries of 2026-11-29 and 2026-11-30 and the operator's ruling D13. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4). Recounted on 2026-11-30: 85 to promote (93 less the 8 Story 42.1 promoted), 16 to delete (19 less the 3 promoted stubs CAP-1 keeps).
