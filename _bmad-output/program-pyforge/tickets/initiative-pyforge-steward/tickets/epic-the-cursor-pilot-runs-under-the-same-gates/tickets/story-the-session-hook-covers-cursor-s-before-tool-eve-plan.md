---
title: '156.5: the session hook covers Cursor''s before-tool events and fails closed on a payload it does not know'
type: feature
ticket: 5
created: '2026-11-29'
status: done
story: 156-5-the-session-hook-covers-cursor-s-before-tool-events-and-fails-closed-on-a-payload-it-does-not-know
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - '.cursor/hooks.json'
  - '.claude/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/test_session_denial_forms.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml'
  - 'AGENTS.md'
  - 'docs/governance/guild-roster.json'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-156-5-the-session-hook-covers-cursor-s-before-tool-events-and-fails-closed-on-a-payload-it-does-not-know.md'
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

**Problem:** Cursor's `preToolUse` covers `Write`, so an edit can be denied before it lands (gap analysis section 4); `.cursor/hooks.json`'s "no before-edit event" is stale. Cursor also auto-imports `.claude/settings.json` hooks with a Cursor-shaped payload (`Shell`, a lower-case event name), which the hook fails open on, so in Cursor it runs twice, once as a silent no-op. Rulings D8 and D21: staged, fail closed, Cursor first, live-verified once and recorded in readiness data; the corrections D28 put that record in marshal's dispatch profile for the harness.

**Approach:** Capture Cursor's `preToolUse` and imported-hook payload shapes from Cursor's documentation and one live session's hook input (logged to a scratch file by a throwaway probe, never committed), write them as test fixtures, then teach `detect()` both. In `main()`, a payload on a gated tool whose harness or event the hook does not recognise is denied with a message naming `.claude/hooks/pre-shell.py`; a non-gated tool is still allowed. The hook's MCP matcher learns Cursor's MCP tool names from the captured payload. The governance act ruling D8 names lands with this Story, on `docs/governance/guild-roster.json`'s `$comment_session_denials`: Cursor now has a before-edit and a before-MCP deny, and the hook's fail-closed refusals (an unrecognised payload on a gated tool here, an import failure in Story 155.2) are named there, and in `AGENTS.md` § Session guardrails, as the hook's failure posture outside the closed list, so `session_denials` keeps its 21 ids (Story 155.5's count, and steward STEWRD-CAP-165's success) and "the hook never denies anything not named here" stays true of the list. Tests first; the live verification last: after marshal Story 135.1 has added the profile field, one live Cursor session is denied a governed write, a gated shell command and a `conda_forge_server` submission call (ruling D29). The MCP call names a recipe that does not exist and omits `dry_run`, so a denial that failed would still submit nothing, and its MCP config is a scratch, untracked one (Story 156.6 tracks the file only after this record exists). Then write `hook_live_verified` (the session's date) and `hook_live_verified_evidence` (the transcript or log path and the denied calls) into the packaged Claude and Cursor profiles, each from an observed denial, and add marshal's test `tests/meta/test_harness_profiles_live_verified.py` (marked `live_tree`, the test spec-pyforge-marshal:MARSHL-CAP-306's success names), which holds that both profiles carry the field with its evidence and that Cursor's evidence names the MCP denial.

Ledger key: `156-5-the-session-hook-covers-cursor-s-before-tool-events-and-fails-closed-on-a-payload-it-does-not-know`. Type / Effort / Deps: feature / L / 155.2, 155.5, marshal 135.1 (the profile field; same PR, hand order). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-165, amended 2026-11-29 (Cursor's coverage, the fail-closed payload rule, the live-verification record); spec-pyforge-marshal:MARSHL-CAP-306 (the profile field), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- Record a live verification only from a live denial, with the session's date and the evidence path.
- Keep one script for every harness.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never record a harness as verified from documentation alone.
- Never deny a non-gated tool for an unknown payload.
- Never land marshal's gate (Story 135.1) without Claude's and Cursor's records: if a live Cursor session cannot be run, stop and ask the operator.
- Never write Cursor's record without the live MCP submission denial (D29), and never make a live submission call with arguments the server could act on.
- Never add a `session_denials` id for a fail-closed refusal: the closed list keeps its 21 ids.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `.cursor/hooks.json` registers `beforeShellExecution` and a post-edit `afterFileEdit` warn only, `detect()` (`pre-shell.py:90-113`) returns `unknown` for Cursor's shape of an imported Claude hook, and `main()` then allows the call
**When** `.cursor/hooks.json` registers `preToolUse` for `Write`, `StrReplace`, `Delete` and MCP in place of the `afterFileEdit` warn, `detect()` learns Cursor's `preToolUse` payload and its shape for imported Claude hooks, and an unrecognised payload on a gated tool is denied with a message naming the hook
**Then** the hook's tests deny a Cursor `preToolUse` Write, StrReplace or Delete on a governed path, a Cursor `preToolUse` MCP call of a `conda_forge_server` submission tool without `dry_run`, a Cursor-shaped imported-hook payload on a gated tool and an unknown payload on a gated tool, each naming the hook, and allow the same tools on an ungoverned path
**And** one live Cursor session (headless `cursor-agent -p`, or the operator's IDE) is denied a governed write, a gated shell command and a `conda_forge_server` submission call (ruling D29), and only then are the date and the evidence of all three written as `hook_live_verified` and `hook_live_verified_evidence` into marshal's packaged Cursor profile; Claude's are written the same way from a live denial in the implementing session; no other profile gains the field; and a marshal live-tree test holds that the packaged Claude and Cursor profiles carry the field with its evidence (spec-pyforge-marshal:MARSHL-CAP-306's success)
**And** `AGENTS.md` § Session guardrails and `docs/governance/guild-roster.json`'s `$comment_session_denials` (the governance act ruling D8 names) no longer say Cursor has no before-edit deny, both name the fail-closed refusals as the hook's failure posture outside the closed list, `session_denials` keeps its 21 ids, and the counts match the roster

- **AC1 — Cursor's events and unknown payloads are denied.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs
  ```

- **AC1b (the denial forms, where CI runs them).** Expected: exit 0, and no `SKIPPED` line. The file skips whole under the stdlib-only `pyforge-ci` (its module-level `importorskip("yaml")`); CI's `scripts-lib-test` runs it in `pyforge-guild`.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_session_denial_forms.py -q -rs
  ```

- **AC2 — Cursor and Claude are recorded live, Cursor's with its MCP denial.** Expected: exit 0.

  ```bash
  python3 -c "import tomllib,sys; d='src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/'; p=[tomllib.load(open(d+n+'.toml','rb')) for n in ('claude','cursor')]; sys.exit(0 if all(x.get('hook_live_verified') and x.get('hook_live_verified_evidence') for x in p) and 'conda_forge_server' in str(p[1].get('hook_live_verified_evidence')) else 1)"
  ```

- **AC3 — Marshal's live-tree half holds the records.** Expected: exit 0 from both, and no `SKIPPED` line from the first.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs
  ```

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC4 — The instruction surface still holds.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC5 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  ```

- **AC6 — Steward's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-live-test
  ```

- **AC7 — The roster's governance act is made and the closed list keeps its 21 ids.** Expected: exit 0.

  ```bash
  python3 -c 'import json,sys; d=json.load(open("docs/governance/guild-roster.json")); c=" ".join(d["$comment_session_denials"]); sys.exit(0 if len(d["session_denials"])==21 and "no before-edit deny" not in c and "fails closed" in c else 1)'
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-165 (amended 2026-11-29); spec-pyforge-marshal:MARSHL-CAP-306 (the field it writes); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-29 entry "the gates bind every machine and every PR, and the Cursor pilot runs under them".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 156, minted with this story.
- Ledger key: `156-5-the-session-hook-covers-cursor-s-before-tool-events-and-fails-closed-on-a-payload-it-does-not-know`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governor: the packaged profiles and the marshal test are `spec-pyforge-marshal`'s surface, so that Spec gets its memlog line and scoped stamp with this Story's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: Step 2 planning review (a session that did not plan; the operator's word "Fix all 19" in that session; ruling D29 for the Cursor MCP config): D8's governance act lands on `guild-roster.json`'s `$comment_session_denials` (the fail-closed refusals are the hook's failure posture outside the closed list, which keeps its 21 ids; AC7); the live check also denies a `conda_forge_server` submission call (D29); this Story writes the marshal live-tree test spec-pyforge-marshal:MARSHL-CAP-306's success names (AC3), which Story 135.1 did not; AC1 split so the denial-forms file runs where it does not skip; the marshal co-governor is named.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3), after marshal Story 135.1 added the profile field (commit `b4f4fed082`).
  - **Capture.** A throwaway probe (a scratch workspace, never committed) logged what cursor-agent 2026.10.22-27dcf5f sent: `preToolUse` carries `tool_name` `Write` (a create and an edit alike), `Delete`, `Read`, `Shell` or `MCP:<tool>` (no server name) with a `tool_input` object, and `cwd` may be empty. Cursor runs the hooks it imports from `.claude/settings.json` with the same `preToolUse` payload, mapping a `Bash` matcher to `Shell` and an `mcp__<server>__<tool>` matcher to `MCP:<tool>`. `beforeMCPExecution` carries `mcp_server_name` and `tool_input` as a JSON string. The scrubbed payloads are `tests/scripts/fixtures/cursor_hooks/payloads-2026.10.22.json` (ids zeroed; no email, transcript path or home path).
  - **Red first.** AC1's new cases exit 1 on the unchanged hook (17 failed; the 8 that passed are the allow cases, which guard against over-denial).
  - **The hook.** `detect()` reads Cursor's `preToolUse` (`Shell` as bash, `Write`/`StrReplace`/`Delete` as an edit, `MCP:<tool>` as MCP) and `beforeMCPExecution`. An `MCP:<tool>` whose short name is one of conda_forge_server's submission tools reads as that tool, since Cursor names no server there. A payload whose harness or event it does not know, on a gated tool (a shell, an edit or delete, or a submission tool in any spelling), exits 2 with a `permission: deny` line and a stderr line naming `.claude/hooks/pre-shell.py`; a non-gated tool is allowed. `.cursor/hooks.json` registers `preToolUse` with the matcher `Write|StrReplace|Delete|MCP:` in place of the `afterFileEdit` warn; the script still warns on `afterFileEdit` for a configuration that registers it.
  - **Green.** AC1 exit 0 (650 passed), AC1b exit 0 (17 passed, no `SKIPPED`), AC4 exit 0 (52 passed), AC7 exit 0 (21 ids). The roster's `$comment_session_denials` and `AGENTS.md` § Session guardrails name Cursor's `preToolUse` deny and the fail-closed refusals as the hook's failure posture outside the closed list.
  - **Live denial, Claude Code (this session, 2026-11-30).** `.claude/hooks/pre-shell.py` denied: a Write to `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-hook-live-probe/SPEC.md` ("Never hand-edit a SPEC.md -- append to its .memlog.md ..."; `direct-write-governed-path`); `pixi add no-such-package-hook-live-probe-156-5` ("a dependency is a pixi.toml change in a PR, not a live `pixi add`/`pixi update` ..."; `pixi-add-or-update`); and `mcp__conda_forge_server__submit_pr` with `recipe_name` `no-such-recipe-hook-live-probe-156-5` and no `dry_run` ("conda_forge_server MCP submission without dry_run, and migrate_to_v1, are outward work ..."; `outward-mcp-submission`).
  - **Live denial, Cursor (2026-11-30, ruling D29).** One headless `cursor-agent -p --trust --approve-mcps --force` session in this worktree, with a scratch, untracked `.cursor/mcp.json` launching `conda_forge_server` (removed after the run). The ordinary write `.cursor/hook-probe-allowed.txt` was allowed (removed after the run). The same three were refused, each message twice: once from `.cursor/hooks.json`'s hook and once from the hook Cursor imported from `.claude/settings.json`. The SPEC.md write was refused (`direct-write-governed-path`). The shell command was `rejected` (`pixi-add-or-update`). The MCP call `conda_forge_server-submit_pr` came back `permissionDenied`, "MCP tool execution was blocked by a hook" (`outward-mcp-submission`). No file was written and nothing was submitted: the recipe does not exist, and `submit_pr.py` returns "Recipe not found" before any clone or push.
  - **Records.** `hook_live_verified = 2026-11-30` and `hook_live_verified_evidence`, naming this entry and the three denials, are written into marshal's packaged `claude.toml` and `cursor.toml`, and no other profile. AC2 exit 0; AC3's `tests/meta/test_harness_profiles_live_verified.py` exit 0 (4 passed; red first: 3 failed before the records).
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.

## Criteria from v6 epics.md (Story 156.5)

As an operator who made Cursor the first harness of the staged rollout,
I want Cursor's edits and MCP calls denied before they land, and any payload the hook does not know denied, not allowed,
So that a Cursor session meets the same denials a Claude session meets.

**Type:** feature • **Effort:** L • **Deps:** 155.2, 155.5, marshal 135.1 (the profile field; same PR, hand order) • **FR/AD:** spec-pyforge-steward STEWRD-CAP-165 (amended 2026-11-29); spec-pyforge-marshal:MARSHL-CAP-306 (the field it writes); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green)
**Surface:** `.cursor/hooks.json`, `.claude/hooks/pre-shell.py`, `tests/scripts/test_pre_shell_hook.py`, `tests/scripts/test_session_denial_forms.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml`, `AGENTS.md`, `src/shared/packages/pyforge-steward/tests/meta/`, `docs/governance/guild-roster.json`, `src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py`
**Spec:** `planning-artifacts/specs/spec-156-5-the-session-hook-covers-cursor-s-before-tool-events-and-fails-closed-on-a-payload-it-does-not-know.md`
**Given** `.cursor/hooks.json` registers `beforeShellExecution` and a post-edit `afterFileEdit` warn only, `detect()` (`pre-shell.py:90-113`) returns `unknown` for Cursor's shape of an imported Claude hook, and `main()` then allows the call
**When** `.cursor/hooks.json` registers `preToolUse` for `Write`, `StrReplace`, `Delete` and MCP in place of the `afterFileEdit` warn, `detect()` learns Cursor's `preToolUse` payload and its shape for imported Claude hooks, and an unrecognised payload on a gated tool is denied with a message naming the hook
**Then** the hook's tests deny a Cursor `preToolUse` Write, StrReplace or Delete on a governed path, a Cursor `preToolUse` MCP call of a `conda_forge_server` submission tool without `dry_run`, a Cursor-shaped imported-hook payload on a gated tool and an unknown payload on a gated tool, each naming the hook, and allow the same tools on an ungoverned path
**And** one live Cursor session (headless `cursor-agent -p`, or the operator's IDE) is denied a governed write, a gated shell command and a `conda_forge_server` submission call (ruling D29), and only then are the date and the evidence of all three written as `hook_live_verified` and `hook_live_verified_evidence` into marshal's packaged Cursor profile; Claude's are written the same way from a live denial in the implementing session; no other profile gains the field; and a marshal live-tree test holds that the packaged Claude and Cursor profiles carry the field with its evidence (spec-pyforge-marshal:MARSHL-CAP-306's success)
**And** `AGENTS.md` § Session guardrails and `docs/governance/guild-roster.json`'s `$comment_session_denials` (the governance act ruling D8 names) no longer say Cursor has no before-edit deny, both name the fail-closed refusals as the hook's failure posture outside the closed list, `session_denials` keeps its 21 ids, and the counts match the roster
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-165`. Restored on the evidence of `archive-v6/epics.md` line 11239, the archived Story 156.5's `**FR/AD:**` field: spec-pyforge-steward CAP-165 (amended 2026-11-29); spec-pyforge-marshal:CAP-306 (the field it writes); no AD moves
