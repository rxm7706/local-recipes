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

**Approach:** One pass, the shape Story 42.1 used. Three facts about `--promote` shape it (review C16):

- `--promote` refuses `--description` and every other single-record flag (`cli.py:169-171`). It reads each source file's `description:` frontmatter as the record's description and cuts a longer one at 120 characters (`promote.py:283`). So each scratch file carries a `description:` that fits; nothing is cut.
- The confirmed pass writes its pointer stubs back to the source it scanned (`cli.py:229-230`, `pointer-stub:`), which here is the scratch copy, not the operator's personal originals. Marking the 85 originals is a second write, in the operator's home directory.
- Both writes, and the deletes, touch files outside git. So the personal memory is backed up first.

The steps:

0. Back up the personal memory directory to a dated copy beside it, `memory.backup-<YYYY-MM-DD>/`, outside its index, before any write (AC4 checks it).
1. Re-verify each of the 85 against the tree and the team tier. Part 3 names five that need a repoint or a split first: `cfe_retro_pr_must_mirror_slices_and_crlf_stamp`, `done_epic_key_never_moves_and_installer_owned_skill_files`, `consolidating_ci_lanes_diff_the_trigger_union`, `cursor_session_log_is_not_liveness`, `landing_traps_2026_10_08`. Each must still hold today.
2. Reword each for every harness: no Claude-only mechanism, no home-directory path, one rule per record, and a `description:` of 120 characters or fewer in its scratch file. A trap episode is split into its reusable rules (CAP-36). Write the rewordings into a scratch source.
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

- spec-pyforge-scribe CAP-1 (capture and `--promote`) and CAP-36 (the hub index), each realized with no text change; no AD moves.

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
- Never delete a promoted pointer stub (CAP-1), and never delete a team record; prune a team record only to the archive.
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
  python3 -c "import pathlib,re,sys; m=pathlib.Path.home()/'.claude/projects/-home-rxm7706-UserLocal-Projects-Github-rxm7706-local-recipes/memory'; s=open('_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-5-the-remaining-personal-rules-are-promoted-and-the-stale-ones-deleted.md').read(); k=re.search(r'^- kept-stale: (.+)$',s,re.M); keep=set() if not k or k.group(1).strip()=='none' else {x.strip() for x in k.group(1).split(',')}; n=re.search(r'^- not-promoted: (.+)$',s,re.M); np=set() if not n or n.group(1).strip()=='none' else {x.strip() for x in n.group(1).split(',')}; gone=['feedback_bmad_dev_auto_for_hand_driven_sequences','feedback_cfe_retro_merge_repoints_rebuild_guard','feedback_chain_currency_cascade_idle_station_ledger_gap','feedback_check_convergence_before_new_fr','feedback_coverage_gates_scribe_needs_postgres_service','feedback_dispatch_branch_wrong_upstream_blocks_landing','feedback_dispatch_merges_past_nonrequired_red_checks','feedback_dream_level_only_consolidation','feedback_emit_full_contract_or_nothing','feedback_factory_spin_does_not_serialize','feedback_infographic_full_depth_acts','feedback_marshal_dispatch_completion_false_positive','feedback_warden_standalone_is_infographic_exemplar','reference_design_repo_desync_agentic_sdlc','reference_design_write_files_local_path','session_2026-08-02_dashboard_clarity_and_artifact_commit']; stubs=['feedback_merge_own_prs_when_green','feedback_open_landing_prs_proactively','feedback_check_open_prs_every_event']; ok=k is not None and n is not None and not any((m/(x+'.md')).exists() and 'promoted: true' in (m/(x+'.md')).read_text() for x in np) and any(p.is_dir() for p in m.parent.glob('memory.backup-*')) and not any((m/(g+'.md')).exists() for g in gone if g not in keep) and all('promoted: true' in (m/(x+'.md')).read_text() for x in stubs) and len([p for p in m.glob('*.md') if 'promoted: true' in p.read_text()])>=11+85-len(np); sys.exit(0 if ok else 1)"
  ```

- **AC5 — The added records match the recorded tally** (review C16). The Change Log's `promoted-records: <n>` equals the records this branch added under `feedback/`, `project/` and `reference/`. Expected: exit 0.

  ```bash
  python3 -c "import re,subprocess,sys; s=open('_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-5-the-remaining-personal-rules-are-promoted-and-the-stale-ones-deleted.md').read(); t=re.search(r'^- promoted-records: (\d+)$',s,re.M); a=[x for x in subprocess.run(['git','diff','--name-only','--diff-filter=A','origin/main','--','.claude/memory/feedback','.claude/memory/project','.claude/memory/reference'],capture_output=True,text=True).stdout.split() if x.endswith('.md')]; sys.exit(0 if t and int(t.group(1))==len(a)>0 else 1)"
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

- Capabilities: spec-pyforge-scribe CAP-1 (realized, no text change); CAP-36 (the hubs, realized; `MEMORY.md` stays at most 60 lines and each hub at most 200); no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry (D13, "the rest in one later pass") and the 2026-11-30 entry.
- Rulings: D13, D2 and D2a, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 19).
- Epic: Epic 43, minted with this story.
- Ledger key: `43-5-the-remaining-personal-rules-are-promoted-and-the-stale-ones-deleted`.
- Landing: one branch and one PR for the ready Phase 3 Stories (ruling D30 as amended by D37); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entries of 2026-11-29 and 2026-11-30 and the operator's ruling D13. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4). Recounted on 2026-11-30: 85 to promote (93 less the 8 Story 42.1 promoted), 16 to delete (19 less the 3 promoted stubs CAP-1 keeps).
- 2026-11-30: the Fable review of the Phase 3 chain (`5018d3cb6f`), fixes applied (review C16, and D37 for the landing line). `--promote` takes no `--description` (`cli.py:169-171`) and reads each scratch file's `description:` (`promote.py:283`), so the descriptions live there. The pass writes its stubs to the scratch source (`cli.py:229-230`), so marking the 85 originals is a second write; the operator's one confirmation covers both, and the personal memory is backed up first (step 0). Each of the 16 deletions carries its 2026-11-29 ground and is re-verified before the operator is asked; one that cannot be shown stays, named on a `kept-stale:` line. AC2 now requires a record this branch added; AC5 checks the added-record count against the recorded `promoted-records:` tally. ACs run `--frozen`; the live suite starts PostgreSQL first.
- 2026-11-30: the re-review of the fix commit (`ee376d331d`), fixes applied under the operator's ruling D47 of that day (Low: AC4 hard-coded 11 + 85, which a legitimate decline breaks). Step 7 records a `- not-promoted: <names>` bullet (or `none`) for each rule the operator declined or the tree contradicts. AC4 subtracts those names from the expected count, and checks that none of them carries `promoted: true`. The And clause says "each personal original that was promoted". CAP-1 and CAP-36 are realized with no text change, so ruling D46 tags nothing here.
