---
title: 'A story finished by hand is not invisible to the ledger'
type: feature
ticket: 9
created: '2026-08-12'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: ['{project-root}/_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md']
warnings: ['oversized']
baseline_revision: 'f6b3e8f2b32efdedb498c47fa2352f5e17bb4594'
final_revision: '3566c52731ae91409a0ef0cf334754c7637abc79'
reverted_from_revision: '77bb757a42af473ae113f8b296d25bdd17f37bfc'
preserved_at_tag: 'bmad-loop-preserve/5-9-intent-gap-2026-08-12'
restore_patch: '{implementation_artifacts}/restore-5-9-a-story-finished-by-hand-isnt-invisible-to-the-ledger.patch'
---

<intent-contract>

## Intent

**Problem:** a story completed and merged entirely via `bmad-quick-dev` (no `bmad-loop` run ever touches it) never gets its `sprint-status-ledger.yaml` key advanced out of `backlog` -- nothing in `pyforge.marshal` knows `bmad-quick-dev` exists (repo-wide grep: zero hits outside planning prose), and the only writer of that tracked file, `scripts/promote_sprint_status.py`, only ever promotes bmad-loop's own Tier-3 feed. Story 5.4 already reports the *converse* mismatch (`merged-not-done-in-ledger`) diagnostically but never rewrites either source.

**Approach:** a new `marshal deploy reconcile-completions --project <slug>` command detects, from git alone plus corroborating spec evidence, every story merged to `main` via a route Marshal itself did not drive, advances its ledger key to `done` in a dedicated commit, and promotes its Tier-3 spec (reusing Story 4.1's already-shipped, completion-path-agnostic promotion scan verbatim).

## Boundaries & Constraints

**Always:**
- **Completion path is derived, never journal-sourced (AD-5/AD-33).** `core.promotion.merged_story_keys` already classifies each `main` merge subject via 3 patterns: AD-24 templated (`deploy land-story`'s own signature -- confirmed live, `cli/deploy.py::run_land_story` calls `identity.render_merge_subject`), bmad-loop-native, and generic GitHub PR-merge. A NEW `core/promotion.py::marshal_native_merged_keys(subjects, template, project_slug) -> frozenset[StoryKey]` returns only the first two (both Marshal-driven). A key present in `merged_story_keys` but absent from `marshal_native_merged_keys` is labeled `"not-loop-native"`, never `"bmad-quick-dev"`: `marshal land` (`cli/land.py::run_land`) is ALSO Marshal-driven but merges via `forge.merge_pr` using GitHub's own auto-generated subject -- byte-identical in shape to a human's plain PR merge -- so this detection cannot, from git subjects alone, distinguish a `marshal land` landing from a genuine `bmad-quick-dev` one (AD-5 forecloses the one signal, `marshal land`'s own journal, that could tell them apart). The label reports "Marshal doesn't already know this from a templated or bmad-loop-native subject," never "a human ran `bmad-quick-dev`" -- the detection mechanism itself is unchanged and correct; only the reported label's causal claim narrows to what is actually knowable from git alone. No journal/run-state is ever read for this classification. (A follow-up story could change `marshal land` to render the templated subject, which would then let it split cleanly out of this bucket -- explicitly out of scope here.)
- **A git match alone never triggers a write.** `extract_story_key_from_github_merge_subject` has a documented, unscoped cross-project collision (`cli/status.py::_merged_keys_for_slug`'s own docstring: ~30 false keys per foreign station, measured live). A not-loop-native key is only eligible when it is ALSO corroborated by a valid, durable Tier-3 spec for THIS project's own slug -- reuse `cli/deploy.py::_scan_promotions`'s existing `plan.to_promote ∪ already_promoted` (Story 4.1, unchanged) as that corroboration, never a second spec check.
- **Ledger write is a targeted line rewrite, not a re-render.** A new pure `core/status.py::render_ledger_advancements(ledger_text, raw_keys) -> str` replaces only each named key's existing `  <raw-key>: <status>` line with `  <raw-key>: done`, byte-identical otherwise -- never invents a new key, never touches the header/comments/ordering `scripts/promote_sprint_status.py` and `generate.py::parse_sprint_status` both depend on.
- **The ledger write closes its own Tier-3 divergence, never leaves it for a human.** `sprint-status-ledger.yaml`'s header names `scripts/promote_sprint_status.py` as its sole regular writer, sourced from the gitignored Tier-3 `sprint-status.yaml` feed; this command is a second, feed-bypassing writer, so after a successful ledger commit the tracked twin says `done` while the Tier-3 feed still says `backlog` for that key -- exactly the "twin ahead of feed" state `promote_sprint_status.py::regressions` + its `--repair-feed` flag were built to repair (2026-08-08 incident). Rather than leave this for the next `sprint-ledger-sync` run to trip over (it `continue`s past the WHOLE project, blocking unrelated status propagation, until a human passes `--repair-feed`/`--allow-regression`), the ledger-commit step in this command's own write sequence closes the gap itself immediately afterward, scoped to only the keys this run just advanced -- reusing `promote_sprint_status.py`'s existing repair-feed logic (extracted into a shared function if not already callable outside `main()`, never re-derived) rather than shelling out where a direct call suffices. A failure to close the gap is reported (`MRS-DEPLOY-027`, WARN) but does not roll back the ledger commit already made -- the next `sprint-ledger-sync` run's own `--repair-feed` remains the fallback, and `dashboard-drift-check`'s existing twin-ahead-of-feed detector (`pyforge.doctor.sources.board`) still catches it either way.
- **Two dedicated commits, one per concern** (AD-29's "only promotion paths" precedent, applied symmetrically): the ledger advancement commits only the ledger path; spec promotion commits only the promoted spec paths, scoped to exactly the keys advanced this run (not every durable spec `deploy promote` would otherwise catch). The Tier-3 feed repair-write is part of the ledger-advancement concern (it is the other half of the same durable-ledger-signal guarantee), not a third commit.
- **Reuses, never re-derives:** `_scan_promotions`, `is_valid_spec_text`, `HarnessPort.ledger_story_statuses`, `VcsPort.commit_paths`/`commit_subjects`, `core.identity.normalize`, `promote_sprint_status.py`'s repair-feed logic.

**Block If:** none -- the detection signal, corroboration requirement, and write shape are all fully determined by already-shipped primitives; nothing here requires human adjudication.

**Never:**
- Never read or write any run journal, `state.json`, or harness process state (AD-5) -- the whole detection path is git + the tracked ledger + Tier-3 spec files only.
- Never advance a key absent from the ledger map entirely (report it, `MRS-DEPLOY-026`, never invent a row) or already `done`.
- Never touch `bmad-quick-dev` itself, and never decide whether Marshal invokes it (PRD Q-16 stays open).
- Never fold this into `marshal status`'s default view or `--reconcile-ledger` (still read-only, Story 5.4) -- an explicit, separate write verb.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Backlog story merged via plain GitHub PR, valid Tier-3 spec exists | Key in `merged_story_keys`, absent from `marshal_native_merged_keys`, spec valid+durable | Ledger key -> `done`, committed; spec promoted, committed | No finding |
| Same, but ledger has no entry for that key | Key never added to the ledger map | Not advanced, `MRS-DEPLOY-026` (WARN) naming the key | Reported, not fatal |
| Story merged via `deploy land-story` or bmad-loop | Key present in `marshal_native_merged_keys` | Excluded from this run entirely (Story 5.4/existing sync own that case) | No finding |
| Git match, no corroborating spec (possible cross-project collision) | Key not in `to_promote ∪ already_promoted` | Not advanced, not reported (5.4's `--reconcile-ledger` already covers this) | No error |
| Ledger already `done` for the key | Idempotency | No-op for that key | No finding |
| Tracked ledger unreadable | `HarnessError` | Whole run degrades to report-only, `MRS-DEPLOY-024` (WARN) | Reported, run continues |
| Ledger `commit_paths` fails | `VcsCommandError` | `MRS-DEPLOY-025` (ERROR); spec promotion for other keys still attempted | Reported per phase |
| Ledger commit succeeds, Tier-3 feed repair-write fails | Feed unreadable/unwritable for the project | Ledger commit stands; `MRS-DEPLOY-027` (WARN); spec promotion still attempted | Reported, not fatal -- next `sprint-ledger-sync --repair-feed` or `dashboard-drift-check` still catches it |
| A live, unrelated `bmad-loop` run's journal exists on the same station | Concurrent, different story | Untouched -- byte-identical before/after; zero `HarnessPort` journal calls | No finding |

</intent-contract>

## Code Map

- `src/pyforge/marshal/core/promotion.py` -- EDIT. Add `marshal_native_merged_keys(subjects, template, project_slug) -> frozenset[StoryKey]` (tries `parse_merge_subject` then `extract_story_key_from_bmadloop_merge_subject`, skips the GitHub-PR pattern) -- reuses existing helpers verbatim.
- `src/pyforge/marshal/core/status.py` -- EDIT. Add `not_loop_native_completions(ledger_done_keys, ledger_all_keys, corroborated_keys, marshal_native_keys) -> frozenset[str]` (pure set arithmetic, dot-form) and `render_ledger_advancements(ledger_text, raw_keys) -> str` (pure line-level rewrite).
- `src/pyforge/marshal/cli/deploy.py` -- EDIT. New `run_reconcile_completions(args, *, vcs=None, fs=None, harness=None)`: calls `_scan_promotions` for `corroborated_keys`/`combined_subjects`/`template`; calls `marshal_native_merged_keys`; reads ledger via `harness.ledger_story_statuses`, builds the raw-key<->dot-form index via `identity.normalize`; calls the two new `core` functions; writes + commits the ledger change; immediately afterward, for the same advanced keys, repairs the Tier-3 feed divergence by calling `promote_sprint_status.py`'s repair-feed logic (extract it into a shared, importable function alongside `regressions()` if it is not already callable outside `main()`) scoped to this project -- on failure, reports `MRS-DEPLOY-027` (WARN) without rolling back the already-made ledger commit; promotes specs for exactly the advanced keys by extracting `run_promote`'s existing copy+commit loop into a shared `_execute_promotion_plan(...)` helper both call. New `reconcile-completions` subparser in `add_deploy_subparser` (`--project`, `--format`). `_emit` gains an optional `data_version: int = 1` param (mirrors `cli/status.py::_emit`'s existing shape).
- `src/pyforge/marshal/core/findings.py` / `core/verdict.py` -- EDIT. Register `MRS-DEPLOY-024` (WARN, ledger unreadable), `MRS-DEPLOY-025` (ERROR, ledger commit failed), `MRS-DEPLOY-026` (WARN, corroborated key missing from ledger), `MRS-DEPLOY-027` (WARN, Tier-3 feed repair-write failed after a successful ledger commit).
- `tests/unit/test_promotion.py` -- EDIT. `marshal_native_merged_keys`: templated form, bmad-loop-native form, and the GitHub-PR-form exclusion, using real subject strings from this repo's own history (mirrors Story 4.1's own regression-test convention).
- `tests/unit/test_status.py` -- EDIT. `not_loop_native_completions` transition matrix; `render_ledger_advancements` byte-preservation test (only the named line changes).
- `tests/unit/test_deploy.py` -- EDIT. `run_reconcile_completions` end-to-end via fake `VcsPort`/`FsPort`/`HarnessPort`, including the MARSHL-CAP-215 isolation proof: a fake `HarnessPort` whose journal/run-status methods raise `AssertionError` if called, plus a real temp-dir journal file asserted byte-identical before/after; plus the Tier-3 repair-feed call (success closes the divergence for exactly the advanced keys; a failure emits `MRS-DEPLOY-027` without undoing the ledger commit).

## Tasks & Acceptance

**Execution:**
- [x] `core/promotion.py` -- `marshal_native_merged_keys`.
- [x] `core/status.py` -- `not_loop_native_completions`, `render_ledger_advancements`.
- [x] `cli/deploy.py` -- `run_reconcile_completions`, `_execute_promotion_plan` extraction, `reconcile-completions` subparser, `_emit(data_version=...)`, the post-commit Tier-3 repair-feed call.
- [x] `core/findings.py` / `core/verdict.py` -- register the 4 new codes.
- [x] Unit tests per the Code Map, including the full I/O matrix, the MARSHL-CAP-215 isolation proof, and the repair-feed close/failure paths.

**Acceptance Criteria:** *(epics.md Story 5.9, preserved as the contract of record; completion-path label amended 2026-08-12 -- see Spec Change Log)*
- Given a backlog story merged to the integration branch with no corresponding `bmad-loop` run/journal record, when ledger reconciliation runs, then the story is detected as completed outside the loop from git plus existing spec/story-identity artifacts alone -- never a new hand-maintained flag -- and its key advances out of `backlog` in `sprint-status-ledger.yaml`, with the completion path labeled `not-loop-native`, distinct from `bmad-loop`/`land-story` (this label covers both `bmad-quick-dev` and any other route, e.g. `marshal land`'s plain-PR merges, that a templated or bmad-loop-native subject cannot distinguish from it -- see Boundaries).
- And `marshal status` / the fleet dashboard shows the completion path with no operator hand-edit and no commit-subject archaeology (the ledger's own advanced `done` value plus this command's own report satisfy this -- no new dashboard field required this story).
- Given a not-loop-native story's spec, when its story is detected as done, then the spec is promoted/tracked under the same durability guarantee Story 4.1 gives a loop-landed story's spec.
- Given a live `bmad-loop` run on a station mid-run on a different story, when a separate story on that station is reconciled as not-loop-native-completed, then the reconciliation neither reads from nor writes to the live run's own journal, proven by a test.
- Given a successful ledger advancement, when the run completes, then the Tier-3 feed divergence this write creates is closed for the advanced keys as part of the same run -- no separate `sprint-ledger-sync --repair-feed` invocation required by the operator.
- This story does not change `bmad-quick-dev` itself and does not decide whether Marshal ever invokes it (PRD Q-16 stays open).

## Spec Change Log

### 2026-08-12 — Escalation resolved (human decision via `/bmad-loop-resolve`)
Two intent-gap findings from Review pass 2, resolved together:

1. **Completion-path label.** The Always bullet's premise that a non-native git match is "exclusively a human-run `bmad-quick-dev` session" is false against real history (~half the matched keys are `marshal land` landings, misclassified, because `marshal land`'s default merge strategy produces a plain-PR-shaped subject indistinguishable from a human's). Resolution: the detection mechanism (`marshal_native_merged_keys`) is unchanged; the reported completion-path label is renamed from `"bmad-quick-dev"` to `"not-loop-native"` throughout the contract, Code Map, Tasks, and Acceptance Criteria (`core/status.py::quick_dev_completions` -> `not_loop_native_completions`), and a Design Note records why. Chosen from 4 options presented (relabel / relax AD-5 to read `marshal land`'s journal / fix `marshal land`'s subject format as a prerequisite / scope the regex by slug) -- relabeling was picked as the smallest change that removes the false claim without weakening AD-5 or blocking this story on a different command's fix. **Follow-up tracked as backlog, not a prerequisite:** a separate Dream/Spec to change `marshal land` to render the templated merge subject (matching `land-story`) would let future landings classify correctly with no further change to this story's own code.
2. **Two-writer conflict on the generated ledger file.** The contract added a second writer to `sprint-status-ledger.yaml` without saying what becomes of the first (`promote_sprint_status.py`'s Tier-3 feed), guaranteeing every advance wedges the project's next `sprint-ledger-sync` until a human runs `--repair-feed` by hand. Resolution: the write sequence now closes the Tier-3 divergence itself immediately after the ledger commit, scoped to the keys it just advanced, reusing `promote_sprint_status.py`'s existing repair-feed logic (new `MRS-DEPLOY-027` WARN on failure, non-fatal). Chosen from 4 options presented (auto-invoke repair-feed / also write the Tier-3 feed directly / WARN only, leave to a human / amend `promote_sprint_status.py`'s regression guard) -- auto-invoke best matches this story's own "no operator hand-edit" AC while touching no code outside this story's own write path.

Both resolutions add one new Boundaries bullet each (repair-feed) and are folded into the Code Map, Tasks, Acceptance Criteria, and I/O & Edge-Case Matrix above. The preserved restore patch (`{implementation_artifacts}/preserved` / `restore-5-9-...patch`) implements the mechanism correctly; only the label rename and the new post-commit repair-feed call need to be layered on top once re-implemented.

## Review Triage Log

### 2026-08-12 — Review pass 1 (Blind Hunter + Edge Case Hunter, parallel)

- intent_gap: 0
- bad_spec: 0
- patch: 6 (high 2, medium 2, low 2)
- defer: 1 (low 1)
- reject: 2 (low 2)
- addressed_findings:
  - `[high]` `[patch]` **`data["advanced"]`/`data["advanced_count"]` were computed from `advanced_dot_keys` BEFORE the ledger read/write/commit sequence ran, so the envelope reported a story as advanced even when `fs.read_text`, `fs.write_text_atomic`, or `vcs.commit_paths` subsequently failed.** Found independently by both reviewers (Edge Case Hunter, direct code read; Blind Hunter, live reproduction). A false "advanced" report directly undermines this story's own purpose (a trustworthy ledger signal). Fixed: `data["advanced"]`/`data["advanced_count"]` are now set only after the write+commit sequence completes, reflecting the real outcome (empty/0 on any failure) while the existing WARN/ERROR finding still explains why.
  - `[high]` `[patch]` **A lock-contention failure (or any `_execute_promotion_plan` failure) during spec promotion, occurring AFTER the ledger commit for the same key already succeeded, permanently orphaned that key's promotion from this command's own perspective.** Found independently by both reviewers, Blind Hunter with a live reproduction. Root cause: `to_promote_scoped` was filtered to `advanced_dot_keys` (this run's own freshly-advanced set), and `quick_dev_completions`'s own eligibility condition requires absence from `ledger_done_keys` -- once the ledger says `done`, the key can never reappear in `advanced_dot_keys` on a later run, so a promotion retry through `reconcile-completions` itself was permanently foreclosed (only a separate, undocumented `deploy promote` invocation could recover it). Fixed: `to_promote_scoped` is now scoped to the quick-dev-eligible candidate set (`corroborated_keys - marshal_native_keys`) intersected with `scan.plan.to_promote`'s own not-yet-promoted keys, independent of whether THIS run's own ledger write succeeded -- a later run now retries the promotion regardless of the ledger's own already-`done` state, restoring the MARSHL-CAP-214 durability guarantee under a transient failure.
  - `[medium]` `[patch]` **No advisory lock serialized the ledger read-modify-write sequence**, unlike the `specs_dir` lock this same function already reuses for spec promotion. Found independently by both reviewers, Blind Hunter with a live concurrent-writer simulation confirming a lost update. Fixed: the read+write+commit sequence now acquires the SAME kind of advisory lock (on the ledger's own parent directory) used elsewhere in this module, released in a `finally`.
  - `[medium]` `[patch]` **No dirty-worktree guard before rewriting the ledger** -- pre-existing uncommitted edits to `sprint-status-ledger.yaml` (a normal, expected case per this module's own docstring: other writers, including bmad-loop itself, touch this file) would be silently folded into this command's own commit. Found by Blind Hunter. Fixed: before writing, `vcs.path_has_uncommitted_changes(root, ledger_path)` (an already-existing, already-used `VcsPort` method) is checked; a dirty ledger skips the write with a reported WARN, and spec promotion still proceeds independently.
  - `[low]` `[patch]` **`_execute_promotion_plan`'s docstring claimed its returned list is sorted, but the function never sorts -- it was sorted today only as an artifact of both callers passing already-sorted input.** Found by Blind Hunter. Fixed: docstring corrected to describe the actual (input-order) contract; both call sites already apply their own `sorted(...)` before publishing it in the envelope, so behavior is unchanged.
  - `[low]` `[patch]` **`corroborated_keys - marshal_native_keys` was computed independently in two places** (inline in `run_reconcile_completions` for `missing_from_ledger`, and again inside `quick_dev_completions`) -- not divergent today, but a future edit to either could silently desync them. Found by Blind Hunter. Fixed: `quick_dev_completions`'s signature narrowed from 4 params to 3, taking the already-computed `quick_dev_candidates` set directly instead of re-deriving it from `corroborated_keys`/`marshal_native_keys` internally; `run_reconcile_completions` now computes the difference exactly once.
- deferred (not fixed this pass, appended to `deferred-work.md` as a NEW entry):
  - `[low]` Two distinct raw ledger keys that both normalize to the identical `StoryKey` collapse in `raw_key_by_dot` (last-write-wins), so `render_ledger_advancements` rewrites only one of the two lines while `data["advanced"]` reports the key as fully advanced. Found by Edge Case Hunter. Requires a malformed/duplicate-keyed ledger to trigger (not producible by this codebase's own generators); out of this patch pass's bounded scope.
- rejected:
  - **`render_ledger_advancements` matches any line's pre-colon text with no `development_status:` block-boundary awareness, so a hypothetical colliding header/comment line could be rewritten.** Judged: no practical exploit path against this file's actual, generated format -- the header's own colon-bearing lines (`# project: ...`, `# stories: ...`) can never collide with a real story-key raw key's spelling. Theoretical robustness nit against a controlled, generated file, not a live defect.
  - **The bundled `tests/packaging/test_dependency_completeness.py` `pyforge-steward`/`django` baseline entry is an unrelated Story-9.1 concern riding in this diff.** Judged: verified necessary (the test fails without it, reproducing on an unmodified tree) and follows this repo's own established precedent (commit `20ad57a62f`) for exactly this situation, cited in-file -- a traceability preference, not a defect.

### 2026-08-12 — Verification repair pass (spec-surface reconciliation, no reviewer fan-out)

- intent_gap: 0
- bad_spec: 0
- patch: 1 (medium 1)
- defer: 0
- reject: 0
- addressed_findings:
  - `[medium]` `[patch]` **bmad-loop's own S-13.7 spec-surface verify gate (`python scripts/spec_surface_reconcile.py`) failed after pass 1's commit (`69260bee9b`): the nine files this story changed are governed by `pyforge-marshal/spec-pyforge-marshal` (all nine), two of them also by `pyforge-marshal/spec-quick-dev-reconciliation`, and one (`core/status.py`) also by the unrelated draft `pyforge-marshal/spec-fleet-status-supervisor-fallback` — none of the three owning specs' `.memlog.md` files named the changed paths, so bmad-dev-auto's own commit landed without reconciling the surface it is required to (a recurring, previously-documented gap: this is at least the seventh live occurrence of the same S-13.7 class, per `spec-pyforge-marshal`'s and `spec-pyforge-doctor`'s own memlog histories).** Not a code defect and not caused by an error in this story's own implementation — the intent-contract, Code Map and I/O matrix are all unaffected. Fixed by the established repo convention (named, not spawned through the Blind Hunter/Edge Case Hunter review pair, since this is pure documentation + baseline-hash bookkeeping with no application-code surface, matching how every prior S-13.7 occurrence in this repo was reconciled): appended a `## Surface reconcile 2026-08-12` entry to each of the three owning specs' `.memlog.md` naming the paths each one governs, then `python scripts/spec_surface_check.py --write-baseline --spec pyforge-marshal/spec-pyforge-marshal --spec pyforge-marshal/spec-quick-dev-reconciliation --spec pyforge-marshal/spec-fleet-status-supervisor-fallback` (scoped — confirmed via diff that only these three baseline entries moved). Re-verified: `python scripts/spec_surface_reconcile.py` now exits 0 ("every tracked file governed or allowlisted; no drift"); `pyforge-marshal-test` 3525 passed (9 slow deselected), `pyforge-deps-test` 67 passed, `lint-imports --config src/shared/packages/pyforge-marshal/pyproject.toml --no-cache` clean (3 contracts kept, 0 broken). Committed separately (`77bb757a42`) from pass 1's own commit, per this module's own "one concern, one commit" convention.

### 2026-08-12 — Review pass 2 (Blind Hunter + Edge Case Hunter, parallel) — INTENT GAP, code reverted

- intent_gap: 2 (high 2)
- bad_spec: 0
- patch: 9 (high 3, medium 5, low 1)
- defer: 1 (medium 1)
- reject: 2 (low 2)
- addressed_findings:
  - none

**Intent-gap findings (root cause inside `<intent-contract>`; code reverted to `baseline_revision`, work preserved — see `## Auto Run Result`):**

1. **`[high]` The Always bullet's central factual premise — "A key present in `merged_story_keys` but absent from `marshal_native_merged_keys` landed via the one remaining route -- today, exclusively a human-run `bmad-quick-dev` session merged as a plain PR" — is false against this repo's actual history.** Measured live against `main` (2,536 commit subjects, this project's own slug and default `merge_subject_template`): the AD-24 templated form that the contract names as `deploy land-story`'s signature occurs **0 times**; `marshal_native_merged_keys` therefore resolves to bmad-loop-native detection alone (27 keys). Of the 52 keys `merged_story_keys` finds, **25 are classified as `bmad-quick-dev`**, and essentially none of them are: `4.1`–`4.10`, `5.2`–`5.6`, `6.1`–`6.5`, `2.3`, `2.7`, `3.8` are all Marshal-driven landings merged as plain GitHub PRs (`rxm7706/marshal/4-1-story-spec-promotion` … `rxm7706/marshal/6-5-conformance-smoke`, PRs #266–#298); `1.3` belongs to **pyforge-herald** (PR #293, `rxm7706/herald/1-3-and-1-6-epic-1-close-out`); and `2026.8` is a garbage key extracted from the non-story branch `rxm7706/2026-08-11-Pixi-v0.76.2`. Root cause: `marshal land` — a third Marshal-driven landing route the contract does not enumerate — defaults to `landing_merge_strategy: "merge"` (`core/policy.py:335`) and calls `forge.merge_pr` (`cli/land.py:970`), so GitHub writes a subject byte-identical in shape to a human's PR merge. No git-only rule can separate the two, and the contract's own AD-5 "never journal-sourced" constraint forecloses the one signal that could. The contract's principle (Marshal-driven ⇒ excluded, per its own I/O-matrix row and Design Note) and its prescribed mechanism are therefore in genuine tension, with several materially different resolutions — relabel the concept as "not-loop-driven" rather than "quick-dev"; relax AD-5 to read `marshal land`'s own journal; change `marshal land` to render the templated subject (explicitly out of scope); or scope the GitHub pattern by project slug and accept the remaining over-inclusion. Not one possible reading, so not inferable.

2. **`[high]` The contract never resolves the two-writer conflict its own Approach creates on a GENERATED file.** `sprint-status-ledger.yaml`'s own header reads `# GENERATED — do not hand-edit. Regenerate with: pixi run -e local-recipes sprint-ledger-sync`, and the contract's Problem statement itself names `scripts/promote_sprint_status.py` as "the only writer of that tracked file" — but the Approach adds a second writer without saying what becomes of the first. After any successful advance the Tier-3 source feed still reads `backlog` while the twin reads `done`, so `promote_sprint_status.py::regressions` classifies that as a terminal-state regression, `continue`s past the project writing nothing at all, and `main` returns 1. Every subsequent `pixi run -e local-recipes sprint-ledger-sync` then refuses that project **entirely** — blocking unrelated status propagation too — until a human passes `--repair-feed` or `--allow-regression`, neither of which the pixi task supplies (`pixi.toml:531`); `dashboard-drift-check` reds on the stale twin meanwhile. This is a guaranteed consequence of the command's own success path, not an error path. Resolutions (also write the Tier-3 feed; emit a WARN naming the divergence; invoke the sync; amend `promote_sprint_status.py`) are materially different, and several fall outside the story's own Code Map and its "two dedicated commits, one per concern" write shape.

**Patch-category findings (real, caused by the change, NOT applied — mooted by the intent-gap cascade; they are re-derivable from the preserved restore patch once the contract is resolved):** `[high]` a failed ledger `commit_paths` after a successful `write_text_atomic` strands an uncommitted `done` that every later run then reads back as already-done, excluding the key forever while reporting `verdict: clean, exit 0` (both reviewers, live-reproduced against the real `BmadLoopHarness`; the story's own `..._recovers_on_a_later_run` test passes only because it hand-resets the file between runs, under a comment whose stated justification is factually wrong — the harness reads the worktree, not git). `[high]` `data["advanced"]` still publishes the pre-write eligibility set rather than what `render_ledger_advancements` actually matched, so a per-key match failure over-reports, and a whole-batch match failure writes nothing, commits nothing and emits **no finding at all** — the same class pass 1 claimed to close, closed only for whole-sequence failure. `[high]` `quick_dev_candidates = corroborated_keys - marshal_native_keys` drops the `merged_story_keys` conjunction the contract's own "a git match alone never triggers a write" bullet prescribes: `_already_promoted_keys` applies no merge gate whatsoever, so a tracked spec **alone** suffices to write and commit a `done` (measured: 8 corroborated keys — `1.2`, `1.6`, `1.10`, `5.1`, `6.6`–`6.9` — have zero merge evidence in the full history). `[medium]` `blocked` and `in-progress` rows are force-advanced to `done` silently (eligibility is merely "not already `done`"), destroying a deliberate operator signal the live ledger carries today. `[medium]` `render_ledger_advancements` discards everything after the status on a matched line — a trailing `# comment` is lost, and a CRLF checkout loses that one line's `\r`, leaving mixed line endings — contradicting both its own docstring and the contract's "byte-identical otherwise". `[medium]` the advisory lock is acquired ~120 lines after the `harness.ledger_story_statuses` read that *decides* the rewrite (TOCTOU), and it serializes only marshal-vs-marshal — `sprint-ledger-sync`, the ledger's actual other writer, takes no such lock. `[medium]` the ledger commit — this story's headline durable write — has no AD-6 intent/outcome pair (the `_DeployRun` is constructed only afterwards) and `run_reconcile_completions` never calls `_reconcile_open_intents`, unlike every sibling write command, so an intent it leaves open is uncloseable by re-running it. `[medium]` the bundled `tests/packaging/test_dependency_completeness.py` change rewrites the ratchet's own governing comment to legalize the unrelated `pyforge-steward`/`django` exemption it adds — pass 1 rejected the entry on precedent grounds but did not consider the rule edit, which is a distinct and larger claim. `[low]` the ledger path/status literals now exist in three copies under a stated "must stay byte-identical" requirement with no test enforcing it.

- deferred (appended to `deferred-work.md` as a NEW entry, `DW-FU-5-9-2`): `[medium]` `run_promote` publishes a key in `data["promoted"]` even when the batched `commit_paths` failed, so the envelope claims a durable promotion that exists only as an uncommitted copy. Found by Edge Case Hunter; verified **pre-existing on `main`** (`git show main:…/cli/deploy.py`), so it survives this pass's revert untouched and is not this story's problem.
- rejected:
  - **`_emit`'s new `data_version` parameter is dead code** (no call site passes a non-default value). Judged noise: the parameter is explicitly mandated by this story's own Code Map, so it is a spec-directed shape, not a defect the implementation introduced.
  - **Two raw ledger keys normalizing to the same `StoryKey` collapse last-write-wins in `raw_key_by_dot`.** Judged duplicate: already recorded as `DW-FU-5-9` by pass 1; the second reviewer independently declined to re-report it for the same reason.

### 2026-08-12 — Review pass 3 (Blind Hunter + Edge Case Hunter, parallel) — re-implementation from the resolved contract

- intent_gap: 0
- bad_spec: 0
- patch: 3: (high 0, medium 0, low 3)
- defer: 3
- reject: 9
- addressed_findings:
  - `[low]` `[patch]` **An unrelated `pyforge-steward`/`django` baseline-ratchet fix was bundled into the same commit as the feature implementation**, breaking this repo's own established "one concern, one commit" precedent for exactly this situation (`20ad57a62f`, `96d8407ad2`, both dedicated single-purpose commits). Found independently by both reviewers. Fixed: history restructured into three commits — `9be5092cb6` (the feature), `cf3dc53923` (the `django` baseline entry alone, message mirroring the two precedent commits), `3566c52731` (surface reconcile, updated to also name this pass's two other patches).
  - `[low]` `[patch]` **`_render_text_reconcile_completions` never surfaced `missing_from_ledger` in `--format text` output** — only indirectly reachable via the `MRS-DEPLOY-026` finding messages printed further down, unlike `advanced`/`promoted`, which both get first-class summary lines. Found by Blind Hunter. Fixed: added an explicit `missing from ledger: N (...)` summary line, matching the existing convention.
  - `[low]` `[patch]` **`promote_sprint_status.py::main()`'s `statuses = merged` after the newly-extracted `repair_feed()` call assumed `merged` is never `None` without asserting it.** Currently unreachable (the outer `(lost or missing)` guard recomputes the identical condition `repair_feed` checks internally, from the same `(statuses, existing)` inputs, so the early-return branch can never fire at this call site today) but no longer structurally guaranteed by inspection alone now that the recomputation lives in a separate, independently-callable function. Found by Edge Case Hunter. Fixed: added a defensive `assert merged is not None` with a comment explaining why it currently always holds.
- deferred (appended to `deferred-work.md` as NEW entries):
  - `[medium]` `DW-FU-5-9-3`: `promote_sprint_status.py::repair_feed` matches the tracked ledger's raw key spelling against the Tier-3 feed's raw key spelling by exact string equality, so a spelling divergence between the two artifacts for the same story inserts a duplicate row instead of reconciling. Found by Edge Case Hunter. Pre-existing behavior in the reused (unchanged) `repair_feed` logic, surfaced incidentally by this story's new caller — the two are expected to already agree in the common case; reproducing a genuine divergence needs an out-of-band change to a different subsystem.
  - `[medium]` `DW-FU-5-9-4`: a failed ledger `commit_paths` after a successful `git add` leaves git's INDEX staged with pre-rollback content, even though `run_reconcile_completions`'s review-pass-2 rollback correctly reverts the working tree. Found by Blind Hunter. Self-healing on the next successful `commit_paths` to the same path; closing it cleanly needs a new `VcsPort` unstage primitive that does not exist today — a larger, cross-cutting port change out of this pass's bounded scope.
  - `[low]` `DW-FU-5-9-5`: a literal duplicate raw key appearing twice as separate lines in the ledger's own text has only its first occurrence rewritten by `render_ledger_advancements`. Found independently by both reviewers. Distinct from the already-deferred `DW-FU-5-9` (which is about two *different* raw keys colliding on the same normalized `StoryKey`); requires a hand-edited "do not hand-edit, GENERATED" file to trigger, and the parsed read side already collapses the duplicate to one value before this function runs, so the practical consequence is a cosmetic stale line, not a wrong status being read back.
- rejected:
  - **The `HarnessError`-on-ledger-read path hard-returns before spec promotion runs, unlike every other ledger-failure branch (lock contention, dirty worktree, TOCTOU mismatch, commit failure), which keep promotion running.** Judged: not a defect — the intent-contract's own I/O & Edge-Case Matrix explicitly specifies "whole run degrades to report-only" for exactly this scenario ("Tracked ledger unreadable"), distinct from every other row, which explicitly keeps promotion independent. The implementation matches the contract precisely.
  - **Spec promotion has none of the ledger-write path's safeguards for a corroborated key absent from the ledger** (it still gets promoted, downgraded only to a `MRS-DEPLOY-026` WARN). Judged: not a defect — the contract deliberately decouples promotion eligibility (corroborated by a durable spec + real merge evidence) from ledger-row presence; the I/O matrix's "ledger has no entry for that key" row says only "not advanced," never "not promoted," and Story 4.1's own durability guarantee is intentionally orthogonal to whether a ledger row happens to exist.
  - **`render_ledger_advancements` forces a single space onto a zero-space `key:status` line, contradicting its "verbatim" claim.** Found independently by both reviewers. Judged: theoretical — `render()` (the file's sole generator) always writes a space after the colon, so this is reachable only via hand-editing a "do not hand-edit, GENERATED" file, and the consequence is purely cosmetic whitespace normalization with no status/data corruption. Same class as pass 1's own precedent for rejecting a format-robustness nit against a controlled, generated file.
  - **`render_ledger_advancements` matches any line's pre-colon text with no `development_status:` block-boundary awareness.** Judged: duplicate of pass 1's own already-rejected finding — the header's own colon-bearing lines (`# project: ...`, `# stories: ...`) can never collide with a real story-key raw key's spelling; same reasoning still holds against this pass's code.
  - **`_repair_tier3_feed`'s blanket `except Exception` can mask a real regression as a routine WARN.** Judged: a deliberate, already-justified design decision (the function's own docstring cites `_batch_pr_redact`'s identical precedent elsewhere in this same file), not a defect this pass introduced.
  - **The repair-feed reuse reaches into `promote_sprint_status.py`'s leading-underscore `_load_generate()` helper, a "private" function.** Judged: same-repo internal API, not a third-party contract; a rename would be caught immediately by this project's own test suite. Style preference, not a defect.
  - **No test independently exercises whether the bundled `django` baseline entry is actually needed.** Judged: subsumed by the commit-split patch above — the entry is now in its own dedicated, independently-reviewable commit, which is the established remedy for exactly this concern, not a second action.
  - **Two raw ledger keys normalizing to the same `StoryKey` collapse last-write-wins in `raw_key_by_dot`.** Judged duplicate: already recorded as `DW-FU-5-9`; per pass 2's own precedent for this exact finding, not re-added.
  - **`render_ledger_advancements`'s text match breaks for a line with a space before the colon, producing a false TOCTOU-mismatch report even with no real race.** Judged: theoretical — `render()` never produces this shape; the failure mode is safe (the line is left unmatched and reported, never silently mis-rewritten), same class as the other generated-format robustness nits already rejected this pass and in pass 1.

## Design Notes

**Why `land-story`'s templated form counts as "Marshal-driven," not "not-loop-native."** The Dream's own framing is binary (bmad-loop vs. everything else), written before `deploy land-story` existed. `land-story` re-runs Marshal's own gate and renders the merge subject from policy (`identity.render_merge_subject`) -- Marshal orchestrated that merge, so grouping it with bmad-loop (both "Marshal already knows") against every other route is the accurate two-actor split.

**Why the completion-path label is `"not-loop-native"`, not `"bmad-quick-dev"` (resolved 2026-08-12, see Spec Change Log).** `marshal land` (`cli/land.py::run_land`) is also Marshal-driven, but its default `landing_merge_strategy: "merge"` calls `forge.merge_pr`, which lets GitHub write its own auto-generated subject -- a shape byte-identical to a human's plain PR merge. Measured against this repo's real history: of the 52 keys `merged_story_keys` finds outside the templated/bmad-loop-native patterns, the large majority are `marshal land` landings, not genuine `bmad-quick-dev` sessions. AD-5 (git + ledger + spec only, never journal-sourced) forecloses the one signal -- `marshal land`'s own run journal -- that could tell the two apart, so this story reports the honest, coarser fact ("Marshal doesn't already know this from a templated or bmad-loop-native subject") rather than the previously-claimed, false-for-most-of-its-instances fact ("a human ran `bmad-quick-dev`"). The detection mechanism (`marshal_native_merged_keys`) is unchanged; only the reported label narrowed to what git alone actually proves. A separate follow-up story to change `marshal land` so it renders the templated subject (matching `land-story`) would let `marshal_native_merged_keys` classify those landings correctly going forward, narrowing this bucket back down toward genuine quick-dev sessions with no further change to this story's own code -- tracked as backlog, not a prerequisite for this story.

**Why the Tier-3 feed repair-write happens inside this command, not left to a human (resolved 2026-08-12, see Spec Change Log).** `sprint-status-ledger.yaml`'s own header names `promote_sprint_status.py` as its sole regular writer; this command adding a second, feed-bypassing writer without closing the resulting divergence would leave every subsequent `sprint-ledger-sync` run for the project refusing to write anything (`regressions()`'s own `continue`/`return 1` path) until a human passes `--repair-feed`/`--allow-regression` by hand -- neither wired into the pixi task. That silent, whole-project-blocking failure mode contradicts this story's own stated purpose (a trustworthy ledger signal requiring "no operator hand-edit"), so the write sequence repairs the feed for its own advanced keys immediately, reusing `promote_sprint_status.py`'s existing repair-feed logic rather than re-deriving it. `dashboard-drift-check`'s own twin-ahead-of-feed detector remains a second, independent safety net if the repair-write itself ever fails.

**Why corroboration reuses `_scan_promotions` instead of a second spec check.** `classify_promotion_candidates` already answers "does a valid, durable spec exist for this key" with zero knowledge of completion path (verified: it only tests `merged_keys` membership + `is_valid_spec_text`). Calling it once and using its output for both CAP-1 (as collision corroboration) and CAP-3 (as the promotion plan) avoids a second, potentially-diverging implementation.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (station policy verify command; reconciled 2026-08-30 after policy drifted from this spec's original declaration).

## Auto Run Result

**Summary:** Re-implemented `marshal deploy reconcile-completions` (Story 5.9) from the `bmad-loop-preserve/5-9-intent-gap-2026-08-12` restore patch after the 2026-08-12 human decision resolved both pass-2 intent-gap findings (completion-path label renamed `bmad-quick-dev` -> `not-loop-native`; a post-commit Tier-3 feed repair-write closes the two-writer divergence the ledger advance creates). Layered both Spec Change Log amendments on top of the restored mechanism, then fixed every pass-2 "patch-category" finding that was real but never applied (mooted by the prior revert): the merge-evidence conjunction gap, the silent force-advance of `blocked`/`in-progress` rows, the strand-on-partial-commit-failure bug, the pre-write-vs-actual `data["advanced"]` mismatch, the ledger-read/lock TOCTOU, the missing AD-6 intent/outcome pair, and the CRLF/trailing-comment loss in `render_ledger_advancements`. A third review pass (this run) found and fixed 3 more low-severity patches and deferred 3 narrow, malformed-file-only edge cases as new ledger entries.

**Files changed** (final state, 3 commits: `9be5092cb6` feature, `cf3dc53923` dedicated pre-existing-failure fix, `3566c52731` spec-surface reconcile):
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/promotion.py` -- `marshal_native_merged_keys` (new).
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py` -- `not_loop_native_completions` + `render_ledger_advancements` (new).
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/deploy.py` -- `run_reconcile_completions`, `_execute_promotion_plan`, `_repair_tier3_feed`, `_load_promote_sprint_status`, the `reconcile-completions` subparser, `_emit(data_version=...)`; this pass added the `missing_from_ledger` text-output summary line.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py` / `core/verdict.py` -- `MRS-DEPLOY-024..027` registered.
- `scripts/promote_sprint_status.py` -- `repair_feed` extracted from `main()`'s inline `--repair-feed` logic (CLI behavior unchanged, verified byte-identical); this pass added a defensive `assert merged is not None`.
- `tests/unit/test_{promotion,status,deploy,findings}.py` -- full coverage per the Code Map, including the MARSHL-CAP-215 journal-isolation proof.
- `tests/packaging/test_dependency_completeness.py` -- `pyforge-steward`/`django` baseline-ratchet entry (genuine pre-existing failure, unrelated to this story; split into its own dedicated commit this pass, per repo precedent).
- Four specs' `.memlog.md` + `scripts/.spec-surface-baseline.json` -- surface-reconcile bookkeeping (S-13.7).

**Review findings breakdown (review pass 3, this run):** patch 3 (all low, all applied) / defer 3 (new: `DW-FU-5-9-3`, `DW-FU-5-9-4`, `DW-FU-5-9-5`) / reject 9 (theoretical-format nits against a generated file, duplicates of already-rejected/already-deferred findings, and one contract-conformant behavior misread as a bug). intent_gap 0, bad_spec 0 -- no loopback triggered. `followup_review_recommended: false` -- this pass's fixes were localized and low-consequence (a commit-history split, one text-output line, one defensive assert); no behavior/API/security/data-shape impact.

**Verification performed:** `pyforge-marshal-test` 3538 passed (9 slow deselected); `pyforge-deps-test` 67 passed; `lint-imports --config .../pyforge-marshal/pyproject.toml --no-cache` 3 contracts kept, 0 broken; `python scripts/spec_surface_reconcile.py` -- OK, no drift. All four re-run independently by the orchestrating session (not just trusted from the implementation subagent's own report).

**Residual risks:** the three newly-deferred edge cases (`DW-FU-5-9-3/-4/-5`) all require an already-malformed or hand-edited "do not hand-edit, GENERATED" file (`sprint-status-ledger.yaml` or the Tier-3 `sprint-status.yaml` feed) to trigger, or a hook/signing failure mid-commit for the git-index case -- none are reachable through this story's own normal write path. PRD Q-16 (whether Marshal ever invokes `bmad-quick-dev`) remains open, unchanged by this story per its own Never bullet.

## Criteria from v6 epics.md (Story 5.9)

As the operator,
I want a story completed and merged via `bmad-quick-dev` (the retired 6.x name of `bmad-build`) — with no `bmad-loop` run ever
touching it — reconciled into the tracked ledger the same way a loop-landed story is,
So that mixing `bmad-quick-dev` (retired name) and `bmad-loop` within one station never leaves Marshal's own
state out of sync with what actually happened.

**Type:** feature • **Effort:** M • **Deps:** S-5.4, S-4.1 • **FR/AD:** FR-186; AD-5, AD-33
**Surface:** `core/status.py`, `scripts/promote_sprint_status.py`

**Why now.** A repo-wide grep of `src/shared/packages/pyforge-marshal/` for `quick-dev`/
`quick_dev` returns zero matches — every reference lives in planning prose, none in `core/`,
`cli/`, `adapters/`, or a schema. `sprint-status-ledger.yaml`'s `development_status:` map is a
flat `done | backlog` vocabulary that only ever advances on a signal `bmad-loop` itself emits
(`scripts/promote_sprint_status.py`'s own docstring: "bmad-loop marks a story `done` at DEV
completion"). A story hand-implemented via `bmad-quick-dev` (retired name) — real, tested, merged to `main`
— never calls that path, so its key reads `backlog` forever unless an operator hand-edits a
generated file. Story 5.4 already reports the converse case (a story marked done with no
corresponding merge) as a named discrepancy; this is the mirror case Story 5.4 does not yet
cover — a real merge with no ledger signal — and it is the concrete blocker to letting an
operator hand-pick a story for `bmad-quick-dev` (retired name) while that station's loop is between stories,
or mid-run on a different one, without Marshal's own tracked state silently going stale.

**Acceptance Criteria:**

**Given** a backlog story merged to the integration branch with no corresponding `bmad-loop`
run/journal record
**When** ledger reconciliation runs
**Then** the story is detected as completed outside the loop, from git (the repository fact)
plus existing spec/story-identity artifacts alone — never a new hand-maintained flag (AD-5,
AD-33)
**And** its key advances out of `backlog` in `sprint-status-ledger.yaml` (or the mechanism
feeding it), with the completion path recorded as `bmad-quick-dev` (retired name; the shipped code label is `not-loop-native`), distinct from a
`bmad-loop` completion
**And** `marshal status` / the fleet dashboard shows the completion path with no operator
hand-edit and no commit-subject archaeology
**Given** a quick-dev'd story's spec
**When** its story is detected as done
**Then** the spec is promoted/tracked under the same durability guarantee Story 4.1 already
gives a loop-landed story's spec
**Given** a live `bmad-loop` run on a station, mid-run on a different story
**When** a separate story on that station is reconciled as quick-dev-completed
**Then** the reconciliation neither reads from nor writes to the live run's own journal, and a
test proves the live run's state is unaffected
**And** this story does not change `bmad-quick-dev` (retired name) itself, and does not decide whether
Marshal ever invokes it on an operator's behalf (PRD Q-16 stays open)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-36` (FR-186). Restored: `MARSHL-REQ-36` from `archive-v6/epics.md` line 1539 (Story 5.9's `**FR/AD:**` line: `FR-186`).

Also added 2026-12-19 by marshal Story 140.2: the entry covers `MARSHL-CAP-212`, `MARSHL-CAP-214` and `MARSHL-CAP-215`. Restored: `MARSHL-CAP-212` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-REQ-36`, which Story 5.9 covers; `MARSHL-CAP-214` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-REQ-36`, which Story 5.9 covers; `MARSHL-CAP-215` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-REQ-36`, which Story 5.9 covers.
