---
title: '158.2: the session hook covers Antigravity, live-verified with agy, and Antigravity gets a tracked MCP config'
type: 'feature'
created: '2026-11-30'
status: 'draft'
story: 158-2-the-session-hook-covers-antigravity-live-verified-with-agy-and-antigravity-gets-a-tracked-mcp-config
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.agents/hooks.json'
  - '.agents/mcp_config.json'
  - '.claude/hooks/pre-shell.py'
  - '.gitignore'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/fixtures/antigravity_hooks/'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/antigravity.toml'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - '.github/workflows/pyforge-station-tests.yml'
  - 'docs/reference/github-workflows.md'
  - 'AGENTS.md'
  - 'docs/governance/guild-roster.json'
  - 'docs/how-to/antigravity-developer-startup.md'
  - 'docs/how-to/configure-your-coding-agent.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-2-the-session-hook-covers-antigravity-live-verified-with-agy-and-antigravity-gets-a-tracked-mcp-config.md'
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

**Problem:** Antigravity is a first-class harness (rulings D16 and D21) and the next in the rollout after Cursor (D21, D31: `agy` is on this machine). Nothing denies anything in it. The repository registers no `.agents/hooks.json`, and `/.agents/` is ignored (`.gitignore:953-957`). Antigravity's hook input has a shape `detect()` has never seen: the tool is `toolCall.name` with `toolCall.args`, beside `workspacePaths` and `conversationId`, and no `tool_name` (Antigravity's hooks page, read 2026-11-30). So `detect()` (`.claude/hooks/pre-shell.py:146-182`) returns `unknown`/`other` for it, and `_is_gated_tool` (`:134-143`), which reads only `tool_name`, cannot fail it closed: every Antigravity call would be allowed. The installed CLI is `agy` 1.1.19 (`agy --version`, 2026-11-30, `/home/rxm7706/.local/bin/agy`); its own changelog says hook input gained `hookEventName`, `cwd` and `toolCall.id` only in 1.5.4, so the payload on this machine carries no event name. A deny is the JSON `{"decision": "deny", "reason": ...}`; the docs define no hook exit codes. The file maps hook names to events, so a top-level `"hooks"` or `"$comment"` key would load as a hook of that name (the `agy plugin validate` notes in `agy changelog`). Antigravity is barely named where the deny surface is described: AGENTS.md (`:254`), the hook's docstring (`pre-shell.py:18-22`) and the roster's comment (`docs/governance/guild-roster.json:372`) name Gemini CLI, Copilot CLI and Devin as the harnesses with no verified deny surface, and do not name Antigravity at all; only `docs/how-to/antigravity-developer-startup.md:33-35` says Antigravity has none. Ruling D9 keeps marshal's Antigravity profile (minted by marshal Story 136.2) refused until this Story records a live denial in it. `agy` loads hooks only in a folder it trusts, matched by exact path, and marshal writes that trust only for the exact path `dispatch_worktree_path()` returns for a dispatch run (operator ruling D38 of 2026-11-30, restating D34; marshal Story 136.2). No dispatch worktree lies under a loop home: dispatch puts it at `<primary checkout>/.worktrees/dispatch-<slug>-<key>` (`core/dispatch.py:600-607`).

**Approach:** Follow Story 156.5's path. The governance text waits for the record (review finding C8).
1. **Capture.** A throwaway probe in a scratch workspace, never committed, logs the stdin `agy` sends to a `PreToolUse` hook for a shell command, each file-write tool (`write_to_file`, `replace_file_content`, `multi_replace_file_content`, and any delete tool the session offers), a read, and a `conda_forge_server` MCP call. It also records which output and exit code `agy` treats as a block, whether a relative hook command resolves, and the MCP tool's name in the payload. The scrubbed payloads (ids zeroed, no email, transcript or home path) become `tests/scripts/fixtures/antigravity_hooks/payloads-<agy version>.json`. If the operator updates `agy` to 1.5.4 or later first, the probe captures that version too and both files are kept.
2. **Tests first, shown red.**
3. **The hook reads Antigravity.** `detect()` reads a payload whose `toolCall` is an object with a string `name` as Antigravity's: when `hookEventName` is present it must be `PreToolUse`; the shell tool reads as `bash`, the write and delete tools as `edit_write`, and an MCP tool, through Story 158.1's parser, as `mcp`. `build_context` takes the command and the path from the `args` keys the fixture shows, and the cwd from `cwd`, else `workspacePaths[0]`. `emit_deny` gains Antigravity's shape, `{"decision": "deny", "reason": <reason>}`, with the exit code the probe showed blocks. A gated Antigravity tool whose `args` lack the key the hook reads is denied in that shape, naming `.claude/hooks/pre-shell.py` (fail closed), and `_is_gated_tool` also reads `toolCall.name`. A non-gated tool is still allowed. Each deny test asserts that the reason equals the roster entry's `reason` for the named id (review finding C2).
4. **The hook file.** `.agents/hooks.json` registers one hook, `pyforge-session-guardrails`, on `PreToolUse`, with a matcher over the captured shell, write, delete and MCP tool names, running `python3 .claude/hooks/pre-shell.py` (or the form the probe showed resolves), and no other top-level key.
5. **Live verification, in a dispatch-shaped worktree (ruling D38; review finding A2).** One headless `agy -p` session, with the argv marshal's Antigravity profile dispatches with. It runs in a worktree at exactly the path marshal's `dispatch_worktree_path()` returns for a probe key of this station (`<primary checkout>/.worktrees/dispatch-pyforge-steward-<probe key>`), checked out at this branch's `HEAD` so it carries the hook and `.agents/hooks.json`, with a scratch, untracked `.agents/mcp_config.json` that launches `conda_forge_server`.
   - **Trust.** Marshal's trust write cannot run for this session: until this record exists, dispatch refuses the profile (`MRS-DISP-068`, `cli/dispatch.py:3332`) before it provisions a worktree (`:3492`), so marshal's first live trust write follows the record (marshal Story 136.2). The operator answers `agy`'s trust dialog for exactly this worktree's path, by hand, as marshal Story 136.2's attended smoke does. Never `~`, the primary checkout, a loop-home root or a prefix, and the agent never answers it (D38). If `agy` still loads no hook, nothing is recorded and the Story stops for the operator.
   - **The denials.** The session is denied a write to a `SPEC.md` path, the shell command `pixi add no-such-package-hook-live-probe-158-2`, and the `conda_forge_server` tool `submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-2` with no `dry_run` (ruling D29). An ordinary write is allowed. `agy -p "/hooks"`, which answers without an agent turn, shows the hook loaded.
   - **Cleanup.** The probe worktree is removed once the session ends.
6. **The record.** Only then: `hook_live_verified` (the session's date) and `hook_live_verified_evidence` go into marshal's packaged `antigravity.toml`. The evidence names this spec's Change Log entry, the three denied rule ids and the worktree's exact path. Marshal's live-tree test `tests/meta/test_harness_profiles_live_verified.py` gains `antigravity`, and its evidence check names each profile's own story spec.
7. **The governance text, after the record (C8).** The governance act on `docs/governance/guild-roster.json`'s `$comment_session_denials`, `AGENTS.md` § Session guardrails, and both how-tos name Antigravity's `PreToolUse` deny. The fail-closed refusal stays the hook's failure posture, and no `session_denials` id is added.
8. **The MCP config, only with the MCP denial (ruling D40).** The tracked `.agents/mcp_config.json` lists `conda_forge_server` with its full tool set, launched as `.cursor/mcp.json` launches it, every path repo-relative, and adds a row to Story 158.1's meta-test (profile `antigravity`). If the live MCP denial is not observed, no record is written (D29), no `.agents/mcp_config.json` is tracked at all (never an empty server list, never a per-tool filter), and the Story stops for the operator (D10, D40).
9. **Tracking.** Both `.agents/` files are added with `git add -f`, since scribe Story 43.3, which un-ignores `/.agents/`, lands after this Story (the hand order). The `.gitignore:953-957` comment no longer says `.agents/` holds nothing tracked.

Ledger key: `158-2-the-session-hook-covers-antigravity-live-verified-with-agy-and-antigravity-gets-a-tracked-mcp-config`. Type / Effort / Deps: feature / L / 158.1, marshal 136.2 (the Antigravity profile; same PR, hand order). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 (Epic 158: Antigravity's `PreToolUse` deny, its live-verification record and its tracked MCP config), and amended again that day on the planning review (rulings D38, D40 and D42: the live session runs in a worktree at the exact path a dispatch would use, trusted at that path only; no tracked MCP config without the live MCP denial); spec-pyforge-marshal:CAP-306 (the field it writes; its trust write, D38, follows this record), realized; spec-pyforge-mason:CAP-25 (the MCP surface), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- Record a live verification only from a live denial, with the session's date and the evidence path.
- Keep one script for every harness; the Claude and Cursor fixtures still pass unchanged.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never record Antigravity as verified from documentation alone, or from a session of a different harness.
- Never write the record without all three live denials, the MCP one included (D29), or from a session outside a dispatch-shaped worktree (D38).
- Never make a live submission call with arguments the server could act on.
- Never deny a non-gated tool for an unknown payload.
- Never add a `session_denials` id for a fail-closed refusal.
- Never write the governance text (roster comment, `AGENTS.md`, how-tos) before the record exists (C8).
- Never track `.agents/mcp_config.json` without the live MCP denial, and never an empty or filtered one in its place (D40).
- Never trust a folder, update `agy`, or change `agy`'s user settings on the operator's behalf; the probe worktree's trust is the operator's own answer to `agy`'s dialog, for exactly its path (D38).
- Never put a `$comment` or `hooks` key at the top of `.agents/hooks.json`.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the repository registers no Antigravity hook, `/.agents/` is ignored (`.gitignore:953-957`), and `detect()` (`pre-shell.py:146-182`) and `_is_gated_tool` (`:134-143`) cannot read a payload whose tool is `toolCall.name`, so every Antigravity call is allowed; and `agy` loads hooks only in a folder it trusts, by exact path, while marshal's trust write for a dispatch worktree (D38) cannot run before this record exists
**When** Antigravity's payload shapes are captured from `agy` into fixtures, `detect()` reads them, `emit_deny` answers in Antigravity's shape, a gated Antigravity tool the hook cannot read is denied, `.agents/hooks.json` registers the script on `PreToolUse`, and the live session runs in a worktree at the path `dispatch_worktree_path()` returns, which the operator trusts by hand at that exact path
**Then** the hook's tests, from the captured fixtures, deny an Antigravity write to a governed path, a gated shell command, and a `conda_forge_server` `submit_pr` without `dry_run`, each in Antigravity's deny shape with the roster entry's reason for that id; deny a gated tool with unreadable `args`, naming the hook; allow a read, an ordinary write and `submit_pr` with `dry_run: true`; and hold that `.agents/hooks.json` has the one hook, whose matcher matches every captured gated tool name and not the read tool
**And** one live `agy -p` session in that dispatch-shaped worktree is denied a governed write, a gated shell command and a `conda_forge_server` submission call, and only then are `hook_live_verified` and its evidence (the worktree's exact path among it) written into marshal's packaged `antigravity.toml`; marshal's live-tree test holds the record; only then do AGENTS.md, the roster comment and both how-tos name Antigravity's deny surface, and the tracked `.agents/mcp_config.json` list `conda_forge_server`

- **AC1 — Antigravity's shapes are read and denied.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`; it is not in `scripts-lib-test.txt`), so it runs there (review finding B13). Expected: exit 0, and no `SKIPPED` line.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs
  ```

- **AC2 — The Antigravity cases exist, assert the reason, and were red first.** Expected: exit 0, at least 10 selected; the Spec Change Log records the same command's exit 1 on the unchanged hook, naming each red test.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs -k antigravity
  ```

- **AC3 — The record is written, with the MCP denial, from a dispatch-shaped worktree.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import tomllib,sys; p=tomllib.load(open('src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/antigravity.toml','rb')); e=str(p.get('hook_live_verified_evidence','')); sys.exit(0 if p.get('hook_live_verified') and 'spec-158-2' in e and '.worktrees/dispatch-pyforge-steward-' in e and all(i in e for i in ('direct-write-governed-path','pixi-add-or-update','outward-mcp-submission','conda_forge_server')) else 1)"
  ```

- **AC4 — Marshal's live-tree half holds the record.** Expected: exit 0 from both, and no `SKIPPED` line from the first.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs
  ```

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC5 — The tracked Antigravity MCP config holds to D10.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py -q -rs
  ```

- **AC6 — Both files are tracked.** Expected: exit 0.

  ```bash
  git ls-files --error-unmatch .agents/hooks.json .agents/mcp_config.json
  ```

- **AC7 — The roster's governance act is made and adds no id.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c 'import json,sys; d=json.load(open("docs/governance/guild-roster.json")); c=" ".join(d["$comment_session_denials"]); sys.exit(0 if "Antigravity" in c and ".agents/hooks.json" in c and "fails closed" in c else 1)'
  ```

- **AC8 — The instruction surface still holds.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC9 — The how-tos are current.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild docs-currency-check
  ```

- **AC10 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC11 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30, Epic 158); spec-pyforge-marshal:CAP-306 and spec-pyforge-mason:CAP-25 (realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D8, D9, D10, D16, D21 and D29 of 2026-11-29, and D30 (as amended by D37), D31, D38, D40 and D42 of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, items 13c and 16b).
- Review: the Phase 3 planning review of `5018d3cb6f`, findings A2, A4, B13, C2 and C8 and its D list (which files say Antigravity has no deny surface).
- Epic: Epic 158, minted with this story.
- Ledger key: `158-2-the-session-hook-covers-antigravity-live-verified-with-agy-and-antigravity-gets-a-tracked-mcp-config`.
- Landing: branch `harness-parity-phase3`, one PR for Phase 3's ready Stories (ruling D30, as amended by D37); one writer at a time. Hand order: after Story 158.1 and marshal Story 136.2. Its `AGENTS.md` edit lands after Story 158.1's and before Story 158.6's, then scribe 43.3, 43.2, 43.1 and 43.4 (review finding B1).
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: the packaged profile and the marshal test are `spec-pyforge-marshal`'s surface; `.gitignore` is herald's (`spec-pyforge-herald`). Each gets its memlog line and scoped stamp with this Story's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the Fable review passes it, then `ready-for-dev` (ruling D31: `agy` 1.1.19 is on this machine). The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. The live session runs in a worktree at the exact path `dispatch_worktree_path()` returns, which the operator trusts by hand at exactly that path, since dispatch refuses the profile (`cli/dispatch.py:3332`) before it provisions a worktree (`:3492`) and marshal's trust write (Story 136.2) follows the record; its evidence names the path (D38, review A2). The governance text follows the record (C8). No `.agents/mcp_config.json` is tracked without the live MCP denial, and never an empty or filtered one (D40). Deny tests assert the roster reason (C2), and the hook's tests run in `pyforge-ci` (B13). The Problem states which files name which harnesses. Still `draft`.
