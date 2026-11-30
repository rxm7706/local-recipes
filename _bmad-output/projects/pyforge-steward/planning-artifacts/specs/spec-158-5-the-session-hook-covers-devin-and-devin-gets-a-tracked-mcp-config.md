---
title: '158.5: the session hook covers Devin, and Devin gets a tracked MCP config'
type: 'feature'
created: '2026-11-30'
status: 'blocked'
story: 158-5-the-session-hook-covers-devin-and-devin-gets-a-tracked-mcp-config
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.devin/hooks.v1.json'
  - '.devin/mcp_config.json'
  - '.claude/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/fixtures/devin_hooks/'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/devin.toml'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - '.github/workflows/pyforge-station-tests.yml'
  - 'docs/reference/github-workflows.md'
  - 'AGENTS.md'
  - 'docs/governance/guild-roster.json'
  - 'docs/how-to/configure-your-coding-agent.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-5-the-session-hook-covers-devin-and-devin-gets-a-tracked-mcp-config.md'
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

**Problem:** Devin is a first-class harness (ruling D21) with no deny surface here. Devin CLI reads `.devin/hooks.v1.json`, and also picks up `.claude/settings.json` hooks in Claude Code's format by default (`read_config_from.claude`). Its `PreToolUse` deny is `{"decision": "block", "reason": ...}` or exit 2; any other non-zero exit is logged, not blocking. Its matcher is a regex on `tool_name`, and its shell tool is `exec` (research `01-harness-capability-matrix.md` § 5d). Cloud Devin runs hooks only through plugins (§ 5d). Project MCP servers live in `.devin/mcp_config.json` (§ 5g). The hooks Devin imports from `.claude/settings.json` match `Bash` and `Edit|Write|NotebookEdit` (`.claude/settings.json`'s `PreToolUse`), so Devin's `exec` never reaches the hook. A Devin payload that does reach it, with `hook_event_name: "PreToolUse"` and `tool_name: "exec"`, takes `detect()`'s Claude branch and returns `("claude", "other")` (`.claude/hooks/pre-shell.py:158-166`), which `main()` allows (`:2551-2552`). An edit that does match is answered in Claude's nested shape (`emit_deny`, `:2487-2501`) with exit 0, which Devin does not document reading. AGENTS.md (`:254`) and the roster's comment (`docs/governance/guild-roster.json:372`) say Devin has no verified deny surface. Marshal's `devin.toml` is a declared stub: binary `devin`, a guessed argv, `verified = false`, no record (`harness_profiles/devin.toml`). Devin is not installed on this machine (ruling D31): this Story is minted blocked.

**Approach:** Once the operator's install unblocks it, and marshal Story 136.6 has corrected `devin.toml`'s argv from the installed CLI (review finding C9), follow Story 156.5's path. The governance text waits for the record (review finding C8).
1. **Capture.** A throwaway probe in a scratch workspace, never committed, logs the stdin Devin CLI sends to a `PreToolUse` hook for `exec`, each file-write and delete tool, a read and a `conda_forge_server` MCP call, both from `.devin/hooks.v1.json` and from the hooks it imports from `.claude/settings.json`. It records the fields that tell a Devin payload from Claude's and which output and exit code block. It also records whether Devin CLI's `read_config_from.claude` imports the root `.mcp.json`, which Story 158.1's meta-test table needs. The scrubbed payloads become `tests/scripts/fixtures/devin_hooks/payloads-<devin version>.json`.
2. **Tests first, shown red.**
3. **The hook reads Devin.** `detect()` reads a Devin payload by the fields the capture shows, as `devin`: `exec` as a shell, the write and delete tools as edits, an MCP tool through Story 158.1's parser. `emit_deny` answers in Devin's shape, `{"decision": "block", "reason": <reason>}`, with exit 2. A gated Devin tool whose input the hook cannot read is denied, naming the hook (fail closed). Each deny test asserts that the reason equals the roster entry's `reason` for the named id (review finding C2).
4. **The hook file.** `.devin/hooks.v1.json` registers the script on `PreToolUse` with a matcher over the captured shell, write, delete and MCP tool names.
5. **Live verification, last.** One Devin CLI session in this worktree, launched with the argv marshal Story 136.6 recorded in `devin.toml`, with a scratch, untracked MCP config that launches `conda_forge_server`, is denied a write to a `SPEC.md` path, the shell command `pixi add no-such-package-hook-live-probe-158-5`, and `submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-5` with no `dry_run` (ruling D29). An ordinary write is allowed.
6. **The record.** Only then: `hook_live_verified` and its evidence, which names the argv the session ran with, go into marshal's packaged `devin.toml`, and marshal's live-tree test gains `devin`. The profile's `argv` and `verified` stay marshal Story 136.6's.
7. **The governance text, after the record (C8).** The governance act on the roster's `$comment_session_denials`, and `AGENTS.md`'s session-guardrails text, name Devin's deny; no `session_denials` id is added. This Story lands after scribe Story 43.1's cut (ruling D37), so its `AGENTS.md` edit goes where 43.1 moved the session-guardrails section, under scribe Story 43.4's cap test.
8. **The MCP config, only with the MCP denial (ruling D40).** The tracked `.devin/mcp_config.json` lists `conda_forge_server` with its full tool set, launched as `.cursor/mcp.json` launches it, repo-relative, with a row in Story 158.1's meta-test (profile `devin`). If the live MCP denial is not observed, no record is written (D29), no `.devin/mcp_config.json` is tracked at all (never an empty server list, never a per-tool filter), and the Story stops for the operator (D10, D40).

**Blocked (ruling D31).** The exact act that unblocks this Story: the operator installs the Devin CLI on this machine, so `devin --version` exits 0 from the host PATH, and signs it in, giving a Devin session with access to a clone of this repository. The CLI is what reads `.devin/hooks.v1.json` and what marshal's `devin.toml` launches; a cloud Devin session alone does not load the repository's hook file. The same install unblocks marshal Story 136.6, which corrects `devin.toml`'s guessed argv from the installed CLI before this Story's live session uses it. Only the operator flips the ledger key from `blocked`.

Ledger key: `158-5-the-session-hook-covers-devin-and-devin-gets-a-tracked-mcp-config`. Type / Effort / Deps: feature / L / 158.1, marshal 136.6 (Devin's dispatch profile, corrected from the installed CLI; blocked with this Story; lands first or in its commit). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 (Epic 158: Devin's `PreToolUse` deny, its live-verification record and its tracked MCP config), and amended again that day on the planning review (rulings D40 and D42: no tracked MCP config without the live MCP denial); spec-pyforge-marshal:CAP-306 (the field it writes), realized; spec-pyforge-mason:CAP-25 (the MCP surface), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- Record a live verification only from a live denial, with the session's date and the evidence path.
- Keep one script for every harness; the earlier harnesses' fixtures still pass unchanged.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never start this Story while its ledger key reads `blocked`, and never flip that key: the operator does.
- Never install Devin or sign it in on the operator's behalf.
- Never record Devin as verified from documentation alone, or without all three live denials (D29).
- Never write the governance text before the record exists (C8).
- Never track `.devin/mcp_config.json` without the live MCP denial, and never an empty or filtered one in its place (D40).
- Never make a live submission call with arguments the server could act on.
- Never change `devin.toml`'s `argv` or `verified` in this Story; marshal Story 136.6 does.
- Never deny a non-gated tool for an unknown payload, or add a `session_denials` id.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no `.devin/hooks.v1.json` exists, Devin's `exec` never reaches the hook through the imported Claude matchers, a Devin `PreToolUse` payload reads as `("claude", "other")` and is allowed (`pre-shell.py:158-166`, `:2551-2552`), and `devin.toml` has no record
**When** Devin's payload shapes are captured into fixtures, `detect()` reads them, `emit_deny` answers in Devin's shape with exit 2, a gated tool the hook cannot read is denied, and `.devin/hooks.v1.json` registers the script on `PreToolUse`
**Then** the hook's tests, from the captured fixtures, deny a Devin write to a governed path, a gated `exec` command and a `conda_forge_server` `submit_pr` without `dry_run`, each with exit 2 and Devin's `block` shape carrying the roster entry's reason for that id; deny a gated tool with unreadable input, naming the hook; allow a read, an ordinary write and `submit_pr` with `dry_run: true`; and hold that `.devin/hooks.v1.json`'s matcher matches every captured gated tool name
**And** one live Devin CLI session is denied a governed write, a gated shell command and a `conda_forge_server` submission call, and only then is the record written into marshal's packaged `devin.toml`; marshal's live-tree test holds it; only then do the `AGENTS.md` session-guardrails text and the roster comment name Devin's deny surface, and the tracked `.devin/mcp_config.json` list `conda_forge_server`

- **AC1 — Devin's shapes are read and denied.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`), so it runs there (review finding B13). Expected: exit 0, and no `SKIPPED` line.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs
  ```

- **AC2 — The Devin cases exist, assert the reason, and were red first.** Expected: exit 0, at least 9 selected; the Spec Change Log records the same command's exit 1 on the unchanged hook, naming each red test.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs -k devin
  ```

- **AC3 — The record is written, with the MCP denial.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import tomllib,sys; p=tomllib.load(open('src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/devin.toml','rb')); e=str(p.get('hook_live_verified_evidence','')); sys.exit(0 if p.get('hook_live_verified') and 'spec-158-5' in e and all(i in e for i in ('direct-write-governed-path','pixi-add-or-update','outward-mcp-submission','conda_forge_server')) else 1)"
  ```

- **AC4 — Marshal's live-tree half holds the record.** Expected: exit 0 from both, and no `SKIPPED` line from the first.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs
  ```

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC5 — The tracked Devin MCP config holds to D10.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py -q -rs
  ```

- **AC6 — Both files are tracked.** Expected: exit 0.

  ```bash
  git ls-files --error-unmatch .devin/hooks.v1.json .devin/mcp_config.json
  ```

- **AC7 — The roster's governance act is made and adds no id.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c 'import json,sys; d=json.load(open("docs/governance/guild-roster.json")); c=" ".join(d["$comment_session_denials"]); sys.exit(0 if "Devin" in c and ".devin/hooks.v1.json" in c else 1)'
  ```

- **AC8 — The instruction surface and the how-to still hold.** Expected: exit 0 from both.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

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

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30, Epic 158); spec-pyforge-marshal:CAP-306 and spec-pyforge-mason:CAP-25 (realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D8, D9, D10, D21 and D29 of 2026-11-29, and D30, D31, D37, D40 and D42 of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, items 13c and 16b).
- Review: the Phase 3 planning review of `5018d3cb6f`, findings A1, A4, B1, B13, C2, C8 and C9.
- Epic: Epic 158, minted with this story.
- Ledger key: `158-5-the-session-hook-covers-devin-and-devin-gets-a-tracked-mcp-config` (`blocked` until the operator's install; see Intent).
- Landing: not in the Phase 3 PR. Ruling D37 (amending D30): this Story lands later, in its own PR, once the operator unblocks Devin, with marshal Story 136.6 (blocked with it) landing first or in its commit. Its `AGENTS.md` edit lands onto the file scribe Story 43.1 cut, under Story 43.4's cap test. One writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governor: the packaged profile and the marshal test are `spec-pyforge-marshal`'s surface, so that Spec gets its memlog line and scoped stamp with this Story's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `blocked` (ruling D31: Devin is not installed on this machine); the unblocking act is named in the Intent. The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. This Story depends on marshal Story 136.6, which corrects `devin.toml`'s guessed argv from the installed CLI, and lands with it in its own PR once unblocked, onto the cut `AGENTS.md` (C9, D37, B1). The governance text follows the record (C8). No `.devin/mcp_config.json` is tracked without the live MCP denial (D40). The capture records whether Devin CLI imports the root `.mcp.json`, for Story 158.1's table. Deny tests assert the roster reason (C2), and the hook's tests run in `pyforge-ci` (B13). Still `blocked`.
