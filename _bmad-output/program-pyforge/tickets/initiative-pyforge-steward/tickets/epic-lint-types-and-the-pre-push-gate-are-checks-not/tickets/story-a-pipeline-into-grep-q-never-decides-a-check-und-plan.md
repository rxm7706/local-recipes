---
title: '66.3: A pipeline into grep -q never decides a check under pipefail'
type: chore
ticket: 3
created: '2026-12-05'
status: done
story: 66-3-a-pipeline-into-grep-q-never-decides-a-check-under-pipefail
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/pre_push_preflight.sh", "scripts/platform-ci-local.sh", "tests/scripts/test_lint_types_gate.py", "tests/scripts/test_platform_ci_local_host.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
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
preflight, against STEWRD-CAP-154.

- **Found 2026-12-05:** a full preflight on steward Story 117.54's branch went red on `scripts-lib-test`, where
  `test_pre_push_hook_skips_stdin_tag_only_preserve_archive[preserve-and-archive]` printed the `dispatch/*` skip for
  a push of two tags.
- **Rate, two refs:** 16 parallel loops of 1,500 runs each fired the `dispatch/*` condition 10 times in 24,000. Idle,
  it fired 0 times in 3,000.
- **Rate, 3,000 refs:** it fired on all 200 of 200 idle runs. That is not every run: 3,000 refs is about 125 KB, under
  twice a pipe's 64 KiB buffer, so grep can read 64 KiB and `printf` can write the rest before grep exits. The
  independent review saw it miss 10 and 19 of 6,400 runs under load at 3,000 refs, and 0 of 6,400 at 4,000. grep reads
  at most one pipe's 64 KiB before it exits and `printf` can fill one more, so more than twice that leaves `printf`
  writing on every run. The tests use 5,000 refs, about 205 KB.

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
- `_every_word_matches` reads its words with `read -ra words -d ''`, so a value of several lines is judged whole;
  the first draft's plain `read -ra` read only the first line, a fail-open no caller reaches today (stdin is joined
  with `paste -sd' '`, and pre-commit sets one value).
- The single-line helpers `_is_preserve_or_archive_tag` and `_nonzero_sha` stay. Each pipes one quoted line, and grep
  cannot decide before that line's last newline arrives.
- The workflow `echo "$COMMIT_MSG" | grep -q` steps in `test-linux.yml`, `test-all.yml` and `test-windows.yml` stay.
  They set no `shell:`, so they run under `bash -e` without pipefail, and a 141 there would only make CI run.

Ledger key: `66-3-a-pipeline-into-grep-q-never-decides-a-check-under-pipefail`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-154 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- A skip fires only when its condition holds for every pushed ref.
- Keep every skip rule, message and journal line, and the order the hook judges them in.

**Never:**
- Never add a skip, widen one, or change the documented opt-out.
- Never weaken an existing test.

## Acceptance Criteria

**Given** an input longer than twice a pipe's 64 KiB buffer
**When** the hook or `_port_is_bound` judges it
**Then** the answer is the one every word or line gives, never a pipeline's 141
**And** every existing hook and platform-ci-local test passes unchanged

- **AC1: the delete and dispatch skips read every ref.** A push of 5,000 branches on stdin runs the preflight and
  journals no skip. On the old hook it is skipped as a branch delete; on a hook with only the delete check fixed, as
  a `dispatch/*` push. The pre-commit form cannot carry such a list: one environment variable holds at most 128 KiB.
- **AC2: the word check is exact.** `_every_word_matches`, run alone, is true for all-zero shas and for all-`dispatch/*`
  refs, and false for one non-matching word, a second line holding one, an empty or blank value, and words with
  glob characters.
- **AC3: a bound port reads bound, and only that port.** `_port_is_bound 15432`, with an `ss` stand-in that lists the
  port first and then 3,000 other listeners (about 174 KB, one line per write), exits 0; on the old function it exits
  141. `_port_is_bound 1543` exits 1 against the same listing.
- **AC4: nothing else moves.** Every test in `tests/scripts/test_lint_types_gate.py` and
  `tests/scripts/test_platform_ci_local_host.py` passes, and so does every other test that reads either script.

## Verification

- `pixi run --frozen -e pyforge-guild pytest tests/scripts/test_lint_types_gate.py tests/scripts/test_platform_ci_local_host.py -q`

</intent-contract>

## Red first (2026-12-05)

The new tests were run 20 times each against scratch copies of the scripts, idle; every red is at the named assertion:
- `test_pre_push_hook_judges_every_pushed_ref_before_a_delete_or_dispatch_skip`, against main's hook: 20 of 20 red,
  the branch-delete skip printed.
- The same test, against the fixed hook with only the `dispatch/*` check put back to the old pipeline: 20 of 20 red,
  the `dispatch/*` skip printed.
- `test_every_word_matches_judges_each_word[two-lines]`, against the fixed hook with the first draft's plain
  `read -ra`: 20 of 20 red.
- `test_port_is_bound_reads_all_of_ss_before_it_judges[bound]`, against main's `platform-ci-local.sh`: 20 of 20 red,
  exit 141.
- Against the branch's scripts, the hook test and the bound-port test pass 20 of 20.

With the fix, the two modules pass 50 of 50 on each of three runs. Against the host's real `ss`, `_port_is_bound`
reads a listening port (5433) as bound and port 1 as free. The other tests that read either script pass too:
- `tests/scripts`, three modules: 62 passed.
- steward's platform-ci-local, twin and machine-readiness tests: 105 passed.
- marshal's `test_vcs_git.py`: 252 passed.

## Auto Run Result

**Status:** done. Built in one session with the chain, not dispatched. AC1 to AC4 are met.

## Review round (2026-12-05)

An independent review found nothing blocking. Its findings, and what was done:
- **Should-fix, fixed.** The hook tests sent 3,000 refs, under twice a pipe's buffer, and missed the race in up to 19
  of 6,400 loaded runs of the old pipeline; four records said "every run". The test now sends 5,000 refs on stdin, and
  the records give the bound. The pre-commit-form test was dropped: its one environment variable cannot exceed 128 KiB
  (`Argument list too long`), and the stdin test with the mutation above covers the `dispatch/*` check.
- **Nit, fixed.** `read -ra` read only the first line of a value; `-d ''` reads all of it, and a test pins it.
- **Nit, fixed.** This spec's reason for leaving the workflow greps was wrong (a commit message is several lines); the
  reason is that those steps run without pipefail.
- **Nit, fixed.** The port test now also checks that `1543` does not read as bound beside a bound `15432`.

## Criteria from v6 epics.md (Story 66.3)

As the operator whose pushes the pre-push gate preflights,
I want the gate's skip checks, and every other check of a `pipefail` script, to read all of their input before they judge it,
So that `grep -q` stopping early never skips a push's preflight or reads a bound port as free.

**Type:** chore • **Effort:** S • **Deps:** 66.2, 68.2 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-154 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `scripts/pre_push_preflight.sh` (the branch-delete and `dispatch/*` checks judge every word in a bash loop), `scripts/platform-ci-local.sh` (`_port_is_bound` reads `ss`'s listing whole and matches it in bash), `tests/scripts/test_lint_types_gate.py`, `tests/scripts/test_platform_ci_local_host.py`
**Spec:** `planning-artifacts/specs/spec-66-3-a-pipeline-into-grep-q-never-decides-a-check-under-pipefail.md`
**Given** `scripts/pre_push_preflight.sh` under `set -euo pipefail` checks `! printf '%s\n' $refs | grep -qvE ...`, which exits 141 when `grep -q` stops at its first match while `printf` is still writing, and `!` reads that as every ref matching; and `_port_is_bound` pipes `ss -ltn` into `grep -q` under `set -uo pipefail`
**When** the two hook checks judge each word with no pipeline and `_port_is_bound` matches `ss`'s whole listing in bash
**Then** tests whose input is longer than twice a pipe's 64 KiB buffer (5,000 pushed branches on stdin; a 3,000-line `ss` listing with the port first) fail on the old scripts on every run and pass on the new, and the word check alone is true only when there is a word and every word, on every line, matches
**And** every existing hook and platform-ci-local test passes unchanged, and no skip rule, message or journal line moves
**Status:** done
