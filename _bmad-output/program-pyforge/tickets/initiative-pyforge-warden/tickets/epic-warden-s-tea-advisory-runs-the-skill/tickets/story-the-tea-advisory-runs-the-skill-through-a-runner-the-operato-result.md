---
title: "the TEA advisory runs the skill through a runner the operator names"
ticket: 1
status: in-review
---

# 40.1 result

WARDEN-REQ-51 and WARDEN-CAP-23: the TEA advisory runs the skill `bmad-tea-test-review` through the runner the operator names, and reports its result as an advisory.

In this file, `K/` is `src/shared/packages/pyforge-warden/src/pyforge/warden/` and `T/` is `src/shared/packages/pyforge-warden/tests/`. "Before" is the four changed test modules run against the sources of `d0845972`: `37 failed, 135 passed`, exit 1. "After" is the same command on this Story's sources: `172 passed`, exit 0. The command is `pixi run --frozen -e pyforge-warden python -m pytest T/unit/test_tea_advisory.py T/unit/test_cli_doctor.py T/meta/test_public_contract.py T/meta/test_contract_surface.py -q`.

## The runner's contract

The operator names a runner in the environment variable `WARDEN_TEA_REVIEW_RUNNER`. The scanner reads it when `WARDEN_OPTIONAL_SCANNERS` names `tea-test-review` and the scanned project's `_bmad/custom/config.toml` has a `[modules.tea]` table.

| Part | Contract |
| --- | --- |
| Command | A command line, split into words as a POSIX shell splits them and run without a shell. The first word is an absolute path. |
| Arguments | The operator's own words, then `--skill bmad-tea-test-review --base refs/remotes/origin/main --json <file>`. The runner runs that skill, without prompting, on the test files changed in `<base>...HEAD`. |
| Working folder | The root of the scanned project. The runner leaves the project as it found it; warden does not check that it did. |
| Environment | Warden's own, credentials included, plus `NO_COLOR=1`. Standard input is empty. Standard output and standard error are discarded. |
| Output | One JSON object, UTF-8, in `<file>`, a temporary file warden creates and deletes. A review holds `qualityScore` (a number) and `recommendation` (a string), at least one of them, and `violations` (an object of severity to count). Nothing to review is `{"skipped": true, "reason": "<why>"}`. |
| Exit code | 0 or 1: the review was made, and 1 says it judged the tests poor. Another code: no review, whatever the file holds. |
| Time | 1800 seconds. Warden then kills the process it started, but not the processes that one started, so the runner bounds its own session. |

The shape and the two exit codes are what the scanner already read from the removed command (`K/tea_advisory.py` at `d0845972`). The findings reach the report as they did then: as counts by severity in the record's `summary`. The scanner does not read the removed command's `findings` list, and did not before.

The variable is the design's own choice, and so is the absolute path. A bare word would be looked up on `PATH` and a relative path in the scanned project, so warden would run what it found there.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| The advisory comes from the named runner, with its score and findings | `K/engines.py:571` reads the setting, `:594` runs the command; `K/tea_advisory.py:195` | `T/unit/test_tea_advisory.py:878`, a stand-in runner through `warden scan` | before: `assert None == [{'tool': 'tea-test-review', 'score': 40, ...}]`, because the scanner looked for `tea-test-review` on `PATH`; after: passed, with score 40, "Request Changes" and `violations(critical=0, high=2, low=0, medium=1)`; the exit code and the report's other keys equal those of the scan with the scanner off |
| The runner gets the skill, the base and a file, in the scanned project | `K/engines.py:594` | `T/unit/test_tea_advisory.py:897` | before: the stand-in did not start; after: passed |
| With no runner named the report says so and names the setting | `K/engines.py:584`, `K/tea_advisory.py:230` | `T/unit/test_tea_advisory.py:931`, unset, empty and blank | before: the report held no advisory record; after: passed, reason "no runner is named: set WARDEN_TEA_REVIEW_RUNNER to a command that runs the skill bmad-tea-test-review" |
| The removed command is not run | `K/engines.py` and `K/tea_advisory.py` no longer look up a command: `grep -n "shutil\|which("` over both prints nothing, exit 1 | `T/unit/test_tea_advisory.py:944`, a stand-in called `tea-test-review` on `PATH` and no runner named | before: the stand-in was started; after: passed, not started |
| A failing or malformed runner degrades to a skip record | `K/tea_advisory.py:246`, `:267` and the handler between them | `T/unit/test_tea_advisory.py:1025`: exit 2 with a verdict, exit 3, no output, prose, not UTF-8, not an object, an empty object; `:996`: a command that does not exist, a file that is not executable | before: each failed; after: each passed, with the exit code and the other report keys equal to those of the scan with the scanner off |
| A slow runner degrades to a skip record | the budget at `K/engines.py:307` | `T/unit/test_tea_advisory.py:1035`, with the budget set to 1 second | before: failed; after: passed, "exceeded the 1.0s timeout" |
| A setting that is not an absolute path, or cannot be split, starts nothing | `K/engines.py:581`, `:589` | `T/unit/test_tea_advisory.py:960` and `:980` | before: failed; after: passed |
| `--self-check` names what is missing and does not start the runner | `K/engines.py:981` | `T/unit/test_cli_doctor.py:451`, the four cases of roster entry and runner | before: 4 failed; after: passed |
| The public contract holds the setting and the new row | `contract.md` sections 5, 8.3, 9 and 10.1 | `T/meta/test_public_contract.py:723`, `T/meta/test_contract_surface.py:810` | before: failed; after: passed |
| No test starts a harness session | `T/conftest.py:417` clears both variables before each test | both suites run with stand-ins for `claude`, `codex`, `gemini`, `cursor-agent`, `copilot`, `devin`, `agy`, `opencode`, `aider`, `bmad-loop` and `tea-test-review` first on `PATH`, each writing a marker when started | suites exit 0; no marker |
| An operator's own exported runner does not reach the unit tests | `T/conftest.py:417` | `T/unit` run with both variables exported and a runner that writes a marker, with the fixture off and then on | off: 80 failed, marker written; on: 2,095 passed, no marker |
| The how-to says how to name a runner | `docs/how-to/scan-for-compliance-with-warden.md:115` | the page's command run with a stand-in runner | exit 0; the advisory record the page shows |

One test of the new group passes before and after: `T/unit/test_tea_advisory.py:921`, a named runner is not started while the scanner is not enabled.

Three changes to the sources were tried and undone, each with `T/unit/test_tea_advisory.py`: without the absolute-path check, 2 failed; without the check for an empty verdict, 1 failed; without the exit-code check, 5 failed.

An earlier run with the fixture on had one failure, `T/unit/test_sast_opengrep.py::test_each_estate_rule_trips_its_fixture_through_warden_scan[eval-exec]`, at a load average near 40. That module passed when run alone (33 passed) and in the repeat of the whole run. The cause was not established.

The kill at the time limit was tried by hand with a stand-in that starts a child process: the scan reported the timeout and the child went on to write its marker.

Gates, the red one first:

| Command | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-guild detectors-ci` | 1: `spec-surface` (11 files of this Story, no reconcile line yet) and `docs-currency` |
| `pixi run --frozen -e pyforge-warden pyforge-warden-test` | 0: 2,386 and 264 passed |
| `pixi run --frozen -e pyforge-warden pyforge-warden-live-test` | 0: 151 passed |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0: 69 passed |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |

`docs-currency` names seven pages: `docs/reference/roadmap.md`, `docs/how-to/driving-a-pyforge-station-backlog.md`, `docs/how-to/presentation-deck.md`, `docs/reference/story-spec-flag-block.md`, `docs/explanation/one-chain-lock-and-mop.md`, `docs/explanation/pyforge-estate-overview.md` and `docs/explanation/the-tier-model-and-data-flow.md`. The `sources:` of the last six name no file this Story changed. The first is generated, and its cause was not looked into.

Not done or not tested:

- The skill was not run, and no runner that starts a session was written or tried. That a harness can meet the contract is not shown.
- The 1800-second budget was tested at 1 second.
- The tests ran on Linux.
- A verdict with `promptOnly` is read as `skipped`, as before; no test covers it.
- The row in steward's ledger that records this gap is not on this branch, so the `verify` line's part about it is not met here.
- `capabilities-pyforge-warden.md` keeps the capability's former text, which names the removed command and `--agent claude`; that file changes through `bmad-agent-po`.
- The report schema's description of `advisory` says "null unless one actually ran". With no runner named the slot now holds a skip record. The schema is frozen at 1.1.0 and was left as it is.

## Review
