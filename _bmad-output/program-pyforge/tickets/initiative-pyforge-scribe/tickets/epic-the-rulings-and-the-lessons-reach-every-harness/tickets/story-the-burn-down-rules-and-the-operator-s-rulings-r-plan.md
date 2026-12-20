---
title: '42.1: the burn-down rules and the operator''s rulings reach team memory'
type: chore
ticket: 1
created: '2026-11-29'
status: done
story: 42-1-the-burn-down-rules-and-the-operator-s-rulings-reach-team-memory
spec: spec-pyforge-scribe
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.claude/memory/feedback/'
  - '.claude/memory/project/'
  - '.claude/memory/hubs/'
  - 'archive/.claude/memory/feedback/merge-only-after-the-operator-says-merge-it.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-42-1-the-burn-down-rules-and-the-operator-s-rulings-reach-team-memory.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Team memory had the TMPDIR fix and the fail-first rule, but the Cursor run never opened those hubs, and the richer personal rules were never promoted (gap analysis sections 2 and 4; `harness-parity-research/04-memory-classification.md`). Rulings D2, D2a and D13.

**Approach:** Run `pixi run -e pyforge-guild scribe capture --promote` over the named entries (proposal, then one confirmation, the operator's), each rule reworded for every harness (no Claude-only mechanism, no home-directory path), one rule per record. Record the rulings as project records. Prune the superseded record per `.claude/memory/README.md` § When to prune.

Ledger key: `42-1-the-burn-down-rules-and-the-operator-s-rulings-reach-team-memory`. Type / Effort / Deps: chore / S / —. Flag: none (`type: chore`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-1 (capture and `--promote`) and SCRIBE-CAP-36 (the hub index), each realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Capture hygiene: no secrets, decision-grade facts only.
- Every record with `--description` (120 characters or fewer) and a hub.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never cite a home-directory file from a team record.
- Never delete a record; prune by moving it to the archive.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the rules that map to PR #2460's failures live only in the operator's personal Claude memory, and the team record `merge-only-after-the-operator-says-merge-it` contradicts the standing ruling D2
**When** `scribe capture --promote` promotes `your_own_prior_claim_is_not_evidence`, `verify_the_detector_not_just_the_artifact`, `parallel_adversarial_review_validated`, `reviewer_in_a_shared_worktree_commit_first`, `pre_push_hook_stashes_dirty_tree`, `exit_zero_is_not_a_verdict`, `a_green_build_does_not_license_a_recipe_fix`, `negative_claims_need_the_systems_own_listing` and the D2 cluster (`merge_own_prs_when_green`, `open_landing_prs_proactively`, `check_open_prs_every_event`), each with a `--description` and a hub, and `scribe capture --type project --hub project` records D1, D2 and every later ruling of 2026-11-29 (D29 among them), and D15, the Cursor attribution switch (`attributeCommitsToAgent` and `attributePRsToAgent` false in `~/.cursor/cli-config.json`), is held as an open operator act: its project record and a steward deferred-work row with `operator act open`, which the Cursor pilot (D22) waits on
**Then** `scribe recall "merge own PRs" --mode memory`, on a store compiled from this checkout, cites a `.claude/memory/` record that names D2, and each promoted rule has one hub line
**And** `merge-only-after-the-operator-says-merge-it` leaves the index by the pruning rule (moved to `archive/.claude/memory/feedback/`, its hub line removed), reworded in its successor as "quote the standing ruling when the permission check asks"; scribe's team-memory meta-tests pass

- **AC1 — D2 is found.** Expected: exit 0 from both. `scribe recall` itself exits 0 on a miss, and a worktree with no compiled store misses everything ("No grounded answer found"), so compile first and read the cited `[source: …]` paths.

  ```bash
  pixi run --frozen -e pyforge-scribe scribe graph compile
  ```

  ```bash
  python3 -c "import re,subprocess,sys; o=subprocess.run(['pixi','run','--frozen','-e','pyforge-guild','scribe','recall','merge own PRs','--mode','memory'],capture_output=True,text=True).stdout; p=re.findall(r'\[source: (\.claude/memory/[^\]]+\.md)\]', o); sys.exit(0 if any('D2' in open(x).read() for x in p) else 1)"
  ```

- **AC2 — The index holds its shape.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py -q
  ```

- **AC3 — The superseded record is out of the index.** Expected: prints 0.

  ```bash
  grep -c 'merge-only-after-the-operator-says-merge-it' .claude/memory/hubs/landing-ledger.md
  ```

- **AC4 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-test
  ```

- **AC5 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-live-test
  ```

- **AC6 — D15 waits as an operator act.** Expected: exit 0.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md').read(); b=[x for x in t.split('\n### ') if 'attributeCommitsToAgent' in x]; sys.exit(0 if b and 'operator act open' in b[0] else 1)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe SCRIBE-CAP-1 (realized, no text change); SCRIBE-CAP-36 (the hubs, realized); no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry "the rulings and the lessons reach every harness".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 42, minted with this story.
- Ledger key: `42-1-the-burn-down-rules-and-the-operator-s-rulings-reach-team-memory`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): D15, an open operator act the Cursor pilot needs (Cursor's co-author trailer would meet the `commit-msg` hook), gets its project record and a steward deferred-work row (AC6); AC1 compiles the store and asserts a cited record names D2, since recall exits 0 on a miss.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). The operator confirmed the promotion in this session ("Confirm all 11"), after a proposal run that wrote nothing.
  - **The promotion.** The 11 named rules were reworded for every harness (no Claude-only mechanism, no home-directory path, one rule per record, each with a `--description` of 120 characters or fewer) into a scratch source, and `scribe capture --promote --source <scratch>` promoted all 11 under `.claude/memory/feedback/`. Their hub lines were then moved from `hubs/feedback.md` to their topic hubs: `landing-ledger` (the D2 cluster), `git-worktree-hooks` (2), `station-contracts`, `skills-tooling` and `chain-planning` (1 each); three stay in `feedback`. The personal originals are marked `promoted: true` with a pointer, keeping the detail the team records leave out, so a later `--promote` pass classifies them `already-promoted`.
  - **The successor of `merge-only-after-the-operator-says-merge-it`** is `merge-own-prs-when-green`, which states ruling D2 and says to quote the standing ruling when the permission check asks. The old record moved to `archive/.claude/memory/feedback/` (`git mv`) and its line left `hubs/landing-ledger.md`.
  - **The rulings.** 30 project records under hub `project`, one per ruling of 2026-11-29 (D1, D2, D2a, D3 to D29), each citing the Tier-3 gap analysis as provenance.
  - **D15.** Held open: its project record, and the steward row `DW-steward-harness-parity-2026-11-29-1` with `operator act open`; the Cursor pilot (D22) waits on it.
  - **Green.** AC1 exit 0 (`scribe graph compile` exit 0; `scribe recall "merge own PRs" --mode memory` cites `.claude/memory/feedback/merge-own-prs-when-green.md`, which names D2). AC2 exit 0 (18 passed). AC3 prints 0. AC4 `pyforge-scribe-test` exit 0. AC6 exit 0. Status `in-review` until the independent code review (Step 4).
  - AC5 `pyforge-scribe-live-test` exit 1 on one cause outside this Story: `test_spec_not_behind_memlog` finds the scribe, marshal and steward Specs behind their memlogs, from the Step 2 planning review's event and decision entries of 2026-11-29 and the operator's D27 render ruling of 2026-11-30. Those renders are the effort's last step (D27, asked of the operator before the push).
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.

## Criteria from v6 epics.md (Story 42.1)

As an agent on any harness,
I want the rules that would have stopped the last burn-down's failures in the team memory I read,
So that they survive outside one operator's personal memory.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-1 (realized, no text change); SCRIBE-CAP-36 (the hubs, realized); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.claude/memory/feedback/`, `.claude/memory/project/`, `.claude/memory/hubs/`, `archive/.claude/memory/feedback/merge-only-after-the-operator-says-merge-it.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-42-1-the-burn-down-rules-and-the-operator-s-rulings-reach-team-memory.md`
**Given** the rules that map to PR #2460's failures live only in the operator's personal Claude memory, and the team record `merge-only-after-the-operator-says-merge-it` contradicts the standing ruling D2
**When** `scribe capture --promote` promotes `your_own_prior_claim_is_not_evidence`, `verify_the_detector_not_just_the_artifact`, `parallel_adversarial_review_validated`, `reviewer_in_a_shared_worktree_commit_first`, `pre_push_hook_stashes_dirty_tree`, `exit_zero_is_not_a_verdict`, `a_green_build_does_not_license_a_recipe_fix`, `negative_claims_need_the_systems_own_listing` and the D2 cluster (`merge_own_prs_when_green`, `open_landing_prs_proactively`, `check_open_prs_every_event`), each with a `--description` and a hub, and `scribe capture --type project --hub project` records D1, D2 and every later ruling of 2026-11-29 (D29 among them), and D15, the Cursor attribution switch (`attributeCommitsToAgent` and `attributePRsToAgent` false in `~/.cursor/cli-config.json`), is held as an open operator act: its project record and a steward deferred-work row with `operator act open`, which the Cursor pilot (D22) waits on
**Then** `scribe recall "merge own PRs" --mode memory`, on a store compiled from this checkout, cites a `.claude/memory/` record that names D2, and each promoted rule has one hub line
**And** `merge-only-after-the-operator-says-merge-it` leaves the index by the pruning rule (moved to `archive/.claude/memory/feedback/`, its hub line removed), reworded in its successor as "quote the standing ruling when the permission check asks"; scribe's team-memory meta-tests pass
**Status:** done
