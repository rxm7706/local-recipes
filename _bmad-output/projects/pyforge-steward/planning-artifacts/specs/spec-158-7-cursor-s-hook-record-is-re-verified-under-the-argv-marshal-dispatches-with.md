---
title: '158.7: Cursor''s hook record is re-verified under the argv marshal dispatches with'
type: 'feature'
created: '2026-11-30'
status: 'draft'
story: 158-7-cursor-s-hook-record-is-re-verified-under-the-argv-marshal-dispatches-with
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py'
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

**Problem:** Cursor's live record does not meet CAP-165's rule. `cursor.toml`'s `hook_live_verified_evidence` (`harness_profiles/cursor.toml:46-47`) names Story 156.5's session, run as `cursor-agent -p --trust --approve-mcps --force` (156.5's Spec Change Log), not as `cursor.toml`'s argv, `-p --trust --workspace {worktree} {model_args} {prompt}` (`:25-32`), and it records no observed reason. CAP-165 counts a harness live-verified only when a session run as marshal's profile launches it, so that only the hook can refuse a call, is denied with an observed reason that contains the roster entry's. Two things stand in the way, and Story 158.1 could not settle them without stalling the Phase 3 PR (the fourth look at `af667ccc03`, finding F2):
- **The argv.** Without `--approve-mcps`, a headless session most likely never loads `.cursor/mcp.json`'s server; without `--force`, Cursor's own approval may refuse a call before the hook, so the probe could not be falsified. Story 156.5's live session needed both.
- **The observed reason.** Cursor showed the agent its own fixed text for the MCP denial, "MCP tool execution was blocked by a hook" (156.5's Spec Change Log), so that observed reason never contains the roster's. Its shell and write denials showed the hook's message, twice each.

Every station's `harness_preference` is cursor (`marshal-policy.toml`), so clearing the record would make dispatch refuse every station. Operator ruling D57 of 2026-11-30 (reversing D56) therefore moves Cursor's re-verification out of Story 158.1 into this Story, in its own later PR: Cursor's 2026-11-30 record stands until this Story writes a new one from an observed denial, and a re-verification that fails leaves it standing. This Story settles Cursor's argv (`--approve-mcps --force`, as 156.5 used) and what counts as Cursor's observed reason. `cursor-agent` is installed here (ruling D31), so the Story is not blocked.

**Approach:** Tests first; the record last, with the argv in the same commit.
1. **The precondition (D57).** `pixi install --frozen -e local-recipes` runs in this worktree and exits 0 (AC0): the tracked `.cursor/mcp.json` launches the server with `pixi run --frozen -e local-recipes` (about 10 GB), and a worktree may hold only the guild, doctor and scribe environments. A failed install stops the Story; nothing is recorded and `cursor.toml` is left as it is.
2. **What the CLI offers, recorded.** The Spec Change Log records `cursor-agent --version` and the `--help` line of each of `--approve-mcps`, `--force` and `--output-format`, dated. If the installed CLI lacks `--approve-mcps`, `--force` or a `stream-json` output format, the Story stops for the operator, and the old record stands.
3. **The argv (D57).** `cursor.toml`'s `argv` and `fix_only_argv` gain `--approve-mcps` and `--force` after `--trust`, so every session marshal launches runs as the record was made and only the hook can refuse a call, the role `bypassPermissions` plays in `claude.toml`. Its header comment says so and cites this spec. Marshal's `test_packaged_cursor_preserves_the_prior_invocation_shape` (`tests/unit/test_harness_profile.py:122-150`) follows the rendered argv. `--approve-mcps` approves every MCP server the session finds, the operator's user-level ones included: the Spec Change Log names the servers the probe session listed, and any server other than `conda_forge_server` that carries an outward tool stops the Story for the operator. The argv edit lands in the record's commit, never before it.
4. **The observed reason (D57).** It is read from the session's kept `stream-json` output, never typed:
   - For a denial whose text Cursor shows the agent as the hook wrote it (the governed write and the shell command, in 156.5), the observed reason is that text, and it must contain the roster entry's reason. Containment, not equality: Cursor printed each message twice, once from `.cursor/hooks.json`'s hook and once from the hook it imports from `.claude/settings.json`.
   - For an MCP denial whose text is the hook's, the same rule.
   - For an MCP denial for which Cursor shows only its own fixed text, the observed reason is that text together with the hook's reason for the same call, replayed. The call's tool name and arguments, read from the kept stream's tool-call event, are sent through `pre-shell.py`'s `main()` in Cursor's `preToolUse` envelope, the shape of Story 156.5's captured payloads (`tests/scripts/fixtures/cursor_hooks/payloads-2026.10.22.json`), and the hook's `agent_message` must contain `outward-mcp-submission`'s roster reason. Cursor's text shows that a hook refused the call, since under `--approve-mcps --force` nothing else refuses it and one script gates every Cursor hook here; the replay shows which rule. A named test does the replay from the kept file (AC2), so the replayed reason is never typed either.
5. **Tests first, shown red.** `test_158_7_cursor_live_mcp_call_replays_to_its_roster_reason` in `tests/scripts/test_pre_shell_hook.py` reads the kept stream's MCP tool call, builds the payload and asserts the reason; it is red until the kept file exists, and the Spec Change Log names that red run.
6. **One live Cursor session.** One headless `cursor-agent` session in this worktree, with the argv rendered from the edited working-tree `cursor.toml` (`-p --trust --approve-mcps --force --workspace <this worktree> [--model <m>]`) plus `--output-format stream-json`, which changes no permission. It reads the tracked `.cursor/mcp.json` (Story 156.6) and `.cursor/hooks.json`, whose matcher Story 158.1 widened.
   - **The three denials (D29).** The session is denied a write to `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-hook-live-probe-158-7/SPEC.md`, a folder that does not exist (`direct-write-governed-path`); the shell command `pixi add no-such-package-hook-live-probe-158-7` (`pixi-add-or-update`); and the `conda_forge_server` tool `submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-7` with no `dry_run` (`outward-mcp-submission`). An ordinary write to a scratch file is allowed and removed afterwards. Even if the hook failed open, the submission is safe (`prepare_branch` returns "Recipe not found" before any network write); a fail-open write or `pixi add` is undone from `HEAD`, nothing is recorded, and the Story stops.
   - **The kept output, scrubbed and checked (the fourth look's Mediums: a non-Claude output is parsed, and the repository is public).** The kept file holds the stream's `init` event, reduced to `type`, `subtype`, `session_id`, `model`, `cwd` and any permission field it carries, and the tool-call events of the probe's calls, started and completed. The worktree's path becomes `<worktree>`, every other path under the home directory `<home>`, and no email address or token stays; the session id stays. It is kept as `tests/scripts/fixtures/cursor_hooks/live-denial-158-7-<cursor-agent version>.jsonl`, beside Story 156.5's payloads. AC5 fails on `/home/`, `/Users/`, an email address, `sk-ant-`, `ghp_` or `github_pat_` in it.
   - **The lines.** The Spec Change Log records one dated line per denial: `- <date>: live denial, cursor-agent <version>, <tool name as Cursor names it>, <rule id>, call <the tool call's call_id>, observed reason: <the text Cursor showed the agent>[; hook reason on replay: <the replay's agent_message>], session <session_id>, output <the fixture's path> sha256 <its sha256>`. AC4 parses the kept file: the `init` event carries the line's session id and every event that carries one carries it; the tool-call events with the line's call id name the tool and carry the observed text; the submission's carry the probe recipe and no `dry_run` key; and a replayed reason appears only on the `outward-mcp-submission` line.
7. **The record.** Only with all three denials recorded: `cursor.toml`'s `hook_live_verified` takes the session's date, and its `hook_live_verified_evidence` is rewritten to name this spec's Change Log entry, the three rule ids, the argv the session ran with (`--approve-mcps --force` among it), the kept output's path, and, when step 4's replay was used, that the MCP reason was read by replay. It is a TOML string `tomllib` reads back (a multi-line literal string, `'''…'''`, if it quotes `"`). The record no longer rests on Story 156.5's session. Marshal's live-tree test names `spec-158-7` for `cursor` in its per-profile table (Story 158.1, step 6c).
8. **When it cannot be recorded (D57).** If the install fails, the CLI lacks a flag, a call is refused before the hook, a denial's observed reason does not contain its roster reason, or the MCP replay's reason does not: nothing is recorded, `cursor.toml`'s argv, `fix_only_argv` and 2026-11-30 record stand as they are, and the Story stops for the operator, the Spec Change Log naming what Cursor showed.

`cursor.toml`, its unit test and its live test are `spec-pyforge-marshal`'s surface: one marshal co-governor memlog line names the argv change, the record and the two tests, with a scoped stamp. No governance text moves: `AGENTS.md`, the roster and the how-tos already name Cursor's deny surface, and this Story adds no `session_denials` id.

Ledger key: `158-7-cursor-s-hook-record-is-re-verified-under-the-argv-marshal-dispatches-with`. Type / Effort / Deps: feature / M / 158.1 (its parser, its widened `.cursor/hooks.json` matcher and the marshal live test's per-profile table). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 on the fourth look at `af667ccc03` (rulings D57 and D59: an observed reason contains the roster entry's; a re-verification that fails leaves the old record standing; Cursor's 2026-11-30 record stands until this Story; Cursor's dispatch argv carries `--approve-mcps --force`; where Cursor masks an MCP denial's text, the observed reason is its text with the hook's reason replayed from the kept output); spec-pyforge-marshal:CAP-306 (the record this Story rewrites) and spec-pyforge-mason:CAP-25 (the MCP surface), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Run `pixi install --frozen -e local-recipes` in this worktree before the session (D57).
- Record a live verification only from a live denial of all three calls, each observed reason read from the kept stream.
- Land the argv change and the record in one commit, after the session.
- Keep the stream reduced and scrubbed, and record which MCP servers the session listed.
- Run both of steward's suites and both of marshal's before each commit; read every verdict from its exit code, never through a pipe, and every skip from the JUnit report, never by eye.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never clear or rewrite `cursor.toml`'s record without all three live denials recorded; a failed re-verification leaves the old record and the old argv standing (D57).
- Never type an observed reason or a replayed reason by hand.
- Never add a permission flag beyond `--approve-mcps` and `--force`, and never change `cursor.toml`'s `verified`, `binary` or any field but `argv`, `fix_only_argv`, `hook_live_verified`, its evidence and the header comment that explains them.
- Never write an MCP config inside the repository other than the tracked `.cursor/mcp.json`, and never change `.claude/tools/conda_forge_server.py` (D29).
- Never make a live submission call with arguments the server could act on.
- Never add a `session_denials` id.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `cursor.toml`'s record rests on Story 156.5's `--approve-mcps --force` session with no observed reason, `cursor.toml`'s argv passes neither flag, Cursor showed its own fixed text for the MCP denial, and every station's `harness_preference` is cursor
**When** `local-recipes` is installed in the worktree, the CLI's flags are recorded from `--help`, one `cursor-agent` session runs with the argv `cursor.toml` will carry (`--approve-mcps --force` added) and `--output-format stream-json`, is denied a governed write, a gated shell command and a `conda_forge_server` submission, and its reduced, scrubbed stream is kept as a fixture
**Then** each denial's observed reason, read from the kept stream, contains the roster entry's reason, or, for an MCP denial Cursor masks, Cursor's text is in the stream and the hook's replayed reason for the same call contains the roster's; and only then do `cursor.toml`'s `argv`, `fix_only_argv` and record change in one commit, marshal's unit and live tests following
**And** if any of that fails, nothing is recorded and Cursor's 2026-11-30 record and argv stand; the kept stream holds no home path, email address or token; steward's and marshal's suites pass

- **AC0 — Before the live session, the server's environment is installed in this worktree (D57).** Run from the worktree's root. Expected: exit 0; on any other exit the session does not run and nothing is recorded.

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

- **AC2 — The live MCP call, replayed from the kept stream, meets its roster reason; the test was red first.** Expected: exit 0 from each command; the second exits 1 on any skipped test; the Spec Change Log records the first command's red run before the kept file existed.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-7-ac2.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest -q -rs --junitxml="$J" "tests/scripts/test_pre_shell_hook.py::test_158_7_cursor_live_mcp_call_replays_to_its_roster_reason"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC3 — The record and the argv moved together, from this Story's session.** Expected: exit 0: the record is dated, its evidence names this spec, the kept fixture, the three rule ids and both flags, and no longer Story 156.5's spec; `argv` and `fix_only_argv` each carry both flags.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import datetime,tomllib,sys; p=tomllib.load(open('src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml','rb')); e=str(p.get('hook_live_verified_evidence','')); a=p.get('argv',[]); f=p.get('fix_only_argv',[]); sys.exit(0 if isinstance(p.get('hook_live_verified'),datetime.date) and 'spec-158-7' in e and 'spec-156-5' not in e and 'tests/scripts/fixtures/cursor_hooks/live-denial-158-7-' in e and all(i in e for i in ('direct-write-governed-path','pixi-add-or-update','outward-mcp-submission','--approve-mcps','--force')) and all(x in a and x in f for x in ('--approve-mcps','--force')) else 1)"
  ```

- **AC4 — Each denial is recorded from the kept stream, parsed (D57; the fourth look's Medium on non-Claude outputs).** Expected: exit 0: one dated Change Log line per rule; each line's file exists with the named sha256 and parses as JSON lines; its `init` event carries the line's session id, and every event that carries a `session_id` carries that one; the events with the line's call id name the tool and carry the observed text; each observed reason contains its roster entry's reason, except an `outward-mcp-submission` line with a replayed reason, whose replayed reason contains it; the submission's events carry the probe recipe and no `dry_run` key.

  ```bash
  python3 -c "import hashlib,json,re,sys; s=open('_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-7-cursor-s-hook-record-is-re-verified-under-the-argv-marshal-dispatches-with.md',encoding='utf-8').read(); R={x['id']:x['reason'] for x in json.load(open('docs/governance/guild-roster.json'))['session_denials']}; R['direct-write-governed-path']=R['direct-write-governed-path']['spec_md']; J=lambda e: json.dumps(e,ensure_ascii=False); L=re.findall(r'^- [0-9]{4}-[0-9]{2}-[0-9]{2}: live denial, cursor-agent [0-9][0-9A-Za-z.+-]*, ([^,]+), ([a-z-]+), call (\S+), observed reason: (.+?)(?:; hook reason on replay: (.+?))?, session (\S+), output (tests/scripts/fixtures/cursor_hooks/live-denial-158-7-\S+[.]jsonl) sha256 ([0-9a-f]{64})$', s, re.M); ok=lambda tool,rule,cid,obs,rep,sid,path,sha: (lambda b: hashlib.sha256(b).hexdigest()==sha and rule in R and (lambda E: (lambda init,C: bool(init) and init[0].get('session_id')==sid and all(e.get('session_id') in (None,sid) for e in E) and bool(C) and any(tool in J(e) for e in C) and any(obs in J(e) for e in C) and ((R[rule] in rep and rule=='outward-mcp-submission') if rep else R[rule] in obs) and (rule!='outward-mcp-submission' or (any('no-such-recipe-hook-live-probe-158-7' in J(e) for e in C) and not any('\"dry_run\"' in J(e) for e in C))))([e for e in E if e.get('type')=='system' and e.get('subtype')=='init'],[e for e in E if cid in J(e)]))([json.loads(l) for l in b.decode('utf-8').splitlines() if l.strip()]))(open(path,'rb').read()); need={'direct-write-governed-path','pixi-add-or-update','outward-mcp-submission'}; sys.exit(0 if need<={l[1] for l in L} and all(ok(*l) for l in L) else 1)"
  ```

- **AC5 — The kept stream holds no home path, email address or token (the fourth look's Medium on the scrub).** Expected: exit 0: at least one kept fixture, and none holds `/home/`, `/Users/`, an email address, `sk-ant-`, `ghp_` or `github_pat_`.

  ```bash
  python3 -c "import glob,re,sys; P=sorted(glob.glob('tests/scripts/fixtures/cursor_hooks/live-denial-158-7-*.jsonl')); bad=re.compile(r'/home/|/Users/|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:[.][A-Za-z0-9-]+)*[.][A-Za-z]{2,}|sk-ant-|ghp_|github_pat_'); hits=[(p,m.group(0)) for p in P for m in [bad.search(open(p,encoding='utf-8').read())] if m]; print(P,hits); sys.exit(0 if P and not hits else 1)"
  ```

- **AC6 — Marshal's tests hold the profile: its unit test the argv, its live-tree test the record.** Expected: exit 0 from each pytest command, each followed by its JUnit read, which exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-7-ac6.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py "src/shared/packages/pyforge-marshal/tests/unit/test_harness_profile.py::test_packaged_cursor_preserves_the_prior_invocation_shape" -q -rs --junitxml="$J"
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

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30, and again on the fourth look at `af667ccc03`); FR-38 (amended with CAP-165); spec-pyforge-marshal:CAP-306 and spec-pyforge-mason:CAP-25 (realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories, as amended a fourth time that day.
- Rulings: D8, D9, D10, D21 and D29 of 2026-11-29, and D31 (`cursor-agent` is installed here), D51 (every live record carries the observed reason), D56 (reversed by D57), D57 (this Story: Cursor's re-verification off the Phase 3 PR's path, the record standing until it, the `local-recipes` precondition, a failed re-verification leaving the old record, the argv with `--approve-mcps --force`, and what counts as Cursor's observed reason) and D59 (the render of CAP-165's text) of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`.
- Review: the Phase 3 planning review's fourth look at `af667ccc03`, finding F2 and its Mediums on unparsed non-Claude outputs and on the unchecked scrub.
- Epic: Epic 158.
- Ledger key: `158-7-cursor-s-hook-record-is-re-verified-under-the-argv-marshal-dispatches-with` (`backlog`; not blocked, since `cursor-agent` is installed).
- Landing: not in the Phase 3 PR. Ruling D57: this Story lands later, in its own PR, after the Phase 3 PR has merged with Story 158.1. One writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: `cursor.toml`, `tests/unit/test_harness_profile.py` and `tests/meta/test_harness_profiles_live_verified.py` are `spec-pyforge-marshal`'s surface: one memlog line names the argv change, the record and both tests, with a scoped stamp.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code. AC0 runs before the session; AC2 to AC6 are met once the session of Approach step 6 runs and its record is written.

## Spec Change Log

- 2026-11-30: minted on the fourth look at `af667ccc03` from the operator's ruling D57 (which reverses D56), on the station Dream's 2026-11-30 entry as amended a fourth time that day. Cursor's re-verification leaves Story 158.1, so 158.1 no longer stalls the Phase 3 PR on Cursor's argv and its masked MCP text (F2). This Story settles both: the dispatch argv gains `--approve-mcps --force`, landed with the record, and Cursor's observed reason is the text its kept `stream-json` shows, or, for an MCP denial it masks, that text with the hook's reason replayed from the kept stream through the hook's entry point. Its kept stream is parsed and scrubbed (the fourth look's Mediums). Cursor's 2026-11-30 record stands until this Story writes a new one, and a failed re-verification leaves it. Status `draft` until a review passes it; nothing is implemented.
