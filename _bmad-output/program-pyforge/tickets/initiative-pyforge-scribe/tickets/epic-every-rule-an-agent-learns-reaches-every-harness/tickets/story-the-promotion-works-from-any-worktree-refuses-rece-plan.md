---
title: "46.2: the promotion works from any worktree, refuses receipts and secrets, and reports its lag"
type: feature
ticket: 2
created: '2026-12-19'
status: done
story: 46-2-the-promotion-works-from-any-worktree-refuses-receipts
spec: spec-pyforge-scribe
difficulty: 'medium'
flag-exempt: detector-or-gate   # the receipt, spent-state and secret refusals and the lag report are checks that judge; a gated check is a silent green (roster list)
surface: ["src/shared/packages/pyforge-scribe/src/pyforge/scribe/promote.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/models.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/promotion_lag.py", "src/shared/packages/pyforge-scribe/tests/**", "scripts/pre_push_preflight.sh", "pixi.toml", ".claude/memory/README.md", "docs/reference/agent-memory-lifecycle.md", ".agents/skills/pyforge-scribe/**", "docs/governance/flag-inventory/pyforge-scribe.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/promote.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py
  - .claude/memory/README.md
  - scripts/pre_push_preflight.sh
  - scripts/nic_config_secret_scan.py
warnings: []
---

<intent-contract>

## Intent

**Problem:** `scribe capture --promote` classifies a private note by the first match of four rules: a `promoted: true` stub, a stale path or bad frontmatter, six tone keywords, or else team-relevant. So it cannot tell a landing receipt or spent in-flight state from a rule; the 2026-12-19 audit's dry run proposed 155 notes, 75 of them project notes, with a median age of 104 days and 129 older than 30. It writes every rule through `capture()` into its type hub, never a topic hub. Its default source is derived from the working directory, and every worktree's derived folder lacks the one memory folder the primary checkout's has, so from a worktree it fails with "pass --source". It overwrites the note with a pointer stub and keeps none of the original body. No capture or promotion is scanned for secrets, and nothing measures how long a rule waits.

**Approach:** Operator rulings 2026-12-19 (ek), principle P3, and (em). The classifier gains two classes before team-relevant: `receipt` (a note whose description or body is dominated by merged pull requests, landed commits or closed rows) and `spent` (a project note whose state its own text marks finished or past), each by explicit rules the tests name. The proposal names a topic hub for each rule: the hub a note's frontmatter names, else one chosen from the hubs' `Read when` triggers, shown at the confirmation; the type hub only when no topic fits. The default source is derived from the primary checkout's path (the worktree's git common directory), so a linked worktree finds the same folder. The pointer stub keeps the original body below its pointer line. One pattern table of secret-shaped values (tokens, keys, password assignments, private-key blocks), read from an existing declared table rather than a copy, is applied to every capture's text and description and to each promoted note; a match exits with scribe's declared refusal code before any write and names the pattern, never the value. A lag check, a pixi task in `pyforge-guild`, lists each team-relevant note not yet promoted and its age in days and exits 0; `scripts/pre_push_preflight.sh` runs it after a green `pr-preflight`, as it runs `preflight-budget`, and its result never changes the push's verdict. It runs in no CI job and is no detector. The README's promotion and stub sections say what changed.

Ledger key: `46-2-the-promotion-works-from-any-worktree-refuses-receipts`. Type / Effort / Deps: feature / medium / none. Lane group: mechanize.

### Living CAP citations

- SCRIBE-CAP-40 (this Story builds it).
- SCRIBE-CAP-1 (capture and promotion into team memory, which this Story repairs).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree, and run `scribe capture` from it, never from the primary checkout; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Test the classifier on synthetic notes only; copy no private note's text into a fixture.
- Use scribe's declared exit codes; a new refusal takes a declared code.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`; never hand-edit `MEMORY.md` except to add a new hub's line.
- Never print or log a matched secret value.
- Never run the lag check in CI or let it fail a push.

## Acceptance Criteria

1. A receipt-shaped note and a spent-state note are classified `receipt` and `spent`, and a rule note `team-relevant`; each case a unit test shown failing on today's code first.
2. A promoted rule lands in the topic hub its note or the proposal names; a test reads the hub's `## Entries`.
3. From a linked worktree the default source resolves to the primary checkout's derived folder; a test builds the two checkouts in a temporary repository.
4. After promotion the source stub holds the original body below its pointer line; a test compares the bytes.
5. A capture whose `--text` or `--description` holds a secret-shaped value, and a promotion of such a note, exit with the declared refusal code and write nothing; the message names the pattern only.
6. The lag check lists a fixture's unpromoted notes with their ages in days and exits 0; `scripts/pre_push_preflight.sh` calls it after a green `pr-preflight`, and a test shows its failure leaves the script's exit code unchanged.
7. `.claude/memory/README.md` and `docs/reference/agent-memory-lifecycle.md` describe the new behaviour; `docs-currency-check` exits 0.
8. Scribe's two suites and `test_exit_codes_match_the_exit_declaration.py` exit 0.
9. SCRIBE-CAP-40's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the fold script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for SCRIBE-CAP-40.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_exit_codes_match_the_exit_declaration.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild docs-currency-check` -- expected: exit 0

**Manual checks:**
- On the operator's machine, the lag check's count and median age are quoted in the Result beside the audit's 155 and 104 days.
- `lint-types` and `spec-surface-check` exit 0.

## Result

Built 2026-12-19 on the lane branch `sr-46-2-promote-cli`, cut from the integration branch `shared-rules-2026-12-19` at
`e19c141a92`. Every test below was written first and run against the unchanged scribe source, then against the branch;
nothing in the operator's private memory was written, moved or deleted (the tests build their own folders under a
temporary directory, and the one run on the real folder, in § *On the operator's machine*, only reads).

### Facts of the audit, re-verified

- **The default source came from the working directory.** `default_user_local_root()` encoded `Path.cwd()`. On this machine
  only the primary checkout's encoded folder holds an auto-memory folder; no worktree's own encoded name does. The new
  test fails on the unchanged tree with the worktree-derived path.
- **`personal` was six keywords and the classifier had four rules.** `_PERSONAL_KEYWORDS` held six words; the rules were
  promoted, stale, personal, else team-relevant.
- **A rule landed in its type hub only.** `apply_promotion()` called `capture()` with no `hub`.
- **The stub kept nothing.** `write_pointer_stub()` overwrote the note with frontmatter and one line.
- **No secret scan ran** in `capture()`, the CLI, `promote.py` or `transcripts.py`.

### What changed

- `promote.py`: `primary_checkout()` finds the primary checkout from a linked worktree's `.git` file and its `commondir`,
  with no `git` process; two classes, `receipt` (rules `description-is-a-receipt`, a project note only, and
  `body-is-mostly-receipts`) and `spent` (a project note; `finished-status`, `in-flight-handoff`), each named in the
  reason the proposal prints; a topic hub for each rule (the note's `hub:`, else the best `Read when:` match, else the
  type hub; an unknown named hub makes the note `stale`); `write_pointer_stub()` keeps the original body below the
  pointer line, byte for byte, and is idempotent on a stub; `apply_promotion()` scans every note before its first write.
- `secret_scan.py` (new): reads steward's `_SECRET_PATTERNS` from `keys.py`'s source with `ast`, as
  `scripts/nic_config_secret_scan.py` does, so there is no copy, and adds the one pattern steward lacks,
  `password-assignment`. A table it cannot read refuses, never passes. `capture()` calls it before any write.
- `promotion_lag.py` (new) and the verb `scribe promotion-lag [--source] [--limit]`: the notes a promotion would propose,
  each with its age in days (the frontmatter `modified:` stamp, else the file time), oldest first; writes nothing; exits 0.
- `cli.py`: the proposal names each rule's hub and why; a note with a secret refuses the whole promotion with exit 2
  before the proposal is shown; `--transcripts` leaves a candidate with a secret out, with a warning, since a transcript
  cannot be cleaned at its source.
- `scripts/pre_push_preflight.sh` runs the pixi task `scribe-promotion-lag` after a green `pr-preflight` and the
  `preflight-budget` report, with `|| true`.
- Documents: the team-memory README, `docs/reference/agent-memory-lifecycle.md`, the scribe contract (the verb, the
  refusals), the pre-push how-to, the two generated pages that list tasks and verbs, and the compiled scribe skill.

### Red, then green

"Unchanged" is the Story's start commit `ea078e02b3`, its scribe source extracted to a scratch folder and put first on
`PYTHONPATH`; the tests are the branch's. Each command is run from the repository root.

| AC | Command (`PYTHONPATH=<tree>/src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest ... -q`) | Red (unchanged source) | Green (branch) |
| --- | --- | --- | --- |
| 1, 2, 3, 4 | `tests/unit/test_promote.py` | a collection error, exit 2: the file imports `pyforge.scribe.secret_scan` at module level, which the start tree lacks. With a two-line stand-in for that module the file as it now stands runs 28 failed, 35 passed, exit 1 (the receipt, spent, topic-hub, worktree, stub, secret, enforcement and unreadable tests fail; the guards for rule notes pass on both). The first build measured 14 failed, 30 passed on a smaller file | 63 passed, exit 0 |
| 5 | `tests/unit/test_capture.py tests/unit/test_cli.py` | 8 failed, 98 passed, exit 1 (secret in text, in description, in a promoted note, the transcript candidate, the proposal's classes and hub) | with the other changed unit files: 181 passed, exit 0 |
| 5 | `tests/unit/test_secret_scan.py`, `tests/meta/test_secret_scan_reads_the_declared_table.py`, `tests/unit/test_promote.py` | 3 collection errors (no `pyforge.scribe.secret_scan`), exit 2 | passed, exit 0 |
| 5 | `tests/unit/test_cli.py -k secret_table_that_cannot` | 3 failed, exit 1 | 3 passed, exit 0 |
| 6 | `tests/unit/test_promotion_lag.py` | 1 collection error (no `pyforge.scribe.promotion_lag`), exit 2 | 143 passed with `test_cli.py` and `test_promote.py`, exit 0 |
| 6 | `tests/scripts/test_workflows_and_scripts_do_what_they_name.py -k promotion_lag` (the hook run in a temporary repository against a fake `pixi`; no workflow or action names the task), run with `pytest` from `-e pyforge-guild` | against the Story's start tree extracted to a scratch folder: 3 failed, 2 passed, exit 1 (the two that pass are guards: a red preflight still refuses, no workflow names the task) | the whole file: 25 passed, exit 0 |
| 6 | `tests/meta/test_promotion_lag_is_advisory.py` (the task is declared once, in `guild-tasks`, says it is advisory, and nothing depends on it) | on the tree before the task was added: 1 failed, exit 1 | 2 passed, exit 0 |

The Story's own verification commands, on the branch:

| Command | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` | 0 (722 passed, 5 skipped, after the review round) |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` | 0 (492 passed, 1 skipped, after the review round) |
| `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_exit_codes_match_the_exit_declaration.py -q` | 0 (2 passed) |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-coverage-gate` | 0 (five touched modules at or above 80%) |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 0 |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `python -m pyforge.doctor.sources ticket-trace --fail-unevaluable` and `spec-lint --fail-unevaluable`, in `-e pyforge-guild` | 0 and 0 |

`docs-currency-check` first exited 2 on the branch for the two generated pages (`docs/how-to/pixi-tasks.md`, the new
task; `docs/reference/station-cheat-sheet.md`, the new verb) and for `docs/how-to/cut-over-to-bmad-v7.md`, whose source
`scripts/pre_push_preflight.sh` moved. The two pages were regenerated with their generators; the cut-over page's one
sentence about the hook (it runs the full `pr-preflight` before a push and skips only preserve and archive tags) was
read again and still holds, so its `verified:` moved to 2026-12-19. The pre-push how-to gained the two lines that say
the hook prints the two advisory reports.

The existing steward test `tests/scripts/test_workflows_and_scripts_do_what_they_name.py` pinned the hook's two calls
exactly; its expectation gains the third call, and the Story's hook tests live in the same file (25 tests, exit 0).

Two suites outside scribe's caught what its own did not, and both are fixed. `pyforge-core-live-test` (exit 0, 2291
passed) first failed `test_exception_root_sole_ownership.py`: the secret scan's two exceptions named `ValueError`
without `PyforgeError`; they now derive from both. `pyforge-steward-live-test` (exit 0, 2432 passed, 4 skipped) first
failed its CI trigger-map meta test: the hook tests, first written in scribe's live half, read `.github`,
`scripts/detectors.py` and the hook, which the scribe live job's path filter does not carry, and the map's rule is that a
read the filter should not carry is removed from the test; they moved to the script tests, which already fire on those
paths, and scribe's meta test keeps only what reads `pixi.toml`.

### Review round (the review of 962cd449b0 answered, one commit per item)

Each item's tests were written first and run on the tree as the previous commit left it (recorded exit codes: red, then
green). `LOW-2` (SCRIBE-CAP-40's wording) and `LOW-3` (the stub's frontmatter) are left as the review leaves them.

| Item | Change | Red | Green |
| --- | --- | --- | --- |
| MEDIUM-1 | Only `#NNN` and a commit id count as a pull-request id (the bare words `PR` and `pull request` no longer do); `body-is-mostly-receipts` applies to project notes only; a note opts out of the receipt and spent checks with `hub: <name>` or `promote: true`, read before both and named in the proposal (`[team-relevant] ... (receipt and spent checks skipped: promote: true)`); the comment above the rules is corrected; guard tests for the review's three-line feedback rule and for a note that names its hub; `promotion-lag` prints `left out: N receipt, M spent` | 10 failed, 148 passed, exit 1 | 653 passed (unit), exit 0 |
| NEW: enforcement | `scribe capture --enforcement "<tier> — <enforcer>"`, tier `detector`, `hook` or `prose` (`--` or `-` may stand for the dash); `capture()` writes `Enforcement: <tier> — <enforcer>` as the record's last paragraph; a feedback record given none gets `Enforcement: prose — <its description>`; a project or reference record only when given; an invalid tier, two lines, or `--enforcement` beside a line in `--text` exits 2 before any write; the proposal shows the line a promoted feedback record will end with; documented in the team-memory README, the lifecycle page, the station-CLI how-to, the package README, `agents-md-on-trigger.md`, the contract, the skill, and `MEMORY.md`'s capture form (still 35 lines) | 25 failed, 168 passed, exit 1 | 1197 passed (all scribe tests), exit 0 |
| LOW-1 | A topic hub needs two of its own words (words two hubs share are dropped) in the note's description or name, at least weight 6; a thinner match falls back to the type hub | 4 failed, 57 passed, exit 1 | 61 passed, exit 0 |
| LOW-4 | An unquoted password value that starts like an attribute access, a call or an index (`os.environ[...]`, `process.env.X`, `get_password()`) is code, not a value; a quoted value is still a value | 5 failed, 22 passed, exit 1 | 1209 passed (all scribe tests), exit 0 |
| LOW-5 | A note that is not UTF-8 text, or cannot be opened, is `stale` with the reason `unreadable: ...` in the proposal and named under `unreadable, skipped:` in the lag report; the verb still exits 0 | 5 failed, 170 passed, exit 1 | 1214 passed (all scribe tests), exit 0 |
| LOW-7 (finding) | `secret_findings` scans each note once, whole, and reports `the note matches the '<pattern>' secret pattern (line N)` once | 3 failed, 153 passed, exit 1 | 1214 passed (all scribe tests), exit 0 |
| LOW-7 (timeout) | the hook cuts the lag call off after `PYFORGE_PROMOTION_LAG_TIMEOUT` seconds (default 60) where `timeout` exists | 1 failed in 30 s (the fake task sleeps 30 s), exit 1 | 26 passed in the script-test file, exit 0 |
| LOW-6 | the first row of the red table above | (documentation) | |

Wrong-hub rate (LOW-1). The audit's reviewer judged 6 of a seeded sample of 28 wrong with the first bar (21%). I ran the
first bar again over the 100 notes the real folder offers, read-only, on a seeded sample of 28 (seed 46): 7 wrong (25%),
3 notes of 100 fell back to a type hub. With the final bar the same sample has 3 wrong (11%), and a fresh seeded sample of 28
(seed 7) has none that I judge clearly wrong, one borderline; 41 of the 100 notes fall back to a type hub, where the
first bar fell back for 3. That is the price: a filed-by-topic hub is now right about nine times in ten, and four in
ten notes are filed by type until their author adds `hub:` to the private note. The judgments are mine, read from each note's
description against the hub's `Read when:` line; they are not a measurement a second reader has repeated.

On the real folder after the round: 350 scanned, 100 await promotion (median age 101 days, oldest 238), 24 notes classified
`receipt` and 22 `spent` (all project notes; none of feedback or reference), 124 `stale`, 79 already promoted, one
personal. The three notes that moved from `receipt` to `spent` are two whose description said "N PRs merged" with no
number and one that says COMPLETE; none left the left-out set.

Final exit codes of the round, all 0: `pyforge-scribe-test` (722 passed, 5 skipped), `pyforge-scribe-live-test` (492 passed,
1 skipped), `pyforge-scribe-coverage-gate`, `test_exit_codes_match_the_exit_declaration.py` (2 passed), the compiled-skill
anchor test and the public-contract test (15 passed), `test_spec_not_behind_memlog.py` (34 passed),
`tests/scripts/test_workflows_and_scripts_do_what_they_name.py` (26 passed), `pyforge-core-live-test` (2291 passed),
`pyforge-steward-live-test` (2432 passed, 4 skipped), `lint-types`, `docs-currency-check`, `memlog-fidelity-check`,
`ticket-trace --fail-unevaluable`, `spec-lint --fail-unevaluable`, `spec-surface-check` (five scoped stamps again, one per
governing Spec), `capability-ledger-check`, and `scripts/harness_projection.py` (clean). `scripts/harness_projection.py --write`
changed no path: this lane's base renders only the Cursor rule from the invariants card and holds no copy of `MEMORY.md`, so
after Story 46.4 merges the generator has to be run once more for the `MEMORY.md` line the round changed.

### Re-review round (MEDIUM-A and LOW-A, one commit each)

The re-review found one new MEDIUM in the enforcement item: `capture()` validated an `Enforcement:` line in `--text` with the
loose grammar of `--enforcement` (`-` and `--` for the dash, collapsed spaces) but wrote the text as typed, so a line capture
accepted could be one Story 46.3's check rejects; a promotion checked each note's line only inside `capture()`, so a bad line in
the middle of a batch left the notes before it written and stubbed; and the proposal printed the default line for a note that
already held one. Each is fixed with its tests written first (recorded in the lane's scratch, one red run per item):

| Item | Change | Red | Green |
| --- | --- | --- | --- |
| MEDIUM-A.1 | `capture()` rewrites the one `Enforcement:` line of `--text` to `Enforcement: <tier> — <enforcer>` (one space either side of an em dash, whatever it was typed with: `-`, `--`, extra spaces, none after the colon), every other byte of the text as it was; a line it cannot read is still refused. Tests: five typings land canonical (one `Enforcement:` line, checked against `^Enforcement: (\S+) — (\S.*)$`), a canonical line is written unchanged and not doubled, a project record's line is rewritten too | 6 failed, 46 passed | 1221 passed, exit 0 (all scribe tests) |
| MEDIUM-A.2 | `apply_promotion` checks every promotable note's line before its first write; one `ValueError` names every bad note and says nothing was written. Tests: a three-note batch with a bad middle note writes nothing, stubs nothing and names only that note; two bad notes are both named; the CLI exits 2 naming the note with the memory tree and the sources unchanged | 3 failed, 156 passed | 1224 passed, exit 0 |
| MEDIUM-A.3 | The draft carries the note's line in its written form, and the proposal prints the default line only when the rewritten text holds none. Tests: a hyphen-typed line is drafted and promoted canonical; the proposal shows exactly one `Enforcement:` line for a note that has one and for one that has none | 2 failed, 159 passed | 1226 passed, exit 0 |
| LOW-A | the skill's mutual-exclusion sentence lists `--enforcement` | (documentation) | |

`capture.py` moved again, so the compiled skill's line anchors were remapped in the MEDIUM-A.1 commit (4 anchors, 3 provenance
lines; every old and new line read equal); `cli.py` did not move in the others.

Final exit codes after the re-review round, all 0: the three changed unit files (213 passed), `pyforge-scribe-test` (734 passed,
5 skipped), `pyforge-scribe-live-test` (492 passed, 1 skipped), `pyforge-scribe-coverage-gate`, the compiled-skill anchor and
public-contract tests (15 passed), `test_exit_codes_match_the_exit_declaration.py`, `test_spec_not_behind_memlog.py`,
`lint-types`, `spec-surface-check` (three scoped stamps), `docs-currency-check`, `memlog-fidelity-check` and
`tests/scripts/test_workflows_and_scripts_do_what_they_name.py` (26 passed).

### On the operator's machine

`scribe promotion-lag --limit 0`, run read-only from this worktree, read the one auto-memory folder the primary checkout
names: 350 notes scanned, 100 await promotion, median age 101 days, oldest 238, 83 of them older than 30 days; it exited
0. The audit's dry run, with the classifier before this Story, proposed 155 notes with a median age of 104 days and 129
older than 30. Of the 55 fewer, 27 notes are now classified `receipt` and 19 `spent`, all project notes; the other nine
are not attributed (the stale-path check reads the tree it runs in, and this worktree's tree is not the one the audit
read). The run only reads: `measure()` calls the classifier, which writes nothing.

### For the lead and the operator

- **AC9 is the lead's.** This lane's base already carries SCRIBE-CAP-40's ledger and id-map rows, and
  `capability-ledger-check` exits 0 ("986 live CAP extract(s) match the ledger's 986 row(s)"); this Story touches neither
  file. The ledger row still reads `mode: B-only` with the note "never built"; as with SCRIBE-CAP-39's after Story 46.1,
  moving it to `rebuild` under `modes.md` rule 10 is the lead's act once the Story is `done`.
- **The refusal code is 2.** Scribe's declared exit domain is `ok` 0, `drift` 1, `could-not-run` 2, and it has no `refusal`
  member (steward's is 3); every refusal scribe already makes (an unknown hub, a blank description, a lock timeout) is 2,
  so the secret refusal is too, and `test_exit_codes_match_the_exit_declaration.py` holds the set at 0, 1, 2.
- **AC4 and the CAP's wording differ.** SCRIBE-CAP-40 says the promoted record holds the original text; AC4 and the
  Approach say the source stub keeps it below its pointer line. This Story builds AC4: the team record holds the
  team-voice rewrite only, so a checked-in record never carries a first-person note, a commit id the rewrite strips or a
  value the scan has not judged.
- **The skill is re-anchored and described, not recompiled.** The compiled scribe skill cited `cli.py` and `capture.py`
  by line; 13 provenance lines and 19 AST anchors moved to the same definitions and 45 source-range anchors to the same
  code (each old and new line read equal). The verb table, the promote paragraph, the CLI block and the CLI-contracts
  reference say the new behaviour. `promotion_lag_cmd` is not added to the skill's export list: that is a Skill Forge
  update (`skf-update-skill`), the operator's step.
- **Generated pages regenerated at done:** the flag inventory and the roadmap read a Story's `done` status, so they are
  left to the lead's regeneration after the lane merges.
