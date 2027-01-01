# What slows a Story down, and what to change first

Framework 16, 2026-12-31, `main` at 2683cc62a. The laptop was in `power-saver` mode (3.8 GHz of a possible 5.14) whenever it was read. Minutes are per merged code Story. M = measured, S = simulated, E = estimated.

An Opus agent tried to disprove every row, and one Fable pass checked the corrected table. The last section says what each changed.

## Where the time goes

| Step | Time | Basis |
| --- | --- | --- |
| First commit to merge | 167 min median | M, 16 code PRs |
| Build and review before the last commit | 132 min median | M as a span; nobody has measured what fills it |
| Last commit to merge | 31 to 33 min median | M; much of it was the old full preflight, no longer the default |
| One CI round | 5 min | M |
| `touched` preflight, alone | 100 to 315 s | M |
| `touched` preflight, four at once | 301 to 627 s, 3 of 8 falsely red | M |
| Full preflight, alone | 940 s at `--jobs 2`, 665 s at `--jobs 4` | M, one run each |
| Full preflight, four at once | 2,116 to 2,412 s | M |
| CI for four code PRs started together | 570 s, or 664 s with a push to `main` | S, 40-job cap measured |

Since 2026-12-29, local full preflights overlapped in pairs for 9% of their time, and never by three or more in the journals that survive. The column for four in parallel therefore runs from ordinary use to a worst case.

## Changes, by minutes saved with 4 Stories in parallel

| # | Change | Area | Evidence | Alone | Four | False reds avoided | What we might miss | Effort | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Remove the spec-surface stamp and split the memlogs, then split the memory hubs | Landing | Replay of 52 merges of `main` into branches: 40 conflict (M). Where Story 243.1 was already in, 14 of 21 conflict, 6 without stamp and memlogs, 2 without hubs (M). The stamp alone removes none | 0-2 E | 4-12 E, upper bound | Removes every red detector in 34 of 69 past red sweeps (with the rest of Epic 94) | The stamp's drift check goes, as ruled on 2026-12-30 | M to L | doctor 94 (stamp), doctor 95 (memlogs), scribe 73 (hubs) |
| 2 | Remove the causes of false reds under load: read the ticket store without its lock; give `preserve tag` commits a fixed date; start one test's timer after its handler; stop judging the speed budget beside other runs | Tests, scripts | `tickets.py:3152-3170`, `ticket_trace.py:65,157,214`; `preserve_refs.py:374-393`; `test_preflight_scratch.py:281-318`; `test_check_speed_budget.py:74`. A single ticket call took up to 43 s against the 30 s limit (M) | 0.3-0.8 E | 2-5 E, worst case | 3 of 8 `touched` runs with four at once (M); 2 of 4 full runs (M) | Nothing, if the in-process read gives the same answers | S each; the store read M | Store: marshal 146. Budget: doctor 95. Two tests: new |
| 3 | Open a draft PR at the first green point, so CI and review run side by side | Process | 21 min median from last commit to open (M), largely the old full run | 0-5 E | 0-5 E | None | More CI rounds | None | New as a team rule |
| 4 | Doctor treats `oracle-map/` and `contract/` as normal folders | Detectors | `hygiene_definitions.py:185`, `hygiene.py:386-412`. Steward's search takes 38 s against a 30 s limit, twice, so the check judges nothing. With a patched search: sweep 80 to 42 s, doctor's live suite 170 to 62 s (M) | 0-2 E | 0-3 E | None | Nothing; it restores the check | S | New |
| 5 | Herald's site tests derive deck facts once per run | Tests, CI | `pages.mts:98-127`; 170 `deck_facts.py` processes in one run. Crude cache: 153 to 131 s, CPU 710 to 534 s, 3 tests to adapt (M). CI round 340 to 271 s (S) | 0.7 S | 0.7-1.3 S | None | The 3 tests that check derivation must stay | M | New |
| 6 | Conda downloads fail less in CI: cached environments, retry of the download alone | CI | 3 of 31 PR rounds; `main` Platform CI red 166 min (M). Check DW-atlas-2-5 on the cache budget first | 0.5-1 E | 0.5-1 E | 6 failed jobs in two days (M) | Nothing | S to M | New |
| 7 | A push to `main` skips jobs the PR already ran on the same tree | CI | 27 of 28 merges had the same tree; 1,551 of 4,422 job-minutes (M) | 0 | 0-1.5 S | None | Keep Detectors and the cache writes on the push. Skip only on an equal tree | M | Extends steward 247 |
| 8 | Each platform lane gets its own ports and folder | Shared resource | 550 and 529 s against 156 s alone (M) | 0 | 0-2 per affected run M | None | Nothing | M | steward 242 |
| 9 | Quick lanes start first | Preflight | Half of the lint and detector lanes start only after 51 to 152 s alone, and after 204 to 532 s with four, at the default `--jobs` (M). `preflight.py:1845-1848` | 0.1-0.3 E | 0.2-1 E | None | Nothing | S | New |
| 10 | A red run reruns only the lanes that were not green, on an unchanged tree | Preflight | 10 such reruns in 116 runs (M) | 0.1-0.5 E | 0.3-1 E | None | Nothing, if the tree is identical | M | Amends steward 248.1 |
| 11 | Changes to core's own tests stop firing every station | CI | `pyforge-station-tests.yml:218-232`; 12 of 34 landings edit `test_flags.py`, 11 without core source (M) | 0 | 0.3-0.5 S | None | A station test that depends on core's tests; none found | S | New |
| 12 | Re-measure shard durations | CI | Doctor's live shards 170 and 36 s (M) | 0.8 S | about 0 after rows 4 and 5 | None | Nothing | S | steward 247 |
| 13 | Use the C YAML loader in doctor's ticket reader | Detectors | `chain.py:233,258`; no value differs in 4,470 blocks; sweep CPU 251 to 215 s, same wall time (M) | 0 | 0-0.3 E | None | Error wording changes | S | New |
| 14 | Done marks and planning records travel with a Story's PR | Landing | 4 such PRs, 28 min open to merge in total (M) | 0 | 0-1.7 E | None | Nothing | M | marshal 145 in part |
| 15 | Fix two failures `main` has now | Tests | `tests/fixtures/cross_station/pixi.toml:1137` (Story 246.2) breaks a conda-forge test; scribe's `test_spec_not_behind_memlog` fails with full history, and CI checks out two commits (M) | one-time | one-time | Every full local run is red until both are fixed | Nothing | S | New |

Rows 6 to 14 are all small and their ranges overlap, so their order is not settled by the data.

- **Top 3 together:** 0-8 min alone, 4-20 min with four (E).
- **Top 5 together:** about 1-11 min alone, 5-24 min with four (E).
- **Shortest last commit to merge with today's checks:** 5-7 min alone with the push hook off, 7-12 min with `touched`. With four: 11-12 min off, 15-18 min with `touched` (M and S).

## Decisions

- **A. Story 248.1: amend it to row 10, or drop it.** As written it saves 0.4% of CPU. With every lane's inputs declared, at most 17 to 19%.
- **B. Order.** First rows 15, 4 and the small fixes in row 2, as one change. Then the three Stories of row 1, doctor 94's before doctor 95's. Then row 5 and the lock-free store read. Steward 245 after those: what waits behind it saves at most 2.5 min. Drop the CI limit per pull request from steward 242: in simulation it saves at most 20 s with four PRs and costs up to 210 s with one.
- **C. Local checks.** Push with `touched` at its default `--jobs`. A full run is optional; use `--jobs 4` when it runs alone.
- **D. Stories at once.** Four Stories can build at once. Run one preflight at a time for now: four together finish on average after 476 s (M). One at a time averages 406 s shortest first and 492 s in random order, added up from the runs alone (S). The last of four ends sooner together, at 623 s against about 780 s, but 3 of 8 went falsely red (M). Pairs had no false red in 4 runs, and the second pair ends at 763 s. Allow four after row 2 and a clean repeat. Make the limit a setting per machine.

## Not measured

- What fills the 132 min before the last commit. Cursor keeps no command times, and gaps between agent sessions have a median of 75 min.
- How many local preflights a Story runs since `touched` became the default.
- Four code PRs in CI at once. That is a simulation, within 2 to 6% of real single-PR times.
- Row 2's store read without the lock, and a clean four-at-once run. With a one-worker version, the lock still timed out once in three.
- `performance` mode, and any other machine.

## What the checks changed

- **Opus:** cut the savings of rows 1, 4 and 9, found the cause of the lock timeouts and of the interrupt test, and replaced a new search in row 4 by two folder names.
- **Fable (one pass, run because rows stayed disputed):** moved decision D from two preflights at once to one, moved row 14 to the bottom, joined the false-red fixes into row 2, and found where the order conflicts with the tickets. Its claim of a third failure on `main` was not kept: a clean sweep of that commit passed.
