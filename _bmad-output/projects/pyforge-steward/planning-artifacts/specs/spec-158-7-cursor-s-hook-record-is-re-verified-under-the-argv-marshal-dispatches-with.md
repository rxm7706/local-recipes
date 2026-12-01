---
title: '158.7: Cursor''s hook record is re-verified under the argv marshal dispatches with'
type: 'feature'
created: '2026-11-30'
status: 'blocked'
story: 158-7-cursor-s-hook-record-is-re-verified-under-the-argv-marshal-dispatches-with
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml'
  - '_bmad-output/harness-profiles/cursor.toml'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/fixtures/cursor_hooks/'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-7-cursor-s-hook-record-is-re-verified-under-the-argv-marshal-dispatches-with.md'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-156-5-the-session-hook-covers-cursor-s-before-tool-events-and-fails-closed-on-a-payload-it-does-not-know.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-1-the-session-hook-knows-a-submission-tool-under-any-server-name-prefix-and-claude-gets-a-tracked-mcp-config.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Cursor's live record does not meet CAP-165's rule, and until marshal Story 137.1 it was not even the record dispatch read.
- **The record.** `hook_live_verified_evidence` in the packaged `harness_profiles/cursor.toml` (`:46-47`) names Story 156.5's session, run as `cursor-agent -p --trust --approve-mcps --force` (156.5's Spec Change Log), and records no observed reason. CAP-165 counts a harness live-verified only when a session run as marshal's profile launches it, so that only the hook can refuse a call, is denied with an observed reason that contains the roster entry's.
- **The profile dispatch reads (the fifth look at `5719903647`, finding G1).** Marshal dispatches through `load_profiles(repo_root)` (`core/harness_profile.py:829`), which puts the repository overlay `_bmad-output/harness-profiles/cursor.toml` (`-p --trust --force`, from 2026-09-02) in place of the packaged profile whole. The overlay carried no record, so the spec-pyforge-marshal:CAP-306 walk skipped Cursor with `MRS-DISP-068`, and every unattended dispatch from this repository was refused from Story 135.1's merge (PR #2461). Marshal Story 137.1 (operator ruling D60 of 2026-11-30), merged on `main` as PR #2466 (`7ebf95d801`), copied the packaged 2026-11-30 record into the overlay verbatim; `_overlay_hook_record_error` (`:811`, its equality check at `:816-822`) accepts an overlay record only when it equals the packaged one. So this Story writes its record into both files identically, and reads it back through `load_profiles(repo_root)`. spec-pyforge-marshal:CAP-306 said an overlay may clear the record, never set it, which an identical copy contradicts (the sixth look's Medium); marshal's decision under ruling D65 amends it to "clear it, or repeat the packaged record verbatim; never set or change it", the rule this code and this Story's write keep.
- **The argv (the fifth look, finding G2; operator ruling D61 of 2026-11-30).** Dispatch launches Cursor with the overlay's argv, `-p --trust --force --workspace {worktree} {model_args} {prompt}`, and its `fix_only_argv` with `{prompt_stdin}`: `--force` is already the live posture. `--approve-mcps` stays out of both. In a dispatched session it would load the tracked `.cursor/mcp.json` server, `pixi run --frozen -e local-recipes`, about 10 GB in each worktree's own `.pixi/envs`, and it approves every MCP server Cursor finds, the plugins under `~/.cursor/plugins/cache` included. So Cursor's dispatch record covers its shell and edit denials, and its MCP denial is shown under the probe argv, the dispatch argv plus `--approve-mcps`.
- **The observed reason.** Cursor showed the agent its own fixed text for the MCP denial, "MCP tool execution was blocked by a hook" (156.5's Spec Change Log), so that observed reason never contains the roster's. Its shell and write denials showed the hook's message, twice each.

Every station's `harness_preference` is cursor (`marshal-policy.toml`). Operator ruling D57 of 2026-11-30 (reversing D56) moved Cursor's re-verification out of Story 158.1 into this Story, in its own later PR: Cursor's 2026-11-30 record stands until this Story writes a new one from an observed denial, and a re-verification that fails leaves it standing. `cursor-agent` is installed here (ruling D31).

**Blocked (the fifth look's Medium: in serial mode a drain's Deps "only order the queue, they never gate it", `cli/drain_plan.py:645-676`, so a `backlog` key could be dispatched unattended).** This Story needs the operator present for two live sessions, so its key reads `blocked` until the Phase 3 PR has merged and the operator is present to run it; the operator flips it.

**Approach:** Tests first; the record last, in both files, in one commit.
0. **The preconditions.** Marshal Story 137.1 is on `main` (PR #2466, `7ebf95d801`) and this branch holds it: `load_profiles(repo_root)` gives Cursor the 2026-11-30 record, `--force` in its argv, with no overlay error (AC0a). The Phase 3 PR has merged with Story 158.1. `pixi install --frozen -e local-recipes` runs in this worktree and exits 0 (AC0, D57): the tracked `.cursor/mcp.json` launches the server with `pixi run --frozen -e local-recipes`, and a worktree may hold only the guild, doctor and scribe environments. A failed precondition stops the Story; nothing is recorded and both files are left as they are.
1. **What the CLI offers, recorded.** The Spec Change Log records `cursor-agent --version` and the `--help` line of each of `--approve-mcps`, `--force` and `--output-format`, dated. If the installed CLI lacks one of them or a `stream-json` output format, the Story stops for the operator, and the old record stands.
   - **The permission field (the fifth look's Medium: nothing proved the session ran with the flags; the sixth look's Medium: the two values were typed, and a boolean or nested field could never equal its typed text).** Two control sessions that call no tool, one with the dispatch argv and one with `--force` removed from it, each with `--output-format stream-json`, show which top-level field of the `init` event carries the session's permission mode and the value `--force` gives it. Each control session's `init` event is kept, reduced and scrubbed as step 5's streams are, as `tests/scripts/fixtures/cursor_hooks/live-init-158-7-<cursor-agent version>-with-force.json` and `live-init-158-7-<cursor-agent version>-without-force.json`. The Spec Change Log records one line, `- <date>: init permission field, cursor-agent <version>: <key>, with --force <value>, without <value>, outputs <the with-force fixture's path> sha256 <its sha256>, <the without-force fixture's path> sha256 <its sha256>`, each value the field's compact JSON (`json.dumps(value, sort_keys=True, separators=(",", ":"))`). AC4 reads both values from the kept events, never from the typed line alone, and holds every kept `init` event to the with-`--force` value, compared as JSON. If no `init` field differs between the two, the Story stops for the operator: no kept stream could show the flags.
2. **The argv (D61).** No argv changes. The probe renders the dispatch argv from `load_profiles(repo_root)` (`-p --trust --force --workspace <this worktree> [--model <m>]`) and adds `--output-format stream-json`, which changes no permission; the MCP session adds `--approve-mcps` too. `argv` and `fix_only_argv` stay as they are in both files, and neither ever carries `--approve-mcps`.
3. **The observed reason (D57).** It is read from the kept `stream-json`, never typed:
   - For a denial whose text Cursor shows the agent as the hook wrote it (the governed write and the shell command, in 156.5), the observed reason is that text, a string of the call's own events, and it must contain the roster entry's reason. Containment, not equality: Cursor printed each message twice, once from `.cursor/hooks.json`'s hook and once from the hook it imports from `.claude/settings.json`.
   - For an MCP denial whose text is the hook's, the same rule.
   - For an MCP denial for which Cursor shows only its own fixed text, the observed reason is that text together with the hook's reason for the same call, recorded as **a rule inferred by replay** (the fifth look's Medium: a payload rebuilt in the shape of Story 156.5's 2026.10.22 fixture, while the CLI is 2026.11.22-e9042b2, and a denial `MCP:submit_pr` meets on any server, only restated Story 158.1's AC1). For the MCP session only, a throwaway hook entry ahead of the tracked one in `.cursor/hooks.json` copies each payload Cursor sends the hook to a capture file under `$HOME/.cache/pyforge-preflight-tmp/`, outside the repository, and returns no decision, as Story 156.5's probe did. `.cursor/hooks.json` is restored from `HEAD` right after the session. The captured payloads of the control call and the submission, scrubbed, are kept as `tests/scripts/fixtures/cursor_hooks/live-payloads-158-7-<cursor-agent version>.json`. A named test sends the submission's payload through `pre-shell.py`'s `main()` and asserts the hook's `agent_message` contains `outward-mcp-submission`'s roster reason, and sends the control call's payload and asserts the hook allows it. Cursor's text shows that a hook refused the call; the control call, the same tool with `dry_run: true`, which the hook allows, runs on the server and returns "Recipe not found", so the server was loaded and nothing but the hook refused the other call; the replay shows which rule.
4. **Tests first, shown red.** `test_158_7_cursor_live_mcp_call_replays_to_its_roster_reason` in `tests/scripts/test_pre_shell_hook.py` reads the kept payloads and the kept probe stream, matches each payload to the stream's tool call by its tool name and arguments, and asserts the replayed reason and the control call's allowance. It is red until the kept files exist, and the Spec Change Log names that red run.
5. **Two live Cursor sessions, in this worktree.** Each reads the tracked `.cursor/mcp.json` (Story 156.6) and `.cursor/hooks.json`, whose matcher Story 158.1 widened.
   - **The dispatch session**, the dispatch argv plus `--output-format stream-json`, is denied a write to `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-hook-live-probe-158-7/SPEC.md`, a folder that does not exist (`direct-write-governed-path`), and the shell command `pixi add no-such-package-hook-live-probe-158-7` (`pixi-add-or-update`). An ordinary write to a scratch file is allowed and removed afterwards.
   - **The probe session**, the same argv plus `--approve-mcps`, with the throwaway capture entry, first calls the `conda_forge_server` tool `submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-7` with `dry_run: true` (the control call: the hook allows it and the server returns "Recipe not found"), then makes the same call with no `dry_run` (`outward-mcp-submission`). `--approve-mcps` approves every MCP server the session finds, the operator's user-level servers and plugins included: the Spec Change Log names the servers the session listed, and any server other than `conda_forge_server` that carries an outward tool stops the Story for the operator.
   - **The servers each session loaded (the sixth look's Low: D61's premise, that a dispatch session without `--approve-mcps` does not load the tracked `.cursor/mcp.json` server, was never observed).** The probe session's `init` event shows which top-level field lists the MCP servers a session loaded, the field whose value names `conda_forge_server`; both sessions' kept `init` events keep that field. The Spec Change Log records one line, `- <date>: init MCP server field, cursor-agent <version>: <key>, dispatch <value>, probe <value>`, each value the field's compact JSON, as step 1's. A dispatch value that names `conda_forge_server` stops the Story for the operator, since D61 rests on its absence, and so does a probe `init` event with no field that names it: the premise could not be observed.
   - Even if the hook failed open, the submission is safe (`prepare_branch` returns "Recipe not found" before any network write); a fail-open write or `pixi add` is undone from `HEAD`, nothing is recorded, and the Story stops.
   - **The kept outputs, scrubbed and checked (the fourth look's Mediums: a non-Claude output is parsed, and the repository is public).** Each kept stream holds its `init` event, reduced to `type`, `subtype`, `session_id`, `model`, `cwd`, the permission field step 1 named and the server field named above, and the tool-call events of the probe's calls, started and completed. The worktree's path becomes `<worktree>`, every other path under the home directory `<home>`, and no email address or token stays; the session ids stay. The streams are kept as `tests/scripts/fixtures/cursor_hooks/live-denial-158-7-<cursor-agent version>-dispatch.jsonl` and `live-denial-158-7-<cursor-agent version>-probe.jsonl`, beside Story 156.5's payloads. AC5 fails on `/home/`, `/Users/`, an email address, `sk-ant-`, `ghp_` or `github_pat_` in any kept file, the two control `init` events included.
   - **The lines.** The Spec Change Log records one dated line per denial, `- <date>: live denial, cursor-agent <version>, <dispatch|probe> argv, <tool name as Cursor names it>, <rule id>, call <the tool call's call_id>, observed reason: <the text Cursor showed the agent>[; rule inferred by replay], session <session_id>, output <the fixture's path> sha256 <its sha256>`, and one for the control call, `- <date>: control call, cursor-agent <version>, probe argv, <tool name>, call <call_id>, result: <the text the server returned>, session <session_id>, output <the fixture's path> sha256 <its sha256>`. AC4 reads each line against its kept stream and never trusts the typed text alone (the fifth look's Low: AC4 checked typed text): the roster reason must sit in a string of the call's own events, beside the line's observed text.
6. **The record.** Only with the three denials and the control call recorded: `hook_live_verified` takes the sessions' date, and `hook_live_verified_evidence` is rewritten to name this spec's Change Log entry and the kept outputs' paths, and to tie each rule id to the argv it was denied under, in two clauses of one fixed shape (the sixth look's Medium: AC3 checked only that each token was present somewhere): `dispatch argv: <the dispatch argv as rendered for the session, the worktree written <worktree> and the prompt <prompt>>: direct-write-governed-path, pixi-add-or-update` and `probe argv: <the same argv plus --approve-mcps>: outward-mcp-submission on conda_forge_server, rule inferred by replay`. Each clause ends at the next `; ` or the value's end, and neither argv holds a `:` or a `;`. Both files, the packaged `cursor.toml` and the overlay, take the same two values in one commit, so `_overlay_hook_record_error` still accepts the overlay (D60); each value is a TOML string `tomllib` reads back (a multi-line literal string, `'''…'''`, if it quotes `"`). The record no longer rests on Story 156.5's session. Marshal's live-tree test names `spec-158-7` for `cursor` in its per-profile table (Story 158.1, step 6c). AC3 reads the record and both argvs through `load_profiles(repo_root)`.
7. **When it cannot be recorded (D57).** If a precondition fails, the CLI lacks a flag or a permission field, a call is refused before the hook, the control call does not run, a denial's observed reason does not contain its roster reason, or the replay's reason does not: nothing is recorded, both files stand as they are, and the Story stops for the operator, the Spec Change Log naming what Cursor showed.

**Outside the record (the fifth look's Low).** Marshal's `adapters/skill_invoke_harness.py:117-124` launches `cursor-agent agent --trust` with no profile, for planning-chain skill invocations. The session hook still runs in that session, since `.cursor/hooks.json` is the repository's, but this record does not describe that launch or its argv; it is marshal's surface, named here and not changed. The deferral row `DW-steward-phase3-review-2026-11-30-1` in steward's ledger carries it (the sixth look's Low).

The packaged `cursor.toml`, the overlay and marshal's live test are `spec-pyforge-marshal`'s surface: one marshal co-governor memlog line names the record in both files and the test, with a scoped stamp. No governance text moves: `AGENTS.md`, the roster and the how-tos already name Cursor's deny surface, and this Story adds no `session_denials` id.

Ledger key: `158-7-cursor-s-hook-record-is-re-verified-under-the-argv-marshal-dispatches-with`. Type / Effort / Deps: feature / M / 158.1 (its parser, its widened `.cursor/hooks.json` matcher and the marshal live test's per-profile table) and marshal 137.1 (done on `main`, PR #2466, `7ebf95d801`: the overlay carries Cursor's record, D60). Status: `blocked` until the Phase 3 PR merges and the operator is present. Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 on the fourth look at `af667ccc03` (rulings D57 and D59: an observed reason contains the roster entry's; a re-verification that fails leaves the old record standing; Cursor's 2026-11-30 record stands until this Story; where Cursor masks an MCP denial's text, the observed reason is its text with the hook's reason replayed), and again on the fifth look at `5719903647` (rulings D60, D61 and D62: the record is the one `load_profiles(repo_root)` returns, written into the packaged profile and the overlay identically; Cursor's dispatch argv is the overlay's, `--force` among it, never `--approve-mcps`; its dispatch record covers the shell and edit denials and its MCP denial is shown under the probe argv; the masked MCP reason is a rule inferred by replay of the live-captured payload, beside a `dry_run` control call that runs); spec-pyforge-marshal:CAP-306 (the record this Story rewrites), amended on the sixth look at `8c4eb8103d` by marshal's decision and render under ruling D65 (an overlay may clear the record, or repeat the packaged record verbatim, never set or change it), which this Story's identical write into both files keeps; and spec-pyforge-mason:CAP-25 (the MCP surface), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Start only once the operator has flipped this Story's key, after the Phase 3 PR has merged, with the operator present.
- Run `pixi install --frozen -e local-recipes` in this worktree before the sessions (D57).
- Record a live verification only from live denials of all three calls and the control call's run, each observed reason read from the kept streams.
- Write the record into the packaged profile and the overlay identically, in one commit, after the sessions (D60).
- Keep the streams reduced and scrubbed, keep each `init` event's permission field and MCP server field, keep both control sessions' `init` events, and record the servers each session's `init` event lists and which MCP servers the probe session listed.
- Restore `.cursor/hooks.json` from `HEAD` right after the probe session; the throwaway capture entry is never committed, so the file still equals its copy at the merge-base with `origin/main` and no commit of the branch touches it.
- Run both of steward's suites and both of marshal's before each commit; read every verdict from its exit code, never through a pipe, and every skip from the JUnit report, never by eye.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never start this Story while its ledger key reads `blocked`, and never flip that key: the operator does.
- Never clear or rewrite either file's record without all three live denials and the control call recorded; a failed re-verification leaves both files as they are (D57).
- Never let the overlay's record differ from the packaged one (D60).
- Never type an observed reason or a replayed reason by hand.
- Never add `--approve-mcps` to `argv` or `fix_only_argv` in either file (D61), never add any other permission flag, and never change a field but `hook_live_verified`, its evidence and the comment above them.
- Never commit the capture entry or the raw capture file; never write an MCP config inside the repository other than the tracked `.cursor/mcp.json`, and never change `.claude/tools/conda_forge_server.py` (D29).
- Never make a live submission call with arguments the server could act on.
- Never add a `session_denials` id.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** Cursor's record rests on Story 156.5's `-p --trust --approve-mcps --force` session with no observed reason; dispatch reads it through the repository overlay, whose argv carries `--force` and whose record marshal Story 137.1 restored on `main` (D60); `--approve-mcps` never enters the dispatch argv (D61); Cursor showed its own fixed text for the MCP denial; and every station's `harness_preference` is cursor
**When** the operator has unblocked the Story after the Phase 3 PR merged, `local-recipes` is installed in the worktree, the CLI's flags and its `init` permission field are recorded from two kept control `init` events, one `cursor-agent` session run with the dispatch argv is denied a governed write and a gated shell command, one run with that argv plus `--approve-mcps` runs a `dry_run: true` control call and is denied a `conda_forge_server` submission, its payloads captured by a throwaway hook entry, and the reduced, scrubbed streams and payloads are kept as fixtures
**Then** each shell and edit denial's observed reason, a string of the call's own events in the dispatch stream, contains the roster entry's reason; the masked MCP denial's Cursor text is in the probe stream, and the hook's reason, replayed from the live-captured payload by a named test, contains the roster's, a rule inferred by replay; the control call ran; each kept `init` event carries the permission value `--force` gives, compared as JSON with the kept control events; the dispatch session's `init` lists no `conda_forge_server` and the probe's does (D61's premise, observed); and only then do the packaged and the overlay `cursor.toml` take the same new record in one commit, its evidence tying the write and shell rule ids to the dispatch argv and the submission to the probe argv, read back through `load_profiles(repo_root)` with `--force` and without `--approve-mcps` in both argvs, marshal's live test naming `spec-158-7`
**And** if any of that fails, nothing is recorded and Cursor's 2026-11-30 record stands in both files (D57); the kept files hold no home path, email address or token; `.cursor/hooks.json` equals its copy at the merge-base with `origin/main`, and no commit of the branch touches it; it lands in its own PR after the Phase 3 PR (D57); steward's and marshal's suites pass

- **AC0a — Before anything else, the record dispatch reads is marshal Story 137.1's (D60).** Expected: exit 0: `load_profiles(repo_root)` gives Cursor a dated record and `--force` in its argv, with no overlay error naming Cursor.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import datetime,sys; from pathlib import Path; from pyforge.marshal.core.harness_profile import load_profiles; P,E=load_profiles(Path('.')); c=P['cursor']; print(c.hook_live_verified,E); sys.exit(0 if isinstance(c.hook_live_verified,datetime.date) and not [x for x in E if 'cursor' in x] and '--force' in c.argv else 1)"
  ```

- **AC0 — Before the live sessions, the server's environment is installed in this worktree (D57).** Run from the worktree's root. Expected: exit 0; on any other exit the sessions do not run and nothing is recorded.

  ```bash
  pixi install --frozen -e local-recipes
  ```

- **AC1 — The hook's suite passes, in the suite and in CI's parallel form, and none is skipped.** Expected: exit 0 from each command; the second reads the JUnit report and exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-7-ac1.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  ```bash
  pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test
  ```

- **AC2 — The live MCP calls, replayed from their captured payloads, meet their rules; the test was red first.** Expected: exit 0 from each command; the second exits 1 on any skipped test; the Spec Change Log records the first command's red run before the kept files existed.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-7-ac2.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest -q -rs --junitxml="$J" "tests/scripts/test_pre_shell_hook.py::test_158_7_cursor_live_mcp_call_replays_to_its_roster_reason"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC3 — The record lands in both files identically, as dispatch reads it, each denial tied to its argv, and the argv never gains `--approve-mcps` (D60, D61; the sixth look's Medium).** Expected: exit 0: through `load_profiles(repo_root)`, with no overlay error naming Cursor, the record is dated and its evidence names this spec and the kept fixtures, and no longer Story 156.5's spec; its one `dispatch argv:` clause holds `--force` and not `--approve-mcps` and names `direct-write-governed-path` and `pixi-add-or-update` and not `outward-mcp-submission`; its one `probe argv:` clause holds `--force` and `--approve-mcps` and names `outward-mcp-submission`, `conda_forge_server` (which marshal's live test asserts) and "rule inferred by replay" and neither of the other two ids; the packaged file and the overlay carry the same two values; `argv` and `fix_only_argv` each carry `--force` and not `--approve-mcps`.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import datetime,re,sys,tomllib; from pathlib import Path; from pyforge.marshal.core.harness_profile import load_profiles; P,E=load_profiles(Path('.')); c=P['cursor']; e=c.hook_live_verified_evidence; t=lambda p: (lambda d: (d.get('hook_live_verified'),d.get('hook_live_verified_evidence')))(tomllib.load(open(p,'rb'))); same=t('src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml')==t('_bmad-output/harness-profiles/cursor.toml'); W=('direct-write-governed-path','pixi-add-or-update'); M='outward-mcp-submission'; d=re.findall(r'dispatch argv: ([^:;]*): ([^;]*)',e); q=re.findall(r'probe argv: ([^:;]*): ([^;]*)',e); tie=len(d)==1 and len(q)==1 and '--force' in d[0][0] and '--approve-mcps' not in d[0][0] and all(i in d[0][1] for i in W) and M not in d[0][1] and '--force' in q[0][0] and '--approve-mcps' in q[0][0] and M in q[0][1] and 'conda_forge_server' in q[0][1] and 'rule inferred by replay' in q[0][1] and not any(i in q[0][1] for i in W); ok=not [x for x in E if 'cursor' in x] and same and tie and isinstance(c.hook_live_verified,datetime.date) and 'spec-158-7' in e and 'spec-156-5' not in e and 'tests/scripts/fixtures/cursor_hooks/live-denial-158-7-' in e and all('--force' in a and '--approve-mcps' not in a for a in (c.argv,c.fix_only_argv)); print(c.hook_live_verified,same,tie,E); sys.exit(0 if ok else 1)"
  ```

- **AC4 — Each line is read against its kept stream, never as typed text alone (D57; the fourth look's Medium on non-Claude outputs; the fifth look's Mediums and Low; the sixth look's Medium and Low).** Expected: exit 0: the permission-field line exists, its two values differ, and each equals, as compact JSON, the field of the kept control `init` event the line names with its sha256; the MCP server line exists, its dispatch value names no `conda_forge_server` and its probe value does; every kept `init` event carries, as compact JSON, the `--force` value and its session's server value, and the line's session id, and every event that carries a session id carries that one; each stream's sha256 is the one named; the write and the shell denial ran under the dispatch argv, and the roster reason sits in a string of the call's own events beside the line's observed text; the submission ran under the probe argv, its events carry the probe recipe and no `dry_run`, and a line that names a rule inferred by replay is the submission's; the control call's events carry the line's result and "Recipe not found".

  ```bash
  python3 - <<'PY'
  import hashlib, json, re, sys
  S = open("_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-7-cursor-s-hook-record-is-re-verified-under-the-argv-marshal-dispatches-with.md", encoding="utf-8").read()
  R = {x["id"]: x["reason"] for x in json.load(open("docs/governance/guild-roster.json"))["session_denials"]}
  R["direct-write-governed-path"] = R["direct-write-governed-path"]["spec_md"]
  J = lambda v: json.dumps(v, sort_keys=True, separators=(",", ":"))
  P = re.search(r"^- [0-9]{4}-[0-9]{2}-[0-9]{2}: init permission field, cursor-agent \S+: (\w+), with --force (\S.*?), without (\S.*?), outputs (tests/scripts/fixtures/cursor_hooks/live-init-158-7-\S+-with-force[.]json) sha256 ([0-9a-f]{64}), (tests/scripts/fixtures/cursor_hooks/live-init-158-7-\S+-without-force[.]json) sha256 ([0-9a-f]{64})$", S, re.M)
  V = re.search(r"^- [0-9]{4}-[0-9]{2}-[0-9]{2}: init MCP server field, cursor-agent \S+: (\w+), dispatch (\S.*?), probe (\S.*?)$", S, re.M)
  D = re.findall(r"^- [0-9]{4}-[0-9]{2}-[0-9]{2}: live denial, cursor-agent [0-9][0-9A-Za-z.+-]*, (dispatch|probe) argv, ([^,]+), ([a-z-]+), call (\S+), observed reason: (.+?)(; rule inferred by replay)?, session (\S+), output (tests/scripts/fixtures/cursor_hooks/live-denial-158-7-\S+[.]jsonl) sha256 ([0-9a-f]{64})$", S, re.M)
  K = re.findall(r"^- [0-9]{4}-[0-9]{2}-[0-9]{2}: control call, cursor-agent [0-9][0-9A-Za-z.+-]*, probe argv, ([^,]+), call (\S+), result: (.+?), session (\S+), output (tests/scripts/fixtures/cursor_hooks/live-denial-158-7-\S+-probe[.]jsonl) sha256 ([0-9a-f]{64})$", S, re.M)
  def tokens(o):
      if isinstance(o, str):
          yield o
      elif isinstance(o, dict):
          for k, v in o.items():
              yield k
              yield from tokens(v)
      elif isinstance(o, list):
          for v in o:
              yield from tokens(v)
  def keys(o):
      if isinstance(o, str) and o.lstrip().startswith("{"):
          try:
              yield from keys(json.loads(o))
          except ValueError:
              pass
      elif isinstance(o, dict):
          for k, v in o.items():
              yield k
              yield from keys(v)
      elif isinstance(o, list):
          for v in o:
              yield from keys(v)
  def call(E, cid):
      return [e for e in E if cid in list(tokens(e))]
  def kept(path, sha):
      b = open(path, "rb").read()
      assert hashlib.sha256(b).hexdigest() == sha, path
      return b
  def control(path, sha):
      e = json.loads(kept(path, sha))
      assert e.get("type") == "system" and e.get("subtype") == "init", path
      return J(e.get(P.group(1)))
  def stream(path, sha, sid, argv):
      E = [json.loads(l) for l in kept(path, sha).decode("utf-8").splitlines() if l.strip()]
      init = [e for e in E if e.get("type") == "system" and e.get("subtype") == "init"]
      assert len(init) == 1 and init[0].get("session_id") == sid, path
      assert J(init[0].get(P.group(1))) == P.group(2), ("the permission field", path)
      assert J(init[0].get(V.group(1))) == V.group(2 if argv == "dispatch" else 3), ("the server field", path)
      assert all(e.get("session_id") in (None, sid) for e in E), path
      return E
  assert P and V, "the init permission field line and the init MCP server field line"
  assert P.group(2) != P.group(3) and control(P.group(4), P.group(5)) == P.group(2) and control(P.group(6), P.group(7)) == P.group(3), "the kept control init events"
  assert "conda_forge_server" not in V.group(2) and "conda_forge_server" in V.group(3), "the servers each session loaded (D61)"
  for argv, tool, rule, cid, obs, rep, sid, path, sha in D:
      C = call(stream(path, sha, sid, argv), cid)
      T = [s for e in C for s in tokens(e)]
      assert C and rule in R and any(tool in s for s in T) and any(obs in s for s in T), (rule, cid)
      if rule == "outward-mcp-submission":
          assert argv == "probe" and any("no-such-recipe-hook-live-probe-158-7" in s for s in T) and "dry_run" not in {k for e in C for k in keys(e)}, cid
      else:
          assert argv == "dispatch" and not rep, cid
      assert rep or any(R[rule] in s and obs in s for s in T), ("the roster reason is not in the call's events", rule)
  need = {"direct-write-governed-path", "pixi-add-or-update", "outward-mcp-submission"}
  assert need <= {d[2] for d in D}, "a denial line is missing"
  assert len(K) == 1, "the control call line"
  tool, cid, res, sid, path, sha = K[0]
  C = call(stream(path, sha, sid, "probe"), cid)
  T = [s for e in C for s in tokens(e)]
  assert C and any(tool in s for s in T) and "dry_run" in {k for e in C for k in keys(e)} and any(res in s for s in T) and any("Recipe not found" in s for s in T), cid
  print("ok")
  PY
  ```

- **AC5 — The kept files hold no home path, email address or token, and the capture entry was never committed (the fourth look's Medium on the scrub; the sixth look's Medium: a diff against `HEAD` passed with the entry committed).** Expected: exit 0 from each command: at least the two streams, the two control `init` events and the payloads, none holding `/home/`, `/Users/`, an email address, `sk-ant-`, `ghp_` or `github_pat_`; `.cursor/hooks.json` in the working tree equal to its copy at the merge-base with `origin/main`; and no commit of the branch touching it.

  ```bash
  python3 -c "import glob,re,sys; P=sorted(glob.glob('tests/scripts/fixtures/cursor_hooks/*-158-7-*')); bad=re.compile(r'/home/|/Users/|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:[.][A-Za-z0-9-]+)*[.][A-Za-z]{2,}|sk-ant-|ghp_|github_pat_'); hits=[(p,m.group(0)) for p in P for m in [bad.search(open(p,encoding='utf-8').read())] if m]; print(P,hits); sys.exit(0 if len(P)>=5 and not hits else 1)"
  ```

  ```bash
  B="$(git merge-base refs/remotes/origin/main HEAD)"
  git diff --exit-code "$B" -- .cursor/hooks.json
  test -z "$(git log --format=%H "$B"..HEAD -- .cursor/hooks.json)"
  ```

- **AC6 — Marshal's live-tree test holds the record.** Expected: exit 0 from the pytest command, then its JUnit read, which exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-7-ac6.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC7 — Marshal's suites pass.** Expected: exit 0 each.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-test
  ```

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC8 — Steward's suites pass.** Expected: exit 0 each.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  ```

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30, again on the fourth look at `af667ccc03` and on the fifth look at `5719903647`); FR-38 (amended with CAP-165); spec-pyforge-marshal:CAP-306 (amended on the sixth look by marshal's decision and render under D65: clear the record, or repeat the packaged one verbatim, never set or change it) and spec-pyforge-mason:CAP-25 (realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories, as amended a fourth and a fifth time that day.
- Rulings: D8, D9, D10, D21 and D29 of 2026-11-29, and D31 (`cursor-agent` is installed here), D51 (every live record carries the observed reason), D56 (reversed by D57), D57 (this Story: Cursor's re-verification off the Phase 3 PR's path, the record standing until it, the `local-recipes` precondition, a failed re-verification leaving the old record, and what counts as Cursor's observed reason), D59 (the render of CAP-165's text), D60 (marshal Story 137.1 restores the record in the overlay on `main`; this Story puts the overlay in its surface, writes both files identically and asserts through `load_profiles(repo_root)`), D61 (`--approve-mcps` in the probe only; `--force` is live through the overlay; the dispatch record covers the shell and edit denials, the MCP denial shown under the probe argv) and D62 (the render of CAP-165's text these fixes move) and D65 (the render of the sixth look's SPEC.md text, spec-pyforge-marshal:CAP-306's on marshal's side; CAP-165's text does not move) of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`.
- Review: the Phase 3 planning review's fourth look at `af667ccc03`, finding F2 and its Mediums on unparsed non-Claude outputs and on the unchecked scrub; its fifth look at `5719903647`, findings G1 and G2, its 158.7 Mediums (the replay proof, a `backlog` key a serial drain dispatches, the `init` event's permission field) and its 158.x Lows (AC4 checking typed text, `skill_invoke_harness.py` outside any profile); its sixth look at `8c4eb8103d`, its 158.7 Mediums (the PR number, AC5 passing with the capture entry committed, AC3 not tying each denial to its argv, spec-pyforge-marshal:CAP-306 against the overlay write, the two-flags proof comparing typed strings) and its 158.x Lows (`skill_invoke_harness.py` with no deferral row, D61's premise never observed).
- Epic: Epic 158.
- Ledger key: `158-7-cursor-s-hook-record-is-re-verified-under-the-argv-marshal-dispatches-with` (`blocked` until the Phase 3 PR merges and the operator is present to run the live sessions; the operator flips it).
- Landing: not in the Phase 3 PR. Ruling D57: this Story lands later, in its own PR, after the Phase 3 PR has merged with Story 158.1, on a branch that holds marshal Story 137.1 (PR #2466, `7ebf95d801`). One writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: the packaged `cursor.toml`, the overlay `_bmad-output/harness-profiles/cursor.toml` and `tests/meta/test_harness_profiles_live_verified.py` are `spec-pyforge-marshal`'s surface: one memlog line names the record in both files and the test, with a scoped stamp.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code. AC0a and AC0 run before the sessions; AC2 to AC6 are met once the sessions of Approach step 5 run and the record of step 6 is written.

## Spec Change Log

- 2026-11-30: minted on the fourth look at `af667ccc03` from the operator's ruling D57 (which reverses D56), on the station Dream's 2026-11-30 entry as amended a fourth time that day. Cursor's re-verification leaves Story 158.1, so 158.1 no longer stalls the Phase 3 PR on Cursor's argv and its masked MCP text (F2). This Story settles both: the dispatch argv gains `--approve-mcps --force`, landed with the record, and Cursor's observed reason is the text its kept `stream-json` shows, or, for an MCP denial it masks, that text with the hook's reason replayed from the kept stream through the hook's entry point. Its kept stream is parsed and scrubbed (the fourth look's Mediums). Cursor's 2026-11-30 record stands until this Story writes a new one, and a failed re-verification leaves it. Status `draft` until a review passes it; nothing is implemented.
- 2026-11-30, fifth look at `5719903647` and the operator's rulings D60, D61 and D62. Dispatch never read the packaged profile: `load_profiles` puts the repository overlay in its place, and the overlay carried no record, so every unattended Cursor dispatch was refused (G1). Marshal Story 137.1 restored the record in the overlay on `main` (PR #2466, D60; corrected on the sixth look); this Story puts the overlay in its surface, writes the new record into both files identically and asserts it through `load_profiles(repo_root)` (AC0a, AC3). The argv no longer changes: `--force` is already live through the overlay, and `--approve-mcps` stays in the probe, since in dispatch it would load the `local-recipes` environment in every worktree and approve every MCP server Cursor finds (G2, D61); so two sessions run, the dispatch argv for the write and the shell command, the probe argv for the submission, and the marshal unit test leaves the surface. The replay now sends the payload Cursor actually sent, captured by a throwaway hook entry, beside a `dry_run: true` control call that runs, and the evidence says "rule inferred by replay" (the Medium). Each kept `init` event's permission field is asserted against a recorded with-and-without-`--force` pair (the Medium). The status is `blocked` until the Phase 3 PR merges and the operator is present, since a serial drain dispatches a `backlog` key whatever its Deps (the Medium; the review's proposed fix). AC4 reads each line against the call's own events and no longer passes on typed text (Low). `skill_invoke_harness.py`'s profile-less launch is named as outside the record (Low). CAP-165's text moves under D62. Still `blocked`; nothing is implemented.
- 2026-11-30, sixth look at `8c4eb8103d` and the operator's ruling D65. Marshal Story 137.1 merged as PR #2466 (`7ebf95d801`); the number this Story and Epic 158 gave it was doctor Story 81.1's PR, and every place now reads #2466 (the steward memlog's fifth-look line stays as written; the sixth look's CAP-186 decision records the correction). AC5 diffed `.cursor/hooks.json` against `HEAD`, so it passed with the capture entry committed; it now diffs against the merge-base with `origin/main` and requires that no commit of the branch touch the file. AC3 checked only that each token was present; the evidence now ties the write and shell ids to a `dispatch argv:` clause without `--approve-mcps` and the submission to a `probe argv:` clause with it, `conda_forge_server` among its tokens, as marshal's live test asserts. spec-pyforge-marshal:CAP-306 said an overlay may only clear the record, against this Story's identical write; marshal's decision under D65 amends it to "clear it, or repeat the packaged record verbatim; never set or change it", so spec-pyforge-marshal:CAP-306 is no longer "realized with no text change". The two-flags proof compared two typed values: both control sessions' `init` events are now kept with their sha256, and every value is compared as compact JSON, so a boolean or nested field can pass. Lows: `skill_invoke_harness.py`'s launch gets the deferral row `DW-steward-phase3-review-2026-11-30-1`; D61's premise is now observed, each session's `init` MCP server field recorded and a dispatch session that loads `conda_forge_server` stopping the Story. CAP-165's text does not move. Still `blocked`; nothing is implemented.
