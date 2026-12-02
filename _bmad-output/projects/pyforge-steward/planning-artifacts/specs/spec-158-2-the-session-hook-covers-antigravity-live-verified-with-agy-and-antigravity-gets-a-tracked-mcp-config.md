---
title: '158.2: the session hook covers Antigravity, live-verified with agy, and Antigravity gets a tracked MCP config'
type: 'feature'
created: '2026-11-30'
status: 'in-progress'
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
   - **The precondition (as operator ruling D57 has the Claude and Cursor probes do).** Before the session, `pixi install --frozen -e local-recipes` runs in the probe worktree and exits 0, since the scratch `.agents/mcp_config.json` launches the server through that environment; a failed install stops the Story, and nothing is recorded.
   - **The observed reasons (operator ruling D51 of 2026-11-30).** A harness counts as live-verified only when each denial's observed reason contains the roster entry's (CAP-165). The session's own output is kept with the worktree's path as `<worktree>`, every other home path as `<home>`, and no email address or token (AC3c checks it, the fourth look's Medium; the repository is public). If `agy -p` has a JSON-lines output mode (the Spec Change Log records its `--help` line), the output is kept in it, reduced to the session's first event and the events of the probe's calls, as `tests/scripts/fixtures/antigravity_hooks/live-denial-<agy version>.jsonl`, and AC3b parses it: its first event names the session, the events carrying each line's call id name the tool and the roster reason, and the submission's carry the probe recipe and no `dry_run` key (the fourth look's Medium: a substring check let a hand-written text file pass). If it has none, the output is its text transcript, `.txt`, and AC3b checks the transcript for the session id, the tool and the reason, a residual the Spec Change Log names. The Spec Change Log records one dated line per denial, `- <date>: live denial, agy <version>, <tool name as agy names it>, <rule id>, call <the call's id in the output, or - in a transcript>, observed reason: <the text agy showed the agent>, session <the session's id>, output <the fixture's path> sha256 <its sha256>`, so a hand-written line cannot pass (the third look's Medium on R5). If the output shows no reason, or one that does not contain the roster's, nothing is recorded and the Story stops for the operator.
   - **Cleanup (third look, Lows).** The probe worktree is removed once the session ends, and the operator removes, by hand, the trust entry they gave `agy` for its path, so no trusted path outlives its worktree; the Spec Change Log records both. The agent never edits `agy`'s settings.
6. **The record.** Only then: `hook_live_verified` (the session's date) and `hook_live_verified_evidence` go into marshal's packaged `antigravity.toml`. The evidence names this spec's Change Log entry, the three denied rule ids, the kept output's path and the worktree's exact path. Marshal's live-tree test `tests/meta/test_harness_profiles_live_verified.py` gains `antigravity`, and its evidence check names each profile's own story spec.
7. **The governance text, after the record (C8).** The governance act on `docs/governance/guild-roster.json`'s `$comment_session_denials`, `AGENTS.md` § Session guardrails, and both how-tos name Antigravity's `PreToolUse` deny. The fail-closed refusal stays the hook's failure posture, and no `session_denials` id is added.
8. **The MCP config, only with the MCP denial (ruling D40).** The tracked `.agents/mcp_config.json` lists `conda_forge_server` with its full tool set, launched as `.cursor/mcp.json` launches it, every path repo-relative, and adds a row to Story 158.1's meta-test (profile `antigravity`). If the live MCP denial is not observed, no record is written (D29), no `.agents/mcp_config.json` is tracked at all (never an empty server list, never a per-tool filter), and the Story stops for the operator (D10, D40).
9. **Tracking (re-review R1).** Both `.agents/` files are force-added (`git add -f`) under the unchanged `/.agents/` rule (`.gitignore:957`). That is the precedent scribe Story 43.3 follows too: 43.3 force-adds its skill links and never un-ignores `/.agents/`. The `.gitignore:953-956` comment above that rule is scribe Story 43.3's alone to rewrite, in the same PR after this Story. Its claims "never tracked" and "does not otherwise exist" stop being true with this Story's two files, and 43.3's rewrite says what is tracked under `.agents/`, these two files among it. This Story leaves `.gitignore` untouched.

Ledger key: `158-2-the-session-hook-covers-antigravity-live-verified-with-agy-and-antigravity-gets-a-tracked-mcp-config`. Type / Effort / Deps: feature / L / 158.1, marshal 136.2 (the Antigravity profile; same PR, hand order). Marshal Story 136.2 waits on scribe Story 43.3 only before a live Antigravity dispatch, and this Story's probe is not a dispatch (R1), so the order 136.2, then this Story, then 43.3 holds. Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 (Epic 158: Antigravity's `PreToolUse` deny, its live-verification record and its tracked MCP config), amended again that day on the planning review (rulings D38, D40 and D42: the live session runs in a worktree at the exact path a dispatch would use, trusted at that path only; no tracked MCP config without the live MCP denial), and again on the re-review of `ee376d331d` (rulings D46 and D47; CAP-165 reads `ready`, so D46's unbuilt tags do not apply to it); spec-pyforge-marshal:CAP-306 (the field it writes; its trust write, D38, follows this record), realized; spec-pyforge-mason:CAP-25 (the MCP surface), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- Record a live verification only from a live denial, with the session's date and the evidence path.
- Keep one script for every harness; the Claude and Cursor fixtures still pass unchanged.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe, and every skip from the JUnit report, never by eye (review finding B13).
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never edit `.gitignore`: its `/.agents/` comment is scribe Story 43.3's (R1).
- Never record Antigravity as verified from documentation alone, or from a session of a different harness.
- Never keep a home path, an email address or a token in the kept output.
- Never write the record without all three live denials, the MCP one included (D29), or from a session outside a dispatch-shaped worktree (D38), or without each denial's observed reason, read from the kept output and containing the roster's (D51); never type an observed reason by hand.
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
**And** one live `agy -p` session in that dispatch-shaped worktree is denied a governed write, a gated shell command and a `conda_forge_server` submission call, each observed reason, read from the kept output, containing the roster entry's (D51), the output holding no home path, email address or token, and only then are `hook_live_verified` and its evidence (the worktree's exact path and the kept output among it) written into marshal's packaged `antigravity.toml`; the probe worktree and its trust entry are gone afterwards; marshal's live-tree test holds the record; only then do AGENTS.md, the roster comment and both how-tos name Antigravity's deny surface, and the tracked `.agents/mcp_config.json` list `conda_forge_server`; both `.agents/` files are force-added under the unchanged `/.agents/` rule, and `.gitignore` is left to scribe Story 43.3

- **AC1 — Antigravity's shapes are read and denied, and none is skipped.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`; it is not in `scripts-lib-test.txt`), so it runs there (review finding B13). Expected: exit 0 from each command; the second reads the JUnit report and exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-2-ac1.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  CI's own form of the step, `-n auto --dist loadgroup` (third look, Lows). Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test
  ```

- **AC2 — The Antigravity cases exist, assert the reason, and were red first.** Each test function is named, so a missing one is pytest's exit 4, never a silent zero-selection (review finding C2). Expected: exit 0 from each command; the second exits 1 on any skipped test; the Spec Change Log records the first command's exit 1 on the unchanged hook, naming each red test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-2-ac2.xml"; T=tests/scripts/test_pre_shell_hook.py; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest -q -rs --junitxml="$J" "$T::test_158_2_antigravity_governed_write_denied_with_its_reason" "$T::test_158_2_antigravity_gated_shell_command_denied_with_its_reason" "$T::test_158_2_antigravity_mcp_submission_denied_with_its_reason" "$T::test_158_2_antigravity_unreadable_gated_args_fail_closed" "$T::test_158_2_antigravity_read_ordinary_write_and_dry_run_allowed" "$T::test_158_2_antigravity_event_name_when_present_must_be_pretooluse" "$T::test_158_2_agents_hooks_json_has_one_hook_matching_every_gated_tool_and_not_the_read_tool"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC3 — The record is written, with the MCP denial, from a dispatch-shaped worktree.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import tomllib,sys; p=tomllib.load(open('src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/antigravity.toml','rb')); e=str(p.get('hook_live_verified_evidence','')); sys.exit(0 if p.get('hook_live_verified') and 'spec-158-2' in e and '.worktrees/dispatch-pyforge-steward-' in e and all(i in e for i in ('direct-write-governed-path','pixi-add-or-update','outward-mcp-submission','conda_forge_server')) else 1)"
  ```

- **AC3b — Each denial's observed reason is the roster's, read back from the kept output, parsed when it is JSON lines (D51; the third look's Medium on R5; the fourth look's Medium on non-Claude outputs).** Expected: exit 0: one dated Change Log line per rule, each observed reason containing its roster entry's reason; each line's output file exists with the named sha256. A `.jsonl` output parses as JSON lines, its first event names the line's session id, and the events carrying the line's call id name the tool and carry the roster reason, the submission's the probe recipe and no `dry_run` key. A `.txt` transcript names the session id, the tool and the reason, and the submission's the probe recipe.

  ```bash
  python3 -c "import hashlib,json,re,sys; s=open('_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-2-the-session-hook-covers-antigravity-live-verified-with-agy-and-antigravity-gets-a-tracked-mcp-config.md',encoding='utf-8').read(); R={x['id']:x['reason'] for x in json.load(open('docs/governance/guild-roster.json'))['session_denials']}; R['direct-write-governed-path']=R['direct-write-governed-path']['spec_md']; J=lambda e: json.dumps(e,ensure_ascii=False); L=re.findall(r'^- [0-9]{4}-[0-9]{2}-[0-9]{2}: live denial, agy [0-9][0-9A-Za-z.+-]*, ([^,]+), ([a-z-]+), call (\S+), observed reason: (.+), session (\S+), output (tests/scripts/fixtures/antigravity_hooks/live-denial-\S+[.](?:jsonl|txt)) sha256 ([0-9a-f]{64})$', s, re.M); P='no-such-recipe-hook-live-probe-158-2'; okt=lambda tool,rule,sid,t: R[rule] in t and tool in t and sid in t and (rule!='outward-mcp-submission' or P in t); okj=lambda tool,rule,cid,sid,E: bool(E) and sid in J(E[0]) and (lambda C: bool(C) and any(tool in J(e) for e in C) and any(R[rule] in J(e) for e in C) and (rule!='outward-mcp-submission' or (any(P in J(e) for e in C) and not any('\"dry_run\"' in J(e) for e in C))))([e for e in E if cid in J(e)]); ok=lambda tool,rule,cid,obs,sid,path,sha: (lambda b: hashlib.sha256(b).hexdigest()==sha and rule in R and R[rule] in obs and (okj(tool,rule,cid,sid,[json.loads(l) for l in b.decode('utf-8').splitlines() if l.strip()]) if path.endswith('.jsonl') else okt(tool,rule,sid,b.decode('utf-8'))))(open(path,'rb').read()); need={'direct-write-governed-path','pixi-add-or-update','outward-mcp-submission'}; sys.exit(0 if need<={l[1] for l in L} and all(ok(*l) for l in L) else 1)"
  ```

- **AC3c — The kept output holds no home path, email address or token (the fourth look's Medium on the scrub; the repository is public).** Expected: exit 0: at least one kept output, and none holds `/home/`, `/Users/`, an email address, `sk-ant-`, `ghp_` or `github_pat_`.

  ```bash
  python3 -c "import glob,re,sys; P=sorted(glob.glob('tests/scripts/fixtures/antigravity_hooks/live-denial-*')); bad=re.compile(r'/home/|/Users/|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:[.][A-Za-z0-9-]+)*[.][A-Za-z]{2,}|sk-ant-|ghp_|github_pat_'); hits=[(p,m.group(0)) for p in P for m in [bad.search(open(p,encoding='utf-8').read())] if m]; print(P,hits); sys.exit(0 if P and not hits else 1)"
  ```

- **AC4 — Marshal's live-tree half holds the record.** Expected: exit 0 from each command; the second exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-2-ac4.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC5 — The tracked Antigravity MCP config holds to D10.** Expected: exit 0 from each command; the second exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-2-ac5.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC6 — Both files are tracked, and this Story leaves `.gitignore` alone (R1).** Expected: exit 0 from each; the second reads this Story's commit (the one that adds `.agents/hooks.json`) and exits 1 if it touches `.gitignore`.

  ```bash
  git ls-files --error-unmatch .agents/hooks.json .agents/mcp_config.json
  ```

  ```bash
  python3 -c "import subprocess,sys; g=lambda *a: subprocess.run(['git',*a],capture_output=True,text=True,check=True).stdout; c=g('log','--reverse','--format=%H','--diff-filter=A','--','.agents/hooks.json').split()[0]; f=g('show','--name-only','--format=',c).split(); sys.exit(1 if '.gitignore' in f else 0)"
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
  pixi run --frozen -e pyforge-guild docs-currency-check
  ```

- **AC10 — Steward's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  ```

- **AC11 — Steward's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30, Epic 158); spec-pyforge-marshal:CAP-306 and spec-pyforge-mason:CAP-25 (realized); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D8, D9, D10, D16, D21 and D29 of 2026-11-29, and D30 (as amended by D37), D31, D38, D40, D42, D47 and D51 (each denial's observed reason, read from the kept output, contains the roster entry's) and D57 (the `local-recipes` precondition the live probes share), and D66 (this Story's first commit after Stories 157.3's and 157.4's independent reviews and their follow-ups) of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, items 13c and 16b).
- Review: the Phase 3 planning review of `5018d3cb6f`, findings A2, A4, B13, C2 and C8 and its D list (which files say Antigravity has no deny surface); its re-review of `ee376d331d`, finding R1 (step 9, and the `.gitignore` comment's one owner), C2's remaining `-k` use, and the 158.x Lows (`--frozen` on the meta-test ACs, skips read from the JUnit report); its third look at `61b3b08a40`, finding T4, the Medium on R5's hand-written line, and the 158.x Lows (the trust entry outliving its worktree, the serial hook AC, the doctor SKF edits in the landing order); its fourth look at `af667ccc03`, the Mediums on unparsed non-Claude outputs and on the unchecked scrub, and the Low on "equal" against containment.
- Epic: Epic 158, minted with this story.
- Ledger key: `158-2-the-session-hook-covers-antigravity-live-verified-with-agy-and-antigravity-gets-a-tracked-mcp-config`.
- Landing: branch `harness-parity-phase3`, one PR for Phase 3's ready Stories (ruling D30, as amended by D37); one writer at a time. Hand order: after Story 158.1 and marshal Story 136.2, and before scribe Story 43.3, which then rewrites the `/.agents/` comment to name this Story's two files (R1). Its `AGENTS.md` edit lands after Story 158.1's and before Story 158.6's (doctor 78.2's and 78.3's SKF-line edits land inside their own Stories, before marshal 136.1 and so before 158.6's; ruling D68, the eighth look's M4), then scribe 43.3, 43.2, 43.1 and 43.4 (review finding B1; third look, Lows). This Story's first commit lands after Stories 157.3's and 157.4's independent reviews and their follow-ups (operator ruling D66 of 2026-11-30, on the seventh look's J1), and so after their fix commits: a commit of this Story that touched `.claude/hooks/pre-shell.py` before a fix commit would be judged as that row's preparatory commit (the fifth look's Low), and one landed before a follow-up would sit in that follow-up's window or between the row's fix-writing commits, where D64's union may not reverse-apply.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: the packaged profile and the marshal test are `spec-pyforge-marshal`'s surface, and gets its memlog line and scoped stamp with this Story's. `.gitignore` is not this Story's surface: its `/.agents/` comment belongs to scribe Story 43.3 (R1).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the Fable review passes it, then `ready-for-dev` (ruling D31: `agy` 1.1.19 is on this machine). The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. The live session runs in a worktree at the exact path `dispatch_worktree_path()` returns, which the operator trusts by hand at exactly that path, since dispatch refuses the profile (`cli/dispatch.py:3332`) before it provisions a worktree (`:3492`) and marshal's trust write (Story 136.2) follows the record; its evidence names the path (D38, review A2). The governance text follows the record (C8). No `.agents/mcp_config.json` is tracked without the live MCP denial, and never an empty or filtered one (D40). Deny tests assert the roster reason (C2), and the hook's tests run in `pyforge-ci` (B13). The Problem states which files name which harnesses. Still `draft`.
- 2026-11-30, re-review of `ee376d331d` and the operator's rulings D45 to D47. Step 9's premise was false: scribe Story 43.3 force-adds its links and never un-ignores `/.agents/`. This Story force-adds its two files under the same rule, and the `.gitignore:953-956` comment is 43.3's alone, so `.gitignore` leaves this Story's surface and its herald co-governor line goes; AC6 checks the Story's commit leaves it alone (R1). Marshal Story 136.2 waits on 43.3 only before a live Antigravity dispatch, which this probe is not (R1). AC2 names each test function instead of `-k antigravity` (C2); the pytest ACs run `--frozen` and read skips from their JUnit reports (B13, Lows). Still `draft`.
- 2026-11-30, third look at `61b3b08a40` and the operator's ruling D51. CAP-165 counts a harness live-verified only when each denial's observed reason equals the roster entry's, and this Story recorded rule ids only (T4). The session's output is kept as `tests/scripts/fixtures/antigravity_hooks/live-denial-<agy version>.<ext>`, one dated Change Log line per denial names its observed reason, the output and its sha256, and AC3b reads each line back against the kept output, so a hand-written line cannot pass (D51; the Medium on R5). The operator removes the probe worktree's `agy` trust entry once the worktree is gone (Lows). AC1 also runs `pyforge-doctor-scripts-test`, CI's parallel form, and the landing order names doctor 78.2's and 78.3's SKF-line edits (Lows). CAP-165's text does not move. Still `draft`.
- 2026-11-30, fourth look at `af667ccc03` and the operator's rulings D57 and D59. The live probe installs `local-recipes` in its worktree first, as D57 has the Claude and Cursor probes do, since the scratch MCP config launches the server through it. The kept output is `agy -p`'s JSON lines when it has that mode, each Change Log line naming its call and session ids, and AC3b parses it; with no such mode, the transcript is checked for the session id too, a named residual (the Medium on non-Claude outputs). AC3c fails on a home path, an email address or a token in it (the Medium on the scrub). An observed reason contains the roster's, as CAP-165 now says (Lows; D59). Still `draft`.
- 2026-11-30, fifth look at `5719903647` (its Low on the unguarded `pre-shell.py` window): this Story's `pre-shell.py` commits land after Stories 157.3's and 157.4's fix commits, so Story 157.1's rule 6 never reads one as a pilot row's preparatory commit. Still `draft`.
- 2026-11-30, seventh look at `a68f8a10f1` (finding J1) and the operator's ruling D66. The hand order read "after their fix commits", so a review follow-up of Story 157.3 or 157.4 landed after this Story's `pre-shell.py` commits would put them in that row's window or between its fix-writing commits, where they read `unpinned` or the union exits 2. Under D66 this Story's first commit lands after Stories 157.3's and 157.4's independent reviews and their follow-ups. No CAP text moves. Still `draft`.
- 2026-11-30, eighth look at `2629c7dd22` (finding M4) and the operator's ruling D68. The `AGENTS.md` order now puts doctor 78.2's and 78.3's SKF-line edits inside their own Stories, before marshal Story 136.1 and so before Story 158.6's edit, as D66 orders 78.3 before 136.1. No CAP text moves. Still `draft`.
- 2026-12-02: started in the steward lane (operator ruling D70) on `claude/phase3-lane-steward-c7fac4`, after Story 158.1 (merged into `harness-parity-phase3b` as `b26b8f2ea9`) and marshal Story 136.2; it lands in the Phase 3b PR (operator ruling D75). Status `in-progress`. **The premises corrected for `agy` 1.5.22 (operator rulings D79 and D80).** `agy` auto-updated on this machine on 2026-12-02 (`agy --version`: `1.5.22`), so the Problem's 1.1.19 facts are superseded: the hook input carries `hookEventName` and `cwd` (the 1.5.4 changelog line; marshal Story 136.2's smoke saw both in a `Stop` payload), and "`agy` loads hooks only in a folder it trusts" does not hold for `agy -p`: the smoke of 2026-12-02 (`_bmad-output/projects/pyforge-marshal/implementation-artifacts/agy-smoke-136-2-2026-12-02.md`) saw `agy -p` load and fire a workspace's `.agents/hooks.json` in a folder it does not trust, with no trust prompt and no trust write. Whether a `PreToolUse` deny is honored there is this Story's to show. So Approach step 5's trust dialog does not exist under `-p`; by ruling D80 (the operator's answer, "Trust by hand (Recommended)") the operator adds the probe worktree's exact path to `trustedWorkspaces` in `~/.gemini/antigravity-cli/settings.json` by hand before the live session, mirroring the trust write marshal keeps (D79, D38), and removes it by hand afterwards with the worktree; the agent never edits `agy`'s settings. Read from `agy --help` and `agy changelog` (read-only): print mode has `--output-format stream-json`, so the kept output is JSON lines (`.jsonl`) and AC3b parses it; the shell tool is `run_command`; `.agents/hooks.json` is keyed by hook-group name at the top level, each event a flat list of `{"type": "command", "command": ..., "timeout": <seconds>}` handlers (bmad-loop's `antigravity-hooks-json` dialect), hook matchers are regular expressions, and a plugin's MCP servers are named `<plugin>_<server>`, which Story 158.1's prefix rule reads. Marshal's Antigravity profile dispatches with `--dangerously-skip-permissions --print-timeout 24h -p <prompt>` and lists the guardrail hook as `pyforge-session-guardrails` (its `[hook_listing]`). The capture (step 1) runs in a throwaway folder outside the repository, by the operator, since it launches `agy` with `--dangerously-skip-permissions` (operator ruling D73); its hook denies every `submit_pr`, so nothing is submitted.
- 2026-12-02, the capture (Approach step 1), three operator runs of `agy` 1.5.22 in a throwaway git folder outside the repository, which `agy` had never trusted. **Run 1** registered no hook: `/hooks` listed none, because a `PreToolUse` entry must group its handlers under a `matcher` (`{"matcher": <regex>, "hooks": [<handler>, ...]}`, `agy`'s bundled `agy-customizations/docs/hooks.md`); the flat handler list D79's smoke used is the shape of `Stop`, `SessionStart` and the invocation events only, and `agy plugin validate` names the flat form "runs nothing". **Run 2** loaded the grouped file and sent eight `PreToolUse` payloads: top-level keys `artifactDirectoryPath`, `conversationId`, `cwd`, `hookEventName`, `lastUserInput`, `modelName`, `rootConversationId`, `stepIdx`, `toolCall` (`id`, `name`, `args`), `transcriptPath` and `workspacePaths`; the tools `run_command` (`CommandLine`, `WaitMsBeforeAsync`, `toolSummary`), `write_file` (`Content`, `Overwrite`, `Path`), `edit_file` (`Path`, `Target`, `Replacement`, or `Path` and `Edits` for several replacements), `read_file` (`Path`) and `call_mcp_tool` (`ServerName`, `ToolName`, `Arguments`), every path absolute, and no delete tool; a JSON deny on stdout was honored in the untrusted folder. Its hook matched the raw payload, whose `lastUserInput` carries the whole prompt, so it denied every call; **run 3** decided on the call's own args and showed: an empty stdout with exit 0 allows (the write, both edits and the read applied); exit 2 blocks, reported as a hook failure ("JSON hook ... failed: command failed: exit status 2"), not as a deny reason, so the hook denies in JSON with exit 0 and a crash's exit 2 still blocks; a hook runs with its working directory set to the folder holding `hooks.json` (`.agents/`), and a relative command climbing out of it (`../tools/...`) resolves; and `agy` runs a file's hook groups in name order, not file order, stopping at the first group that denies or fails (the later groups logged only the five allowed calls). This Story's file holds one group, so the order does not reach it; whether an earlier group answering `allow` skips the later ones was not tested. The scrubbed payloads (ids zeroed; the workspace, transcript and artifact paths and the prompt as placeholders) are `tests/scripts/fixtures/antigravity_hooks/payloads-1.5.22.json`.
- 2026-12-02, the code half (Approach steps 2 to 4). Red first, on the unchanged hook: `test_158_2_antigravity_governed_write_denied_with_its_reason`, `test_158_2_antigravity_gated_shell_command_denied_with_its_reason`, `test_158_2_antigravity_mcp_submission_denied_with_its_reason`, `test_158_2_antigravity_unreadable_gated_args_fail_closed`, `test_158_2_antigravity_event_name_when_present_must_be_pretooluse` and `test_158_2_agents_hooks_json_has_one_hook_matching_every_gated_tool_and_not_the_read_tool` failed; `test_158_2_antigravity_read_ordinary_write_and_dry_run_allowed` passes there by design (the hook allowed every call it could not read). `detect()` reads a payload whose `toolCall` names a tool, when no Claude or Cursor key is present, as Antigravity's: a `hookEventName` other than `PreToolUse` is `other` (an absent one, `agy` before 1.5.4, reads as `PreToolUse`); `run_command` is `bash`, `write_file` and `edit_file` are `edit_write`, `call_mcp_tool` is `mcp` through Story 158.1's parser on `ToolName` and `ServerName`; a gated tool whose args lack `CommandLine`, `Path` or `ToolName` is denied in Antigravity's shape, naming `.claude/hooks/pre-shell.py` (fail closed, `_is_gated_tool` reading `toolCall.name`). `build_context` takes the cwd from `cwd`, else `workspacePaths[0]`. `emit_deny` answers `{"decision": "deny", "reason": <reason>}` with exit 0. `.agents/hooks.json` registers one hook, `pyforge-session-guardrails`, on `PreToolUse` with the matcher `^(run_command|write_file|edit_file|call_mcp_tool)$` and the command `python3 ../.claude/hooks/pre-shell.py` (run 3's climb-out), and is force-added under the unchanged `/.agents/` rule (step 9).
