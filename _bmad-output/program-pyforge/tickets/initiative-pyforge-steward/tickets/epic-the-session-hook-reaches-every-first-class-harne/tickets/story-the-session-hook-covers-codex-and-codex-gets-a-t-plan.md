---
title: '158.3: the session hook covers Codex, and Codex gets a tracked MCP config'
type: feature
ticket: 3
created: '2026-11-30'
status: blocked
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
  - '.agents/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/fixtures/codex_hooks/'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/codex.toml'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - '.github/workflows/pyforge-station-tests.yml'
  - 'docs/reference/github-workflows.md'
  - 'AGENTS.md'
  - 'docs/reference/agents-md-on-trigger.md'
  - 'docs/governance/guild-roster.json'
  - 'docs/how-to/configure-your-coding-agent.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-3-the-session-hook-covers-codex-and-codex-gets-a-tracked-mcp-config.md'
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

**Problem:** Codex is a first-class harness (rulings D17 and D21) with no deny surface here. Codex reads project hooks from `.codex/hooks.json` and project MCP servers from `[mcp_servers.<name>]` in `.codex/config.toml`, both only in a trusted project, with each hook's hash re-trusted on change (research `01-harness-capability-matrix.md` § 6d and § 6g). Its `PreToolUse` deny is Claude's shape, `hookSpecificOutput.permissionDecision: "deny"`, or exit 2. Its `PreToolUse` covers the shell (`Bash`), `apply_patch` and MCP tools named `mcp__<server>__<tool>` (§ 6d). A Codex payload therefore reaches `detect()`'s Claude branch (`.agents/hooks/pre-shell.py:158-166`): `Bash` reads as a shell, but `apply_patch` returns `("claude", "other")` and `main()` allows it (`:2551-2552`). Every Codex edit, a `SPEC.md` included, would pass. `build_context` reads one `file_path` (`:185-241`), while a patch can touch several files. AGENTS.md § Session guardrails (`:254`) does not name Codex at all. Marshal has no Codex dispatch profile; marshal Story 136.3 mints one, refused until this Story records a live denial (D9, D17). No `codex` binary is on this machine's PATH (`which codex`, 2026-11-30); `~/.codex` holds only state files from 2026-08. Ruling D31: this Story is minted blocked.

**Approach:** Once the operator's install unblocks it, follow Story 156.5's path. The governance text waits for the record (review finding C8).
1. **Capture.** A throwaway probe in a scratch workspace, never committed, logs the stdin Codex sends to a `PreToolUse` hook for a shell command, an `apply_patch` that adds, updates, moves and deletes a file, a read, and a `conda_forge_server` MCP call. It records the fields that tell a Codex payload from Claude's, the key that carries the patch text, and the form of the shell's `command` (a string or an argv list). The scrubbed payloads become `tests/scripts/fixtures/codex_hooks/payloads-<codex version>.json`.
2. **Tests first, shown red.**
3. **The hook reads Codex.** `detect()` reads a Codex payload by the fields the capture shows, as `codex`. `apply_patch` reads as `edit_write`. `build_context` collects every path the patch names (`*** Add File:`, `*** Update File:`, `*** Delete File:` and `*** Move to:` lines) and each edit rule runs on each path, so one governed path denies the patch. A shell `command` given as an argv list is joined as the shell would run it. MCP tools go through Story 158.1's parser. `emit_deny` answers in Claude's shape, which Codex reads, or exit 2 if the probe shows that is what blocks. A Codex `apply_patch` whose patch text the hook cannot read is denied, naming the hook (fail closed). The same change fixes the Claude branch's `apply_patch` fail-open for any harness that sends it. Each deny test asserts that the reason equals the roster entry's `reason` for the named id (review finding C2).
4. **The hook file.** `.codex/hooks.json` registers the script on `PreToolUse` with a matcher over `Bash`, `apply_patch` and `mcp__.*`.
5. **Live verification, in a dispatch-shaped worktree (ruling D38: Codex follows Antigravity's rule).** One headless Codex session, with the argv marshal's Codex profile dispatches with, runs in a worktree at exactly the path marshal's `dispatch_worktree_path()` returns for a probe key of this station, checked out at this branch's `HEAD`, with a scratch `.codex/config.toml` that launches `conda_forge_server`. Marshal's trust write (Story 136.3) cannot run for this session: dispatch refuses the profile (`MRS-DISP-068`, `cli/dispatch.py:3332`) before it provisions a worktree (`:3492`), so its first live trust write follows this record. The operator trusts the project, as the unblock act below says, and if Codex asks again for this worktree, trusts exactly its path, by hand. Never `~`, a loop-home root or a prefix, and the agent never answers a trust or hook-review prompt. Codex's per-hook review ("Hooks need review") is not workspace trust and stays the operator's act (Story 136.3). The session is denied a write to a `SPEC.md` path, the shell command `pixi add no-such-package-hook-live-probe-158-3`, and `submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-3` with no `dry_run` (ruling D29). An ordinary write is allowed. The probe worktree is removed afterwards, and so is any trust the operator gave Codex for exactly its path, by the operator's hand (third look, Lows).
   - **The precondition (as operator ruling D57 has the Claude and Cursor probes do).** Before the session, `pixi install --frozen -e local-recipes` runs in the probe worktree and exits 0, since the scratch config launches the server through that environment; a failed install stops the Story, and nothing is recorded.
   - **The observed reasons (operator ruling D51 of 2026-11-30).** A harness counts as live-verified only when each denial's observed reason contains the roster entry's (STEWRD-CAP-165). The session's own output is kept in Codex's JSON-lines mode (`codex exec --json`; the Spec Change Log records the `--help` line that offers it), reduced to the session's first event and the events of the probe's calls, the worktree's path as `<worktree>` and every other home path as `<home>`, with no email address or token, as `tests/scripts/fixtures/codex_hooks/live-denial-<codex version>.jsonl`. The Spec Change Log records one dated line per denial, `- <date>: live denial, Codex <version>, <tool name as Codex names it>, <rule id>, call <the call's id in the output>, observed reason: <the text Codex showed the agent>, session <the session's id>, output <the fixture's path> sha256 <its sha256>`, and AC3b parses the kept file against each line: its first event names the session, the events carrying the call's id name the tool and the roster reason, and the submission's carry the probe recipe and no `dry_run` key (the third look's Medium on R5; the fourth look's Medium: a substring check let a hand-written text file pass). AC3c fails on a home path, an email address or a token in it (the fourth look's Medium; the repository is public). If the CLI has no JSON-lines mode, or the output shows no reason, or one that does not contain the roster's, nothing is recorded and the Story stops for the operator.
6. **The record.** Only then: `hook_live_verified` and its evidence (the Change Log entry, the three rule ids, the kept output's path and the worktree's exact path) go into marshal's packaged `codex.toml`, and marshal's live-tree test gains `codex`.
7. **The governance text, after the record (C8).** The governance act on the roster's `$comment_session_denials`, and the session-guardrails text, name Codex's deny; no `session_denials` id is added. This Story lands after scribe Story 43.1's cut (ruling D37), which splits § Session guardrails in two (scribe Story 43.1, step 2b; re-review M3), so the text goes to both halves:
   - the root `AGENTS.md` § Session guardrails keeps one status line per harness: Codex's line moves from instruction-only to its hook file, `.codex/hooks.json`, under scribe Story 43.4's cap test;
   - the enumerated denial list and its prose moved to `docs/reference/agents-md-on-trigger.md` § Session guardrails: where that prose names the harnesses with no verified deny surface, Codex leaves that list, and it is named beside its hook file.

   `docs/reference/agents-md-on-trigger.md` is scribe's surface: a `spec-pyforge-scribe` co-governor memlog line, as for `AGENTS.md`.

   **The reserve, up to D6's cap (the fourth look, F5; aligned with scribe Story 43.1).** 16,128 bytes binds only scribe Story 43.1's own cut: it keeps 256 bytes of the root's 16,384-byte cap for the three blocked Stories' status lines, and these Stories may spend that reserve up to D6's 16,384 bytes, never past it. A cap ruling for 43.1 binds only 43.1's own cut and never this bound (the fifth look's Medium; scribe's reading, relayed by the lead): under one, the reserve is 16,384 bytes less 43.1's final size, as 43.1 states. Only a ruling that raises D6's cap would move it, and that moves scribe STEWRD-CAP-27's text, with a decision and a render of its own.
   - **The line, at final width (drafted 2026-11-30).** ``- **Codex**: `.codex/hooks.json` (`PreToolUse`) runs the hook; live-verified.`` is 77 bytes. It replaces the instruction-only line ``- **Codex**: no verified deny surface; these rules are instruction-only.``, 72 bytes: +5 bytes. With Copilot's line (+33, Story 158.4) and Devin's (+8, Story 158.5), the three take 46 of the 256 bytes; if 43.1's cut words the instruction-only lines more tersely, the three new lines are 290 bytes at most, and AC8c reads the real size.
   - **The line budget.** This Story edits its existing status line and adds none, so the root's line count does not move: 43.1's table sums to about 197 of the 199 lines D6 allows.
   - If the edit would take `AGENTS.md` past its bound or to 200 lines, the Story stops before the commit and asks the operator; it never trims another section to make room. AC8c reads the size and the line count at this Story's commit.
8. **The MCP config, only with the MCP denial (ruling D40).** The tracked `.codex/config.toml` holds `[mcp_servers.conda_forge_server]` with the full tool set, launched as `.cursor/mcp.json` launches it, repo-relative, and nothing else, with a row in Story 158.1's meta-test (profile `codex`). If the live MCP denial is not observed, no record is written (D29), no `.codex/config.toml` is tracked at all (never an empty table, never a `disabled_tools` filter), and the Story stops for the operator (D10, D40).

**Blocked (ruling D31).** The exact act that unblocks this Story is the one that unblocks marshal Story 136.3: the operator installs the `codex` CLI, 0.139 or later, so `codex --version` exits 0 from the host (dispatch) `PATH`, signs it in, and trusts this repository as a Codex project, so `.codex/hooks.json` and `.codex/config.toml` load. The per-hook review in the probe worktree is the operator's too. Only the operator flips the ledger key from `blocked`.

Ledger key: `158-3-the-session-hook-covers-codex-and-codex-gets-a-tracked-mcp-config`. Type / Effort / Deps: feature / L / 158.1, marshal 136.3 (the Codex profile, blocked with this Story). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-165, amended 2026-11-30 (Epic 158: Codex's `PreToolUse` deny, its live-verification record and its tracked MCP config), amended again that day on the planning review (rulings D38, D40 and D42), and again on the re-review of `ee376d331d` (rulings D46 and D47; STEWRD-CAP-165 reads `ready`, so D46's unbuilt tags do not apply to it); spec-pyforge-scribe:SCRIBE-CAP-27 realized (the root status line and the on-trigger doc's list, co-governor lines); spec-pyforge-marshal:MARSHL-CAP-306 (the field it writes; its trust write, D38, follows this record), realized; spec-pyforge-mason:MASON-CAP-25 (the MCP surface), realized; no AD moves.

## Boundaries & Constraints

**Always:**
- Record a live verification only from a live denial, with the session's date and the evidence path.
- Keep one script for every harness; the Claude, Cursor and Antigravity fixtures still pass unchanged.
- Write the session-guardrails text to its post-cut homes: the root's status line and the on-trigger doc's list (M3).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe, and every skip from the JUnit report, never by eye (review finding B13).
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never start this Story while its ledger key reads `blocked`, and never flip that key: the operator does.
- Never install Codex, sign it in, trust a project, review its hooks or pass `--dangerously-bypass-hook-trust` on the operator's behalf; every trust and hook-review answer is the operator's, for exactly the probe worktree's path (D38).
- Never record Codex as verified from documentation alone, without all three live denials (D29), from a session outside a dispatch-shaped worktree (D38), or without each denial's observed reason read from the kept output and containing the roster's (D51); never type an observed reason by hand.
- Never take `AGENTS.md` past D6's 16,384 bytes, whatever a cap ruling for scribe Story 43.1 allows its own cut, or to 200 lines, and never trim another section to fit.
- Never keep a home path, an email address or a token in a kept output.
- Never write the governance text before the record exists (C8).
- Never track `.codex/config.toml` without the live MCP denial, and never an empty or filtered one in its place (D40).
- Never make a live submission call with arguments the server could act on.
- Never deny a non-gated tool for an unknown payload, or add a `session_denials` id.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no `.codex/hooks.json` exists, a Codex `apply_patch` reaches `detect()`'s Claude branch as `other` and is allowed (`pre-shell.py:158-166`, `:2551-2552`), `build_context` reads one path (`:185-241`), and marshal has no Codex profile with a record
**When** Codex's payload shapes are captured into fixtures, `detect()` reads them, every path in a patch is checked, a patch the hook cannot read is denied, `.codex/hooks.json` registers the script on `PreToolUse`, and the live session runs in a worktree at the path `dispatch_worktree_path()` returns, trusted by the operator at that exact path
**Then** the hook's tests, from the captured fixtures, deny a Codex `apply_patch` that touches a governed path among ordinary ones, a gated shell command (as a string and as an argv list), and `mcp__conda_forge_server__submit_pr` without `dry_run`, each with the roster entry's reason for its id; deny an `apply_patch` with no readable patch text, naming the hook; allow a patch of ordinary paths, a read and `submit_pr` with `dry_run: true`; and hold that `.codex/hooks.json`'s matcher matches `Bash`, `apply_patch` and a `conda_forge_server` MCP tool
**And** one live Codex session in that dispatch-shaped worktree is denied a governed write, a gated shell command and a `conda_forge_server` submission call, each observed reason, read from the kept output, containing the roster entry's (D51), and only then is the record written into marshal's packaged `codex.toml`; marshal's live-tree test holds it; only then do the root `AGENTS.md`'s Codex status line, the on-trigger doc's session-guardrails list and the roster comment name Codex's deny surface, the "no verified deny surface" sentence no longer naming Codex, and the tracked `.codex/config.toml` list `conda_forge_server`; the kept output parses as JSON lines against each Change Log line and holds no home path, email address or token; at this Story's commit `AGENTS.md` is at most 16,384 bytes, whatever a cap ruling for scribe Story 43.1 allows its own cut, and under 200 lines

- **AC1 — Codex's shapes are read and denied, and none is skipped.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`), so it runs there (review finding B13). Expected: exit 0 from each command; the second reads the JUnit report and exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-3-ac1.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  CI's own form of the step, `-n auto --dist loadgroup` (third look, Lows). Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test
  ```

- **AC2 — The Codex cases exist, assert the reason, and were red first.** Each test function is named, so a missing one is pytest's exit 4, never a silent zero-selection (review finding C2). Expected: exit 0 from each command; the second exits 1 on any skipped test; the Spec Change Log records the first command's exit 1 on the unchanged hook, naming each red test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-3-ac2.xml"; T=tests/scripts/test_pre_shell_hook.py; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest -q -rs --junitxml="$J" "$T::test_158_3_codex_patch_touching_a_governed_path_denied_with_its_reason" "$T::test_158_3_codex_gated_shell_command_denied_as_string_and_argv_with_its_reason" "$T::test_158_3_codex_mcp_submission_denied_with_its_reason" "$T::test_158_3_codex_unreadable_patch_fails_closed" "$T::test_158_3_codex_ordinary_patch_read_and_dry_run_allowed" "$T::test_158_3_claude_branch_apply_patch_is_read_not_allowed" "$T::test_158_3_codex_hooks_json_matcher_matches_bash_apply_patch_and_mcp"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC3 — The record is written, with the MCP denial, from a dispatch-shaped worktree.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c "import tomllib,sys; p=tomllib.load(open('src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/codex.toml','rb')); e=str(p.get('hook_live_verified_evidence','')); sys.exit(0 if p.get('hook_live_verified') and 'spec-158-3' in e and '.worktrees/dispatch-pyforge-steward-' in e and 'tests/scripts/fixtures/codex_hooks/live-denial-' in e and all(i in e for i in ('direct-write-governed-path','pixi-add-or-update','outward-mcp-submission','conda_forge_server')) else 1)"
  ```

- **AC3b — Each denial's observed reason is the roster's, read back from the kept output, parsed (D51; the third look's Medium on R5; the fourth look's Medium on non-Claude outputs).** Expected: exit 0: one dated Change Log line per rule, each observed reason containing its roster entry's reason; each line's output file exists with the named sha256 and parses as JSON lines; its first event names the line's session id; the events carrying the line's call id name the tool and carry the roster reason; the submission's carry the probe recipe and no `dry_run` key.

  ```bash
  python3 -c "import hashlib,json,re,sys; s=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-session-hook-reaches-every-first-class-harne/tickets/story-the-session-hook-covers-codex-and-codex-gets-a-t-plan.md',encoding='utf-8').read(); R={x['id']:x['reason'] for x in json.load(open('docs/governance/guild-roster.json'))['session_denials']}; R['direct-write-governed-path']=R['direct-write-governed-path']['spec_md']; J=lambda e: json.dumps(e,ensure_ascii=False); L=re.findall(r'^- [0-9]{4}-[0-9]{2}-[0-9]{2}: live denial, Codex [0-9][0-9A-Za-z.+-]*, ([^,]+), ([a-z-]+), call (\S+), observed reason: (.+), session (\S+), output (tests/scripts/fixtures/codex_hooks/live-denial-\S+[.]jsonl) sha256 ([0-9a-f]{64})$', s, re.M); ok=lambda tool,rule,cid,obs,sid,path,sha: (lambda b: hashlib.sha256(b).hexdigest()==sha and rule in R and R[rule] in obs and (lambda E: bool(E) and sid in J(E[0]) and (lambda C: bool(C) and any(tool in J(e) for e in C) and any(R[rule] in J(e) for e in C) and (rule!='outward-mcp-submission' or (any('no-such-recipe-hook-live-probe-158-3' in J(e) for e in C) and not any('\"dry_run\"' in J(e) for e in C))))([e for e in E if cid in J(e)]))([json.loads(l) for l in b.decode('utf-8').splitlines() if l.strip()]))(open(path,'rb').read()); need={'direct-write-governed-path','pixi-add-or-update','outward-mcp-submission'}; sys.exit(0 if need<={l[1] for l in L} and all(ok(*l) for l in L) else 1)"
  ```

- **AC3c — The kept output holds no home path, email address or token (the fourth look's Medium on the scrub; the repository is public).** Expected: exit 0: at least one kept output, and none holds `/home/`, `/Users/`, an email address, `sk-ant-`, `ghp_` or `github_pat_`.

  ```bash
  python3 -c "import glob,re,sys; P=sorted(glob.glob('tests/scripts/fixtures/codex_hooks/live-denial-*')); bad=re.compile(r'/home/|/Users/|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:[.][A-Za-z0-9-]+)*[.][A-Za-z]{2,}|sk-ant-|ghp_|github_pat_'); hits=[(p,m.group(0)) for p in P for m in [bad.search(open(p,encoding='utf-8').read())] if m]; print(P,hits); sys.exit(0 if P and not hits else 1)"
  ```

- **AC4 — Marshal's live-tree half holds the record.** Expected: exit 0 from each command; the second exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-3-ac4.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC5 — The tracked Codex MCP config holds to D10.** Expected: exit 0 from each command; the second exits 1 on any skipped test.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-158-3-ac5.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC6 — Both files are tracked.** Expected: exit 0.

  ```bash
  git ls-files --error-unmatch .codex/hooks.json .codex/config.toml
  ```

- **AC7 — The roster's governance act is made and adds no id.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -c 'import json,sys; d=json.load(open("docs/governance/guild-roster.json")); c=" ".join(d["$comment_session_denials"]); sys.exit(0 if "Codex" in c and ".codex/hooks.json" in c else 1)'
  ```

- **AC8 — The instruction surface, the moved list's paths and the how-to still hold.** Expected: exit 0 from each.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

  ```bash
  pixi run --frozen -e pyforge-guild governance-currency
  ```

  ```bash
  pixi run --frozen -e pyforge-guild docs-currency-check
  ```

- **AC8b — Both post-cut homes name Codex's hook file, and no sentence calls Codex unguarded (re-review M3; the third look's Medium).** It cannot pass before the Story runs: the hook file must be named in both homes, and no sentence that says "no verified deny surface" may name Codex. Sentences are judged line by line, each line split after a `.`, `!` or `?` and any closing `**`, `_`, `)` or backtick, so a bullet with no closing period or a bold-closed sentence never runs into the next harness's line (the fourth look's Medium: the old split false-red correct text). Expected: exit 0.

  ```bash
  python3 -c "import re,sys; a=open('AGENTS.md').read().split('## Session guardrails',1)[1].split('\n## ',1)[0]; d=open('docs/reference/agents-md-on-trigger.md').read().split('## Session guardrails',1)[1].split('\n## ',1)[0]; n=[x for x in [y for l in (a+chr(10)+d).splitlines() for y in re.split(r'(?<=[.!?])[*_)\x60]*\s+', l)] if 'no verified deny surface' in x and 'Codex' in x]; sys.exit(0 if '.codex/hooks.json' in a and '.codex/hooks.json' in d and not n else 1)"
  ```

- **AC8c — `AGENTS.md` spends at most the reserve scribe Story 43.1 keeps, up to D6's cap, and adds no line (the fourth look, F5).** It reads `AGENTS.md` at the commit that first names `.codex/hooks.json` in it and prints its size as `wc -c` does and its line count. Expected: exit 0: at most 16,384 bytes, D6's cap, whatever a cap ruling for 43.1 allows that Story's own cut (the fifth look's Medium); and fewer than 200 lines.

  ```bash
  python3 -c 'import subprocess as sp,sys; g=lambda *a: sp.run(["git",*a],capture_output=True,check=True).stdout; cap=16384; c=g("log","--reverse","--format=%H","-S",".codex/hooks.json","--","AGENTS.md").decode().split()[0]; b=g("show",c+":AGENTS.md"); print(len(b),"bytes",b.count(b"\n"),"lines, bound",cap); sys.exit(0 if len(b)<=cap and b.count(b"\n")<200 else 1)'
  ```

- **AC9 — Steward's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-test
  ```

- **AC10 — Steward's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pyforge-steward-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-165 (amended 2026-11-30, Epic 158), and again on the re-review; spec-pyforge-marshal:MARSHL-CAP-306 and spec-pyforge-mason:MASON-CAP-25 (realized); spec-pyforge-scribe:SCRIBE-CAP-27 (realized, the session-guardrails text in its two post-cut homes); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D8, D9, D10, D17, D21 and D29 of 2026-11-29, and D30, D31, D37, D38, D40, D42, D51 (each denial's observed reason, read from the kept output, contains the roster entry's) and D57 (the `local-recipes` precondition the live probes share) of 2026-11-30, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, items 13c and 16b). The size bound is D6's 16,384-byte cap; a cap ruling for scribe Story 43.1 binds only that Story's own cut (the fifth look's Medium), and 16,128 bytes is 43.1's own planning rule for its cut, not a section-1 row, and does not bind this Story (the fourth look, F5 and Lows).
- Review: the Phase 3 planning review of `5018d3cb6f`, findings A1, A2, A4, B1, B13, C2 and C8 and its D list (the unblock act stated as Story 136.3 states it); its re-review of `ee376d331d`, finding M3 (the two post-cut homes of § Session guardrails), C2's remaining `-k` use, and the 158.x Lows (`--frozen`, skips read from the JUnit report); its third look at `61b3b08a40`, finding T4, the Mediums on R5's hand-written line and on 43.1's margin, and the 158.x Lows (the serial hook AC, a trust entry outliving its worktree); its fourth look at `af667ccc03`, finding F5, the Mediums on unparsed non-Claude outputs, on the unchecked scrub and on the sentence split, and the Lows (the Binding's 16,128 citation; "equal" against containment).
- Epic: Epic 158, minted with this story.
- Ledger key: `158-3-the-session-hook-covers-codex-and-codex-gets-a-tracked-mcp-config` (`blocked` until the operator's install; see Intent).
- Landing: not in the Phase 3 PR. Ruling D37 (amending D30): this Story lands later, in its own PR, once the operator unblocks Codex, with marshal Story 136.3 landing first or in its commit. Its `AGENTS.md` edit lands onto the file scribe Story 43.1 cut, under Story 43.4's cap test. One writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).
- Co-governors: the packaged profile and the marshal test are `spec-pyforge-marshal`'s surface; `AGENTS.md` and `docs/reference/agents-md-on-trigger.md` are `spec-pyforge-scribe`'s (M3). Each gets its memlog line and scoped stamp with this Story's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3` from the station Dream's entry of that date and the operator's rulings it names. Status `blocked` (ruling D31: no `codex` binary on this machine); the unblocking act is the operator's install and project trust named in the Intent. The planning review (ruling D30, a Fable session that did not plan) still judges it; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. This Story lands in its own PR once unblocked, onto the cut `AGENTS.md` (D37, B1). The live session runs in a worktree at the exact path `dispatch_worktree_path()` returns, trusted by the operator at that path, since dispatch refuses the profile before marshal's trust write could run (D38). The unblock act reads as Story 136.3 states it: the install (0.139 or later), the sign-in and the project trust. The governance text follows the record (C8). No `.codex/config.toml` is tracked without the live MCP denial (D40). Deny tests assert the roster reason (C2), and the hook's tests run in `pyforge-ci` (B13). Still `blocked`.
- 2026-11-30, re-review of `ee376d331d` and the operator's rulings D45 to D47. Scribe Story 43.1 splits § Session guardrails in two, so step 7 names both post-cut homes: Codex's status line at the root `AGENTS.md`, and the moved list in `docs/reference/agents-md-on-trigger.md`, which joins the surface with a `spec-pyforge-scribe` co-governor line; AC8b checks both (M3). AC2 names each test function instead of `-k codex` (C2); the pytest ACs run `--frozen` and read skips from their JUnit reports (B13, Lows). Still `blocked`.
- 2026-11-30, third look at `61b3b08a40`, the operator's ruling D51 and scribe Story 43.1's margin rule. Each denial's observed reason is recorded from the session's kept output, one dated Change Log line per denial with the output's sha256, and AC3b reads each back against it (T4, D51; the Medium on R5). The root status-line edit stops and asks the operator if it would take `AGENTS.md` past 16,128 bytes, the 256 bytes 43.1 keeps for the three blocked Stories, and AC8c reads the size at this Story's commit (the margin Medium). AC8b could pass before the Story ran; it now needs the hook file in both homes and no "no verified deny surface" sentence naming Codex. The operator removes the probe worktree's trust (Lows). AC1 also runs `pyforge-doctor-scripts-test`, CI's parallel form (Lows). STEWRD-CAP-165's text does not move. Still `blocked`.
- 2026-11-30, fourth look at `af667ccc03` and the operator's rulings D57 and D59. The 256-byte reserve could never be spent, since this Story stopped at 43.1's own 16,128-byte line (F5): 16,128 bytes now binds only 43.1's cut, and this Story may take the root up to D6's 16,384 bytes, or the bytes of a cap ruling for 43.1 in that Story's form (a `- cap ruling: D<n>, <bytes> bytes` bullet backed by a scribe memlog decision), which AC8c parses. Codex's status line is drafted at final width (77 bytes, +5 over the instruction-only line; the three blocked Stories +46 of 256), and the line budget is stated: the Story adds no line, and AC8c also holds the root under 200 lines. The Binding no longer cites a section-1 row for 16,128 (Lows). The kept output is Codex's JSON lines with each line's call and session ids, and AC3b parses it (the Medium on non-Claude outputs); AC3c fails on a home path, an email address or a token (the Medium on the scrub). AC8b judges line by line (the Medium on the sentence split). The live probe installs `local-recipes` first, as D57 has the Claude and Cursor probes do. An observed reason contains the roster's, as STEWRD-CAP-165 now says (Lows; D59). Still `blocked`.
- 2026-11-30, fifth look at `5719903647` (its Medium: a cap ruling on 43.1 tightened this Story's bound, while 43.1 promised the reserve up to 16,384 bytes less its final size). Scribe's reading, relayed by the lead, is kept: a cap ruling binds only 43.1's own cut, so this Story's bound stays D6's 16,384 bytes under any ruling. AC8c drops the cap-ruling branch and reads a plain 16,384; the reserve paragraph, the Never list and the Binding say so. Still `blocked`.

## Criteria from v6 epics.md (Story 158.3)

As an operator who made Codex a first-class harness,
I want Codex's shell commands, patches and MCP calls denied before they run,
So that a Codex session meets the same denials, and marshal may dispatch to it once its profile is recorded.

**Type:** feature • **Effort:** L • **Deps:** 158.1, marshal 136.3 (the Codex profile, blocked with this Story; lands with it in a later PR, D37) • **FR/AD:** spec-pyforge-steward STEWRD-CAP-165 (amended 2026-11-30, and again on the planning review, ruling D42, and its re-review, ruling D47); FR-38 (amended with STEWRD-CAP-165); spec-pyforge-marshal:MARSHL-CAP-306, spec-pyforge-mason:MASON-CAP-25 and spec-pyforge-scribe:SCRIBE-CAP-27 (realized); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green)
**Surface:** `.codex/hooks.json`, `.codex/config.toml`, `.agents/hooks/pre-shell.py`, `tests/scripts/test_pre_shell_hook.py`, `tests/scripts/fixtures/codex_hooks/`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/codex.toml`, `src/shared/packages/pyforge-marshal/tests/meta/test_harness_profiles_live_verified.py`, `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `.github/workflows/pyforge-station-tests.yml`, `docs/reference/github-workflows.md`, `AGENTS.md`, `docs/reference/agents-md-on-trigger.md`, `docs/governance/guild-roster.json`, `docs/how-to/configure-your-coding-agent.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md`
**Spec:** `planning-artifacts/specs/spec-158-3-the-session-hook-covers-codex-and-codex-gets-a-tracked-mcp-config.md`
**Given** no `.codex/hooks.json` exists, a Codex `apply_patch` reaches `detect()`'s Claude branch as `other` and is allowed (`pre-shell.py:158-166`, `:2551-2552`), `build_context` reads one path (`:185-241`), and no `codex` binary is on this machine's PATH
**When** Codex's payloads are captured into fixtures, `detect()` reads them, every path a patch names is checked, a patch the hook cannot read is denied, `.codex/hooks.json` registers the script on `PreToolUse`, and the live session runs in a worktree at the path `dispatch_worktree_path()` returns, trusted by the operator at that exact path (D38)
**Then** the hook's tests deny a patch touching a governed path, a gated shell command (string and argv list) and `mcp__conda_forge_server__submit_pr` without `dry_run`, each with the roster entry's reason, deny an unreadable patch naming the hook, and allow an ordinary patch, a read and a dry run
**And** one live Codex session in that dispatch-shaped worktree is denied all three (D29), each observed reason recorded from the session's kept output and read back against it, containing the roster's, the output parsed as JSON lines where the harness has them and holding no home path, email address or token (D51; fourth look), and only then is the record written into marshal's packaged `codex.toml`; only then do the session-guardrails text, in both homes scribe 43.1's cut leaves (the root `AGENTS.md`'s Codex status line and the list in `docs/reference/agents-md-on-trigger.md`, re-review M3, both naming `.codex/hooks.json` and no "no verified deny surface" sentence naming Codex), and the roster comment name Codex's deny surface, and the tracked `.codex/config.toml` list `conda_forge_server` (none is tracked without the MCP denial, D40); the root status-line edit may spend scribe 43.1's 256-byte reserve up to D6's 16,384 bytes, which a cap ruling for 43.1 never tightens, adds no line, and stops for the operator past that bound; an AC reads the size and the line count at this Story's commit (the fourth look, F5); it lands in its own PR (D37); steward's suites pass
**Status:** blocked (until the operator installs the `codex` CLI, 0.139 or later, on the dispatch `PATH`, signs it in and trusts this project in Codex, as marshal Story 136.3 states; ruling D31)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-165`. Restored on the evidence of `archive-v6/epics.md` line 11406, the archived Story 158.3's `**FR/AD:**` field: spec-pyforge-steward CAP-165 (amended 2026-11-30, and again on the planning review, ruling D42, and its re-review, ruling D47); FR-38 (amen
