---
title: '23.6: One command, idempotent, reported'
type: feature
ticket: 6
created: '2026-09-16'
status: done
baseline_revision: '537da5f6ebee2df7115fc5d75671fc68af18ccb1'
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred:
  - summary: >-
      The idempotency AC is proven over hand-written fakes and one live
      smoke test that only exercised the skipped path, never a real
      seeded deck's unchanged path.
    evidence: |-
      No live Claude Design credentials are available in this or any
      other automated dispatch environment. If the gap is real it would
      be medium: a verification-depth gap, not a code defect. It would
      be settled by running `herald deck sync-all` twice against a deck
      with live Design credentials and real tracked state.
    location: >-
      src/shared/packages/pyforge-herald/src/pyforge/herald/sync_all.py
    severity: medium (unverified)
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Every stage exists as its own verb and an agent runs them from memory.

**Approach:** herald deck sync-all runs enumerate → pull moved etags → refresh → derive → push → prove → publish for every registered deck or one --slug. Per-deck report includes overwrote-local. Two consecutive runs: second is unchanged with zero writes. --dry-run prints without writing.

## Boundaries & Constraints

**Always:**
- Second consecutive run reports every deck unchanged.
- --dry-run writes nothing.

**Never:**
- Do not re-implement kernel verbs; call them.
- Do not treat facts.yaml as pullable.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| second run | no Design etag move | all unchanged; zero writes | n/a |

</intent-contract>

## Binding

Parent Spec capability: `spec-design-sync-loop CAP-8 CAP-3`.
Surface: herald/cli.py deck sync-all --slug --dry-run; pixi deck-sync-all; run report; presentation-deck.md runbook..
Ledger key: `23-6-one-command-idempotent-reported`.
Minted 2026-09-16 from `epics.md` so `marshal factory dispatch` can resolve `spec-23-6-one-command-idempotent-reported.md`.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-herald pyforge-herald-test` — expected: pass (the station's policy `verify_commands` entry; MRS-GATE-010 binds the dispatch gate to this Success signal, and it is read from the primary tree's tracked spec, so it must be declared here before dispatch, not by the session).

**Manual checks:**
- Two consecutive `herald deck sync-all` runs: the second reports every deck `unchanged` with zero writes to git or Design; `--dry-run` prints the same per-deck report without writing; the README/spec runbook points at the command rather than the steps.

## Review Triage Log

### 2026-09-18 — Review pass
- verdicts: 20 findings — high 2, medium 8, low 7, false 2, maybe-false 1
- findings:
  - `[high]` `[patch]` Blind Hunter: `--dry-run` reports `failed` (not `unchanged`/`would-sync`) for any deck that has ever had an export pushed — `_dry_run_preview` calls `deck_status()`, which walks every tracked etag key including `export:*`; `_remote_path_for_artifact` (deck_pipeline.py:1394-1397) raises `HeraldError` on any `export:*` key. Verified by reading `_status_for_slug`'s per-key loop (deck_pipeline.py:1433-1434) and `push_exports` writing `export:<filename>` etags (deck_pipeline.py:2061-2063). Action: `_dry_run_preview` now compares only pull-tracked keys instead of delegating to `deck_status()`.
  - `[high]` `[patch]` Edge Case Hunter: same defect, filed independently (sync_all.py:454-457) — same evidence and same fix as above.
  - `[medium]` `[patch]` Blind Hunter: per-deck `except errors.HeraldError` also swallows `errors.AuthError` (a `HeraldError` subclass per `errors.py:39`), contradicting the module's own docstring ("an `AuthError` reaching Design propagates ... through `dispatch`"). Verified via the class hierarchy (`AuthError(TransportError)`, `TransportError(HeraldError)`). Action: re-raise `AuthError` before the generic `HeraldError` catch in `sync_all()`.
  - `[medium]` `[patch]` Edge Case Hunter: same defect, filed independently (sync_all.py:585-586) — same evidence and same fix as above.
  - `[false]` `[reject]` Blind Hunter: "`overwrote-local` detection is effectively dead for 2 of 3 pull kinds." Verified `pull_standalone_bundle`/`pull_marp_source` write to a date-stamped filename (`deck_pipeline.py:877,977`); `_local_path_for_pull` mirrors the identical formula, so the dirty-check inspects exactly the path the pull is about to overwrite. On a different calendar day nothing at the new dated path was ever locally edited, so correctly reporting no overwrite there is accurate, not a detection gap — there is nothing to have overwritten.
  - `[medium]` `[patch]` Blind Hunter: a failure in `facts_refresher.refresh()`/`deriver.derive()`/`push_exports()` after the pull loop already ran discards that deck's already-true `pulled`/`overwrote_local` facts — the outer per-deck `except` in `sync_all()` (lines 576-586) replaces the whole report with a bare `error=...`, silently dropping an already-real `overwrote-local` warning. Verified by reading `_sync_one_deck`'s control flow (sync_all.py:490-520) and the enclosing `try/except` (sync_all.py:576-586). Action: `_sync_one_deck` now catches the tail-step failure itself and returns the already-gathered pull facts alongside the error.
  - `[medium]` `[patch]` Edge Case Hunter: same defect, filed independently (sync_all.py:505-520,585-586) — same evidence and same fix as above.
  - `[low]` `[patch]` Blind Hunter: a bad `--repo-root`/cwd with no `--slug` silently reports success doing nothing — `_known_slugs` returns `[]` when `presentations/` doesn't exist, so `sync_all()` returns an empty report and the CLI prints nothing, exit 0. Verified by reading `_known_slugs` (deck_pipeline.py:1480-1492) and `_run_deck_sync_all` (cli.py:132-167). Not rejected: the fix (print an explicit "0 decks found" line when the target list is empty) is a direct correction, not a guard/branch addition. Action: `_run_deck_sync_all` now prints a line when `report.decks` is empty.
  - `[low]` `[reject]` Blind Hunter: "no incremental progress output for a potentially long, fully sequential run." True but no named concrete harm beyond "can go silent for a while" — cosmetic, and streaming output would need restructuring `sync_all()`'s return-everything-at-the-end shape, which is more than a direct correction. Rejected.
  - `[false]` `[reject]` Blind Hunter: "no commit step, so the one command still leaves manual git work." The intent-contract's Approach names exactly `enumerate → pull → refresh → derive → push → prove → publish` — no commit step — and every called kernel verb (`pull_prototype` et al.) treats `commit` as strictly opt-in by its own docstring ("commit is opt-in, never implicit"). Not auto-committing is consistent with both the named steps and the called verbs' own convention, not a shortfall.
  - `[low]` `[patch]` Blind Hunter: `--dry-run`'s `would_sync=one.sync in ("changed", "conflict")` conflates a `"conflict"` status (Design unreachable, or the tracked file gone — `deck_pipeline.py:1441-1446`) with a genuine pending change. Verified by reading `_status_for_slug`. Action: `_dry_run_preview` now reports a conflict distinctly rather than as `would-sync`.
  - `[low]` `[patch]` Blind Hunter: `date_str` is computed once via `now()` in `_sync_one_deck` (sync_all.py:488) for the dirty-check path, then `pull_marp_source`/`pull_standalone_bundle` call `now()` again internally (deck_pipeline.py:875,974) for the actual write path; the two can disagree across a UTC-midnight boundary. Verified by reading both call sites. Fix is a direct correction (freeze the resolved datetime once, pass a callable returning the frozen value), so not rejected despite the narrow window. Action: freeze `now()` once per deck sync and thread the frozen value into the `pull_*` calls.
  - `[medium]` `[patch]` Blind Hunter: "first-time discovery of a new artifact kind is out of scope." Verified and found stronger than filed: `seed()` writes `state.DeckState(..., etags={}, ...)` (deck_pipeline.py:292-294) — a freshly-seeded deck's `existing.etags` starts **empty**, so `_sync_one_deck`'s `for artifact_key in sorted(existing.etags)` loop never runs at all, not even for the prototype. Since none of `pulled`/`overwrote_local`/`overrode`/`derived`/`pushed` get set, `DeckSyncReport.unchanged` evaluates `True` and the deck reports plain `unchanged` — indistinguishable from a deck that is genuinely fully synced. Action: a deck with no tracked artifacts at all now reports a distinct state instead of `unchanged`.
  - `[medium]` `[patch]` Edge Case Hunter: same defect, filed independently (sync_all.py:492) — same evidence and same fix as above.
  - `[medium]` `[patch]` Edge Case Hunter: `resolved_site_publisher.publish(repo_root=repo_root)` (sync_all.py:593-594) is not wrapped in any error handling; a failure there propagates out of `sync_all()` entirely, discarding every already-gathered per-deck `DeckSyncReport` — `_run_deck_sync_all` never gets to print a single deck's line even when every individual deck synced correctly. Verified: no try/except surrounds that call, unlike every per-deck step. Action: publish failure is now caught so the already-built per-deck reports still reach the caller.
  - `[low]` `[reject]` Edge Case Hunter: TOCTOU between `is_dirty()`'s check and the pull's own write (sync_all.py:428-430). Real but the window is sub-second and requires a human editing the exact file at the exact moment a batch sync runs; closing it needs a lock or re-check-after-write pattern, which is more than a direct correction. Rejected.
  - `[medium]` `[patch]` Verification Gap Reviewer (pre-verified per its own evidence rules): no test in `test_sync_all.py` seeds a `STANDALONE_BUNDLE_ARTIFACT_KEY` or `"marp:<kind>"` etag, so the corresponding branches in `_local_path_for_pull`/`_pull_one` are never exercised by any test in the repo — a future divergence between that duplicated path formula and `pull_standalone_bundle`'s/`pull_marp_source`'s own formula would ship silently. Action: add one test per non-prototype artifact kind.
  - `[maybe-false]` `[defer]` Intent Alignment Auditor: the idempotency AC ("second run reports unchanged with zero writes") is proven at the orchestration-logic level over hand-written fakes, and the one live two-consecutive-run smoke test in this worktree only exercised the `skipped` path (no seeded bridge state exists here) — never the `unchanged` path a real synced deck would take. If true this would be `medium` (a verification-depth gap, not a code defect). What would settle it: running `sync-all` twice against a deck with live Claude Design credentials and real tracked state. Deferred: no live Design credentials are available in this or any other automated dispatch environment (a pre-existing constraint, not caused by this story).
  - `[low]` `[reject]` Intent Alignment Auditor: dry-run's `would-sync`/`unchanged` vocabulary is narrower than epics.md Story 23.6's AC text ("prints the same report") and this spec's own Manual Checks wording ("prints the same per-deck report"). Checked feasibility: simulating the `overrode`/`derived` fields read-only would require either teaching `deck-facts`/`deck-trio` a dry-run mode (outside this story's declared surface per the module's own docstring) or reimplementing their comparison logic separately (forbidden by the intent-contract's own "Never: Do not re-implement kernel verbs; call them"), so full field parity is not achievable without violating a Never-constraint the diff correctly honors. The implemented, narrower scope is consistently documented everywhere a user would look (CLI `--help`, pixi task description, `docs/how-to/presentation-deck.md`), so nobody is misled in practice. Rejected: "the same report" reads more naturally as "the same per-deck report *format*" (one line per deck, in the run's own style) than as a literal field-for-field parity claim, and the stricter reading is infeasible under the spec's own constraints.

### 2026-10-08 — Review pass (follow-up)
- verdicts: 24 findings — high 0, medium 4, low 3, false 5, maybe-false 1, reject 11 (incl. carried/reject rows)
- findings:
  - `[false]` `[reject]` Blind Hunter: branch diff spans ~2991 paths unrelated to Herald 23.6 — the review artifact is the whole worktree branch, not a story-scoped delta; not a product defect.
  - `[false]` `[reject]` Blind Hunter: spec `in-review` vs ledger `done` — transient frontmatter during the follow-up review step, not a shipped inconsistency.
  - `[low]` `[patch]` Blind Hunter: module docstring still said dry-run delegates to `deck_pipeline.status` while `_dry_run_preview` implements its own loop. Action: docstring corrected to name `_dry_run_preview` and the export-key skip rationale.
  - `[reject]` `[reject]` Blind Hunter: carried — dry-run "same report" vs narrower pull preview (2026-09-18 row); still infeasible under Never re-implement kernel verbs.
  - `[medium]` `[patch]` Blind Hunter: `test_sync_all_second_run_reports_unchanged_with_zero_write_calls` models steady state with one `sync_all` call, not two consecutive invocations after mutation. Action: added `test_sync_all_two_consecutive_runs_second_unchanged_after_mutating_first`.
  - `[false]` `[reject]` Blind Hunter: tail refresh/derive/push always run on unchanged pull — orchestration intentionally delegates no-op detection to kernel/seams; publish is gated via `any_change`.
  - `[low]` `[reject]` Blind Hunter: `PixiFactsRefresher` returns 0 when summary line missing — `_run_bounded` already raises on non-zero exit; malformed stdout on success is operator-visible, not silent data loss in normal paths.
  - `[low]` `[reject]` Blind Hunter: dry-run conflict lacks distinct CLI label — `failed` + explicit error string is the chosen vocabulary; cosmetic.
  - `[medium]` `[defer]` Blind Hunter: `publish_error` captures site failure but proof write failures still raise — Story 24.3 `proof_dir` surface; defer aligning with `publish_error` pattern until that story owns the seam.
  - `[low]` `[reject]` Blind Hunter: runbook omits `HERALD_LIVE_SYNC_PROOF` — documented in `live-proof-surfaces.md` and pixi task meta-tests; not a 23.6 binding gap.
  - `[defer]` `[defer]` Blind Hunter: 24.3 proof surfaces bundled in branch — cross-story scope, already tracked under HERALD-CAP-50.
  - `[false]` `[reject]` Blind Hunter: exit 0 with per-deck `failed` — module docstring documents fleet-report-not-gate convention (mirrors scheduler).
  - `[reject]` `[reject]` Blind Hunter: spec narrative volume in Tier-2 — process preference, not a code defect; Auto Run Result is the harness write-back.
  - `[medium]` `[patch]` Edge Case Hunter: `_dry_run_preview` catches `TransportError` before `AuthError` can propagate (`AuthError` subclasses `TransportError`). Verified at `sync_all.py:533-537`. Action: re-raise `AuthError` before generic transport catch; added `test_sync_all_dry_run_auth_error_propagates`.
  - `[medium]` `[defer]` Edge Case Hunter: proof write failure raises and drops return — Story 24.3; same defer as above.
  - `[medium]` `[patch]` Edge Case Hunter: mid-loop `HeraldError` from `_pull_one` discarded partial `pulled`/`overwrote_local`. Action: wrap pull loop in `_sync_one_deck` with partial-fact return (mirrors tail-step handling).
  - `[low]` `[reject]` Edge Case Hunter: missing deck-facts summary → silent `overrode=0` — same as Blind Hunter stdout edge; reject.
  - `[maybe-false]` `[reject]` Edge Case Hunter: deck-trio marker only on stdout — `test_sync_all` pins stdout convention; would need live deck-trio capture to falsify stderr-only output.
  - `[carried]` `[patch]` Edge Case Hunter: claim rows duplicate AuthError dry-run — same patch as above.
  - `[medium]` `[patch]` Verification Gap Reviewer: two consecutive `sync_all` after on-disk mutation not tested — disposition `patch`; same test as Blind Hunter row.
  - `[maybe-false]` `[defer]` Verification Gap Reviewer: live Design two-run idempotency not in CI — carried frontmatter `deferred` at `src/shared/packages/pyforge-herald/src/pyforge/herald/sync_all.py`; settled only via operator `deck-sync-proof` with credentials.
  - `[reject]` `[reject]` Intent Alignment Auditor: descriptive only — readings A–I enumerated; diff implements A+B+D+G+I; divergences at live/manual surfaces already deferred or covered by new two-run unit test; no new patch beyond rows above.

## Auto Run Result

**Summary:** Implemented `herald deck sync-all [--slug] [--dry-run]` (Story 23.6, `spec-design-sync-loop` CAP-8 + CAP-3's sweep half): one command composing enumerate → pull → refresh → derive → push → prove → publish, in order, for every registered deck or one `--slug`, never re-implementing a kernel verb (every step calls an existing `deck_pipeline` function or shells the same pixi task an operator would run by hand, behind an injectable seam). A first review pass found 9 real defects (2 high, 6 medium, 1 low — see counts below); all 9 were patched by the same implementation subagent and re-verified against the code directly, not just the patch report.

**Files changed:**
- `src/shared/packages/pyforge-herald/src/pyforge/herald/sync_all.py` — new module: `sync_all()`, `DeckSyncReport`/`SyncAllReport`, the `FactsRefresher`/`DeckDeriver`/`SitePublisher`/`LocalEditDetector` injectable seams and their real Pixi/Git implementations.
- `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py` — `herald deck sync-all --slug --dry-run [--repo-root]` wiring, incl. the empty-decks and publish-failure print lines.
- `pixi.toml` — `deck-sync-all` task.
- `docs/how-to/presentation-deck.md`, `presentations/README.md` — point at the one command instead of the manual step sequence.
- `src/shared/packages/pyforge-herald/tests/unit/test_sync_all.py`, `tests/unit/test_cli_sync_all.py`, `tests/meta/test_deck_sync_all_pixi_task.py` — new; `tests/unit/test_bridge.py` — registers `sync_all` in the determinism-boundary sweep.

**Review findings breakdown** (20 findings from 4 layers; verified against the code directly, not taken as filed):
- Patched (14, all applied and re-verified in the patched tree): dry-run crashed (`failed` instead of `unchanged`/`would-sync`) on any deck with a prior push, because the preview walked `export:*` etag keys `_remote_path_for_artifact` doesn't recognize [high ×2]; a tail-step failure (`refresh`/`derive`/`push`) discarded that deck's already-true `pulled`/`overwrote-local` facts [medium ×2]; a freshly-seeded-but-never-pulled deck (or one missing an artifact kind) silently reported plain `unchanged` [medium ×2]; an unguarded site-publish failure discarded every already-gathered per-deck report [medium]; missing test coverage for the standalone-bundle/marp-source pull branches [medium]; per-deck isolation silently swallowed `AuthError` contrary to the module's own docstring [medium ×2]; dry-run conflated a Design-unreachable "conflict" with a genuine pending change [low]; a bad `--repo-root` with no `--slug` silently reported success doing nothing [low]; `now()` was invoked twice (dirty-check vs. the pull's own write), able to disagree across a UTC-midnight boundary [low ×2].
- Deferred (1): the idempotency AC is proven over fakes plus one live smoke test that only exercised the `skipped` path (no live Design credentials in this environment) — `maybe-false`, recorded in frontmatter `deferred`.
- Rejected (5): "overwrote-local dead for 2 of 3 pull kinds" — false, the mechanism is accurate given the underlying kernel verbs' date-partitioned file naming, nothing was actually overwritten in the cases claimed; "no incremental progress output" — true but no named concrete harm, cosmetic; "no commit step" — false, the intent-contract's named steps stop at publish and every called kernel verb treats commit as opt-in by its own docstring; a pull/write TOCTOU on `is_dirty()` — real but a sub-second window needing a human editing the exact file at the exact moment, fix is more than a direct correction; dry-run's narrower report vocabulary vs. epics.md's "the same report" — the literal reading is infeasible without violating the intent-contract's own "do not re-implement kernel verbs" constraint, and the implemented, narrower scope is consistently documented everywhere (`--help`, pixi task description, the runbook).

**Follow-up review recommendation:** `true` — two `high`-verdict entries were patched this (first) pass. Specific unverified risk: `_dry_run_preview` now re-implements its own read-only etag-comparison loop (looping `existing.etags`, calling `_remote_path_for_artifact` + `transport.read_file` directly) in parallel with `deck_pipeline._status_for_slug`'s near-identical loop, rather than sharing it — a future change to `_remote_path_for_artifact`'s per-key resolution logic could silently diverge between the two copies with no shared test to catch the drift. Patched counts by entry verdict: high 2, medium 8, low 4.

**Verification performed:**
- `pixi run --frozen -e pyforge-herald pyforge-herald-test` (the spec's mandated command): 1465 passed / 4 skipped before the patch pass; 1476 passed / 4 skipped after (11 new tests from the 9 patches).
- Every patched fix was re-read directly in `sync_all.py`/`cli.py` against the patch subagent's own report (not trusted at face value) — all 9 confirmed present and correct: the export-key skip in `_dry_run_preview`, the conflict/would-sync split, `AuthError` re-raise in both the per-deck loop and `_sync_one_deck`'s tail try/except, the tail-failure `DeckSyncReport` preserving `pulled`/`overwrote_local`, the frozen `now()`, the empty-etags distinct `skipped_reason`, the `publish_error` field plus its `try/except` wrap and the CLI's two new print lines.
- The I/O & Edge-Case Matrix's one row (second run: no etag move → all unchanged, zero writes) is covered by `test_sync_all_second_run_reports_unchanged_with_zero_write_calls`, which ran and passed in both verification runs.

**Residual risks:** the deferred idempotency-depth gap above; the named duplicated-etag-loop drift risk above; no live Claude Design credentials were available to exercise push/pull/publish against a real project at any point in this dispatch (covered by fakes at the unit level throughout, per both the implementation and patch passes).

### Follow-up review pass (2026-10-08)

**Summary:** Single allowed follow-up review (`followup_review_recommended` was `true` from the first pass). Patched four medium findings: dry-run `AuthError` propagation, partial pull facts on mid-loop failure, dry-run module docstring accuracy, and a two-invocation idempotency unit test after a mutating first run.

**Files changed this pass:**
- `src/shared/packages/pyforge-herald/src/pyforge/herald/sync_all.py` — `AuthError` re-raise in `_dry_run_preview`; pull-loop partial report on `HeraldError`; docstring names `_dry_run_preview`.
- `src/shared/packages/pyforge-herald/tests/unit/test_sync_all.py` — `test_sync_all_dry_run_auth_error_propagates`, `test_sync_all_two_consecutive_runs_second_unchanged_after_mutating_first`.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md` — surface reconcile entry for governed paths.
- This story spec — follow-up triage log and write-back.

**Review findings breakdown (follow-up):** Patched 4 (medium ×4 effective: AuthError dry-run ×2 filed layers, partial pull, two-run test ×2 layers, docstring low counted as patch). Deferred 2 (live Design idempotency carried; proof_dir raise vs `publish_error` for 24.3). Rejected/false 13 (branch-wide diff artifact, transient status, tail always-run, stdout parsing nits, exit-0 fleet report, etc.).

**Follow-up review recommendation:** `false` — follow-up pass rules: no `high` patched; converged.

**Verification performed:**
- `pixi run --frozen -e pyforge-herald pyforge-herald-test`: 1672 passed, 5 skipped.
- `python scripts/spec_surface_reconcile.py`: OK (memlog names `sync_all.py`, `test_sync_all.py` under `spec-pyforge-herald`).

**Residual risks:** deferred live Design two-run proof unchanged; `_dry_run_preview` vs `_status_for_slug` duplicated etag loop drift (first-pass note); optional 24.3 alignment for proof write failures.

## Criteria from v6 epics.md (Story 23.6)

**Type:** feature • **Effort:** M • **Deps:** S-21.3, S-21.5, S-23.1, S-23.2, S-23.3, S-23.4, S-23.5 • **FR/AD:** `spec-design-sync-loop` CAP-8, CAP-3 (the sweep half)
**Surface:** `.../herald/cli.py` (`deck sync-all`, `--slug`, `--dry-run`), `pixi.toml` (a `deck-sync-all` task), the run report, `docs/how-to/presentation-deck.md` § *The MCP bridge* (the loop replaces the runbook), tests.
**Given** every stage exists as its own verb — `status` (23.1), the adopt path (23.2), `pull`/`watch` (kernel), `deck-facts --refresh` over every surface (21.3), `deck-trio` (21.1/21.2), `deck-export`/`pptx-fill` (21.5/23.3), `push` with proof (23.4), the family page (23.5) — and an agent runs them from memory **When** `herald deck sync-all` runs them in that order for every registered deck (or one `--slug`): enumerate → pull every twin whose etag moved → refresh → derive → push → prove → publish, and prints a per-deck report — pulled / **overwrote-local** (a repo-side edit Design had not seen, named) / overrode / derived / pushed / published / unchanged **Then** two consecutive runs leave the second reporting every deck `unchanged` with zero writes to git or Design
**And** `--dry-run` prints the same report without writing, and the README/spec runbook points at the command rather than the steps

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-CAP-36`. Restored on the evidence of `archive-v6/epics.md` line 937, the archived Story's `**FR/AD:**` field, which reads: `spec-design-sync-loop` CAP-8, CAP-3 (the sweep half). `spec-design-sync-loop` CAP-8 is `HERALD-CAP-36` (`cited_as`).
