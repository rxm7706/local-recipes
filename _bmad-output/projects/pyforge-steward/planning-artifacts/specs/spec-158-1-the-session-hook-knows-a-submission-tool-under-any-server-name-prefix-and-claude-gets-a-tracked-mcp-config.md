---
title: '158.1: the session hook knows a submission tool under any server-name prefix, and Claude gets a tracked MCP config'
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
  - '.mcp.json'
  - '.gitignore'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'docs/governance/guild-roster.json'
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

**Problem:** The hook's MCP rule reads one spelling of one server name. `match_outward_mcp_submission` (`.claude/hooks/pre-shell.py:2265-2276`) denies only the three exact names in `_MCP_OUTWARD_TOOLS` (`:1706-1712`), `mcp__conda_forge_server__<tool>`. `_mcp_full_name` (`:117-131`) also reads Cursor's `MCP:<tool>` and a bare tool name beside `mcp_server_name`, and nothing else. A server registered under a prefix passes: a Claude plugin's server is named `mcp__plugin_<plugin>_<server>__<tool>` (this session's own tool list carries `mcp__plugin_pdf-viewer_pdf__display_pdf`). So does another harness's spelling: Gemini CLI names MCP tools `mcp_<server>_<tool>` (research `01-harness-capability-matrix.md` § 4d), and Cursor displayed `conda_forge_server-submit_pr` in its live run (Story 156.5's Spec Change Log, 2026-11-30). Claude's own registration cannot even reach the hook for a prefixed name: `.claude/settings.json:74` matches the three exact names only. MCP registration for Claude lives only in the operator's `~/.claude.json`, with absolute `.pixi` paths (gap analysis § 5, item 5), and the how-to says the repository tracks no `.mcp.json` (`docs/how-to/configure-your-coding-agent.md:87`). Ruling D10 lets a tracked config list the full tool set once that harness's MCP denial is live-verified. Claude's is: `claude.toml`'s `hook_live_verified_evidence` names a denied `mcp__conda_forge_server__submit_pr` without `dry_run` (`outward-mcp-submission`, 2026-11-30). One trap sits under the root file. `/.mcp.json` is ignored (`.gitignore:36-40`) because `marshal init` renders each policy-declared server into a loop home's root `.mcp.json`, copy-when-absent (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py:471-505`), and marshal's preflight then reads each declared server's entry from that file (`cli/init.py:536-590`); `marshal-policy.toml:1083` declares `marshal`. Loop homes are clones of this repository (`~/.bmad-loops/pyforge-marshal` has `origin` on it). A tracked `.mcp.json` replaces the home's ignored render on its next fast-forward, and if it lacks `marshal`, the home's preflight reds with `MRS-PREFLIGHT-012`.

**Approach:** Tests first, shown red. One parser in the hook, `_mcp_submission_tool(name, server=None)`, returns the submission tool's short name when a call names a `conda_forge_server` submission tool in any spelling: `mcp__<server>__<tool>`, `mcp_<server>_<tool>`, `<server>-<tool>`, `<server>/<tool>`, `<server>.<tool>`, Cursor's `MCP:<tool>`, and a bare `<tool>` with `mcp_server_name`. The server matches when, lower-cased with `-` read as `_`, it is `conda_forge_server` or ends in `_conda_forge_server` (a prefix such as `plugin_cfe_conda_forge_server`), or when the spelling names no server (Cursor's `MCP:<tool>`, as today: over-deny only). `_is_gated_tool`, `build_context` and `match_outward_mcp_submission` call it, and `_MCP_OUTWARD_TOOLS` goes. The rule itself does not move: `migrate_to_v1` is always denied, and `submit_pr` or `prepare_submission_branch` is allowed only with `dry_run: true`. `.claude/settings.json:74`'s matcher becomes the pattern `mcp__.*conda_forge_server__(submit_pr|prepare_submission_branch|migrate_to_v1)`. The roster's `outward-mcp-submission` `trigger` names the spellings and the prefix rule (a governance act on `docs/governance/guild-roster.json`; its `id` and `reason` do not change, and this Story adds no id). Then a tracked root `.mcp.json`, force-added (`/.mcp.json` stays ignored, so a home's render stays untracked until it fast-forwards; the `.gitignore:36-40` comment says the root file is tracked and why). It holds Claude Code's documented fields only and repo-relative commands: `conda_forge_server` launched as `.cursor/mcp.json` launches it (`pixi run --frozen -e local-recipes python .claude/tools/conda_forge_server.py`), with its full tool set. It never lists `marshal`: marshal's MCP server carries `marshal_preserve_push`, an outward push no hook gates (planner's call of 2026-11-30, recorded in the gap analysis § 1). Marshal Story 136.4 merges marshal's entry into the tracked file inside each loop home, so a home's preflight still finds `[mcp_servers.marshal]`; this Story depends on it. A live-tree meta-test, `tests/meta/test_tracked_mcp_configs.py`, holds every tracked MCP config to D10 from one table: its path, its format, the harness profiles whose MCP denial it needs, and the fields that harness documents. Cursor's two checkers and their fixture cases move into it from `test_cursor_mcp_config.py`, which goes; Stories 158.2, 158.3 and 158.5 add their rows. Last, one Claude Code session started after the change is denied `mcp__conda_forge_server__submit_pr` for a recipe that does not exist, with no `dry_run`, and the denial is recorded below; `claude.toml`'s record does not move.

Ledger key: `158-1-the-session-hook-knows-a-submission-tool-under-any-server-name-prefix-and-claude-gets-a-tracked-mcp-config`. Type / Effort / Deps: feature / M / steward 156.5 and 156.6 (done); marshal 136.4 (loop homes merge marshal's entry into the tracked `.mcp.json`; same PR, lands first or in this commit). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 (Epic 158: the MCP rule reads any spelling and any server-name prefix; the tracked `.mcp.json`); spec-pyforge-mason:CAP-25 (the MCP surface) and spec-pyforge-marshal:CAP-306 (the record this Story reads), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Keep one script for every harness.
- Keep the rule's reach: a name that is not a `conda_forge_server` submission tool in any spelling stays allowed.
- Repo-relative commands only in `.mcp.json`.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never change `.claude/tools/conda_forge_server.py` (ruling D29).
- Never copy the operator's `~/.claude.json`.
- Never write or delete a file under a loop home: a home's untracked `.mcp.json` is the operator's to remove if it ever blocks a fast-forward.
- Never add or remove a `session_denials` id in this Story.
- Never make a live submission call with arguments the server could act on.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the hook denies only `mcp__conda_forge_server__<tool>`, Cursor's `MCP:<tool>` and a bare name beside `mcp_server_name` (`pre-shell.py:117-131`, `:1706-1712`, `:2265-2276`), `.claude/settings.json:74` matches the three exact names, and the repository tracks no `.mcp.json`
**When** one parser reads a `conda_forge_server` submission tool in every harness spelling and under any server-name prefix ending in `conda_forge_server`, Claude's matcher becomes a pattern of the same reach, the roster's `trigger` says so, and a force-added root `.mcp.json` registers `conda_forge_server` (full tool set, Claude's MCP denial being live-verified) through `pixi run --frozen`, and no `marshal` entry
**Then** the hook's tests deny `submit_pr` without `dry_run` and `migrate_to_v1` in each spelling (`mcp__plugin_cfe_conda_forge_server__submit_pr`, `mcp_conda_forge_server_submit_pr`, `conda_forge_server-submit_pr`, `conda-forge-server/submit_pr`, `conda_forge_server.migrate_to_v1`, `MCP:submit_pr`), allow `submit_pr` with `dry_run: true`, allow `mcp__linear__submit_pr` and `linear-submit_pr`, deny an unknown payload naming `mcp__plugin_cfe_conda_forge_server__submit_pr` (fail closed), and hold that `.claude/settings.json`'s MCP matcher matches every prefixed Claude spelling above and no other server's tool
**And** a live-tree meta-test reds a tracked MCP config that is untracked, names a submission tool, carries an absolute or home path or a field its harness does not document, registers `conda_forge_server` while a profile it needs has no record naming a denied `conda_forge_server` submission call, or (for `.mcp.json`) lists `marshal` or any server other than `conda_forge_server`; one Claude Code session started after the change is denied the live call; and the how-to names the file

- **AC1 — Every spelling is denied, and only the submission tools.** Expected: exit 0, and no `SKIPPED` line. CI runs this file in the stdlib lane (`pyforge-doctor-scripts-test`) too.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs
  ```

- **AC2 — The new cases exist and were red first.** Expected: exit 0, at least 12 selected; the Spec Change Log records the same command's exit 1 on the unchanged hook.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs -k "server_name_prefix or claude_settings_mcp_matcher"
  ```

- **AC3 — The denial forms hold, where CI runs them.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild scripts-lib-test
  ```

- **AC4 — The roster's governance act is made and adds no id.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c 'import json,sys; d=json.load(open("docs/governance/guild-roster.json")); r={x["id"]:x for x in d["session_denials"]}; t=r["outward-mcp-submission"]["trigger"]; sys.exit(0 if "prefix" in t and "conda_forge_server" in t and r["outward-mcp-submission"]["applies_to"]=="mcp" else 1)'
  ```

- **AC5 — Every tracked MCP config holds to D10, `.mcp.json` included.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py -q -rs
  ```

- **AC6 — The file is tracked.** Expected: exit 0.

  ```bash
  git ls-files --error-unmatch .mcp.json
  ```

- **AC7 — Claude's record still holds.** Expected: exit 0, and no `SKIPPED` line.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs
  ```

- **AC8 — The how-to is current.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild docs-currency-check
  ```

- **AC9 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC10 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30, Epic 158); spec-pyforge-mason:CAP-25 and spec-pyforge-marshal:CAP-306 (realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D8, D10, D21 and D29 of 2026-11-29, and D30 and D31 of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, item 16b).
- Epic: Epic 158, minted with this story.
- Ledger key: `158-1-the-session-hook-knows-a-submission-tool-under-any-server-name-prefix-and-claude-gets-a-tracked-mcp-config`.
- Landing: branch `harness-parity-phase3`, one PR for all of Phase 3 (ruling D30); one writer at a time. Hand order: before Stories 158.2 to 158.5, which add rows to its meta-test and spellings to its fixtures.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: `.gitignore` is herald's surface (a `spec-pyforge-herald` memlog line). Marshal's AD-43 render seam meets the tracked `.mcp.json` in loop homes through marshal Story 136.4, which lands before this Story or in its commit.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the Fable review passes it, then `ready-for-dev` (ruling D31: Claude is on this machine). The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented.
