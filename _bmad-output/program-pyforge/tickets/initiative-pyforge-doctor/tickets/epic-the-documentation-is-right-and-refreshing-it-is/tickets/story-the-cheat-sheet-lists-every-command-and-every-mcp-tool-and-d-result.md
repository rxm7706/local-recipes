---
title: "The cheat sheet lists every command and every MCP tool, and doctor's kill switch takes --format and --json"
ticket: 7
status: built
baseline_revision: "3609c0951"
---

# 30.7 result

DOCTOR-CAP-84. `D` is `src/shared/packages/pyforge-doctor/src/pyforge/doctor/`; `K` is
`src/shared/packages/pyforge-doctor/tests/unit/test_flag_kill_switch.py`; `G` is `scripts/docs_station_cli.py`; `GT` is
`tests/scripts/test_docs_station_cli.py`; `C` is `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`.
The kill switch is `066438394`, the generator and its page `0efe3b142`, and `5d5759b1b` re-anchors the `pyforge-doctor`
0.1.9 skill in place, as `main` moved; the citations below are at `5d5759b1b`.

`doctor flags kill-switch` takes `--json` (`D/__main__.py:339`), and doctor's `align_json_options` call
(`D/__main__.py:345`) gives it `--format text|json`. Under JSON it prints one object of what its result line prints,
`flag`, `path`, `previous`, `new` and `reason` (`D/__main__.py:936`–`:945`). Each of its five refusals goes through one
local `refuse` (`D/__main__.py:902`), which under JSON writes `{"tool": "doctor", "error": "KillSwitchRefused",
"message": <the text line>}` as one line on stderr, still exit 2. With neither flag the text is unchanged. Its row
leaves `tests/scripts/fixtures/command_output/known-gaps.txt`, which now holds only its header comment.

The generator walks each station console script with `pyforge.core.cli_tree` in a fresh child process (`walk_tree`,
`G:201`) and writes one table row per command, giving its help line and long options (`_command_rows`, `G:215`), before
the script's `--help` block. A script the walker refuses gets a note instead of a table (`render`, `G:678`). It then
writes an MCP section read from source without starting a server (`mcp_inventory`, `G:601`; `_mcp_section`, `G:640`).
That section covers:

- each platform-host face in `DEFAULT_STATIONS` order, with its tools read in every form the tree uses: a decorated
  function, with a name constant local or imported, a start/get pair, and a builder that is imported or local
  (`_decorated_tools`, `G:382`; `_face_tools`, `G:424`; `_face_builders`, `G:470`);
- the command each start tool runs, from `STATION_VERBS` (`_station_verb_runs`, `G:528`);
- the faces the mcp-host sidecar serves for real (its `INSTALLED_APPS`);
- the stdio servers: `marshal-mcp`, and the manifest's `conda-forge-expert` (`_stdio_servers`, `G:570`).

The live tree yields 11 servers and 92 tools. The conda-forge-expert server is listed as a manifest stdio server, not
under mason, because the manifest is what declares it. `docs/explanation/mcp-server-architecture.md` § 5 points at the
section.

The red: the six new kill-switch cases (`K:262`, `K:292`, each with both spellings and, for refusals, both causes) ran
against the source before the change, and all six failed: `--json` was an unrecognised argument. The eight new
generator cases (`GT:280`–`GT:548`) ran against the generator before the change, and all eight failed: no command
table, no `walk_tree` and no `mcp_inventory`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Every walked command is a row; a script with no subcommand is one row; an unwalkable script is a note | `G:201`, `G:215`, `G:678` | `GT:280`, `GT:306`, `GT:322`, `GT:339` (the walker refuses: None), `GT:347` (it walks in a child with the help environment) | passed |
| Each tool form is read from source | `G:382`, `G:393`, `G:424`, `G:470`, `G:528`, `G:570`, `G:601` | `GT:477` (a decorated function, a name constant, an imported constant, a start/get pair, an imported builder, a `STATION_VERBS` row, the sidecar, both stdio kinds) | passed |
| The MCP section renders from the inventory | `G:640` | `GT:520` | passed |
| The live tree names the 11 servers and their 92 tools | `G:601` | `GT:548` (each server's tool count, seven start-tool commands, `start_scan` and `start_audit` exactly) | passed |
| The page regenerates | `docs/reference/station-cheat-sheet.md` | `pixi run --frozen -e pyforge-guild docs-station-cli`, then `python scripts/docs_station_cli.py --check` | exit 0, then exit 0 (no change on a second run) |
| Kill switch under JSON: one object with named keys; text unchanged | `D/__main__.py:339`, `:345`, `:936`–`:945` | `K:262` (both spellings; pins the text line exactly) | passed |
| A kill-switch refusal under JSON is one JSON line on stderr; text unchanged | `D/__main__.py:902` | `K:292` (missing flag, missing file; both spellings) | passed |
| The known-gaps list is empty; the contract names both flags | `tests/scripts/fixtures/command_output/known-gaps.txt` (header only); `C:130`, `C:131` | `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_station_command_trees.py tests/scripts/test_json_output_spellings.py tests/scripts/test_docs_station_cli.py` | exit 0: 47 passed |
| docs-currency | the five pages citing a changed file, re-verified in `e35bf5933` (the doctor how-to's kill-switch tip names the JSON output) | `pixi run --frozen -e pyforge-guild docs-currency-check` | only the roadmap is stale; it is regenerated with this result |
| Doctor's suites | — | `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`; `pyforge-doctor-live-test` | exit 0: 3680 passed; the live half's two skill-anchor cases pass after `5d5759b1b` (7 passed), and the epic-status case reads Epic 30 `done` against this Story until it is `done` |
| The generator's lanes | — | `pixi run --frozen -e pyforge-guild docs-gen-test`; `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` | exit 0: 106 passed; exit 0: 2737 passed, 127 skipped |
| Types | — | `pixi run --frozen -e pyforge-foundry-full mypy` | exit 0 |
| Spec surface | the six scoped stamps of `7b983c154` (doctor, pyforge-core, marshal, scribe, steward, unifying-strategy; marshal's with `--accept pixi.toml`, a task description) | `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-surface` | exit 0: no drift |
