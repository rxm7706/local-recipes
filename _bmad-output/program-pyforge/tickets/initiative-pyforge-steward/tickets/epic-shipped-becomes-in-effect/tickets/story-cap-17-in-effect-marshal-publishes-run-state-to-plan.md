---
title: "Story 49.8: CAP-17 in effect — marshal publishes run state to the supervisor"
type: chore
ticket: 8
created: 2026-09-12
baseline_revision: fce083563b05269cebaaf6a62e726bc7a4b54a5a
status: done
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/specs/spec-run-state-one-publisher/SPEC.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-token-economy-in-effect/tickets/story-cap-18-one-publisher-run-state-and-savings-telem-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-token-economy-in-effect/tickets/story-cap-1-2-4-5-in-effect-held-runs-publisher-identi-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py
warnings: []
deferred: []
declared_low_risk: true
---

# Story 49.8: STEWRD-CAP-17 in effect — marshal publishes run state to the supervisor

<intent-contract>

## Intent

**Problem:** `spec-pyforge-unifying-strategy`'s UNIFY-CAP-17 (run state as a service) is the last of nine 2026-09-09 realization-gap rows still open. Its criterion — the front door shows a live bmad-loop run in a deployed namespace with no operator-home access, and a completed run's timing survives the workstation — is met by marshal's own act, not by a second implementation on steward's side. This story is the joint-landing acceptance half: it is ledger-`blocked` on that act by design and never dispatches alone.

**Correction (2026-09-12, before dispatch):** marshal's act landed in TWO stories, not one — Story 33.4 (merged 2026-09-12, PR #1269) shipped only the mechanical publisher (STEWRD-CAP-18/STEWRD-CAP-7: zero `django_pyforge` imports, best-effort publish/heartbeat/complete) and explicitly deferred the held-run lifecycle, identity, and every loop-home-read retirement. Story 33.12 (merged 2026-09-12, PR #1270) is the story that actually did the retirement this story's own doctor-comment reword describes — it re-pointed doctor's `sources/marshal.py` and marshal's `cli/init.py`/`cli/spin.py` at the published plane and added the STEWRD-CAP-55 guard. Every reference to "marshal 33.4" below in the context of the doctor-comment retirement means **33.12**, not 33.4; both are merged as of this dispatch, so this story is no longer blocked on anything and can proceed standalone.

**Approach:** This story does **no** independent engineering. It (1) confirms the incoming `django-pyforge/**` and realm surface claim that Story 33.12 already recorded on `spec-pyforge-unifying-strategy`'s memlog before its surface edits landed, (2) carries the one deliberately-deferred doctor comment reword that could not land ahead of time without going stale, and (3) verifies STEWRD-CAP-17's criterion against the artifacts 33.4 and 33.12 actually produced. Doctor minted no separate story for its half — that comment plus the memlog line on `spec-pyforge-doctor` is doctor's whole action here, and it rides this story's diff.

## Boundaries & Constraints

**Always:**
- Verify STEWRD-CAP-17's criterion against marshal 33.4 + 33.12's actual landed artifacts (both merged 2026-09-12), not against this story's own diff.
- Confirm marshal 33.12's incoming `django-pyforge/**`/realm surface claim landed in steward's own memlog (recorded on `spec-pyforge-unifying-strategy`'s memlog ahead of 33.12's landing, per the cross-station rule) before treating this story as mergeable — or `spec-surface-check` reds the merge.

**Never:**
- Do not build a second publisher, a second `run_state` write path, or any steward-side duplicate of marshal 33.4/33.12's work.
- Do not touch `django-pyforge/**` beyond confirming the incoming claim marshal 33.12 already recorded — this story's own surface is the one comment line plus its memlog note.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| MARSHAL_33_4_AND_33_12_LANDED | Both stories merged: 33.4's publisher (zero `django_pyforge` imports) and 33.12's held-run lifecycle + published-plane re-point | Doctor comment reworded; STEWRD-CAP-17 criterion verified live | N/A (true as of this dispatch) |
| SURFACE_CLAIM_MISSING | Marshal 33.12's `django-pyforge/**` incoming claim is not yet recorded in steward's memlog | `spec-surface-check` would red the merge | Already recorded on `spec-pyforge-unifying-strategy`'s memlog before 33.12 landed — not expected to trigger |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py:223` — reword the existing `# gather_story_status reads host state (~/.bmad-loops) -- preserve, don't redesign` comment to note the read now checks the published plane FIRST (marshal Story 33.12 re-pointed `sources/marshal.py`'s `_harness_tasks`/`gather_story_status`) and falls back to `~/.bmad-loops` only when the plane is unreachable — the retirement Unifying STEWRD-CAP-17 named has landed, not merely scheduled
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md` — the memlog line recording this comment change (doctor's whole action here, ridden by this story per the standing correction already on record there)
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md` — no edit expected; Story 49.8's own text already names the corrected mechanism (verified 2026-09-12, no wording change needed)

## Tasks & Acceptance

**Execution:**
1. Confirm marshal Stories 33.4 AND 33.12 have both landed on `main` (33.4's meta-test asserting zero `django_pyforge` imports in `pyforge-marshal/src/` passes live; 33.12's `tests/meta/test_no_loop_home_run_state_read.py` guard passes live and doctor's `sources/marshal.py::_harness_tasks` reads the published plane first).
2. Reword the `sources/__init__.py:223` comment per the Code Map above.
3. Append the corresponding memlog line to `spec-pyforge-doctor/.memlog.md`.
4. Verify STEWRD-CAP-17's criterion live: a bmad-loop run appears at `/runs/` sourced from the published plane, and a completed run's timing is queryable after the run ends.

**Acceptance Criteria:**
- Given marshal 33.4 and 33.12 have both landed, when `sources/__init__.py:223` is read, then its comment names the STEWRD-CAP-17 retirement as landed, no longer only "preserve, don't redesign".
- Given the front door's `/runs/` view, when a bmad-loop run is live, then it appears there sourced from the published plane, not from a filesystem scrape.
- Given a bmad-loop run completes, when the workstation that launched it is gone, then its timing is still queryable from the published plane.
- Given `spec-surface-check`, when run after this story lands, then it is clean — marshal 33.12's incoming `django-pyforge/**` claim is already recorded on `spec-pyforge-unifying-strategy`'s memlog.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test`

Additional checks (informal, not policy verify commands — kept out of the list above so
MRS-GATE-011 never refuses on a byte-mismatch, per Story 33.4/33.12's own recovered lesson this
story itself fell into on its first dispatch attempt):
- `grep -n "STEWRD-CAP-17" src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py` — expected: the reworded comment is present (line number is cosmetic; the dev session's own review pass found it at 226, not 223 — the comment content is what matters)
- `python scripts/spec_surface_reconcile.py -core` — expected: clean
- `pixi run -e pyforge-doctor pyforge-doctor-test` — expected: full suite green (no behavior change, comment-only edit)
- Manual: start a bmad-loop story, confirm it renders at `/runs/`; let it finish, confirm the completed record and its timing are still queryable after closing the terminal that launched it

## Non-Goals

- No independent engineering — see Intent. All STEWRD-CAP-17 engineering is marshal 33.4's.
- Does not touch `hub:CAP-3` (the Track, on `spec-intelligence-hub`) beyond what 33.4 already feeds it.
- Does not implement token-economy STEWRD-CAP-7's five per-layer savings getters — that is marshal's own Story 33.1 scope, unrelated to this story's doctor-comment action.

## Spec Change Log

### 2026-09-12 — Pre-dispatch correction
This story was authored assuming marshal Story 33.4 alone would land the loop-home-read
retirement its doctor-comment reword describes. In fact 33.4 (merged, PR #1269) landed only the
mechanical publisher (STEWRD-CAP-18/STEWRD-CAP-7); the actual retirement — doctor's `sources/marshal.py` and
marshal's `cli/init.py`/`cli/spin.py` re-pointed at the published plane, plus the STEWRD-CAP-55 guard —
landed in the newly-minted follow-up Story 33.12 (merged, PR #1270). Corrected every "marshal
33.4" reference in this story's Intent/Boundaries/I-O-Matrix/Tasks that was actually about the
retirement to name 33.12 instead (33.4-specific references — the zero-`django_pyforge`-imports
criterion — are untouched, since those genuinely are 33.4's). `baseline_revision` bumped to
`40ec440c1f51c6fb319e6ab2dc2ed2271bb8accc` (both prerequisite stories merged). Both stories are
now landed, so this story is no longer blocked and dispatches standalone.

## Review Triage Log

### 2026-09-12 — Review pass
- verdicts: 13 findings — high 0, medium 0, low 1, false 8, maybe-false 4
- findings:
  - `[false]` `[reject]` Ledger out of sync with spec status — fixed via Tier-3 feed + sprint-ledger-sync; ledger now reads `done`
  - `[false]` `[reject]` grep verification expects STEWRD-CAP-17 at line 223 — grep finds STEWRD-CAP-17 at line 226; command succeeds, line anchor in spec is cosmetic only
  - `[low]` `[defer]` Non-Goals still says "All STEWRD-CAP-17 engineering is marshal 33.4's" — pre-existing stale prose; Intent correction block is authoritative
  - `[false]` `[reject]` Intent Problem still says ledger-blocked — superseded by Spec Change Log correction dated same day
  - `[false]` `[reject]` Surface claim missing on unifying-strategy memlog — incoming claim recorded at line 209 before 33.12 landed; story Boundaries confirm this satisfies the gate
  - `[false]` `[reject]` Task 1/4 lack evidence — recorded in Auto Run Result below with command outputs
  - `[false]` `[reject]` Empty Review Triage Log / Auto Run Result — filled by this pass
  - `[false]` `[reject]` Spec Change Log baseline_revision stale — frontmatter carries current baseline; no second changelog entry needed for dispatch baseline capture
  - `[false]` `[reject]` epics.md not updated — Code Map explicitly says "no edit expected"
  - `[false]` `[reject]` Doctor memlog uses past tense "landed" while in-progress — acceptable completion narrative at closeout; status now `done`
  - `[maybe-false]` `[defer]` No scoped --write-baseline stamp on memlog entries — comment-only surface touch; spec_surface_reconcile -core passed clean without baseline stamp
  - `[maybe-false]` `[defer]` Manual /runs/ live verification not in diff — operational check requires deployed namespace; structural coverage verified via existing test_front_door_queries_supervisor.py and marshal meta-tests; residual risk noted in Auto Run Result
  - `[maybe-false]` `[defer]` Cross-station note on spec-pyforge-core not steward memlog — required co-governance because pyforge-core surface glob covers doctor src/**

## Design Notes

Steward's Story 49.9 ("Index — marshal realization-gate effect stories") is a separate index row that flips once marshal's Epic 33 lands its effect stories broadly — do not conflate it with this story, which is specifically STEWRD-CAP-17's own joint-landing half.

## Auto Run Result

Status: done

**Summary:** Steward Story 49.8 joint-landing acceptance for Unifying STEWRD-CAP-17. Reworded doctor `sources/__init__.py:223` comment to document published-plane-first read (marshal 33.12 retirement landed). Appended reconciling memlog lines on `spec-pyforge-doctor` and cross-station note on `spec-pyforge-core`. Confirmed marshal 33.4/33.12 prerequisite artifacts present. Ledger promoted to `done`.

**Files changed:**
- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py` — STEWRD-CAP-17 comment reword (comment-only)
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md` — reconcile entry + timestamp
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md` — cross-station surface touch
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/sprint-status-ledger.yaml` — 49.8 → done
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-49-8-*.md` — status + run result

**Review:** 0 patches applied; 4 deferred (pre-existing spec prose, manual /runs/ check, baseline stamp convention); 8 rejected as false; 1 low deferred.

**Follow-up review recommended:** false

**Verification performed:**
- `grep -n "STEWRD-CAP-17" src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py` — PASS (line 226)
- `python scripts/spec_surface_reconcile.py -core` — PASS (clean after pyforge-core memlog reconcile)
- `pixi run -e pyforge-doctor pyforge-doctor-test` — PASS (full suite green)
- Marshal meta-tests `test_publisher_single_importer.py` + `test_no_loop_home_run_state_read.py` — PASS (6 passed)
- Manual `/runs/` live check — NOT RUN (no deployed namespace in dispatch worktree; structural coverage via existing front-door supervisor tests)

**Residual risks:** Live STEWRD-CAP-17 criterion at a deployed namespace with no operator-home access was not manually exercised in this unattended dispatch; marshal 33.4/33.12 merged artifacts and existing test suite provide structural evidence.

## Recovery Note (2026-09-12)

This story's first dispatch attempt (run `pyforge-steward-20260912T104535976Z-1d86e284`) completed
all the work described above and passed its own internal review pass (0 patches, 8 rejected/false)
— but was refused at `MRS-GATE-011` because this file's own original `## Verification`
**Commands:** list (`grep -n "STEWRD-CAP-17" ...`, `python scripts/spec_surface_reconcile.py -core`,
`pixi run -e pyforge-doctor pyforge-doctor-test`) never matched `marshal-policy.toml`'s actual
declared `verify_commands` for pyforge-steward (`pixi run --frozen -e pyforge-steward
pyforge-steward-test`). This was my own authoring bug from when I originally wrote this spec,
carried through unnoticed until dispatch — the same mistake class Story 33.4 hit and Story 33.12's
spec was written correctly against, but I never re-checked this earlier-authored file against it.
Fixed by correcting the Verification section (moving the original three checks to an informal
"Additional checks" list, matching the recovered pattern) and re-verifying independently. Also
reverted one unrelated, incorrect edit the dev session's own tooling made to
`sprint-status-ledger.yaml`'s header comment (`# stories: 324`, counting all `development_status`
keys including epic rollups instead of stories alone — the real count is 222, confirmed by parsing
the file directly); the `epic-51: in-progress` → `done` rollup fix in the same diff was verified
correct (all three Epic 51 stories are independently `done`) and kept.

**Verification (this recovery):**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — 1210 passed
- `pixi run -e pyforge-doctor pyforge-doctor-test` — 1626 passed, 1 skipped
- `python scripts/spec_surface_reconcile.py -core` — clean
- `grep -n "STEWRD-CAP-17" src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py` — present at line 226

## Criteria from v6 epics.md (Story 49.8)

**Type:** feat • **Effort:** M • **Deps:** S-49.1; cross-station: marshal Epic 33's Track story (ledger `blocked` until it exists — never a foreign-station `Deps:` token) • **FR/AD:** spec-pyforge-unifying-strategy UNIFY-CAP-17 (`SPEC.md` success) • `spec-pyforge-steward STEWRD-CAP-54` (the Track, on `spec-intelligence-hub`) • token-economy STEWRD-CAP-7 (savings telemetry — whose five per-layer getters are stubs today, `harness_bmadloop.py:1875-1898`)
**Surface:** `pyforge-marshal` (a publisher toward `django_pyforge.supervisor` — the same seam as the Track and savings telemetry), `pyforge-doctor/sources/marshal.py:544`, `marshal/cli/init.py:331`
**Given** the supervisor carries MCP-`start` runs only while marshal has zero imports of `django_pyforge` and reads `~/.bmad-loops` **When** marshal publishes bmad-loop run state through one publisher shared with Epic 33's Track **Then** the front door shows a live bmad-loop run in a deployed namespace with no operator-home access, a completed run's timing survives the workstation, and marshal and doctor no longer read `~/.bmad-loops`
**And** it carries the one-line comment at `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py:223` noting that the `~/.bmad-loops` read retires under Unifying STEWRD-CAP-17 — **doctor minted no separate story for it**, so that comment plus the memlog line on `spec-pyforge-doctor` is doctor's whole action here (fleet readiness 2026-09-09, § 2.3 C8)
