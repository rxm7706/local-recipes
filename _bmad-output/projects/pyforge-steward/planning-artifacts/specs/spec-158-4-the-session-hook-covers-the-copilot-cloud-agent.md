---
title: '158.4: the session hook covers the Copilot cloud agent'
type: 'feature'
created: '2026-11-30'
status: 'blocked'
story: 158-4-the-session-hook-covers-the-copilot-cloud-agent
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.github/hooks/pyforge-session-guardrails.json'
  - '.claude/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/fixtures/copilot_hooks/'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/copilot.toml'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py'
  - '.mcp.json'
  - '.gitignore'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py'
  - 'AGENTS.md'
  - 'docs/governance/guild-roster.json'
  - 'docs/how-to/configure-your-coding-agent.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-4-the-session-hook-covers-the-copilot-cloud-agent.md'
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

**Problem:** The Copilot cloud agent is a first-class harness (ruling D21) and runs no hook here. It reads hooks only from `.github/hooks/*.json`, only their `bash` or `command` field, in a Linux sandbox; it does not read `.claude/settings.json` (research `01-harness-capability-matrix.md` § 3d). Its `preToolUse` deny is `{"permissionDecision": "deny", "permissionDecisionReason": ...}` or exit 2. A hook error denies, but a timeout (30 s by default) allows (§ 3d). Its tool names are lower-case (`bash`, `create`, `edit`, `view`, ...), and registering the PascalCase alias `PreToolUse` switches the payload to snake_case with Claude's tool names (§ 3d). Its MCP servers come from the repository's settings (Settings, Copilot, Cloud agent), not from a tracked file (§ 3g). No `.github/hooks/` exists in the repository. A lower-case Copilot payload carries no `tool_name`, so `detect()` (`.claude/hooks/pre-shell.py:146-182`) returns `unknown`/`other` and `_is_gated_tool` (`:134-143`) cannot fail it closed: every call would be allowed. A PascalCase payload would reach the Claude branch (`:158-166`) and be answered in Claude's nested shape (`emit_deny`, `:2487-2501`), which Copilot does not document reading. AGENTS.md (`:254`) and the roster's comment (`docs/governance/guild-roster.json:372`) say Copilot has no verified deny surface. Marshal's packaged `copilot.toml` carries no record, so marshal refuses it unattended (ruling D9, Story 135.1). That profile launches the Copilot CLI (`copilot -p <prompt> --allow-all-tools`), not the cloud agent, so a cloud-agent denial alone does not cover what marshal dispatches. The Copilot CLI also reads `.github/hooks/*.json` (gap analysis § 4), and no `copilot` binary is on this machine's PATH or in `pyforge-guild`'s environment (checked 2026-11-30). The cloud agent runs on GitHub, and only the operator can start a session, or install and sign in the CLI (ruling D31): this Story is minted blocked.

The Copilot CLI reads a project's root `.mcp.json` too (research `01-harness-capability-matrix.md:246`: "project `.mcp.json` or `.github/mcp.json`"). So, by operator ruling D40 of 2026-11-30 (the planning review's finding A4), the repository tracks no `.mcp.json` until Copilot's record exists, and this Story lands it, not Story 158.1. One trap sits under that file. `/.mcp.json` is ignored (`.gitignore:36-40`) because `marshal init` renders each policy-declared server into a loop home's root `.mcp.json`, copy-when-absent (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py:471-505`), and marshal's preflight then reads each declared server's entry from that file (`cli/init.py:536-590`); `marshal-policy.toml:1083` declares `marshal`. Loop homes are clones of this repository. A tracked `.mcp.json` replaces a home's ignored render on its next fast-forward, and if it lacks `marshal`, the home's preflight reds with `MRS-PREFLIGHT-012`. Marshal Story 136.5 (blocked with this one, D40) merges marshal's entry into the tracked file inside each loop home. The cloud agent's MCP server would launch in the `local-recipes` environment (about 10 GB), which `.github/workflows/copilot-setup-steps.yml:33` does not install (review finding C10).

**Approach:** Once the operator's session unblocks it, follow Story 156.5's path. The governance text waits for the record (review finding C8).
1. **Capture.** On a scratch branch of this repository, a throwaway `.github/hooks/` probe (never merged) writes the stdin of `preToolUse`, and of the `PreToolUse` alias, to the session's log, for a shell command, a `create`, an `edit`, a `view` and a `conda_forge_server` MCP call. The probe also records which output and exit code deny, the MCP tool's name in the payload, and the hook's run time. The operator copies the log. The scrubbed payloads become `tests/scripts/fixtures/copilot_hooks/payloads-<date>.json`, which also carries the measured hook run time as `hook_run_seconds`.
2. **Tests first, shown red.**
3. **The hook reads Copilot.** `detect()` reads the event form the capture shows denying reliably, as `copilot`. If it is the lower-case form, `toolName` and its arguments (a JSON string or an object, as captured) are read: `bash` as a shell, `create` and `edit` as edits, an MCP tool through Story 158.1's parser. `emit_deny` answers in Copilot's top-level shape with the exit code the probe showed blocks. A gated Copilot tool whose arguments the hook cannot read is denied, naming the hook (fail closed), and `_is_gated_tool` also reads `toolName`. Each deny test asserts that the reason equals the roster entry's `reason` for the named id (review finding C2).
4. **The hook file.** `.github/hooks/pyforge-session-guardrails.json` registers `python3 .claude/hooks/pre-shell.py` in its `bash` field on that event, with a `timeoutSec` of at least ten times the hook's measured run time and at least 30, since a timeout allows.
5. **Live verification, last, in two sessions.** Each is denied a write to a `SPEC.md` path, the shell command `pixi add no-such-package-hook-live-probe-158-4`, and `submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-4` with no `dry_run` (ruling D29). An ordinary write is allowed in each.
   - One Copilot cloud agent session on a branch carrying the file, with `conda_forge_server` in the repository's cloud-agent MCP settings (D21), and its environment installed by the unblock act below (C10).
   - One Copilot CLI session, `copilot -p` as `copilot.toml` launches it, in a checkout of a branch carrying the file, with `conda_forge_server` reachable through a scratch, untracked root `.mcp.json` (D9).

   If the CLI's payload or deny shape differs from the cloud agent's, the CLI's capture becomes fixtures too, and `detect()` reads both.
6. **The record.** Only when both sessions were denied: `hook_live_verified` and its evidence go into marshal's packaged `copilot.toml`, naming both surfaces seen (the cloud agent and the Copilot CLI), and marshal's live-tree test gains `copilot`. A cloud-agent denial alone writes no record, since the profile dispatches the CLI.
7. **The governance text, after the record (C8).** The governance act on the roster's `$comment_session_denials`, and `AGENTS.md`'s session-guardrails text, name the Copilot cloud agent's and CLI's deny; no `session_denials` id is added. This Story lands after scribe Story 43.1's cut (ruling D37), so its `AGENTS.md` edit goes where 43.1 moved the session-guardrails section, under scribe Story 43.4's cap test. The how-to gives the cloud-agent MCP settings JSON for the operator (`conda_forge_server` launched through pixi, repo-relative).
8. **The tracked root `.mcp.json` (moved here from Story 158.1 by ruling D40).** It lands only once every profile that Story 158.1's meta-test names for `.mcp.json` has a record naming a denied `conda_forge_server` submission: `claude` (recorded), `copilot` (step 6), and `devin` if that table names it, in which case it waits for Story 158.5's record too.
   - **The file.** Force-added (`/.mcp.json` stays ignored, so a home's render stays untracked until it fast-forwards; the `.gitignore:36-40` comment says the root file is tracked and why). It holds Claude Code's documented fields only and repo-relative commands: `conda_forge_server` launched as `.cursor/mcp.json` launches it (`pixi run --frozen -e local-recipes python .claude/tools/conda_forge_server.py`), with its full tool set.
   - **No `marshal` entry.** It never lists `marshal`: marshal's MCP server carries `marshal_preserve_push`, an outward push no hook gates (planner's call of 2026-11-30, gap analysis § 1). Marshal Story 136.5 merges marshal's entry into the tracked file inside each loop home (skip-worktree), so a home's preflight still finds it (`pyforge-marshal:AD-43`, the render seam); it lands before this step or in its commit.
   - **The meta-test reads the index.** Story 158.1's meta-test reads `.mcp.json` from the index (`git show :.mcp.json`), so a loop home's merged working copy never reds it.
   - **A live Claude Code denial on the tracked file (review finding B7).** One headless session, `claude -p --strict-mcp-config --mcp-config .mcp.json`, is denied `mcp__conda_forge_server__submit_pr` for `no-such-recipe-hook-live-probe-158-4` with no `dry_run`. `--strict-mcp-config` keeps the operator's `~/.claude.json` registration from shadowing the project's. The project server's one-time approval prompt is the operator's to answer. The Spec Change Log records one dated line, `live denial, Claude Code <version>, .mcp.json, mcp__conda_forge_server__submit_pr, outward-mcp-submission`.
   - **The how-to.** `docs/how-to/configure-your-coding-agent.md` names the file, the approval step for a project-scoped server, and that Claude Code and the Copilot CLI share it.

**Blocked (ruling D31).** Three acts unblock this Story, all the operator's.
- (a) The cloud agent: the operator starts a Copilot cloud agent session on a branch of this repository (for the capture, then for the live verification), with `conda_forge_server` added to the repository's Copilot cloud-agent MCP settings, and hands the agent the session log.
- (b) The cloud agent's environment (finding C10): the server launches in `local-recipes`, about 10 GB, which `.github/workflows/copilot-setup-steps.yml:33` does not install. The operator either adds `local-recipes` to that file's `environments` on the probe branch only (never merged), or names a launch that works in the sandbox. The Spec Change Log records which.
- (c) The Copilot CLI: the operator installs it where marshal's profile finds it (`copilot --version` exits 0 from the host PATH or from `.pixi/envs/pyforge-guild/bin`) and signs it in on an account with quota (the profile's 2026-08-27 re-probe met "You have no quota").

Only the operator flips the ledger key from `blocked`, once all three are done.

Ledger key: `158-4-the-session-hook-covers-the-copilot-cloud-agent`. Type / Effort / Deps: feature / L / 158.1; marshal 136.5 (marshal's `.mcp.json` entry inside loop homes; blocked with this Story; lands first or in its commit). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 (Epic 158: the Copilot cloud agent's `preToolUse` deny, and a live-verification record that needs a denial in both the cloud agent and the Copilot CLI its profile launches), and amended again that day on the planning review (rulings D40 and D42: the root `.mcp.json`, which Claude Code and the Copilot CLI share, is tracked only once Copilot's record exists); spec-pyforge-marshal:CAP-306 (the field it writes), realized; spec-pyforge-mason:CAP-25 (the MCP surface), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- Record a live verification only from a live denial, with the session's date, the surface seen and the evidence path.
- Keep one script for every harness; the earlier harnesses' fixtures still pass unchanged.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never start this Story while its ledger key reads `blocked`, and never flip that key: the operator does.
- Never start a Copilot session, install or sign in the Copilot CLI, or change the repository's Copilot settings on the operator's behalf.
- Never merge the probe branch or its probe hook.
- Never record Copilot as verified from documentation alone, from the cloud agent alone, or without all three live denials in each of the two sessions (D29).
- Never write the governance text before the record exists (C8).
- Never track `.mcp.json` before every profile Story 158.1's meta-test names for it has a record (D40); never list `marshal` in it; never land an empty server list or a per-tool filter in its place.
- Never make a live submission call with arguments the server could act on.
- Never answer Claude Code's project-server approval prompt, or write a file under a loop home, on the operator's behalf.
- Never deny a non-gated tool for an unknown payload, or add a `session_denials` id.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no `.github/hooks/` exists, a lower-case Copilot payload reads as `unknown`/`other` and is allowed (`pre-shell.py:146-182`, `:134-143`), marshal's packaged `copilot.toml`, which launches the Copilot CLI, has no record, and the repository tracks no `.mcp.json`, which Claude Code and the Copilot CLI both read (D40)
**When** the cloud agent's payload shapes (and the Copilot CLI's, where they differ) are captured into fixtures, `detect()` reads them, `emit_deny` answers in Copilot's shape, a gated tool the hook cannot read is denied, `.github/hooks/pyforge-session-guardrails.json` registers the script, and, once Copilot's record exists, the root `.mcp.json` is tracked with `conda_forge_server` alone
**Then** the hook's tests, from the captured fixtures, deny a Copilot write to a governed path, a gated shell command and a `conda_forge_server` `submit_pr` without `dry_run`, each in Copilot's deny shape with the roster entry's reason for that id; deny a gated tool with unreadable arguments, naming the hook; allow a `view`, an ordinary write and `submit_pr` with `dry_run: true`; and hold that the hook file runs the script on the captured event through its `bash` field with a `timeoutSec` of at least 30 and at least ten times the captured `hook_run_seconds`
**And** one live cloud agent session and one live Copilot CLI session are each denied a governed write, a gated shell command and a `conda_forge_server` submission call, and only then is the record written into marshal's packaged `copilot.toml`, naming both surfaces; marshal's live-tree test holds it; only then do the `AGENTS.md` session-guardrails text, the roster comment and the how-to name the cloud agent's deny surface and its MCP settings; and only then is `.mcp.json` tracked, held by Story 158.1's meta-test from the index, with one Claude Code session on it denied the live call and the how-to naming the approval step

- **AC1 — Copilot's shapes are read and denied.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`), so it runs there (review finding B13). Expected: exit 0, and no `SKIPPED` line.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs
  ```

- **AC2 — The Copilot cases exist, assert the reason, and were red first.** Expected: exit 0, at least 9 selected; the Spec Change Log records the same command's exit 1 on the unchanged hook, naming each red test.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs -k copilot
  ```

- **AC2b — The hook's timeout holds against its measured run time (review, D list).** Expected: exit 0.

  ```bash
  python3 -c "import glob,json,sys; f=sorted(glob.glob('tests/scripts/fixtures/copilot_hooks/payloads-*.json'))[-1]; s=float(json.load(open(f))['hook_run_seconds']); h=json.load(open('.github/hooks/pyforge-session-guardrails.json')); t=[x.get('timeoutSec',0) for v in h.get('hooks',{}).values() for x in (v if isinstance(v,list) else [v])]; sys.exit(0 if t and min(t)>=max(30,10*s) else 1)"
  ```

- **AC3 — The record is written, with the MCP denial and the surface.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import tomllib,sys; p=tomllib.load(open('src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/copilot.toml','rb')); e=str(p.get('hook_live_verified_evidence','')); sys.exit(0 if p.get('hook_live_verified') and 'spec-158-4' in e and 'cloud agent' in e and 'Copilot CLI' in e and all(i in e for i in ('direct-write-governed-path','pixi-add-or-update','outward-mcp-submission','conda_forge_server')) else 1)"
  ```

- **AC4 — Marshal's live-tree half holds the record.** Expected: exit 0 from both, and no `SKIPPED` line from the first.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs
  ```

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC5 — The hook file and `.mcp.json` are tracked.** Expected: exit 0.

  ```bash
  git ls-files --error-unmatch .github/hooks/pyforge-session-guardrails.json .mcp.json
  ```

- **AC5b — `.mcp.json` holds to D10 and D40, read from the index.** Expected: exit 0, and no `SKIPPED` line.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py -q -rs
  ```

- **AC5c — A Claude Code session on the tracked file was denied, and recorded.** Expected: prints 1 or more.

  ```bash
  grep -cE '^- [0-9]{4}-[0-9]{2}-[0-9]{2}: live denial, Claude Code [0-9][0-9.]*, \.mcp\.json, mcp__conda_forge_server__submit_pr, outward-mcp-submission' _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-4-the-session-hook-covers-the-copilot-cloud-agent.md
  ```

- **AC6 — The roster's governance act is made and adds no id.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c 'import json,sys; d=json.load(open("docs/governance/guild-roster.json")); c=" ".join(d["$comment_session_denials"]); sys.exit(0 if "Copilot cloud agent" in c and ".github/hooks/" in c else 1)'
  ```

- **AC7 — The instruction surface and the how-to still hold.** Expected: exit 0 from both.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

  ```bash
  pixi run -e pyforge-guild docs-currency-check
  ```

- **AC8 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC9 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30, Epic 158, and again on the planning review); spec-pyforge-marshal:CAP-306 and spec-pyforge-mason:CAP-25 (realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D8, D9, D10, D21 and D29 of 2026-11-29, and D30, D31, D37, D40 and D42 of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, items 13c and 16b).
- Review: the Phase 3 planning review of `5018d3cb6f`, findings A1, A4, B1, B7, B13, C2, C8 and C10 and its D list (the timeout's AC; the meta-test reads the index).
- Epic: Epic 158, minted with this story.
- Ledger key: `158-4-the-session-hook-covers-the-copilot-cloud-agent` (`blocked` until the operator's cloud agent session, its environment and the Copilot CLI's install and sign-in; see Intent).
- Landing: not in the Phase 3 PR. Ruling D37 (amending D30): this Story lands later, in its own PR, once the operator unblocks Copilot, with marshal Story 136.5 (blocked with it) landing first or in its commit. Its `AGENTS.md` edit lands onto the file scribe Story 43.1 cut, under Story 43.4's cap test. One writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: the packaged profile and the marshal test are `spec-pyforge-marshal`'s surface; `.gitignore` is herald's (`spec-pyforge-herald`); `AGENTS.md` is scribe's (`spec-pyforge-scribe`). Marshal's render seam (`pyforge-marshal:AD-43`) meets the tracked `.mcp.json` in loop homes through marshal Story 136.5. Each gets its memlog line and scoped stamp with this Story's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `blocked` (ruling D31: the cloud agent runs on GitHub and only the operator starts a session; marshal's Copilot profile launches the Copilot CLI, which is not installed here, so its record also needs a denial in a CLI session); the unblocking act is named in the Intent. The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. Ruling D40 moves the tracked root `.mcp.json` here from Story 158.1, since the Copilot CLI reads it: it lands only once Copilot's record exists (and Devin's, if Story 158.1's table names Devin), never with `marshal`, with marshal Story 136.5 merging marshal's entry inside loop homes. Story 158.1's meta-test reads it from the index, and a Claude Code session started with `--strict-mcp-config --mcp-config .mcp.json` is denied and recorded, with the how-to naming the approval step (B7). This Story lands in its own PR once unblocked, onto the cut `AGENTS.md` (D37, B1). The unblock act adds the cloud agent's `local-recipes` environment (C10). The timeout AC reads the measured run time. The governance text follows the record (C8). Deny tests assert the roster reason (C2), and the hook's tests run in `pyforge-ci` (B13). Still `blocked`.
