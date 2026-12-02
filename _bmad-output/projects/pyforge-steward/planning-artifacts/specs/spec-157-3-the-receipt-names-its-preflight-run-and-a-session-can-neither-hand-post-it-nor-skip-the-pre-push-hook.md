---
title: '157.3: the receipt names its preflight run and a session can neither hand-post it nor skip the pre-push hook'
type: 'feature'
created: '2026-11-30'
status: 'in-review'
story: 157-3-the-receipt-names-its-preflight-run-and-a-session-can-neither-hand-post-it-nor-skip-the-pre-push-hook
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_receipt.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/'
  - 'scripts/preflight_receipt_check.py'
  - 'tests/scripts/test_preflight_receipt_check.py'
  - '.github/workflows/detectors.yml'
  - 'docs/governance/guild-roster.json'
  - '.claude/hooks/pre-shell.py'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'tests/scripts/test_session_denial_forms.py'
  - 'AGENTS.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md'
  - 'docs/how-to/run-a-deferral-burn-down.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-157-3-the-receipt-names-its-preflight-run-and-a-session-can-neither-hand-post-it-nor-skip-the-pre-push-hook.md'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The receipt proves nothing about where it came from, and two session routes around it are open (DW-steward-cursor-pilot-2026-11-30-3).
- The CI check passes any `success` status in the context `pyforge/preflight-full` (`scripts/preflight_receipt_check.py:57-60`). The posted description is free text, "a full pr-preflight passed on this commit (N lanes)" (`preflight_receipt.py:120`), and names no run.
- The session hook allows every `gh api` write on this repository (`pre-shell.py:2163-2166`), so a hand POST of that status passes it. The audit dry-probed it on 2026-11-30: not denied.
- `git push --no-verify` passes the hook too: no matcher reads it (`pre-shell.py:2422-2444`). The pre-push hook journals only `PYFORGE_PREFLIGHT_SKIP=1` (`scripts/pre_push_preflight.sh:7-15`), so a push that skips the hook leaves no line in `.steward/preflight-skips.log`.
- `receipt post` posts any record file it finds: `post_recorded` (`preflight_receipt.py:158-173`) checks only that `<sha>.json` exists, so a hand-written record earns a valid-looking receipt (planning review of 2026-11-30, finding C3).

**Approach:** Tests first, each shown red on the unchanged code.
1. **The receipt names its run, and only a real run posts it.** `record` (`preflight_receipt.py:101-106`) stores `run_id`, the `run_id` of the journal's last record that `after_run` already reads (`preflight_receipt.py:202-207`; a run's record `preflight.py:2250-2281`, a reuse's `:1814-1829`). `_post` (`:114-122`) writes the description in one fixed shape: `pr-preflight full run <run_id> head <40-hex sha> lanes <n> proved <k> unjudged <m>`, where `proved` and `unjudged` are Story 157.2's counts, read from the lane's report under the run's id (`unjudged` is ruling D41's count of hunks the lane did not judge). The longest form, with three-digit counts, is 138 characters; a test pins it at 140 or fewer, GitHub's limit. `post_recorded` (`:158-173`) refuses, exit 2, and posts nothing, unless the record's `run_id` names a record of `.steward/preflight-runs.jsonl` that is green (`verdict` `ok`), full (`mode` `full`), on that `sha` (`head_sha`), and shows the lane `preflight-prove-rows` `ok` (a run's `lanes`) or covered (a reuse's `lanes_covered`). A record without `run_id` (one of the 2026-11-29 shape) is refused the same way; the message names the full preflight to re-run. The detached waiter `on_green_full_run` spawns (`:139-153`) is given the repository root, so it reads the journal of the run that recorded it, never the waiter's own working directory.
   - **The record names its worktree (third look, Lows).** Records live machine-wide under `~/.cache/pyforge-preflight-tmp/receipts/` (`RECEIPTS_RELATIVE`, `preflight_receipt.py:39`, `:74`), while each worktree keeps its own `.steward/preflight-runs.jsonl` and lane reports. So `record` also stores `repo_root`, the absolute path of the worktree whose run recorded it, and `post_recorded` reads that worktree's journal and its `.steward/preflight/prove-rows/<run_id>.json`, never the caller's. A `receipt post` run from another worktree then judges a genuine record against the journal that wrote it, and a record whose `repo_root` journal is gone (its worktree removed) is refused, exit 2, naming the full preflight to re-run.
   - **Said, not built (re-review M10).** A session can still append a green full line to `.steward/preflight-runs.jsonl`, write a matching record and run `receipt post`: those are local files, and no hook guards them. That route stays instruction-only. CAP-165's instruction-only list, CAP-159 and the how-to name it beside the `curl` route, so the check is never read as proof against a hand-written journal.
2. **The CI check validates the shape.** `_has_receipt` passes only a `success` status of the context whose description matches `^pr-preflight full run <uuid4> head <40 hex> lanes <1 or more> proved <0 or more> unjudged <0 or more>$` and whose `head` is the pull request's head SHA. A `success` status of the context that fails the shape prints a `::warning::` quoting it, and does not count; the step waits on to its bound. The script stays stdlib-only. **What it proves, said plainly in the script's docstring and the how-to:** the shape is no secret, and CI cannot read the local journal. It stops an agent's hand-made status, a receipt of the old shape, and a description copied from another commit. A person holding a token that can post statuses can still type a valid one, and so can a `curl` or a script that calls the statuses API with a token: those routes stay instruction-only. The gate targets agents; the hook's denial below is the other half.
3. **A hand-posted status is a denial: `preflight-receipt-hand-post`.** It denies a `gh api` write (any method or field form `_gh_api_is_write` reads, `pre-shell.py:1977-1995`) to `repos/<this repository>/statuses/<sha>`: this checkout's slug (`_this_forge_slug`, `pre-shell.py:2338-2346`) or gh's `{owner}/{repo}` placeholders. It denies whatever the context, since a body can come from `--input`; the receipt is the only status this repository's sessions post. It allows a GET of a status, and `pyforge steward preflight receipt post --sha <sha>`, the sanctioned poster, whose `gh` runs inside steward's process (`preflight_receipt.py:52-57`), never in a session's shell.
4. **A push that skips the pre-push hook is a denial: `git-push-skips-pre-push-hook`.** It denies a `git push` given `--no-verify` or an abbreviation git accepts (`--no-veri` and longer; `--no-ve` is ambiguous with `--no-verbose`). It also denies a push given `-c core.hooksPath=<x>` or `--config-env core.hooksPath=<x>` on git's own command line, or `core.hooksPath` through git's environment, set before the command or through `env` (`GIT_CONFIG_COUNT` with a `GIT_CONFIG_KEY_<n>` naming it, or `GIT_CONFIG_PARAMETERS` naming it) (finding C4). The key is read case-insensitively, as git reads a section and key name, so `-c CORE.HOOKSPATH=<x>` is the same override (re-review, 157.x Lows). It also denies a push run with `GIT_CONFIG_GLOBAL` or `GIT_CONFIG_SYSTEM` set (before the command or through `env`): the file either names can set `core.hooksPath`, and the hook does not read it (same Lows). It also denies one with pre-commit's `SKIP` (an assignment before the command, or through `env`) naming `pre-push-preflight` (`.pre-commit-config.yaml:28-34`). It allows `PYFORGE_PREFLIGHT_SKIP=1 git push origin <branch>`, the one journaled opt-out, and `git commit --no-verify`, which this denial does not cover. Denied, not allowed and journaled: the hook has no journaling posture, and the journaled opt-out already exists, so the denial's reason routes every skip to it. **Said, not built:** a `core.hooksPath` persisted in git config by an earlier command, and `pre-commit uninstall -t pre-push`, stay instruction-only; the how-to names both.
5. **The roster entries (a governance act on `session_denials`).** Each has its `trigger` and its `reason`, landed with its matcher in one commit; the hook's run-time assertion (`pre-shell.py:2447-2479`) holds.
   - **Their place in `MATCHERS` (third look, Lows).** The first match wins (`pre-shell.py:2557`), and `git push --no-verify origin main` matches two denials once Story 157.4 lands. `git-push-skips-pre-push-hook` sits after `unreachable-ref-deletion` and before `outward-git-push`, so a deletion keeps its own reason; `preflight-receipt-hand-post` sits before `outward-github-write`. Story 157.4 puts `git-push-to-main` between `unreachable-ref-deletion` and `git-push-skips-pre-push-hook`, so `git push --no-verify origin main` reads `git-push-to-main`'s reason (no push writes `main`, whatever its hooks), and 157.4's test holds it; this Story adds no test that 157.4 would have to invert. Each backticked span in a reason must classify under `tests/scripts/test_session_denial_forms.py:81-107`. A span that begins with an assignment (`PYFORGE_PREFLIGHT_SKIP=1 git push`), a bare config key, a denial id, or `pyforge/preflight-full` is unclassified, so those stay unquoted. Proposed reasons:
   - `preflight-receipt-hand-post`: "The pyforge/preflight-full receipt is posted only by a full preflight that passed: run `pixi run -e pyforge-guild pr-preflight` with PYFORGE_PREFLIGHT_SCOPE=full on a clean tree, and post a recorded receipt with `pyforge steward preflight receipt post --sha <sha>`. Never post a commit status on this repository by hand (`gh api repos/<owner>/<repo>/statuses/<sha>`)."
   - `git-push-skips-pre-push-hook`: "Every push runs the pre-push preflight, and its one opt-out is journaled: set PYFORGE_PREFLIGHT_SKIP=1 with a PYFORGE_PREFLIGHT_SKIP_REASON for `git push`. Never `--no-verify`, a core.hooksPath override (on git's command line, through GIT_CONFIG_* variables, or in a file GIT_CONFIG_GLOBAL or GIT_CONFIG_SYSTEM names) or pre-commit's SKIP: they leave no line in .steward/preflight-skips.log."
   - Two existing reasons stop saying every write to this repository stays allowed (review, D list). `outward-git-push`'s last sentence names its exception: "Local paths and `git push origin` to rxm7706/local-recipes stay allowed, except a push that skips the pre-push hook (git-push-skips-pre-push-hook); unresolvable remotes: run `git remote -v`." `outward-github-write`'s names its own: "Reads and writes aimed at rxm7706/local-recipes stay allowed, except a commit status (preflight-receipt-hand-post); gh api graphql stays instruction-only (AGENTS.md)." Story 157.4 adds its exceptions to both.
6. **The counts.** `session_denials` goes from 21 ids to 23: twenty rules and the three steward denials. `AGENTS.md:227` ("Eighteen of this file's own rules") reads "Twenty", and its list gains "a hand-posted `pyforge/preflight-full` commit status, a `git push` that skips the pre-push hook". `AGENTS.md:255` ("these eighteen rules") reads twenty. The roster's `$comment_session_denials` (`guild-roster.json:372`, "the eighteen rules") and the hook's docstring name no count: each points to the list itself, so neither can drift again. The docstring's count is in two places, `pre-shell.py:6-7`: "the seventeen" and the parenthesis "(the seventeenth is the writer lock's chain-write denial, steward Story 121.4)", both stale since Story 155.5, and both go; AC6 reads ordinals too (re-review, 157.x Lows). Scribe Story 43.1 drops `AGENTS.md`'s count, and nothing else carries one.

`contract.md`'s `receipt post` row and the burn-down how-to's receipt section name the shape, the refusal of a record no green full run wrote, the two denials, and the routes that stay instruction-only (a `curl` or script that posts a status, a green journal line and a record written by hand, a persisted `core.hooksPath`, `pre-commit uninstall -t pre-push`). DW-steward-cursor-pilot-2026-11-30-3 is resolved `fixed:` naming a test node for each judged hunk of its fix commit; the hook's and the check's tests live under `tests/scripts/`, which `prove-row` judges since Story 157.1. Every judged hunk of this Story's source files reads `pinned`, or `name-error` and covered (its `used_by` reaching a `pinned` hunk; D45 as amended by D55). **The node shape, file by file (the third look's Medium on D45's ACs):**
- `.claude/hooks/pre-shell.py`: the hook run as a subprocess, its JSON payload on stdin; each node asserts first that the child left no traceback on stderr, with `crash: <its last line>` (D49). A new matcher function is a name `MATCHERS` lists from another hunk, so it reads `name-error`, its `used_by` naming the `MATCHERS` hunk, which must read `pinned`.
- `scripts/preflight_receipt_check.py`: through its `main_with` (`:97`), in-process with a fake `gh`. It has no catch-all, so a missing name raises in the test, and Story 157.1's rule 4 reads that exception line as it reads a crash.
- `preflight_receipt.py`: through steward's `main(["preflight", "receipt", ...])`, asserting first that `main` did not return 70.
- Every other new name, a helper or a constant, goes in the hunk that uses it wherever its file allows.

Ledger key: `157-3-the-receipt-names-its-preflight-run-and-a-session-can-neither-hand-post-it-nor-skip-the-pre-push-hook`. Type / Effort / Deps: feature / M / 157.2 (its first commit after Story 157.2's independent review and its follow-ups, operator ruling D66); its `detectors.yml` commits and doctor Stories 78.2's and 78.3's are ordered under D66, whichever makes its first `detectors.yml` commit first (operator ruling D68; Binding, Landing). Flag: `flag-exempt: detector-or-gate` (a CI step and two hook denials).

### Living CAP citations

- spec-pyforge-steward CAP-159 (the receipt's shape and the check that reads it) and CAP-165 (the two denials; its success names no count, only "every id in `session_denials`"), each amended 2026-11-30; CAP-165 amended again that day on the planning review (ruling D42: the hook-skip env forms and the routes that stay instruction-only); CAP-159's rendered shape names the `unjudged` count since its render of that day under ruling D43; both amended again on the re-review of `ee376d331d` (rulings D46 and D47: a forged record refused and the hand-written journal route named instruction-only; the hooksPath key read case-insensitively, and `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` denied for a push; CAP-159's clauses of 2026-11-30 marked unbuilt until their Stories land); spec-pyforge-scribe:CAP-27 realized (the `AGENTS.md` session-guardrails count, a co-governor line); no AD moves.

## Boundaries & Constraints

**Always:**
- Land the two roster entries, their matchers, the two amended reasons, the roster comment, the hook's docstring and the `AGENTS.md` count in one commit, the one AC3 and AC6 read; the hook still asserts its matchers equal the list.
- Feed the hook its JSON payload on stdin in the tests, in Claude's and in Cursor's shape; never run a refused command.
- Assert the rule, not only the exit: each deny test checks that the reason equals the roster entry's `reason` for the named id, in Claude's `hookSpecificOutput.permissionDecisionReason` and in Cursor's `agent_message` (`emit_deny`, `pre-shell.py:2487-2512`) (finding C2).
- Name each row's proof node as a new test function, never a new case of an existing parametrized list, whose new id `origin/main` lacks (finding C7).
- Write files that name `gh api` or `git push` forms with the editor tools, never a shell heredoc: the hook reads heredoc text.
- Keep `scripts/preflight_receipt_check.py` stdlib-only.
- Run both of steward's suites before each commit; read every verdict from its exit code, never through a pipe, and every skip from the JUnit report, never by eye (review finding B13).
- Reconcile the spec surface: memlog lines on `spec-pyforge-steward` and `spec-pyforge-core` (steward's `src/`), `spec-pyforge-scribe` (`AGENTS.md`) and `spec-pyforge-doctor` (the how-to), then a scoped stamp per Spec.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never deny `pyforge steward preflight receipt post`, a GET of a status, or `PYFORGE_PREFLIGHT_SKIP=1 git push`.
- Never loosen another matcher.
- Never post a status by hand to prove the step; the full preflight posts it.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the CI check passes any `success` status in the receipt's context (`scripts/preflight_receipt_check.py:57-60`), the receipt names no run (`preflight_receipt.py:120`), `receipt post` posts any record file it finds (`preflight_receipt.py:158-173`), and the session hook allows a hand POST of that status and `git push --no-verify`
**When** the receipt's description names the journal run, the head SHA, the lane count, the proved-row count and the `not-judged` hunk count in one fixed shape that the check validates against the pull request's head; `receipt post` posts only a record whose run id names a green full journal run on that SHA with the prove-rows lane ok, read from the journal of the worktree the record names; and `session_denials` gains `preflight-receipt-hand-post` and `git-push-skips-pre-push-hook` with their matchers, the second reading `core.hooksPath` on git's command line (its key in any case) and in its environment, and denying a push with `GIT_CONFIG_GLOBAL` or `GIT_CONFIG_SYSTEM` set
**Then** the check's tests pass a status of the new shape on the head and fail, at the bound, a `success` status of the old shape, a malformed run id and another commit's SHA; the steward tests show the posted description carrying the journal's `run_id`, and `receipt post` exiting 2 and posting nothing on an old-shape record and on a forged record whose run id the journal does not show green, full and on that SHA, while a genuine record posted from another worktree is judged against the journal of the worktree its `repo_root` names; the hook's tests deny each form in Claude's and Cursor's payloads, `-c CORE.HOOKSPATH=<x>` and `GIT_CONFIG_GLOBAL=<file> git push` among them, each with its roster entry's reason, and allow `pyforge steward preflight receipt post --sha <sha>`, a GET of a status, `PYFORGE_PREFLIGHT_SKIP=1 git push origin <branch>` and `git push origin <branch>`; the hook's matchers equal the 23 ids of `session_denials` at this Story's commit, the two new ids placed before `outward-git-push` and `outward-github-write`
**And** at this Story's commit `AGENTS.md` counts twenty rules (until scribe Story 43.1 drops the typed count), and the roster's comment and the hook's docstring name no count, ordinal or cardinal; `outward-git-push`'s and `outward-github-write`'s reasons name their exceptions; the hand-written journal route is named instruction-only; the receipt this branch's full preflight posts has the new shape; DW-steward-cursor-pilot-2026-11-30-3 is resolved and proved, with a hunk `pinned`, none `unpinned` and every `name-error` hunk on its source files covered by a `pinned` hunk through its `used_by` (D45 as amended by D55); steward's suites pass

- **AC1 — The two denials are real, each with its reason, and none is skipped.** CI runs this file in `pyforge-ci` (the Detectors `scripts-suite` step, `detectors.yml:126`; it is not in `scripts-lib-test.txt`), so it runs there, which also proves it stays stdlib-only. Expected: exit 0 from each command; the two checks read their JUnit reports and exit 1 on any skipped test (review finding B13); the third is CI's own form of the step, `-n auto --dist loadgroup` (third look, Lows). Red first: the new functions fail on the unchanged hook, and the Spec Change Log names each.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-157-3-ac1a.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest -q -rs --junitxml="$J" "tests/scripts/test_pre_shell_hook.py::test_157_3_receipt_hand_post_denied_with_its_reason" "tests/scripts/test_pre_shell_hook.py::test_157_3_skips_pre_push_hook_denied_with_its_reason" "tests/scripts/test_pre_shell_hook.py::test_157_3_sanctioned_receipt_and_push_forms_stay_allowed" "tests/scripts/test_pre_shell_hook.py::test_matchers_match_the_real_declared_session_denials_exactly"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-157-3-ac1b.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

  ```bash
  pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test
  ```

- **AC2 — The new reasons resolve, where CI runs the denial forms (`test_session_denial_forms.py` is in `scripts-lib-test.txt`).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild scripts-lib-test
  ```

- **AC3 — The roster holds 23 ids at this Story's commit.** It reads the roster at the commit that added `preflight-receipt-hand-post`, so it still holds once Story 157.4 adds an id (review finding B1). Expected: exit 0.

  ```bash
  python3 -c "import json,subprocess,sys; c=subprocess.run(['git','log','--reverse','--format=%H','-S','\"preflight-receipt-hand-post\"','--','docs/governance/guild-roster.json'],capture_output=True,text=True,check=True).stdout.split()[0]; d=json.loads(subprocess.run(['git','show',c+':docs/governance/guild-roster.json'],capture_output=True,text=True,check=True).stdout); ids=[r['id'] for r in d['session_denials']]; sys.exit(0 if len(ids)==23 and {'preflight-receipt-hand-post','git-push-skips-pre-push-hook'}<=set(ids) else 1)"
  ```

- **AC4 — The check judges the shape, and none of its tests is skipped.** CI runs this file in `pyforge-ci` too. Expected: exit 0 from each command; the second exits 1 on any skipped test (B13). Red first.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-157-3-ac4.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_preflight_receipt_check.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC5 — The receipt names its run, and an old or forged record is refused.** Expected: exit 0 from each command; the second exits 1 on any skipped test (B13). Red first.

  ```bash
  J="$HOME/.cache/pyforge-preflight-tmp/junit-157-3-ac5.xml"; mkdir -p "${J%/*}"
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py -q -rs --junitxml="$J"
  python3 -c "import sys,xml.etree.ElementTree as E; s=list(E.parse(sys.argv[1]).getroot().iter('testsuite')); n=sum(int(x.get('tests',0)) for x in s); k=sum(int(x.get('skipped',0)) for x in s); print(f'tests={n} skipped={k}'); sys.exit(0 if n>0 and k==0 else 1)" "$J"
  ```

- **AC6 — The counts agree at this Story's commit.** It reads `AGENTS.md`, the roster and the hook at the commit that added `preflight-receipt-hand-post` (`git show <commit>:<path>`), since Story 157.4 and scribe Story 43.1 move them later in the PR (finding B1). The count pattern takes ordinals too, so the docstring's "seventeenth" (`pre-shell.py:6-7`) is caught (re-review, 157.x Lows). Expected: exit 0.

  ```bash
  python3 -c "import json,re,subprocess,sys; g=lambda *a: subprocess.run(['git',*a],capture_output=True,text=True,check=True).stdout; c=g('log','--reverse','--format=%H','-S','\"preflight-receipt-hand-post\"','--','docs/governance/guild-roster.json').split()[0]; a=g('show',c+':AGENTS.md'); h=g('show',c+':.claude/hooks/pre-shell.py').split(chr(34)*3)[1]; m=' '.join(json.loads(g('show',c+':docs/governance/guild-roster.json'))['\$comment_session_denials']); n=r'\b(seventeen|seventeenth|eighteen|eighteenth|nineteen|nineteenth|twenty|twentieth|twenty-one|twenty-first)\b'; sys.exit(0 if 'Twenty of this file' in a and 'these twenty rules' in a and 'eighteen' not in a.lower() and not re.search(n,m.lower()) and not re.search(n,h.lower()) else 1)"
  ```

- **AC6b — The two outward reasons name their exceptions.** Expected: exit 0.

  ```bash
  python3 -c "import json,sys; d={r['id']:r for r in json.load(open('docs/governance/guild-roster.json'))['session_denials']}; sys.exit(0 if 'git-push-skips-pre-push-hook' in d['outward-git-push']['reason'] and 'preflight-receipt-hand-post' in d['outward-github-write']['reason'] else 1)"
  ```

- **AC6c — The two new ids sit where the first match gives each form its own reason (third look, Lows).** It reads the `MATCHERS` dict's key order in the hook. Expected: exit 0.

  ```bash
  python3 -c "import re,sys; t=open('.claude/hooks/pre-shell.py').read().split('MATCHERS: dict',1)[1].split('}',1)[0]; k=re.findall(r'^\s*\"([a-z0-9-]+)\":', t, re.M); i=k.index; sys.exit(0 if i('unreachable-ref-deletion')<i('git-push-skips-pre-push-hook')<i('outward-git-push') and i('preflight-receipt-hand-post')<i('outward-github-write') else 1)"
  ```

- **AC7 — The instruction surface and its paths still hold.** Expected: exit 0 each.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  pixi run -e pyforge-guild governance-currency
  ```

- **AC8 — The closure carries its evidence, its fix stands, and the row proves itself hunk by hunk (ruling D45 as amended by D55).** Expected: exit 0 each; the last reads the JSON: `pinned` present, `unpinned` absent, and every `name-error` hunk of `preflight_receipt.py`, `scripts/preflight_receipt_check.py` or `.claude/hooks/pre-shell.py` covered (a hunk of its `used_by` reads `pinned`, never through another `name-error` hunk; a new matcher's `used_by` names the `MATCHERS` hunk), as is every `prepared` hunk (D55, D58).

  ```bash
  pixi run --frozen -e pyforge-guild deferred-work-check
  pixi run --frozen -e pyforge-guild hunk-survival-check
  pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-steward-cursor-pilot-2026-11-30-3 --station steward --per-hunk --json > "$HOME/.cache/pyforge-preflight-tmp/prove-157-3-hunks.json"
  python3 -c "import json,os,sys; r=json.load(open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/prove-157-3-hunks.json'))); h=r['hunks']; v=[x['verdict'] for x in h]; key=lambda x:(x['commit'],x['file'],x['header']); by={key(x):x for x in h}; cov=lambda x: any(by.get(key(u),{}).get('verdict')=='pinned' for u in x.get('used_by',[])); src=('src/pyforge/steward/preflight_receipt.py','scripts/preflight_receipt_check.py','.claude/hooks/pre-shell.py'); ne=[x['file'] for x in h if (x.get('why')=='name-error' and x['file'].endswith(src) or x['verdict']=='prepared') and not cov(x)]; print('uncovered name-error:',ne); sys.exit(0 if r['exit_code']==0 and 'pinned' in v and 'unpinned' not in v and not ne else 1)"
  ```

- **AC9 — Steward's suites, lint and types pass.** Expected: exit 0 each.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  pixi run -e pyforge-steward pyforge-steward-live-test
  pixi run -e pyforge-guild lint-types
  ```

- **AC10 — The branch's own receipt has the new shape.** After the push of a full green preflight. Expected: the first command exits 0; the second exits 0.

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp"
  gh api "repos/rxm7706/local-recipes/commits/$(git rev-parse HEAD)/statuses" --jq '[.[]|select(.context=="pyforge/preflight-full" and .state=="success")][0].description' > "$HOME/.cache/pyforge-preflight-tmp/receipt-157-3.txt"
  python3 -c "import os,re,subprocess,sys; t=open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/receipt-157-3.txt')).read().strip(); h=subprocess.run(['git','rev-parse','HEAD'],capture_output=True,text=True,check=True).stdout.strip(); m=re.fullmatch(r'pr-preflight full run [0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12} head ([0-9a-f]{40}) lanes [1-9][0-9]* proved [0-9]+ unjudged [0-9]+', t); sys.exit(0 if m and m.group(1)==h and len(t)<=140 else 1)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-159 and CAP-165 (each amended 2026-11-30; CAP-165 again on the planning review); FR-32 (← CAP-159) and FR-38 (← CAP-165) gain dated clauses; spec-pyforge-scribe:CAP-27 realized; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry for Phase 3 of harness parity (the Cursor pilot's four steward gate gaps).
- Rows: closes DW-steward-cursor-pilot-2026-11-30-3.
- Audit: warden `spec-38-1-the-cursor-pilot-s-four-warden-fixes.md` § Audit, finding S3; the Phase 3 planning review of `5018d3cb6f`, findings B1, B13, C2, C3, C4, C7 and its D list (the run record's lines, the two outward reasons, the roster comment's count, the scratch directory); its re-review of `ee376d331d`, finding M10 and the 157.x Lows (`-c CORE.HOOKSPATH`, `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM`, "seventeenth", skips read from the JUnit report, the text that said CAP-159 was not re-rendered); its third look at `61b3b08a40`, finding T2, the Medium on D45's ACs for `scripts/preflight_receipt_check.py` helpers, and the Lows (the `MATCHERS` place of the two ids, records stored machine-wide while journals live per worktree, the serial hook AC, the doctor SKF edits in the landing order).
- Rulings: D3 (the receipt), D8 (the hook's coverage), D30 (as amended by D37), D31, D41 (the `unjudged` count in the receipt), D42 (CAP-165's render), D43 (CAP-159's render), D45 (the `--per-hunk` AC asserts the JSON), D46 (CAP-159's clauses of 2026-11-30 read unbuilt until their Stories land), D47 (the re-review's fixes and their render), D49 (a crash through the entry point is read through Story 157.1's rule 4, each node asserting no crash first), D53 (the third look's render), D54 (D49's "unjudged" read through the missing-name rule), D55 (amends D45: a covered `name-error` hunk is allowed on a Story's named source files), D66 (each row-fixing Story's independent review, and its follow-ups, land before any dependent Story's first commit), D68 (the chain approved for implementation once the eighth look's M1 to M4 land; this Story and doctor Stories 78.2 and 78.3 ordered on `detectors.yml`, M2; doctor's SKF-line edits inside their own Stories, M4). The two new `session_denials` ids and the two amended reasons are a governance act; the operator's approval of the Phase 3 planning commit is that act.
- Epic: Epic 157.
- Ledger key: `157-3-the-receipt-names-its-preflight-run-and-a-session-can-neither-hand-post-it-nor-skip-the-pre-push-hook`.
- Landing: the Phase 3 branch, one PR (D30, as amended by D37). `AGENTS.md` order inside the PR (review finding B1): this story, then 157.4, then steward 158.1, 158.2 and 158.6, with doctor 78.2's and 78.3's SKF-line edits inside their own Stories, before marshal 136.1 and so before 158.6's (ruling D68, the eighth look's M4), then scribe 43.3, 43.2, 43.1 (the cut) and 43.4 (third look, Lows). Scribe 43.1 moves the enumerated session-guardrails list to an on-trigger doc and drops the typed count, pointing at the roster's `session_denials` (planner's call of 2026-11-30). The blocked Stories 158.3 to 158.5 land later, each in its own PR, onto the cut file (D37). The counts this story writes hold until the cut, so AC3 and AC6 read this story's own commit. Doctor Story 78.1's fix commit, the PR's first commit that closes a pilot row, lands before Story 157.1's commit A, so the resolution-citation check 78.1 adds judges this Story's closure of row -3, as every steward pilot closure (re-review M18). `.claude/hooks/pre-shell.py` is hand-ordered too (the fifth look's Low, as amended by operator ruling D66 of 2026-11-30 on the seventh look's J1): Story 157.2's independent review and its follow-ups land before this Story's first commit (`preflight_receipt.py`); this Story's independent review and its follow-ups land before Story 157.4's first commit (`pre-shell.py`, the roster, `AGENTS.md`); and this Story's and Story 157.4's land before the first commit of Stories 158.1, 158.2 and 158.6. Story 157.1's rule 6 judges a commit that touches a fix commit's judged `.py` file, landed before it, as that row's preparatory commit, where a matcher change is not a pure add; and one landed after the fix commit but before a review follow-up sits in that follow-up's window or between the row's fix-writing commits, where D64's union may not reverse-apply. A late follow-up that cannot keep that order re-cites the latest row whose fix touched those lines (Story 157.1, rule 3). `.github/workflows/detectors.yml` is ordered the same way (the sixth look, relayed from doctor's fixer): doctor row DW-doctor-cursor-pilot-2026-11-30-3's `location:` names it, so a commit that touches it, is not a row's fix, and lands before doctor Story 78.2's last fix commit is judged as that row's preparatory commit, and every hunk of it that is not a pure add, this Story's `.py` hunks included, reads `unpinned`. So this Story's `detectors.yml` edit rides this Story's own fix commit, the commit that resolves DW-steward-cursor-pilot-2026-11-30-3, which rule 6 excludes from every other row's window as a row's fix. **The `detectors.yml` order (operator ruling D68 of 2026-11-30, the eighth look's M2).** Doctor Story 78.2 edits `detectors.yml:314-320` and doctor Story 78.3 adds its blocking step at `:320-322`, the same file this Story edits, and `git apply -R` reverts a row's fix-writing commits' `.yml` hunks too, needing their context lines: a follow-up of one Story landed after the other's edit can leave its row's union unable to reverse-apply (exit 2), and re-citing the row does not help, since the follow-up's own row is then the latest whose fix touched those lines. So whichever of this Story and doctor Stories 78.2 and 78.3 makes its first `detectors.yml` commit first, its independent review and its follow-ups land before the other's first `detectors.yml` commit (D66).
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date, the Cursor pilot audit (warden Story 38.1 § Audit) and the operator's rulings D30 and D31. Status `draft` until the Fable review passes it, then `ready-for-dev`; nothing is implemented.
- 2026-11-30, later: the Fable planning review of `5018d3cb6f` and the operator's rulings D37 to D42. `receipt post` posts only a record a green full journal run wrote on that SHA, and the detached waiter gets the repository root (C3); the shape carries D41's `unjudged` count; the hook-skip denial reads `core.hooksPath` through git's environment, and the routes it cannot see are named instruction-only (C4); deny tests assert the roster reason, and the ACs name their test functions (C2) and run `tests/scripts` files in `pyforge-ci`, where CI runs them (B13); proof nodes are new functions (C7); the counts ACs read this Story's commit, and the AGENTS.md order is the one list (B1); the run record's lines are `:2250-2281`; the roster comment and the hook's docstring name no count; the two outward reasons name their exceptions. Still `draft`.
- 2026-11-30, re-review of `ee376d331d` and the operator's rulings D45 to D47. The hand-written journal route (a green line and a record, then `receipt post`) is named instruction-only, in CAP-165's list, CAP-159 and the how-to (M10). The hook-skip matcher reads `core.hooksPath` case-insensitively and denies a push with `GIT_CONFIG_GLOBAL` or `GIT_CONFIG_SYSTEM` set, and its reason says so; the docstring's "seventeenth" goes with "the seventeen", and AC6 reads ordinals (Lows). The receipt's counts come from Story 157.2's lane report (M9). AC8 asserts the per-hunk JSON (D45); AC1, AC4 and AC5 read skips from their JUnit reports (B13); the Living CAP citations no longer say CAP-159 was not re-rendered (Low). The Landing says doctor Story 78.1's fix commit lands before Story 157.1's commit A, so 78.1's citation check judges every steward pilot closure (M18). Still `draft`.
- 2026-11-30, third look at `61b3b08a40` and the operator's rulings D49 and D53. Each node asserts first that its entry point did not crash (`crash: <the traceback's last line>`, T2, D49), and the Intent names the node shape file by file: the hook as a subprocess, `scripts/preflight_receipt_check.py` through `main_with`, `preflight_receipt.py` through steward's `main`. A new matcher is a name `MATCHERS` lists from another hunk, so it reads `name-error`, and AC8 asserts every `name-error` hunk is covered through its `used_by` by a `pinned` one, reading D45's no-`name-error` clause under D49 (the third look's Medium on D45's ACs; operator ruling D55 of 2026-11-30, which amends D45 to allow the covered rule). The two ids' places in `MATCHERS` are stated, and AC6c checks them; `git push --no-verify origin main` reads `git-push-to-main`'s reason once Story 157.4 lands, which tests it (Lows). A receipt record stores its `repo_root`, and `receipt post` reads that worktree's journal and lane report, since records live machine-wide and journals per worktree (Lows). AC1 also runs `pyforge-doctor-scripts-test`, CI's parallel form (Lows). The `AGENTS.md` landing order names doctor 78.2's and 78.3's SKF-line edits (Lows). Still `draft`.
- 2026-11-30, fourth look at `af667ccc03` and the operator's rulings D58 and D59. AC8's coverage check no longer passes through another `name-error` hunk, which widened D55 (Lows); it keys hunks by commit and holds every `prepared` hunk of a preparatory commit to the same rule (D58). Story 157.1's verb now exits 1 on an uncovered `name-error` hunk itself (F3). Still `draft`.
- 2026-11-30, fifth look at `5719903647` (its Low on the unguarded `pre-shell.py` window). Only `AGENTS.md` was hand-ordered, so a commit of Story 158.1, 158.2 or 158.6 that touched `pre-shell.py` before this Story's fix commit would fall into row -3's window under Story 157.1's amended rule 6 and red it; the Landing now orders `pre-shell.py` too: this Story's fix commit and Story 157.4's first. Story 157.1's `name-error` set is now D58's pure-add set (G3, D62), which this Story's AC8 reads as it stands. Still `draft`.
- 2026-11-30, sixth look at `8c4eb8103d` (an item relayed by the coordinator from doctor's fixer, under the hand-order rule of the sixth look's H1). Doctor row DW-doctor-cursor-pilot-2026-11-30-3's `location:` names `.github/workflows/detectors.yml`, which this Story edits, so a commit of this Story that touched it before doctor Story 78.2's last fix commit, and was not a row's fix, would be judged as that row's preparation and red it. The Landing now puts the `detectors.yml` edit in this Story's own fix commit, which rule 6 excludes as a row's fix; doctor states the same rule in Story 78.2 and Epic 78's boundaries. Story 157.1's sixth-look rules (a pure add's mixed case, D63; a fix of several commits, D64; N2 and N3), which this Story's AC8 reads as they stand, need no other change here. Still `draft`.
- 2026-11-30, seventh look at `a68f8a10f1` (finding J1) and the operator's ruling D66. The hand order read "after that fix commit", so a review follow-up of this Story landed after Stories 157.4, 158.1, 158.2 or 158.6 would put their `pre-shell.py` commits in row -3's window or between its fix-writing commits, where they read `unpinned` or the union exits 2. Under D66 the Landing orders by review: Story 157.2's independent review and its follow-ups before this Story's first commit; this Story's before Story 157.4's first commit; this Story's and 157.4's before the first commit of 158.1, 158.2 and 158.6; and a late follow-up re-cites the latest row whose fix touched those lines. The `detectors.yml` rule stands. Story 157.1's seventh-look rules (M-a, M-b, M-c), which this Story's AC8 reads as they stand, need no other change here. Still `draft`.
- 2026-11-30, eighth look at `2629c7dd22` (findings M2 and M4) and the operator's ruling D68. M2: this Story and doctor Story 78.2 both edit `.github/workflows/detectors.yml`, and doctor Story 78.3 adds its step beside 78.2's lines, while the `detectors.yml` rule only kept this Story's other commits off the file before 78.2's last fix commit, a follow-up re-citing row -3 excepted. A follow-up of either Story landed after the other's edit can stop its row's union from reverse-applying (exit 2), and re-citing does not help. The Landing now orders them under D66: whichever of this Story and doctor Stories 78.2 and 78.3 makes its first `detectors.yml` commit first, its independent review and its follow-ups land before the other's first `detectors.yml` commit. M4: doctor's SKF-line edits land inside their own Stories, before marshal Story 136.1 and so before Story 158.6's `AGENTS.md` edit, and the `AGENTS.md` order says so. Story 157.1's eighth-look rules (the window ends at the last fix commit, M1; a standard-library base read through its `__mro__`'s `__dict__`, Low), which this Story's AC8 reads as they stand, need no other change here. Still `draft`.
- 2026-12-02: built in the steward lane (operator ruling D70), branch `claude/phase3-lane-steward-c7fac4` cut from
  `harness-parity-phase3` at `35d9068c25`. Red first, each on the unchanged code: `test_157_3_receipt_hand_post_denied_with_its_reason`
  and `test_157_3_skips_pre_push_hook_denied_with_its_reason` failed (the roster had neither id); in
  `test_preflight_receipt_check.py`, `test_157_3_check_fails_an_old_shape_receipt_at_the_bound_and_quotes_it` and
  `test_157_3_check_fails_a_malformed_run_id_or_another_commits_sha` failed (exit 0, every `success` status counted); in
  `test_preflight_receipt.py` all six `test_157_3_*` cases failed (no `run_id` in the record, the old description, and
  `receipt post` exit 0 on an old-shape, forged or worktree-less record), with the five older cases updated to the new
  signatures. Two cases pass on the unchanged code by design and are no proof nodes: the sanctioned forms staying allowed
  (`test_157_3_sanctioned_receipt_and_push_forms_stay_allowed`) and a new-shape receipt passing the check. The waiter is
  given the repository root through the record it posts (`repo_root`), so it never reads its own working directory; no
  flag is added to `receipt post`. The hand-post matcher reads the endpoint past `gh api`'s value-taking options (`-f`,
  `-H`, `--input`, ...) and a full API URL, so `gh api -f state=success repos/...` is not read as an endpoint named
  `state=success`. Status `in-progress`.
- 2026-12-02: the lane merged `harness-parity-phase3` at `af6b3fac48`, which carries Story 157.2's review follow-up (`bfee242ad5`: under `--per-hunk` every node runs at the fixed tree and must pass there, H3; a row's nodes run one pytest per environment, each from its own directory, M3) and doctor Story 78.2 with its review follow-ups (`fd7f7a09e7`), so D66's order before this Story's first commit and D68's `detectors.yml` order are met. The closure of DW-steward-cursor-pilot-2026-11-30-3 names the ten red-first nodes, each passing at the fixed tree and none a parametrized function; they span `tests/scripts/` (`pyforge-guild`, from the repository root) and the steward package (its own environment and directory). The two by-design green cases stay out of it. The `verified:` dates of four pages whose declared sources include the roster move to this commit's day. The first real `prove-row --per-hunk` run read the pre-push block of `pre-shell.py` as `unpinned` (not a pure add: its module-level `re.compile` runs at load, Story 157.1's N3), so the `GIT_CONFIG_KEY_<n>` test is an inline `re.fullmatch` and the block is a pure add the pinned `MATCHERS` hunk uses (`name-error`, covered). Under operator ruling D75 (2026-12-02) this Story moves to the Phase 3b PR, branched from `main` after PR #2469 merges; under that ruling's merge-train rules its commits carry no generated output (the roadmap, `docs/map.yaml` stamps, spec-surface baseline stamps), which the coordinator regenerates once per merge. Status `in-review`.
- 2026-12-02, the independent review of `4c833e0e98` (`review-157-3.md` in the Phase 3 side-session notes): sent back on H1, M1 and M2; this follow-up fixes the three and re-cites DW-steward-cursor-pilot-2026-11-30-3 (Story 157.1 rule 3, D64). H1: both denials read a command past a runner (`pixi run`, `uv run`, `xargs`, `setsid`, `stdbuf`, `flock`, `ionice`, `chrt`, `taskset`, `doas`), never past any other command, so an `echo` of the words stays allowed; the push denial reads a word up to a redirect or `&` glued to it. The runners stay local to the two denials, since putting `pixi run` into `_normal_form` would change every rule. M1: the push denial reads an included config file (`include.path`, `includeIf.<condition>.path`) like `core.hooksPath`, `HOME` or `XDG_CONFIG_HOME` set like `GIT_CONFIG_GLOBAL`, and what `export`, `declare -x`, `typeset -x` or an assignment earlier on the same line sets (failing closed: an assignment counts, since a variable the shell already exports stays exported); `--attr-source <tree-ish>` joins git's value options, which tightens `outward-git-push` too. A git alias that runs a push, and a variable exported by an earlier command line, are named instruction-only (contract, how-to, a memlog entry for CAP-165). The roster's two triggers and the push denial's reason say the new forms. M2: `receipt post` refuses a record whose journal run's tree was dirty or moved (`tree` null), as `after_run` does; the contract, the how-to and the module docstring say a record is posted only when it names a run the preflight would itself have recorded, and a memlog entry corrects CAP-159's wording for the end-of-PR render (D71). Red first, on the unchanged code: the three new deny functions failed (the look-alike function passes there by design and is no proof node), and the forged-record test's new `dirty-tree` case failed (exit 0, posted). The Lows (L1, L2, L3 with H1's sibling gap in `outward-github-write`, L4's `preflight_verify.py` half, L5) became rows DW-steward-157-3-review-2026-12-02-1 to -5 under D72; L4's how-to half ("the pre-push hook journals") is fixed in the sentence M1 rewrote. Status `in-review`.
