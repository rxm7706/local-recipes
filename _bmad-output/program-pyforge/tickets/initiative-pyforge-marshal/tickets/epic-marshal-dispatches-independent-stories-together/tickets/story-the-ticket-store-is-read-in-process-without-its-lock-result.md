---
title: "the ticket store is read in process without its lock"
ticket: 1
status: done
interactive: false
review: independent
baseline_revision: "6a178791be43b576ba86fa3a5a7fd28fba038897"
---

# 146.1 result

MARSHL-CAP-319 and CORE-CAP-17. `S` is `src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py`, `T` is `src/shared/packages/pyforge-core/tests/unit/test_ticket_tree.py`, `L` is `src/shared/packages/pyforge-core/tests/unit/test_ticket_tree_reads_the_tracked_store.py`, `F` is `src/shared/packages/pyforge-core/src/pyforge/core/flags.py`.

## Change

- While `pyforge.marshal.parallel_dispatch` is on, `status`, `next_tickets`, `find`, `trace` and `program_status` run the `main` of `tickets.py` in the calling process, with its `store_locks` left out (`S:421-477`, chosen at `S:487`).
- The script's own parser, checks, error text and exit codes stay in use, so the object and the errors are those of the process.
- `mark` runs as a process in both states (`S:68`, `S:487`). So does every command while the flag is off.
- The flag is read from the tree `PYFORGE_FLAGS_PATH` names, else from the judged root's own tree (`S:413-418`).
- `src/platform/config/flags.json:2148` declares the flag: owner marshal, on, permanent. `flag-overlays.json` sets it on in the three environments.
- `pyforge-core/contract.md` describes both paths and lists the flag key.

## Verification & AC Proof

Both states of the flag are tested in `src/shared/packages/pyforge-core/tests/unit/test_ticket_tree.py` (`T`) and `src/shared/packages/pyforge-core/tests/unit/test_ticket_tree_reads_the_tracked_store.py` (`L`).

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|---|---|---|---|
| MARSHL-CAP-319 read | `S:457`, `S:487` | `T:324` (five commands), `L` `seam` fixture over the nine initiatives | passed; the process seam ran nothing with the flag on |
| MARSHL-CAP-319 lock | `S:451`; `F:563` for reads at once | `T:324`; `T:520` for the first 16 reads of a process at once; `L:202` while another process holds the exclusive lock | passed |
| MARSHL-CAP-319 tickets | no edit | `git diff --quiet 6a178791be43b576ba86fa3a5a7fd28fba038897 -- _bmad/method/scripts/tickets.py`; `T:436` | exit 0; blob `e9a7f0325a97c1d3b21ebd71df13723ce07db685` |
| MARSHL-CAP-319 jobs | `S:487` | `pixi run --frozen -e pyforge-guild python scripts/detectors.py --scope repo --jobs 4` | no ticket-store timeout in the output; exit 1 for `docs-currency` alone, see Gates |
| MARSHL-CAP-319 flag | `S:413-418` | `T:336`, `T:344`; `L:213` waits for the lock with the flag off | passed |
| CORE-CAP-17 same object | `S:421-477` | `T:354`, `L:150`, `L:158` | passed |
| CORE-CAP-17 same errors | `S:421-477` | `T:362`, `T:374`, `T:382`, `L:167` | passed |
| CORE-CAP-17 `mark` | `S:68` | `T:392` | passed |
| CORE-CAP-17 by path | `S` | `pixi run --frozen -e site python src/shared/packages/pyforge-core/tests/by_path/read_fixture_store.py` | exit 0 |

### Red, before the code change

- `pixi run --frozen -e pyforge-core python -m pytest <T> -q --tb=line`: exit 1, `7 failed, 88 passed`. Failed: the five cases of `T:324` and the two of `T:451`.
- `pixi run --frozen -e pyforge-core python -m pytest <L> -q --tb=line --durations=8`: exit 1, `1 failed, 89 passed, 37 errors`. The 37 errors are the flag-on cases of the `seam` fixture.
- The same file with `-k another_process_holds` on the baseline source: exit 1, `1 failed, 1 passed`, with `timed out waiting for ticket store`.

The other new cases hold what must not change, so they pass on the baseline. Each was shown to fail with one part of the fix reverted on a copy of the package: 14 single reverts of `S` against `T` and two against `L`, each exit 1.

### Green

- `T`: exit 0, `95 passed`. `L`: exit 0, `90 passed`.

### Gates

| Command | Exit | Result |
|---|---|---|
| `pyforge-core-test` | 0 | both halves pass |
| `pyforge-marshal-test` | 0 | `14600 passed, 17 skipped`, then `27 passed, 4 skipped` |
| `pyforge-marshal-live-test` | 0 | `1053 passed` |
| `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` in `pyforge-steward` | 0 | `72 passed` |
| by-path script in `site` | 0 | the fixture's statuses |
| `lint-types` | 0 | ok |
| `pyforge-testing-kit-test` | 0 | `221 passed`, then `58 passed` |
| `detectors-ci` | 1 | one finding: `docs-currency-authored-stale` |
| `detectors.py --scope repo --jobs 4` | 1 | the same one finding, no timeout |

The finding is `docs/how-to/driving-a-pyforge-station-backlog.md`: it lists `ticket_tree.py` as a source and its `verified` date is a day older than this change. The page is outside this Story's surface, so it is not edited. Its text was read against the change and still holds; only the date moves. With that one-line patch applied, `docs-currency` and `spec-surface` each exit 0.

## Send-back 1

The first independent full review judged `8efa83b1b` and came back NOT CLEAR, with one blocking finding, F1. This send-back closes F1 alone.

**F1:** with the flag on, reads at once could take the exclusive lock and time out. Where the flagd provider is installed (`pyforge-guild`, `pyforge-steward`), `read_boolean` bound the provider and remembered its source before the provider was ready. A second thread then read at once, got `PROVIDER_NOT_READY`, and took the default, off. That read ran `tickets.py` as a process, which takes the lock.

**Fix:** `read_boolean` binds the provider, waits for it and evaluates under one process-local lock (`F:395`, `F:563`). A second thread waits for the provider and no longer reads the default. The lock covers the evaluation too, so a read of another flag tree cannot replace the provider between the two steps. What a missing key, an unreadable tree, a real off and a bad environment read as is unchanged. `S` and `tickets.py` are not edited.

**Test:** `T:520` starts 16 first reads together, on one flag tree and on two. It runs on a stand-in provider in each environment, and on the installed flagd provider where there is one. `pyforge-core` holds none, so the two installed cases skip there.

| Check | At `8efa83b1b` source | With the fix |
|---|---|---|
| `T -k first_reads_of_a_process` in `pyforge-core` | exit 1, `2 failed, 2 skipped` | exit 0 |
| the same in `pyforge-guild` | exit 1, `4 failed` | exit 0, `4 passed`, 6 runs of 6 |
| `T` and `test_flags_reader.py` in `pyforge-core` | not run | exit 0, `256 passed, 3 skipped` |
| the same in `pyforge-guild` and in `pyforge-steward` | not run | exit 0, `259 passed` in each |
| `pyforge-guild`, cold process, flag on, another process holding the lock, 16 `status` reads of a copy of the store | exit 1, 12 returned, 4 `timed out waiting for ticket store`, 30.5 s | exit 0, 16 returned, 3 runs of 3, 5.8 s to 6.5 s |

Gates, run again with the fix:

| Command | Exit | Result |
|---|---|---|
| `pyforge-core-test` | 0 | `716 passed, 3 skipped`, then `2401 passed` |
| `pyforge-marshal-test` | 0 | `14600 passed, 17 skipped`, then `27 passed, 4 skipped` |
| `pyforge-marshal-live-test` | 0 | `1053 passed` |
| `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` in `pyforge-steward` | 0 | `72 passed` |
| `src/shared/packages/pyforge-steward/tests/meta/test_flag_provider_leak_order.py` in `pyforge-steward` | 0 | `5 passed` |
| by-path script in `site` | 0 | the fixture's statuses |
| `lint-types` | 0 | ok |
| `pyforge-testing-kit-test` | 0 | `221 passed`, then `58 passed` |
| `detectors-ci` | 1 | one finding: `docs-currency-authored-stale`, `docs/how-to/driving-a-pyforge-station-backlog.md` (off this surface) |

- Ruling: the lock is in `flags.py` and not around the flag read in `ticket_tree.py` - a thread that reads another flag binds the same provider, and would leave the race open - reads of an on flag in one process queue for the evaluation.
- Left as it was: a provider that is not ready within 8 s still reads the default with a warning, for one thread as for many, and a ticket read then takes the lock.

## Rulings

- Ruling: the script's own `main` runs with three names replaced (`argparse`, `print`, `store_locks`) - no rule of the script is written a second time, and arguments it refuses are refused the same way - a BMAD upgrade that renames one of them makes each read raise and name it (`S:443-445`), and `L` turns red.
- Ruling: the flag is read from the judged root and never from the working directory - the module promises that no answer depends on the working directory - a root with no flag tree keeps the locked read.
- Ruling: a read in process uses the running interpreter also when `PYFORGE_TICKETS_RUNNER` is `uv` - the variable picks how a process starts - an environment with no PyYAML raises `TicketTreeError`.
- Ruling: no review ran here - the brief gives the review to another session - the independent reviews ran after the build.

## Risks

- A read without the lock can fall between two files of one `tickets.py move` and show a ticket twice or not at all. Each file is replaced whole, so none is read half written. No code of the estate runs `move`.
- `L` runs each command in both states on the whole store, and takes about 2 min 40 s.
- Doctor's ticket trace is not changed by this Story and still takes the exclusive lock: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:211` starts `tickets.py` as a process, 18 times a run. It no longer shares the queue with the leaf's readers.

## Not run

- The spec-surface stamp: `spec-surface` reports no drift, and the stamp writes nothing while `pyforge.doctor.narrowed_docs_checks` is on.
- A full `pr-preflight`, by the brief.

## Review

The one full independent review judged `8efa83b1be814c97de61cbc01c738045e594e488` and did not clear it: one blocking finding, F1, and leftover lows.

- F1, concurrent first reads took the exclusive lock: fixed in send-back 1.

The one re-review judged `64e8687ee46a867fd9785cb04f60d79643190e67` and cleared it. F1 is closed and nothing blocks. F2, a read during `tickets.py move`, is recorded in `contract.md:349-350`; closing it with the exclusive lock would fail MARSHL-CAP-319 lock. The glue review of the `origin/main` merge judged `68c11033f982f71be04f2197a49d11fdf318793c` and cleared it. Its isolation was incomplete: the brief allowed no subagent, so the lenses and the gap sweep ran in one context.

Leftover lows are deferred under review budget (bx). No deferred-work id is minted here: `deferred-work-ledger.md` is off this Story's surface, so the lead files them on the done-mark PR.

- L1: a bad `PYFORGE_ENVIRONMENT` or an unreadable overlay raises a non-`TicketTreeError` (`flags.py:534`).
- L2: a caller deeper than the script's recursion limit can hit `tickets.py:656`.
- L3: in-process missing-script and crash error text still differ from the process path (`ticket_tree.py:465`, `:472-474`).
- L4: `compile()` still inherits the leaf's future annotations (`ticket_tree.py:442`).
- L5: `dispatch.py:5717` and `:5785` still say the script runs through `process`.
- L6: this file cites `T:436` for "`tickets.py` unchanged"; that test is `test_a_read_in_process_leaves_the_process_as_it_was`. The blob check holds.
- L7: doctor's `ticket_trace.py:211` still starts `tickets.py` as a process.
- F2 leftover: concurrent `move` window, recorded in `contract.md:349-350`.
- An 8 s provider timeout still reads the default (`flags.py:424-435`).

Done mark, 2027-01-01: `tickets.py mark` set this Story `done`, and L1 to L7, the F2 leftover and the 8 s provider timeout are now `DW-marshal-146-1-1` through `DW-marshal-146-1-9` in the marshal `deferred-work-ledger.md`. MARSHL-CAP-319 stays ready with the unmet Epic 146 remainder as `DW-marshal-146-1-10`.

- Verdict: PASS
