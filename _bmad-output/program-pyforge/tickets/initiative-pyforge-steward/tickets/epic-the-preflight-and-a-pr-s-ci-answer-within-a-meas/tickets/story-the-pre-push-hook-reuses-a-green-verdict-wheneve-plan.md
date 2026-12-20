---
title: "117.58: The pre-push hook reuses a green verdict whenever the tree and environments match, and the journal names the digest's inputs"
type: chore
ticket: 58
created: '2026-12-17'
status: done
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py", "src/shared/packages/pyforge-steward/tests/unit/test_preflight_stranded_lane.py", ".gitignore", "docs/how-to/run-and-read-pr-preflight.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/tickets/story-the-pre-push-hook-reuses-a-green-verdict-wheneve-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/tickets/tickets.toml
  - docs/dreams/pyforge-steward.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
  - src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py
  - scripts/pre_push_preflight.sh
warnings: []
deferred:
  - summary: >-
      No test pins that the root `.gitignore` names the preflight digest's salt file; a salt it did not name would make
      every checkout that sets a secret-like variable dirty after its first run, and a dirty tree is never reused.
    evidence: |-
      `.gitignore:1021` holds `.steward/preflight-digest.salt*` (checked with `git check-ignore`). A test of it in
      `src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py` reads the repository's `.gitignore`
      from a package-half file, which `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`
      refuses (it failed 2 tests in this build); a live-tree module of its own under `tests/meta/` needs a row in the
      Spec's `oracle-map.md`, like `test_workspace_lock_sentinels_are_ignored.py`.
    location: >-
      .gitignore:1021
    severity: low
  - summary: >-
      The 2026-12-17 14:32Z miss that this Story set out to explain was `GH_TOKEN` presence, which the reuse key keeps
      by design, so the same push still runs again; removing that cost needs an operator ruling on a one-directional
      rule (a green run with a token covers a push without one, never the reverse).
    evidence: |-
      2026-12-17, the separate review of Story 117.58 (its second deferral); the owner is the lead session, and the
      rule waits on an operator ruling. Recomputed from the code, both tokens unset gives the digest
      `612827cfbdce973f` and `GH_TOKEN` set alone gives `519c6649006bcf44`, the digest of the missed run; after this
      Story the journal and stderr name `GH_TOKEN differs`. `_REUSE_ENV_PRESENCE` in `preflight.py` holds the two
      token names, because an unauthenticated probe fails open.
    location: >-
      src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py:405
    severity: medium
---

<intent-contract>

## Intent

**Problem:** a push reuses the green verdict its tree already has (Story 117.17) only when the clean tree, `HEAD`, the
base, the local day and an environment digest all match, and the earlier run ended within 30 minutes. On 2026-12-17 it
fired two times of three. The miss (14:32Z, 486 s, run `77275e50`, a hook run with `--jobs 16` and no `--keep-going`
after the 14:22Z run `48bc7e29` with `--jobs 4 --keep-going`, both on `7a29b1ffca` against the same base) had another
digest (`519c6649006bcf44` against `612827cfbdce973f`). The journal keeps the digest alone, so nothing in it says which
variable differed (`.steward/preflight-runs.jsonl` in the lead worktree; the two later reuses, 21:56Z and 22:44Z, carry
`612827cfbdce973f`). Which variable differed at 14:32Z cannot be recovered from the journal, and this build does not
claim to know.

**What the digest is made of** (`_reuse_env_items`, from `_REUSE_ENV_PREFIXES` and `_REUSE_ENV_IGNORED`): every variable
whose name starts with `PYFORGE_`, `HERALD_` or `CI`, and `PYTEST_ADDOPTS`, with its value, except the ignored set; and
whether `GH_TOKEN` and `GITHUB_TOKEN` are set. Read from the code, which of those reaches what a lane runs:

- Kept: every other `PYFORGE_*` and `HERALD_*` variable (lanes read `PYFORGE_FLAGS_PATH`, `PYFORGE_ENVIRONMENT`,
  `HERALD_REPO_ROOT` and the rest), `CI` and `CI*` (pytest, pixi and npm read `CI` inside the lanes; no repository code
  reads it), `PYTEST_ADDOPTS` (every pytest lane inherits it and it can deselect tests) and the two token presences (an
  unauthenticated GitHub probe fails open, AGENTS.md Known pitfalls). The prefix `CI` is wider than the variable `CI`;
  it is left as it was, since nothing here shows a `CI*` variable that a lane cannot read.
- Already out before this Story: `PYFORGE_PREFLIGHT_REUSE` (the opt-out), `PYFORGE_PREFLIGHT_SCOPE` (which lanes run;
  the earlier run must have passed every lane this run selects), `PYFORGE_PREFLIGHT_SKIP` and
  `PYFORGE_PREFLIGHT_SKIP_REASON` (the hook's own opt-out).
- Out from this Story: `PYFORGE_PREFLIGHT_PRESERVE_TAGS_PROOF` (set only around `git push` of a preserve tag in
  `pyforge.core.preserve_refs`, read only by the hook, which skips such a push before any lane starts) and
  `PYFORGE_PREFLIGHT_RUN_ID` (every lane's own environment is given this run's id in `_run_lane_in_pool`, so the
  caller's value never reaches a lane).

**Approach:**
1. The two variables above join `_REUSE_ENV_IGNORED`, with the reason beside the set.
2. `_reuse_env_items()` returns the list the digest is made of, and the new `reuse_env_inputs()` maps each input to a
   16-hex hash of its value, except a name that may hold a secret (it holds `TOKEN`, `SECRET`, `KEY`, `PASSWORD`,
   `PASSWD`, `CREDENTIAL`, `PRIVATE` or `AUTH`, in any case), which maps to `set`, and the two GitHub tokens, which map
   to `set` or `unset`; so no value and no unkeyed hash of a secret is journaled. Every run record and every `reuse`
   record carries it as `env_inputs`. The digest those records also carry (`tree.env_digest`) is the hash of the same
   list as it always was while no input is secret-like; a secret-like value enters it only as `hmac:` and the first 32
   hex of HMAC-SHA256 keyed with a 32-byte salt that `_digest_salt` makes on first use in `.steward/preflight-digest.salt`
   (mode 0600, ignored by `.gitignore`, made whole and linked into place). A changed secret still changes the digest;
   the journal's `env_inputs` and digest together cannot be turned into the secret by a dictionary without the salt.
   Where the salt cannot be kept the process uses one of its own, so the digest is stable in the run and no other run
   can match it.
3. `reuse_miss()` runs only where `reusable_run` found nothing: it looks for the newest run that was green on this same
   clean tree, commit, base and day, inside the window, covering every lane this run selects, under another digest (it
   asks `reusable_run` for that digest, so the age, the coverage and "the newest word on a state counts" are the same
   code). It returns that run's id and, per differing input, the earlier and the present hash (`absent` where a run has
   no such variable); `None` for a run journaled before inputs were recorded; and `values_not_journaled`, the
   secret-like inputs set in both runs, whose values may be the difference. The run prints one line (it says "a
   secret-like input may differ" for those) and journals it as `reuse_miss`. A miss for any other reason records nothing.
4. The how-to page for the preflight says the same.
5. The tests join `test_preflight_verdict_reuse.py` (Story 117.17's file; a new module would need a row in the steward
   Spec's `oracle-map.md`, which `test_oracle_map.py` checks). One existing test pinned a run record key for key,
   `test_preflight_stranded_lane.py::test_a_run_that_strands_nothing_is_todays_run`; it now treats `env_inputs` as it
   treats the host's other moving values (present, not pinned) and still fails on a record without the key.

The reuse window (`REUSE_MAX_AGE_SECONDS`, 30 minutes), the clean-tree, `HEAD`, base and day conditions, `reusable_run`,
`tree_state`, the base selection and the receipt are not touched. `scripts/pre_push_preflight.sh` passes nothing the
digest reads that it did not (it exports `PYFORGE_PREFLIGHT_SCOPE`, already out), so it is not changed.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-154 (a push reuses the green verdict its tree already has; realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- A variable stays in the digest unless the code shows no lane can read it, and the reason sits beside the ignored set.
- A value is journaled as a hash, never as itself; a name that may hold a secret, and a GitHub token, only as `set` (or
  `unset`): no unkeyed hash of a secret is journaled, and the digest holds a secret-like value only keyed with the
  checkout's salt. While no input is secret-like the digest is the hash it was (`612827cfbdce973f` with none,
  `519c6649006bcf44` with `GH_TOKEN` alone), so records journaled before this Story still compare.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never change the reuse window, the clean-tree, `HEAD`, base or day conditions, `reusable_run`, `tree_state` (but for the
  `repo_root` it hands the digest), the base selection or the receipt (Story 71.15 builds in the same file at the same time).
- Never add a flag, an environment variable, an exit code or a capability.
- Never edit a `SPEC.md`, a `.memlog.md`, a Dream, a `tickets.toml` or a deferred-work ledger from this build.

## Acceptance Criteria

**Given** measured in the churn options report and its Fable pass (`~/.cache/pyforge-wave2-work/churn/fable-pass.md`,
2026-12-17): reuse needs an identical clean tree, HEAD, base, environment digest and day within 30 minutes; it fired 2
of 3 times on 2026-12-17, and the miss (14:32Z, 486 s) had a different environment digest that the journal cannot
explain because it keeps the digest only
**When** the journal records the names (and values or hashes) of the digest's inputs, and the digest leaves out any
input that does not change what a lane runs
**Then** a test plants two runs whose only difference is an input outside the digest and shows the second push reuses
the first's verdict (red on today's code if the input is in the digest), and a planted real difference still forces a
run; a miss names the differing input in the journal
**And** the reuse window and the receipt are unchanged

- **AC1: two runs that differ only outside the digest share a verdict.** `test_two_runs_that_differ_only_in_an_input_no_lane_reads_share_a_verdict`
  sets the six steering variables on the second run and shows it starts no lane and journals a `reuse` record naming the
  first run. It fails on the code before this build (the second run starts both lanes again).
- **AC2: a real difference still forces a run.** `test_a_real_difference_in_an_input_a_lane_can_read_still_forces_a_run`
  plants `PYFORGE_FLAGS_PATH`, `HERALD_REPO_ROOT`, `CI`, `PYTEST_ADDOPTS` and `PYFORGE_ENVIRONMENT`, one at a time, and
  shows each starts both lanes. It passes before and after the build, and fails when those names are planted into the
  ignored set (the check that the test can fail).
- **AC3: a miss names the differing input.** `test_a_miss_names_the_differing_input_in_the_journal` changes one input,
  adds one and removes one between two runs and shows `reuse_miss` names the three, with `absent` for the missing side,
  and that the line printed names the first run. `test_a_miss_for_another_reason_names_no_input` shows a new commit
  records none. `test_a_run_journaled_before_the_inputs_were_recorded_still_gets_its_miss_named_without_inputs` shows an
  older record gives `differing_inputs: null`.
- **AC4: the journal names the inputs and never a value.** `test_every_run_names_the_inputs_of_its_digest_by_name_and_hash`,
  `test_the_journaled_inputs_leave_out_what_the_digest_leaves_out` and
  `test_the_digest_is_a_function_of_the_inputs_the_journal_names`. A secret-like name is `set`, never a hash
  (`test_a_secret_like_input_is_journaled_as_set_never_as_a_hash_of_its_value`, eleven names), a name that holds no
  secret still journals its hash (`test_a_name_that_holds_no_secret_still_journals_its_hash`), the digest keeps its form
  (`test_the_digest_keeps_its_old_form_while_no_input_is_secret_like`), and a changed secret value forces a run whose
  miss says so (`test_a_changed_secret_like_value_forces_a_run_and_the_miss_says_it_may_differ`,
  `test_a_named_difference_and_a_hidden_one_are_both_said`). The digest keys a secret-like value
  (`test_a_secret_like_value_is_keyed_in_the_digest_and_a_changed_one_still_changes_it`), a dictionary run against
  `env_inputs` and `tree.env_digest` finds nothing without the salt
  (`test_the_journaled_digest_of_a_low_entropy_secret_cannot_be_rebuilt_without_the_salt`, the control rebuilds the digest
  with the salt), and the salt is a 0600 file made on first use and reused (`test_the_digest_salt_is_a_private_file_made_on_first_use_and_reused`,
  `test_an_unwritable_salt_location_never_gives_a_digest_another_process_can_match`). That `.gitignore` names the salt is
  checked by hand with `git check-ignore`; no test pins it (see `deferred:`).
- **AC3b: a run that is no candidate is never named.** `test_a_run_that_is_no_candidate_for_reuse_is_not_named_as_a_miss`
  (an earlier run that covers fewer lanes, ended outside the window, or was red).
- **AC5: the window and the receipt are unchanged.** `test_preflight_verdict_reuse.py` and `test_preflight_receipt.py`
  pass as they were, and `git diff` of `preflight.py` shows no line of `reusable_run`, `REUSE_MAX_AGE_SECONDS` or the
  receipt moved. One token of `tree_state` moved: it passes `repo_root` to `_reuse_env_digest`, which needs the checkout
  for the salt.

## Verification

- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_verdict_reuse.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_stranded_lane.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_receipt.py -q`
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` and `pixi run --frozen -e pyforge-steward pyforge-steward-live-test`
- `pixi run --frozen -e pyforge-guild lint-types`

</intent-contract>

## Result (2026-12-17)

Built in lane `v7-build-steward-117-58`, cut from `6211c987f1`; four commits (the ignored set, the journal and the miss,
the how-to page, this plan). Logs are in `~/.cache/pyforge-wave2-work/build-117-58/`.

- **Red first.** On the base's `preflight.py`, `test_two_runs_that_differ_only_in_an_input_no_lane_reads_share_a_verdict`
  fails (the second run starts both lanes again; `red-A-...log`) and the five real-difference cases pass. Planting
  `PYFORGE_FLAGS_PATH`, `CI`, `PYTEST_ADDOPTS`, `HERALD_REPO_ROOT` and `PYFORGE_ENVIRONMENT` into the ignored set fails all
  five (`red-B-...log`), so that test can fail. On the code of the first commit the five journal tests fail with
  `KeyError: 'reuse_miss'`, `KeyError: 'env_inputs'` and `no attribute 'reuse_env_inputs'` (`red-D-...log`). The restated
  stranded-lane test fails on the base's `preflight.py` for the missing `env_inputs` (`red-C-...log`).
- **Green.** `test_preflight_verdict_reuse.py` 34 passed, `test_preflight_stranded_lane.py` 12 passed.
- **Steward's two halves** (python of `-e pyforge-steward` run directly, `PYFORGE_*` unset, `-n auto` at six workers, the
  task's own two segments each): package half 12 failed, 2841 passed, 4 skipped, 10 errors at `6211c987f1` and 12 failed,
  2853 passed, 4 skipped, 10 errors after (+12 tests, the same 22 failing ids); its second segment 33 passed both times.
  Live half 16 failed, 2314 passed, 7 skipped, 48 errors both times (the same 64 ids); its second segment 75 passed both
  times. Every failing id was already failing at the start commit; none is in a file this Story touches.
- **Ratchets.** `test_station_exclusions_only_shrink.py` 18 passed at both ends; `test_station_tests_trigger_map.py`
  69 passed at both ends. `ruff check`, `ruff format --check` and mypy on `pyforge.steward.preflight` are clean.
- **Review round 1 (2026-12-17).** The independent review passed the build and deferred one medium finding, fixed now:
  `reuse_env_inputs` journaled `sha256("NAME=value")[:16]`, unsalted and 64 bits, so a low-entropy secret was recovered by a
  dictionary (`HERALD_TOKEN=operator:x` gave `745e8f9b69767e00`). Round 1 journaled `set` for such a name in `env_inputs`; round 2 below found that the digest in every record still held the raw value. Red first: with the eleven secret-like cases and the
  hidden-difference tests on the code of the earlier commit, 13 fail (`red-E-...log`, `red-E2-...log`: `assert
  '745e8f9b69767e00' == 'set'` and the like). Green after: `test_preflight_verdict_reuse.py` 52 passed. Two lows fixed: the
  how-to says "no lane sees the caller's value of them", and the three silent-miss cases are pinned (they fail when
  `reuse_miss` ignores coverage, age and verdict, `red-F-...log`). An empty `differing_inputs` now reads "no input
  differs in what the journal records", not the older-record wording. With `PATH` on the steward environment's `bin/`
  (so `age-keygen` resolves) the package half reads 2893 passed, 4 skipped, 0 failed (the 22 baseline failures were the
  missing tool), its second segment 33 passed, the three Story files 98 passed; `ruff` and mypy on
  `pyforge.steward.preflight` clean. Left to the lead, from the review: `PYFORGE_PREFLIGHT_BASE` joins the ignored set
  after Story 71.15 merges, and the 14:32Z miss was `GH_TOKEN` presence, which stays in the digest.
- **Review round 2 (2026-12-17).** The narrow re-review sent the Story back on one security finding: `_reuse_env_items`
  still put the raw secret-like value into the list `_reuse_env_digest` hashed, and `tree.env_digest` is journaled in
  every run and reuse record, so with `env_inputs` naming the other values a dictionary recovered `HERALD_TOKEN=operator:x`
  from the digest. Round 1's sentences "no hash of a secret is journaled" and "a dictionary cannot recover it" were not
  true as built. Fixed: a secret-like value enters the digest as `hmac:` and the first 32 hex of an HMAC-SHA256 keyed with a
  32-byte salt in `.steward/preflight-digest.salt` (0600, made on first use, `.gitignore` gained
  `.steward/preflight-digest.salt*`; no secret-like input set means no salt file and the old digest). Red first
  (`red-G-...log`): the dictionary attack finds `operator:x` in the journaled digest (`assert ['operator:x'] == []`), the
  raw-value form equals the digest, no salt file exists. Four surviving test gaps closed, each shown to fail under a
  planted mutant (`red-H-...log`): a token whose presence alone counts is never listed as hidden, a secret-like input
  that appears or goes is named and not hidden, and the interrupted-run record carries `env_inputs` and `reuse_miss`
  (the test runs the SIGINT handler the run installed, no signal is sent). Green after, with `PATH` on the steward
  environment's `bin/`: the three Story files 107 passed; the package half 2902 passed, 4 skipped, 0 failed, its second
  segment 33 passed; `test_station_exclusions_only_shrink.py` 18 passed and `test_station_tests_trigger_map.py` 69
  passed; `ruff` and mypy on `pyforge.steward.preflight` clean. A first version of the `.gitignore` test, placed in
  `test_preflight_verdict_reuse.py`, failed the trigger-map ratchet (a package-half read outside the package,
  `red-I-...log`) and was dropped; the line is checked by hand and left as a `deferred:` entry. The steward live half was
  not re-run after round 2.
- **Not measured.** Which variable differed at 14:32Z: the journal never recorded it, so the build does not claim to know.
  No full `pr-preflight` was run (a build session does not run one), so the reuse has not been seen on a real push.

### Reviews and `done`, 2026-12-17 (the lead session)

- Three passes by one separate session (operator ruling (bx)). The full review: PASS, no send-back, one medium
  security deferral and lows. As it measured with the steward environment's `bin` on `PATH`: package half 2875 passed,
  4 skipped, 0 failed (the build's 22 package and 64 live failures were the missing `age-keygen` and the other tools
  of that `bin`); its second segment 33 passed; both ratchets 18 and 69 passed at both ends; 18 mutants, all killed;
  merged with Story 71.15 on a scratch clone, the combined preflight tests 1592 passed. The narrow re-review of the
  first fix: SEND BACK, because `tree.env_digest` still hashed the raw secret-like value. The verification of the
  keyed-digest fix, which the reviewer says is not a review round: PASS; a dictionary recovers nothing without the
  salt, the pinned digests `612827cfbdce973f` and `519c6649006bcf44` are reproduced, the salt file is 32 bytes, `0600`,
  reused, safe under twelve racing processes and ignored; the three Story files 107 passed; 11 salt mutants, 10 killed
  and 1 equivalent.
- The review's fact for the lead: the 14:32Z miss was `GH_TOKEN` presence, not the two variables this Story ignores;
  the deferral above holds it.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the medium security deferral is fixed now, a security exception to the review budget of
  operator ruling (bx); after the re-review's send-back, the digest keys a secret-like value with HMAC-SHA256 under a
  per-checkout `0600` salt in `.steward/`, and the verification reruns only the attack and the new tests;
  `PYFORGE_PREFLIGHT_BASE` joins `_REUSE_ENV_IGNORED` at integration (`972fb60225`), since no lane sees it and the base
  commit is already in the key; the merge with Story 71.15 keeps both sides of four `preflight.py` hunks.
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `e6b01979a5` (lane commits
  `e20f989157` to `1fe76edcd4`), then `972fb60225`.
- Open: two deferrals (above), the `.gitignore` line no test pins (low) and the token presence the reuse key keeps
  (medium, waiting on an operator ruling).

## Spec Change Log

- 2026-12-17, review round 1: the journal's `env_inputs` form of a secret-like input changed from a hash of its value to
  `set`; `reuse_miss` gained `values_not_journaled` and the printed line says "a secret-like input may differ". This did
  not by itself keep a dictionary from the secret: the digest still held the raw value (found in round 2).
- 2026-12-17, review round 2: the digest keys a secret-like value with a per-checkout salt (`hmac:` plus HMAC-SHA256,
  `.steward/preflight-digest.salt`, 0600, ignored), so neither `env_inputs` nor `tree.env_digest` lets a dictionary
  recover it. The digest is unchanged while no input is secret-like, so older records still compare; one with a
  secret-like input set differs from what the earlier build journaled, which costs one run once. `reusable_run`, the
  window and the receipt are unchanged; `tree_state` passes `repo_root` on. No Spec text moves.

## Criteria from v6 epics.md (Story 117.58)

As the operator who paid a full rerun on 2026-12-17 because the environment digest differed and the journal keeps only the digest,
I want the journal to name the digest's inputs and the reuse to hold when they match,
So that a push after a green run never pays a second full run for nothing.

**Type:** chore • **Effort:** S • **Deps:** none • **FR/AD:** STEWRD-CAP-154 (a push reuses the green verdict its tree already has); no AD moves
**Flag:** none (type chore)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py` (the reuse rule, about 484-530, and the journal record), `scripts/pre_push_preflight.sh` if the hook passes anything, and their tests
**Given** measured in the churn options report and its Fable pass (`~/.cache/pyforge-wave2-work/churn/fable-pass.md`, 2026-12-17): reuse needs an identical clean tree, HEAD, base, environment digest and day within 30 minutes; it fired 2 of 3 times on 2026-12-17, and the miss (14:32Z, 486 s) had a different environment digest that the journal cannot explain because it keeps the digest only
**When** the journal records the names (and values or hashes) of the digest's inputs, and the digest leaves out any input that does not change what a lane runs
**Then** a test plants two runs whose only difference is an input outside the digest and shows the second push reuses the first's verdict (red on today's code if the input is in the digest), and a planted real difference still forces a run; a miss names the differing input in the journal
**And** the reuse window and the receipt are unchanged
**Status:** in-review
