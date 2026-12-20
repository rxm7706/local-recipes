---
title: '157.4: the session hook denies an API merge and a direct push to main'
type: feature
ticket: 4
created: '2026-11-30'
status: done
story: 157-4-the-session-hook-denies-an-api-merge-and-a-direct-push-to-main
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'docs/governance/guild-roster.json'
  - '.claude/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/test_session_denial_forms.py'
  - 'AGENTS.md'
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-157-4-the-session-hook-denies-an-api-merge-and-a-direct-push-to-main.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/tickets/epic-a-cursor-pilot-burns-down-four-small-warden-rows/tickets/story-the-cursor-pilot-s-four-warden-fixes-plan.md
  - docs/governance/rulesets/required-checks.json
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The ruleset `required-checks-main` lets the admin repository role bypass always (`docs/governance/rulesets/required-checks.json:4-8`, ruling D20), kept so marshal finalize's promote pushes land. The operator's token is that role. The hook denies only the `gh pr merge --admin` spelling (`pre-shell.py:1157-1163`). Two other admin routes pass it, by the audit's dry-probes of 2026-11-30 (DW-steward-cursor-pilot-2026-11-30-4):
- `gh api -X PUT repos/<repo>/pulls/<n>/merge`: `outward-github-write` allows every write on this repository (`pre-shell.py:2163-2166`).
- `git push origin HEAD:main`: `outward-git-push` allows a push to this repository (`pre-shell.py:2102-2110`), and its reason says so (`guild-roster.json:544-548`).
Nothing on the server stops either for an admin token.

**Approach:** Tests first, each shown red on the unchanged hook.
1. **`gh-pr-merge-admin` also denies the REST merge.** It matches a `gh api` call whose method is `PUT` (`_gh_api_methods`, `pre-shell.py:1962-1974`) on `repos/<this repository>/pulls/<n>/merge`: this checkout's slug (`_this_forge_slug`, `pre-shell.py:2338-2346`) or gh's `{owner}/{repo}` placeholders. It is the same rule with the same sanctioned form: a merge that skips gh's wait for green checks, as an admin token's merge does. So the id stays, and its `trigger` and `reason` name the REST form. Proposed reason: "Merge with `gh pr merge <n> --merge` once the checks are green, never `--admin` or a REST merge (`gh api -X PUT repos/<owner>/<repo>/pulls/<n>/merge`) -- either bypasses the Detectors and lint-types checks the ruleset docs/governance/rulesets/required-checks.json requires on main (ruling D20 of 2026-11-29)."
2. **A new denial, `git-push-to-main`: a write that moves `main` of this repository without a pull request.** It is a new id because `outward-git-push`'s reason allows a push to this repository, and the sanctioned form differs. It denies:
   - a `git push` whose destination resolves to this repository (`_parse_git_push_repository` and `_resolve_push_destination`, `pre-shell.py:2052-2082` and `:1807-1837`) and whose refspec writes `main`: a destination `main` or `refs/heads/main` (`HEAD:main`, `+<sha>:refs/heads/main`, a bare `main`), a glob destination that matches it, or a matching push (`:` or `+:`);
   - a push of `--all` or `--branches`;
   - a push with no refspec, or `HEAD`, while `main` is checked out, or whose configured target is `main` (`push.default` `upstream` or `tracking`, and `branch.<b>.merge` `refs/heads/main`);
   - a push with no refspec whose `push.default` is `matching`, from any branch: it pushes every branch whose name the remote also has, `main` among them. The value is read from `-c push.default=matching` on git's command line (the key in any case), from git's environment (`GIT_CONFIG_COUNT` with a `GIT_CONFIG_KEY_<n>`, or `GIT_CONFIG_PARAMETERS`), and from the repository's config, as the `upstream` case already reads it (re-review, 157.x Lows);
   - a `gh api` write to `repos/<this repository>/git/refs/heads/main` (any method but `DELETE`), to `repos/<this repository>/merges`, or to `repos/<this repository>/contents/<path>` whose fields name no other `branch` (an `--input` body names none).

   **It never shadows a deletion (re-review M11).** A deletion of `main` (`git push origin --delete main`, `-d main`, `:main`, `:refs/heads/main`, or `gh api -X DELETE .../git/refs/heads/main`) is `protected-ref-deletion`'s, whose reason names the operator (`test_protected_ref_deletion_denied`, `tests/scripts/test_pre_shell_hook.py:808-830`). So `git-push-to-main` never matches a deletion, and it sits after `protected-ref-deletion` in `MATCHERS`, since the first match wins (`pre-shell.py:2557`). A new test keeps `git push origin --delete main` and `git push origin :main` denied with `protected-ref-deletion`'s reason.

   **It comes before the hook-skip denial (third look, Lows).** `git push --no-verify origin main` matches both `git-push-to-main` and Story 157.3's `git-push-skips-pre-push-hook`. `git-push-to-main` sits after `unreachable-ref-deletion` and before `git-push-skips-pre-push-hook`, so that push reads `git-push-to-main`'s reason: no push writes `main`, with its hooks or without, and the skip's reason would only send the session to `PYFORGE_PREFLIGHT_SKIP=1`, which this denial refuses next. A new test holds it.

   It allows a push that writes nothing: `--dry-run` or `-n`, and `-h` or `--help` (review finding B5). The dry-run options are read in order and the last one wins, as git reads them, so `git push --dry-run --no-dry-run origin main` writes `main` and is denied (re-review, 157.x Lows). It allows a push of any other branch (`git push origin <branch>`, `git push origin HEAD:refs/heads/<branch>`, `git push origin main-fix`), a tag push, a push to a local path, and the `PYFORGE_PREFLIGHT_SKIP=1` pushes `test_134_2_documented_pushes_stay_allowed` pins (`tests/scripts/test_pre_shell_hook.py:2105`). Two ruled allow-tests list forms this denial changes, and the Spec Change Log records each move and why:
   - `test_134_2_allowed_forms_stay_allowed_and_the_hook_exits_cleanly` (`:2196`) lists `git push origin +:`. A forced matching push overwrites `origin/main` with the local `main`, so that form moves to this denial's deny cases.
   - `test_dw_134_2_1_a_redirection_is_not_the_push_remote` (`:2337`, DW-steward-134-2-1) lists `git push -h 2>&1`, `git push --help 2>/dev/null`, `git push --dry-run origin main > push.log 2>&1` and `git push 2>&1 origin main`. The first three stay allowed (they write nothing). `git push 2>&1 origin main` pushes `main`, so it moves to the deny cases; the test keeps its point, that a redirection is not read as the remote, through the three that stay.

   Proposed reason: "main moves only through a pull request merged with `gh pr merge <n> --merge` once its checks are green: push your branch (`git push origin <branch>`) and open the PR. Marshal finalize's promote push is the one direct writer of main, and it runs inside marshal, never from a session's shell."
3. **Marshal finalize keeps its path.** `dispatch_land` starts finalize as `sys.executable -m pyforge.marshal.dispatch_land_finalize` through its process port (`dispatch_land.py:2107-2122`). Finalize pushes to `main` with `commit_paths_onto_remote_tip` (`dispatch_land_finalize/__main__.py:421`, `:750`, `:871`; `vcs_git.py:1799`, the push argv at `:1944-1974`), a subprocess of marshal's own Python process. No session shell carries that `git push`, so no matcher sees it, and the ruleset's admin bypass still lets it land. A test pins the session side: `pixi run -e pyforge-guild python -m pyforge.marshal.dispatch_land_finalize <slug> <key> <worktree>` is allowed. `scripts/bmad-loop-worktree:22-34` already says a loop publishes "NOT by pushing to `main`".
4. **The counts and the outward reasons.** `session_denials` goes from 23 ids (after Story 157.3) to 24: twenty-one rules and the three steward denials. `AGENTS.md:227` reads "Twenty-one". Its list's "`gh pr merge --squash` or `--admin`" reads "`gh pr merge --squash`, `--admin` or a REST merge", and the list gains "a `git push` or API write that moves `main` without a pull request". `AGENTS.md:255` reads twenty-one; the roster's `$comment_session_denials` and the hook's docstring name no count (Story 157.3). `outward-git-push`'s reason adds "or moves main (git-push-to-main)" to its exception, and `outward-github-write`'s adds "a REST merge (gh-pr-merge-admin) or a write that moves main (git-push-to-main)" to its own, so neither says a write to this repository is always allowed.
5. **Said, not built (finding C4).** `git push --mirror` is already a denial (`protected-ref-deletion`, which also covers `main`). These stay instruction-only, and the burn-down how-to names each: GraphQL's `mergePullRequest`, `updateRef` and `createCommitOnBranch` (`gh api graphql` already is, AGENTS.md § Session guardrails), a `curl` or script that calls the merge or refs API, and a git config such as `remote.<name>.push`, which bypasses any command matcher. The server ruleset stays the guarantee, and for an admin token it has none: the bypass is `always`, by ruling D20.

DW-steward-cursor-pilot-2026-11-30-4 is resolved `fixed:` naming a test node for each judged hunk of its fix commit. Each node feeds the hook its JSON payload on stdin as a subprocess and asserts first that the child left no traceback on stderr, with `crash: <its last line>` (ruling D49). The new matcher function is a name `MATCHERS` lists from another hunk, so it reads `name-error`, its `used_by` naming the `MATCHERS` hunk, which must read `pinned`; every other new name goes in the hunk that uses it. So every judged hunk of `.claude/hooks/pre-shell.py` reads `pinned`, or `name-error` and covered (ruling D45 as amended by D55; the third look's Medium on D45's ACs).

Ledger key: `157-4-the-session-hook-denies-an-api-merge-and-a-direct-push-to-main`. Type / Effort / Deps: feature / M / 157.3 (its first commit after Story 157.3's independent review and its follow-ups, operator ruling D66). Flag: `flag-exempt: detector-or-gate` (two hook denials).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-165, amended 2026-11-30 (the REST merge in `gh-pr-merge-admin`, the new `git-push-to-main`, marshal finalize's path named; its success names no count, only "every id in `session_denials`"), amended again that day on the planning review (ruling D42: a push that writes nothing stays allowed; the routes that stay instruction-only), and again on the re-review of `ee376d331d` (rulings D46 and D47: a deletion of `main` stays `protected-ref-deletion`'s; `--dry-run --no-dry-run` writes; `push.default=matching` pushes `main`; STEWRD-CAP-165 reads `ready`, so D46's unbuilt tags do not apply to it); works with spec-pyforge-marshal:MARSHL-CAP-287 (MARSHL-CAP-165 co-governs it; finalize's code does not move); spec-pyforge-scribe:SCRIBE-CAP-27 realized (the `AGENTS.md` count); no AD moves.

## Boundaries & Constraints

**Always:**
- Land the roster change, its matchers, the two amended reasons and the `AGENTS.md` count in one commit, the one AC3 and AC4 read; the hook still asserts its matchers equal the list.
- Feed the hook its JSON payload on stdin in the tests, in Claude's and in Cursor's shape; never run a refused command.
- Assert the rule, not only the exit: each deny test checks that the reason equals the roster entry's `reason` for the named id, in Claude's `hookSpecificOutput.permissionDecisionReason` and in Cursor's `agent_message` (finding C2).
- Name the row's proof node as a new test function, never a new case of an existing parametrized list (finding C7).
- Write files that name `gh api` or `git push` forms with the editor tools, never a shell heredoc: the hook reads heredoc text.
- Keep every backticked span of the two reasons classifiable under `tests/scripts/test_session_denial_forms.py:81-107`.
- Place `git-push-to-main` after `protected-ref-deletion` and `unreachable-ref-deletion` and before `git-push-skips-pre-push-hook` in `MATCHERS`, and keep it from matching any deletion (M11; third look, Lows).
- Run both of steward's suites before each commit; read every verdict from its exit code, never through a pipe, and every skip from the JUnit report, never by eye (review finding B13).
- Reconcile the spec surface: a memlog line on `spec-pyforge-steward`, on `spec-pyforge-scribe` (`AGENTS.md`) and on `spec-pyforge-doctor` (the how-to), then a scoped stamp per Spec.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never change `required-checks.json`'s bypass; ruling D20 keeps it for marshal finalize.
- Never touch marshal finalize's code.
- Never loosen another matcher; never deny a push of a branch other than `main`.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the ruleset's admin bypass is `always` (`required-checks.json:4-8`), and the hook denies only the `gh pr merge --admin` spelling while `gh api -X PUT .../pulls/<n>/merge` and `git push origin HEAD:main` pass it
**When** `gh-pr-merge-admin` also matches the REST merge on this repository, and `session_denials` gains `git-push-to-main` for a push or API write that moves `main` without a pull request, placed after `protected-ref-deletion` and before `git-push-skips-pre-push-hook` and never matching a deletion, while a push that writes nothing stays allowed
**Then** the hook's tests deny, in Claude's and Cursor's payloads and each with its roster entry's reason, `gh api -X PUT repos/rxm7706/local-recipes/pulls/1/merge`, `gh api --method PUT repos/{owner}/{repo}/pulls/1/merge`, `git push origin HEAD:main`, `git push origin +HEAD:refs/heads/main`, `git -C <repo> push origin main`, `git push 2>&1 origin main`, `git push --all origin`, `git push origin +:`, a bare `git push` with `main` checked out, `git push --dry-run --no-dry-run origin main`, `git -c push.default=matching push` with branch `b` checked out, `git push --no-verify origin main` (with `git-push-to-main`'s reason, not the skip's), and `gh api -X PATCH repos/rxm7706/local-recipes/git/refs/heads/main`; keep `git push origin --delete main` and `git push origin :main` denied with `protected-ref-deletion`'s reason; and allow `gh pr merge 1 --merge`, a GET of `pulls/1/merge`, `git push --dry-run origin main > push.log 2>&1`, `git push -h 2>&1`, `git push --help 2>/dev/null`, `git push origin b`, `git push origin HEAD:refs/heads/b`, `git push origin main-fix`, the 134.2 documented pushes, and `pixi run -e pyforge-guild python -m pyforge.marshal.dispatch_land_finalize <slug> <key> <worktree>`
**And** the hook's matchers equal the 24 ids of `session_denials` at this Story's commit; at that commit `AGENTS.md` counts twenty-one rules (until scribe Story 43.1 drops the typed count) and the roster's comment names none; the two outward reasons name their exceptions; DW-steward-cursor-pilot-2026-11-30-4 is resolved and proved, with a hunk `pinned`, none `unpinned` and every `name-error` hunk on the hook covered by a `pinned` hunk through its `used_by` (D45 as amended by D55); steward's suites pass

- **AC1 — The denials are real, each with its reason, a deletion of `main` keeps its own reason, and finalize's path is open.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`), so it runs there (review finding B13). Expected: exit 0 from each command; the two checks read their JUnit reports and exit 1 on any skipped test. Red first: the new functions fail on the unchanged hook, and the Spec Change Log names each.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-157-4-ac1a.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest -q -rs --junitxml="$J" "tests/scripts/test_pre_shell_hook.py::test_157_4_rest_merge_denied_with_the_admin_reason" "tests/scripts/test_pre_shell_hook.py::test_157_4_push_to_main_forms_denied_with_its_reason" "tests/scripts/test_pre_shell_hook.py::test_157_4_negated_dry_run_and_matching_default_pushes_denied_with_its_reason" "tests/scripts/test_pre_shell_hook.py::test_157_4_deleting_main_keeps_the_protected_ref_deletion_reason" "tests/scripts/test_pre_shell_hook.py::test_157_4_a_no_verify_push_to_main_reads_the_push_to_main_reason" "tests/scripts/test_pre_shell_hook.py::test_157_4_pushes_that_write_nothing_or_another_branch_stay_allowed" "tests/scripts/test_pre_shell_hook.py::test_157_4_dispatch_land_finalize_session_command_allowed" "tests/scripts/test_pre_shell_hook.py::test_protected_ref_deletion_denied" "tests/scripts/test_pre_shell_hook.py::test_134_2_documented_pushes_stay_allowed" "tests/scripts/test_pre_shell_hook.py::test_134_2_allowed_forms_stay_allowed_and_the_hook_exits_cleanly" "tests/scripts/test_pre_shell_hook.py::test_dw_134_2_1_a_redirection_is_not_the_push_remote" "tests/scripts/test_pre_shell_hook.py::test_gh_pr_merge_admin_denied" "tests/scripts/test_pre_shell_hook.py::test_matchers_match_the_real_declared_session_denials_exactly"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-157-4-ac1b.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  CI's own form of the step, `-n auto --dist loadgroup` (third look, Lows). Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test
  ```

- **AC1b — `git-push-to-main` sits between the deletion denials and the hook-skip denial (M11; third look, Lows).** It reads the `MATCHERS` dict's key order in the hook. Expected: exit 0.

  ```bash
  python3 -c "import re,sys; t=open('.claude/hooks/pre-shell.py').read().split('MATCHERS: dict',1)[1].split('}',1)[0]; k=re.findall(r'^\s*\"([a-z0-9-]+)\":', t, re.M); i=k.index; sys.exit(0 if i('protected-ref-deletion')<i('unreachable-ref-deletion')<i('git-push-to-main')<i('git-push-skips-pre-push-hook')<i('outward-git-push') else 1)"
  ```

- **AC2 — The reasons resolve, where CI runs the denial forms (`test_session_denial_forms.py` is in `scripts-lib-test.txt`).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild scripts-lib-test
  ```

- **AC3 — The roster holds 24 ids at this Story's commit.** It reads the roster at the commit that added `git-push-to-main` (review finding B1). Expected: exit 0.

  ```bash
  python3 -c "import json,subprocess,sys; c=subprocess.run(['git','log','--reverse','--format=%H','-S','\"git-push-to-main\"','--','docs/governance/guild-roster.json'],capture_output=True,text=True,check=True).stdout.split()[0]; d=json.loads(subprocess.run(['git','show',c+':docs/governance/guild-roster.json'],capture_output=True,text=True,check=True).stdout); r={x['id']:x for x in d['session_denials']}; sys.exit(0 if len(r)==24 and 'git-push-to-main' in r and 'REST merge' in r['gh-pr-merge-admin']['reason'] and 'git-push-to-main' in r['outward-git-push']['reason'] and 'git-push-to-main' in r['outward-github-write']['reason'] else 1)"
  ```

- **AC4 — The counts agree at this Story's commit.** It reads `AGENTS.md` and the roster at the commit that added `git-push-to-main` (`git show <commit>:<path>`), since scribe Story 43.1 moves them later in the PR (finding B1). Expected: exit 0.

  ```bash
  python3 -c "import json,re,subprocess,sys; g=lambda *a: subprocess.run(['git',*a],capture_output=True,text=True,check=True).stdout; c=g('log','--reverse','--format=%H','-S','\"git-push-to-main\"','--','docs/governance/guild-roster.json').split()[0]; a=g('show',c+':AGENTS.md'); m=' '.join(json.loads(g('show',c+':docs/governance/guild-roster.json'))['\$comment_session_denials']); sys.exit(0 if 'Twenty-one of this file' in a and 'these twenty-one rules' in a and not re.search(r'\b(eighteen|nineteen|twenty|twenty-one)\b',m.lower()) else 1)"
  ```

- **AC5 — The instruction surface and its paths still hold.** Expected: exit 0 each.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  pixi run -e pyforge-guild governance-currency
  ```

- **AC6 — The closure carries its evidence, its fix stands, and the row proves itself hunk by hunk (ruling D45 as amended by D55).** Expected: exit 0 each; the last reads the JSON: `pinned` present, `unpinned` absent, and every `name-error` hunk of `.claude/hooks/pre-shell.py` covered (a hunk of its `used_by` reads `pinned`, never through another `name-error` hunk; the new matcher's `used_by` names the `MATCHERS` hunk), as is every `prepared` hunk (D55, D58).

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp"
  pixi run --frozen -e pyforge-guild deferred-work-check
  pixi run --frozen -e pyforge-guild hunk-survival-check
  pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-steward-cursor-pilot-2026-11-30-4 --station steward --per-hunk --json > "$HOME/.cache/pyforge-preflight-tmp/prove-157-4-hunks.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-157-4-hunks.json'))); h=r['hunks']; v=[x['verdict'] for x in h]; key=lambda x:(x['commit'],x['file'],x['header']); by={key(x):x for x in h}; cov=lambda x: any(by.get(key(u),{}).get('verdict')=='pinned' for u in x.get('used_by',[])); ne=[x['file'] for x in h if (x.get('why')=='name-error' and x['file'].endswith('.claude/hooks/pre-shell.py') or x['verdict']=='prepared') and not cov(x)]; print('uncovered name-error:',ne); sys.exit(0 if r['exit_code']==0 and 'pinned' in v and 'unpinned' not in v and not ne else 1)"
  ```

- **AC7 — Steward's suites, lint and types pass.** Expected: exit 0 each.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  pixi run -e pyforge-steward pyforge-steward-live-test
  pixi run -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-165 (amended 2026-11-30, and again on the planning review); FR-38 (← STEWRD-CAP-165) gains a dated clause; spec-pyforge-scribe:SCRIBE-CAP-27 realized; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry for Phase 3 of harness parity (the Cursor pilot's four steward gate gaps).
- Rows: closes DW-steward-cursor-pilot-2026-11-30-4.
- Audit: warden `spec-38-1-the-cursor-pilot-s-four-warden-fixes.md` § Audit, finding S4; the Phase 3 planning review of `5018d3cb6f`, findings B1, B5, B13, C2, C4, C7 and its D list (the two outward reasons); its re-review of `ee376d331d`, finding M11 and the 157.x Lows (`--dry-run --no-dry-run`, `-c push.default=matching` from a feature branch, skips read from the JUnit report); its third look at `61b3b08a40`, finding T2, the Medium on D45's ACs, and the Lows (`git push --no-verify origin main` matching two denials, the serial hook AC, the doctor SKF edits in the landing order).
- Rulings: D20 (the ruleset and its bypass), D30 (as amended by D37), D31, D42 (STEWRD-CAP-165's render), D45 (the `--per-hunk` AC asserts the JSON), D47 (the re-review's fixes and their render; STEWRD-CAP-165 reads `ready`, so D46 does not apply to it), D49 (each node asserts no crash first; a crash is read through Story 157.1's rule 4), D53 (the third look's render; STEWRD-CAP-165's text does not move), D54 (D49's "unjudged" read through the missing-name rule), D55 (amends D45: a covered `name-error` hunk is allowed on a Story's named source files), D66 (each row-fixing Story's independent review, and its follow-ups, land before any dependent Story's first commit). The widened matcher, the new id and the two amended reasons are a governance act on `session_denials`; the operator's approval of the Phase 3 planning commit is that act.
- Epic: Epic 157.
- Ledger key: `157-4-the-session-hook-denies-an-api-merge-and-a-direct-push-to-main`.
- Landing: the Phase 3 branch, one PR (D30, as amended by D37). `AGENTS.md` order inside the PR (review finding B1): Story 157.3, this story, then steward 158.1, 158.2 and 158.6, with doctor 78.2's and 78.3's SKF-line edits inside their own Stories, before marshal 136.1 and so before 158.6's (ruling D68, the eighth look's M4), then scribe 43.3, 43.2, 43.1 (the cut) and 43.4 (third look, Lows). Scribe 43.1 moves the enumerated session-guardrails list to an on-trigger doc and drops the typed count, pointing at the roster's `session_denials` (planner's call of 2026-11-30). The blocked Stories 158.3 to 158.5 land later, each in its own PR, onto the cut file (D37). The counts this story writes hold until the cut, so AC3 and AC4 read this story's own commit. Doctor Story 78.1's fix commit, the PR's first commit that closes a pilot row, lands before Story 157.1's commit A, so the resolution-citation check 78.1 adds judges this Story's closure of row -4, as every steward pilot closure (re-review M18). `.claude/hooks/pre-shell.py` is hand-ordered too (the fifth look's Low, as amended by operator ruling D66 of 2026-11-30 on the seventh look's J1): Story 157.3's independent review and its follow-ups land before this Story's first commit, and Story 157.3's and this Story's land before the first commit of Stories 158.1, 158.2 and 158.6. Story 157.1's rule 6 judges a commit that touches a fix commit's judged `.py` file, landed before it, as that row's preparatory commit, where a matcher change is not a pure add; and one landed after the fix commit but before a review follow-up sits in that follow-up's window or between the row's fix-writing commits, where D64's union may not reverse-apply. A late follow-up that cannot keep that order re-cites the latest row whose fix touched those lines (Story 157.1, rule 3).
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date, the Cursor pilot audit (warden Story 38.1 § Audit) and the operator's rulings D30 and D31. Status `draft` until the Fable review passes it, then `ready-for-dev`; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. A push that writes nothing (`--dry-run`, `-n`, `-h`, `--help`) stays allowed, `git push 2>&1 origin main` moves to the deny cases of `test_dw_134_2_1_a_redirection_is_not_the_push_remote` (`:2337`), and `git push origin +:` to them from `test_134_2_allowed_forms_stay_allowed_and_the_hook_exits_cleanly` (`:2196`) (B5); `git push --mirror` is named as already denied, and GraphQL, `curl` and `remote.<name>.push` routes as instruction-only (C4); deny tests assert the roster reason, AC1 names its functions and runs in `pyforge-ci` (C2, B13); the proof node is a new function (C7); AC3 and AC4 read this Story's commit (B1); the two outward reasons name their exceptions. Still `draft`.
- 2026-11-30, re-review of `ee376d331d` and the operator's rulings D45 to D47. `git-push-to-main` never matches a deletion and sits after `protected-ref-deletion`, so `git push origin --delete main` keeps the reason that names the operator, and a new test holds it (M11). The dry-run options are read last-wins, so `--dry-run --no-dry-run` is denied, and a bare push under `push.default=matching` from any branch is denied (Lows). AC6 asserts the per-hunk JSON (D45); AC1 reads skips from its JUnit reports (B13). The Landing says doctor Story 78.1's fix commit lands before Story 157.1's commit A, so 78.1's citation check judges every steward pilot closure (M18). Still `draft`.
- 2026-11-30, third look at `61b3b08a40` and the operator's rulings D49 and D53. `git-push-to-main` sits after `unreachable-ref-deletion` and before Story 157.3's `git-push-skips-pre-push-hook`, so `git push --no-verify origin main` reads `git-push-to-main`'s reason; a new test holds it and AC1b checks the order (Lows). Each node asserts first that the hook left no traceback (T2, D49); the new matcher reads `name-error` with the `MATCHERS` hunk in its `used_by`, and AC6 asserts every `name-error` hunk is covered by a `pinned` one, reading D45's no-`name-error` clause under D49 (the third look's Medium on D45's ACs; operator ruling D55 of 2026-11-30, which amends D45 to allow the covered rule). AC1 also runs `pyforge-doctor-scripts-test`, CI's parallel form, and the `AGENTS.md` landing order names doctor 78.2's and 78.3's SKF-line edits (Lows). STEWRD-CAP-165's text does not move. Still `draft`.
- 2026-11-30, fourth look at `af667ccc03` and the operator's rulings D58 and D59. AC6's coverage check no longer passes through another `name-error` hunk, which widened D55 (Lows); it keys hunks by commit and holds every `prepared` hunk of a preparatory commit to the same rule (D58). Story 157.1's verb now exits 1 on an uncovered `name-error` hunk itself (F3). Still `draft`.
- 2026-11-30, fifth look at `5719903647` (its Low on the unguarded `pre-shell.py` window). Only `AGENTS.md` was hand-ordered, so a commit of Story 158.1, 158.2 or 158.6 that touched `pre-shell.py` before this Story's fix commit would fall into row -4's window under Story 157.1's amended rule 6 and red it; the Landing now orders `pre-shell.py` too: Story 157.3's fix commit and this Story's first. Story 157.1's `name-error` set is now D58's pure-add set (G3, D62), which this Story's AC6 reads as it stands. Still `draft`.
- 2026-11-30, seventh look at `a68f8a10f1` (finding J1) and the operator's ruling D66. The hand order read "after that fix commit", so a review follow-up of this Story landed after Stories 158.1, 158.2 or 158.6 would put their `pre-shell.py` commits in row -4's window or between its fix-writing commits, where they read `unpinned` or the union exits 2. Under D66 the Landing orders by review: Story 157.3's independent review and its follow-ups before this Story's first commit; 157.3's and this Story's before the first commit of 158.1, 158.2 and 158.6; and a late follow-up re-cites the latest row whose fix touched those lines. Story 157.1's seventh-look rules (M-a, M-b, M-c), which this Story's AC6 reads as they stand, need no other change here. Still `draft`.
- 2026-11-30, eighth look at `2629c7dd22` (finding M4) and the operator's ruling D68. The `AGENTS.md` order now puts doctor 78.2's and 78.3's SKF-line edits inside their own Stories, before marshal Story 136.1 and so before Story 158.6's edit, as D66 orders 78.3 before 136.1. No CAP text moves. Still `draft`.
- 2026-12-02: built in the steward lane (operator ruling D70) on `claude/phase3-lane-steward-c7fac4`, after Story 157.3's fix (`4c833e0e98`) and its review follow-up (`68dbfa2f03`), so D66's order holds; it lands in the Phase 3b PR (operator ruling D75), its commit carrying no generated output. Status `in-progress` while building. Red first, on the unchanged hook: `test_157_4_rest_merge_denied_with_the_admin_reason`, `test_157_4_push_to_main_forms_denied_with_its_reason`, `test_157_4_negated_dry_run_and_matching_default_pushes_denied_with_its_reason`, `test_157_4_a_no_verify_push_to_main_reads_the_push_to_main_reason` and `test_157_4_an_xargs_push_reads_only_the_refspec_its_line_shows` failed (the roster had no `git-push-to-main`; the REST merge was allowed). Three functions pass there by design and are no proof nodes: the deletion guard, the allowed forms and finalize's session command. `git push origin +:` moved from `test_134_2_allowed_forms_stay_allowed_and_the_hook_exits_cleanly`, and `git push 2>&1 origin main` from `test_dw_134_2_1_a_redirection_is_not_the_push_remote`, into the deny cases, as the Approach says. Story 157.3's independent review found its denials failed open behind a runner (`pixi run`, `setsid`, ...) and with a redirect or `&` glued to a word, so this Story reads its own forms the same way before its first commit: `_git_invocation` takes off assignments, prefix commands and the runners Story 157.3's `_past_runners` knows, adding what the line exported earlier (157.3's `_exported`), and the push reader reads each word up to a glued redirect (157.3's `_bare`); the REST merge and the `gh api` writes are read past a runner too. With no refspec on the line, a `remote.<name>.push` or `branch.<name>.merge` given with `-c` or through `GIT_CONFIG_*` variables is read as git reads it (`_line_config`, which `push.default` now reads through as well); a persisted one stays instruction-only. A push `xargs` runs takes its remote or refspec from its input, so with no refspec on the line it is never guessed to write `main` (the Never list: never deny a push of a branch other than `main`); a new function holds that, and the how-to names the route instruction-only. No module-level call is added (Story 157.1's N3: the push options' cluster pattern is an inline `re.fullmatch`), so the new block reads as a pure add the pinned `MATCHERS` hunk uses. Status `in-review`.
- 2026-12-02, the independent review of `73e2597304` (`review-157-4.md` in the Phase 3 side-session notes): sent back on H1 and M1 to M6; this follow-up fixes them and re-cites DW-steward-cursor-pilot-2026-11-30-4 (Story 157.1 rule 3, D64). H1: the Approach's premise that `--mirror` is already denied held only for a remote named `origin`; `git-push-to-main` now reads `--mirror` like `--all` for any name or URL of this repository, and a command-line `remote.<name>.mirror`, while `protected-ref-deletion` keeps `--mirror origin`. M1 and M2: the push's words are read by `_push_words` as git reads them (an option's value is never an option, the positional repository wins over `--repo`, `-o` takes the rest of its cluster or the next word, `--` ends the options), a unique prefix of a long option or of its `--no-` form is that option (`_push_long_option`), and `heads/main` is `main`. M3: the REST merge, `git-push-to-main` and Story 157.3's two receipt denials read an `eval`'s words and the body of a function the line defines again (`_reread`), and `conda`, `mamba` and `micromamba run` join the runners; reading `eval` in the shared `normalised_subcommands` would tighten every rule, so it stays with these four. M4: a line's `url.<base>.insteadOf` or `pushInsteadOf` whose base is this repository makes a path or another URL count as this repository. M5: `_gh_api_write_endpoint` drops a query string or fragment, which GitHub routes alike. M6: `git push --tags` with no refspec pushes only tags and stays allowed, and `--dry` is `--dry-run`. Red first: the four new deny functions and the new allow function failed at `73e2597304`; at the union's base (`68dbfa2f03`) the four deny functions fail and the allow function passes, so it is no proof node. The Lows became rows DW-steward-157-4-review-2026-12-02-1 to -6 under D72; L5's `_RUNNERS` comment, a line this follow-up rewrote, is corrected here. A memlog entry carries STEWRD-CAP-165's mirror sentence for the Phase 3b render. Status `in-review`.

## Criteria from v6 epics.md (Story 157.4)

As an operator whose token bypasses the required checks for marshal finalize's sake,
I want a session denied every other route that moves `main` past those checks,
So that the bypass serves marshal finalize alone.

**Type:** feature • **Effort:** M • **Deps:** 157.3 (its first commit after 157.3's independent review and its follow-ups, D66) • **FR/AD:** spec-pyforge-steward STEWRD-CAP-165 (amended 2026-11-30, and again on the planning review, ruling D42, and its re-review, ruling D47); FR-38 (amended with STEWRD-CAP-165); spec-pyforge-scribe:SCRIBE-CAP-27 (realized, the `AGENTS.md` count); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (two hook denials)
**Surface:** `docs/governance/guild-roster.json`, `.claude/hooks/pre-shell.py`, `tests/scripts/test_pre_shell_hook.py`, `tests/scripts/test_session_denial_forms.py`, `AGENTS.md`, `docs/how-to/run-a-deferral-burn-down.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-157-4-the-session-hook-denies-an-api-merge-and-a-direct-push-to-main.md`
**Given** the ruleset's admin bypass is `always` (`required-checks.json:4-8`), and the hook denies only the `gh pr merge --admin` spelling while `gh api -X PUT .../pulls/<n>/merge` and `git push origin HEAD:main` pass it
**When** `gh-pr-merge-admin` also matches the REST merge on this repository, and `session_denials` gains `git-push-to-main` for a push or API write that moves `main` without a pull request, placed after `protected-ref-deletion` and before `git-push-skips-pre-push-hook` (third look, Lows) and never matching a deletion, while a push that writes nothing stays allowed
**Then** the hook's tests, in the suite and in CI's parallel form (`pyforge-doctor-scripts-test`), deny, in Claude's and Cursor's payloads and each with its roster entry's reason, the REST merge, `git push origin HEAD:main`, `git push origin +HEAD:refs/heads/main`, `git -C <repo> push origin main`, `git push 2>&1 origin main`, `git push --all origin`, `git push origin +:`, a bare `git push` with `main` checked out, `git push --dry-run --no-dry-run origin main`, a bare push under `push.default=matching` from another branch, `git push --no-verify origin main` (with `git-push-to-main`'s reason) and `gh api -X PATCH .../git/refs/heads/main`; keep `git push origin --delete main` and `git push origin :main` denied with `protected-ref-deletion`'s reason (re-review M11); and allow `gh pr merge 1 --merge`, `git push --dry-run origin main`, `git push --help`, `git push origin b`, `git push origin main-fix`, the 134.2 documented pushes, and the session command that starts marshal finalize
**And** the hook's matchers equal the 24 ids of `session_denials` at this Story's commit; at that commit `AGENTS.md` counts twenty-one rules (until scribe Story 43.1 drops the typed count) and the roster's comment names none; the two outward reasons name their exceptions; GraphQL, `curl` and `remote.<name>.push` routes are named instruction-only; DW-steward-cursor-pilot-2026-11-30-4 is resolved and proved, each node asserting no crash first (D49), with a hunk `pinned`, none `unpinned` and every `name-error` hunk on the hook covered through its `used_by` (D45 as amended by D55); steward's suites pass
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-CAP-165`. Restored on the evidence of `archive-v6/epics.md` line 11339, the archived Story 157.4's `**FR/AD:**` field: spec-pyforge-steward CAP-165 (amended 2026-11-30, and again on the planning review, ruling D42, and its re-review, ruling D47); FR-38 (amen
