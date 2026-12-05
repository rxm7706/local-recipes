---
title: '66.3: A pipeline into grep -q never decides a check under pipefail'
type: 'chore'
created: '2026-12-05'
status: 'done'
story: 66-3-a-pipeline-into-grep-q-never-decides-a-check-under-pipefail
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/pre_push_preflight.sh", "scripts/platform-ci-local.sh", "tests/scripts/test_lint_types_gate.py", "tests/scripts/test_platform_ci_local_host.py"]
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `scripts/pre_push_preflight.sh` (the pre-push gate, Story 66.2) runs under `set -euo pipefail`. Two of its
automatic skips were checked as `! printf '%s\n' $words | grep -qvE <regex>`:
- the branch-delete skip, over the local shas (`'^0+$'`);
- the `dispatch/*` skip, over the remote refs (`'^refs/heads/dispatch/'`).

`grep -q` exits at its first match. If `printf` is still writing then, it takes SIGPIPE, the pipeline exits 141, and
`!` reads the 141 as "no word failed to match". The skip then fires for a push of branches: journaled, but with no
preflight, against CAP-154.

- **Found 2026-12-05:** a full preflight on steward Story 117.54's branch went red on `scripts-lib-test`, where
  `test_pre_push_hook_skips_stdin_tag_only_preserve_archive[preserve-and-archive]` printed the `dispatch/*` skip for
  a push of two tags.
- **Rate, two refs:** 16 parallel loops of 1,500 runs each fired the `dispatch/*` condition 10 times in 24,000. Idle,
  it fired 0 times in 3,000.
- **Rate, 3,000 refs:** more than a pipe's 64 KiB buffer, so `printf` is still writing when grep exits. It fired on all
  200 of 200 runs.

`scripts/platform-ci-local.sh`'s `_port_is_bound` has the same shape under `set -uo pipefail`:
`ss -ltn 2>/dev/null | grep -q ":${port} "`. A 141 there reads a bound port as free, and the image stage then
binds a port that is in use.

**Approach:**
- The hook gains `_every_word_matches <words> <regex>`, a bash loop with no pipeline. It is true only when there is at
  least one word and every word matches; the old pipeline gave the same answer for an empty list, since `printf` then
  wrote one empty line. Both skip checks call it, and their messages, journal lines and order stay.
- `_port_is_bound` reads `ss -ltn`'s listing whole into a variable and matches `:<port> ` in bash, so `ss` never
  writes into a closed pipe. A failed `ss` still reads as free, as the pipeline did. Swapping `-q` for
  `>/dev/null` was not taken: a grep may stop at the first match when its output is `/dev/null`. GNU grep 3.12 read
  all of a 2,000,000-line input that way here, but the script also runs on macOS's grep, which was not checked.
- The single-line helpers `_is_preserve_or_archive_tag` and `_nonzero_sha` stay. Each pipes one quoted line, one
  write that completes before grep can read and exit.
- The workflow `echo "$COMMIT_MSG" | grep -q` steps stay for the same reason.

Ledger key: `66-3-a-pipeline-into-grep-q-never-decides-a-check-under-pipefail`.

### Living CAP citations

- spec-pyforge-steward CAP-154 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- A skip fires only when its condition holds for every pushed ref.
- Keep every skip rule, message and journal line, and the order the hook judges them in.

**Never:**
- Never add a skip, widen one, or change the documented opt-out.
- Never weaken an existing test.

## Acceptance Criteria

**Given** an input longer than a pipe's 64 KiB buffer
**When** the hook or `_port_is_bound` judges it
**Then** the answer is the one every word or line gives, never a pipeline's 141
**And** every existing hook and platform-ci-local test passes unchanged

- **AC1: the delete and dispatch skips read every ref.** A push of 3,000 branches on stdin runs the preflight and
  journals no skip. On the old hook it is skipped as a branch delete.
- **AC2: the dispatch skip reads every remote ref.** In the pre-commit form, 3,000 non-dispatch remote refs with one
  local sha run the preflight. On the old hook they are skipped as a `dispatch/*` push.
- **AC3: a bound port reads bound.** `_port_is_bound 15432`, with an `ss` stand-in that lists the port first and then
  3,000 other listeners, exits 0. On the old function it exits 141.
- **AC4: nothing else moves.** Every test in `tests/scripts/test_lint_types_gate.py` and
  `tests/scripts/test_platform_ci_local_host.py` passes, and so does every other test that reads either script.

## Verification

- `pixi run --frozen -e pyforge-guild pytest tests/scripts/test_lint_types_gate.py tests/scripts/test_platform_ci_local_host.py -q`

</intent-contract>

## Red first (2026-12-05)

On `b7953a7111` (main) with only the tests added, the three new tests failed on each of three runs:
- `test_pre_push_hook_judges_every_pushed_ref_before_a_delete_or_dispatch_skip`: the hook printed the branch-delete
  skip.
- `test_pre_push_hook_judges_every_remote_ref_before_a_dispatch_skip`: the hook printed the `dispatch/*` skip.
- `test_port_is_bound_reads_all_of_ss_before_it_judges`: `_port_is_bound` exited 141.

With the fix, the two modules pass 42 of 42 on each of three runs. Against the host's real `ss`, `_port_is_bound`
reads a listening port (5433) as bound and port 1 as free. The other tests that read either script pass too:
- `tests/scripts`, three modules: 62 passed.
- steward's platform-ci-local, twin and machine-readiness tests: 105 passed.
- marshal's `test_vcs_git.py`: 252 passed.

## Auto Run Result

**Status:** done. Built in one session with the chain, not dispatched. AC1 to AC4 are met.
