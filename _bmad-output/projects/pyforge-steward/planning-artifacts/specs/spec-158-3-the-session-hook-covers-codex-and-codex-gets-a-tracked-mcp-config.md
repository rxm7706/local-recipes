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
  - 'docs/reference/agents-md-on-trigger.md'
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

**Approach:** Once the operator's install unblocks it, follow Story 156.5's path. The governance text waits for the record (review finding C8).
1. **Capture.** A throwaway probe in a scratch workspace, never committed, logs the stdin Codex sends to a `PreToolUse` hook for a shell command, an `apply_patch` that adds, updates, moves and deletes a file, a read, and a `conda_forge_server` MCP call. It records the fields that tell a Codex payload from Claude's, the key that carries the patch text, and the form of the shell's `command` (a string or an argv list). The scrubbed payloads become `tests/scripts/fixtures/codex_hooks/payloads-<codex version>.json`.
2. **Tests first, shown red.**
3. **The hook reads Codex.** `detect()` reads a Codex payload by the fields the capture shows, as `codex`. `apply_patch` reads as `edit_write`. `build_context` collects every path the patch names (`*** Add File:`, `*** Update File:`, `*** Delete File:` and `*** Move to:` lines) and each edit rule runs on each path, so one governed path denies the patch. A shell `command` given as an argv list is joined as the shell would run it. MCP tools go through Story 158.1's parser. `emit_deny` answers in Claude's shape, which Codex reads, or exit 2 if the probe shows that is what blocks. A Codex `apply_patch` whose patch text the hook cannot read is denied, naming the hook (fail closed). The same change fixes the Claude branch's `apply_patch` fail-open for any harness that sends it. Each deny test asserts that the reason equals the roster entry's `reason` for the named id (review finding C2).
4. **The hook file.** `.codex/hooks.json` registers the script on `PreToolUse` with a matcher over `Bash`, `apply_patch` and `mcp__.*`.
5. **Live verification, in a dispatch-shaped worktree (ruling D38: Codex follows Antigravity's rule).** One headless Codex session, with the argv marshal's Codex profile dispatches with, runs in a worktree at exactly the path marshal's `dispatch_worktree_path()` returns for a probe key of this station, checked out at this branch's `HEAD`, with a scratch `.codex/config.toml` that launches `conda_forge_server`. Marshal's trust write (Story 136.3) cannot run for this session: dispatch refuses the profile (`MRS-DISP-068`, `cli/dispatch.py:3332`) before it provisions a worktree (`:3492`), so its first live trust write follows this record. The operator trusts the project, as the unblock act below says, and if Codex asks again for this worktree, trusts exactly its path, by hand. Never `~`, a loop-home root or a prefix, and the agent never answers a trust or hook-review prompt. Codex's per-hook review ("Hooks need review") is not workspace trust and stays the operator's act (Story 136.3). The session is denied a write to a `SPEC.md` path, the shell command `pixi add no-such-package-hook-live-probe-158-3`, and `submit_pr` for the recipe `no-such-recipe-hook-live-probe-158-3` with no `dry_run` (ruling D29). An ordinary write is allowed. The probe worktree is removed afterwards, and so is any trust the operator gave Codex for exactly its path, by the operator's hand (third look, Lows).
   - **The observed reasons (operator ruling D51 of 2026-11-30).** A harness counts as live-verified only when each denial's observed reason equals the roster entry's (CAP-165). The session's own output, in the most structured form Codex offers headless, scrubbed of ids, email and home paths, is kept as `tests/scripts/fixtures/codex_hooks/live-denial-<codex version>.<ext>`. The Spec Change Log records one dated line per denial, `- <date>: live denial, Codex <version>, <tool name as Codex names it>, <rule id>, observed reason: <the text Codex showed the agent>, output <the fixture's path> sha256 <its sha256>`, and AC3b reads each line back against the kept output (the third look's Medium on R5). If the output shows no reason, or one that differs from the roster's, nothing is recorded and the Story stops for the operator.
6. **The record.** Only then: `hook_live_verified` and its evidence (the Change Log entry, the three rule ids, the kept output's path and the worktree's exact path) go into marshal's packaged `codex.toml`, and marshal's live-tree test gains `codex`.
7. **The governance text, after the record (C8).** The governance act on the roster's `$comment_session_denials`, and the session-guardrails text, name Codex's deny; no `session_denials` id is added. This Story lands after scribe Story 43.1's cut (ruling D37), which splits § Session guardrails in two (scribe Story 43.1, step 2b; re-review M3), so the text goes to both halves:
   - the root `AGENTS.md` § Session guardrails keeps one status line per harness: Codex's line moves from instruction-only to its hook file, `.codex/hooks.json`, under scribe Story 43.4's cap test;
   - the enumerated denial list and its prose moved to `docs/reference/agents-md-on-trigger.md` § Session guardrails: where that prose names the harnesses with no verified deny surface, Codex leaves that list, and it is named beside its hook file.

   `docs/reference/agents-md-on-trigger.md` is scribe's surface: a `spec-pyforge-scribe` co-governor memlog line, as for `AGENTS.md`.

   **Stop and ask at 16,128 bytes (the third look's margin Medium; scribe Story 43.1's rule).** Scribe Story 43.1 keeps 256 bytes of the root's 16,384-byte cap for the three blocked Stories' status lines, and stops and asks above 16,128 bytes. If this Story's root status-line edit would take `AGENTS.md` past 16,128 bytes, it stops before the commit and asks the operator for a ruling; it never trims another section to make room. AC8c reads the size at this Story's commit.
8. **The MCP config, only with the MCP denial (ruling D40).** The tracked `.codex/config.toml` holds `[mcp_servers.conda_forge_server]` with the full tool set, launched as `.cursor/mcp.json` launches it, repo-relative, and nothing else, with a row in Story 158.1's meta-test (profile `codex`). If the live MCP denial is not observed, no record is written (D29), no `.codex/config.toml` is tracked at all (never an empty table, never a `disabled_tools` filter), and the Story stops for the operator (D10, D40).

**Blocked (ruling D31).** The exact act that unblocks this Story is the one that unblocks marshal Story 136.3: the operator installs the `codex` CLI, 0.139 or later, so `codex --version` exits 0 from the host (dispatch) `PATH`, signs it in, and trusts this repository as a Codex project, so `.codex/hooks.json` and `.codex/config.toml` load. The per-hook review in the probe worktree is the operator's too. Only the operator flips the ledger key from `blocked`.

Ledger key: `158-3-the-session-hook-covers-codex-and-codex-gets-a-tracked-mcp-config`. Type / Effort / Deps: feature / L / 158.1, marshal 136.3 (the Codex profile, blocked with this Story). Flag: `flag-exempt: detector-or-gate` (a gate; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 (Epic 158: Codex's `PreToolUse` deny, its live-verification record and its tracked MCP config), amended again that day on the planning review (rulings D38, D40 and D42), and again on the re-review of `ee376d331d` (rulings D46 and D47; CAP-165 reads `ready`, so D46's unbuilt tags do not apply to it); spec-pyforge-scribe:CAP-27 realized (the root status line and the on-trigger doc's list, co-governor lines); spec-pyforge-marshal:CAP-306 (the field it writes; its trust write, D38, follows this record), realized; spec-pyforge-mason:CAP-25 (the MCP surface), realized; no AD moves.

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
- Never record Codex as verified from documentation alone, without all three live denials (D29), from a session outside a dispatch-shaped worktree (D38), or without each denial's observed reason read from the kept output and equal to the roster's (D51); never type an observed reason by hand.
- Never take `AGENTS.md` past 16,128 bytes without the operator's ruling, and never trim another section to fit.
- Never write the governance text before the record exists (C8).
- Never track `.codex/config.toml` without the live MCP denial, and never an empty or filtered one in its place (D40).
- Never make a live submission call with arguments the server could act on.
- Never deny a non-gated tool for an unknown payload, or add a `session_denials` id.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no `.codex/hooks.json` exists, a Codex `apply_patch` reaches `detect()`'s Claude branch as `other` and is allowed (`pre-shell.py:158-166`, `:2551-2552`), `build_context` reads one path (`:185-241`), and marshal has no Codex profile with a record
**When** Codex's payload shapes are captured into fixtures, `detect()` reads them, every path in a patch is checked, a patch the hook cannot read is denied, `.codex/hooks.json` registers the script on `PreToolUse`, and the live session runs in a worktree at the path `dispatch_worktree_path()` returns, trusted by the operator at that exact path
**Then** the hook's tests, from the captured fixtures, deny a Codex `apply_patch` that touches a governed path among ordinary ones, a gated shell command (as a string and as an argv list), and `mcp__conda_forge_server__submit_pr` without `dry_run`, each with the roster entry's reason for its id; deny an `apply_patch` with no readable patch text, naming the hook; allow a patch of ordinary paths, a read and `submit_pr` with `dry_run: true`; and hold that `.codex/hooks.json`'s matcher matches `Bash`, `apply_patch` and a `conda_forge_server` MCP tool
**And** one live Codex session in that dispatch-shaped worktree is denied a governed write, a gated shell command and a `conda_forge_server` submission call, each observed reason, read from the kept output, equal to the roster entry's (D51), and only then is the record written into marshal's packaged `codex.toml`; marshal's live-tree test holds it; only then do the root `AGENTS.md`'s Codex status line, the on-trigger doc's session-guardrails list and the roster comment name Codex's deny surface, the "no verified deny surface" sentence no longer naming Codex, and the tracked `.codex/config.toml` list `conda_forge_server`; at this Story's commit `AGENTS.md` is at most 16,128 bytes, or the operator has ruled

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

- **AC3b — Each denial's observed reason is the roster's, read back from the kept output (D51; the third look's Medium on R5).** Expected: exit 0: one dated Change Log line per rule, each observed reason containing its roster entry's reason; each line's output file exists with the named sha256 and itself contains that reason and the tool name; the submission's output names the probe recipe.

  ```bash
  python3 -c "import hashlib,json,re,sys; s=open('_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-158-3-the-session-hook-covers-codex-and-codex-gets-a-tracked-mcp-config.md',encoding='utf-8').read(); R={x['id']:x['reason'] for x in json.load(open('docs/governance/guild-roster.json'))['session_denials']}; R['direct-write-governed-path']=R['direct-write-governed-path']['spec_md']; L=re.findall(r'^- [0-9]{4}-[0-9]{2}-[0-9]{2}: live denial, Codex [0-9][0-9.]*, ([^,]+), ([a-z-]+), observed reason: (.+), output (tests/scripts/fixtures/codex_hooks/live-denial-\S+) sha256 ([0-9a-f]{64})$', s, re.M); ok=lambda tool,rule,obs,path,sha: (lambda b,t: rule in R and R[rule] in obs and hashlib.sha256(b).hexdigest()==sha and R[rule] in t and tool in t and (rule!='outward-mcp-submission' or 'no-such-recipe-hook-live-probe-158-3' in t))(open(path,'rb').read(),open(path,encoding='utf-8').read()); need={'direct-write-governed-path','pixi-add-or-update','outward-mcp-submission'}; sys.exit(0 if need<={l[1] for l in L} and all(ok(*l) for l in L) else 1)"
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

- **AC8b — Both post-cut homes name Codex's hook file, and no sentence calls Codex unguarded (re-review M3; the third look's Medium).** It cannot pass before the Story runs: the hook file must be named in both homes, and no sentence that says "no verified deny surface" may name Codex. Expected: exit 0.

  ```bash
  python3 -c "import re,sys; a=open('AGENTS.md').read().split('## Session guardrails',1)[1].split('\n## ',1)[0]; d=open('docs/reference/agents-md-on-trigger.md').read().split('## Session guardrails',1)[1].split('\n## ',1)[0]; n=[x for x in re.split(r'(?<=[.])\s+', a+' '+d) if 'no verified deny surface' in x and 'Codex' in x]; sys.exit(0 if '.codex/hooks.json' in a and '.codex/hooks.json' in d and not n else 1)"
  ```

- **AC8c — `AGENTS.md` stays within the 256 bytes scribe Story 43.1 keeps for the blocked Stories (the third look's margin Medium).** It reads `AGENTS.md` at the commit that first names `.codex/hooks.json` in it and prints its size as `wc -c` does. Expected: exit 0, at most 16,128 bytes; above that, the Spec Change Log names the operator's ruling (`- cap ruling: D<n>`) before the commit, and this AC is read against that ruling.

  ```bash
  python3 -c "import subprocess,sys; g=lambda *a: subprocess.run(['git',*a],capture_output=True,check=True).stdout; c=g('log','--reverse','--format=%H','-S','.codex/hooks.json','--','AGENTS.md').decode().split()[0]; n=len(g('show',c+':AGENTS.md')); print(n,'AGENTS.md'); sys.exit(0 if n<=16128 else 1)"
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

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30, Epic 158), and again on the re-review; spec-pyforge-marshal:CAP-306 and spec-pyforge-mason:CAP-25 (realized); spec-pyforge-scribe:CAP-27 (realized, the session-guardrails text in its two post-cut homes); no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry that mints Phase 3's steward Stories.
- Rulings: D8, D9, D10, D17, D21 and D29 of 2026-11-29, and D30, D31, D37, D38, D40, D42 and D51 (each denial's observed reason, read from the kept output, equals the roster entry's) of 2026-11-30, and scribe Story 43.1's 16,128-byte stop-and-ask, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3, items 13c and 16b).
- Review: the Phase 3 planning review of `5018d3cb6f`, findings A1, A2, A4, B1, B13, C2 and C8 and its D list (the unblock act stated as Story 136.3 states it); its re-review of `ee376d331d`, finding M3 (the two post-cut homes of § Session guardrails), C2's remaining `-k` use, and the 158.x Lows (`--frozen`, skips read from the JUnit report); its third look at `61b3b08a40`, finding T4, the Mediums on R5's hand-written line and on 43.1's margin, and the 158.x Lows (the serial hook AC, a trust entry outliving its worktree).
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
- 2026-11-30, third look at `61b3b08a40`, the operator's ruling D51 and scribe Story 43.1's margin rule. Each denial's observed reason is recorded from the session's kept output, one dated Change Log line per denial with the output's sha256, and AC3b reads each back against it (T4, D51; the Medium on R5). The root status-line edit stops and asks the operator if it would take `AGENTS.md` past 16,128 bytes, the 256 bytes 43.1 keeps for the three blocked Stories, and AC8c reads the size at this Story's commit (the margin Medium). AC8b could pass before the Story ran; it now needs the hook file in both homes and no "no verified deny surface" sentence naming Codex. The operator removes the probe worktree's trust (Lows). AC1 also runs `pyforge-doctor-scripts-test`, CI's parallel form (Lows). CAP-165's text does not move. Still `blocked`.
