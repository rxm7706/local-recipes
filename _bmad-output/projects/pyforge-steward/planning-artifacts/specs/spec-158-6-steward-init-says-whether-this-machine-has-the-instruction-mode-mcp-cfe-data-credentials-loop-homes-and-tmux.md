---
title: '158.6: steward init says whether this machine has the instruction mode, MCP, CFE data, credentials, loop homes and tmux'
type: 'feature'
created: '2026-11-30'
status: 'draft'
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
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** A second developer's machine can diverge in six places no `steward init` row reaches (gap analysis § 5, items 4 to 7; research `03-machine-dependencies.md` § recommendations 3 and 5 to 8). Claude Code's user setting `instructionFiles` decides whether nested `AGENTS.md` files load, and `scripts/claude_instruction_mode_check.py` reads it, but only as a runtime detector that neither `init` nor `session check` runs. The tracked MCP configs launch `conda_forge_server` in the `local-recipes` environment (`.cursor/mcp.json`, and Story 158.1's `.mcp.json`), and nothing says whether that environment is materialized. The 13 GB CFE data set under `.claude/data/conda-forge-expert/` (`cf_atlas.db` and `cf_atlas_meta.json` among it) is per checkout (`.claude/skills/conda-forge-expert/scripts/_paths.py:66-70`), and no row checks it. `GH_TOKEN` comes from the operator's shell profile or the untracked `.env.github`, and unset it leaves GitHub probes at 60 requests an hour, which fail open. The loop-home root is hard-coded as `~/.bmad-loops` in eight places, the session hook's deletion guard among them (`.claude/hooks/pre-shell.py:1251`, `:1477-1483`), and only three honour `BMAD_LOOP_HOME_ROOT`; marshal Story 136.1 gives `pyforge-core` one resolver (spec-pyforge-core:CAP-15). tmux, bmad-loop's spin multiplexer, is declared for `pyforge-guild` on linux-64 only (`pixi.toml:1030-1032`), while `scripts/loop_stall_check.py:131` and `scripts/fleet_scan.py:545` call a bare `tmux`. `docs/governance/machine-readiness.yaml` has no row for any of these; its 24 desktop rows are pinned in `DESKTOP_ROWS` (`src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py:39-44`). Two broken windows sit beside them: the data file's header (`machine-readiness.yaml:29`) and `machine.py`'s docstring (`:6-9`) list twelve probe kinds, but `_PROBE_KEYS` holds thirteen (`machine.py:86-103`): `tmpdir-on-disk` is missing from both lists.

**Approach:** Six data rows, no new probe kind and no new profile. Each row sits in `desktop` as `severity: advisory`, so it never changes an exit code; each reads by presence and never prints a value (CAP-183). Tests first, shown red.

| Row | Class | Probe kind (closed list) | What it reads |
|---|---|---|---|
| `claude-instruction-mode` | configuration | `command`: `python3 scripts/claude_instruction_mode_check.py` | `claude --version` and the `instructionFiles` option in `~/.claude/settings.json`, through the existing script; exit 0 when the mode is pinned or no `claude` is on PATH, 1 when it is not pinned. It declares an exit note for 1 and for 2, every exit the script has besides 0 (`claude_instruction_mode_check.py:101-150`), and no `stdout_match`, so `_probe_command` (`machine.py:751-762`) never puts the script's output, which quotes the setting's value (`:137-147`), in the detail line (review, D list) |
| `mcp-conda-forge-server` | usable | `command`, `env: local-recipes`: `python -c "import ast, mcp.server.mcpserver; ast.parse(open('.claude/tools/conda_forge_server.py', encoding='utf-8').read())"` | that the environment the tracked MCP configs launch the server in is materialized, imports the MCP SDK the server uses (`conda_forge_server.py:17`) and parses the script; `blocked` when the environment is not materialized |
| `cfe-data` | usable | `file`, twice: `.claude/data/conda-forge-expert/cf_atlas.db` and `.claude/data/conda-forge-expert/cf_atlas_meta.json` | that this checkout's CFE data set exists; the files' content is never read |
| `gh-token` | configuration | `env-or-file`: `var: GH_TOKEN`, `file: .env.github` | whether `GH_TOKEN` is set in the environment or is a key of the untracked `.env.github`; the value is never read out |
| `loop-homes` | configuration | `command`, `env: pyforge-guild`: a `python -c` that calls core's loop-home resolver and exits 0 only when the root it names is a directory | the root `pyforge-core`'s resolver names (`BMAD_LOOP_HOME_ROOT`, else `~/.bmad-loops`), read through marshal Story 136.1's function; nothing under the root is read |
| `tmux` | software | `command`, `env: pyforge-guild`: `tmux -V`; `platforms: [linux-64, osx-arm64]` | that `tmux` resolves inside the environment marshal's spin and the loop detectors run in (the environment's own on linux-64, else the host's) |

Remedies: `claude-instruction-mode`, operator, `pixi run -e pyforge-guild claude-instruction-mode-check`, with the setting named in the note and `docs/how-to/configure-your-coding-agent.md` as its doc; `mcp-conda-forge-server`, agent, `pixi install --frozen -e {env}`, noting the environment's size; `cfe-data`, operator, `pixi run -e local-recipes bootstrap-data --profile maintainer` (about 13 GB); `gh-token`, operator, `export GH_TOKEN="$(gh auth token)"` in the shell profile; `loop-homes`, operator, `pixi run -e pyforge-guild marshal init <station-slug>`, noting it matters only for `marshal factory dispatch` and `spin`; `tmux`, operator, `pixi global install tmux`. The session hook's loop-home guard reads the same resolver, loaded the way `_cutover_root()` loads `pyforge.core.cutover_root` (stdlib only, from this tree's core source). **It guards both roots (review finding B6):** the root the resolver names for the session's environment (`loop_home_root()`, `BMAD_LOOP_HOME_ROOT` when set) and the default it names for an empty environment (`loop_home_root(environ={})`, `~/.bmad-loops`). Guarding the override alone would let `rm -rf ~/.bmad-loops/<home>` pass whenever the variable names another root, weakening today's floor (`pre-shell.py:1251`, `:1477-1483`). Moving the guard is a governance act on `docs/governance/guild-roster.json` (planner's call of 2026-11-30): the `trigger` of `protected-ref-deletion` reads "rm -rf or git worktree remove under ~/.bmad-loops/, and under BMAD_LOOP_HOME_ROOT when it is set (both roots pyforge-core's loop-home resolver names)" where it now reads "under ~/.bmad-loops/", landed with the matcher in one commit; the id and the reason do not change, and no id is added. `AGENTS.md:235`'s "any `~/.bmad-loops/` loop home" reads "any loop home (under `~/.bmad-loops/`, or under `BMAD_LOOP_HOME_ROOT` when it is set)" in the same commit. Marshal Story 136.1 never edits the hook: it pins `pre-shell.py:1251` in `tests/scripts/test_loop_home_has_one_resolver.py` until this Story moves the guard, and this Story drops that pin (the pins only shrink). The header at `machine-readiness.yaml:29` and `machine.py`'s docstring name all thirteen kinds. `DESKTOP_ROWS` gains the six ids, and `docs/how-to/bootstrap-a-machine-with-steward.md` is re-verified against the data file.

Ledger key: `158-6-steward-init-says-whether-this-machine-has-the-instruction-mode-mcp-cfe-data-credentials-loop-homes-and-tmux`. Type / Effort / Deps: feature / M / marshal 136.1 (core's loop-home resolver; same PR, hand order), 158.1 (hand order). Flag: `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-183, amended 2026-11-30 (Epic 158: six advisory desktop rows); spec-pyforge-steward CAP-165, amended 2026-11-30 (the hook's loop-home guard reads core's resolver), and amended again that day on the planning review (ruling D42: it guards both roots the resolver names, so an override never unguards the default); spec-pyforge-core:CAP-15 (the resolver), realized; spec-pyforge-scribe:CAP-27 (the `AGENTS.md` line), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- A new requirement is a row; no new probe kind and no new profile.
- Every new row is `advisory`; a row reports by presence and never prints a value it checks.
- `steward init` still installs nothing and writes nothing.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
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
**Then** with fakes, `steward init` reports each new row `ok` when its thing is present and `fail` with its named remedy and `who` when it is absent (`mcp-conda-forge-server` `blocked` when `local-recipes` is not materialized, `tmux` `na` on win-64), and the desktop verdict and exit code do not move for any of them; the loop-home row passes for a `BMAD_LOOP_HOME_ROOT` that exists and fails for one that does not; and the hook denies `rm -rf <root>/pyforge-x` for a `BMAD_LOOP_HOME_ROOT` root, for `~/.bmad-loops` when the variable is unset, and still for `~/.bmad-loops/pyforge-x` when the variable names a temporary directory, each with `protected-ref-deletion`'s roster reason; and the `claude-instruction-mode` row's detail never carries the script's output, for exit 0, 1 and 2, with a fake runner whose output holds a sentinel setting value
**And** the data meta-test pins the six ids in `DESKTOP_ROWS`, each row's kind, class, `advisory` and `who`; `steward init --profile desktop --json` on this machine lists all six; `AGENTS.md` names both roots; the bootstrap how-to is current; and steward's suites pass

- **AC1 — The rows and the data hold (CAP-183's success command).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward env PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts pytest src/shared/packages/pyforge-steward/tests/unit/test_machine.py src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py -q
  ```

- **AC2 — The new cases exist and were red first.** Expected: exit 0, at least 12 selected; the Spec Change Log records the same command's exit 1 before the rows.

  ```bash
  pixi run --frozen -e pyforge-steward env PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts pytest src/shared/packages/pyforge-steward/tests/unit/test_machine.py src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py -q -k "claude_instruction_mode or mcp_conda_forge_server or cfe_data or gh_token or loop_homes or tmux or probe_kinds"
  ```

- **AC3 — This machine's report lists the six rows, and they never decide the verdict.** Expected: exit 0 from the second command, which reads the first's exit code: 0 or 1, never 2 or 3. `TMPDIR` is the on-disk scratch the Boundaries name.

  ```bash
  pixi run -e pyforge-steward steward init --profile desktop --json > "${TMPDIR:?}/init-desktop.json"; echo "$?" > "${TMPDIR:?}/init-desktop.rc"
  ```

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import json,os,sys; t=os.environ['TMPDIR']; d=json.load(open(t+'/init-desktop.json')); rc=int(open(t+'/init-desktop.rc').read()); c={x['id']:x for x in d['checks']}; w=('claude-instruction-mode','mcp-conda-forge-server','cfe-data','gh-token','loop-homes','tmux'); sys.exit(0 if rc in (0,1) and all(i in c and c[i]['status'] in ('ok','fail','blocked','skipped','na') for i in w) else 1)"
  ```

- **AC4 — The hook's loop-home guard follows the resolver and keeps the default.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`; it is not in `scripts-lib-test.txt`), so it runs there (review finding B13). Expected: exit 0 from both, and no `SKIPPED` line. Red first: the new functions fail on the unchanged hook, and the Spec Change Log names each.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest -q -rs "tests/scripts/test_pre_shell_hook.py::test_158_6_loop_home_under_the_override_root_denied_with_its_reason" "tests/scripts/test_pre_shell_hook.py::test_158_6_default_loop_home_still_denied_while_the_override_names_another_root" "tests/scripts/test_pre_shell_hook.py::test_158_6_default_loop_home_denied_with_no_override"
  ```

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs
  ```

- **AC4b — The roster's trigger names the resolver's root, and 136.1's pin on the hook is gone.** Expected: exit 0 from each; the hook's run-time assertion that its matchers equal `session_denials` still holds (AC4's run).

  ```bash
  python3 -c "import json,sys; d=json.load(open('docs/governance/guild-roster.json')); t=[r for r in d['session_denials'] if r['id']=='protected-ref-deletion'][0]['trigger']; a=open('AGENTS.md').read(); sys.exit(0 if 'BMAD_LOOP_HOME_ROOT' in t and '~/.bmad-loops/' in t and ('any '+chr(96)+'~/.bmad-loops/'+chr(96)+' loop home') not in a else 1)"
  ```

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_loop_home_has_one_resolver.py -q -rs
  ```

  ```bash
  python3 -c "import sys; sys.exit(0 if '.claude/hooks/pre-shell.py' not in open('tests/scripts/test_loop_home_has_one_resolver.py').read() else 1)"
  ```

- **AC5 — The how-to, the instruction surface and its paths are current.** Expected: exit 0 each.

  ```bash
  pixi run -e pyforge-guild docs-currency-check
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  pixi run -e pyforge-guild governance-currency
  ```

- **AC6 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

- **AC7 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC8 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-183 and CAP-165 (each amended 2026-11-30, Epic 158; CAP-165 again on the planning review, ruling D42: the guard covers both roots); spec-pyforge-core:CAP-15 (realized); spec-pyforge-scribe:CAP-27 (realized, the `AGENTS.md` line); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D30 (as amended by D37), D31 and D42 of 2026-11-30; the gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` § 5 and § 6, Phase 3, item 20 (no ruling of its own). Moving the hook's loop-home guard changes the `trigger` text of the `session_denials` entry `protected-ref-deletion`, a governance act; the operator's approval of the Phase 3 planning commit is that act (the planner's call of 2026-11-30, gap analysis § 1).
- Review: the Phase 3 planning review of `5018d3cb6f`, findings B1, B6, B13 and C2 and its D list (`AGENTS.md:235`; the instruction-mode detail line).
- Epic: Epic 158, minted with this story.
- Ledger key: `158-6-steward-init-says-whether-this-machine-has-the-instruction-mode-mcp-cfe-data-credentials-loop-homes-and-tmux`.
- Landing: branch `harness-parity-phase3`, one PR for Phase 3's ready Stories (ruling D30, as amended by D37); one writer at a time. Hand order: after marshal Story 136.1 and Story 158.1. Its `AGENTS.md` edit lands after Story 158.2's and before scribe Story 43.3's, then 43.2, 43.1 and 43.4 (review finding B1).
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: the resolver's call site is `spec-pyforge-core`'s contract (the Spec lives in the marshal project, `specs/spec-pyforge-core/`), which gets a memlog line naming the two callers this Story adds; `AGENTS.md` is `spec-pyforge-scribe`'s surface (a memlog line).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the Fable review passes it, then `ready-for-dev`. The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented. The resolver's module and function name are marshal Story 136.1's; this spec writes them as that Story lands them.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. The hook's guard covers both roots the resolver names, the default always, so an override never unguards `~/.bmad-loops` (B6); the roster trigger and `AGENTS.md:235` say so, and `AGENTS.md` joins the surface. The `claude-instruction-mode` row declares an exit note for each non-zero exit, so its detail never quotes the setting. Deny tests assert `protected-ref-deletion`'s reason and AC4 names its functions (C2); `tests/scripts` files run in `pyforge-ci` (B13); the hand order is the one list (B1). Still `draft`.
