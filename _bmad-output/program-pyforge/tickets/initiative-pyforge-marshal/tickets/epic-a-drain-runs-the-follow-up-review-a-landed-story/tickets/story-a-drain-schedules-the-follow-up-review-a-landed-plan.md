---
title: '73.2: A drain schedules the follow-up review a landed story recommended'
type: feature
ticket: 2
created: '2026-09-28'
status: done
baseline_revision: 'bb577e29a1159de67ab0b71b55eca5b4673a6304'
review_loop_iteration: 0
followup_review_recommended: true
declared_low_risk: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-a-drain-runs-the-follow-up-review-a-landed-story/tickets/story-a-follow-up-review-run-is-judged-and-landed-by-i-plan.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py
warnings:
  - oversized
  - 'Story 66.2 backfills a DW-FRR row for every landed story still carrying the flag (181 uncarried of 210 measured on 2026-09-28). The wave size, left open at the mint, was ruled by the operator on 2026-09-28: at most dispatch.max_followup_reviews_per_campaign (default 2) follow-ups per drain campaign, newest landings first; the rest wait for later campaigns, so the backlog drains in about 91 campaigns at the default.'
deferred: []
---

<intent-contract>

## Intent

**Problem:** a drain never dispatches a `done` key: `core/dispatch_fleet.NON_IMPLEMENT_STATUSES` holds `done` (`:61`) and `station_backlog` drops it (`:565`), and `factory drain --stories` refuses one with `MRS-DISP-032` (`cli/dispatch.py:4315-4331`). So an open `DW-FRR-<story>` row (MARSHL-CAP-275, Story 66.1) waits for a hand dispatch forever, even once Story 73.1 makes a follow-up run judged and landed by its own branch. Once Story 66.2's backfill lands, 181 rows open at once (measured 2026-09-28); queued without a bound, one campaign would spend a session on every one of them after the backlog. The operator ruled on 2026-09-28: at most N follow-up reviews per drain campaign, a policy key, default 2, newest landings first; the rest wait for later campaigns. Today the policy's `dispatch` block carries only `max_parallel` (`core/policy.py:626`), and `_valid_dispatch_block` (`:921-933`) rejects any other key.

**Approach:**
- A pure function in `core/dispatch_fleet.py` builds a station's follow-up queue from (a) the open `DW-FRR` rows parsed from its tracked `deferred-work-ledger.md` (`origin: dispatch-followup-review`, `status: open`, through Story 73.1's parser in `core/deferred_work.py`) and (b) each row's story spec state on `origin/main` (`parse_spec_status` and `followup_review_recommended`). A row is a candidate only when the spec reads `done` with the flag true; an open row whose spec no longer qualifies is returned as stale.
- **The per-campaign cap (amended 2026-09-28, operator ruling).** `DEFAULT_POLICY["dispatch"]` (`core/policy.py`) gains `"max_followup_reviews_per_campaign": 2`, and `_valid_dispatch_block` admits it as an optional non-negative integer beside `max_parallel` (0 turns follow-up scheduling off; any other value rejects the block with `MRS-POLICY-002`, as a bad `max_parallel` does; a block that omits it composes the default). The cap bounds a campaign, not a station, so the drain resolves it from the repository's layers — Marshal's default, then `_bmad-output/policy-defaults.toml` — and a station project layer that sets it is named in a WARN finding and not applied.
- A second pure function in `core/dispatch_fleet.py` selects the campaign's follow-ups across every station's candidates: newest landing first, by the position of each story's corroborated merge subject in `commit_subjects(ORIGIN_MAIN)` (newest first; a candidate with none there sorts after every matched one, in ledger order), taking at most the cap minus the follow-ups this campaign already launched. That count comes from the campaign journal's fleet-cycle entries, read the way `_campaign_blocked_from_journal` reads campaign blocks, so the cap holds across every cycle of one campaign. The candidates beyond it are named in one INFO finding (how many wait, and the cap) and wait for a later campaign.
- The drain cycle (`cli/dispatch.py`, where it builds each station's backlog) reads the ledger and each row's spec at `origin/main` (`dispatch_core.spec_text_at_ref`), and appends each station's selected follow-ups after its implementable backlog, newest landing first, before `plan_station_queue`. Mode accounting, declared skips, `_station_blocked_map` and campaign blocks apply to a follow-up exactly as to any story; the launch is Story 73.1's `dispatch_once` path.
- Every guard that advances past a merged key (Story 50.1 Part B's already-landed advance; `_reconcile_blocked_against_main`'s merged prune) judges a follow-up entry by its row, not by the story's first merge: a follow-up whose row is open is not "already landed".
- Stale rows are named in the cycle's findings (a WARN naming the row and why it is not dispatched) and never dispatched.
- `--stories` is unchanged (it still refuses a `done` key).

Ledger key: `73-2-a-drain-schedules-the-follow-up-review-a-landed-story-recommended`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: feature / S / 73.1.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-281 (FR-228; amended 2026-09-28, operator ruling: the per-campaign cap `dispatch.max_followup_reviews_per_campaign`, default 2, newest landings first); MARSHL-CAP-6 (Story 33.8, the `dispatch` policy block the key joins).
- Kinship: `spec-pyforge-doctor:DOCTOR-CAP-86` (Doctor checks on every PR that a done story's recommended follow-up review is carried).
- Kinship: `spec-pyforge-marshal` MARSHL-CAP-274 (Story 65.1: `drain --plan` computes each station's queue through the same functions, so it lists the follow-ups and stale rows this story adds; `drain --plan` is not built here); MARSHL-CAP-275 (Stories 66.1, 66.2, the rows).

## Acceptance Criteria

- Given a station with an empty implementable backlog, an open `DW-FRR-51-2` row and 51.2's spec on `origin/main` reading `done` with the flag true When a drain cycle runs Then it dispatches one follow-up review run for 51.2 through `dispatch_once`
- Given that run landed and its row closed (Story 73.1) When the next cycle runs Then nothing is dispatched for 51.2
- Given a non-empty implementable backlog When the cycle plans Then the follow-up queues after the backlog
- Given a closed `DW-FRR-51-2` row, or an open row whose spec reads the flag false, or a `done` spec with no row When a cycle runs Then nothing is dispatched for 51.2, and the open-but-stale row is named in a WARN finding
- Given a follow-up run that failed When the next cycle plans Then it is a campaign block like any story's (not re-dispatched in the same campaign)
- Given the ledger twin When any of the above runs Then `51-2` reads `done` before, during and after, and no ledger key is added or flipped
- Given Story 65.1's `drain --plan` is present When it runs on the first fixture Then it lists the 51.2 follow-up (and names a stale row and how many follow-ups wait)
- Given the row gate removed (candidates taken from specs alone) When the second-cycle fixture runs Then 51.2 is dispatched again and the test fails (mutation)
- Given 181 open qualifying `DW-FRR` rows across the stations' fixture ledgers, each story's corroborated merge subject on `origin/main`, and the default policy When a drain campaign runs its cycles Then it dispatches exactly 2 follow-ups — the two newest landings by merge-subject position — and one INFO finding names 179 waiting with the cap 2 (amended 2026-09-28)
- Given those two follow-ups landed and their rows closed When the next campaign runs Then it dispatches exactly the next 2 newest; given a campaign's first cycle launched 2 When its later cycles plan Then they queue no further follow-up
- Given `max_followup_reviews_per_campaign = 0` under `[dispatch]` in `_bmad-output/policy-defaults.toml` When a campaign runs Then no follow-up is queued and the INFO finding names every qualifying row as waiting
- Given a station's project `marshal-policy.toml` setting `max_followup_reviews_per_campaign` under `[dispatch]` When a campaign runs Then a WARN names that file and the key, and the repository-layer cap applies
- Given `max_followup_reviews_per_campaign = -1` (or a non-integer) in any layer When the policy composes Then the `dispatch` block is rejected with `MRS-POLICY-002`, as a bad `max_parallel` is; a `[dispatch]` block with only `max_parallel` still composes, with the cap at 2
- Given a candidate whose story has no corroborated merge subject on `origin/main` When the campaign selects Then it sorts after every candidate that has one
- Given the cap removed from the selection When the 181-row fixture runs Then more than 2 follow-ups are queued and the test fails (mutation)

## Boundaries & Constraints

**Always:** Implement only the Surface named in `epics.md` Story 73.2. Gate every follow-up on its row's state; read spec state and landing order from `origin/main`. Keep queue selection, the cap and the order pure in `core/` (AD-4). Queue follow-ups after the implementable backlog. Count the cap per campaign, across every station and cycle, from the campaign's own journal.

**Never:**
- Do not put a `done` key back in `station_backlog`'s implementable set or flip any ledger key.
- Do not dispatch a follow-up whose row is closed or absent, or whose spec no longer reads `done` with the flag true.
- Do not queue more follow-ups in one campaign than `dispatch.max_followup_reviews_per_campaign`, and do not let a station's project layer raise or lower it (amended 2026-09-28).
- Do not change `--stories`, `plan_station_queue`'s mode semantics or `dispatch_once` (Story 73.1 owns the launch).
- Do not build `drain --plan` here (Story 65.1).
- Do not hand-edit `sprint-status-ledger.yaml`, `deferred-work-ledger.md` or `SPEC.md`; do not run `scripts/bmad-switch`.

Co-governing Specs: `spec-pyforge-marshal` (owner of `src/shared/packages/pyforge-marshal/**`) and `spec-pyforge-core` (co-governs every station's `src/`) — reconcile each one the spec-surface detector names.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| open row, qualifying spec | backlog empty | one follow-up dispatched | none |
| row closed after landing | next cycle | nothing for that story | none |
| backlog non-empty | open row | follow-up after the backlog | none |
| stale row | open, spec flag false | not dispatched; WARN names the row | none |
| no row | spec `done`, flag true | not dispatched (no row, no gate) | none |
| failed follow-up | campaign block | not re-dispatched this campaign | as any story |
| ledger unreadable | deferred-work ledger unreadable | no follow-ups this cycle for that station | WARN naming the path |
| more candidates than the cap | 181 open qualifying rows, default policy | 2 queued, newest landings first; the rest wait | INFO names the waiting count and the cap |
| cap already spent | this campaign launched 2 in an earlier cycle | no further follow-up this campaign | none |
| cap 0 | `[dispatch]` `max_followup_reviews_per_campaign = 0` in the repository defaults | none queued | INFO names the waiting count |
| project layer sets the cap | a station's `marshal-policy.toml` `[dispatch]` | repository-layer cap applies | WARN names the file |
| invalid cap | negative or non-integer | `dispatch` block rejected | `MRS-POLICY-002` |
| no merge subject on `origin/main` | hand-landed under another subject | sorts after every matched candidate, in ledger order | none |

</intent-contract>

## Code Map

Paths sit under `src/shared/packages/pyforge-marshal/src/pyforge/marshal/` (`<pkg>/`); tests under `src/shared/packages/pyforge-marshal/tests/unit/`. The contract's line numbers are stale (re-measured 2026-10-01); anchors here are symbols. Story 73.1 is on this branch.

- `<pkg>/core/policy.py` -- `_DISPATCH_BLOCK_KEYS`, `DEFAULT_POLICY["dispatch"]`, `_valid_dispatch_block`; `_valid_landing_grace_seconds` is the non-negative-int validator with the magnitude probe the new key reuses; `resolve_landing_check_settings` is the pattern for a consumer-side default (`_merge_field` replaces a `dispatch` block whole, so a block omitting the key reads 2 at the consumer). The contract's "carries only `max_parallel`" is stale: Story 80.1 added three `landing_check_*` keys.
- `<pkg>/core/deferred_work.py` -- `_FOLLOWUP_REVIEW_HEADING_RE`, `_open_followup_review_rows`, `open_followup_review_id`, `followup_review_id` (row id `DW-FRR-<hyphen key>`; `normalize` reads it back). The all-rows read joins them (pure, AD-4).
- `<pkg>/core/dispatch_fleet.py` -- `NON_IMPLEMENT_STATUSES` and `station_backlog` stay untouched; `StationCycleResult.to_payload` (journal row), `plan_station_queue` (mode accounting, advance reasons), `FleetCampaignMode`; the candidate, cap-selection and landing-order functions join here (pure).
- `<pkg>/core/promotion.py::corroborated_merged_story_keys` -- one subject in, at most one key out; reuse it per subject to get a key's position (never re-implement the classifier).
- `<pkg>/cli/dispatch.py` -- `plan_station_cycle` (read-only per-station planner shared with `drain --plan`; `backlog` is built here), `StationCyclePlan`, `execute_fleet_cycle` (findings, results, dispatch loop), `_campaign_blocked_from_journal` (the journal-fold pattern for the launched count), `_reconcile_campaign_blocked` (merged prune, reads the whole `origin/main`: Story 73.1's deferred D1), `station_story_block_facts` (Story 50.1 Part B already-landed advance), `_station_blocked_map`, `_compose_policy`, `run_fleet_drain` (`--stories` refusal `MRS-DISP-032` stays), `_derive_followup_review` (Story 73.1: the ledger read at `ORIGIN_MAIN` through `vcs.file_text_at_ref`).
- `<pkg>/cli/drain_plan.py` -- `run_drain_plan` calls `plan_station_cycle` per station; `evaluate_story` refuses `already-landed` from `_StationReads.merged_keys()` (wrong for a follow-up); `_plan_station` payload row and `render_plan_text`.
- `<pkg>/cli/config.py` -- `read_repo_policy_defaults`, `conventional_project_policy_path`, `_read_project_policy`: the repository layer and a station's project layer.
- `<pkg>/core/findings.py` -- registered finding codes; any new code is registered here (prefer an existing `MRS-DRAIN-*` code if one fits).
- `tests/unit/test_dispatch_fleet.py` (fleet fakes, `execute_fleet_cycle`, `run_fleet_drain`), `test_drain_plan.py`, `test_policy.py`, `test_deferred_work.py`.
- Read-only: `sprint-status-ledger.yaml`, `deferred-work-ledger.md`, every `SPEC.md`, `.claude/skills/bmad-build-auto/`.

## Tasks & Acceptance

**Execution:**
- `<pkg>/core/policy.py` -- `dispatch.max_followup_reviews_per_campaign` (default 2, non-negative int; `_valid_followup_review_cap` over `_valid_landing_grace_seconds`), `resolve_followup_review_cap(effective)` (default when absent) -- the operator's per-campaign cap.
- `<pkg>/core/deferred_work.py` -- `open_followup_review_story_keys(ledger_text)`: story keys of rows headed `DW-FRR-<story>` with `origin: dispatch-followup-review` and `status: open`, ledger order -- the row gate.
- `<pkg>/core/dispatch_fleet.py` -- `FollowupCandidate`, `StaleFollowupRow`, `station_followup_queue` (row gate x spec `done` + flag true; the rest of the open rows are stale), `landing_positions` (newest-first position of each corroborated merge subject), `select_campaign_followups` (newest landing first, unmatched after, in ledger order; cap minus launched; the waiting remainder), `StationCycleResult.followup_reviews` (payload key only when non-empty) -- all pure.
- `<pkg>/cli/dispatch.py` -- `plan_followup_reviews` (reads each cycle station's ledger and specs at `origin/main`, the repository-layer cap, the journal's launched count, a project-layer WARN, an unreadable-ledger WARN, the INFO and stale WARN facts), `plan_station_cycle(..., followups=())` appends a station's selected follow-ups after its implementable backlog (never under `--stories`), `execute_fleet_cycle` emits the findings and records the follow-ups it dispatched on the station result, `_followups_launched_from_journal` folds the campaign's fleet-cycle outcomes, `station_story_block_facts` skips the Part B already-landed advance for a follow-up, `_reconcile_campaign_blocked` never prunes a follow-up entry as merged.
- `<pkg>/cli/drain_plan.py` -- `run_drain_plan` plans the same follow-ups, lists them on the station row, names stale rows and the waiting count, and `evaluate_story` no longer refuses a follow-up as `already-landed`.
- Tests (`tests/unit/`): `test_policy.py` (cap default, validation, `[dispatch]` with only `max_parallel`), `test_deferred_work.py` (all-rows read), `test_dispatch_fleet.py` (pure functions, every I/O-matrix row, the 181-row fixture, both mutations, the two-campaign and cap-spent scenarios, the campaign block, the ledger twin), `test_drain_plan.py` (the `--plan` row) -- no ledger key added or flipped in any fixture.
- Spec memlogs -- name every governed path on `spec-pyforge-marshal`'s `.memlog.md` and on each co-governor `spec-surface` names (`uv run _bmad/scripts/memlog.py append`); never `--write-baseline`.

**Acceptance Criteria:**
- Given the change, when the station suite, `lint-types` and `spec_surface_reconcile.py` run, then all pass and the touched modules keep their coverage floors
- Given a normal drain (no `DW-FRR` rows), when a cycle runs, then its findings, results and journal payload are byte-identical to before this story

## Spec Change Log

## Review Triage Log

### 2026-10-01 — Review pass
- verdicts: 40 findings — high 0, medium 7, low 31, false 2, maybe-false 0
- layers: Blind Hunter (13), Edge Case Hunter (11), Verification Gap (2 gaps and 3 `Other findings`), Intent Alignment (11 divergences). Ids carry the layer's initials and the order it reported. The Verification Gap layer's two gap findings arrived pre-verified and were graded from their filed evidence; every other row was verified against the code. The review diff covered the package paths only (`src/shared/packages/pyforge-marshal/`), so the two memlog entries and this spec were outside what the layers read.
- routing: no `intent_gap` and no `bad_spec`. Seven entries routed `patch`: A (BH-6, EC-3, VG-4; medium), B (EC-6, IA-8, with the docstring part of BH-3 and EC-5; medium), C (VG-1; medium), D (VG-2; medium), E (BH-10; low), F (the vacuous assertion in BH-11; low), G (VG-5; low). All were applied by the implementation subagent re-engaged by id. No `defer` entry. The other 28 rows are rejected (26 low, 2 false), each with its reason.
- findings:
  - `[low]` `[reject]` BH-1 A malformed `policy-defaults.toml`, or `max_followup_reviews_per_campaign = -1`, silently reads as the default 2 because `_repository_followup_review_cap` discards the repo-defaults finding and `compose`'s findings — it follows `_compose_policy`'s own posture (both are discarded there too; `marshal config` and `compose` are the loud boundary and report `MRS-POLICY-002`), `0` is a valid value the drain honors, and falling back to the default on an invalid value is what the contract says ("any other value rejects the block"); surfacing it in the drain adds a branch and a finding for a typo state.
  - `[low]` `[reject]` BH-2 `_valid_followup_review_cap` reuses `_valid_landing_grace_seconds`, whose rationale does not hold and which couples the cap to a future grace ceiling — the reuse is deliberate: the magnitude probe is needed because the cap is formatted into the `MRS-DRAIN-019` message (an int past Python's digit limit raises there), and a ceiling added to the grace validator is hypothetical; an own validator adds a function for no reachable case.
  - `[low]` `[patch]` BH-3 A failed `origin main` fetch is swallowed with no finding, although `plan_followup_reviews`' docstring says a git failure degrades to a named finding — the harm needs a failed fetch and a remote-tracking ref older than a landing, and the launch's own fetch is best effort the same way (Story 73.1's P2-BH-1, rejected), so no finding is added; the docstring overclaim is real and is corrected in entry B.
  - `[low]` `[reject]` BH-4 One code (`MRS-DRAIN-018`) covers four conditions and the stale-row WARN has no rate limit (up to 181 per tick) — a WARN naming each stale row is the contract; the messages differ per condition; a row goes stale only when its flag flips false without the row closing, so the 181-row case is not a reachable steady state, and aggregating or rate-limiting adds branches.
  - `[low]` `[reject]` BH-5 A stale row has no way out and the WARN names no remedy — repeating each cycle is the contract ("named in the cycle's findings"), and closing a row is the intake and finalize's job; this story may not edit the ledger.
  - `[medium]` `[patch]` BH-6 A follow-up entry is judged by the story's original run: `station_story_block_facts(followup_entry=True)` only skips Part B and still reads the most recent run for the story key, so a story whose first run reads FAILED and that landed with no corroborated merge subject (the matrix's "hand-landed under another subject") has its follow-up blocked — verified: the existing test seeds exactly that unmarked failed run and asserts the block; run directories persist, so the block holds in every later campaign, and because the cap takes the newest N before block evidence is read, a blocked head holds up the rows behind it. Entry A. Fix applied: `station_story_block_facts` skips any run whose launch journal carries no follow-up marker when `followup_entry` is true (`cli/dispatch.py`), so only a follow-up's own marked runs judge it. New tests: an unmarked failed run does not block the entry, a marked failed run does, and an older marked run still judges beneath a newer unmarked one; the existing already-landed test now seeds a marked run. Forcing `followup_entry` false fails 6 tests.
  - `[low]` `[reject]` BH-7 The cap counts launches only from fleet-cycle OUTCOME rows, so a crash between `dispatch_once` and the journal write loses a launch — the contract dictates the source ("the campaign journal's fleet-cycle entries, read the way `_campaign_blocked_from_journal` reads campaign blocks"), the window is the one every station result and campaign block has, and an intent-time journal entry is a second write path for a process-kill state.
  - `[low]` `[reject]` BH-8 `open_followup_review_story_keys` requires `origin: dispatch-followup-review` while `open_followup_review_id` and `close_followup_review_row` check status only, and `_ROW_ID_PREFIX` duplicates a literal — the carry in finalize is the only minter of a `DW-FRR-` heading and always writes that origin, the contract names the origin as the gate, and a shared row parser is a larger change than the claim.
  - `[low]` `[reject]` BH-9 Per-cycle cost is unbounded (one `git show` per open row, a full-history scan when a candidate has no merge subject) — `_reconcile_campaign_blocked` and `drain_plan.merged_keys` already corroborate the whole `origin/main` every cycle, `landing_positions` stops once every wanted story has a position, and the read is skipped once the cap is spent (`cap - len(launched) > 0`); a cache across cycles or a depth bound adds state.
  - `[low]` `[patch]` BH-10 Campaign modes are untested for follow-ups, so "mode accounting applies exactly as to any story" is unpinned — verified: every new cycle test uses `DRAIN_TO_ZERO`; the behavior is the contract's, and the gap is a missing pin. Entry E. Fix applied: two `leave_one` tests pin today's behavior (a station whose only queue entry is a follow-up is left with nothing dispatched; a station with a backlog plus a follow-up dispatches the backlog head first). No production change.
  - `[low]` `[patch]` BH-11 Several tests prove less than they claim — three claims: `test_a_fresh_campaign_id_starts_with_nothing_launched` shows camp-b dispatching nothing because the rows are in flight, not because of its budget (a fresh budget is shown by `test_once_the_two_landed_and_closed_the_next_campaign_takes_the_next_two`, so rejected); the `test_mutation_*` tests assert the stub's output (rejected: the real tests fail under the mutation, see IA-9); `assert [item for item in order[:2]] == [...]` restates the fixture and checks no behavior (true, patched). Entry F. Fix applied: the line and the `order` binding only it used are removed (the binding is now `_order`).
  - `[low]` `[reject]` BH-12 The place to set the cap does not exist and nothing documents it (`policy-defaults.toml` absent, `followups` plan key undocumented, no per-invocation override, AGENTS.md pre-PR items not evidenced) — `_bmad-output/policy-defaults.toml` exists in the tree and simply has no `[dispatch]` section; no document lists the `dispatch` keys beyond `policy.json`'s description and the docstrings (`landing_check_grace_seconds` appears in no other doc), and the contract resolves the cap from the repository layers only, so a per-invocation override is excluded; the memlog entries are in the working tree (the review diff covered the package paths) and `python scripts/spec_surface_reconcile.py` exits 0.
  - `[low]` `[reject]` BH-13 `FollowupPlan.waiting`, `.stale`, `.cap` and `.launched` are read only by tests — they are the plan's inspectable result, and no caller that will diverge is named; removing them means rewriting the tests that read them.
  - `[low]` `[reject]` EC-1 A selected follow-up whose ledger row is `review` or `blocked` (which `station_backlog` excludes) is queued — `blocked` with a spec reading `done` is not a state a story reaches (a held story has not landed), and a `review` row on a merged story is the case a review of landed work serves; a ledger-status read adds a guard.
  - `[false]` `[reject]` EC-2 A newer landing can precede an in-flight launched follow-up, the head is refused `MRS-DISP-021` and "joins campaign_blocked for good" — refuted: `_classify_attempt` maps `MRS-DISP-011` and `MRS-DISP-021` to `IN_FLIGHT`, and `_campaign_blocked_from_journal` records only `REFUSED` rows, so the refused-live head never joins the blocked map, is not counted launched, and waits.
  - `[medium]` `[patch]` EC-3 A follow-up entry has no run of its own, so the story's first-landing run directories are read as its failure — same claim and evidence as BH-6. Entry A.
  - `[false]` `[reject]` EC-4 A launched follow-up stays selected for free, so a completed-but-unlanded review is relaunched every tick and the cap bounds only distinct launches — refuted: `dispatch_once`'s Story 29.2 gate (`blocks_harness_relaunch` on the worktree-preferred spec, `done` with the flag now `false` after step 01) takes a relaunch to the MARSHL-CAP-4 land-only path (`MRS-DISP-040`, no new session); a live run is `MRS-DISP-011` in-flight and a failed one is blocked; bounding distinct launches is the contract.
  - `[low]` `[patch]` EC-5 The fetch failure is swallowed with no finding — same claim and evidence as BH-3. Entry B.
  - `[medium]` `[patch]` EC-6 `plan_followup_reviews` is read-only and `drain --plan` is read-only, but the plan path runs `git fetch` — verified: the plan never fetched before this change (`drain_plan.py` at the baseline has no fetch), MARSHL-CAP-274 requires a plan with "no worktree, session, run directory, journal entry, lock or other write", and a fetch writes `refs/remotes/origin/main` and uses the network; `test_the_plan_reads_but_never_writes_for_a_follow_up` does not see it because the fake records only `add_worktree` as a write. Entry B. Fix applied: `plan_followup_reviews` takes `fetch: bool = True` and `run_drain_plan` passes `False`; the docstring now says the drain's fetch is best effort (a failed fetch is tolerated, not named) and that the plan reads `origin/main` as the checkout holds it. The plan's no-writes test also asserts `vcs.fetched == []`; the drain-side fetch test is unchanged.
  - `[low]` `[reject]` EC-7 A repository without a resolvable `origin/main` gets an `MRS-DRAIN-018` WARN per station on every tick — an absent path reads `None` (no finding); only a git failure on the ref raises, and such a checkout cannot land a dispatch either (every merge fact reads `origin/main` since Story 72.1); the matrix asks for a WARN on an unreadable ledger, and a WARN exits 0 as before.
  - `[low]` `[reject]` EC-8 `landing_positions` scans the whole history when a wanted story has no merge subject — same claim and evidence as BH-9.
  - `[low]` `[reject]` EC-9 The gate reads spec state at `origin/main` while `dispatch_once` derives the marker from the primary checkout's local spec, so a lagging primary could launch an unmarked run — both reads are dictated (the contract schedules from `origin/main`; Story 73.1's contract reads the primary's tracked spec; Story 73.1's P2-BH-5 rejected the same seam), the primary resyncs at every finalize, and the effect is one wasted launch that heals when it resyncs; a second read and a "waiting for the primary" state add a branch. Carried into the residual risks.
  - `[low]` `[reject]` EC-10 A crash before the outcome entry loses the launched count — same claim and evidence as BH-7.
  - `[low]` `[reject]` EC-11 A story refused this campaign, hand-landed and now holding an open row keeps its stale first-attempt block — it needs a refusal, a hand landing and a new row inside one campaign, the effect is that the follow-up waits for the next campaign, and a block record carries nothing that tells a follow-up block from a story block.
  - `[medium]` `[patch]` VG-1 No cycle-level test reaches `followup_entry` through `_station_blocked_map`, `plan_station_cycle` or the harness-done re-plan, so deleting any of the three plumbings leaves every test green and a failed follow-up whose log says "already merged" would be stepped past as already landed — pre-verified by the layer's grep and demonstration. Entry C. Fix applied: two cycle-level fixtures and a control: a follow-up's own marked failed run whose log says "already merged" BLOCKS the station (`MRS-DRAIN-005`, no `MRS-DRAIN-004` skip, no `already-landed` prefix); the harness-done re-plan judges the next follow-up by its own runs only; the same failed run without the marker does not block. Emptying the follow-up set at `_station_blocked_map` (all three call sites pass through it) fails 3 of them.
  - `[medium]` `[patch]` VG-2 The follow-up cycle and plan are tested only serially, but the pyforge-marshal station's tracked policy sets `max_parallel = 2`, so its drain takes the wave branch — pre-verified by the layer (every cycle fixture is `_CYCLE_POLICY_SERIAL`, `_plan` injects `--max-in-flight 1`). Entry D. Fix applied: three wave-mode cycle tests (the follow-ups reach `wave.members`; every wave follow-up is journaled in `followup_reviews` and counted by the next cycle's `_followups_launched_from_journal`; a follow-up the wave refuses for `surface-overlap` is named by `MRS-DRAIN-016` and not counted launched) and a `--plan --max-in-flight 2` test (the row's `followups`, `stories` and `wave.members`). The tests found no defect in the wave path; no production change.
  - `[low]` `[reject]` VG-3 `plan_followup_reviews` picks the newest N before block evidence is read, so a follow-up whose last run failed keeps its slot in every later campaign and holds up the rows behind it — verified real, and it is the contract's own composition: the cap takes "the newest landings first, at most the cap minus the launched" and blocks apply "exactly as to any story", which for a story means a failed head stays blocked, loudly (`MRS-DRAIN-005` every cycle, "never auto-retried, manual override required"), until the operator acts; the fix (count blocked candidates against the cap, or read block evidence during selection) changes the operator-ruled selection. Entry A narrows it to a follow-up's own failed runs. Carried into the residual risks.
  - `[medium]` `[patch]` VG-4 `station_story_block_facts` matches runs by story key alone, so the story's own earlier failed or self-refused run is read as the follow-up's failure, and the Story 73.1 marker is not used to tell them apart — same claim and evidence as BH-6. Entry A.
  - `[low]` `[patch]` VG-5 `cli/config.py` comments still call the `dispatch` block "the three `landing_check_*` knobs", "four knobs" and "a four-key block" — verified at the three sites; the block has five keys. Entry G. Fix applied: the three comments in `cli/config.py` name the five keys.
  - `[low]` `[reject]` IA-1 The second campaign dispatches one story where the criterion says "exactly the next 2" — serial mode launches one story per station per cycle and both next-newest rows are marshal's, so the second launches once the first lands and closes its row (budget: cap minus launched); selection of two, the budget arithmetic and the cap across cycles each have a test, and a joined multi-cycle run is out of proportion for the unit tier (Story 73.1's IA-7 precedent).
  - `[low]` `[reject]` IA-2 The first campaign is one cycle and the two newest sit in different stations — the criterion's "exactly 2" holds there and across cycles by the same tests as IA-1.
  - `[low]` `[reject]` IA-3 Later cycles re-queue the launched follow-ups instead of queueing none (reading B1 against B2) — "no further" means no additional launches; a launched follow-up must stay in the queue so a live or finalizing review keeps the station `in-flight` (reading B2 would report the station drained while the review runs and let the campaign supervisor stop); the Design Notes state it and the cycle tests pin it.
  - `[low]` `[reject]` IA-4 The composed `dispatch` block for a `[dispatch]` with only `max_parallel` does not contain the cap — `_merge_field` replaces a block whole, so the default is supplied at the consumer (`resolve_followup_review_cap`), the pattern Story 80.1 set for the same block; the default policy carries the key and the test asserts the resolver reads 2.
  - `[low]` `[reject]` IA-5 `_repository_followup_review_cap` discards compose's findings, so an invalid cap in `policy-defaults.toml` gives no drain finding — same claim and evidence as BH-1.
  - `[low]` `[reject]` IA-6 The row parser is a new function and the pure function takes parsed rows and spec texts, where the contract says "through Story 73.1's parser" — the new function sits in that module and reuses its heading and status helpers (73.1's parser answers only "is this key's row open?"), and `station_followup_queue` takes exactly the contract's inputs (a) and (b), with the reads in `cli/` (AD-4).
  - `[low]` `[reject]` IA-7 The diff edits `drain_plan.py` though `drain --plan` is "not built here" — the criterion requires the plan to list the follow-ups and name stale rows and the waiting count, and the campaign-wide read sits outside `plan_station_cycle`, so the plan needs the call; the edits are wiring (a `followups` row key, one text line) plus the `evaluate_story` skip that stops an `already-landed` refusal for a follow-up.
  - `[medium]` `[patch]` IA-8 `plan_followup_reviews` fetches from `drain --plan`, a network read the contract did not ask for, and no test asserts it — same claim and evidence as EC-6. Entry B.
  - `[low]` `[reject]` IA-9 The mutation tests monkeypatch the function under test and assert the mutated outcome instead of showing a named real test failing — the real tests fail under the mutation: removing the cap fails 16 tests (the 181-row campaign, the newest-first and cap-zero cases, the cap-across-cycles test, the plan's waiting count and others) and removing the row gate fails 9 (the closed-row, second-cycle, stale-row and row-parser tests), run against the unmodified suite with the mutation injected by a pytest plugin from the scratchpad; the in-suite tests record the criterion's mutated outcome.
  - `[low]` `[reject]` IA-10 Other corroborated-merge readers (`dispatch_supervisor`, `dispatch_land`, finalize, `status.py`) are not touched, and the open-row filter in `_reconcile_campaign_blocked` applies to every blocked entry — those readers are Story 73.1's surface and carry its marker; the two guards the contract names, and both entries of Story 73.1's deferred D1 (`_reconcile_campaign_blocked`, `drain_plan.merged_keys`), are handled here; the second claim is EC-11's.
  - `[low]` `[reject]` IA-11 The diff edits files beyond the Surface `epics.md` lists (`deferred_work.py`, `drain_plan.py`, `findings.py`, `verdict.py`, `schemas/policy.json`) and tests beyond its three — each is required by the contract: the row read is "through Story 73.1's parser in `core/deferred_work.py`", a new finding code must be registered and classified (the registry meta tests), `policy.json` describes the `dispatch` field, and the plan criterion needs `drain_plan.py`; all sit inside marshal's default surface (`spec_surface_reconcile.py` exits 0) and the intent does not exclude them.

## Design Notes

- Selection is two-phase: one campaign-wide read (`plan_followup_reviews`) before the per-station loop, then each station's planner receives only its own selected follow-ups. `drain --plan` makes the same read, so the plan cannot drift from the drain.
- A follow-up this campaign already launched stays queued while its row is open and costs no further cap: a live one then reads `in-flight` and a failed one blocks, exactly as any story's. Only new follow-ups spend `cap - launched`.
- Landing order reuses `corroborated_merged_story_keys` one subject at a time; the first index at which a key appears is its newest landing.
- A follow-up entry is judged by its own runs (review pass 2026-10-01, entry A): `station_story_block_facts(followup_entry=True)` skips every run whose launch journal carries no Story 73.1 follow-up marker, so the story's first-life run (a failed implementation that later landed with no corroborated merge subject) never blocks the review, while a follow-up's own failed run does.
- `drain --plan` never fetches (review pass 2026-10-01, entry B): `plan_followup_reviews(..., fetch=False)` reads `origin/main` as the checkout holds it, so a plan writes no ref and touches no remote (MARSHL-CAP-274); the drain fetches once, best effort, when any row is open, so a row a landed review already closed is not read as open.

## Source

Contract authored from the operator's 2026-09-28 direction, `docs/dreams/pyforge-marshal.md`'s 2026-09-28 entry (*a drain runs the follow-up review a landed story recommended*) and `spec-pyforge-marshal` MARSHL-CAP-281 with its 2026-09-28 direction entry in the Spec's `.memlog.md`, decomposed the same session as Epic 73's mint. Amended the same day from the operator's ruling on the wave size — a per-campaign cap, default 2, newest landings first (the Spec's `.memlog.md` decision entry of 2026-09-28 and MARSHL-CAP-281's amended text).

## Binding

Parent Spec capability: `spec-pyforge-marshal` MARSHL-CAP-281 (FR-228).
Ledger key: `73-2-a-drain-schedules-the-follow-up-review-a-landed-story-recommended`.
Ledger status at mint: `backlog`.
Deps: Story 73.1 (the launch marker, the run semantics and the row close; scheduling before them would spend sessions that read finished at once and never land, and the open row would respawn them each campaign). Story 66.1 transitively, through 73.1.
Amended 2026-09-28 (operator ruling): the per-campaign cap `dispatch.max_followup_reviews_per_campaign`; key, status and Deps kept.
Policy: no `[epic_surfaces]` entry; the Surface, including `core/policy.py`, is inside marshal's default surface.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0 (ruff, `ruff format --check`, mypy over the ten packages).
- `python scripts/spec_surface_reconcile.py` — expected: exit 0 once every governed path is named on the owning Spec's `.memlog.md` and each co-governor's (never `--write-baseline`).

## Auto Run Result

Status: done
Blocking condition: none

**Summary of implemented change.** A drain now schedules the follow-up review a landed story recommended. `dispatch.max_followup_reviews_per_campaign` (default 2; an integer of 0 or more; 0 turns scheduling off; anything else rejects the `dispatch` block with `MRS-POLICY-002`) joins the policy's `dispatch` block, and a `[dispatch]` block that declares only `max_parallel` reads the cap at 2 through `resolve_followup_review_cap`, the consumer-side default Story 80.1 set for the same block. The drain reads each station's `deferred-work-ledger.md` at `origin/main` and each open `DW-FRR` row's story spec at `origin/main`. A row is a candidate only when its `origin:` is `dispatch-followup-review`, its `status:` is `open` and its spec reads `done` with `followup_review_recommended` true; an open row whose spec no longer qualifies is named in a `MRS-DRAIN-018` WARN and never dispatched. The campaign selects across every station, newest landing first by the position of each story's corroborated merge subject in `commit_subjects(ORIGIN_MAIN)` (a story with no such subject sorts after every matched one, in ledger order), taking at most the cap minus the follow-ups the campaign's journal says it already launched (`followup_reviews` on the fleet-cycle station rows). The rest are named in one INFO finding (`MRS-DRAIN-019`) with the waiting count and the cap. The cap comes from Marshal's default and `_bmad-output/policy-defaults.toml` only; a station project layer that sets it draws a WARN and is not applied. Each station's selected follow-ups are appended after its implementable backlog before `plan_station_queue`, so mode accounting, declared skips, the blocked map and campaign blocks apply as to any story; the launch is Story 73.1's `dispatch_once`. Story 50.1 Part B's already-landed advance and the merged prune in `_reconcile_campaign_blocked` judge a follow-up entry by its row. `--stories` and `station_backlog` are unchanged (a `done` key never enters the implementable set) and no ledger key is added or flipped. `factory drain --plan` lists the same follow-ups, names stale rows and the waiting count, and reads `origin/main` without fetching. Beyond the contract: two finding codes (`MRS-DRAIN-018` WARN, `MRS-DRAIN-019` emitted at INFO and classified WARN because the lattice has no INFO rung), a best-effort `git fetch origin main` in the drain when any row is open (a stale remote-tracking ref would show a row a landed review already closed, and the review would run twice), and the combined queue passed to the finalize-pending check so a landed follow-up whose row is not yet closed reads in-flight and is not relaunched.

**Files changed** (net against `baseline_revision`: 17 files, +2555/−65; paths under `src/shared/packages/pyforge-marshal/` unless noted):
- `src/pyforge/marshal/core/policy.py` — the cap key (`DEFAULT_MAX_FOLLOWUP_REVIEWS_PER_CAMPAIGN`, `MAX_FOLLOWUP_REVIEWS_KEY`), `_valid_followup_review_cap`, `resolve_followup_review_cap`, and the `dispatch` block validator admitting it.
- `src/pyforge/marshal/core/deferred_work.py` — `open_followup_review_story_keys`, every open dispatch-twin row in ledger order (pure).
- `src/pyforge/marshal/core/dispatch_fleet.py` — `FollowupCandidate`, `StaleFollowupRow`, `FollowupSelection`, `station_followup_queue`, `landing_positions`, `select_campaign_followups`, `followup_backlog_entries`, `followups_launched` and the `followup_reviews` journal key on `StationCycleResult` (pure).
- `src/pyforge/marshal/cli/dispatch.py` — `FollowupPlan` and `plan_followup_reviews` (the campaign-wide read), `plan_station_cycle(followups=…)`, `execute_fleet_cycle` (findings, the launched record), `_followups_launched_from_journal` over a shared `_fold_campaign_journal`, the follow-up judgement in `station_story_block_facts`, `_station_blocked_map` and `_reconcile_campaign_blocked`.
- `src/pyforge/marshal/cli/drain_plan.py` — the plan lists follow-ups, plans with `fetch=False`, and `evaluate_story` no longer refuses a follow-up as `already-landed`.
- `src/pyforge/marshal/core/findings.py`, `src/pyforge/marshal/core/verdict.py` — register and classify `MRS-DRAIN-018` and `MRS-DRAIN-019`.
- `src/pyforge/marshal/schemas/policy.json`, `src/pyforge/marshal/cli/config.py` — the `dispatch` field's description and three comments name the five keys.
- `tests/unit/` — `test_policy.py`, `test_deferred_work.py`, `test_dispatch_fleet.py` (pure functions, every I/O-matrix row, the 181-row campaigns, both mutations, wave mode, `leave_one`, the follow-up judgement), `test_drain_plan.py`, `test_findings.py`.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md` and `…/spec-pyforge-core/.memlog.md` — two surface-reconcile entries each (the implementation and the review follow-up) naming every governed path; no baseline stamped.
- This story spec — status, triage log, Design Notes, Verification, this section.

**Review findings breakdown.** 40 findings (high 0, medium 7, low 31, false 2). Entries routed `patch`: 7, all applied (no `intent_gap`, no `bad_spec`, `review_loop_iteration` stays 0): four medium — A (follow-up entry judged by its own marked runs: BH-6, EC-3, VG-4), B (the plan never fetches: EC-6, IA-8, with the docstring part of BH-3 and EC-5), C (cycle-level fixtures for the follow-up judgement: VG-1), D (wave-mode and `--plan --max-in-flight 2` tests: VG-2) — and three low — E (a `leave_one` pin: BH-10), F (a vacuous assertion removed: part of BH-11), G (stale `config.py` comments: VG-5). Deferred: none. Rejected: 28 (26 low, 2 false), each with its reason in the Review Triage Log:
- `false`: EC-2 (a refused-live head is `IN_FLIGHT`, which the campaign block map never records), EC-4 (a relaunch of a completed unlanded follow-up takes Story 29.2's land-only path, not a new session).
- `low`: BH-1, IA-5 (the cap's compose findings follow `_compose_policy`'s own discard posture); BH-2 (the grace validator's magnitude probe is needed for the `MRS-DRAIN-019` formatting); BH-4, BH-5 (a WARN per stale row is the contract); BH-7, EC-10 (the launched count's source is the contract's); BH-8 (finalize is the only minter of the row id and origin); BH-9, EC-8 (the history corroboration has precedent and stops early); BH-11's other two claims (covered by other tests; the real tests fail under the mutations); BH-12 (the policy file exists; no other doc lists the `dispatch` keys; no override by contract); BH-13 (fields tests and the plan read); EC-1 (no reachable `blocked` + `done` state); EC-7 (a repository with no `origin/main` cannot land a dispatch); EC-9 (both spec reads are dictated, self-healing); EC-11, IA-10's second claim (a one-campaign window); VG-3 (the contract's own composition, loud and operator-actionable); IA-1, IA-2 (each seam has its test); IA-3 (a launched follow-up must stay queued); IA-4 (consumer-side default, the Story 80.1 pattern); IA-6, IA-7, IA-11 (inside the contract); IA-9 (the real tests fail under the mutations).

**Follow-up review recommendation.** `true` (first pass; four medium entries patched, high 0, low 3). The specific unverified risk: the lagging-primary seam. The drain schedules a follow-up from the spec and ledger at `origin/main`, while `dispatch_once` derives Story 73.1's follow-up marker from the primary checkout's tracked spec. When the primary has not resynced after a landing, the follow-up launches as an unmarked run and the supervisor judges it by the story's first merge, the misjudgement Story 73.1 closed. No test crosses the two reads: the unit fakes serve one spec to both, and the real-git tests cover the supervisor's scope, not this hand-off (finding EC-9, rejected as low on the assumption that finalize's resync closes the window). Review pass patched medium: 4 (A, B, C, D), low: 3 (E, F, G), high: 0.

**Verification performed** (all on the final tree, exit codes read directly):
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — exit 0, 9757 passed, 1 skipped, 12 deselected (9745 before the patch round, plus its 12 new tests).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — exit 0, 130 passed, 3 skipped.
- `pixi run --frozen -e pyforge-guild lint-types` — exit 0 (ruff, `ruff format --check`, mypy "no issues" over ten packages, target-version and pre-commit checks).
- `python scripts/spec_surface_reconcile.py` — exit 0; `pixi run --frozen -e pyforge-guild spec-surface-check` — exit 0 (warn-only `stale-surface` globs of `spec-pyforge-steward`, none a path this change touched). No `--write-baseline` was run; the sprint-status ledger, the deferred-work ledger and every `SPEC.md` are untouched, and nothing under `implementation-artifacts/` is tracked.
- Matrix audit: the 71 tests added by the implementation ran by name verbosely (81 cases, 0 failed, 0 skipped), and the 12 patch-round tests the same (12 passed). Rows map to tests: open row with an empty backlog (`test_an_empty_backlog_and_an_open_row_dispatch_one_follow_up_review`); row closed after landing (`test_once_the_review_landed_and_its_row_closed_nothing_is_dispatched`); non-empty backlog (`test_a_non_empty_backlog_dispatches_first_and_the_follow_up_queues_after_it`); stale row and no row (`test_a_stale_open_row_and_a_row_less_spec_dispatch_nothing_and_the_stale_row_is_named`); failed follow-up (`test_a_follow_up_whose_run_failed_is_a_campaign_block_like_any_story`, `test_a_follow_up_refused_this_campaign_is_blocked_from_the_journal_not_retried`); unreadable ledger (`test_an_unreadable_deferred_work_ledger_queues_nothing_for_that_station_and_names_the_path`); 181 rows (`test_181_open_rows_a_campaign_dispatches_exactly_the_two_newest_landings`); cap spent (`test_the_cap_holds_across_every_cycle_of_one_campaign_from_its_journal`); cap 0 (`test_a_cap_of_zero_in_the_repository_defaults_queues_nothing_and_names_every_row_waiting`); project layer (`test_a_station_project_layer_that_sets_the_cap_draws_a_warn_and_changes_nothing`); invalid cap (`test_an_invalid_follow_up_review_cap_rejects_the_dispatch_block_as_a_bad_max_parallel_does`); no merge subject (`test_a_candidate_with_no_merge_subject_on_origin_main_sorts_after_every_matched_one`).
- Mutations, each injected by a pytest plugin from the scratchpad into the unmodified suite (the unmutated suite passes): the cap removed from the selection fails 16 tests; the row gate removed fails 9; the follow-up set emptied at `_station_blocked_map` fails 3; the follow-up entry's marker skip removed (`followup_entry` forced false) fails 6.
- Matched sources: `pixi run` in this worktree imports `src/shared/packages/pyforge-marshal/src/pyforge/marshal/` of this worktree (checked), so the runs above tested this tree.

**Residual risks.**
- The lagging-primary seam above (EC-9), unverified.
- A failed follow-up keeps its slot in the newest-N selection of every later campaign until the operator acts, because the cap takes the newest N before block evidence is read, and the cap is campaign-wide. It is the contract's composition and is announced every cycle (`MRS-DRAIN-005`); it holds up that campaign's follow-ups behind it (VG-3, rejected as low).
- A process killed between a follow-up's launch and the cycle's journal write loses that launch from the campaign's count, so a later cycle can queue one more than the cap (BH-7).
- Cost: a cycle with open rows reads one spec per row and the history until every wanted story has a merge subject; about 181 reads per cycle at the Story 66.2 backfill's size, not measured, and skipped once the cap is spent (BH-9).
- A failed `git fetch origin main` in the drain is tolerated without a finding (BH-3); the stale-ref case needs a landing inside the stale window.
- Every follow-up test runs against fakes for git, the harness and the process; no real-git drain of the follow-up path was run.
- In parallel mode the wave's effective surface is the spec's declared surface intersected literally with the policy surface, so a glob the policy does not carry reads as empty and counts as disjoint; the wave tests use globs the policy carries. This predates the story and is unchanged.

**Process note.** The implementation and the four review layers ran as blocking Agent calls and returned inline. The patch round re-engaged the same implementation agent by id with `SendMessage`, which resumes an agent in the background and offers no blocking form; this run waited for it by polling its transcript until it was idle with no pending tool call, and used its work only after that, checking it against the diff and the runs above rather than its report. The Edit and Write tools were not used under `implementation-artifacts/`.

## Criteria from v6 epics.md (Story 73.2)

As the operator draining a station,
I want open follow-up-review rows whose story still asks for one queued after the station's backlog, a bounded few per campaign,
So that a recommended review runs without a hand dispatch, once, and never again after it lands, without one campaign spending a
session on every flagged story at once.

**Type:** feature • **Effort:** S • **Deps:** 73.1 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-281 (FR-228; amended 2026-09-28); AD-4,
AD-75 • MARSHL-CAP-6 (the `dispatch` policy block) • Story 65.1 (Kinship: `drain --plan` lists the follow-ups)
**Surface:**
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py` (pure: the follow-up queue from the open rows
  and each story's spec state; stale rows named; the campaign's selection — newest landing first by merge-subject position on
  `origin/main`, at most the cap minus the follow-ups the campaign already launched) and `cli/dispatch.py` (the drain cycle reads
  each station's tracked `deferred-work-ledger.md`, reads each row's spec on `origin/main`, resolves the cap from the repository's
  layers and counts the campaign's launched follow-ups from its journal, appends the selected follow-ups after the implementable
  backlog, and names the waiting rows (INFO) and a station layer that sets the cap (WARN); `--stories` is unchanged).
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py` (amended 2026-09-28): `DEFAULT_POLICY["dispatch"]`
  gains `"max_followup_reviews_per_campaign": 2`; `_valid_dispatch_block` admits it as an optional non-negative integer (0 turns
  scheduling off; anything else `MRS-POLICY-002`).
- Tests: `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py`, `tests/unit/test_dispatch.py`,
  `tests/unit/test_policy.py`.

**Given** a station whose backlog is empty, an open `DW-FRR-51-2` row, and 51.2's spec on `origin/main` reading `done` with the flag
true
**When** a drain cycle runs
**Then** it dispatches one follow-up review run for 51.2 (Story 73.1's launch), and after that run lands and closes the row, the next
cycle dispatches nothing for 51.2
**And** with a non-empty backlog the follow-up queues after it; a closed row, an open row whose spec reads the flag false, and a
`done` spec with no row dispatch nothing (the stale row named in the cycle's findings); a failed follow-up is a campaign block like
any story; with 181 open qualifying rows and the default policy a campaign dispatches exactly 2 — the two newest landings — names
179 waiting (INFO), and the next campaign takes the next 2; a cap of 0 queues none; a station layer that sets the cap draws a WARN
and changes nothing; a negative cap is `MRS-POLICY-002`; removing the row gate makes the second cycle dispatch 51.2 again, and
removing the cap queues more than 2 (mutations); `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` green
**Amended 2026-09-28 (operator ruling):** the per-campaign cap `dispatch.max_followup_reviews_per_campaign` (default 2, newest
landings first) joins the story (key, status and Deps kept); the prior text queued every qualifying row, in ledger order.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-228` (FR-228). Restored: `MARSHL-REQ-228` from `archive-v6/epics.md` line 7951 (Story 73.2's `**FR/AD:**` line: `FR-228`).
