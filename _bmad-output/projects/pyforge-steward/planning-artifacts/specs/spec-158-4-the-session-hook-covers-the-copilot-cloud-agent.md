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

**Approach:** Once the operator's session unblocks it, follow Story 156.5's path. (1) Capture. On a scratch branch of this repository, a throwaway `.github/hooks/` probe (never merged) writes the stdin of `preToolUse`, and of the `PreToolUse` alias, to the session's log, for a shell command, a `create`, an `edit`, a `view` and a `conda_forge_server` MCP call. The probe also records which output and exit code deny, the MCP tool's name in the payload, and the hook's run time. The operator copies the log. The scrubbed payloads become `tests/scripts/fixtures/copilot_hooks/payloads-<date>.json`. (2) Tests first, shown red. (3) `detect()` reads the event form the capture shows denying reliably, as `copilot`. If it is the lower-case form, `toolName` and its arguments (a JSON string or an object, as captured) are read: `bash` as a shell, `create` and `edit` as edits, an MCP tool through Story 158.1's parser. `emit_deny` answers in Copilot's top-level shape with the exit code the probe showed blocks. A gated Copilot tool whose arguments the hook cannot read is denied, naming the hook (fail closed), and `_is_gated_tool` also reads `toolName`. (4) `.github/hooks/pyforge-session-guardrails.json` registers `python3 .claude/hooks/pre-shell.py` in its `bash` field on that event, with a `timeoutSec` at least ten times the hook's measured run time, since a timeout allows. (5) The governance act on the roster's `$comment_session_denials`, and AGENTS.md § Session guardrails, name the Copilot cloud agent's deny; no `session_denials` id is added. (6) Live verification, last, in two sessions. One Copilot cloud agent session on a branch carrying the file, with `conda_forge_server` in the repository's cloud-agent MCP settings (D21), and one Copilot CLI session, `copilot -p` as `copilot.toml` launches it, run in a checkout of a branch carrying the file with `conda_forge_server` reachable through the root `.mcp.json` (D9), are each denied a write to a `SPEC.md` path, the shell command `pixi add no-such-package-hook-live-probe-158-4`, and `submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-4` with no `dry_run` (ruling D29). An ordinary write is allowed in each. If the CLI's payload or deny shape differs from the cloud agent's, the CLI's capture becomes fixtures too, and `detect()` reads both. (7) Only when both sessions were denied: `hook_live_verified` and its evidence go into marshal's packaged `copilot.toml`, naming both surfaces seen (the cloud agent and the Copilot CLI), and marshal's live-tree test gains `copilot`. A cloud-agent denial alone writes no record, since the profile dispatches the CLI. (8) The how-to gives the cloud-agent MCP settings JSON for the operator (`conda_forge_server` launched through pixi, repo-relative) and says that Copilot CLI also reads the root `.mcp.json` (Story 158.1). There is no tracked Copilot MCP file to land.

**Blocked (ruling D31).** Two acts unblock this Story, both the operator's. (a) The cloud agent: the operator starts a Copilot cloud agent session on a branch of this repository (for the capture, then for the live verification), with `conda_forge_server` added to the repository's Copilot cloud-agent MCP settings, and hands the agent the session log. (b) The Copilot CLI: the operator installs it where marshal's profile finds it (`copilot --version` exits 0 from the host PATH or from `.pixi/envs/pyforge-guild/bin`) and signs it in on an account with quota (the profile's 2026-08-27 re-probe met "You have no quota"). Only the operator flips the ledger key from `blocked`, once both are done.

Ledger key: `158-4-the-session-hook-covers-the-copilot-cloud-agent`. Type / Effort / Deps: feature / L / 158.1. Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 (Epic 158: the Copilot cloud agent's `preToolUse` deny, and a live-verification record that needs a denial in both the cloud agent and the Copilot CLI its profile launches); spec-pyforge-marshal:CAP-306 (the field it writes), realized; spec-pyforge-mason:CAP-25 (the MCP surface), realized; no AD moves.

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
- Never make a live submission call with arguments the server could act on.
- Never deny a non-gated tool for an unknown payload, or add a `session_denials` id.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no `.github/hooks/` exists, a lower-case Copilot payload reads as `unknown`/`other` and is allowed (`pre-shell.py:146-182`, `:134-143`), and marshal's packaged `copilot.toml`, which launches the Copilot CLI, has no record
**When** the cloud agent's payload shapes (and the Copilot CLI's, where they differ) are captured into fixtures, `detect()` reads them, `emit_deny` answers in Copilot's shape, a gated tool the hook cannot read is denied, and `.github/hooks/pyforge-session-guardrails.json` registers the script
**Then** the hook's tests, from the captured fixtures, deny a Copilot write to a governed path, a gated shell command and a `conda_forge_server` `submit_pr` without `dry_run`, each in Copilot's deny shape naming the rule; deny a gated tool with unreadable arguments, naming the hook; allow a `view`, an ordinary write and `submit_pr` with `dry_run: true`; and hold that the hook file runs the script on the captured event through its `bash` field with a `timeoutSec` of at least 30
**And** one live cloud agent session and one live Copilot CLI session are each denied a governed write, a gated shell command and a `conda_forge_server` submission call, and only then is the record written into marshal's packaged `copilot.toml`, naming both surfaces; marshal's live-tree test holds it; AGENTS.md, the roster comment and the how-to name the cloud agent's deny surface and its MCP settings

- **AC1 — Copilot's shapes are read and denied.** Expected: exit 0, and no `SKIPPED` line. CI runs this file in the stdlib lane (`pyforge-doctor-scripts-test`) too.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs
  ```

- **AC2 — The Copilot cases exist and were red first.** Expected: exit 0, at least 9 selected; the Spec Change Log records the same command's exit 1 on the unchanged hook.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs -k copilot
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

- **AC5 — The hook file is tracked.** Expected: exit 0.

  ```bash
  git ls-files --error-unmatch .github/hooks/pyforge-session-guardrails.json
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

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30, Epic 158); spec-pyforge-marshal:CAP-306 and spec-pyforge-mason:CAP-25 (realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D8, D9, D10, D21 and D29 of 2026-11-29, and D30 and D31 of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, item 13c).
- Epic: Epic 158, minted with this story.
- Ledger key: `158-4-the-session-hook-covers-the-copilot-cloud-agent` (`blocked` until the operator's cloud agent session and the Copilot CLI's install and sign-in; see Intent).
- Landing: branch `harness-parity-phase3`, one PR for all of Phase 3 (ruling D30), if the operator unblocks it before that PR merges; otherwise its own PR later. One writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governor: the packaged profile and the marshal test are `spec-pyforge-marshal`'s surface, so that Spec gets its memlog line and scoped stamp with this Story's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `blocked` (ruling D31: the cloud agent runs on GitHub and only the operator starts a session; marshal's Copilot profile launches the Copilot CLI, which is not installed here, so its record also needs a denial in a CLI session); the unblocking act is named in the Intent. The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented.
