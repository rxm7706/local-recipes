---
title: "the TEA advisory runs the skill through a runner the operator names"
ticket: 1
status: done
deferred:
  - summary: >-
      Warden does not confine the TEA runner: it can write to the terminal and into warden's own output, and it can
      leave a process behind that writes to the project after the scan.
    evidence: >-
      The runner is started by `subprocess.run` at engines.py:449, called for the runner from engines.py:651, as
      warden's own user and with warden's environment less `WARDEN_OPTIONAL_SCANNERS` and
      `WARDEN_TEA_REVIEW_RUNNER`. Stand-in runners through `warden scan` on
      2026-12-24, with no session: one wrote a line holding a clean status into warden's standard output through
      /proc/<ppid>/fd/1 before the real report (exit 1); one wrote that line and killed warden (shell exit 137, that
      line alone on stdout); one wrote to /dev/tty while warden's stdout and stderr were on /dev/null, and the
      terminal received the text; one left a process that wrote a file into the project after warden had exited.
      Confinement would need the runner, and the processes it starts, to be kept from the terminal and from warden's
      output, to be unable to write to the scanned project, and to be ended when the run ends. This row names the gap
      and proposes no design.
    location: src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py:449
    severity: medium
---

# 40.1 result

WARDEN-REQ-51 and WARDEN-CAP-23: the TEA advisory runs the skill `bmad-tea-test-review` through the runner the operator names, and reports its result as an advisory.

In this file, `K/` is `src/shared/packages/pyforge-warden/src/pyforge/warden/` and `T/` is `src/shared/packages/pyforge-warden/tests/`. The Story was built in three rounds: the first ends at `8041c978`; the second answers the independent review that sent it back and ends at `6662010a`; the third answers the minor findings of the second review, which passed it. Line numbers into `K/tea_advisory.py` are those of the branch after the text change that followed the third review; all others are those of the third round.

## The runner's contract

The operator names a runner in the environment variable `WARDEN_TEA_REVIEW_RUNNER`. The scanner reads it when `WARDEN_OPTIONAL_SCANNERS` names `tea-test-review` and the scanned project's `_bmad/custom/config.toml` has a `[modules.tea]` table.

| Part | Contract |
| --- | --- |
| When | After the scan's verdict is composed and published. The next scan reads the project as the session left it. |
| Command | A command line, split into words as a POSIX shell splits them and run without a shell. The first word is an absolute path. The later words are not checked. |
| Arguments | The operator's own words, then `--skill bmad-tea-test-review --project-root <dir> --base refs/remotes/origin/main --json <file>`. `<dir>` is the absolute path of the scanned project's root. The runner runs that skill in that project, without prompting, on the test files changed in `<base>...HEAD`. |
| Working folder | An empty folder warden makes for the run and deletes after it, not the project. The runner enters the project itself and leaves it as it found it; warden does not check that it did. |
| Environment | Warden's own, credentials included, plus `NO_COLOR=1`, without `WARDEN_OPTIONAL_SCANNERS` and `WARDEN_TEA_REVIEW_RUNNER`. Standard input is empty. Standard output and standard error are discarded. |
| Output | One JSON object, UTF-8, at most 1,048,576 bytes, in `<file>`, a temporary file warden creates and deletes. A review holds `qualityScore` (a number from 0 to 100) and `recommendation` (a string), at least one of them, and `violations` (an object of severity to count). Nothing to review is `{"skipped": true, "reason": "<why>"}`. |
| Exit code | 0 or 1: the review was made, and 1 says it judged the tests poor. Another code: no review, whatever the file holds. |
| Time | 1800 seconds. Warden then kills the process it started, but not the processes that one started, so the runner bounds its own session. |

The shape and the two exit codes are what the scanner already read from the removed command (`K/tea_advisory.py` at `d0845972`). The findings reach the report as they did then: as counts by severity in the record's `summary`. The scanner does not read the removed command's `findings` list, and did not before.

The variable is the design's own choice, and so are the absolute path, the empty folder and the limits. The range 0 to 100 is the skill's own (`.agents/skills/bmad-tea-test-review/steps-c/step-03f-aggregate-scores.md`, line 170).

What the operator takes on: the scanned project steers the session, and its code runs there, with whatever that session can reach. The how-to's section 7 and the module's docstring say how, in the same words (third round, below).

The commit message of `4933c931` says the absolute first word keeps a runner from being looked up "in the scanned project". That overstates: a later word, as in `python -m my_runner`, was still looked up there. The message cannot change; the empty folder of the second round is what closes that case.

## Verification & AC Proof

### First round

"Before" is the four changed test modules of `8041c978` run against the sources of `d0845972`; "after" is the same command on the sources of `8041c978`. The first builder recorded `37 failed, 135 passed` and `172 passed`; the review got 35 failed. Repeated in the second round on a scratch copy of the whole tree (without `recipes/`) that is a git repository of its own: `37 failed, 135 passed`, exit 1, and `172 passed`, exit 0.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| The advisory comes from the named runner, with its score and findings | `K/engines.py:611` reads the setting, `:635` runs the command; `K/tea_advisory.py:283` | `T/unit/test_tea_advisory.py:894`, a stand-in runner through `warden scan` | before: `assert None == [{'tool': 'tea-test-review', 'score': 40, ...}]`; after: passed, with score 40, "Request Changes" and `violations(critical=0, high=2, low=0, medium=1)`; the exit code and the report's other keys equal those of the scan with the scanner off |
| With no runner named the report says so and names the setting | `K/engines.py:625`, `K/tea_advisory.py:283` | `T/unit/test_tea_advisory.py:953`, unset, empty and blank | before: the report held no advisory record; after: passed, reason "no runner is named: set WARDEN_TEA_REVIEW_RUNNER to a command that runs the skill bmad-tea-test-review" |
| The removed command is not run | `grep -n "shutil\|which("` over `K/engines.py` and `K/tea_advisory.py` prints nothing, exit 1 | `T/unit/test_tea_advisory.py:966`, a stand-in called `tea-test-review` on `PATH` and no runner named | before: the stand-in was started; after: passed, not started |
| A failing or malformed runner degrades to a skip record | `K/tea_advisory.py:324`, `:349` and the handler between them | `T/unit/test_tea_advisory.py:1046`: exit 2 with a verdict, exit 3, no output, prose, not UTF-8, not an object, an empty object; `:1017`: a command that does not exist, a file that is not executable | before: each failed; after: each passed, with the exit code and the other report keys equal to those of the scan with the scanner off |
| A slow runner degrades to a skip record | the budget at `K/engines.py:308` | `T/unit/test_tea_advisory.py:1056`, with the budget set to 1 second | before: failed; after: passed, "exceeded the 1.0s timeout" |
| A setting that is not an absolute path, or cannot be split, starts nothing | `K/engines.py:622`, `:630` | `T/unit/test_tea_advisory.py:982` and `:1001` | before: failed; after: passed |
| `--self-check` names what is missing and does not start the runner | `K/engines.py:1031` | `T/unit/test_cli_doctor.py:451`, the four cases of roster entry and runner | before: 4 failed; after: passed |
| The public contract holds the setting and the row | `contract.md` sections 5, 8.3, 9 and 10.1 | `T/meta/test_public_contract.py:723`, `T/meta/test_contract_surface.py:812` | before: failed; after: passed |
| No test starts a harness session | `T/conftest.py:417` clears both variables before each test | first builder: both suites run with stand-ins for `claude`, `codex`, `gemini`, `cursor-agent`, `copilot`, `devin`, `agy`, `opencode`, `aider`, `bmad-loop` and `tea-test-review` first on `PATH`, each writing a marker when started. Not repeated in the second round | suites exit 0; no marker |

`T/unit/test_tea_advisory.py:943`, a named runner is not started while the scanner is not enabled, passes before and after.

### Second round

"Red" is this round's `src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py` run against the sources of `8041c978` in a scratch copy: `43 failed, 51 passed`, exit 1. "Green" is the same file on this round's sources: `94 passed`, exit 0. The review's own probes were run on `8041c978` first; the waivers probe gave exit 0, `bypassed`, six suppressions, where the scan with the scanner off gave exit 1, `indeterminate`. In the third column, and in the paragraph after the table, a line number with no file is one of `src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py`.

| Review finding | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| 1. A runner that writes to the project changed the verdict | The plugin reads the roster at the point `around` and starts the runner at the point `after` (`K/tea_advisory.py:404`). The scan calls `after` at `K/cli.py:1786`, once `assemble_report` (`:1747`) has returned the frozen report and `:1776` has published its status; `:1791` fills `advisory` in a copy | `T/unit/test_tea_advisory.py:1113`, eight stand-ins through `warden scan`; each scan is compared with the scan with the scanner off: exit code and every report key but `advisory` | red: writing, deleting and breaking the waivers file, breaking the baseline file and deleting the project each changed the exit code; editing the manifest, deleting the manifest and deleting the roster did not, and failed on "the runner started before the verdict was published". Green: all eight pass |
| 1. The same for the fix planner, which copies the project's manifests into a pull request | `run_actuator` at `K/cli.py:1667`, before `:1747` | `:1148`, with `--fix-prs-dry-run` | red: the runner had started when the planner was called; green: it had not |
| 1. The advisory slot holds what it held | `K/tea_advisory.py:421` | `:1167`, `:1180`; `src/shared/packages/pyforge-warden/tests/meta/test_contract_surface.py` derives the record's keys | red, then green; TEA's record stays first in the list |
| 2. The runner's folder | `K/engines.py:650`; `--project-root` from `:648` | `:1206`: `python -m planted` and `/bin/sh planted.sh`, with both files planted in the project; `:913`: the arguments, and that the folder is empty, not in the project and gone afterwards; `:1236`: `scan .`; `:1222`: a runner that replaces its folder by a link to the project | red: the project's module and script ran; green: they did not, and the linked project keeps its files |
| 3. The two settings | `K/engines.py:316`, `:443` | `:1248`; the review's `nest.py` | red: both were in the runner's environment; green: neither is, and another variable of the operator's is. `nest.py` logged a start at depth 0 and none at depth 1 |
| 4. Numbers | `K/tea_advisory.py:344`, `:273` | `:1269`: a score of 401 digits, 101, -1 and `1e999`; `:1334`: eight counts that are not counts | red: the 401-digit score left no record at all; green: each score is a skip record that names the range, each count is `unknown` |
| 4. Strings | `K/tea_advisory.py:265` | `:1300`: escape sequences, control characters, a bidirectional mark and a lone surrogate in the recommendation, the reason and a severity, in both formats; `:1322`: 100,000 characters | red: the text report was lost; green: it is printed, and each string of the record is printable |
| 4. The file itself | `K/engines.py:368`, the limit at `:318` | `:1360`: a file just over the limit, a named pipe, a link to a device | red: the large file was read as a verdict, and with a pipe that no process opens the run was still waiting when it was stopped after 45 seconds; green: each is a skip record that says why |
| 4. A defect in the review | `K/tea_advisory.py:437` | `:1190` | red: no record; green: a skip record that names the exception's type |
| 5. The warning | the how-to's section at line 115; the module's docstring | read against `SKILL.md` | the same two sentences in both, in the second round's text; the third round replaced it |
| 6. The conftest fixture | `T/conftest.py:417` | `:1386`, run in a scratch copy with the fixture's two lines removed, and with its first line removed | exit 1 both times, that test the one that failed; exit 0 with the fixture |

Green in the red run too: `:1280` (scores 0, 100 and 85.5 are reported), `:1386` (the fixture was there) and `:86` (with no roster the scan exits 2 and starts no runner).

Nineteen reverts, each of one part of the second round, were run in a scratch copy with `src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py`: each exits 1. They cover the call moved back before the waivers are read and before the fix planner, the working folder, the relative root, the two settings together and one of them, the bounded read, the clean-up of the folder, the score range, the cleaning as a whole and its two halves, the cut, the counts, the record's place, the silent defect, the roster check and the fixture.

#### What the scan reads from the project, and how the list was made

A probe recorded each file the warden process opened or listed under a project that holds a file of each kind below, with the function that did it and whether the runner had started. In each case it had not.

| Input | Read by |
| --- | --- |
| The tree | `discovery.discover`, `hygiene.has_adjacent_python_source` |
| `[tool.pyforge-warden]` in `pyproject.toml` and `pixi.toml` | `config._read_table`, for `ConfigLoader.load` |
| `pyproject.toml`, `pixi.toml`, `environment.yml`, `recipe.yaml`, `meta.yaml` | the `extract` functions of `pyproject.py`, `pixi.py`, `environment_yml.py`, `recipe_v1.py` and `meta_v0.py` |
| `pixi.lock`, `conda-lock.yml` | `lockfiles.extract` |
| `requirements.txt`, `uv.lock` | `pypi_manifests.parse_pypi_manifest`, and osv-scanner |
| `go.mod`, `package-lock.json` | `native_lockfiles.scan_native_lockfile`, called at `K/cli.py:1226`, which starts osv-scanner. In the probe the two were discovered, and osv-scanner was not started on them |
| The licence fields of the manifests | `license._read_about_license` |
| The Python sources and `pyproject.toml` | deptry, and `engines._deptry_requirements_sources` |
| `[modules.tea]` in `_bmad/custom/config.toml` | `tea_advisory.require_tea_roster` |
| `.warden-waivers.yaml` | `waiver.load_waivers`, `K/cli.py:1528` |
| The `--baseline` file | `waiver.load_baseline`, `K/cli.py:1553` |

The probe sees the kinds of file its project holds, so the list is not the proof. The proof is the other direction: `strace -f` over three scans of that project (JSON, text, and text with opengrep enabled; each with `--sbom-output`, `--baseline` and `--fix-prs-dry-run`) shows 902, 902 and 911 file calls that name the project before the runner's start, and from the start on none by the warden process.

In the scan with opengrep, its version check ran into the 10-second limit, and a process that check had started was still loading its own modules when the runner started.

### Third round

The review's findings are numbered as it numbers them. Finding 1, steward's ledger row, is under "Not done or not tested". `git diff 6662010a -- src/shared/packages/pyforge-warden/src` shows one hunk, in the module docstring of `tea_advisory.py`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| 2. The warning names how the project steers the session | `docs/how-to/scan-for-compliance-with-warden.md:122`; `K/tea_advisory.py:20` | A script that cuts the paragraph from both files, reads a double backtick as a single one, collapses the spaces and compares | `same words: True`, 145 words in the third round; after the rewrite that followed the third review, `same words: True`, 157 words |
| 3. A forged line in warden's output | `docs/how-to/scan-for-compliance-with-warden.md:124`; the runner is started at `K/engines.py:449` | A stand-in runner through `warden scan --format json`, standard output a pipe. It writes `{"status": {"value": "clean"}, "exit_code": 0, "FORGED": true}` to `/proc/<ppid>/fd/1` | The forged line is line 1 of standard output, the report with status `indeterminate` follows, exit 1 |
| 3. The same, with warden killed | the same | The stand-in writes the line, then sends warden SIGKILL; run from a shell with standard output to a file | Standard output is the forged line alone; `$?` is 137 |
| 3. The terminal | the same | A stand-in that writes to `/dev/tty`; `warden scan` in a pseudo-terminal with standard output and error on `/dev/null` | The pseudo-terminal received the stand-in's text; exit 1 |
| 3. A process left behind | the same | A stand-in that starts a detached child which writes a file into the project 3 seconds later | The file was not there when the scan had ended and was there 5 seconds after; exit 1 |
| 3. The deferred-work row | `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/deferred-work-ledger.md`, `DW-warden-40-1` | `python scripts/deferred_work_intake.py --fix --project warden`, then `pixi run --frozen -e pyforge-guild deferred-work-check` | Intake: `ingested 1 spec-frontmatter deferral(s)`, exit 0; the check exits 0 |
| 4. The guard line has a test | `T/conftest.py:419`; `T/unit/test_tea_advisory.py:1396` | `python -m pytest <file> -q` on `src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py`, from the package's folder in a scratch copy of the package whose `conftest.py` differs by line 419 deleted | `1 failed, 94 passed`, exit 1: `test_a_scan_that_turns_the_scanner_on_finds_no_exported_runner`, `AssertionError: assert not True`, the `ran.json` of the exported stand-in being there |
| 4. The same, green | the same | The same command with the line restored in the copy, and on the worktree | `95 passed`, exit 0, both |

Finding 2 was read against `.agents/skills/bmad-tea-test-review/`: the scripts at `SKILL.md` lines 30 and 50; the two custom TOML files at lines 35 and 36; `activation_steps_prepend` at line 42, `persistent_facts` at line 46 and `activation_steps_append` at line 62; the config files at line 50; `on_complete` in the `On Complete` section of `steps-c/step-04-generate-report.md`, which runs it when the resolver succeeds; and the files read in `steps-c/step-01-load-context.md` and `step-02-discover-tests.md`. The second review named `activation_steps_prepend`, `persistent_facts` and the changed test files beside the scripts; the other items come from this reading. The sentence about what a runner's agent tool loads by itself says "may": no agent tool was run. The reading is not shown to give a complete list of what a project can do to a session.

### After the third review

The third independent review failed the warning on one point: it listed the project's files that steer the session
as if the list were whole, and it left out `_bmad/custom/rules.toml`, `_bmad/custom/rules.user.toml` and the
`bmod.toml` of a skill folder, which the skill's resolver also reads (`_bmad/scripts/config_utils.py`). The warning
now names those too, and says that the list is not complete and that every file of the project can steer the
session; the how-to and the docstring of `tea_advisory.py` carry the same words. The how-to's sentence on the exit
code said less than was shown: stand-in runners that signalled warden gave exit codes 130, 137 and 143, none gave 0,
and the page now says so. These two changes are text; the gates below ran before them, and after them
`src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py` was run again alone (95 passed) with `ruff check` and `ruff format --check` on
`tea_advisory.py` (both exit 0).

### Gates of the third round

The red one first. Each was run with the third round's code and how-to committed, with `TMPDIR` in the lane's scratch folder. The lead's two later text commits to the how-to and the docstring came after these runs.

| Command | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 2: seven pages, the seven the second round's text below describes |
| `pixi run --frozen -e pyforge-warden pyforge-warden-test` | 0: 2,430 and 264 passed |
| `pixi run --frozen -e pyforge-warden pyforge-warden-live-test` | 0: 151 passed |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-guild deferred-work-check` | 0 |
| `pixi run --frozen -e pyforge-guild governance-currency` | 0 |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0: 69 passed |

`detectors-ci`, `spec_surface_check.py` and `pr-preflight` were not run in this round.

The seven pages are `docs/reference/roadmap.md`, `docs/how-to/driving-a-pyforge-station-backlog.md`, `docs/how-to/presentation-deck.md`, `docs/reference/story-spec-flag-block.md`, `docs/explanation/one-chain-lock-and-mop.md`, `docs/explanation/pyforge-estate-overview.md` and `docs/explanation/the-tier-model-and-data-flow.md`. The roadmap is generated from the plan statuses among other things and was not regenerated. The `sources:` of the other six name none of the files `git diff --name-only 6662010a` lists. The warden how-to, which this round changed, is not among the seven.

### Gates of the second round

The red ones first. All were run in the second round; the last run of each is on the sources of its last code commit.

| Command | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-guild detectors-ci` | 1: `spec-surface`, for 13 files under `src/shared/packages/pyforge-warden/` that have no reconcile line yet, and `docs-currency` |
| `pixi run --frozen -e pyforge-warden pyforge-warden-test`, first run | 1: `src/shared/packages/pyforge-warden/tests/unit/test_sast_opengrep.py::test_each_estate_rule_trips_its_fixture_through_warden_scan[eval-exec]` failed and 2,428 passed |
| The same command, after the change below | 0: 2,429 and 264 passed |
| `pixi run --frozen -e pyforge-warden pyforge-warden-live-test` | 0: 151 passed |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0: 69 passed |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |

The opengrep test is the one that failed once in the first round too, where the cause was not established. In this round the load average was near 40, `opengrep --version` took 9.2 seconds, and warden gives a version check 10. With that limit set to 0.2 seconds the test failed in the same way, and with the fixture `slow_start_allowed` (`T/unit/test_sast_opengrep.py:551`), which sets it to 120, it passed.

`docs-currency` names seven pages. `docs/reference/roadmap.md` is generated from, among other things, the plan statuses of the tickets, and this Story is one of them; it was not regenerated. The `sources:` of the other six name no file this branch changed: `docs/how-to/driving-a-pyforge-station-backlog.md`, `docs/how-to/presentation-deck.md`, `docs/reference/story-spec-flag-block.md`, `docs/explanation/one-chain-lock-and-mop.md`, `docs/explanation/pyforge-estate-overview.md` and `docs/explanation/the-tier-model-and-data-flow.md`.

### Not done or not tested

- The part of the `verify` line about steward's ledger is open. The row that records this gap, `DW-steward-173-2-1`, is on the branch `w46-steward` and not on this one (`git grep DW-steward-173-2-1 8041c978 -- _bmad-output docs` prints nothing, exit 1); the lead resolves it when the branches are merged.
- The skill was not run, and no runner that starts a session was written or tried. That a harness can meet the contract is not shown, nor what a harness loads from the project by itself once it works there.
- Warden does not confine the runner (`DW-warden-40-1`). The session can write to the terminal and into warden's own output, so with this advisory on the scan's verdict is its exit code, and its printed report is not to be trusted on its own. In the third round a stand-in's forged `clean` line stood in warden's standard output in two cases: ahead of the real report with exit code 1, and alone with exit code 137. A stand-in that opened `/dev/tty` wrote to the pseudo-terminal the scan ran in, so the cleaning covers what the runner returns and not what it writes there itself.
- Whether a session can change warden's exit code by another route, such as by changing warden's installed files or its memory, was not tested.
- A process the runner leaves behind can go on writing to the project after the scan: a stand-in's child did so in the third round. The kill at the time limit was tried by hand in the first round: the child of a stopped stand-in went on to write its marker.
- `--open-fix-prs` was not run; the order was tested with `--fix-prs-dry-run`.
- The 1800-second budget was tested at 1 second.
- The tests ran on Linux.
- A verdict with `promptOnly` is read as `skipped`, as before; no test covers it.
- `capabilities-pyforge-warden.md` keeps the capability's former text, which names the removed command and `--agent claude`; that file changes through `bmad-agent-po`.
- The report schema's description of `advisory` says "null unless one actually ran". With no runner named the slot holds a skip record. The schema is frozen at 1.1.0 and was left as it is.

## Review

First independent review, 2026-12-24, by a session that had not built the Story, read-only, on `8041c978`: FAIL, on one major finding with security weight. A runner could change the scan's verdict by writing into the scanned project, since warden read the waivers and the baseline after the runner had run; a runner named by a relative module or script name loaded a file of that name from the project; the runner inherited the two settings that started it; and what it returned was neither bounded nor cleaned.

Verdict: FAIL

Second independent review, 2026-12-24, by another session, read-only, on `6662010a`: PASS, with four minor findings. It traced the scan and found no read of the project after the runner starts, the fix planner running before the runner, and the exit code unchanged by stand-in runners that wrote or deleted project files; signals sent to warden gave exit codes 130, 143 and 137, never 0. Its findings: the part of the `verify` line about steward's ledger row was open; the warning named scripts alone among the ways the project steers the session; a stand-in wrote a forged status line into warden's own output through `/proc/<ppid>/fd/1`, which the record did not say; and one line of the test fixture had no test.

Third independent review, 2026-12-24, by another session, read-only, on `8e5be73b`: FAIL, on one point of the warning's text. It listed the project's files that steer the session as if the list were whole and left out the two rules files under `_bmad/custom/` and the `bmod.toml` of a skill folder. It found no behaviour of the scanner changed, the new fixture test red with its line deleted, and the row `DW-warden-40-1` true.

Verdict: FAIL

Fourth independent review, 2026-12-24, by another session, read-only, on `68f14c93`: PASS, with four minor findings, all on text. Three sentences of this file had been made untrue by the text commits that followed the third round, and the how-to's sentence that a review's writes never change the exit code did not say that a project holding warden's own installed files was not tested; `eeec3fd4` corrects the three and adds that clause. The review found the commit it read to change text only, the two copies of the warning to carry the same words, each example the warning names to be true of the skill's resolver, and no sentence left that claims a whole list.

Steward's ledger row `DW-steward-173-2-1` closed in the commit that added this section, as already fixed by this Story.

Verdict: PASS
