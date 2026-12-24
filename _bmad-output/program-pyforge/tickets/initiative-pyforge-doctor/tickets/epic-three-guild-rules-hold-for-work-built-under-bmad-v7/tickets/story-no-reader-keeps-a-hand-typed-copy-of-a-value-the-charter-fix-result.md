---
title: "no reader keeps a hand-typed copy of a value the Charter fixes"
ticket: 1
status: in-review
baseline_revision: "54b200ad"
deferred:
  - summary: "Four shipped literals hold the eight station names and more beside them, and the roster scan of doctor Story 89.1 does not read such a literal."
    evidence: >-
      2026-12-24, an `ast` pass over the tracked `*.py` files outside the test folders and `archive/`, for a literal that
      holds five or more station names. `src/platform/mcp_host/app.py:79` (`DEFAULT_STATIONS`, with `flags`),
      `src/shared/packages/pyforge-steward/src/pyforge/steward/estate_verify.py:59` (`DEFAULT_TIER`, with five more
      environments), `scripts/fleet_scan.py:2921` (`PROGRAM_DREAM`, a dict, with `presenton-pixi-image`) and
      `scripts/cap_citation_rewrite.py:84` (`OWNER_WORDS`, with seven more words). `git grep` for the four names finds
      one test file, `src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py`, and it does not compare
      the value with the roster. The pass also printed `src/shared/packages/pyforge-core/src/pyforge/core/exit_domains.py:33`,
      whose own test holds it to the roster, and a tuple of five stations at `scripts/fleet_scan.py:686`.
    location: src/platform/mcp_host/app.py:79
    severity: low
  - summary: "The mcp-host image copies django_pyforge without pyforge.core, and `mcp_host.app` cannot be imported without it."
    evidence: >-
      2026-12-24, found while deciding whether `django_pyforge/events/constants.py` may import core. The runtime stage of
      `src/platform/compose/mcp-host/Containerfile:18-28` copies the environment, `mcp_host`, `django_pyforge` and
      `django_marshal_portal`. The environment holds pyforge-core as an editable `.pth` naming the checkout's
      `src/shared/packages/pyforge-core/src`, a path the runtime stage does not copy. With those three packages copied to a
      scratch folder and the two `.pth` paths taken off `sys.path`, the `mcp-host` environment's Python raised
      `ModuleNotFoundError: No module named 'pyforge.core'` on `import mcp_host.app`; the import is
      `src/shared/packages/django-pyforge/src/django_pyforge/assertion/client.py:12`, reached from `mcp_auth.py:26`. The
      image itself was not built or run.
    location: src/platform/compose/mcp-host/Containerfile:21
    severity: medium
---

# 89.1 result

`T` is `src/shared/packages/pyforge-doctor/tests/meta/test_no_unheld_copy_of_a_roster_list.py`, the scan. It lives in Doctor's live-tree half. "The tree as it stood" is `54b200ad`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| a scan of tracked Python for a literal equal to a roster list fails on the tree as it stood and names each of the eight copies | `T:135` finds the copies in one file, `T:146` compares them with the table `KEPT` (`T:34`) | the first version of `T`, its table empty, before any other file changed: `pixi run --frozen -e pyforge-doctor python -m pytest T -q` | `1 failed`, exit 1, 59 findings, the eight copies among them |
| the same, with the finished scan | the same | a scratch script that gives `problems` the `*.py` files of `54b200ad`, once with an empty table and once with the finished one | empty table: exit 1, 59 findings, the eight among them. Finished table: exit 1, 10 findings, seven of the eight, `scripts/chain_currency_sweep_check.py:50`, marshal's `core/spec_deps.py:45` and doctor's fallback. The eighth, django-pyforge's `events/constants.py`, is a kept copy |
| it passes after | the readers listed below | `T` | `18 passed`, exit 0 |
| each copy that stays is held to the roster by a test that fails when the copy is changed | `KEPT`: 39 files, 55 copies | a scratch script that renames one name in each kept copy in turn, in memory, and runs the scan on that file; and `T:205` on a made-up file for each list | 55 changed, 0 not reported |
| doctor's fallback holds the roster's four guild Dreams | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:113`, held by its row in `KEPT` | the finished scan over `54b200ad` | `chain.py: KEPT names 1 of the roster's guild_dreams and the file holds 0`; no such line on this branch |
| the suites of each package touched exit 0 | doctor, steward, marshal | see Checks | five of the six exit 0; doctor's live-tree half exits 1 on the ticket-store lock |

### Where each reader takes the list

- From `docs/governance/guild-roster.json`: `scripts/coverage_gate.py`, `scripts/chain_currency_sweep_check.py`.
- From `pyforge.core.roster`: `scripts/worktree_sweep.py` and `docs-site/scripts/verify_claims.py`, which both already put core's `src/` on the path; steward's `frames.py`, `preflight_budget.py` and `workspace.py`; marshal's `dispatch_verify.py` and `core/spec_deps.py`.
- Kept in django-pyforge's `events/constants.py`: its `pyproject.toml` declares no dependency on pyforge-core, and the mcp-host image copies `django_pyforge` without core's source (`src/platform/compose/mcp-host/Containerfile:21`).

`chain_currency_sweep_check.py` and `core/spec_deps.py` were not among the eight. The first spells the names as `pyforge-<name>`, the second as one string joined by `|`.

`verify_claims.py --emit -` run in `pyforge-guild` with the old file and with the new one gave the same bytes (`cmp`, exit 0).

Marshal's `test_coverage_gate_slugs_match_the_script` read the literal out of `coverage_gate.py`. It now runs the script for its `STATIONS`.

### The other kept copies

- core's `roster.py`, the recorded copy;
- `chain.py`'s two fallbacks, for a roster that cannot be read;
- `scripts/bmad_v7_convert.py`, `bmad_v7_fold.py` (two copies) and `bmad_v7_verify.py`, the move tools the closure check set aside;
- 33 test files, where the list is the test's expected value or part of a roster written into a made-up tree. They stay typed, and the table holds them. Which of them could import core was not checked.

### What shapes the scan reads

The lists are the roster's top-level lists of two or more strings, eleven today. Each case below was tried with the station list in reverse order (`T:200`).

| Read | Not read |
| --- | --- |
| a tuple, a list, a set, a `frozenset({...})` | the list with one name missing |
| the keys of a dict | the list with one name more |
| one string split at run time on spaces or on commas | two halves joined with `+` |
| one string of names joined by `\|`, as in a pattern | `dict(name=...)` keywords |
| the names as `pyforge-<name>` | a list of pairs |
| the whole list with a second tuple added to it | the members of a class |

It reads files that git tracks and whose name ends in `.py`. It does not read other languages, or the two tracked Python scripts with no suffix, `scripts/bmad-loop-worktree` and `scripts/container-gates`; the scan's `problems`, called on the text of those two, returned nothing.

### What runs the scan

Doctor's live-tree job in `.github/workflows/pyforge-station-tests.yml` now fires on a change to any `*.py` file, and steward's trigger map declares that input. Before the declaration that test failed (exit 1), naming the scan.

## Checks

Each verdict is the command's exit code, in this worktree, on 2026-12-24. The red ones are first.

- `detectors-ci`: exit 1, on three rows. `ticket-trace`: steward Story 173.1's record does not name STEWRD-CAP-15; this branch changes no file of steward's initiative. `spec-surface` and `docs-currency`: below.
- `scripts-lib-test`: exit 1, 1 failed, 1753 passed, 3 skipped. The failed test runs `ticket-trace` and stops on the same steward line.
- `pyforge-doctor-live-test`: exit 1, 1 failed, 1679 passed. `test_live_sources_ticket_trace.py` failed with `timed out waiting for ticket store`; run alone it passed (1 passed, exit 0). The task's second step did not start; `test_check_speed_budget.py` run alone: 4 passed, exit 0.
- `pyforge-doctor-test`: exit 0, 3517 passed.
- `pyforge-steward-test` and `pyforge-steward-live-test`: exit 0 both.
- `pyforge-marshal-test` and `pyforge-marshal-live-test`: exit 0 both.
- `pyforge-core-test` and `pyforge-core-live-test`: exit 0 both. No file of core's changed.
- `pyforge-doctor-scripts-test` in `pyforge-ci`: exit 0, 2637 passed, 134 skipped.
- Steward's `test_station_tests_trigger_map.py`: exit 0, 69 passed.
- Herald's `test_verify_claims_emit.py`, `test_no_store_path_literals.py` and `test_one_generator.py`: exit 0, 56 passed, 28 skipped.
- `lint-types`: exit 0.

`spec-surface` names four files of this Story: `scripts/coverage_gate.py` for `coverage-gate-independence` (fail), and, as `drift-presumed` warnings, `scripts/chain_currency_sweep_check.py` and the scan for `pyforge-doctor`, and `preflight_budget.py` for `pyforge-core`. Its other lines name files this Story did not change.

`docs-currency` lists five authored pages for a file this Story changed: `docs/how-to/manage-worktrees-with-bmad.md`, `docs/how-to/recipe-testing-and-builds.md`, `docs/how-to/reconcile-spec-surface.md`, `docs/how-to/run-a-deferral-burn-down.md` and `docs/how-to/work-from-a-fresh-clone.md`. It also listed `docs/reference/github-workflows.md`, which is regenerated here (`docs-github-workflows -- --check` then exited 0), and `docs/reference/roadmap.md`, which is not.

Not run: the full `pr-preflight`; `src/platform/tests` (no file under `src/platform/` or `django-pyforge` changed); the rest of herald's suites; the workflow itself on GitHub.

## Review
