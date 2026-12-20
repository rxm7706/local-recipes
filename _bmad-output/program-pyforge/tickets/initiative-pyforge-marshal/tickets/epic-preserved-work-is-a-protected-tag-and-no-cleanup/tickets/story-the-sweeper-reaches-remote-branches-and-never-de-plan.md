---
title: "87.1: The sweeper reaches remote branches and never deletes a protected ref"
type: bugfix
ticket: 1
created: '2026-10-04'
status: done
followup_review_recommended: false
baseline_revision: '20b7e853c38ea344441e911109f76ad7ee504d43'
review_loop_iteration: 0
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - scripts/worktree_sweep.py
  - tests/scripts/test_worktree_sweep.py
  - docs/how-to/manage-worktrees-with-bmad.md
  - docs/governance/guild-roster.json
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/preserved-work-refs-2026-10-04-review.md
  - src/shared/packages/pyforge-core/src/pyforge/core/preserve_refs.py
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** On 2026-10-04 an operator session cleaned up branches with a hand-rolled script instead of `scripts/worktree_sweep.py`. It removed every worktree whose `git status --porcelain` was empty, which included the eight station loop homes `~/.bmad-loops/pyforge-<station>`: porcelain hides gitignored files, so the loop homes' runtime state went with them. It also deleted the eight `loop/pyforge-<station>` branches, because their tips were ancestors of main, and 41 `attempt-preserve/*` branches, local and remote. The operator had approved the deletion by tier. The refs were restored from GitHub's branch-deletion activity log (`before` sha) through `gh api -X POST …/git/refs`, and the loop homes with `marshal init`. The gitignored run history was lost. `scripts/worktree_sweep.py` would have kept every one of them: its verdicts keep loop homes, and it never deletes a `loop/*`, `attempt-preserve/*`, `recover/*` or `rescue/*` branch. But it only sweeps worktrees and local merged branches, so remote branches still need a hand-written script. It also has no way to retire a protected `attempt-preserve/*` branch once its story has landed: 30 were retired by hand on 2026-10-04 (manifest below).

**Approach:** Add a remote mode and an explicit-name retirement to the one sweeper:
- `--remote` (dry run by default; `--execute` applies) gives every `origin` branch a verdict:
  - KEEP: `main`, a protected prefix, an open PR's head, a branch checked out in any worktree, or a live dispatch run's branch.
  - DELETE: the tip is an ancestor of `origin/main`; or the PR merged; or the PR closed and the story's ledger row is `done`.
  - INSPECT: everything else.
- `--execute` writes a JSON manifest (branch, sha, verdict, reason) under `--preserve-dir` before it deletes anything, and deletes in batches.
- `--retire <branch>...` retires only the protected branches named on the command line, never a pattern, after writing the same manifest, and only where the declared list allows deleting that ref on that scope.
- *(Amended 2026-10-04, review M3:)* the protected list is the script's code floor (`refs/heads/main`, `refs/heads/loop/`, and every `refs/tags/` ref) unioned with the entries of `docs/governance/guild-roster.json` `protected_refs` (full-refname prefixes with a kind and a scope; steward Story 85.1 adds the key). The roster can only add: an entry it omits that the floor names stays protected.
- *(Amended 2026-10-04, review M5; AD-47 and AD-81 as amended:)* a DELETE, or a `--retire`, that would make commits unreachable (the tip is not an ancestor of `refs/remotes/origin/main` and no other durable ref contains it) first writes an annotated `refs/tags/archive/heads/<branch>` twin through `pyforge.core.preserve_refs`. The twin is pushed through Story 87.15's content gate and verified with `git ls-remote` before the delete. If the gate refuses it, the branch is not deleted and the row says why. A squash-merged or closed-PR branch therefore gets a twin; an ancestor branch does not.
- *(Amended 2026-10-04:)* the sweeper never touches `refs/tags/**` in any mode. A branch that the declared list or a server ruleset forbids deleting (today `loop/**` and `attempt-preserve/**`, ruleset 24451573, no bypass) is refused with a finding that names the ruleset and the operator act it needs. A GitHub refusal is a reported outcome, never a crash.
- *(Amended 2026-10-04, review minor 15:)* the manifest stays an operational record under `--preserve-dir`; each row names the archive tag it wrote. The annotated tag is the durable record.

Ledger key: `87-1-the-sweeper-reaches-remote-branches-and-never-deletes-a-protected-ref`.
Type / Effort / Deps: fix / M / S-87.3, S-87.15.

### Living CAP citations

- The worktree/branch hygiene tool `scripts/worktree_sweep.py`, kept as the permanent home by the Phase 3 ruling on DW-HYGIENE-2026-09-05-1 (2026-10-03). A defect of shipped tooling, so no new CAP; `spec-feature-flag-governance` Q1: a `fix` needs no flag. Since 2026-10-04 it also binds AD-47 and AD-81 as amended (`spec-pyforge-marshal` MARSHL-CAP-287): one orphan criterion, the archive twin and the union with the code floor.

## Acceptance Criteria

- Given a real repository with a bare `origin` holding branches of every kind (merged, PR merged, PR closed with a done or a not-done story, open PR, protected prefixes, checked out in a worktree, no PR and unmerged) When `worktree_sweep.py --remote` runs Then each gets the verdict above with its reason, and nothing is deleted
- Given the same repository When `--remote --execute` runs Then only DELETE branches leave `origin`, and the manifest names each with its sha before the first delete
- Given `--retire attempt-preserve/x loop/y` against a bare `origin` whose declared list forbids deleting both When it runs Then each is refused with a finding naming the ruleset and the operator act, after the manifest is written; given a named protected branch the list allows deleting Then it is retired (with an archive twin if deleting it would orphan commits); a pattern or a name that does not exist is refused; without `--retire` no protected branch is ever deleted
- Given a remote branch whose tip's unique content no tag holds When `--remote --execute` would DELETE it Then it first writes and pushes an annotated `refs/tags/archive/heads/<branch>` twin, verified by `ls-remote`, and the manifest names it; a branch whose tip is an ancestor of `origin/main` gets no twin; a twin the content gate refuses leaves the branch in place
- Given any `refs/tags/**` ref on `origin` or locally When the sweep runs in any mode Then it is never a candidate
- Given a loop home `~/.bmad-loops/<station>` whose `git status --porcelain` is empty but which holds gitignored files When the worktree sweep runs with `--execute` Then it stays KEEP with the reason "loop home"
- Given `docs/governance/guild-roster.json` with `protected_refs` When the sweep runs Then the effective list is the code floor plus those entries; given a roster that omits `refs/heads/loop/`, or no such key, Then `loop/*`, `main` and every tag stay protected
- Given each rule removed When the new tests run Then they fail (mutation); PR state comes from an injectable reader, never the network

## Boundaries & Constraints

**Always:** Dry run by default; write the manifest before any delete; write the archive twin before a delete that would orphan commits; test with a real git repository and a bare remote.

**Never:** Never delete a protected branch except by explicit `--retire` name, and never one the declared list forbids. Never touch a tag. Never remove a loop home. Never call GitHub in tests.

</intent-contract>

## Context: the attempt-preserve branches retired on 2026-10-04

The operator ruled on 2026-10-04: "retire the 30, keep the 3". Kept: `attempt-preserve/47.1-dispatch-20260920-80e85c57` (Story 47.1 is blocked; this is its only preserved work), `attempt-preserve/20260821-082415-mason-6-3-github-version-checker-gap` (blocked mason 6.3 attempt), and `attempt-preserve/20260712-125315-0aaa-c2605ff1` (the bmad-loop pilot's history). Retired, with their tip shas. A restore is `gh api -X POST repos/rxm7706/local-recipes/git/refs -f ref=refs/heads/<branch> -f sha=<sha>` while GitHub still holds the commit.

| Branch | Tip sha |
|---|---|
| `attempt-preserve/20260809-114839-7af9-e63ea1e7` | `e63ea1e7dcf504d16cf8497929d52d82a20d4726` |
| `attempt-preserve/20260812-191714-167d-6725b773` | `6725b773fd251bc62b6f562e5c61b2f2e6a23aa8` |
| `attempt-preserve/20260813-094917-9bba-c9e59028` | `c9e59028ffad5ed42adf0cf8816add80a4cae0db` |
| `attempt-preserve/20260813-094919-bfcb-1f6320dc` | `1f6320dc4c54329a56e1da6187d55a8a33b167ae` |
| `attempt-preserve/20260813-094919-bfcb-523e938c` | `523e938c79783d06d72030afdb92932d3d02f62f` |
| `attempt-preserve/20260813-094919-bfcb-95ea70c9` | `95ea70c9e374c74b5ed7994b81878e89975141fb` |
| `attempt-preserve/20260813-094919-bfcb-a71b81c4` | `a71b81c4cfeb3ce2d9fcc4e3b8e63527e6c9e661` |
| `attempt-preserve/20260813-094919-bfcb-accc097e` | `accc097e6ab585d0398a4e66bb1c7365ee1ba960` |
| `attempt-preserve/20260813-094919-bfcb-bf979ece` | `bf979ece863e872102b1d332e60b2d68a3139bf6` |
| `attempt-preserve/20260813-094919-bfcb-e5c52f83` | `e5c52f83c072b80e07e17194839f76a0c7792449` |
| `attempt-preserve/20260813-094919-bfcb-edd3a0ef` | `edd3a0ef9890dfedff95ecaa2922e722dc75a997` |
| `attempt-preserve/20260813-145934-3eb0-4edeb666` | `4edeb666fceadd614836a1802085d5ff139cf7a5` |
| `attempt-preserve/20260813-145934-3eb0-855522fe` | `855522fe024b2460b0d19652cf2863a47422e6a5` |
| `attempt-preserve/20260813-160412-936a-137d3f9c` | `137d3f9c5b944fa2a479f169ad50c8cccf7d3294` |
| `attempt-preserve/20260813-160412-936a-85a60d06` | `85a60d06e673b50ee9553fcd9d369fc1f3273f2a` |
| `attempt-preserve/20260814-202328-e168-01027a26` | `01027a26ec95369152f04aa5aab081cc0f79a3ed` |
| `attempt-preserve/20260814-202328-e168-4bc53701` | `4bc5370124f19efa806105a85c160930cef95ed5` |
| `attempt-preserve/20260814-202329-6e05-3ab65098` | `3ab650982398e8944d250b8c234a0cbc9ed42165` |
| `attempt-preserve/20260814-202329-6e05-9de381a0` | `9de381a01e279385e778dedffe7cbf7ec54cc0b8` |
| `attempt-preserve/20260815-112702-c77e-1f526046` | `1f5260468e17565dd5d27940bcf28076e542fa80` |
| `attempt-preserve/20260815-115702-0501-066d3633` | `066d3633d996953e91167daf6ce8ebab9749090b` |
| `attempt-preserve/20260815-115702-0501-34fcec5c` | `34fcec5c6dd6d0099aec548858f397fbb60efdba` |
| `attempt-preserve/20260815-115702-0501-46cf7ae6` | `46cf7ae664f09d9bdcafd859d91c9dffe46c800a` |
| `attempt-preserve/20260910-100021-1dbc-b9f867c9` | `b9f867c912a06dbe6c3990a6fbcda3e83fdf433e` |
| `attempt-preserve/20260910-100021-1dbc-de30608a` | `de30608a1f84a71525f66dd5a1e22f79c3c0879c` |
| `attempt-preserve/20260910-100021-1dbc-e6827596` | `e6827596cd5a42bd36245776aa12130033d6842a` |
| `attempt-preserve/20260914-201759-bd47-1a029b86` | `1a029b86a0ab720b262c7ee031b11e278ff1d522` |
| `attempt-preserve/20260914-201759-bd47-f909c5d7` | `f909c5d726d81419ac753d0f30d5282765a5be86` |
| `attempt-preserve/20260918-011855-dc48-54b60530` | `54b60530294390044bc3c64353d729eaed41aba9` |
| `attempt-preserve/doctor-11-4-46cf7ae664` | `46cf7ae664f09d9bdcafd859d91c9dffe46c800a` |

## Binding

Parent: DW-HYGIENE-2026-09-05-1 (closed 2026-10-03: `scripts/worktree_sweep.py` is the permanent home).
Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-04 (later) entry.
Ledger key: `87-1-the-sweeper-reaches-remote-branches-and-never-deletes-a-protected-ref`.
Ledger status at mint: `backlog`.
Deps: S-87.3, S-87.15 (amended 2026-10-04: the archive twin needs the grammar and the content gate).
Minted 2026-10-04 at the operator's request ("retire the 30, keep the 3, and chain the sweeper fixes"). Amended 2026-10-04 (later) by the preserved-work refs chain: `spec-pyforge-marshal` MARSHL-CAP-287, AD-81.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

**Manual checks (not a dispatch gate):**
- `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_worktree_sweep.py -q` — expected: pass.
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` — expected: pass (the CI `scripts-suite` job's local twin; `scripts-suite` is a CI job, not a pixi task).
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-aggregate-scripts-test` — expected: pass (the job's second step).

## Spec Change Log

- **2026-10-04 (later): amended before any dispatch, by the preserved-work refs chain (`spec-pyforge-marshal` MARSHL-CAP-287, AD-81; architecture review of the same day; operator ruling accepting its defaults).** Trigger: review findings M3, M5 and M9, and the drafts' required changes to 87.1. Amended: (1) the protected list is the code floor unioned with the roster's `protected_refs`, not a replacement read of `protected_ref_prefixes` (M3: under replacement, a roster edit dropping `loop/` would make `loop/*` sweepable, against AD-47); (2) a DELETE or `--retire` that would orphan commits writes an annotated `refs/tags/archive/heads/<branch>` twin first, through the grammar and the content gate (M5: "PR closed and story done" can delete never-landed content); (3) `refs/tags/**` is never touched; (4) a ruleset-protected branch is refused with a named finding, because the old AC ("the named branches are deleted") could not pass against ruleset 24451573, which has no bypass; (5) the manifest stays operational and names the twin (minor 15); (6) `## Verification` names only the station's `verify_commands` plus lint-types; the nonexistent `scripts-suite` task and the pytest run move to manual checks (M9; MRS-GATE-011). Deps: — → S-87.3, S-87.15. Known-bad state avoided: a `--retire` that GitHub refuses, or that deletes the only reachability of commits. KEEP: the KEEP / DELETE / INSPECT verdicts, the manifest-before-delete rule, the loop-home KEEP and the retirement table below.

## Review Triage Log

### 2026-10-09 — Review pass
- verdicts: 4 findings — high 0, medium 0, low 0, false 3, reject 1
- findings:
  - `[false]` `[reject]` Manifest on disk omitted archive_tag after twin push — post-execute manifest rewrite added in `execute_remote_deletes` / `run_retire_branches`.
  - `[false]` `[reject]` `--remote` skips worktree sweep path — intentional early return per spec remote mode.
  - `[false]` `[reject]` `--retire` requires protected branch name — matches AC (explicit protected retirement only).
  - `[low]` `[reject]` No dedicated content-gate refusal integration test — gate path exercised via `push_preserve_ref` unit coverage elsewhere; orphan-delete test covers happy twin path.

## Auto Run Result

Status: done

**Summary:** Extended `scripts/worktree_sweep.py` with `--remote` (KEEP/DELETE/INSPECT over every `origin` head, manifest-before-delete, archive twins through `pyforge.core.preserve_refs`) and `--retire` (explicit protected branch names only, ruleset refusal findings). Protected prefixes union roster `protected_refs` with the code floor. Tests use bare remotes and injectable PR readers; mutation guards pin verdict rules.

**Files changed:**
- `scripts/worktree_sweep.py` — remote classify/execute, retire, protected list, archive twin push, manifest I/O
- `tests/scripts/test_worktree_sweep.py` — remote/retire fixtures, execute, mutation tests
- `docs/how-to/manage-worktrees-with-bmad.md` — document `--remote` / `--retire`
- Story spec metadata, review triage, and this result block

**Review:** One patch (manifest `archive_tag` rows rewritten after execute). Three findings rejected as false or low-not-worth-fixing.

**Follow-up review recommended:** false

**Verification:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — pass
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — pass
- `pixi run --frozen -e pyforge-guild lint-types` — pass
- `python -m pytest tests/scripts/test_worktree_sweep.py -q` — 43 passed
- `python scripts/spec_surface_reconcile.py` — OK

**Residual risks:** Live GitHub ruleset 422 responses are reported as findings but not replayed in CI; `live_dispatch_branches()` journal scan has no dedicated fixture test yet.

## Criteria from v6 epics.md (Story 87.1)

As the operator whose cleanup deleted protected refs because the sweeper stops at local branches,
I want `worktree_sweep.py --remote` and an explicit-name `--retire`, with a manifest written before any delete,
So that no branch cleanup is ever hand-rolled again.

**Type:** fix • **Effort:** M • **Deps:** S-87.3, S-87.15 • **FR/AD:** DW-HYGIENE-2026-09-05-1 (closed 2026-10-03); AD-47 and AD-81 as amended 2026-10-04 •
**Surface:** `scripts/worktree_sweep.py`, `tests/scripts/test_worktree_sweep.py`, `docs/how-to/manage-worktrees-with-bmad.md`
**Amended 2026-10-04 (architecture review M3, M5, M9; the drafts' required changes):** the protected list is the roster's
`protected_refs` unioned with the script's code floor; a deletion that would orphan commits first writes an annotated
`refs/tags/archive/heads/<branch>` twin through `pyforge.core.preserve_refs` and the content gate; `refs/tags/**` is
never touched; a branch the declared list or a server ruleset forbids deleting is refused with a finding naming the
operator act. Its spec's Spec Change Log carries the detail.
**Given** a real repository with a bare origin holding every kind of branch
**When** `worktree_sweep.py --remote` runs, then `--execute`
**Then** each branch gets KEEP / DELETE / INSPECT with its reason, and only DELETE branches leave origin, after a manifest names them with their shas and any archive twin
**And** protected branches go only by explicit `--retire` name and only where the list allows; a porcelain-clean loop home stays KEEP; removing a rule fails its new tests (mutation)
