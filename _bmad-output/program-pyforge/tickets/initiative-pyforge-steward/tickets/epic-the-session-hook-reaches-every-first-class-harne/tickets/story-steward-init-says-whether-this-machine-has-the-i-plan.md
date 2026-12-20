---
title: '158.6: steward init says whether this machine has the instruction mode, MCP, CFE data, credentials, loop homes and tmux'
type: feature
ticket: 6
created: '2026-11-30'
status: done
story: 158-6-steward-init-says-whether-this-machine-has-the-instruction-mode-mcp-cfe-data-credentials-loop-homes-and-tmux
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'docs/governance/machine-readiness.yaml'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/machine.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_machine.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py'
  - '.claude/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'docs/governance/guild-roster.json'
  - 'AGENTS.md'
  - 'tests/scripts/test_loop_home_has_one_resolver.py'
  - 'docs/how-to/bootstrap-a-machine-with-steward.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-6-steward-init-says-whether-this-machine-has-the-instruction-mode-mcp-cfe-data-credentials-loop-homes-and-tmux.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** A second developer's machine can diverge in six places no `steward init` row reaches (gap analysis § 5, items 4 to 7; research `03-machine-dependencies.md` § recommendations 3 and 5 to 8). Claude Code's user setting `instructionFiles` decides whether nested `AGENTS.md` files load, and `scripts/claude_instruction_mode_check.py` reads it, but only as a runtime detector that neither `init` nor `session check` runs. The tracked MCP configs launch `conda_forge_server` in the `local-recipes` environment (`.cursor/mcp.json`, and Story 158.1's `.mcp.json`), and nothing says whether that environment is materialized. The 13 GB CFE data set under `.claude/data/conda-forge-expert/` (`cf_atlas.db` and `cf_atlas_meta.json` among it) is per checkout (`.claude/skills/conda-forge-expert/scripts/_paths.py:66-70`), and no row checks it. `GH_TOKEN` comes from the operator's shell profile or the untracked `.env.github`, and unset it leaves GitHub probes at 60 requests an hour, which fail open. The loop-home root is hard-coded as `~/.bmad-loops` in eight places, the session hook's deletion guard among them (`.claude/hooks/pre-shell.py:1251`, `:1477-1483`), and only three honour `BMAD_LOOP_HOME_ROOT`; marshal Story 136.1 gives `pyforge-core` one resolver (spec-pyforge-core:CORE-CAP-15). tmux, bmad-loop's spin multiplexer, is declared for `pyforge-guild` on linux-64 only (`pixi.toml:1030-1032`), while `scripts/loop_stall_check.py:131` and `scripts/fleet_scan.py:545` call a bare `tmux`. `docs/governance/machine-readiness.yaml` has no row for any of these; its 24 desktop rows are pinned in `DESKTOP_ROWS` (`src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py:39-44`). Two broken windows sit beside them: the data file's header (`machine-readiness.yaml:29`) and `machine.py`'s docstring (`:6-9`) list twelve probe kinds, but `_PROBE_KEYS` holds thirteen (`machine.py:86-103`): `tmpdir-on-disk` is missing from both lists.

**Approach:** Six data rows, no new probe kind and no new profile. Each row sits in `desktop` as `severity: advisory`, so it never changes an exit code; each reads by presence and never prints a value (STEWRD-CAP-183). Tests first, shown red.

| Row | Class | Probe kind (closed list) | What it reads |
|---|---|---|---|
| `claude-instruction-mode` | configuration | `command`: `python3 scripts/claude_instruction_mode_check.py` | `claude --version` and the `instructionFiles` option in `~/.claude/settings.json`, through the existing script; exit 0 when the mode is pinned or no `claude` is on PATH, 1 when it is not pinned. It declares an exit note for 1 and for 2, every exit the script has besides 0 (`claude_instruction_mode_check.py:101-150`), and for 124 and 127, the probe runner's own timeout and launch-error codes (`machine.py:126-138`), and no `stdout_match`, so `_probe_command` (`machine.py:751-762`) never puts the script's output, which quotes the setting's value (`:137-147`), in the detail line (review, D list; re-review, 158.x Lows). A signal exit (a negative return code) has no note a row can declare, so `_probe_command` reads it as "killed by signal <n>" and never tails the output, for every command row |
| `mcp-conda-forge-server` | usable | `command`, `env: local-recipes`: `python -c "import ast, mcp.server.mcpserver; ast.parse(open('.claude/tools/conda_forge_server.py', encoding='utf-8').read())"` | that the environment the tracked MCP configs launch the server in is materialized, imports the MCP SDK the server uses (`conda_forge_server.py:17`) and parses the script; `blocked` when the environment is not materialized |
| `cfe-data` | usable | `file`, twice: `.claude/data/conda-forge-expert/cf_atlas.db` and `.claude/data/conda-forge-expert/cf_atlas_meta.json` | that this checkout's CFE data set exists; the files' content is never read |
| `gh-token` | configuration | `env-or-file`: `var: GH_TOKEN`, `file: .env.github` | whether `GH_TOKEN` is set in the environment or is a key of the untracked `.env.github`; the value is never read out |
| `loop-homes` | configuration | `command`, `env: pyforge-guild`: a `python -c` that calls core's loop-home resolver and exits 0 only when the root it names is a directory | the root `pyforge-core`'s resolver names (`BMAD_LOOP_HOME_ROOT`, else `~/.bmad-loops`), read through marshal Story 136.1's function; nothing under the root is read |
| `tmux` | software | `command`, `env: pyforge-guild`: `tmux -V`; `platforms: [linux-64, osx-arm64]` | that `tmux` resolves inside the environment marshal's spin and the loop detectors run in (the environment's own on linux-64, else the host's) |

Remedies: `claude-instruction-mode`, operator, `pixi run -e pyforge-guild claude-instruction-mode-check`, with the setting named in the note and `docs/how-to/configure-your-coding-agent.md` as its doc; `mcp-conda-forge-server`, agent, `pixi install --frozen -e {env}`, noting the environment's size; `cfe-data`, operator, `pixi run -e local-recipes bootstrap-data --profile maintainer` (about 13 GB); `gh-token`, operator, `export GH_TOKEN="$(gh auth token)"` in the shell profile; `loop-homes`, operator, `pixi run -e pyforge-guild marshal init <station-slug>`, noting it matters only for `marshal factory dispatch` and `spin`; `tmux`, operator, `pixi global install tmux`. The session hook's loop-home guard reads the same resolver, loaded the way `_cutover_root()` loads `pyforge.core.cutover_root` (stdlib only, from this tree's core source). **It guards both roots (review finding B6):** the root the resolver names for the session's environment (`loop_home_root()`, `BMAD_LOOP_HOME_ROOT` when set) and the default it names for an empty environment (`loop_home_root(environ={})`, `~/.bmad-loops`). Guarding the override alone would let `rm -rf ~/.bmad-loops/<home>` pass whenever the variable names another root, weakening today's floor (`pre-shell.py:1251`, `:1477-1483`). Moving the guard is a governance act on `docs/governance/guild-roster.json` (planner's call of 2026-11-30): the `trigger` of `protected-ref-deletion` reads "rm -rf or git worktree remove under ~/.bmad-loops/, and under BMAD_LOOP_HOME_ROOT when it is set (both roots pyforge-core's loop-home resolver names)" where it now reads "under ~/.bmad-loops/", landed with the matcher in one commit; the id and the reason do not change, and no id is added. `AGENTS.md:235`'s "any `~/.bmad-loops/` loop home" reads "any loop home (under `~/.bmad-loops/`, or under `BMAD_LOOP_HOME_ROOT` when it is set)" in the same commit. Marshal Story 136.1 never edits the hook: it pins `pre-shell.py:1251` in `tests/scripts/test_loop_home_has_one_resolver.py` until this Story moves the guard, and this Story drops that pin (the pins only shrink). The header at `machine-readiness.yaml:29` and `machine.py`'s docstring name all thirteen kinds. `DESKTOP_ROWS` gains the six ids, and `docs/how-to/bootstrap-a-machine-with-steward.md` is re-verified against the data file. **The signal exit (re-review, 158.x Lows).** `_probe_command` falls back to the last line of the command's output when an exit has no note (`_tail`, `machine.py:671-673`). A timeout (124) and a launch error (127) carry the runner's own text, never the command's output, and the instruction-mode row declares notes for both. A signal exit leaves partial output that could quote the setting, and an exit note cannot name a negative code (the schema's `exit_notes` keys are `^[0-9]+$`). So a negative return code reads "killed by signal <n>", with no output, for every command row: a small change to `_probe_command`, no new probe kind and no schema change.

Ledger key: `158-6-steward-init-says-whether-this-machine-has-the-instruction-mode-mcp-cfe-data-credentials-loop-homes-and-tmux`. Type / Effort / Deps: feature / M / marshal 136.1 (core's loop-home resolver; same PR, hand order), 158.1 (hand order). Flag: `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-183, amended 2026-11-30 (Epic 158: six advisory desktop rows), and again on the re-review of `ee376d331d` (rulings D46 and D47: a command probe killed by a signal names the signal, never its output; its clauses of 2026-11-30 read unbuilt until this Story lands, D46); spec-pyforge-steward STEWRD-CAP-165, amended 2026-11-30 (the hook's loop-home guard reads core's resolver), and amended again that day on the planning review (ruling D42: it guards both roots the resolver names, so an override never unguards the default; STEWRD-CAP-165 reads `ready`, so D46's unbuilt tags do not apply to it); spec-pyforge-core:CORE-CAP-15 (the resolver), realized; spec-pyforge-scribe:SCRIBE-CAP-27 (the `AGENTS.md` line), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- A new requirement is a row; no new probe kind and no new profile.
- Every new row is `advisory`; a row reports by presence and never prints a value it checks.
- `steward init` still installs nothing and writes nothing.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe, and every skip from the JUnit report, never by eye (review finding B13).
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never read `~/.bmad-loops` (or the override) in steward's own code: the row calls core's resolver.
- Never let the override replace the default root in the hook's guard: it guards both (B6).
- Never print `GH_TOKEN`, `.env.github` or `~/.claude/settings.json` content, the instruction-mode script's output included.
- Never download the CFE data set or materialize `local-recipes` from a probe.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `docs/governance/machine-readiness.yaml` has no row for the instruction mode, the MCP server's environment, the CFE data set, `GH_TOKEN`, the loop-home root or tmux; the session hook guards `~/.bmad-loops` whatever `BMAD_LOOP_HOME_ROOT` says (`pre-shell.py:1251`), a guard marshal Story 136.1 pins until this Story moves it; and the data file's header and `machine.py`'s docstring name twelve of the thirteen probe kinds
**When** six advisory desktop rows are added with probe kinds from the closed list, the loop-home row and the hook's guard read core's resolver (marshal Story 136.1), the guard covering both the root it names for the session and the default `~/.bmad-loops` (review finding B6), the roster's `protected-ref-deletion` `trigger` and `AGENTS.md:235` name both roots (a governance act on its trigger text; no id is added), 136.1's pin on the hook goes, and both kind lists name all thirteen
**Then** with fakes, `steward init` reports each new row `ok` when its thing is present and `fail` with its named remedy and `who` when it is absent (`mcp-conda-forge-server` `blocked` when `local-recipes` is not materialized, `tmux` `na` on win-64), and the desktop verdict and exit code do not move for any of them; the loop-home row passes for a `BMAD_LOOP_HOME_ROOT` that exists and fails for one that does not; and the hook denies `rm -rf <root>/pyforge-x` for a `BMAD_LOOP_HOME_ROOT` root, for `~/.bmad-loops` when the variable is unset, and still for `~/.bmad-loops/pyforge-x` when the variable names a temporary directory, each with `protected-ref-deletion`'s roster reason; and the `claude-instruction-mode` row's detail never carries the script's output, for exit 0, 1, 2, 124 and 127 and a signal exit, with a fake runner whose output holds a sentinel setting value
**And** the data meta-test pins the six ids in `DESKTOP_ROWS`, each row's kind, class, `advisory` and `who`; `steward init --profile desktop --json` on this machine lists all six; `AGENTS.md` names both roots at this Story's commit; the bootstrap how-to is current; and steward's suites pass

- **AC1 — The rows and the data hold (STEWRD-CAP-183's success command).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward env PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts pytest src/shared/packages/pyforge-steward/tests/unit/test_machine.py src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py -q
  ```

- **AC2 — The new cases exist and were red first.** Each test function is named, so a missing one is pytest's exit 4, never a silent zero-selection (review finding C2). Expected: exit 0 from each command; the second exits 1 on any skipped test; the Spec Change Log records the first command's exit 1 before the rows.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-6-ac2.xml"; U=src/shared/packages/pyforge-steward/tests/unit/test_machine.py; D=src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-steward env PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts pytest -q -rs --junitxml="$J" "$U::test_claude_instruction_mode_row_ok_and_fail_with_its_remedy" "$U::test_claude_instruction_mode_detail_never_carries_the_script_output" "$U::test_a_command_probe_killed_by_a_signal_names_the_signal_not_its_output" "$U::test_mcp_conda_forge_server_row_blocked_when_local_recipes_is_not_materialized" "$U::test_cfe_data_row_reads_presence_only" "$U::test_gh_token_row_reads_presence_only" "$U::test_loop_homes_row_follows_bmad_loop_home_root" "$U::test_tmux_row_is_na_on_win_64" "$U::test_new_advisory_rows_never_move_the_desktop_verdict" "$D::test_desktop_rows_pin_the_six_advisory_rows" "$D::test_probe_kind_lists_name_all_thirteen_kinds"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC3 — This machine's report lists the six rows, and they never decide the verdict.** Expected: exit 0 from the second command, which reads the first's exit code: 0 or 1, never 2 or 3. `TMPDIR` is the on-disk scratch the Boundaries name.

  ```bash
  pixi run --frozen -e pyforge-steward steward init --profile desktop --json > "${TMPDIR:?}/init-desktop.json"; echo "$?" > "${TMPDIR:?}/init-desktop.rc"
  ```

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,os,sys; t=os.environ['TMPDIR']; d=json.load(open(t+'/init-desktop.json')); rc=int(open(t+'/init-desktop.rc').read()); c={x['id']:x for x in d['checks']}; w=('claude-instruction-mode','mcp-conda-forge-server','cfe-data','gh-token','loop-homes','tmux'); sys.exit(0 if rc in (0,1) and all(i in c and c[i]['status'] in ('ok','fail','blocked','skipped','na') for i in w) else 1)"
  ```

- **AC4 — The hook's loop-home guard follows the resolver and keeps the default.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`; it is not in `scripts-lib-test.txt`), so it runs there (review finding B13). Expected: exit 0 from each command; the two checks read their JUnit reports and exit 1 on any skipped test. Red first: the new functions fail on the unchanged hook, and the Spec Change Log names each.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-6-ac4a.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest -q -rs --junitxml="$J" "tests/scripts/test_pre_shell_hook.py::test_158_6_loop_home_under_the_override_root_denied_with_its_reason" "tests/scripts/test_pre_shell_hook.py::test_158_6_default_loop_home_still_denied_while_the_override_names_another_root" "tests/scripts/test_pre_shell_hook.py::test_158_6_default_loop_home_denied_with_no_override"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-6-ac4b.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  CI's own form of the step, `-n auto --dist loadgroup` (third look, Lows). Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test
  ```

- **AC4b — The roster's trigger names the resolver's root, `AGENTS.md` names both roots, and 136.1's pin on the hook is gone.** The first command reads the roster and `AGENTS.md` at the commit that put `BMAD_LOOP_HOME_ROOT` into the roster, this Story's (`git show <commit>:<path>`), since scribe Story 43.1 later moves the session-guardrails list out of `AGENTS.md`; it checks the new two-root text is there, not only that the old phrase is gone (re-review, 158.x Lows). Expected: exit 0 from each; the third exits 1 on any skipped test; the hook's run-time assertion that its matchers equal `session_denials` still holds (AC4's run).

  ```bash
  python3 -c "import json,subprocess,sys; g=lambda *a: subprocess.run(['git',*a],capture_output=True,text=True,check=True).stdout; c=g('log','--reverse','--format=%H','-S','BMAD_LOOP_HOME_ROOT','--','docs/governance/guild-roster.json').split()[0]; d=json.loads(g('show',c+':docs/governance/guild-roster.json')); t=[r for r in d['session_denials'] if r['id']=='protected-ref-deletion'][0]['trigger']; a=g('show',c+':AGENTS.md'); q=chr(96); new='any loop home (under '+q+'~/.bmad-loops/'+q+', or under '+q+'BMAD_LOOP_HOME_ROOT'+q+' when it is set)'; old='any '+q+'~/.bmad-loops/'+q+' loop home'; sys.exit(0 if 'BMAD_LOOP_HOME_ROOT' in t and '~/.bmad-loops/' in t and new in a and old not in a else 1)"
  ```

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-6-ac4c.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_loop_home_has_one_resolver.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  ```bash
  python3 -c "import sys; sys.exit(0 if '.claude/hooks/pre-shell.py' not in open('tests/scripts/test_loop_home_has_one_resolver.py').read() else 1)"
  ```

- **AC5 — The how-to, the instruction surface and its paths are current.** Expected: exit 0 each.

  ```bash
  pixi run --frozen -e pyforge-guild docs-currency-check
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  pixi run --frozen -e pyforge-guild governance-currency
  ```

- **AC6 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  ```

- **AC7 — Steward's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  ```

- **AC8 — Steward's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-183 and STEWRD-CAP-165 (each amended 2026-11-30, Epic 158; STEWRD-CAP-165 again on the planning review, ruling D42: the guard covers both roots); spec-pyforge-core:CORE-CAP-15 (realized); spec-pyforge-scribe:SCRIBE-CAP-27 (realized, the `AGENTS.md` line); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D30 (as amended by D37), D31, D42 and D66 (this Story's first commit after Stories 157.3's and 157.4's independent reviews and their follow-ups) of 2026-11-30; the gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` § 5 and § 6, Phase 3, item 20 (no ruling of its own). Moving the hook's loop-home guard changes the `trigger` text of the `session_denials` entry `protected-ref-deletion`, a governance act; the operator's approval of the Phase 3 planning commit is that act (the planner's call of 2026-11-30, gap analysis § 1).
- Review: the Phase 3 planning review of `5018d3cb6f`, findings B1, B6, B13 and C2 and its D list (`AGENTS.md:235`; the instruction-mode detail line); its re-review of `ee376d331d`, C2's remaining `-k` use and the 158.x Lows (timeout and signal exits, AC4b's positive check, `--frozen`, skips read from the JUnit report).
- Rulings (re-review): D46 (STEWRD-CAP-183's clauses of 2026-11-30 read unbuilt until this Story lands) and D47 (the re-review's fixes and their render).
- Epic: Epic 158, minted with this story.
- Ledger key: `158-6-steward-init-says-whether-this-machine-has-the-instruction-mode-mcp-cfe-data-credentials-loop-homes-and-tmux`.
- Landing: branch `harness-parity-phase3`, one PR for Phase 3's ready Stories (ruling D30, as amended by D37); one writer at a time. Hand order: after marshal Story 136.1 and Story 158.1. Its `AGENTS.md` edit lands after Story 158.2's and after doctor 78.2's and 78.3's SKF-line edits, which land inside their own Stories, before marshal Story 136.1 and so before this Story (operator ruling D68 of 2026-11-30, the eighth look's M4), then scribe 43.3, 43.2, 43.1 and 43.4 (review finding B1; third look, Lows). This Story's first commit lands after Stories 157.3's and 157.4's independent reviews and their follow-ups (operator ruling D66 of 2026-11-30, on the seventh look's J1), and so after their fix commits: a commit of this Story that touched `.claude/hooks/pre-shell.py` before a fix commit would be judged as that row's preparatory commit (the fifth look's Low), and one landed before a follow-up would sit in that follow-up's window or between the row's fix-writing commits, where D64's union may not reverse-apply.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: the resolver's call site is `spec-pyforge-core`'s contract (the Spec lives in the marshal project, `specs/spec-pyforge-core/`), which gets a memlog line naming the two callers this Story adds; `AGENTS.md` is `spec-pyforge-scribe`'s surface (a memlog line).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the Fable review passes it, then `ready-for-dev`. The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented. The resolver's module and function name are marshal Story 136.1's; this spec writes them as that Story lands them.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. The hook's guard covers both roots the resolver names, the default always, so an override never unguards `~/.bmad-loops` (B6); the roster trigger and `AGENTS.md:235` say so, and `AGENTS.md` joins the surface. The `claude-instruction-mode` row declares an exit note for each non-zero exit, so its detail never quotes the setting. Deny tests assert `protected-ref-deletion`'s reason and AC4 names its functions (C2); `tests/scripts` files run in `pyforge-ci` (B13); the hand order is the one list (B1). Still `draft`.
- 2026-11-30, re-review of `ee376d331d` and the operator's rulings D45 to D47. The instruction-mode row declares notes for 124 and 127 too, and a command probe killed by a signal reads "killed by signal <n>" with no output, since an exit note cannot name a negative code (Low). AC4b reads `AGENTS.md` and the roster at this Story's commit and checks the two-root text is there, not only that the old phrase is gone (Low). AC2 names each test function instead of `-k` (C2); the pytest ACs run `--frozen` and read skips from their JUnit reports (B13, Lows). STEWRD-CAP-183's clauses of 2026-11-30 read unbuilt until this Story lands (D46). Still `draft`.
- 2026-11-30, third look at `61b3b08a40`. The `AGENTS.md` landing order names doctor 78.2's and 78.3's SKF-line edits before scribe 43.3, as the PR's one list does, and AC4 also runs `pyforge-doctor-scripts-test`, CI's parallel form of the hook's suite (158.x Lows). No CAP text moves. Still `draft`.
- 2026-11-30, fifth look at `5719903647` (its Low on the unguarded `pre-shell.py` window): this Story's `pre-shell.py` commits land after Stories 157.3's and 157.4's fix commits, so Story 157.1's rule 6 never reads one as a pilot row's preparatory commit. No CAP text moves. Still `draft`.
- 2026-11-30, seventh look at `a68f8a10f1` (finding J1) and the operator's ruling D66. The hand order read "after their fix commits", so a review follow-up of Story 157.3 or 157.4 landed after this Story's `pre-shell.py` commits would put them in that row's window or between its fix-writing commits, where they read `unpinned` or the union exits 2. Under D66 this Story's first commit lands after Stories 157.3's and 157.4's independent reviews and their follow-ups. No CAP text moves. Still `draft`.
- 2026-11-30, eighth look at `2629c7dd22` (finding M4) and the operator's ruling D68. The Landing put this Story's `AGENTS.md` edit before doctor 78.2's and 78.3's SKF-line edits, so doctor 78.3's SKF re-anchor commit would land after marshal Story 136.1, against D66's "78.3 and its follow-ups before 136.1". Doctor's SKF-line edits now land inside their own Stories, before 136.1, and this Story's `AGENTS.md` edit lands after them. No CAP text moves. Still `draft`.
- 2026-12-02, red first (lane `claude/phase3-lane-steward-c7fac4`, after Story 158.2; status `in-progress`). AC2's command exited 1 before the rows: four of its 20 cases red. `test_claude_instruction_mode_detail_never_carries_the_script_output[-9]` read "`python3 scripts/claude_instruction_mode_check.py` exited -9: x instructionFiles=..." (the sentinel setting quoted); `test_a_command_probe_killed_by_a_signal_names_the_signal_not_its_output` read "`oc whoami` exited -15: partial ..."; `test_desktop_rows_pin_the_six_advisory_rows` found no `claude-instruction-mode` row; `test_probe_kind_lists_name_all_thirteen_kinds` found twelve. The other unit cases run each existing probe kind on a row of its tracked row's shape (the data meta-test pins the tracked rows to those shapes), so they passed before the rows. AC4: `test_158_6_loop_home_under_the_override_root_denied_with_its_reason` was red on the unchanged hook (no deny for a home under the override root). **Deviation:** the other two AC4 functions cannot be red on the unchanged hook, which guards `~/.bmad-loops` whatever the variable says; they are the floor. Each was run against a scratch mutant of the new hook instead: `test_158_6_default_loop_home_still_denied_while_the_override_names_another_root` is red on a guard that reads the override alone (B6), and `test_158_6_default_loop_home_denied_with_no_override` on a guard that guards nothing. `tests/scripts/test_loop_home_has_one_resolver.py` was red once 136.1's pin on the hook went (the hook's `.bmad-loops` constant).
- 2026-12-02, the change: six advisory desktop rows in `docs/governance/machine-readiness.yaml` (no new probe kind or profile), its header and `machine.py`'s docstring naming all thirteen kinds, and `_probe_command` reading a negative return code as "killed by signal <n>", with no output, for every command row. The session hook's loop-home guard reads `pyforge.core.loop_home` through `_core_module`, a stdlib-only loader `_cutover_root()` now uses too, and guards both `loop_home_root()` and `loop_home_root(environ={})`; a root the hook cannot load is exit 2, never a guessed root. The roster's `protected-ref-deletion` trigger and `AGENTS.md`'s session-guardrails line name both roots (no id added); 136.1's pin goes; the hook suite's `_hook_env` pops `BMAD_LOOP_HOME_ROOT` so the host's value never reaches a test. The bootstrap how-to names the six rows and the signal exit, the onboarding tutorial names them after `estate-verified`, and the oracle map's STEWRD-CAP-165 note says the guard reads the resolver. Per the coordinator's lane rule, AC6 ran as steward's own ruff and mypy, not the repo-wide `lint-types`.
- 2026-12-02, AC8's first run exited 1 (6 of 2055), and each finding was fixed in this Story: the `tmux` row needed `env-guild`, so `init --class software` pulled an environment row in (`test_bootstrap.py`'s two software runs); it needs `pixi` now, which keeps the software run to `pixi`, `git`, `gh` and the advisory `tmux`, and the software run's test lists `tmux`. The package-half `test_machine.py` named `scripts/claude_instruction_mode_check.py`, a path outside the package; its synthetic row now runs `instruction_mode_check.py`, and the data meta-test pins the tracked argv. Two live-tree reads of the data meta-test (`scripts/claude_instruction_mode_check.py`, `docs/how-to/configure-your-coding-agent.md`) did not fire `steward_live`; `.github/workflows/pyforge-station-tests.yml` names both (the generated `docs/reference/github-workflows.md` is the coordinator's to regenerate, D75). The compiled steward skill cited `machine.py` lines the four added lines moved; it follows them as 0.1.6, re-anchored line by line (the doctor 78.2 and steward 0.1.5 precedent), with `active`, the export manifest, `skill-brief.yaml` and `AGENTS.md`'s SKF block naming it.
- 2026-12-02, verified on the lane after 158.2's merge turn (base `e1fdb1b61e`): AC1 exit 0 (247 passed); AC2 exit 0, 20 tests, 0 skipped; AC3 exit 0, `steward init` exited 1 on this worktree (required rows on unmaterialized environments), the six rows `claude-instruction-mode`, `mcp-conda-forge-server`, `cfe-data`, `loop-homes` and `tmux` ok and `gh-token` fail; AC4 exit 0 (the three functions 3 tests and the whole hook file 685, 0 skipped each; `pyforge-doctor-scripts-test` exit 0); AC4b's second and third commands exit 0 (9 tests, 0 skipped), its first reads this Story's commit once it exists; AC5: the parity test and `governance-currency` exit 0, `docs-currency-check` exits 2 on the generated `docs/reference/github-workflows.md` alone (this Story's workflow paths; the coordinator regenerates it, D75); AC6 as steward's ruff, ruff format and mypy, exit 0; AC7 exit 0 (2659 and 33 passed); AC8 exit 0 (2055 and 74 passed); the steward coverage gate exit 0. Status `in-review`.
- 2026-12-02, the independent review of Stories 158.1, 158.2 and 158.6 at `2d18f9b51c` (`review-158-x.md` in the Phase 3 side-session notes) approved this Story with follow-ups; its Medium M3, a gap older than this Story in the guard it re-owned, lands here: the loop-home guard missed `rm -Rf`, `rm -fR` and `rm -vr` (it counted a token recursive only as `-r`, `-rf`, `-fr`, `-R` or a cluster holding both `r` and `f`, which also counted `--force` alone) and never expanded a variable. It now counts `--recursive` or a short cluster holding `r` or `R`, and expands `$HOME`, `${HOME}` and the hook's other environment variables before `~`; `git worktree remove` reads its target the same way. Red first, on the unchanged hook: seven of the eight `test_158_6_review_m3_loop_home_spellings_denied` cases and the `rm --force` case of `test_158_6_review_m3_a_non_recursive_rm_in_a_loop_home_stays_allowed` failed (`rm -R --force` and `rm -f` already passed). Verified on the lane after it merged `harness-parity-phase3b` at `f62008fce0`: the hook file exit 0 (700 tests, 0 skipped); `pyforge-doctor-scripts-test` exit 0; Stories 158.1's, 158.2's and 158.6's ACs exit 0, except `docs-currency-check` (exit 2 on generated pages the coordinator regenerates at close-out) and the two not run here (AC0's `pixi install`, the operator's under D73, and the repo-wide `lint-types`, the coordinator's); both steward suites, the steward coverage gate, `ad-citation-check`, `deferred-work-check` and `spec-surface-check` exit 0. Status stays `in-review`.
- 2026-12-02, the Phase 3b final integration review (`final-review-3b.md` in the Phase 3 side-session notes), finding M1: the review-158-x M3 fix landed two of its three parts, so an operand the hook cannot expand still passed (`rm -rf ${HOME:?}/.bmad-loops/x`, its quoted form, `$(echo ~)/...` and a backtick). After the lane merged `harness-parity-phase3b` at `1fd46c7777`, the guard reads a recursive `rm`'s operands, and a `git worktree remove`'s, together, and denies them as a loop home when they still hold a `$` or a backtick after the hook expands its environment variables and name the default root's directory or, with `BMAD_LOOP_HOME_ROOT` set, the override root's basename. Red first, on the unchanged hook: the seven `test_158_6_final_review_m1_unexpanded_loop_home_operand_denied` spellings and `test_158_6_final_review_m1_unexpanded_operand_naming_the_override_root_denied` failed; the two operands that name no root stayed allowed. The review's L3 (a target above a root, a `cd` earlier on the line, `git -C`) is row DW-steward-158-6-review-2026-12-02-1 (ruling D72). Verified on the lane: the hook file and `tests/scripts/test_loop_home_has_one_resolver.py` exit 0 (719 tests, 0 skipped); `pyforge-doctor-scripts-test`, scribe's instruction-surface parity tests, `governance-currency`, both steward suites, the steward coverage gate, `ad-citation-check`, `deferred-work-check` and `spec-surface-check` exit 0. Status stays `in-review`.
- 2026-12-02, the re-review of the final review's fix `50a6e69ebc` (`rereview-final-3b.md` in the Phase 3 side-session notes), finding M1: with `BMAD_LOOP_HOME_ROOT` set, the override root spelled through its own variable passed (`${BMAD_LOOP_HOME_ROOT:?}/pyforge-x`, its two quoted forms, `$(printenv BMAD_LOOP_HOME_ROOT)/pyforge-x` and a `git worktree remove` of the first). After the lane merged `harness-parity-phase3b` at `903648327d`, the unexpanded-operand check also names core's `ENV_LOOP_HOME_ROOT`, unconditionally (unset, the shell's `:?` aborts). Red first: those five spellings of `test_158_6_final_review_m1_unexpanded_operand_naming_the_override_root_denied` failed on the unchanged hook. STEWRD-CAP-165's rendered words already cover it, so no render. The re-review's L1 (the joined-operand substring match over-denies at the edges) is row DW-steward-158-6-review-2026-12-02-2 (ruling D72). Verified on the lane: the hook file and `tests/scripts/test_loop_home_has_one_resolver.py` exit 0 (724 tests, 0 skipped); `pyforge-doctor-scripts-test`, both steward suites, the steward coverage gate, `deferred-work-check`, `ad-citation-check` and `spec-surface-check` exit 0. Status stays `in-review`.

## Criteria from v6 epics.md (Story 158.6)

As a developer bringing up a second machine,
I want `steward init` to tell me about the six things that diverge silently between machines,
So that a missing data set, token, loop home or multiplexer shows up as a named row with its remedy, not as a failing lane later.

**Type:** feature • **Effort:** M • **Deps:** marshal 136.1 (core's loop-home resolver; same PR, hand order), 158.1 (hand order); its first commit after Stories 157.3's and 157.4's independent reviews and their follow-ups (D66) • **FR/AD:** spec-pyforge-steward STEWRD-CAP-183 and STEWRD-CAP-165 (each amended 2026-11-30; STEWRD-CAP-165 again on the planning review, ruling D42; STEWRD-CAP-183 again on the re-review, rulings D46 and D47); FR-57 (amended with STEWRD-CAP-183) and FR-38 (amended with STEWRD-CAP-165); spec-pyforge-core:CORE-CAP-15 and spec-pyforge-scribe:SCRIBE-CAP-27 (realized); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green)
**Surface:** `docs/governance/machine-readiness.yaml`, `src/shared/packages/pyforge-steward/src/pyforge/steward/machine.py`, `src/shared/packages/pyforge-steward/tests/unit/test_machine.py`, `src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py`, `.claude/hooks/pre-shell.py`, `tests/scripts/test_pre_shell_hook.py`, `docs/governance/guild-roster.json`, `AGENTS.md`, `tests/scripts/test_loop_home_has_one_resolver.py`, `docs/how-to/bootstrap-a-machine-with-steward.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md`
**Spec:** `planning-artifacts/specs/spec-158-6-steward-init-says-whether-this-machine-has-the-instruction-mode-mcp-cfe-data-credentials-loop-homes-and-tmux.md`
**Given** `docs/governance/machine-readiness.yaml` has no row for the instruction mode, the MCP server's environment, the CFE data set, `GH_TOKEN`, the loop-home root or tmux; the session hook guards `~/.bmad-loops` whatever `BMAD_LOOP_HOME_ROOT` says (`pre-shell.py:1251`), a guard marshal Story 136.1 pins until this Story moves it; and the data file's header and `machine.py`'s docstring name twelve of the thirteen probe kinds
**When** six advisory desktop rows are added (`claude-instruction-mode` and `loop-homes` and `tmux` and `mcp-conda-forge-server` as `command`, `cfe-data` as `file`, `gh-token` as `env-or-file`), the loop-home row and the hook's guard read core's resolver, the guard covering both the root it names for the session and the default `~/.bmad-loops` (review finding B6), the roster's `protected-ref-deletion` `trigger` and `AGENTS.md:235` name both roots (a governance act on its trigger text; no id is added), 136.1's pin on the hook goes, and both kind lists name all thirteen
**Then** with fakes, each new row reports `ok` when its thing is present and `fail` with its remedy and `who` when absent, and no new row moves the desktop verdict or exit code; the `claude-instruction-mode` row's detail never quotes the setting, for exit 0, 1, 2, 124 and 127 and a signal exit, and a command probe killed by a signal names the signal, never its output; the loop-home row follows `BMAD_LOOP_HOME_ROOT`; and the hook denies, with `protected-ref-deletion`'s reason, a loop home under that root and still one under `~/.bmad-loops` while the variable names another root
**And** the data meta-test pins the six ids and their kind, class, severity and `who`; `steward init --profile desktop --json` on this machine lists all six; the bootstrap how-to is current, and `AGENTS.md` at this Story's commit names both roots; the pytest ACs name their test functions and read skips from the JUnit report; steward's suites pass
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-165` and `STEWRD-REQ-56` (FR-57). Restored on the evidence of `archive-v6/epics.md` line 11454, the archived Story 158.6's `**FR/AD:**` field: spec-pyforge-steward CAP-183 and CAP-165 (each amended 2026-11-30; CAP-165 again on the planning review, ruling D42; CAP-183 again on the r
