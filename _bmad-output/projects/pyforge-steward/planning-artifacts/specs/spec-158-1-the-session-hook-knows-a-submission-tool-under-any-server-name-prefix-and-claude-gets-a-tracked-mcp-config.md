---
title: '158.1: the session hook knows a submission tool under any server-name prefix, and one meta-test holds every MCP config to one rule'
type: 'feature'
created: '2026-11-30'
status: 'draft'
story: 158-1-the-session-hook-knows-a-submission-tool-under-any-server-name-prefix-and-claude-gets-a-tracked-mcp-config
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.claude/hooks/pre-shell.py'
  - '.claude/settings.json'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'docs/governance/guild-roster.json'
  - 'AGENTS.md'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_cursor_mcp_config.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - '.github/workflows/pyforge-station-tests.yml'
  - 'docs/reference/github-workflows.md'
  - 'docs/how-to/configure-your-coding-agent.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-1-the-session-hook-knows-a-submission-tool-under-any-server-name-prefix-and-claude-gets-a-tracked-mcp-config.md'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The hook's MCP rule reads one spelling of one server name. `match_outward_mcp_submission` (`.claude/hooks/pre-shell.py:2265-2276`) denies only the three exact names in `_MCP_OUTWARD_TOOLS` (`:1706-1712`), `mcp__conda_forge_server__<tool>`. `_mcp_full_name` (`:117-131`) also reads Cursor's `MCP:<tool>` and a bare tool name beside `mcp_server_name`, and nothing else. A server registered under a prefix passes: a Claude plugin's server is named `mcp__plugin_<plugin>_<server>__<tool>` (this session's own tool list carries `mcp__plugin_pdf-viewer_pdf__display_pdf`). So does another harness's spelling: Gemini CLI names MCP tools `mcp_<server>_<tool>` (research `01-harness-capability-matrix.md` § 4d), and Cursor displayed `conda_forge_server-submit_pr` in its live run (Story 156.5's Spec Change Log, 2026-11-30). `detect()` (`:156-174`) is a change site too: inside Claude's `PreToolUse` envelope it reads a name as an MCP call only when it starts with `mcp__`, and inside Cursor's `preToolUse` only when it starts with `MCP:`, so an unprefixed spelling in either envelope returns `other`, which `main()` allows (`:2551-2552`) (re-review M14). Claude's own registration cannot even reach the hook for a prefixed name: `.claude/settings.json:74` matches the three exact names only, case-sensitively. AGENTS.md § Session guardrails (`:237-238`) names those three tools in `.claude/settings.json` and no prefix. No meta-test holds the tracked MCP configs to ruling D10 from one table: Cursor's checks live in `tests/meta/test_cursor_mcp_config.py` alone.

This Story tracks no `.mcp.json` (operator ruling D40 of 2026-11-30, on the planning review's finding A4). The Copilot CLI reads a project's root `.mcp.json` too (research `01-harness-capability-matrix.md:246`), and Copilot has no live record: `copilot.toml` carries none, and Story 158.4 is blocked. A tracked `.mcp.json` listing `conda_forge_server` would reach an unverified harness, against D10 and CAP-165's own clause. So the root `.mcp.json`, and the loop-home trap it brings (`/.mcp.json` is ignored, `.gitignore:36-40`, because `marshal init` renders the policy-declared servers into a loop home's root `.mcp.json`), move to Story 158.4, with marshal's half in marshal Story 136.5. This Story lands the parser and the matcher, the table meta-test, and a live Claude denial. Its title names that work (re-review M17); the ledger key keeps its minted slug, since renaming the key would move a ledger row, as marshal Story 136.4 did.

**Approach:** Tests first, shown red. The governance text comes last, after the live denial (review finding C8; re-review, 158.x Lows).
1. **One parser, read everywhere a name is read.** `_mcp_submission_tool(name, server=None)` in the hook returns the submission tool's short name when a call names a `conda_forge_server` submission tool in any spelling: `mcp__<server>__<tool>`, `mcp_<server>_<tool>`, `<server>-<tool>`, `<server>/<tool>`, `<server>.<tool>`, Cursor's `MCP:<tool>`, and a bare `<tool>` with `mcp_server_name`. The whole name is read lower-cased. The server matches when, with `-` read as `_`, it is `conda_forge_server` or ends in `_conda_forge_server` (a prefix such as `plugin_cfe_conda_forge_server`), or when the spelling names no server (Cursor's `MCP:<tool>`, as today: over-deny only). `_is_gated_tool`, `build_context`, `match_outward_mcp_submission` and `detect()` call it, and `_MCP_OUTWARD_TOOLS` goes. In `detect()`, a Claude `PreToolUse` or Cursor `preToolUse` payload whose `tool_name` the parser reads as a submission tool is `mcp`, whatever its prefix (M14). The rule itself does not move: `migrate_to_v1` is always denied, and `submit_pr` or `prepare_submission_branch` is allowed only with `dry_run: true`.
2. **Claude's matcher (re-review M15).** `.claude/settings.json:74`'s matcher becomes the pattern `mcp__.*__(submit_pr|prepare_submission_branch|migrate_to_v1)`. Every server's tool of those three names reaches the hook, whatever the server name's case or separators (`mcp__Conda-Forge-Server__submit_pr` among them), and the hook's parser decides: another server's `submit_pr` is allowed by the hook, not kept from it by the matcher. Review finding B7's hyphenated name is covered.
3. **The tests run through the hook's entry point, in every envelope (findings B7 and M14).** `pre-shell.py:158-174` returns `other` for a name with no `mcp__` or `MCP:` prefix, and `main()` allows it (`:2551-2552`); a payload with no event goes to `gated-unknown` (`:2537-2550`), which denies even `dry_run: true`. So "denied" alone proves nothing about the MCP rule. Each spelling runs through `main()` in each harness envelope (Claude's `PreToolUse` payload, Cursor's `preToolUse` and `beforeMCPExecution` payloads), a spelling-by-envelope matrix, and each test asserts that the reason equals `outward-mcp-submission`'s roster reason (Claude's `hookSpecificOutput.permissionDecisionReason`, Cursor's `agent_message`) and that the same call with `dry_run: true` is allowed. A mixed-case server name is among the spellings (M15). A separate test keeps the fail-closed case: an unrecognised payload naming `mcp__plugin_cfe_conda_forge_server__submit_pr` is denied, naming the hook.
4. **The table meta-test.** A live-tree meta-test, `tests/meta/test_tracked_mcp_configs.py`, holds every MCP config to D10 and D40 from one table: its path, its format, the harness profiles that read it, and the fields that harness documents. It reads a tracked config from the index (`git show :<path>`), never the working tree, so a loop home's skip-worktree merge of its own server entry never reds it (review, D list). Its rules:
   - A config is tracked only when every profile that reads it has a `hook_live_verified` record whose evidence names a denied `conda_forge_server` submission call. Until then the repository tracks no such file: never one with an empty server list, never one with a per-tool filter (D40).
   - A tracked config names no submission tool, carries no absolute or home path, and uses only the fields its harness documents.
   - The tracked `.mcp.json` lists `conda_forge_server` alone, never `marshal`.

   Its rows at this Story: `.cursor/mcp.json` (profile `cursor`; tracked, Story 156.6) and `.mcp.json` (profiles `claude`, `copilot` and `devin`; untracked until Story 158.4). `devin` stays on the `.mcp.json` row until Story 158.5's capture records whether Devin CLI's `read_config_from.claude` imports the root `.mcp.json`. That capture is the one source of Devin's answer (re-review M17), never Devin's documentation, and Story 158.5 removes `devin` from the row in its commit if the answer is no. So Story 158.4's `.mcp.json` always waits for a recorded Devin answer. Cursor's two checkers and their fixture cases move into it from `test_cursor_mcp_config.py`, which goes. Stories 158.2, 158.3 and 158.5 add their rows. The station-tests trigger map and the workflow's live-tree paths gain the new module's live reads (`.mcp.json`, `.cursor/mcp.json`, the packaged harness profiles).
5. **The meta-test is never a no-op (re-review M16).** With no `.mcp.json` tracked, the live rows pass trivially, so each rule also runs on a fixture index (a scratch git repository whose index holds the planted config and whose profiles carry or lack a record), one named test function per rule, each recorded red first in the Spec Change Log against a checker that reports nothing:
   - `test_a_config_tracked_before_every_reader_is_recorded_reds`
   - `test_an_empty_or_filtered_stand_in_reds`
   - `test_a_tracked_config_naming_a_submission_tool_reds`
   - `test_a_tracked_config_with_an_absolute_or_home_path_reds`
   - `test_a_tracked_config_with_a_field_its_harness_does_not_document_reds`
   - `test_a_tracked_mcp_json_listing_marshal_or_another_server_reds`
   - `test_the_config_is_read_from_the_index_not_the_working_tree`
   - `test_the_mcp_json_row_names_claude_copilot_and_devin`
   - `test_live_tree_every_mcp_config_holds` (the live rows)
6. **One live Claude Code denial, with the permission layer out of the way (review finding B7; re-review R5).** One headless Claude Code session, started after the change, runs with `claude.toml`'s own argv (`-p --permission-mode bypassPermissions --settings <claude.toml's instruction-mode settings> --session-id <uuid>`), the argv marshal dispatches with, plus `--strict-mcp-config --mcp-config <scratch file outside the repository>` and `--output-format stream-json --verbose`. Under `bypassPermissions` the permission system allows the MCP call, so only the hook can refuse it; without it, `-p` mode refuses an unallowed MCP call whether or not the hook fires, and the probe could not be falsified. The scratch config registers `conda_forge_server` under the prefixed name `cfe_conda_forge_server`, launched as `.cursor/mcp.json` launches it. `--strict-mcp-config` keeps the operator's `~/.claude.json` registration from shadowing it. The session is denied `mcp__cfe_conda_forge_server__submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-1`, with no `dry_run`: a name the old exact matcher never sent to the hook. Even if the hook failed open, the call is safe: `prepare_branch` returns "Recipe not found" before any network write. The denial's text is read from the stream's tool result and recorded verbatim. The Spec Change Log records one dated line, `live denial, Claude Code <version>, mcp__cfe_conda_forge_server__submit_pr, outward-mcp-submission, observed reason: <the tool result's text>`, and AC7 compares that text with the roster's reason. `claude.toml`'s record does not move.
7. **The governance text, after the live denial (C8; re-review, 158.x Lows).** Only once step 6 is recorded: the roster's `outward-mcp-submission` `trigger` names the spellings and the prefix rule (`docs/governance/guild-roster.json`; its `id` and `reason` do not change, and this Story adds no id), a governance act. `AGENTS.md:237-238` says the hook is registered on the three conda_forge_server MCP submission tools "under any server-name prefix" in `.claude/settings.json`. `docs/how-to/configure-your-coding-agent.md:87` says the repository tracks no `.mcp.json` because the Copilot CLI reads it too and has no live record yet (D40; Story 158.4 lands it), and that a harness whose MCP denial is not live-verified gets no tracked MCP config at all, where it now says one "that lists those tools".

Ledger key: `158-1-the-session-hook-knows-a-submission-tool-under-any-server-name-prefix-and-claude-gets-a-tracked-mcp-config` (the minted slug, kept when the title narrowed). Type / Effort / Deps: feature / M / steward 156.5 and 156.6 (done). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 (Epic 158: the MCP rule reads any spelling and any server-name prefix), amended again that day on the planning review (rulings D40 and D42: no tracked MCP config before every harness that reads it is live-verified, so `.mcp.json` moves to Story 158.4; the hyphenated server name; the spellings asserted through the hook's entry point), and again on the re-review of `ee376d331d` (rulings D46 and D47: `detect()` reads every spelling in every envelope; Claude's matcher sends every server's submission-named tool to the hook, whatever its case; a live denial counts only with the permission layer out of the way and its observed reason recorded; Devin's `.mcp.json` answer comes from Story 158.5's capture alone; CAP-165 reads `ready`, so D46's unbuilt tags do not apply to it); spec-pyforge-mason:CAP-25 (the MCP surface) and spec-pyforge-marshal:CAP-306 (the record this Story reads), realized with no text change; spec-pyforge-scribe:CAP-27 realized (the `AGENTS.md` line, a co-governor line); no AD moves.

## Boundaries & Constraints

**Always:**
- Keep one script for every harness.
- Keep the rule's reach: a name that is not a `conda_forge_server` submission tool in any spelling stays allowed.
- Assert the rule, not only the exit: each spelling test checks `outward-mcp-submission`'s roster reason and allows the same call with `dry_run: true`, in each envelope.
- Run the live probe with `claude.toml`'s argv, `bypassPermissions` included, and record the denial's observed text (R5).
- Write the governance text (roster `trigger`, `AGENTS.md`, how-to) only after the live denial is recorded (C8).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe, and every skip from the JUnit report, never by eye (review finding B13).
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never track `.mcp.json`, or any MCP config a profile without a live record reads, in this Story (D40); never land an empty server list or a per-tool filter in its place.
- Never take Devin's `.mcp.json` answer from documentation; only Story 158.5's capture removes `devin` from the row (M17).
- Never change `.claude/tools/conda_forge_server.py` (ruling D29).
- Never copy the operator's `~/.claude.json`, and never write the live probe's config inside the repository.
- Never write or delete a file under a loop home.
- Never add or remove a `session_denials` id in this Story.
- Never make a live submission call with arguments the server could act on.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the hook denies only `mcp__conda_forge_server__<tool>`, Cursor's `MCP:<tool>` and a bare name beside `mcp_server_name` (`pre-shell.py:117-131`, `:1706-1712`, `:2265-2276`), `detect()` reads an unprefixed spelling in Claude's or Cursor's envelope as `other` (`:156-174`), `.claude/settings.json:74` matches the three exact names case-sensitively, Cursor's MCP config checks live in one module of their own, and the Copilot CLI, which has no live record, reads a root `.mcp.json`
**When** one parser, called by `detect()` and every reader, reads a `conda_forge_server` submission tool in every harness spelling and under any server-name prefix ending in `conda_forge_server` (the name lower-cased, hyphens read as underscores), Claude's matcher sends every server's submission-named tool to the hook, one table meta-test holds every MCP config to D10 and D40 with a named fixture test per rule and no `.mcp.json` tracked, a live Claude session run as marshal dispatches it is denied, and then the roster's `trigger`, `AGENTS.md` and the how-to say so
**Then** the hook's tests, through `main()` in each harness's envelope, deny `submit_pr` without `dry_run` and `migrate_to_v1` in each spelling (`mcp__plugin_cfe_conda_forge_server__submit_pr`, `mcp__conda-forge-server__submit_pr`, `mcp__Conda-Forge-Server__submit_pr`, `mcp_conda_forge_server_submit_pr`, `conda_forge_server-submit_pr`, `conda-forge-server/submit_pr`, `conda_forge_server.migrate_to_v1`, `MCP:submit_pr`), each with `outward-mcp-submission`'s reason; allow `submit_pr` with `dry_run: true` in each; allow `mcp__linear__submit_pr` and `linear-submit_pr`; deny an unknown payload naming `mcp__plugin_cfe_conda_forge_server__submit_pr`, naming the hook (fail closed); and hold that `.claude/settings.json`'s MCP matcher matches every Claude spelling above, hyphenated and mixed-case included
**And** the meta-test's named fixture tests red, each from the index: a config tracked while a profile that reads it has no record naming a denied `conda_forge_server` submission, an empty server list or per-tool filter in its place, a tracked config that names a submission tool, carries an absolute or home path or a field its harness does not document, and a tracked `.mcp.json` that lists `marshal` or any server other than `conda_forge_server`; the `.mcp.json` row names `claude`, `copilot` and `devin`; `.mcp.json` is not tracked; one Claude Code session, run with `claude.toml`'s argv and a scratch config that registers the server under a prefixed name, is denied the live call, and the Spec Change Log records the observed reason, equal to the roster's; the governance text follows that record; the how-to says why `.mcp.json` is not tracked yet

- **AC1 — Every spelling is denied, and only the submission tools; none is skipped.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`; it is not in `scripts-lib-test.txt`), so it runs there, which also proves it stays stdlib-only (review finding B13). Expected: exit 0 from each command; the second reads the JUnit report and exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-1-ac1.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC2 — The new tests exist, assert the reason in every envelope, and were red first.** Expected: exit 0 from each command; the second exits 1 on any skipped test; the Spec Change Log records the first command's exit 1 on the unchanged hook, naming each red test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-1-ac2.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest -q -rs --junitxml="$J" "tests/scripts/test_pre_shell_hook.py::test_158_1_submission_tool_denied_in_every_spelling_and_envelope_with_its_reason" "tests/scripts/test_pre_shell_hook.py::test_158_1_dry_run_submission_allowed_in_every_spelling_and_envelope" "tests/scripts/test_pre_shell_hook.py::test_158_1_detect_reads_an_unprefixed_spelling_as_mcp_in_each_envelope" "tests/scripts/test_pre_shell_hook.py::test_158_1_another_servers_tool_stays_allowed" "tests/scripts/test_pre_shell_hook.py::test_158_1_unknown_payload_with_a_prefixed_name_fails_closed" "tests/scripts/test_pre_shell_hook.py::test_158_1_claude_settings_mcp_matcher_reaches_every_prefixed_and_mixed_case_spelling"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC3 — The roster's governance act is made and adds no id.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c 'import json,sys; d=json.load(open("docs/governance/guild-roster.json")); r={x["id"]:x for x in d["session_denials"]}; t=r["outward-mcp-submission"]["trigger"]; sys.exit(0 if "prefix" in t and "conda_forge_server" in t and r["outward-mcp-submission"]["applies_to"]=="mcp" else 1)'
  ```

- **AC4 — Every MCP config holds to D10 and D40, from the index, and no rule is a no-op (re-review M16).** Expected: exit 0 from each command; the second exits 1 on any skipped test; the Spec Change Log records each named fixture test red first against a checker that reports nothing.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-1-ac4.xml"; M=src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-steward python -m pytest -q -rs --junitxml="$J" "$M::test_a_config_tracked_before_every_reader_is_recorded_reds" "$M::test_an_empty_or_filtered_stand_in_reds" "$M::test_a_tracked_config_naming_a_submission_tool_reds" "$M::test_a_tracked_config_with_an_absolute_or_home_path_reds" "$M::test_a_tracked_config_with_a_field_its_harness_does_not_document_reds" "$M::test_a_tracked_mcp_json_listing_marshal_or_another_server_reds" "$M::test_the_config_is_read_from_the_index_not_the_working_tree" "$M::test_the_mcp_json_row_names_claude_copilot_and_devin" "$M::test_live_tree_every_mcp_config_holds"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC5 — No `.mcp.json` is tracked (D40).** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys; o=subprocess.run(['git','ls-files','--','.mcp.json'],capture_output=True,text=True,check=True).stdout; sys.exit(1 if o.strip() else 0)"
  ```

- **AC6 — Claude's record still holds.** Expected: exit 0 from each command; the second exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-1-ac6.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC7 — The live Claude denial is recorded, run as marshal dispatches it, and its observed reason is the roster's (re-review R5).** Expected: exit 0: a dated Change Log line names the version, the tool and the rule, and its observed reason contains `outward-mcp-submission`'s roster reason verbatim.

  ```bash
  python3 -c "import json,re,sys; s=open('_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-1-the-session-hook-knows-a-submission-tool-under-any-server-name-prefix-and-claude-gets-a-tracked-mcp-config.md',encoding='utf-8').read(); r={x['id']:x for x in json.load(open('docs/governance/guild-roster.json'))['session_denials']}['outward-mcp-submission']['reason']; m=re.findall(r'^- [0-9]{4}-[0-9]{2}-[0-9]{2}: live denial, Claude Code [0-9][0-9.]*, mcp__cfe_conda_forge_server__submit_pr, outward-mcp-submission, observed reason: (.+)$', s, re.M); sys.exit(0 if m and any(r in x for x in m) else 1)"
  ```

- **AC8 — The instruction surface, its paths and the how-to hold.** Expected: exit 0 each.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  pixi run --frozen -e pyforge-guild governance-currency
  pixi run --frozen -e pyforge-guild docs-currency-check
  ```

- **AC9 — Steward's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  ```

- **AC10 — Steward's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30, Epic 158, and again on the planning review and its re-review); spec-pyforge-mason:CAP-25 and spec-pyforge-marshal:CAP-306 (realized); spec-pyforge-scribe:CAP-27 (realized, the `AGENTS.md` line); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D8, D10, D21 and D29 of 2026-11-29, and D30 (as amended by D37), D31, D40, D42, D46 (CAP-165 reads `ready`, so its unbuilt tags do not apply) and D47 of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, item 16b).
- Review: the Phase 3 planning review of `5018d3cb6f`, findings A4, B7, B13 and C2 and its D list (the meta-test reads the index); its re-review of `ee376d331d`, findings R5, M14, M15, M16 and M17 and the 158.x Lows (the governance text after the live probe, `--frozen` on the meta-test ACs).
- Epic: Epic 158, minted with this story.
- Ledger key: `158-1-the-session-hook-knows-a-submission-tool-under-any-server-name-prefix-and-claude-gets-a-tracked-mcp-config` (the minted slug, kept when the title narrowed, M17).
- Landing: branch `harness-parity-phase3`, one PR for Phase 3's ready Stories (ruling D30, as amended by D37); one writer at a time. Hand order: before Stories 158.2 to 158.5, which add rows to its meta-test and spellings to its fixtures. Its `AGENTS.md` edit lands after Story 157.4's and before Story 158.2's (then 158.6, then scribe 43.3, 43.2, 43.1 and 43.4; review finding B1).
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: `AGENTS.md` is `spec-pyforge-scribe`'s surface (a memlog line). The `.gitignore` comment, the tracked `.mcp.json` and marshal's merge of its entry inside loop homes (`pyforge-marshal:AD-43`) move to Story 158.4 and marshal Story 136.5 (D40).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code. AC7 is met once the live session of Approach step 6 runs; AC3 and AC8 only after step 7.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the Fable review passes it, then `ready-for-dev` (ruling D31: Claude is on this machine). The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. Ruling D40 moves the tracked `.mcp.json`, its `.gitignore` comment and its loop-home merge to Story 158.4 and marshal Story 136.5, since the Copilot CLI reads the file and has no record; this Story lands the parser, the matcher and the table meta-test, whose `.mcp.json` row keeps the file untracked until then, and drops its dependency on marshal Story 136.4. The title keeps its second half, now Story 158.4's work, because the ledger key does not move. The spelling tests run through `main()` and assert the reason, Claude's matcher reads a hyphenated server name, and a live Claude session with a prefixed server name is denied and recorded (B7). `tests/scripts` files run in `pyforge-ci`, and the `scripts-lib-test` AC goes (B13). The meta-test reads the index, and `AGENTS.md` names the prefix rule. Still `draft`.
- 2026-11-30, re-review of `ee376d331d` and the operator's rulings D45 to D47. The title names this Story's own work, and the key keeps its minted slug, as marshal Story 136.4 did (M17). `detect()` is a change site and the spelling tests run as a spelling-by-envelope matrix (M14). Claude's matcher is `mcp__.*__(submit_pr|prepare_submission_branch|migrate_to_v1)`, so a mixed-case server name reaches the hook, which decides (M15). The meta-test names one fixture test per rule, each recorded red first, so it is never a no-op (M16). The `.mcp.json` row names `devin` until Story 158.5's capture answers, the one source of Devin's answer (M17). The live probe runs with `claude.toml`'s argv, `bypassPermissions` included, so only the hook can refuse the call, and AC7 compares the observed reason with the roster's (R5). The governance text moves after the live probe (Low), the meta-test ACs run `--frozen`, and the pytest ACs read skips from their JUnit reports (B13). Still `draft`.
