---
title: '157.3: the receipt names its preflight run and a session can neither hand-post it nor skip the pre-push hook'
type: 'feature'
created: '2026-11-30'
status: 'draft'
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

**Approach:** Tests first, each shown red on the unchanged code.
1. **The receipt names its run.** `record` (`preflight_receipt.py:101-106`) stores `run_id`, the `run_id` of the journal's last record that `after_run` already reads (`preflight_receipt.py:202-207`; a run's record `preflight.py:1942-1946`, a reuse's `:1814-1818`). `_post` (`:114-122`) writes the description in one fixed shape: `pr-preflight full run <run_id> head <40-hex sha> lanes <n> proved <k>`, where `proved` is Story 157.2's count. The longest form is 125 characters; a test pins it under 140. `post_recorded` (`:158-173`) refuses, exit 2, a receipt recorded without `run_id` (one of the 2026-11-29 shape), and names the full preflight to re-run.
2. **The CI check validates the shape.** `_has_receipt` passes only a `success` status of the context whose description matches `^pr-preflight full run <uuid4> head <40 hex> lanes <1 or more> proved <0 or more>$` and whose `head` is the pull request's head SHA. A `success` status of the context that fails the shape prints a `::warning::` quoting it, and does not count; the step waits on to its bound. The script stays stdlib-only. **What it proves, said plainly in the script's docstring and the how-to:** the shape is no secret, and CI cannot read the local journal. It stops an agent's hand-made status, a receipt of the old shape, and a description copied from another commit. A person holding a token that can post statuses can still type a valid one. The gate targets agents; the hook's denial below is the other half.
3. **A hand-posted status is a denial: `preflight-receipt-hand-post`.** It denies a `gh api` write (any method or field form `_gh_api_is_write` reads, `pre-shell.py:1977-1995`) to `repos/<this repository>/statuses/<sha>`: this checkout's slug (`_this_forge_slug`, `pre-shell.py:2338-2346`) or gh's `{owner}/{repo}` placeholders. It denies whatever the context, since a body can come from `--input`; the receipt is the only status this repository's sessions post. It allows a GET of a status, and `pyforge steward preflight receipt post --sha <sha>`, the sanctioned poster, whose `gh` runs inside steward's process (`preflight_receipt.py:52-57`), never in a session's shell.
4. **A push that skips the pre-push hook is a denial: `git-push-skips-pre-push-hook`.** It denies a `git push` given `--no-verify` or an abbreviation git accepts (`--no-veri` and longer; `--no-ve` is ambiguous with `--no-verbose`). It also denies a push given `-c core.hooksPath=<x>` or `--config-env core.hooksPath=<x>` on git's own command line, and one with pre-commit's `SKIP` (an assignment before the command, or through `env`) naming `pre-push-preflight` (`.pre-commit-config.yaml:28-34`). It allows `PYFORGE_PREFLIGHT_SKIP=1 git push origin <branch>`, the one journaled opt-out, and `git commit --no-verify`, which this denial does not cover. Denied, not allowed and journaled: the hook has no journaling posture, and the journaled opt-out already exists, so the denial's reason routes every skip to it.
5. **The roster entries (a governance act on `session_denials`).** Each has its `trigger` and its `reason`, landed with its matcher in one commit; the hook's run-time assertion (`pre-shell.py:2447-2479`) holds. Each backticked span in a reason must classify under `tests/scripts/test_session_denial_forms.py:81-107`. A span that begins with an assignment (`PYFORGE_PREFLIGHT_SKIP=1 git push`), a bare config key, or `pyforge/preflight-full` is unclassified, so those stay unquoted. Proposed reasons:
   - `preflight-receipt-hand-post`: "The pyforge/preflight-full receipt is posted only by a full preflight that passed: run `pixi run -e pyforge-guild pr-preflight` with PYFORGE_PREFLIGHT_SCOPE=full on a clean tree, and post a recorded receipt with `pyforge steward preflight receipt post --sha <sha>`. Never post a commit status on this repository by hand (`gh api repos/<owner>/<repo>/statuses/<sha>`)."
   - `git-push-skips-pre-push-hook`: "Every push runs the pre-push preflight, and its one opt-out is journaled: set PYFORGE_PREFLIGHT_SKIP=1 with a PYFORGE_PREFLIGHT_SKIP_REASON for `git push`. Never `--no-verify`, a core.hooksPath override or pre-commit's SKIP: they leave no line in .steward/preflight-skips.log."
6. **The counts.** `session_denials` goes from 21 ids to 23: twenty rules and the three steward denials. `AGENTS.md:227` ("Eighteen of this file's own rules") reads "Twenty", and its list gains "a hand-posted `pyforge/preflight-full` commit status, a `git push` that skips the pre-push hook". `AGENTS.md:255` ("these eighteen rules") and the roster's `$comment_session_denials` (`guild-roster.json:372`, "the eighteen rules") read twenty. The hook's docstring (`pre-shell.py:6`, "the seventeen", stale since Story 155.5) names no count and points to the roster, so it cannot drift again.

`contract.md`'s `receipt post` row and the burn-down how-to's receipt section name the shape, the refusal of an old receipt, and the two denials. DW-steward-cursor-pilot-2026-11-30-3 is resolved `fixed:` naming a test node for each judged hunk of its fix commit; the hook's and the check's tests live under `tests/scripts/`, which `prove-row` judges since Story 157.1.

Ledger key: `157-3-the-receipt-names-its-preflight-run-and-a-session-can-neither-hand-post-it-nor-skip-the-pre-push-hook`. Type / Effort / Deps: feature / M / 157.2. Flag: `flag-exempt: detector-or-gate` (a CI step and two hook denials).

### Living CAP citations

- spec-pyforge-steward CAP-159 (the receipt's shape and the check that reads it) and CAP-165 (the two denials; its success names no count, only "every id in `session_denials`"), each amended 2026-11-30; spec-pyforge-scribe:CAP-27 realized (the `AGENTS.md` session-guardrails count, a co-governor line); no AD moves.

## Boundaries & Constraints

**Always:**
- Land each roster entry and its matcher in one commit; the hook still asserts its matchers equal the list.
- Feed the hook its JSON payload on stdin in the tests, in Claude's and in Cursor's shape; never run a refused command.
- Write files that name `gh api` or `git push` forms with the editor tools, never a shell heredoc: the hook reads heredoc text.
- Keep `scripts/preflight_receipt_check.py` stdlib-only.
- Run both of steward's suites before each commit; read every verdict from its exit code, never through a pipe.
- Reconcile the spec surface: memlog lines on `spec-pyforge-steward` and `spec-pyforge-core` (steward's `src/`), `spec-pyforge-scribe` (`AGENTS.md`) and `spec-pyforge-doctor` (the how-to), then a scoped stamp per Spec.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never deny `pyforge steward preflight receipt post`, a GET of a status, or `PYFORGE_PREFLIGHT_SKIP=1 git push`.
- Never loosen another matcher.
- Never post a status by hand to prove the step; the full preflight posts it.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the CI check passes any `success` status in the receipt's context (`scripts/preflight_receipt_check.py:57-60`), the receipt names no run (`preflight_receipt.py:120`), and the session hook allows a hand POST of that status and `git push --no-verify`
**When** the receipt's description names the journal run, the head SHA, the lane count and the proved-row count in one fixed shape that the check validates against the pull request's head, `receipt post` refuses a receipt recorded without a run id, and `session_denials` gains `preflight-receipt-hand-post` and `git-push-skips-pre-push-hook` with their matchers
**Then** the check's tests pass a status of the new shape on the head and fail, at the bound, a `success` status of the old shape, a malformed run id and another commit's SHA; the steward tests show the posted description carrying the journal's `run_id` and `receipt post` exiting 2 on an old-shape record; the hook's tests deny each form in Claude's and Cursor's payloads and allow `pyforge steward preflight receipt post --sha <sha>`, a GET of a status, `PYFORGE_PREFLIGHT_SKIP=1 git push origin <branch>` and `git push origin <branch>`; the hook's matchers equal the 23 ids of `session_denials` at this Story's commit
**And** `AGENTS.md` and the roster's comment count twenty rules until scribe Story 43.1 drops the typed count, the hook's docstring names none; the receipt this branch's full preflight posts has the new shape; DW-steward-cursor-pilot-2026-11-30-3 is resolved and proved; steward's suites pass

- **AC1 — The two denials are real.** Expected: exit 0, and no `SKIPPED` line. Red first: the new cases fail on the unchanged hook.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py -q -rs -k "receipt_hand_post or skips_pre_push or matchers_match_the_real_declared"
  ```

- **AC2 — The new reasons resolve, where CI runs the denial forms.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild scripts-lib-test
  ```

- **AC3 — The roster holds 23 ids.** Expected: exit 0.

  ```bash
  python3 -c "import json,sys; d=json.load(open('docs/governance/guild-roster.json')); ids=[r['id'] for r in d['session_denials']]; sys.exit(0 if len(ids)==23 and {'preflight-receipt-hand-post','git-push-skips-pre-push-hook'}<=set(ids) else 1)"
  ```

- **AC4 — The check judges the shape.** Expected: exit 0, and no `SKIPPED` line. Red first.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_preflight_receipt_check.py -q -rs
  ```

- **AC5 — The receipt names its run, and an old receipt is refused.** Expected: exit 0. Red first.

  ```bash
  pixi run -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -k receipt
  ```

- **AC6 — The counts agree.** Expected: exit 0.

  ```bash
  python3 -c "import json,sys; a=open('AGENTS.md').read(); h=open('.claude/hooks/pre-shell.py').read().split('\"\"\"')[1]; c=' '.join(json.load(open('docs/governance/guild-roster.json'))['\$comment_session_denials']); sys.exit(0 if 'Twenty of this file' in a and 'these twenty rules' in a and 'eighteen' not in a.lower() and 'the twenty rules' in c and 'seventeen' not in h.lower() else 1)"
  ```

- **AC7 — The instruction surface and its paths still hold.** Expected: exit 0 each.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  pixi run -e pyforge-guild governance-currency
  ```

- **AC8 — The closure carries its evidence, its fix stands, and the row proves itself hunk by hunk.** Expected: exit 0 each.

  ```bash
  pixi run -e pyforge-guild deferred-work-check
  pixi run -e pyforge-guild hunk-survival-check
  pixi run -e pyforge-guild pyforge steward preflight prove-row DW-steward-cursor-pilot-2026-11-30-3 --station steward --per-hunk
  ```

- **AC9 — Steward's suites, lint and types pass.** Expected: exit 0 each.

  ```bash
  pixi run -e pyforge-steward pyforge-steward-test
  pixi run -e pyforge-steward pyforge-steward-live-test
  pixi run -e pyforge-guild lint-types
  ```

- **AC10 — The branch's own receipt has the new shape.** After the push of a full green preflight. Expected: the first command exits 0; the second exits 0.

  ```bash
  gh api "repos/rxm7706/local-recipes/commits/$(git rev-parse HEAD)/statuses" --jq '[.[]|select(.context=="pyforge/preflight-full" and .state=="success")][0].description' > "$HOME/.cache/pyforge-preflight-tmp/receipt-157-3.txt"
  python3 -c "import os,re,subprocess,sys; t=open(os.path.expanduser('~/.cache/pyforge-preflight-tmp/receipt-157-3.txt')).read().strip(); h=subprocess.run(['git','rev-parse','HEAD'],capture_output=True,text=True,check=True).stdout.strip(); m=re.fullmatch(r'pr-preflight full run [0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12} head ([0-9a-f]{40}) lanes [1-9][0-9]* proved [0-9]+', t); sys.exit(0 if m and m.group(1)==h else 1)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-159 and CAP-165 (each amended 2026-11-30); FR-32 (← CAP-159) and FR-38 (← CAP-165) gain dated clauses; spec-pyforge-scribe:CAP-27 realized; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-30 entry for Phase 3 of harness parity (the Cursor pilot's four steward gate gaps).
- Rows: closes DW-steward-cursor-pilot-2026-11-30-3.
- Audit: warden `spec-38-1-the-cursor-pilot-s-four-warden-fixes.md` § Audit, finding S3.
- Rulings: D3 (the receipt), D8 (the hook's coverage), D30, D31. The two new `session_denials` ids are a governance act; the operator's approval of the Phase 3 planning commit is that act.
- Epic: Epic 157.
- Ledger key: `157-3-the-receipt-names-its-preflight-run-and-a-session-can-neither-hand-post-it-nor-skip-the-pre-push-hook`.
- Landing: the Phase 3 branch, one PR (D30). `AGENTS.md` order inside the PR: this story, then 157.4, then the Epic 158 stories, then scribe 43.2, then scribe 43.1 (the cut), which moves the enumerated session-guardrails list to an on-trigger doc and drops the typed count, pointing at the roster's `session_denials` (planner's call of 2026-11-30). The counts this story writes hold until then, so AC3 and AC6 pin this story's own commit; Story 157.4 and scribe 43.1 move them later in the PR.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date, the Cursor pilot audit (warden Story 38.1 § Audit) and the operator's rulings D30 and D31. Status `draft` until the Fable review passes it, then `ready-for-dev`; nothing is implemented.
