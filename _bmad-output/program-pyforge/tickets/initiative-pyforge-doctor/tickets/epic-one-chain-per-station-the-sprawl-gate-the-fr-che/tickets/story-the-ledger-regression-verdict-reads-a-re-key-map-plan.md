---
title: '25.3: The ledger-regression verdict reads a re-key map, so a rebase moves done rows as done'
type: feature
ticket: 3
created: '2026-09-16'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** A fold renumbers every ledger key and fixes slug divergences. ledger-regression's `_tail` continuity survives a numeric-prefix change but not a slug change or an `epic-N` row; story-status confirms a done story by merge subjects naming its OLD id. Each reads as a regression or false green on a rebase — a red the standard says must not exist. (Corrected 2026-09-16: not every row, the slug-changed and epic rows.)

**Approach:** The fold PR ships planning-artifacts/rekey-<date>.md (one `old -> new` per line, # comments). When that file is in the PR diff, ledger-regression applies the map to main's ledger before comparing; promote_sprint_status.py --rekey regenerates the tracked twin through the same map, refusing collisions or dropped done rows; story-status-check reads the same map.

## Boundaries & Constraints

**Always:**
- A done row whose key moves per the map and stays done is not a finding.
- The map moves keys, never statuses: done -> backlog through the map is still a FAIL.
- Dangling map lines (old key absent on main, or new key absent in head) are rekey-map-dangling FAIL.
- Without a map in the diff, behaviour is byte-identical to today; existing ledger.py tests pass unchanged.
- --rekey is byte-stable on a second run.

**Never:**
- Do not let the map carry statuses or any syntax beyond old -> new and comments.
- Do not silently drop a done row whose key is in neither the map nor the head.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| rebase, statuses kept | 3-epic ledger renumbered via map | zero findings | none |
| status flipped through map | done -> backlog on one mapped row | exactly one ledger-regression FAIL | fail |
| dangling old key | map line old key not on main | rekey-map-dangling FAIL naming the line | fail |
| no map in diff | ordinary PR | identical to current behaviour | as today |
| --rekey collision | two old keys -> one new key | promote refuses, non-zero | refuse |

</intent-contract>

## Binding

Parent Spec capability: `spec-one-chain-per-station CHNSTN-CAP-3(g)`.
Standard: `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`.
Surface: doctor sources/ledger.py, pyforge/doctor/rekey.py, scripts/promote_sprint_status.py --rekey, pixi.toml sprint-ledger-sync passthrough, story-status-check, doctor fixture tests.
Ledger key: `25-3-the-ledger-regression-verdict-reads-a-re-key-map-so-a-rebase-moves-done-rows-as-done`.
Minted 2026-09-16 from `epics.md` so `marshal factory dispatch` can resolve `spec-25-3-the-ledger-regression-verdict-reads-a-re-key-map-so-a-rebase-moves-done-rows-as-done.md`.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `a0a7f38713` (2026-09-16, "Merge pull request #1390 from rxm7706/doctor-25-3-rekey-classify"). Ledger row `25-3-the-ledger-regression-verdict-reads-a-re-key-map-so-a-rebase-moves-done-rows-as-done: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md`, `scripts/.spec-surface-baseline.json`, `scripts/bmad_drift_check.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready` → `done` (ledger row `25-3-the-ledger-regression-verdict-reads-a-re-key-map-so-a-rebase-moves-done-rows-as-done: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 25.3)

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-one-chain-per-station CHNSTN-CAP-3(g)
(`SPEC.md`: "the ledger regenerated from the Tier-3 feed through a re-key map … so a `done` row
moves as `done`, never as drop+add"); Constraint *Re-key, never regress*: "`ledger-regression-check`
and `story-status-check` must stay green through a renumbering; the re-key map is what makes that
true"; CHAIN-STANDARD § 7 item 1 (`planning-artifacts/rekey-<date>.md`, one line per old → new key)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py`
(`gather` learns the map), a small `pyforge/doctor/rekey.py` parser (the map's one shape: one
`old-key -> new-key` per line, `#` comments, no other syntax), `scripts/promote_sprint_status.py`
(`--rekey <map>`: regenerate the tracked twin with keys translated, statuses carried; refuses if any
translated key collides or any `done` row would be dropped), `pixi.toml` (`sprint-ledger-sync`
passes the flag through), `story-status-check`'s heading↔key comparison (reads the same map for the
PR's diff), doctor tests with a fixture ledger + map.
**Given** `ledger-regression` compares the PR head's `sprint-status-ledger.yaml` to `main`'s by key
with one built-in continuity rule — a `done` story whose numeric prefix changed but whose kebab
tail survived is the same story (`_tail`) — so a *pure* renumber already passes, but a fold also
fixes the 53 slug divergences (the tail changes) and renumbers every `epic-N` row (no tail at
all), and `story-status` confirms a `done` story by merge subjects that name its *old* id; each
of those reads as a regression or a false green today *(corrected at implementation 2026-09-16:
the first draft of this story said every row would drop; only the slug-changed and epic rows do)*
**When** the fold PR ships
`planning-artifacts/rekey-<date>.md` and the detector, finding that file changed in the PR's diff,
applies the map to `main`'s ledger before comparing **Then** a `done` row whose key moves per the
map and stays `done` is not a finding; a `done` row whose key is absent from both the map and the
head ledger is `check=ledger-regression-dropped` FAIL (unchanged behaviour); a `done → backlog`
transition through the map is still `check=ledger-regression` FAIL (the map moves keys, never
statuses); a map line whose old key does not exist on `main` or whose new key is not in the head
ledger is `check=rekey-map-dangling` FAIL naming the line **and** `promote_sprint_status.py
--rekey` produces the head ledger the detector then accepts, byte-stable on a second run **and**
without a map in the diff, behaviour is byte-identical to today (the existing doctor unit tests
for `ledger.py` pass unchanged) **and** a fixture test rebases a 3-epic ledger to sequential
numbering and asserts zero findings, then flips one row's status through the same map and asserts
exactly one.

_Status (2026-09-16): all three `backlog`; they gate the marshal pilot (the first fold PR runs
CHAIN-STANDARD § 7 with these three green)._
