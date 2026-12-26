---
title: "168.4: the session hook reads every MCP call and denies what binds at that moment, as a patch the operator lands"
type: feature
ticket: 4
created: '2026-12-19'
status: done
story: 168-4-the-session-hook-reads-every-mcp-call-and-denies-what-binds
spec: spec-pyforge-steward
difficulty: 'hard'
flag-exempt: detector-or-gate   # a session guardrail; a gated guardrail allows silently (roster list)
surface: ["tests/scripts/fixtures/**", "docs/how-to/configure-your-coding-agent.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md
  - .agents/hooks/pre-shell.py
  - .claude/settings.json
  - .cursor/hooks.json
  - .agents/hooks.json
  - docs/governance/guild-roster.json
  - tests/scripts/test_pre_shell_hook.py
  - .agents/memory/project/2026-12-16-open-operator-ask-decide-later-the-session-hook-d.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-what-moves-bmad-and-what-reads-the-store-read-v7/tickets/story-the-tiers-and-the-session-hook-name-the-v7-store-plan.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** `.claude/settings.json` routes three matchers to `.claude/hooks/pre-shell.py`: `Bash`, `Edit|Write|NotebookEdit`, and the three conda-forge submission tools. Every other `mcp__*` tool passes the guard by. No denial row refuses a session's edit to the guard, to the roster's `session_denials` rows or to a settings or hook-registration file; that rule lives only in a project record of 2026-12-16. A merge chained to the landing finalize by `;` once let finalize mark a story done after the merge failed. Ruling (er) has no hook denial, while a server whose tools call another vendor's model is configured at user level on the lead's machine and checked in under `.claude/tools/`. Nothing sees a session that another session started starting a session of its own.

**Approach:** Operator rulings 2026-12-19 (ek), principles P2 and P5, and (er). Step one: capture, on Claude Code, the hook input of an `Agent` tool call, of `mcp__ccd_session__start_session`, of a tool call made inside a subagent and of one made inside a session another session started; save each as a fixture under `tests/scripts/fixtures/`, and record which field or environment value, if any, tells a child session from its parent. Then one patch, built and verified on a scratch clone the way steward Story 165.8 delivered its hook patch, adds: a `mcp__.*` matcher to the Claude Code registration (and the MCP entries of the Cursor and Antigravity registrations where their payloads name MCP tools), with the guard allowing an MCP tool no row governs; a row denying the known outside-model tools (an MCP server's tools that send a prompt to another vendor's model, listed in the row, and a shell launch of another harness's command-line agent outside marshal's sanctioned dispatch), its sanctioned form the operator's explicit ask, run by the operator; a row denying an edit or a shell write to the guard script, to the roster's `session_denials` rows, and to `.claude/settings.json`, `.claude/settings.local.json`, `.cursor/hooks.json` and `.agents/hooks.json`, its sanctioned form a patch the operator applies; a row denying `gh pr merge` followed by the landing finalize after `;`, its sanctioned form `&&`; and, only where step one found a signal, a row denying a session start or an `Agent` call from a child session. The branch carries the fixtures, the Story's record and the patch's test evidence; the patch itself goes to the lead for the operator, as 165.8's did.

Ledger key: `168-4-the-session-hook-reads-every-mcp-call-and-denies-what-binds`. Type / Effort / Deps: feature / hard / none. Lane group: mechanize.

### Living CAP citations

- STEWRD-CAP-205 (this Story builds it).
- STEWRD-CAP-165 (the submission-tool matcher this Story widens).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Verify the patch on a scratch clone: the new tests red on the unpatched hook, the whole hook suite green with the patch.
- Give every new row a sanctioned form and a test that the form is allowed.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`.
- Never edit `.claude/hooks/pre-shell.py`, `docs/governance/guild-roster.json`, `tests/scripts/test_pre_shell_hook.py`, a settings file or a hook-registration file in the branch: the new tests fail on the unpatched hook, so they travel in the patch; never apply the patch to the shared checkout.
- Never add a grandchild-session row the captured payloads cannot support.

## Acceptance Criteria

1. Fixtures under `tests/scripts/fixtures/` hold the four captured payloads; the Result names the field that tells a child session from its parent, or states, citing the fixtures, that none does.
2. For each new row, a test in `tests/scripts/test_pre_shell_hook.py` fails on the unpatched hook and passes with the patch; the Result names each red and green log.
3. Each row's sanctioned form has a test the patch allows, and a read-only MCP tool no row governs is allowed with the patch.
4. `git apply --check` of the patch on the branch head exits 0; on a scratch clone with the patch applied, `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q` and `test_instruction_surface_parity.py` exit 0.
5. `git diff origin/main...HEAD --stat -- .claude/hooks .claude/settings.json .claude/settings.local.json docs/governance/guild-roster.json .cursor/hooks.json .agents/hooks.json tests/scripts/test_pre_shell_hook.py` prints nothing.
6. STEWRD-CAP-205's row in `pyforge-steward/oracle-map.md` names the modules and tests that realize it, replacing the `none` row minted with this Story, or keeps `none` with its reason in Notes; `test_oracle_map.py` passes.
7. STEWRD-CAP-205's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the id-map script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for STEWRD-CAP-205.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q` -- expected: exit 0

**Manual checks:**
- The two commands above, run on the scratch clone with the patch applied, exit 0; their logs are named in the Result.
- `spec-surface-check` and `docs-currency-check` exit 0 on the branch.

## Result

Built on `sr-168-4-hook` from `bfb67dbc97`. The hook, the roster's denial rows, the settings and the hook's tests are
edited by no session, so their change is a patch for the operator: `operator-168-4-v3.patch` in the lane's scratch
folder, sha256 `3bb79635a289d0cf93660cff202bd42e07f6dd07fb696431db336864e8cf0cd2`. It was built on a scratch clone and
proved on another, as below. It supersedes round 1's patch, which the review sent back, and round 2's, which the
re-review passed with six low notes; round 3 takes four of them. The branch carries the fixture, the oracle-map row and
this record. Logs named below are in the lane's scratch folder, under `logs/`, and the commands are in its
`commands.txt`.

**Landing order (re-review L-D).**
1. Merge this branch first. The patch's tests read its fixture; without it, the patched hook suite ends 6 failed.
   The branch also carries the oracle-map row.
2. Apply Story 168.1's `operator-patch-session-hook-mcp-call.patch` and this patch, in either order.
3. Run the one reconcile below, after both.

**The operator's rulings on the review (2026-12-19, recorded on `docs/dreams/pyforge-steward.md`).**
- **(ev) 'Session starts only (Recommended)':** "the spawn guard denies the session starters from a subagent or from a
  session another session started: `start_session`, `hand_off_to_session`, `move_to_cloud`, and creating or running a
  scheduled task. It allows nested Agent calls, because a subagent's subagents report to it and cannot ask the
  operator anything."
- **(ew) 'Accept, I edit by hand (Recommended)':** "the session-guard-write row denies edits to the guard, the roster's
  denial rows and the settings files, `.claude/settings.local.json` included, in every session. The hook cannot tell the
  operator from an agent, so the operator edits those files by hand."
- **(ex) 'Deny models; prose for connectors (Recommended)':** "the outside-model row denies outside-model launches with no
  ask path, and allows the read-only subcommands (status, auth status, mcp list, models, `--version`, `--help`,
  redirections included). Publishing connectors stay under the checked-in rule and their own permission prompts."
- **(ey) 'Guard session-start.sh only (Recommended)':** "`.claude/hooks/session-start.sh` joins the guarded files. The
  hook's test file stays editable, so agent Stories can add hook tests while the hook itself is landed by the operator."

**Step one: what tells a child session from its parent (Criterion 1).** The fixture is
`tests/scripts/fixtures/claude_hooks/session-lineage-2.1.347.json`. It holds four payloads (an `Agent` call and a
`start_session` call by the lead, a tool call inside a subagent, a tool call inside a session another session started)
and three transcript heads.
- **Not a stdin capture.** A capture of the hook's stdin needs a capture hook in a settings file, which is the
  operator's to add, and this lane starts no session or subagent.
- **How it was built.** Each envelope is the PreToolUse input the Claude Code hooks reference documents, read
  2026-12-19, with `scratchpad_dir` on each and `mcp_server` (`name`, `source`) on the MCP call (review L3). Each
  `tool_input` has the keys the lead's transcript recorded for that tool under Claude Code 2.1.347.

What each harness sends:
- **Claude Code, a subagent:** `agent_id`. The reference states that a hook fired inside a subagent carries `agent_id`
  and `agent_type`, and that the main conversation carries neither. `agent_type` alone also marks a `--agent` session.
- **Claude Code, a session another session started:** no input field. The fixture's launched-session envelope has the
  lead's keys exactly.
  - The payload's `transcript_path` leads to the transcript's head. There the desktop app writes a `derived-from`
    record naming the launching session (`claude_code_session`, `via` launch). On the lead's machine on 2026-12-19,
    35 of 187 local-recipes transcripts began with one, and the lead's own began with lineage `unknown`.
  - No document describes the record, and the transcript is written asynchronously. So the hook reads the first lines
    before the first conversation turn, and the row calls the reading advisory (review L4): a missing or unreadable
    head reads as no launching session.
  - `CLAUDE_CODE_CHILD_SESSION` is set in every hook's environment, so it tells nothing.
  - `CLAUDE_CODE_LAUNCHED_BY_SESSION_IDS` is on the session process and stripped from the Bash tool's shells. Its
    value in a hook's environment is unverified, so the patch does not read it.
- **Cursor:** none. Its `preToolUse` payloads (`cursor_hooks/payloads-2026.10.22.json`) carry no parent. Its unregistered
  `subagentStart` event names the spawner, but not whether the spawner is itself a subagent.
- **Antigravity:** unverified. Its payloads have `rootConversationId` beside `conversationId`
  (`antigravity_hooks/payloads-1.5.22.json`), but the scrub zeroed both.

So `child-session-spawn` reads Claude Code only. On Cursor and Antigravity the rule stays instruction-only, carried by
Story 168.3's brief template there. The gap is recorded in the row's trigger and the fixture's `child_signal`.

**The patch.** It changes five files:
- `.claude/settings.json`: the MCP matcher becomes `mcp__.*`. No `Agent` matcher is added: since ruling (ev), no row
  reads that tool. Cursor's `MCP:` and Antigravity's `call_mcp_tool` registrations already route every MCP call.
- `docs/governance/guild-roster.json`: four rows, and the comment's registration line.
- `.claude/hooks/pre-shell.py`: the four matchers, and `applies_to` read as one kind or a list.
- `tests/scripts/test_pre_shell_hook.py`:
  - the new tests and the new rules' in-process parity cases;
  - the 158.1 settings test, read against the wider matcher;
  - one non-chain example path, which is now `coverage-thresholds.toml` because the roster is guarded.
- `docs/reference/agents-md-on-trigger.md`: the registration and the four rows.

The rows:
- **`outside-model-session` (rulings (er), (ex)).**
  - Denies an MCP tool of `gemini`. It matches the server as a whole word of its name: `gemini-cli`, `gemini_server`,
    a plugin prefix written with `_` or `:`, or Claude Code's `mcp_server.name` (review L5, re-review L-F).
  - Denies a shell launch of `agy`, `claude`, `codex`, `copilot`, `cursor-agent`, `devin` or `gemini`, also behind
    runners, `headroom wrap`, `bash -c` or `$(...)`.
  - There is no ask path. Read-only forms are allowed once redirections are dropped (review M2):
    - the `*` flags `--version`, `-v`, `-V`, `--help`, `-h`;
    - each command's listed probes: `mcp list` for every command (re-review L-C); `claude auth status` and
      `plugin list`; `codex login status`; `cursor-agent status`, `models` and `--list-models`;
    - subcommand words ending in `--help`.
  - `claude -p x 2>&1` stays denied. A test holds marshal's own `authcheck_args` and model-list probes inside the list.
- **`session-guard-write` (rulings (ew), (ey)).**
  - In every session, denies an edit or a shell write of the guard, of `session-start.sh`, of the four registration
    files, the per-machine local settings among them, or of the roster's `session_denials` rows.
  - It guards the repository the hook is installed in and its worktrees, whatever the call's cwd. A relative write is
    read against a `cd X &&`, `cd X;`, `pushd X` or `popd` earlier on the line (review M1, tested both ways).
  - Two exceptions (re-review L-B): a `cd` into a folder that does not exist, or inside a subshell's parentheses,
    does not move the write, since the shell stays where it was.
  - A variable the line assigns a literal value (`S=<clone>; cd $S`, `export S=...`) is expanded in a `cd` target and
    in a write word (re-review L-A). For any other variable target, the reason says to write by absolute path or with
    `git -C <clone>`.
  - A scratch `git clone` is another repository, whether it is reached from it or from elsewhere.
  - An edit that leaves the rows as they are is allowed, and the hook's test file stays editable.
- **`gh-pr-merge-finalize-unchained`:** denies the finalize after a merge with any operator but `&&` between them. A new
  line right after an operator continues the line (review L1).
- **`child-session-spawn` (ruling (ev)):** denies `start_session`, `hand_off_to_session`, `move_to_cloud` and the
  scheduled-task create and run from a subagent or a launched session. A nested `Agent` call is allowed (review M3).

**Red, then green (Criteria 2 and 3).** On the verification clone, with only the patch's test file applied and the hook,
roster and settings unpatched, the run was `pixi run --frozen -e pyforge-ci python -m pytest
tests/scripts/test_pre_shell_hook.py -q -k '168_4 or 158_1_claude_settings or in_process_runs_match'`. It ended
65 failed, 48 passed, exit 1 (`v3-168-4-red-on-unpatched-hook.log`).
- Every new denial test is red, as are the two settings tests, the read-only-probe derivation test and the parity
  test.
- The 48 that pass are the sanctioned, allowed and read-only forms, which the unpatched hook allows too.
- Round 3's own tests are red on round 2's hook (v2's hook, roster and settings with v3's test file): 7 failed,
  104 passed, exit 1. Each is red there: L-B, L-A, the four new `mcp list` forms (L-C) and the colon server name
  (L-F) (`v3-new-tests-red-on-v2-hook.log`).

With the whole patch, the hook suite ended 880 passed, exit 0 (`v3-168-4-hook-suite-green-with-patch.log`).

**Criterion 4.**
- `git apply --check` on the branch head `6dff271821` exited 0.
- On the patched verification clone:
  - `test_instruction_surface_parity.py`: 211 passed, exit 0;
  - `test_session_denial_forms.py` and `test_governance_currency_check.py`: 36 passed, exit 0;
  - `governance_currency_check.py`: exit 0;
  - steward's `test_estate.py -k hook` and doctor's `test_sources_writer_lock.py`: exit 0.
- Cost was unchanged within noise in round 2 (`v2-hook-timing.log`); round 3 adds no matcher.

**After landing, the operator's reconcile (review M4).** Landing the patch drifts `.claude/settings.json` and
`docs/reference/agents-md-on-trigger.md`, which spec-pyforge-scribe's baseline hashes. `spec-surface-check` then exits
2. Rehearsed on the verification clone:
1. `git add` the five files.
2. Run `pixi run --frozen -e pyforge-guild python scripts/spec_surface_check.py --write-baseline --spec
   scribe/pyforge-scribe --accept .claude/settings.json --accept docs/reference/agents-md-on-trigger.md --reason
   "<why>"`, scoped and never bare. The stamp appends the `Surface reconcile` event naming both paths to the scribe
   initiative's `.memlog.md`.
3. `git add` that memlog and `scripts/.spec-surface-baseline.json`.

Afterwards `spec-surface-check` and `memlog-fidelity-check` exit 0. This was rehearsed again for round 3: exit 2 before
the reconcile, then 0 after. The exact `--reason` text is in `commands.txt`, step 6.

Story 168.1's operator patch composes with this one in either order:
- `git apply --check` exits 0 both ways, and the two result trees are byte-identical.
- With both applied, the hook suite is 905 passed, exit 0, in each order.
- The drift is the same two paths, so the reconcile runs once, after both.

**Criterion 5.** `git diff origin/main...HEAD --stat` over the seven guarded paths prints nothing, exit 0
(`ac5-guarded-paths-diff.log`).

**Criterion 6.** STEWRD-CAP-205's oracle-map row names `tests/scripts/test_pre_shell_hook.py` and the fixture, with
proof `script` and no steward module. `test_oracle_map.py` passed: 15 passed, exit 0.

**Criterion 7** is the lead's. The id-map and ledger rows were appended on the integration branch before this lane was
cut (`ab68b694f7`, `edab071d6b`).

**The branch's own gates (rounds 2 and 3, re-run on the round-3 head).** Every one exited 0:
- the Story's two verification commands on the branch: the hook suite, 769 passed, and the parity test, 211 passed;
- `pyforge-steward-test`: 2974 passed and 33 passed;
- `pyforge-steward-live-test`: 2432 passed and 75 passed;
- `lint-types`, `spec-surface-check`, `docs-currency-check`, `memlog-fidelity-check` and `capability-ledger-check`;
- ticket-trace and spec-lint with `--fail-unevaluable`;
- scribe's `test_spec_not_behind_memlog.py`.

**Recorded limits (review L2 and L6, re-review L-E).**
- **L2, heuristic misses.** These are false allows: `eval "claude -p x"`; `tmux`, `screen`, `ssh host` or `script -qc`
  around a launch; `python3 -c` with `subprocess` or `open(..., 'w')`; a script that launches a harness or writes a
  guarded file; `gh copilot`; and `git apply`, `git am` or `patch` of a patch file inside a worktree.
- **L2, one over-deny.** `git restore --staged` of a guarded path is denied, though it writes only the index.
- **L2, unread forms.** `if <merge>; then <finalize>; fi` and `set -e; <merge>; <finalize>` are still read as
  unchained.
- **L-E, more shell-form escapes.**
  - These are false allows: a symlink made on the line and then written through (`ln -s <guard> /tmp/l && echo x >
    /tmp/l`); a whole-folder copy over the guard (`cp -a <clone>/.claude .`, `rsync -a <clone>/.claude/ .claude/`);
    and `git --work-tree=<checkout> checkout -- <guard>` from a scratch cwd.
  - A `cd` inside a subshell is ignored, so a relative write after it inside the same parentheses is judged against
    the outer directory. This is an over-deny.
  - `perl -Mstrict ... <guard>` is denied: the `i` in `-Mstrict` reads as in-place.
- **L6.** Claude Code's documented `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` setting would bound subagent nesting.
  Ruling (ev) allows nested `Agent` calls, so the patch does not set it.

**Not verified here:**
- the patch in a live harness session (the operator should capture one real stdin set after landing);
- whether a hook's environment keeps `CLAUDE_CODE_LAUNCHED_BY_SESSION_IDS`;
- a child-session signal on Cursor or Antigravity.
