---
title: "The cheat sheet lists every command and every MCP tool, and doctor's kill switch takes --format and --json"
ticket: 7
status: done
baseline_revision: "3609c0951"
---

# 30.7 result

DOCTOR-CAP-84. `D` is `src/shared/packages/pyforge-doctor/src/pyforge/doctor/`; `K` is
`src/shared/packages/pyforge-doctor/tests/unit/test_flag_kill_switch.py`; `G` is `scripts/docs_station_cli.py`; `GT` is
`tests/scripts/test_docs_station_cli.py`; `C` is `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`.
The kill switch is `066438394`, the generator and its page `0efe3b142`, and `5d5759b1b` re-anchors the `pyforge-doctor`
0.1.9 skill in place, as `main` moved. The review fix is `8130c2a92`; the citations below are at `8130c2a92`.

`doctor flags kill-switch` takes `--json` (`D/__main__.py:339`), and doctor's `align_json_options` call
(`D/__main__.py:345`) gives it `--format text|json`. Under JSON it prints one object of what its result line prints,
`flag`, `path`, `previous`, `new` and `reason` (`D/__main__.py:936`–`:945`). Each of its five refusals goes through one
local `refuse` (`D/__main__.py:902`), which under JSON writes `{"tool": "doctor", "error": "KillSwitchRefused",
"message": <the text line>}` as one line on stderr, still exit 2. With neither flag the text is unchanged. Its row
leaves `tests/scripts/fixtures/command_output/known-gaps.txt`, which now holds only its header comment.

The generator walks each station console script with `pyforge.core.cli_tree` in a fresh child process (`walk_tree`,
`G:201`) and writes one table row per command, giving its help line and long options (`_command_rows`, `G:215`), before
the script's `--help` block. A script the walker refuses gets a note instead of a table (`render`, `G:786`). It then
writes an MCP section read from source without starting a server (`mcp_inventory`, `G:697`; `_mcp_section`, `G:739`).
That section covers:

- each platform-host face in `DEFAULT_STATIONS` order, with its tools read in every form the tree uses: a decorated
  function, with a name constant local or imported, a start/get pair, and a builder that is imported or local
  (`_decorated_tools`, `G:387`; `_face_tools`, `G:434`; `_face_builders`, `G:487`), each described by its docstring's
  first paragraph (`_summary`, `G:363`);
- what it saw but could not list: a face whose builder it cannot read is a note in place of a table (`G:713`), and a
  tool named at run time or an `add_tool` call is a note under the table (`G:387`, `G:449`);
- the command each start tool runs, from `STATION_VERBS` (`_station_verb_runs`, `G:603`): a lookup in a module dict
  reads as each of its commands (`_dict_values`, `G:587`), and a path helper as the path it builds (`_helper_text`,
  `G:540`);
- the faces the mcp-host sidecar serves for real: a portal's `mcp_asgi_app` whose package its `INSTALLED_APPS` lists
  (`G:721`), today `marshal` only;
- the stdio servers: `marshal-mcp`, and the manifest's `conda_forge_server` (`_stdio_servers`, `G:666`).

The live tree yields 11 servers and 92 tools. The `conda_forge_server` server is listed as a manifest stdio server, not
under mason, because the manifest is what declares it. `docs/explanation/mcp-server-architecture.md` § 5 points at the
section.

The red: the six new kill-switch cases (`K:262`, `K:292`, each with both spellings and, for refusals, both causes) ran
against the source before the change, and all six failed: `--json` was an unrecognised argument. The eight new
generator cases (`GT:280`–`GT:547`, and the live-tree case) ran against the generator before the change, and all eight
failed: no command table, no `walk_tree` and no `mcp_inventory`. The review fix's four cases (`GT:496`, `GT:547`,
`GT:583`, `GT:598`) ran against the generator at `5457ac39c`, and all four failed.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Every walked command is a row; a script with no subcommand is one row; an unwalkable script is a note | `G:201`, `G:215`, `G:786` | `GT:280`, `GT:306`, `GT:322`, `GT:339` (the walker refuses: None), `GT:347` (it walks in a child with the help environment) | passed |
| Each tool form is read from source; what is not read is said | `G:387`, `G:403`, `G:434`, `G:487`, `G:603`, `G:666`, `G:697` | `GT:496` (a decorated function, a name constant, an imported constant, a start/get pair, an imported builder, a `STATION_VERBS` row, the sidecar, both stdio kinds, a face with no builder, a run-time name, an `add_tool` call, a wrapped docstring) | passed |
| A start tool's command: a dict lookup, a path helper | `G:540`, `G:587`, `G:603` | `GT:583` | passed |
| The MCP section renders from the inventory | `G:739` | `GT:547` (the sidecar names `alpha`, the two notes) | passed |
| The live tree names the 11 servers and their 92 tools | `G:697` | `GT:598` (every face's and `marshal-mcp`'s tools by name, `conda_forge_server`'s 46 counted; no note; the sidecar serves `marshal` only; all seven start-tool commands exactly) | passed |
| The page regenerates | `docs/reference/station-cheat-sheet.md` | `pixi run --frozen -e pyforge-guild docs-station-cli`, then `python scripts/docs_station_cli.py --check` | exit 0, then exit 0 (no change on a second run) |
| Kill switch under JSON: one object with named keys; text unchanged | `D/__main__.py:339`, `:345`, `:936`–`:945` | `K:262` (both spellings; pins the text line exactly) | passed |
| A kill-switch refusal under JSON is one JSON line on stderr; text unchanged | `D/__main__.py:902` | `K:292` (missing flag, missing file; both spellings) | passed |
| The known-gaps list is empty; the contract names both flags | `tests/scripts/fixtures/command_output/known-gaps.txt` (header only); `C:130`, `C:131` | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py tests/scripts/test_json_output_spellings.py tests/scripts/test_docs_station_cli.py` | exit 0: 48 passed |
| docs-currency | the five pages citing a changed file, re-verified in `e35bf5933` (the doctor how-to's kill-switch tip names the JSON output); the roadmap regenerated in `b87c6bce3` | `pixi run --frozen -e pyforge-guild docs-currency-check` | exit 0 |
| Doctor's suites | — | `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`; `pyforge-doctor-live-test` | exit 0: 3680 passed; the live half's two skill-anchor cases pass after `5d5759b1b` (7 passed), and the epic-status case reads Epic 30 `done` against this Story until it is `done` |
| The generator's lanes | — | `pixi run --frozen -e pyforge-guild docs-gen-test`; `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` | exit 0: 107 passed; exit 0: 2737 passed, 127 skipped |
| Types | — | `pixi run --frozen -e pyforge-foundry-full mypy` | exit 0 |
| Spec surface | the six scoped stamps of `7b983c154` (doctor, pyforge-core, marshal, scribe, steward, unifying-strategy; marshal's with `--accept pixi.toml`, a task description), and doctor's of `eb4764dd3` for the five re-verified pages | `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-surface` | exit 0: no drift |

## Review

Review 1, in a separate session, failed the Story on two medium findings. Seventeen revert-to-red mutations, run on
copies, were all caught: five on the kill switch and ten on the generator, plus two baselines. The command tables
matched an independent `--help` walk for all seven argparse stations and herald by hand. The 11 servers and 92 tools
matched an independent search. The kill switch's text output was byte-identical to `3609c0951`'s on success and on
two refusals.

| Finding | Severity | Answer |
| --- | --- | --- |
| `docs-currency` exited 2: the roadmap was not regenerated, though this file said it was | medium | Fixed: `b87c6bce3`; `docs-currency-check` exits 0 |
| The page said the sidecar serves `flags` for real; it takes only portal `mcp_asgi_app` faces, so `flags` is a stub there, and the fixture pinned the wrong claim | medium | Fixed: a face is sidecar-real only when it comes from a portal's `mcp_asgi_app` and its package is installed (`G:487`, `G:721`); the fixture now installs `alpha`'s portal and expects `alpha`, not `flags` (`GT:496`, `GT:547`); the live test pins `marshal` alone (`GT:598`); red first |
| `start_duty` read `steward <STEWARD_DUTIES[target]>`, and `start_build` `mason recipe build <target>`, not `recipes/<target>` | low | Fixed: `_dict_values` and `_helper_text` (`G:587`, `G:540`); `GT:583` and the live test pin all seven commands; red first |
| A face with no readable builder, an `add_tool` call and a tool named at run time vanished with no note | low | Fixed: a note in place of the table, and a note under it (`G:713`, `G:387`, `G:449`); the live test fails on any note, so a face tool added in an unread form reds it. A stdio server is read for its decorated tools only, and a tool reached only through an attribute call (`helpers.attach(server)`) is not followed; nothing in the tree registers either |
| The live test said a tool that comes or goes reds it, but named few tools | low | Fixed: it names every face's and `marshal-mcp`'s tools and counts `conda_forge_server`'s 46, as its docstring now says |
| Tool descriptions were cut mid-sentence at a wrapped docstring's first line | low | Fixed: the first paragraph, joined (`_summary`, `G:363`) |
| The section said every face's start tool runs a `STATION_VERBS` row; atlas's does not | info | Fixed: "where a face's start tool runs a row … that command is named beside it" |
| This file named the manifest server `conda-forge-expert` | info | Fixed: `conda_forge_server` |
| Three refusal paths are untested under JSON; a usage error stays plain text | info | Left as it is: all five go through one `refuse` (`D/__main__.py:902`) whose only branch is `args.json`, and a usage error is argparse's, not a refusal, as the contract says |

Review 2, in a separate session, passed the Story. Eleven revert-to-red mutations of the fix, run on copies, were all
caught; the four new cases fail against the generator at `5457ac39c`.

| Finding | Severity | Answer |
| --- | --- | --- |
| A stdio server's tool named at run time or added by `add_tool` is dropped with no note; the live test's docstring and this file's Review row claimed that for every server | low | The claim is narrowed to faces, in the docstring (`GT:599`) and the Review row above; nothing in the tree registers a stdio tool that way |
| This file cited `render` at `G:678` and said 47 passed | low | Fixed: `G:786`, 48 passed |
| A `DEFAULT_STATIONS` station with no portal face at all would read "could not be read" though it has no builder | info | Left as it is: every live station has a builder, and the live test fails on that note |
| `_station_verb_runs` would raise on a `StationVerb` whose fifth argument is not a local function name | info | Left as it is: every row of the table names a local function, and the page's generator runs in `docs-currency` and the generator tests, which would go red |
