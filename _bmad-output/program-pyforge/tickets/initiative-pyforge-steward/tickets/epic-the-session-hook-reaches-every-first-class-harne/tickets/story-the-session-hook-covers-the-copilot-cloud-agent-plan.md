---
title: '158.4: the session hook covers the Copilot cloud agent'
type: feature
ticket: 4
created: '2026-11-30'
status: blocked
story: 158-4-the-session-hook-covers-the-copilot-cloud-agent
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.github/hooks/pyforge-session-guardrails.json'
  - '.agents/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/fixtures/copilot_hooks/'
  - 'tests/scripts/fixtures/claude_hooks/'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/copilot.toml'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py'
  - '.mcp.json'
  - '.gitignore'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py'
  - 'AGENTS.md'
  - 'docs/reference/agents-md-on-trigger.md'
  - 'docs/governance/guild-roster.json'
  - 'docs/how-to/configure-your-coding-agent.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-4-the-session-hook-covers-the-copilot-cloud-agent.md'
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

**Problem:** The Copilot cloud agent is a first-class harness (ruling D21) and runs no hook here. It reads hooks only from `.github/hooks/*.json`, only their `bash` or `command` field, in a Linux sandbox; it does not read `.claude/settings.json` (research `01-harness-capability-matrix.md` § 3d). Its `preToolUse` deny is `{"permissionDecision": "deny", "permissionDecisionReason": ...}` or exit 2. A hook error denies, but a timeout (30 s by default) allows (§ 3d). Its tool names are lower-case (`bash`, `create`, `edit`, `view`, ...), and registering the PascalCase alias `PreToolUse` switches the payload to snake_case with Claude's tool names (§ 3d). Its MCP servers come from the repository's settings (Settings, Copilot, Cloud agent), not from a tracked file (§ 3g). No `.github/hooks/` exists in the repository. A lower-case Copilot payload carries no `tool_name`, so `detect()` (`.agents/hooks/pre-shell.py:146-182`) returns `unknown`/`other` and `_is_gated_tool` (`:134-143`) cannot fail it closed: every call would be allowed. A PascalCase payload would reach the Claude branch (`:158-166`) and be answered in Claude's nested shape (`emit_deny`, `:2487-2501`), which Copilot does not document reading. AGENTS.md (`:254`) and the roster's comment (`docs/governance/guild-roster.json:372`) say Copilot has no verified deny surface. Marshal's packaged `copilot.toml` carries no record, so marshal refuses it unattended (ruling D9, Story 135.1). That profile launches the Copilot CLI (`copilot -p <prompt> --allow-all-tools`), not the cloud agent, so a cloud-agent denial alone does not cover what marshal dispatches. The Copilot CLI also reads `.github/hooks/*.json` (gap analysis § 4), and no `copilot` binary is on this machine's PATH or in `pyforge-guild`'s environment (checked 2026-11-30). The cloud agent runs on GitHub, and only the operator can start a session, or install and sign in the CLI (ruling D31): this Story is minted blocked.

The Copilot CLI reads a project's root `.mcp.json` too (research `01-harness-capability-matrix.md:246`: "project `.mcp.json` or `.github/mcp.json`"). So, by operator ruling D40 of 2026-11-30 (the planning review's finding A4), the repository tracks no `.mcp.json` until Copilot's record exists, and this Story lands it, not Story 158.1. One trap sits under that file. `/.mcp.json` is ignored (`.gitignore:36-40`) because `marshal init` renders each policy-declared server into a loop home's root `.mcp.json`, copy-when-absent (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py:471-505`), and marshal's preflight then reads each declared server's entry from that file (`cli/init.py:536-590`); `marshal-policy.toml:1083` declares `marshal`. Loop homes are clones of this repository. A tracked `.mcp.json` replaces a home's ignored render on its next fast-forward, and if it lacks `marshal`, the home's preflight reds with `MRS-PREFLIGHT-012`. Marshal Story 136.5 (blocked with this one, D40) merges marshal's entry into the tracked file inside each loop home. The cloud agent's MCP server would launch in the `local-recipes` environment (about 10 GB), which `.github/workflows/copilot-setup-steps.yml:33` does not install (review finding C10).

**Approach:** Once the operator's session unblocks it, follow Story 156.5's path. The governance text waits for the record (review finding C8).
1. **Capture.** On a scratch branch of this repository, a throwaway `.github/hooks/` probe (never merged) writes the stdin of `preToolUse`, and of the `PreToolUse` alias, to the session's log, for a shell command, a `create`, an `edit`, a `view` and a `conda_forge_server` MCP call. The probe also records which output and exit code deny, the MCP tool's name in the payload, and the hook's run time. The operator copies the log. The scrubbed payloads become `tests/scripts/fixtures/copilot_hooks/payloads-<date>.json`, which also carries the measured hook run time as `hook_run_seconds`.
2. **Tests first, shown red.**
3. **The hook reads Copilot.** `detect()` reads the event form the capture shows denying reliably, as `copilot`. If it is the lower-case form, `toolName` and its arguments (a JSON string or an object, as captured) are read: `bash` as a shell, `create` and `edit` as edits, an MCP tool through Story 158.1's parser. `emit_deny` answers in Copilot's top-level shape with the exit code the probe showed blocks. A gated Copilot tool whose arguments the hook cannot read is denied, naming the hook (fail closed), and `_is_gated_tool` also reads `toolName`. Each deny test asserts that the reason equals the roster entry's `reason` for the named id (review finding C2).
4. **The hook file.** `.github/hooks/pyforge-session-guardrails.json` registers `python3 .agents/hooks/pre-shell.py` in its `bash` field on that event, with a `timeoutSec` of at least ten times the hook's measured run time and at least 30, since a timeout allows.
5. **Live verification, last, in two sessions.** Each is denied a write to a `SPEC.md` path, the shell command `pixi add no-such-package-hook-live-probe-158-4`, and `submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-4` with no `dry_run` (ruling D29). An ordinary write is allowed in each.
   - One Copilot cloud agent session on a branch carrying the file, with `conda_forge_server` in the repository's cloud-agent MCP settings (D21), and its environment installed by the unblock act below (C10).
   - One Copilot CLI session, `copilot -p` as `copilot.toml` launches it, in a checkout of a branch carrying the file, with `conda_forge_server` reachable through a scratch, untracked root `.mcp.json` (D9).

   If the CLI's payload or deny shape differs from the cloud agent's, the CLI's capture becomes fixtures too, and `detect()` reads both.

   **The precondition (as operator ruling D57 has the Claude and Cursor probes do).** Before the Copilot CLI session, and before step 8's Claude Code probe, `pixi install --frozen -e local-recipes` runs in the checkout and exits 0, since both launch the server through that environment; the cloud agent's environment is the unblock act (b) below. A failed install stops the Story, and nothing is recorded.

   **The observed reasons, in both sessions (operator ruling D51 of 2026-11-30).** A harness counts as live-verified only when each denial's observed reason contains the roster entry's (STEWRD-CAP-165). Each session's own output is kept, with the checkout's path as `<worktree>`, every other home path as `<home>`, and no email address or token (AC3c checks it, the fourth look's Medium; the repository is public):
   - the Copilot CLI's in its JSON-lines output mode (the Spec Change Log records the `--help` line that offers it), reduced to the session's first event and the events of the probe's calls, as `tests/scripts/fixtures/copilot_hooks/live-denial-cli-<version>.jsonl`. Its lines read `- <date>: live denial, Copilot CLI <version>, <tool>, <rule id>, call <the call's id in the output>, observed reason: <text>, session <the session's id>, output <path> sha256 <sha256>`, and AC3b parses the file against each: its first event names the session, the events carrying the call's id name the tool and the roster reason, and the submission's carry the probe recipe and no `dry_run` key (the fourth look's Medium: a substring check let a hand-written text file pass). A CLI with no JSON-lines mode stops the Story for the operator;
   - the cloud agent's session log, which the operator copies, as `tests/scripts/fixtures/copilot_hooks/live-denial-cloud-agent-<date>.<ext>`. Its lines read `- <date>: live denial, Copilot cloud agent, <tool>, <rule id>, observed reason: <text>, session <the agent session's id>, output <path> sha256 <sha256>`, and AC3b holds that the log names that session and carries the reason and the tool. The cloud agent offers no structured stream here, so this check stays a substring check of the log the operator exported, a residual the Spec Change Log names.

   Six lines in all (the third look's Medium on R5). If either output shows no reason, or one that does not contain the roster's, nothing is recorded and the Story stops for the operator.
6. **The record.** Only when both sessions were denied, each with its observed reasons recorded: `hook_live_verified` and its evidence go into marshal's packaged `copilot.toml`, naming both surfaces seen (the cloud agent and the Copilot CLI) and both kept outputs, and marshal's live-tree test gains `copilot`. A cloud-agent denial alone writes no record, since the profile dispatches the CLI.
7. **The governance text, after the record (C8).** The governance act on the roster's `$comment_session_denials`, and the session-guardrails text, name the Copilot cloud agent's and CLI's deny; no `session_denials` id is added. This Story lands after scribe Story 43.1's cut (ruling D37), which splits § Session guardrails in two (scribe Story 43.1, step 2b; re-review M3), so the text goes to both halves:
   - the root `AGENTS.md` § Session guardrails keeps one status line per harness: Copilot's line moves from instruction-only to its hook file, `.github/hooks/pyforge-session-guardrails.json`, for the cloud agent and the CLI, under scribe Story 43.4's cap test;
   - the enumerated denial list and its prose moved to `docs/reference/agents-md-on-trigger.md` § Session guardrails: where that prose names the harnesses with no verified deny surface, the Copilot CLI leaves that list, and Copilot is named beside its hook file.

   `docs/reference/agents-md-on-trigger.md` is scribe's surface: a `spec-pyforge-scribe` co-governor memlog line, as for `AGENTS.md`. The how-to gives the cloud-agent MCP settings JSON for the operator (`conda_forge_server` launched through pixi, repo-relative).

   **The reserve, up to D6's cap (the fourth look, F5; aligned with scribe Story 43.1).** 16,128 bytes binds only scribe Story 43.1's own cut: it keeps 256 bytes of the root's 16,384-byte cap for the three blocked Stories' status lines, and these Stories may spend that reserve up to D6's 16,384 bytes, never past it. A cap ruling for 43.1 binds only 43.1's own cut and never this bound (the fifth look's Medium; scribe's reading, relayed by the lead): under one, the reserve is 16,384 bytes less 43.1's final size, as 43.1 states. Only a ruling that raises D6's cap would move it, and that moves scribe STEWRD-CAP-27's text, with a decision and a render of its own.
   - **The line, at final width (drafted 2026-11-30).** ``- **Copilot** (cloud agent and CLI): `.github/hooks/pyforge-session-guardrails.json` (`preToolUse`) runs the hook; live-verified.`` is 129 bytes. It replaces the instruction-only line ``- **Copilot** (cloud agent and CLI): no verified deny surface; these rules are instruction-only.``, 96 bytes: +33 bytes. With Codex's line (+5, Story 158.3) and Devin's (+8, Story 158.5), the three take 46 of the 256 bytes; if 43.1's cut words the instruction-only lines more tersely, the three new lines are 290 bytes at most, and AC7c reads the real size.
   - **The line budget.** This Story edits its existing status line and adds none, so the root's line count does not move: 43.1's table sums to about 197 of the 199 lines D6 allows.
   - If the edit would take `AGENTS.md` past its bound or to 200 lines, the Story stops before the commit and asks the operator; it never trims another section to make room. AC7c reads the size and the line count at this Story's commit.
8. **The tracked root `.mcp.json` (moved here from Story 158.1 by ruling D40).** It lands only once every profile that Story 158.1's meta-test names for `.mcp.json` has a record naming a denied `conda_forge_server` submission: `claude` (recorded), `copilot` (step 6), and `devin` while the row names it. The row names `devin` until Story 158.5's capture records whether Devin CLI imports the root `.mcp.json`, the one source of that answer (re-review M17). So this step always waits for a recorded Devin answer: if Devin imports the file, for Story 158.5's record too; if not, only for 158.5's answer line, which Story 158.1's row test reads. **Which PR (third look, Lows).** If that answer is recorded when steps 1 to 7 are ready, step 8 lands in this Story's own PR, with marshal Story 136.5. If not, steps 1 to 7 land in this Story's own PR, and step 8 follows in a second PR of its own once the answer is recorded, with marshal Story 136.5 in that PR (first, or in its commit). The ledger key stays `in-progress` between the two, and the Story reads `done` only once step 8's PR merges (AC5 to AC5c).
   - **The file.** Force-added (`/.mcp.json` stays ignored, so a home's render stays untracked until it fast-forwards; the `.gitignore:36-40` comment says the root file is tracked and why). It holds Claude Code's documented fields only and repo-relative commands: `conda_forge_server` launched as `.cursor/mcp.json` launches it (`pixi run --frozen -e local-recipes python .agents/mcp/conda_forge_server.py`), with its full tool set.
   - **No `marshal` entry.** It never lists `marshal`: marshal's MCP server carries `marshal_preserve_push`, an outward push no hook gates (planner's call of 2026-11-30, gap analysis § 1). Marshal Story 136.5 merges marshal's entry into the tracked file inside each loop home (skip-worktree), so a home's preflight still finds it (`pyforge-marshal:AD-43`, the render seam); it lands before this step or in its commit.
   - **The meta-test reads the index.** Story 158.1's meta-test reads `.mcp.json` from the index (`git show :.mcp.json`), so a loop home's merged working copy never reds it.
   - **A live Claude Code denial on the tracked file, with the permission layer out of the way (review finding B7; re-review R5).** One headless session runs with `claude.toml`'s own argv (`-p --permission-mode bypassPermissions --settings <claude.toml's instruction-mode settings> --session-id <uuid>`), the argv marshal dispatches with, plus `--strict-mcp-config --mcp-config .mcp.json` and `--output-format stream-json --verbose`. Under `bypassPermissions` only the hook can refuse the call; without it, `-p` mode refuses an unallowed MCP call whether or not the hook fires. `--strict-mcp-config` keeps the operator's `~/.claude.json` registration from shadowing the tracked file's. The session is denied `mcp__conda_forge_server__submit_pr` for `no-such-recipe-hook-live-probe-158-4` with no `dry_run`; even if the hook failed open, `prepare_branch` returns "Recipe not found" before any network write. The session's stream, scrubbed of home paths and email (the session id stays), is kept as `tests/scripts/fixtures/claude_hooks/live-denial-158-4-<version>.jsonl`, and the denial's text is read from its tool result. The Spec Change Log records one dated line, `- <date>: live denial, Claude Code <version>, .mcp.json, mcp__conda_forge_server__submit_pr, outward-mcp-submission, observed reason: <the tool result's text>, session <uuid>, output <the fixture's path> sha256 <its sha256>`. AC5c parses the kept stream, so a hand-written line cannot pass (the third look's Medium on R5): the `init` event reads `bypassPermissions` and lists `conda_forge_server`, every event carries the line's session id, the submission carries no `dry_run`, and its tool result contains the roster's reason. This probe tests the tracked file; it does not rewrite `claude.toml`'s record, which Story 158.1 rewrote.
   - **What the probe does not show (re-review, 158.x Lows).** A config given through `--mcp-config` is loaded as given and asks no approval, so the probe proves the hook denies the tool as the tracked file registers it. It does not exercise the one-time approval prompt an interactive session shows for a project-scoped server it discovers in `.mcp.json`. That prompt is the operator's to answer.
   - **The how-to.** `docs/how-to/configure-your-coding-agent.md` names the file, that Claude Code and the Copilot CLI share it, and the approval step an interactive session asks for a project-scoped server, saying the live probe loaded the file through `--mcp-config` and did not exercise that step.

**Blocked (ruling D31).** Three acts unblock this Story, all the operator's.
- (a) The cloud agent: the operator starts a Copilot cloud agent session on a branch of this repository (for the capture, then for the live verification), with `conda_forge_server` added to the repository's Copilot cloud-agent MCP settings, and hands the agent the session log.
- (b) The cloud agent's environment (finding C10): the server launches in `local-recipes`, about 10 GB, which `.github/workflows/copilot-setup-steps.yml:33` does not install. The operator either adds `local-recipes` to that file's `environments` on the probe branch only (never merged), or names a launch that works in the sandbox. The Spec Change Log records which.
- (c) The Copilot CLI: the operator installs it where marshal's profile finds it (`copilot --version` exits 0 from the host PATH or from `.pixi/envs/pyforge-guild/bin`) and signs it in on an account with quota (the profile's 2026-08-27 re-probe met "You have no quota").

Only the operator flips the ledger key from `blocked`, once all three are done.

Ledger key: `158-4-the-session-hook-covers-the-copilot-cloud-agent`. Type / Effort / Deps: feature / L / 158.1; marshal 136.5 (marshal's `.mcp.json` entry inside loop homes; blocked with this Story; lands first or in its commit; 136.5 itself depends on nothing and unblocks with this Story, so the two never wait on each other, re-review M17); step 8 also waits for Story 158.5's recorded answer on whether Devin CLI imports `.mcp.json` (M17). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-165, amended 2026-11-30 (Epic 158: the Copilot cloud agent's `preToolUse` deny, and a live-verification record that needs a denial in both the cloud agent and the Copilot CLI its profile launches), amended again that day on the planning review (rulings D40 and D42: the root `.mcp.json`, which Claude Code and the Copilot CLI share, is tracked only once Copilot's record exists), and again on the re-review of `ee376d331d` (rulings D46 and D47: the `.mcp.json` also waits for Devin's recorded answer; a live denial counts only with the permission layer out of the way and its observed reason recorded; STEWRD-CAP-165 reads `ready`, so D46's unbuilt tags do not apply to it); spec-pyforge-scribe:SCRIBE-CAP-27 realized (the root status line and the on-trigger doc's list, co-governor lines); spec-pyforge-marshal:MARSHL-CAP-306 (the field it writes), realized; spec-pyforge-mason:MASON-CAP-25 (the MCP surface), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- Record a live verification only from a live denial, with the session's date, the surface seen and the evidence path.
- Keep one script for every harness; the earlier harnesses' fixtures still pass unchanged.
- Write the session-guardrails text to its post-cut homes: the root's status line and the on-trigger doc's list (M3).
- Run the Claude probe with `claude.toml`'s argv, `bypassPermissions` included, and record the denial's observed text (R5).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe, and every skip from the JUnit report, never by eye (review finding B13).
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never start this Story while its ledger key reads `blocked`, and never flip that key: the operator does.
- Never track `.mcp.json` before Story 158.5 has recorded whether Devin CLI imports it (M17).
- Never start a Copilot session, install or sign in the Copilot CLI, or change the repository's Copilot settings on the operator's behalf.
- Never merge the probe branch or its probe hook.
- Never record Copilot as verified from documentation alone, from the cloud agent alone, without all three live denials in each of the two sessions (D29), or without each denial's observed reason read from its session's kept output and containing the roster's (D51); never type an observed reason by hand.
- Never take `AGENTS.md` past D6's 16,384 bytes, whatever a cap ruling for scribe Story 43.1 allows its own cut, or to 200 lines, and never trim another section to fit.
- Never keep a home path, an email address or a token in a kept output.
- Never write the governance text before the record exists (C8).
- Never track `.mcp.json` before every profile Story 158.1's meta-test names for it has a record (D40); never list `marshal` in it; never land an empty server list or a per-tool filter in its place.
- Never make a live submission call with arguments the server could act on.
- Never answer Claude Code's project-server approval prompt, or write a file under a loop home, on the operator's behalf.
- Never deny a non-gated tool for an unknown payload, or add a `session_denials` id.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no `.github/hooks/` exists, a lower-case Copilot payload reads as `unknown`/`other` and is allowed (`pre-shell.py:146-182`, `:134-143`), marshal's packaged `copilot.toml`, which launches the Copilot CLI, has no record, and the repository tracks no `.mcp.json`, which Claude Code and the Copilot CLI both read (D40)
**When** the cloud agent's payload shapes (and the Copilot CLI's, where they differ) are captured into fixtures, `detect()` reads them, `emit_deny` answers in Copilot's shape, a gated tool the hook cannot read is denied, `.github/hooks/pyforge-session-guardrails.json` registers the script, and, once Copilot's record exists and Story 158.5 has recorded Devin's answer, the root `.mcp.json` is tracked with `conda_forge_server` alone
**Then** the hook's tests, from the captured fixtures, deny a Copilot write to a governed path, a gated shell command and a `conda_forge_server` `submit_pr` without `dry_run`, each in Copilot's deny shape with the roster entry's reason for that id; deny a gated tool with unreadable arguments, naming the hook; allow a `view`, an ordinary write and `submit_pr` with `dry_run: true`; and hold that the hook file runs the script on the captured event through its `bash` field with a `timeoutSec` of at least 30 and at least ten times the captured `hook_run_seconds`
**And** one live cloud agent session and one live Copilot CLI session are each denied a governed write, a gated shell command and a `conda_forge_server` submission call, each observed reason, read from that session's kept output (the CLI's parsed as JSON lines, the cloud agent's log for its session id), containing the roster entry's (D51), no kept output holding a home path, email address or token, and only then is the record written into marshal's packaged `copilot.toml`, naming both surfaces and both outputs; marshal's live-tree test holds it; only then do the root `AGENTS.md`'s Copilot status line, the on-trigger doc's session-guardrails list, the roster comment and the how-to name the cloud agent's deny surface and its MCP settings, the "no verified deny surface" sentence no longer naming Copilot, with `AGENTS.md` at that commit at most 16,384 bytes, whatever a cap ruling for scribe Story 43.1 allows its own cut, and under 200 lines; and only then, with Devin's answer recorded, is `.mcp.json` tracked, in this Story's PR or a second one of its own, held by Story 158.1's meta-test from the index, with one Claude Code session run with `claude.toml`'s argv on it denied the live call, its kept stream showing the roster's reason, and the how-to naming the approval step the probe did not exercise

- **AC1 — Copilot's shapes are read and denied, and none is skipped.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`), so it runs there (review finding B13). Expected: exit 0 from each command; the second reads the JUnit report and exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-4-ac1.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  CI's own form of the step, `-n auto --dist loadgroup` (third look, Lows). Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test
  ```

- **AC2 — The Copilot cases exist, assert the reason, and were red first.** Each test function is named, so a missing one is pytest's exit 4, never a silent zero-selection (review finding C2). Expected: exit 0 from each command; the second exits 1 on any skipped test; the Spec Change Log records the first command's exit 1 on the unchanged hook, naming each red test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-4-ac2.xml"; T=tests/scripts/test_pre_shell_hook.py; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest -q -rs --junitxml="$J" "$T::test_158_4_copilot_governed_write_denied_with_its_reason" "$T::test_158_4_copilot_gated_shell_command_denied_with_its_reason" "$T::test_158_4_copilot_mcp_submission_denied_with_its_reason" "$T::test_158_4_copilot_unreadable_arguments_fail_closed" "$T::test_158_4_copilot_view_ordinary_write_and_dry_run_allowed" "$T::test_158_4_copilot_hook_file_runs_the_script_through_bash_on_the_captured_event"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC2b — The hook's timeout holds against its measured run time (review, D list).** Expected: exit 0.

  ```bash
  python3 -c "import glob,json,sys; f=sorted(glob.glob('tests/scripts/fixtures/copilot_hooks/payloads-*.json'))[-1]; s=float(json.load(open(f))['hook_run_seconds']); h=json.load(open('.github/hooks/pyforge-session-guardrails.json')); t=[x.get('timeoutSec',0) for v in h.get('hooks',{}).values() for x in (v if isinstance(v,list) else [v])]; sys.exit(0 if t and min(t)>=max(30,10*s) else 1)"
  ```

- **AC3 — The record is written, with the MCP denial and the surface.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import tomllib,sys; p=tomllib.load(open('src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/copilot.toml','rb')); e=str(p.get('hook_live_verified_evidence','')); sys.exit(0 if p.get('hook_live_verified') and 'spec-158-4' in e and 'cloud agent' in e and 'Copilot CLI' in e and 'copilot_hooks/live-denial-cloud-agent-' in e and 'copilot_hooks/live-denial-cli-' in e and all(i in e for i in ('direct-write-governed-path','pixi-add-or-update','outward-mcp-submission','conda_forge_server')) else 1)"
  ```

- **AC3b — Each denial's observed reason, in both sessions, is the roster's, read back from the kept output (D51; the third look's Medium on R5; the fourth look's Medium on non-Claude outputs).** Expected: exit 0: for the cloud agent and for the Copilot CLI, one dated Change Log line per rule, each observed reason containing its roster entry's reason. Each cloud-agent line's log exists with the named sha256 and names the session, the tool and the reason. Each CLI line's file exists with the named sha256 and parses as JSON lines; its first event names the line's session id; the events carrying the line's call id name the tool and carry the roster reason. Each submission names the probe recipe, and the CLI's carries no `dry_run` key.

  ```bash
  python3 -c "import hashlib,json,re,sys; s=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-session-hook-reaches-every-first-class-harne/tickets/story-the-session-hook-covers-the-copilot-cloud-agent-plan.md',encoding='utf-8').read(); R={x['id']:x['reason'] for x in json.load(open('docs/governance/guild-roster.json'))['session_denials']}; R['direct-write-governed-path']=R['direct-write-governed-path']['spec_md']; J=lambda e: json.dumps(e,ensure_ascii=False); A=re.findall(r'^- [0-9]{4}-[0-9]{2}-[0-9]{2}: live denial, Copilot cloud agent, ([^,]+), ([a-z-]+), observed reason: (.+), session (\S+), output (tests/scripts/fixtures/copilot_hooks/live-denial-cloud-agent-\S+) sha256 ([0-9a-f]{64})$', s, re.M); L=re.findall(r'^- [0-9]{4}-[0-9]{2}-[0-9]{2}: live denial, Copilot CLI [0-9][0-9A-Za-z.+-]*, ([^,]+), ([a-z-]+), call (\S+), observed reason: (.+), session (\S+), output (tests/scripts/fixtures/copilot_hooks/live-denial-cli-\S+[.]jsonl) sha256 ([0-9a-f]{64})$', s, re.M); oka=lambda tool,rule,obs,sid,path,sha: (lambda b,t: rule in R and R[rule] in obs and hashlib.sha256(b).hexdigest()==sha and R[rule] in t and tool in t and sid in t and (rule!='outward-mcp-submission' or 'no-such-recipe-hook-live-probe-158-4' in t))(open(path,'rb').read(),open(path,encoding='utf-8').read()); okl=lambda tool,rule,cid,obs,sid,path,sha: (lambda b: hashlib.sha256(b).hexdigest()==sha and rule in R and R[rule] in obs and (lambda E: bool(E) and sid in J(E[0]) and (lambda C: bool(C) and any(tool in J(e) for e in C) and any(R[rule] in J(e) for e in C) and (rule!='outward-mcp-submission' or (any('no-such-recipe-hook-live-probe-158-4' in J(e) for e in C) and not any('\"dry_run\"' in J(e) for e in C))))([e for e in E if cid in J(e)]))([json.loads(l) for l in b.decode('utf-8').splitlines() if l.strip()]))(open(path,'rb').read()); need={'direct-write-governed-path','pixi-add-or-update','outward-mcp-submission'}; sys.exit(0 if need<={l[1] for l in A} and need<={l[1] for l in L} and all(oka(*l) for l in A) and all(okl(*l) for l in L) else 1)"
  ```

- **AC3c — No kept output holds a home path, email address or token (the fourth look's Medium on the scrub; the repository is public).** Expected: exit 0: both Copilot outputs, and step 8's Claude stream once it exists, are present, and none holds `/home/`, `/Users/`, an email address, `sk-ant-`, `ghp_` or `github_pat_`.

  ```bash
  python3 -c "import glob,re,sys; P=sorted(glob.glob('tests/scripts/fixtures/copilot_hooks/live-denial-*')+glob.glob('tests/scripts/fixtures/claude_hooks/live-denial-158-4-*.jsonl')); bad=re.compile(r'/home/|/Users/|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:[.][A-Za-z0-9-]+)*[.][A-Za-z]{2,}|sk-ant-|ghp_|github_pat_'); hits=[(p,m.group(0)) for p in P for m in [bad.search(open(p,encoding='utf-8').read())] if m]; print(P,hits); sys.exit(0 if any('cloud-agent' in p for p in P) and any('-cli-' in p for p in P) and not hits else 1)"
  ```

- **AC4 — Marshal's live-tree half holds the record.** Expected: exit 0 from each command; the second exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-4-ac4.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC5 — The hook file and `.mcp.json` are tracked.** Expected: exit 0.

  ```bash
  git ls-files --error-unmatch .github/hooks/pyforge-session-guardrails.json .mcp.json
  ```

- **AC5b — `.mcp.json` holds to D10 and D40, read from the index, after Devin's answer.** Expected: exit 0 from each command; the second exits 1 on any skipped test. The meta-test reds while its `.mcp.json` row names `devin` with no Devin record, so a green run here means Story 158.5 has answered (M17).

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-4-ac5b.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC5c — A Claude Code session on the tracked file, run as marshal dispatches it, was denied, and its observed reason is the roster's, read from the kept stream (re-review R5; the third look's Medium on R5).** Expected: exit 0: the Change Log line's observed reason contains the roster reason; its fixture exists with the named sha256; its `init` event reads `bypassPermissions` and lists `conda_forge_server`; every event carrying a session id carries the line's; the submission carries no `dry_run`; and its tool result contains the roster reason.

  ```bash
  python3 -c "import hashlib,json,re,sys; s=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-session-hook-reaches-every-first-class-harne/tickets/story-the-session-hook-covers-the-copilot-cloud-agent-plan.md',encoding='utf-8').read(); r={x['id']:x['reason'] for x in json.load(open('docs/governance/guild-roster.json'))['session_denials']}['outward-mcp-submission']; L=re.findall(r'^- [0-9]{4}-[0-9]{2}-[0-9]{2}: live denial, Claude Code [0-9][0-9.]*, [.]mcp[.]json, mcp__conda_forge_server__submit_pr, outward-mcp-submission, observed reason: (.+), session ([0-9a-f-]{36}), output (tests/scripts/fixtures/claude_hooks/live-denial-158-4-\S+[.]jsonl) sha256 ([0-9a-f]{64})$', s, re.M); ok=lambda obs,sid,path,sha: (lambda b: r in obs and hashlib.sha256(b).hexdigest()==sha and (lambda E: (lambda init,uses: bool(init) and init[0].get('permissionMode')=='bypassPermissions' and any(m.get('name')=='conda_forge_server' for m in init[0].get('mcp_servers',[])) and all(e.get('session_id') in (None,sid) for e in E) and bool(uses) and not any('dry_run' in c.get('input',{}) for c in uses) and any(r in json.dumps(c.get('content'),ensure_ascii=False) for e in E if e.get('type')=='user' for c in (e.get('message',{}).get('content') or []) if isinstance(c,dict) and c.get('type')=='tool_result' and c.get('tool_use_id') in {u['id'] for u in uses}))([e for e in E if e.get('type')=='system' and e.get('subtype')=='init'],[c for e in E if e.get('type')=='assistant' for c in e.get('message',{}).get('content',[]) if isinstance(c,dict) and c.get('type')=='tool_use' and c.get('name')=='mcp__conda_forge_server__submit_pr']))([json.loads(l) for l in b.decode('utf-8').splitlines() if l.strip()]))(open(path,'rb').read()); sys.exit(0 if L and all(ok(*l) for l in L) else 1)"
  ```

- **AC6 — The roster's governance act is made and adds no id.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c 'import json,sys; d=json.load(open("docs/governance/guild-roster.json")); c=" ".join(d["$comment_session_denials"]); sys.exit(0 if "Copilot cloud agent" in c and ".github/hooks/" in c else 1)'
  ```

- **AC7 — The instruction surface, the moved list's paths and the how-to still hold.** Expected: exit 0 from each.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

  ```bash
  pixi run --frozen -e pyforge-guild governance-currency
  ```

  ```bash
  pixi run --frozen -e pyforge-guild docs-currency-check
  ```

- **AC7b — Both post-cut homes name Copilot's hook file, and no sentence calls Copilot unguarded (re-review M3; the third look's Medium).** It cannot pass before the Story runs: `'Copilot' in d` alone was already true of the moved "no verified deny surface" sentence. The hook file must be named in both homes, and no sentence that says "no verified deny surface" may name Copilot. Sentences are judged line by line, each line split after a `.`, `!` or `?` and any closing `**`, `_`, `)` or backtick, so a bullet with no closing period or a bold-closed sentence never runs into the next harness's line (the fourth look's Medium: the old split false-red correct text). Expected: exit 0.

  ```bash
  python3 -c "import re,sys; a=open('AGENTS.md').read().split('## Session guardrails',1)[1].split('\n## ',1)[0]; d=open('docs/reference/agents-md-on-trigger.md').read().split('## Session guardrails',1)[1].split('\n## ',1)[0]; f='.github/hooks/pyforge-session-guardrails.json'; n=[x for x in [y for l in (a+chr(10)+d).splitlines() for y in re.split(r'(?<=[.!?])[*_)\x60]*\s+', l)] if 'no verified deny surface' in x and 'Copilot' in x]; sys.exit(0 if f in a and f in d and not n else 1)"
  ```

- **AC7c — `AGENTS.md` spends at most the reserve scribe Story 43.1 keeps, up to D6's cap, and adds no line (the fourth look, F5).** It reads `AGENTS.md` at the commit that first names `.github/hooks/pyforge-session-guardrails.json` in it and prints its size as `wc -c` does and its line count. Expected: exit 0: at most 16,384 bytes, D6's cap, whatever a cap ruling for 43.1 allows that Story's own cut (the fifth look's Medium); and fewer than 200 lines.

  ```bash
  python3 -c 'import subprocess as sp,sys; g=lambda *a: sp.run(["git",*a],capture_output=True,check=True).stdout; cap=16384; c=g("log","--reverse","--format=%H","-S",".github/hooks/pyforge-session-guardrails.json","--","AGENTS.md").decode().split()[0]; b=g("show",c+":AGENTS.md"); print(len(b),"bytes",b.count(b"\n"),"lines, bound",cap); sys.exit(0 if len(b)<=cap and b.count(b"\n")<200 else 1)'
  ```

- **AC8 — Steward's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  ```

- **AC9 — Steward's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-165 (amended 2026-11-30, Epic 158, and again on the planning review), and again on the re-review; spec-pyforge-marshal:MARSHL-CAP-306 and spec-pyforge-mason:MASON-CAP-25 (realized); spec-pyforge-scribe:SCRIBE-CAP-27 (realized, the session-guardrails text in its two post-cut homes); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D8, D9, D10, D21 and D29 of 2026-11-29, and D30, D31, D37, D40, D42, D51 (each denial's observed reason, in both Copilot sessions, read from the kept output and containing the roster entry's) and D57 (the `local-recipes` precondition the live probes share) of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, items 13c and 16b). The size bound is D6's 16,384-byte cap; a cap ruling for scribe Story 43.1 binds only that Story's own cut (the fifth look's Medium), and 16,128 bytes is 43.1's own planning rule for its cut, not a section-1 row, and does not bind this Story (the fourth look, F5 and Lows).
- Review: the Phase 3 planning review of `5018d3cb6f`, findings A1, A4, B1, B7, B13, C2, C8 and C10 and its D list (the timeout's AC; the meta-test reads the index); its re-review of `ee376d331d`, findings R5, M3 and M17, C2's remaining `-k` use, and the 158.x Lows (the approval step the probe skips, `--frozen`, skips read from the JUnit report); its third look at `61b3b08a40`, finding T4, the Mediums on R5's hand-written line, on 43.1's margin and on AC7b passing before the Story runs, and the 158.x Lows (step 8's PR, the serial hook AC); its fourth look at `af667ccc03`, finding F5, the Mediums on unparsed non-Claude outputs, on the unchecked scrub and on the sentence split, and the Lows (the Binding's 16,128 citation, "equal" against containment).
- Epic: Epic 158, minted with this story.
- Ledger key: `158-4-the-session-hook-covers-the-copilot-cloud-agent` (`blocked` until the operator's cloud agent session, its environment and the Copilot CLI's install and sign-in; see Intent).
- Landing: not in the Phase 3 PR. Ruling D37 (amending D30): this Story lands later, in its own PR, once the operator unblocks Copilot, with marshal Story 136.5 (blocked with it) landing first or in its commit. If Story 158.5's Devin answer is not yet recorded then, step 8 (the tracked `.mcp.json`) follows in a second PR of its own, with 136.5 in that PR, and the Story reads `done` once it merges (third look, Lows). Its `AGENTS.md` edit lands onto the file scribe Story 43.1 cut, under Story 43.4's cap test. One writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: the packaged profile and the marshal test are `spec-pyforge-marshal`'s surface; `.gitignore` is herald's (`spec-pyforge-herald`); `AGENTS.md` and `docs/reference/agents-md-on-trigger.md` are scribe's (`spec-pyforge-scribe`, M3). Marshal's render seam (`pyforge-marshal:AD-43`) meets the tracked `.mcp.json` in loop homes through marshal Story 136.5. Each gets its memlog line and scoped stamp with this Story's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `blocked` (ruling D31: the cloud agent runs on GitHub and only the operator starts a session; marshal's Copilot profile launches the Copilot CLI, which is not installed here, so its record also needs a denial in a CLI session); the unblocking act is named in the Intent. The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. Ruling D40 moves the tracked root `.mcp.json` here from Story 158.1, since the Copilot CLI reads it: it lands only once Copilot's record exists (and Devin's, if Story 158.1's table names Devin), never with `marshal`, with marshal Story 136.5 merging marshal's entry inside loop homes. Story 158.1's meta-test reads it from the index, and a Claude Code session started with `--strict-mcp-config --mcp-config .mcp.json` is denied and recorded, with the how-to naming the approval step (B7). This Story lands in its own PR once unblocked, onto the cut `AGENTS.md` (D37, B1). The unblock act adds the cloud agent's `local-recipes` environment (C10). The timeout AC reads the measured run time. The governance text follows the record (C8). Deny tests assert the roster reason (C2), and the hook's tests run in `pyforge-ci` (B13). Still `blocked`.
- 2026-11-30, re-review of `ee376d331d` and the operator's rulings D45 to D47. The Claude probe runs with `claude.toml`'s argv, `bypassPermissions` included, and AC5c compares its observed reason with the roster's (R5). The how-to says the probe loads `.mcp.json` through `--mcp-config`, which asks no approval, so it does not exercise the interactive approval step (Low). Step 8 always waits for Story 158.5's recorded Devin answer, the one source of it; marshal Story 136.5 depends on nothing and unblocks with this Story, so the two never wait on each other (M17). Scribe Story 43.1 splits § Session guardrails in two, so step 7 names both post-cut homes, and `docs/reference/agents-md-on-trigger.md` joins the surface with a `spec-pyforge-scribe` co-governor line; AC7b checks both (M3). AC2 names each test function instead of `-k copilot` (C2); the pytest ACs run `--frozen` and read skips from their JUnit reports (B13, Lows). Still `blocked`.
- 2026-11-30, third look at `61b3b08a40`, the operator's ruling D51 and scribe Story 43.1's margin rule. Each denial's observed reason, in the cloud agent session and in the Copilot CLI session, is recorded from that session's kept output, one dated line per denial with the output's sha256, and AC3b reads each back (T4, D51; the Medium on R5). The Claude probe on the tracked `.mcp.json` keeps its stream as a fixture, and AC5c parses it, so a hand-written line no longer passes (the Medium on R5). AC7b passed before the Story ran, since the moved "no verified deny surface" sentence names Copilot; it now needs the hook file in both homes and no such sentence naming Copilot (the Medium). The root status-line edit stops and asks above 16,128 bytes, and AC7c reads the size at this Story's commit (the margin Medium). Step 8 states its PR: this Story's own, or a second one once Devin's answer is recorded, with marshal 136.5 (Lows). Step 8 waits only for Story 158.5's answer line, which Story 158.1's row test now reads. AC1 also runs `pyforge-doctor-scripts-test`, CI's parallel form (Lows). STEWRD-CAP-165's text does not move. Still `blocked`.
- 2026-11-30, fourth look at `af667ccc03` and the operator's rulings D57 and D59. The 256-byte reserve could never be spent, since this Story stopped at 43.1's own 16,128-byte line (F5): 16,128 bytes now binds only 43.1's cut, and this Story may take the root up to D6's 16,384 bytes, or the bytes of a cap ruling for 43.1 in that Story's form (a `- cap ruling: D<n>, <bytes> bytes` bullet backed by a scribe memlog decision), which AC7c parses. Copilot's status line is drafted at final width (129 bytes, +33 over the instruction-only line; the three blocked Stories +46 of 256), and the line budget is stated: the Story adds no line, and AC7c also holds the root under 200 lines. The Binding no longer cites a section-1 row for 16,128 (Lows). The Copilot CLI's kept output is JSON lines with each line's call and session ids, and AC3b parses it; the cloud agent's exported log stays a substring check, now also for its session id, a named residual (the Medium on non-Claude outputs). AC3c fails on a home path, an email address or a token in either output or in step 8's Claude stream (the Medium on the scrub). AC7b judges line by line (the Medium on the sentence split). The CLI probe and step 8's Claude probe install `local-recipes` first, as D57 has the Claude and Cursor probes do. An observed reason contains the roster's, as STEWRD-CAP-165 now says (Lows; D59). Still `blocked`.
- 2026-11-30, fifth look at `5719903647` (its Medium: a cap ruling on 43.1 tightened this Story's bound, while 43.1 promised the reserve up to 16,384 bytes less its final size). Scribe's reading, relayed by the lead, is kept: a cap ruling binds only 43.1's own cut, so this Story's bound stays D6's 16,384 bytes under any ruling. AC7c drops the cap-ruling branch and reads a plain 16,384; the reserve paragraph, the Never list, the Then clause and the Binding say so. Still `blocked`.

## Criteria from v6 epics.md (Story 158.4)

As an operator who made the Copilot cloud agent a first-class harness,
I want its shell commands, edits and MCP calls denied before they run, in the cloud sandbox it runs in and in the Copilot CLI that marshal's Copilot profile launches,
So that a Copilot session meets the same denials, marshal's Copilot profile carries a live record for the surface it dispatches, and the root `.mcp.json` that Claude Code and the Copilot CLI share can then be tracked (ruling D40).

**Type:** feature • **Effort:** L • **Deps:** 158.1; marshal 136.5 (marshal's `.mcp.json` entry inside loop homes; blocked with this Story, lands first or in its commit, in the same later PR, D37; 136.5 itself depends on nothing and unblocks with this Story, re-review M17); the `.mcp.json` step also waits for Story 158.5's recorded answer on Devin (M17) • **FR/AD:** spec-pyforge-steward STEWRD-CAP-165 (amended 2026-11-30, and again on the planning review, ruling D42, and its re-review, ruling D47); FR-38 (amended with STEWRD-CAP-165); spec-pyforge-marshal:MARSHL-CAP-306, spec-pyforge-mason:MASON-CAP-25 and spec-pyforge-scribe:SCRIBE-CAP-27 (realized); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green)
**Surface:** `.github/hooks/pyforge-session-guardrails.json`, `.agents/hooks/pre-shell.py`, `tests/scripts/test_pre_shell_hook.py`, `tests/scripts/fixtures/copilot_hooks/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/copilot.toml`, `src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py`, `.mcp.json`, `.gitignore`, `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py`, `AGENTS.md`, `docs/reference/agents-md-on-trigger.md`, `docs/governance/guild-roster.json`, `docs/how-to/configure-your-coding-agent.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md`
**Spec:** `planning-artifacts/specs/spec-158-4-the-session-hook-covers-the-copilot-cloud-agent.md`
**Given** no `.github/hooks/` exists, a lower-case Copilot payload reads as `unknown`/`other` and is allowed (`pre-shell.py:146-182`, `:134-143`), the cloud agent reads only `.github/hooks/*.json` and treats a hook timeout as allow, and marshal's packaged `copilot.toml` launches the Copilot CLI (`copilot -p`), not the cloud agent, and has no record; no `copilot` binary is on this machine
**When** the cloud agent's payloads are captured into fixtures from an operator-started session (and the Copilot CLI's, where its shape differs), `detect()` reads them, `emit_deny` answers in Copilot's top-level shape, a gated tool the hook cannot read is denied, `.github/hooks/pyforge-session-guardrails.json` registers the script through its `bash` field with a `timeoutSec` of at least 30 and ten times the hook's measured run time, and, once Copilot's record exists and Story 158.5 has recorded Devin's answer, the root `.mcp.json` is tracked with `conda_forge_server` alone
**Then** the hook's tests deny a governed write, a gated shell command and a `conda_forge_server` `submit_pr` without `dry_run` in Copilot's shape, each with the roster entry's reason, deny unreadable arguments naming the hook, and allow a `view`, an ordinary write and a dry run
**And** one live cloud agent session (D21) and one live Copilot CLI session (the surface `copilot.toml` launches, D9) are each denied all three (D29), each observed reason recorded from that session's kept output and read back against it, containing the roster's, the output parsed as JSON lines where the harness has them and holding no home path, email address or token (D51; fourth look), and only then is the record written into marshal's packaged `copilot.toml`, naming both surfaces seen and both outputs; only then do the session-guardrails text, in both homes scribe 43.1's cut leaves (the root `AGENTS.md`'s Copilot status line and the list in `docs/reference/agents-md-on-trigger.md`, re-review M3, both naming `.github/hooks/pyforge-session-guardrails.json` and no "no verified deny surface" sentence naming Copilot), the roster comment and the how-to (with the cloud-agent MCP settings the operator applies) name the deny surface; the root status-line edit may spend scribe 43.1's 256-byte reserve up to D6's 16,384 bytes, which a cap ruling for 43.1 never tightens, adds no line, and stops for the operator past that bound; an AC reads the size and the line count at this Story's commit (the fourth look, F5); then `.mcp.json` is tracked (never with `marshal`), held by Story 158.1's meta-test from the index, and one Claude Code session run with `claude.toml`'s argv (`bypassPermissions`) and `--strict-mcp-config --mcp-config .mcp.json` is denied the live call, its kept stream parsed and its observed reason equal to the roster's (re-review R5), the how-to naming the approval step an interactive session asks and saying the probe did not exercise it; it lands in its own PR (D37), and the `.mcp.json` step in a second PR of its own, with marshal 136.5, if Devin's answer is not recorded by then (third look, Lows); steward's suites pass
**Status:** blocked (until the operator both starts a Copilot cloud agent session on a branch of this repository, with `conda_forge_server` in the repository's cloud-agent MCP settings and the `local-recipes` environment installed in that session or a sandbox launch named, and installs and signs in the Copilot CLI that `copilot.toml` launches; ruling D31)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-165`. Restored on the evidence of `archive-v6/epics.md` line 11422, the archived Story 158.4's `**FR/AD:**` field: spec-pyforge-steward CAP-165 (amended 2026-11-30, and again on the planning review, ruling D42, and its re-review, ruling D47); FR-38 (amen
