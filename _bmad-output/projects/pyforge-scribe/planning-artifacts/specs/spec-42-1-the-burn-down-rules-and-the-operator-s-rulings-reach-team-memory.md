---
title: '42.1: the burn-down rules and the operator''s rulings reach team memory'
type: 'chore'
created: '2026-11-29'
status: 'ready-for-dev'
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
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/SPEC.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/epics.md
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

- spec-pyforge-scribe CAP-1 (capture and `--promote`) and CAP-36 (the hub index), each realized with no text change; no AD moves.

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
  python3 -c "import sys; t=open('_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md').read(); b=[x for x in t.split('\n### ') if 'attributeCommitsToAgent' in x]; sys.exit(0 if b and 'operator act open' in b[0] else 1)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe CAP-1 (realized, no text change); CAP-36 (the hubs, realized); no AD moves.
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
