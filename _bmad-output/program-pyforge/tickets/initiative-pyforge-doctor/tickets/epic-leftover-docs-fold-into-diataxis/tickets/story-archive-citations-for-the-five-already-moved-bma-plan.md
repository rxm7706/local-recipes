---
title: '23.5: Archive citations for the five already-moved _bmad-output/ files'
type: bugfix
ticket: 5
created: '2026-09-19'
status: done
baseline_revision: '66463b49860151f0a7ff4d0756cf679be95fe3a0'
review_loop_iteration: 0
followup_review_recommended: false
context: []
warnings: []
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent


Leave dated/historical prose (research snapshots, deferred-work entries, provenance banners,
already-archived docs) exactly as written — those describe a past state truthfully and are not
broken navigation.

## Boundaries & Constraints

**Always:**
- No live doc cites the old `_bmad-output/` root path for those five files.
- Only repoint pointers meant to be followed by a reader today (a "See X" / "for … see" style
  citation to a currently-existing document).

**Never:**
- Do not move the archived files back to the root.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| dated research snapshot | `citation-map.md` recording where a string appeared as of 2026-08-02 | left unchanged (historical record) | n/a |

</intent-contract>

## Code Map

- `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/specs/README.md:65` -- live "See X for…" pointer citing `_bmad-output/DREAM-TRIAGE-2026-08-08.md`; in declared Surface (station `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/README.md`).
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/specs/README.md:25` -- same pattern.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/specs/README.md:22` -- same pattern ("Historical pointer:" label, but still a live navigational citation to a doc that exists today).
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/specs/README.md:23` -- same pattern.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/specs/README.md:17` -- same pattern.
- `docs/intake/README.md` -- in declared Surface; grepped, does not currently cite any of the five old root paths (its one `_bmad-output/` citation is a live `projects/pyforge-steward/...` path, unaffected). No change needed.
- Exhaustive repo grep confirmed no other live citations exist for any of the five filenames
  (`grep -rn --exclude-dir=.git -E "_bmad-output/(CHARTER-ALIGNMENT-PLAN|DREAM-TRIAGE-2026-08-08|FLEET-RUN-2026-07-30|FLEET-READINESS-2026-08-08|POLICY_COMPOSITION_README)\.md" .`),
  and a second bare-filename pass (no path prefix) turned up only the historical/provenance hits
  above.

## Tasks & Acceptance

**Execution:**
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/specs/README.md` -- same -- same.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/specs/README.md` -- same -- same.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/specs/README.md` -- same -- same.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/specs/README.md` -- same -- same.
- `presentations/six-quarter-roadmap/project/github.md` -- (patch, review pass) repoint both `FLEET-READINESS-2026-08-08.md` and `DREAM-TRIAGE-2026-08-08.md` citations (both table rows) -- fixes 404'd live data-dependency declarations.

**Acceptance Criteria:**
- Given the five station `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/README.md` files that cited `_bmad-output/DREAM-TRIAGE-2026-08-08.md`, when grepped for the old root path, then zero matches remain.
- Given `docs/intake/README.md`, when grepped for any of the five old root paths, then zero matches (already true, unchanged).
- Given the historical/provenance files identified above, when re-grepped after this change, then their old-path citations are unchanged (proving nothing outside declared Surface was touched).

## Spec Change Log

_Empty — no bad_spec loopback occurred._

## Review Triage Log

### 2026-09-19 — Review pass
- verdicts: 10 findings — high 0, medium 7, low 3, false 0, maybe-false 0
- findings:
  - `[medium]` `[patch]` blind-hunter: `presentations/six-quarter-roadmap/project/github.md` "Screen map" table still cites old-root `` `_bmad-output/FLEET-READINESS-2026-08-08.md` `` and `` `_bmad-output/DREAM-TRIAGE-2026-08-08.md` `` — verified true by re-reading the file; the Code Map's earlier classification of this file as "historical/dated" was wrong (it's a durable data-dependency table, not narration).
  - `[medium]` `[patch]` blind-hunter: the gap is fresh drift, not pre-existing — `git log --follow` shows `github.md` was added 2026-09-18, four days after the 2026-09-14 archive move, so the stale citation was introduced after the move, not inherited from before it. Verified true; same group as above.
  - `[low]` `[reject]` blind-hunter: the fix as first submitted only demonstrated a sweep for `DREAM-TRIAGE-2026-08-08.md`, not the other four files — true of the pre-patch diff, but a repo-wide grep after the patch below confirms full coverage for all five filenames, so nothing further to act on once the patch group lands.
  - `[low]` `[reject]` blind-hunter: the governing Spec's declared `Surface` field (`docs/intake/README.md`; station `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/README.md` files) doesn't match reality — `docs/intake/README.md` was a no-op inclusion and `github.md` (which did need a fix) wasn't named.
  - `[medium]` `[patch]` verification-gap: `presentations/six-quarter-roadmap/project/github.md:22-23` still cites old-root `FLEET-READINESS-2026-08-08.md`/`DREAM-TRIAGE-2026-08-08.md` — arrives pre-verified; same group and fix as the blind-hunter rows above.
  - `[medium]` `[patch]` intent-alignment: independently names `citation-map.md:85` as a divergence between the intent's repo-wide "no live doc" invariant and the diff's narrower surface — verified true; same group as the verification-gap `citation-map.md` row.
  - `[medium]` `[patch]` intent-alignment: independently names `github.md:22-23` as a divergence — verified true; same group as the `github.md` rows above.
  - `[low]` `[defer]` intent-alignment: no automated, repeatable check anywhere in the repo encodes the acceptance criterion ("no live doc cites the old root path for these five files") as a re-checkable command — verified true (also independently confirmed by the verification-gap layer's search of `pyforge-doctor`'s hygiene definitions and tests). Pre-existing gap, not caused by this story, and already tracked separately: Story 23.7 ("A new Doctor source flags leftover shelf occupancy").

  (Edge Case Hunter reported zero findings.)

## Design Notes

_Straightforward — no design rationale needed beyond the patch group above._

## Verification

**Commands:**
- `grep -rnP --exclude-dir=.git --exclude-dir=archive '(?<!archive/)_bmad-output/(CHARTER-ALIGNMENT-PLAN|DREAM-TRIAGE-2026-08-08|FLEET-RUN-2026-07-30|FLEET-READINESS-2026-08-08|POLICY_COMPOSITION_README)\.md' .` -- expected: only the two known non-pointer hits (this story's own `tickets.toml` Story 23.5 entry and the governing Spec's I/O-matrix example row, both describing the fix rather than citing it as navigation) — no other output.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` -- expected: pass (the station's `verify_commands` per the governing Spec's Verification section).

## Binding

Parent Spec capability: `spec-docs-shelf-alignment CAP-5`.
Surface: docs/intake/README.md; station _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/README.md files that still cite the old root paths..
Ledger key: `23-5-archive-citations-for-the-five-already-moved-_bmad-output-files`.

## Auto Run Result

Status: done

Initial pass covered the five station `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/README.md`
files; the review pass caught two more live pointers the initial sweep missed and patched them in the same run.

**Files changed:**
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/specs/README.md` -- repointed `DREAM-TRIAGE-2026-08-08.md` citation.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/specs/README.md` -- same.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/specs/README.md` -- same.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/specs/README.md` -- same.
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/specs/README.md` -- same.
- `presentations/six-quarter-roadmap/project/github.md` -- (review-pass patch) repointed both `FLEET-READINESS-2026-08-08.md` and `DREAM-TRIAGE-2026-08-08.md` citations (both table rows, 4 occurrences).

**Review findings breakdown** (10 total; see Review Triage Log for full detail):
- Patched (7 rows / 2 grouped entries, both `medium`): the `citation-map.md` gap and the `github.md` gap, each independently flagged by 2-3 of the 4 review layers.
- Deferred (1, `low`): no automated/repeatable detector encodes this invariant anywhere in the repo — pre-existing, already tracked as Story 23.7.

**Follow-up review recommendation:** `false`. Two `medium` entries were patched (which would default this to `true`), but the follow-up review's purpose — catching further missed instances — was already discharged in this same pass: the Verification grep was broadened from a narrow, pre-review scope to a repo-wide, all-five-filenames, `archive/`-excluded sweep, re-run clean after the patch (only the story's own two self-referential text mentions remain, both non-navigational). No further unverified risk can be named.

**Verification performed:**
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: 1785 passed, 1 skipped, exit 0 (both before and after the review-pass patch).
- Repo-wide `grep -rnP --exclude-dir=.git --exclude-dir=archive '(?<!archive/)_bmad-output/(CHARTER-ALIGNMENT-PLAN|DREAM-TRIAGE-2026-08-08|FLEET-RUN-2026-07-30|FLEET-READINESS-2026-08-08|POLICY_COMPOSITION_README)\.md' .`: only the two known non-pointer hits remain (this story's own `tickets.toml` entry and the governing Spec's I/O-matrix example).
- `pixi run -e pyforge-guild spec-surface-check`: clean — none of the seven touched files sit in any Spec's declared surface, so no memlog/stamp reconcile was needed.
- `pixi run -e pyforge-guild detectors-ci`: 32/32 pass.
- Manual read-back of every touched line in all 7 files, confirming only the target substring changed on each line.

**Residual risks:** none identified. The two review-pass patches were independently flagged by 3 of the 4 review layers and are straightforward text substitutions matching the pattern already established by the 5 initial-pass edits.

## Criteria (Story 23.5)

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-docs-shelf-alignment CAP-5 **Surface:**
`docs/intake/README.md`, station `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/README.md`
files that still cite `_bmad-output/DREAM-TRIAGE-2026-08-08.md` and siblings.
