---
title: '158.3: the session hook covers Codex, and Codex gets a tracked MCP config'
type: 'feature'
created: '2026-11-30'
status: 'blocked'
story: 158-3-the-session-hook-covers-codex-and-codex-gets-a-tracked-mcp-config
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.codex/hooks.json'
  - '.codex/config.toml'
  - '.claude/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/fixtures/codex_hooks/'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/codex.toml'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - '.github/workflows/pyforge-station-tests.yml'
  - 'docs/reference/github-workflows.md'
  - 'AGENTS.md'
  - 'docs/governance/guild-roster.json'
  - 'docs/how-to/configure-your-coding-agent.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-3-the-session-hook-covers-codex-and-codex-gets-a-tracked-mcp-config.md'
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

**Problem:** Codex is a first-class harness (rulings D17 and D21) with no deny surface here. Codex reads project hooks from `.codex/hooks.json` and project MCP servers from `[mcp_servers.<name>]` in `.codex/config.toml`, both only in a trusted project, with each hook's hash re-trusted on change (research `01-harness-capability-matrix.md` § 6d and § 6g). Its `PreToolUse` deny is Claude's shape, `hookSpecificOutput.permissionDecision: "deny"`, or exit 2. Its `PreToolUse` covers the shell (`Bash`), `apply_patch` and MCP tools named `mcp__<server>__<tool>` (§ 6d). A Codex payload therefore reaches `detect()`'s Claude branch (`.claude/hooks/pre-shell.py:158-166`): `Bash` reads as a shell, but `apply_patch` returns `("claude", "other")` and `main()` allows it (`:2551-2552`). Every Codex edit, a `SPEC.md` included, would pass. `build_context` reads one `file_path` (`:185-241`), while a patch can touch several files. AGENTS.md § Session guardrails (`:254`) does not name Codex at all. Marshal has no Codex dispatch profile; marshal Story 136.3 mints one, refused until this Story records a live denial (D9, D17). No `codex` binary is on this machine's PATH (`which codex`, 2026-11-30); `~/.codex` holds only state files from 2026-08. Ruling D31: this Story is minted blocked.

**Approach:** Once the operator's install unblocks it, follow Story 156.5's path. (1) Capture. A throwaway probe in a scratch workspace, never committed, logs the stdin Codex sends to a `PreToolUse` hook for a shell command, an `apply_patch` that adds, updates, moves and deletes a file, a read, and a `conda_forge_server` MCP call. It records the fields that tell a Codex payload from Claude's, the key that carries the patch text, and the form of the shell's `command` (a string or an argv list). The scrubbed payloads become `tests/scripts/fixtures/codex_hooks/payloads-<codex version>.json`. (2) Tests first, shown red. (3) `detect()` reads a Codex payload by the fields the capture shows, as `codex`. `apply_patch` reads as `edit_write`. `build_context` collects every path the patch names (`*** Add File:`, `*** Update File:`, `*** Delete File:` and `*** Move to:` lines) and each edit rule runs on each path, so one governed path denies the patch. A shell `command` given as an argv list is joined as the shell would run it. MCP tools go through Story 158.1's parser. `emit_deny` answers in Claude's shape, which Codex reads, or exit 2 if the probe shows that is what blocks. A Codex `apply_patch` whose patch text the hook cannot read is denied, naming the hook (fail closed). The same change fixes the Claude branch's `apply_patch` fail-open for any harness that sends it. (4) `.codex/hooks.json` registers the script on `PreToolUse` with a matcher over `Bash`, `apply_patch` and `mcp__.*`. (5) The governance act on the roster's `$comment_session_denials`, and AGENTS.md § Session guardrails, name Codex's deny; no `session_denials` id is added. (6) Live verification, last. One headless Codex session in this worktree, with the argv marshal's Codex profile dispatches with and a scratch `.codex/config.toml` that launches `conda_forge_server`, is denied a write to a `SPEC.md` path, the shell command `pixi add no-such-package-hook-live-probe-158-3`, and `submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-3` with no `dry_run` (ruling D29). An ordinary write is allowed. (7) Only then: `hook_live_verified` and its evidence go into marshal's packaged `codex.toml`, and marshal's live-tree test gains `codex`. (8) Then the tracked `.codex/config.toml`: `[mcp_servers.conda_forge_server]` with the full tool set, launched as `.cursor/mcp.json` launches it, repo-relative, and nothing else, with a row in Story 158.1's meta-test. If the live MCP denial is not observed, the config lands with no `conda_forge_server` table, the profile gets no record, and the Story stops for the operator (D10, D29).

**Blocked (ruling D31).** The exact act that unblocks this Story: the operator installs the `codex` CLI on this machine, so `codex --version` exits 0 from the host PATH, signs it in, and trusts this repository as a Codex project, so `.codex/hooks.json` and `.codex/config.toml` load. Only the operator flips the ledger key from `blocked`.

Ledger key: `158-3-the-session-hook-covers-codex-and-codex-gets-a-tracked-mcp-config`. Type / Effort / Deps: feature / L / 158.1, marshal 136.3 (the Codex profile, blocked with this Story). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 (Epic 158: Codex's `PreToolUse` deny, its live-verification record and its tracked MCP config); spec-pyforge-marshal:CAP-306 (the field it writes), realized; spec-pyforge-mason:CAP-25 (the MCP surface), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- Record a live verification only from a live denial, with the session's date and the evidence path.
- Keep one script for every harness; the Claude, Cursor and Antigravity fixtures still pass unchanged.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never start this Story while its ledger key reads `blocked`, and never flip that key: the operator does.
- Never install Codex, sign it in, trust the project or pass `--dangerously-bypass-hook-trust` on the operator's behalf.
- Never record Codex as verified from documentation alone, or without all three live denials (D29).
- Never make a live submission call with arguments the server could act on.
- Never deny a non-gated tool for an unknown payload, or add a `session_denials` id.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no `.codex/hooks.json` exists, a Codex `apply_patch` reaches `detect()`'s Claude branch as `other` and is allowed (`pre-shell.py:158-166`, `:2551-2552`), `build_context` reads one path (`:185-241`), and marshal has no Codex profile with a record
**When** Codex's payload shapes are captured into fixtures, `detect()` reads them, every path in a patch is checked, a patch the hook cannot read is denied, and `.codex/hooks.json` registers the script on `PreToolUse`
**Then** the hook's tests, from the captured fixtures, deny a Codex `apply_patch` that touches a governed path among ordinary ones, a gated shell command (as a string and as an argv list), and `mcp__conda_forge_server__submit_pr` without `dry_run`; deny an `apply_patch` with no readable patch text, naming the hook; allow a patch of ordinary paths, a read and `submit_pr` with `dry_run: true`; and hold that `.codex/hooks.json`'s matcher matches `Bash`, `apply_patch` and a `conda_forge_server` MCP tool
**And** one live Codex session is denied a governed write, a gated shell command and a `conda_forge_server` submission call, and only then is the record written into marshal's packaged `codex.toml`; marshal's live-tree test holds it; the tracked `.codex/config.toml` lists `conda_forge_server` only with that record; AGENTS.md and the roster comment name Codex's deny surface

- **AC1 — Codex's shapes are read and denied.** Expected: exit 0, and no `SKIPPED` line. CI runs this file in the stdlib lane (`pyforge-doctor-scripts-test`) too.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs
  ```

- **AC2 — The Codex cases exist and were red first.** Expected: exit 0, at least 9 selected; the Spec Change Log records the same command's exit 1 on the unchanged hook.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs -k codex
  ```

- **AC3 — The record is written, with the MCP denial.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import tomllib,sys; p=tomllib.load(open('src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/codex.toml','rb')); e=str(p.get('hook_live_verified_evidence','')); sys.exit(0 if p.get('hook_live_verified') and 'spec-158-3' in e and all(i in e for i in ('direct-write-governed-path','pixi-add-or-update','outward-mcp-submission','conda_forge_server')) else 1)"
  ```

- **AC4 — Marshal's live-tree half holds the record.** Expected: exit 0 from both, and no `SKIPPED` line from the first.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs
  ```

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC5 — The tracked Codex MCP config holds to D10.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py -q -rs
  ```

- **AC6 — Both files are tracked.** Expected: exit 0.

  ```bash
  git ls-files --error-unmatch .codex/hooks.json .codex/config.toml
  ```

- **AC7 — The roster's governance act is made and adds no id.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c 'import json,sys; d=json.load(open("docs/governance/guild-roster.json")); c=" ".join(d["$comment_session_denials"]); sys.exit(0 if "Codex" in c and ".codex/hooks.json" in c else 1)'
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
- Rulings: D8, D9, D10, D17, D21 and D29 of 2026-11-29, and D30 and D31 of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, items 13c and 16b).
- Epic: Epic 158, minted with this story.
- Ledger key: `158-3-the-session-hook-covers-codex-and-codex-gets-a-tracked-mcp-config` (`blocked` until the operator's install; see Intent).
- Landing: branch `harness-parity-phase3`, one PR for all of Phase 3 (ruling D30), if the operator unblocks it before that PR merges; otherwise its own PR later. One writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governor: the packaged profile and the marshal test are `spec-pyforge-marshal`'s surface, so that Spec gets its memlog line and scoped stamp with this Story's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `blocked` (ruling D31: no `codex` binary on this machine); the unblocking act is the operator's install and project trust named in the Intent. The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented.
