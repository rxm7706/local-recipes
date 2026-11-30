---
title: '157.4: the session hook denies an API merge and a direct push to main'
type: 'feature'
created: '2026-11-30'
status: 'draft'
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
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md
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
   - a `gh api` write to `repos/<this repository>/git/refs/heads/main`, to `repos/<this repository>/merges`, or to `repos/<this repository>/contents/<path>` whose fields name no other `branch` (an `--input` body names none).
   It allows a push of any other branch (`git push origin <branch>`, `git push origin HEAD:refs/heads/<branch>`, `git push origin main-fix`), a tag push, a push to a local path, and the `PYFORGE_PREFLIGHT_SKIP=1` pushes `test_134_2_documented_pushes_stay_allowed` pins. The 134.2 test lists `git push origin +:` among forms that stay allowed. A forced matching push overwrites `origin/main` with the local `main`, so that form moves to this denial's deny cases, and the Spec Change Log records why. Proposed reason: "main moves only through a pull request merged with `gh pr merge <n> --merge` once its checks are green: push your branch (`git push origin <branch>`) and open the PR. Marshal finalize's promote push is the one direct writer of main, and it runs inside marshal, never from a session's shell."
3. **Marshal finalize keeps its path.** `dispatch_land` starts finalize as `sys.executable -m pyforge.marshal.dispatch_land_finalize` through its process port (`dispatch_land.py:2107-2122`). Finalize pushes to `main` with `commit_paths_onto_remote_tip` (`dispatch_land_finalize/__main__.py:421`, `:750`, `:871`; `vcs_git.py:1799`, the push argv at `:1944-1974`), a subprocess of marshal's own Python process. No session shell carries that `git push`, so no matcher sees it, and the ruleset's admin bypass still lets it land. A test pins the session side: `pixi run -e pyforge-guild python -m pyforge.marshal.dispatch_land_finalize <slug> <key> <worktree>` is allowed. `scripts/bmad-loop-worktree:22-34` already says a loop publishes "NOT by pushing to `main`".
4. **The counts.** `session_denials` goes from 23 ids (after Story 157.3) to 24: twenty-one rules and the three steward denials. `AGENTS.md:227` reads "Twenty-one". Its list's "`gh pr merge --squash` or `--admin`" reads "`gh pr merge --squash`, `--admin` or a REST merge", and the list gains "a `git push` or API write that moves `main` without a pull request". `AGENTS.md:255` and the roster's `$comment_session_denials` read twenty-one.
5. **Said, not built.** A GraphQL `mergePullRequest` stays instruction-only (`gh api graphql` already is, AGENTS.md § Session guardrails). A git config such as `remote.origin.push` bypasses any command matcher, so the server ruleset stays the guarantee, and for an admin token it has none: the bypass is `always`, by ruling D20. The burn-down how-to says both.

DW-steward-cursor-pilot-2026-11-30-4 is resolved `fixed:` naming a test node for each judged hunk of its fix commit.

Ledger key: `157-4-the-session-hook-denies-an-api-merge-and-a-direct-push-to-main`. Type / Effort / Deps: feature / M / 157.3. Flag: `flag-exempt: detector-or-gate` (two hook denials).

### Living CAP citations

- spec-pyforge-steward CAP-165, amended 2026-11-30 (the REST merge in `gh-pr-merge-admin`, the new `git-push-to-main`, marshal finalize's path named; its success names no count, only "every id in `session_denials`"); works with spec-pyforge-marshal:CAP-287 (CAP-165 co-governs it; finalize's code does not move); spec-pyforge-scribe:CAP-27 realized (the `AGENTS.md` count); no AD moves.

## Boundaries & Constraints

**Always:**
- Land the roster change and its matchers in one commit; the hook still asserts its matchers equal the list.
- Feed the hook its JSON payload on stdin in the tests, in Claude's and in Cursor's shape; never run a refused command.
- Write files that name `gh api` or `git push` forms with the editor tools, never a shell heredoc: the hook reads heredoc text.
- Keep every backticked span of the two reasons classifiable under `tests/scripts/test_session_denial_forms.py:81-107`.
- Run both of steward's suites before each commit; read every verdict from its exit code, never through a pipe.
- Reconcile the spec surface: a memlog line on `spec-pyforge-steward`, on `spec-pyforge-scribe` (`AGENTS.md`) and on `spec-pyforge-doctor` (the how-to), then a scoped stamp per Spec.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never change `required-checks.json`'s bypass; ruling D20 keeps it for marshal finalize.
- Never touch marshal finalize's code.
- Never loosen another matcher; never deny a push of a branch other than `main`.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the ruleset's admin bypass is `always` (`required-checks.json:4-8`), and the hook denies only the `gh pr merge --admin` spelling while `gh api -X PUT .../pulls/<n>/merge` and `git push origin HEAD:main` pass it
**When** `gh-pr-merge-admin` also matches the REST merge on this repository, and `session_denials` gains `git-push-to-main` for a push or API write that moves `main` without a pull request
**Then** the hook's tests deny, in Claude's and Cursor's payloads, `gh api -X PUT repos/rxm7706/local-recipes/pulls/1/merge`, `gh api --method PUT repos/{owner}/{repo}/pulls/1/merge`, `git push origin HEAD:main`, `git push origin +HEAD:refs/heads/main`, `git -C <repo> push origin main`, `git push --all origin`, `git push origin +:`, a bare `git push` with `main` checked out, and `gh api -X PATCH repos/rxm7706/local-recipes/git/refs/heads/main`; and allow `gh pr merge 1 --merge`, a GET of `pulls/1/merge`, `git push origin b`, `git push origin HEAD:refs/heads/b`, `git push origin main-fix`, the 134.2 documented pushes, and `pixi run -e pyforge-guild python -m pyforge.marshal.dispatch_land_finalize <slug> <key> <worktree>`
**And** the hook's matchers equal the 24 ids of `session_denials` at this Story's commit; `AGENTS.md` and the roster's comment count twenty-one rules until scribe Story 43.1 drops the typed count; DW-steward-cursor-pilot-2026-11-30-4 is resolved and proved; steward's suites pass

- **AC1 — The denials are real and finalize's path is open.** Expected: exit 0, and no `SKIPPED` line. Red first: the new cases fail on the unchanged hook.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs -k "admin or push_to_main or dispatch_land_finalize or matchers_match_the_real_declared or 134_2"
  ```

- **AC2 — The reasons resolve, where CI runs the denial forms.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild scripts-lib-test
  ```

- **AC3 — The roster holds 24 ids.** Expected: exit 0.

  ```bash
  python3 -c "import json,sys; d=json.load(open('docs/governance/guild-roster.json')); ids=[r['id'] for r in d['session_denials']]; sys.exit(0 if len(ids)==24 and 'git-push-to-main' in ids and 'REST merge' in next(r['reason'] for r in d['session_denials'] if r['id']=='gh-pr-merge-admin') else 1)"
  ```

- **AC4 — The counts agree.** Expected: exit 0.

  ```bash
  python3 -c "import json,sys; a=open('AGENTS.md').read(); c=' '.join(json.load(open('docs/governance/guild-roster.json'))['\$comment_session_denials']); sys.exit(0 if 'Twenty-one of this file' in a and 'these twenty-one rules' in a and 'the twenty-one rules' in c else 1)"
  ```

- **AC5 — The instruction surface and its paths still hold.** Expected: exit 0 each.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  pixi run -e pyforge-guild governance-currency
  ```

- **AC6 — The closure carries its evidence, its fix stands, and the row proves itself hunk by hunk.** Expected: exit 0 each.

  ```bash
  pixi run -e pyforge-guild deferred-work-check
  pixi run -e pyforge-guild hunk-survival-check
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-steward-cursor-pilot-2026-11-30-4 --station steward --per-hunk
  ```

- **AC7 — Steward's suites, lint and types pass.** Expected: exit 0 each.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  pixi run -e pyforge-steward pyforge-steward-live-test
  pixi run -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-165 (amended 2026-11-30); FR-38 (← CAP-165) gains a dated clause; spec-pyforge-scribe:CAP-27 realized; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry for Phase 3 of harness parity (the Cursor pilot's four steward gate gaps).
- Rows: closes DW-steward-cursor-pilot-2026-11-30-4.
- Audit: warden `spec-38-1-the-cursor-pilot-s-four-warden-fixes.md` § Audit, finding S4.
- Rulings: D20 (the ruleset and its bypass), D30, D31. The widened matcher and the new id are a governance act on `session_denials`; the operator's approval of the Phase 3 planning commit is that act.
- Epic: Epic 157.
- Ledger key: `157-4-the-session-hook-denies-an-api-merge-and-a-direct-push-to-main`.
- Landing: the Phase 3 branch, one PR (D30). `AGENTS.md` order inside the PR: Story 157.3, this story, then the Epic 158 stories, then scribe 43.2, then scribe 43.1 (the cut), which moves the enumerated session-guardrails list to an on-trigger doc and drops the typed count, pointing at the roster's `session_denials` (planner's call of 2026-11-30). The counts this story writes hold until then, so AC3 and AC4 pin this story's own commit; scribe 43.1 moves them later in the PR.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date, the Cursor pilot audit (warden Story 38.1 § Audit) and the operator's rulings D30 and D31. Status `draft` until the Fable review passes it, then `ready-for-dev`; nothing is implemented.
