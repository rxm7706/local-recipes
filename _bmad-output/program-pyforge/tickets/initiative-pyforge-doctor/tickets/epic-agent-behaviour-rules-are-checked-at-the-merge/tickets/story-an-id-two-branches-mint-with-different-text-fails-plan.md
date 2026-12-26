---
title: "86.1: an id two branches mint with different text fails at the merge bar"
type: feature
ticket: 1
created: '2026-12-19'
status: done
story: 86-1-an-id-two-branches-mint-with-different-text-fails-at
spec: spec-pyforge-doctor
difficulty: 'medium'
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/id_mint_collision.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/**", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_id_mint_collision.py", "src/shared/packages/pyforge-doctor/tests/**", "scripts/detectors.py", "pixi.toml", ".github/workflows/detectors.yml", "docs/how-to/run-and-understand-detectors.md", "tests/scripts/test_detectors_doctor_sources.py", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/writer_lock.py
  - scripts/detectors.py
  - .github/workflows/detectors.yml
  - _bmad/method/scripts/tickets.py
warnings: []
---

<intent-contract>

## Intent

**Problem:** On 2026-12-19 two side sessions, each on its own branch, minted the same doctor capability id with different text, and nothing saw it before a merge would have. `ticket-trace` and `spec-lint` read one tree; no check compares the ids one branch adds with those another branch holds.

**Approach:** Operator ruling 2026-12-19 (ek), principle P5. A doctor source, `id-mint-collision`: the base is the merge base of `HEAD` and `origin/main`, resolved as the writer-lock source resolves it. The added ids are those the branch holds and the base does not: a requirement line `- <PREFIX>-(CAP|REQ)-<n>:` of an initiative ticket, an `[[epic]]` id of an initiative's `tickets.toml` (`Epic <n>` of that initiative), and an `[[entry]]` id of an epic's `tickets.toml` (`Story <epic>.<n>`). For each other local branch and remote-tracking branch whose tip `main` does not contain and whose tip is newer than the window (30 days by default, a flag of the source), the tips de-duplicated by commit, it reads the same files at the tip with `git show` and compares the text: the requirement line's clause, the Epic's title, the entry's title. The same id with different text is a FAIL naming the id, both branches and both texts; the same text passes. With no other branch readable it is the `id-mint-collision-unevaluable` WARN, a FAIL under `--fail-unevaluable`. It reports how many branches it read. It is registered as a repo-scope row of `detectors-ci` with a pixi task, and the Detectors job fetches the remote's branch heads at depth 1 before the blocking step, since only the tips' files are read.

Ledger key: `86-1-an-id-two-branches-mint-with-different-text-fails-at`. Type / Effort / Deps: feature / medium / none. Lane group: mechanize.

### Living CAP citations

- DOCTOR-CAP-110 (this Story builds it).
- DOCTOR-CAP-105 (the `ticket-trace` source, whose reading of the tree this source reuses).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe; doctor's sources exit 0, 2 or 130, never 1.
- Work in the Story's own worktree; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Build the fixtures as temporary git repositories inside the test; read no live branch in a unit test.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`.
- Never add an exemption or a baseline that clears a finding the Story could fix.
- Never write to a ref, fetch in the source itself, or read a branch's files from its working tree.

## Acceptance Criteria

1. On a fixture repository where two branches add one capability id with different text, the source exits 2 with a FAIL naming the id, both branches and both texts; the same for an Epic id and a Story id. Tests in `test_sources_id_mint_collision.py`, shown failing before the source exists.
2. Where two branches add one id with the same text, and where they add different ids, the source exits 0.
3. Where no other branch exists, it reports `id-mint-collision-unevaluable` and exits 0, and 2 under `--fail-unevaluable`.
4. A branch whose tip `main` contains, or older than the window, is not read; a test shows each.
5. `python scripts/detectors.py --list` shows the source at repo scope; `detectors-ci` runs it; `.github/workflows/detectors.yml` fetches the remote's branch heads before the blocking step.
6. On the operator's clone the source's wall time and the number of branches it read are recorded in the Result, and its findings are listed for the lead.
7. Doctor's two suites and `pyforge-doctor-aggregate-scripts-test` exit 0.
8. DOCTOR-CAP-110's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the id-map script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for DOCTOR-CAP-110.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_id_mint_collision.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-aggregate-scripts-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild detectors-ci` -- expected: exit 0

**Manual checks:**
- `lint-types`, `spec-surface-check` and `docs-currency-check` exit 0.
- The lead reads the live run's findings and clears each stale branch.

## Result

Built 2026-12-19 on branch `sr-86-1-id-mint`; a review the same day sent it back with two MEDIUM and five LOW findings, answered below under "Review fixes". Every Acceptance Criterion is met except 8, which is the lead's: the ledger and id-map rows wait for the writers (the `--append-row` writer of PR #2566, and `pyforge steward cutover plan --append`), as the lane brief says. Until they land, the `capability-ledger` source warns for the new capabilities, `DOCTOR-CAP-110` among them, and `detectors-ci` still exits 0.

### What was built

- `sources/id_mint_collision.py`, the `id-mint-collision` Source (`DOCTOR-CAP-110`): `gather(target, *, window_days=30, unevaluable_fails=False)`.
  - Minted ids: the requirement lines `<PREFIX>-(CAP|REQ)-<n>` of an initiative ticket, `Epic <n>` of an initiative's `tickets.toml` and `Story <epic>.<n>` of an epic's, those of `merge-base(origin/main, HEAD)..HEAD` that the base does not hold. Text compared with runs of white space collapsed: the requirement's clause, the Epic's title, the entry's title.
  - Other tips: every local and remote-tracking branch, de-duplicated by commit, not contained in `origin/main`, not contained in `HEAD`, not this branch's own upstream, committer date inside the window. Each is read through `git diff --name-status origin/main...<tip>` and `git show <tip>:<path>`; nothing reads a working tree, writes a ref or fetches.
  - Verdicts: one FAIL for each id and each other commit that holds it with other text, naming the id, both branches and both texts; else one OK row saying how many ids and how many branches were read (`branches_read` is in the evidence); `id-mint-collision-unevaluable` (a WARN, a FAIL under `--fail-unevaluable`) for an unresolvable `origin/main`, a store file of this branch that cannot be read, and no readable other branch while this branch adds an id.
- The store adapter gains the readers a source of git blobs needs: `requirements_in_text`, `breakdown_tables`, `tree_id`, `initiative_ticket_rel`, `breakdown_rel`, `epic_breakdown_rel` and `id_bearing_file`; `breakdown_tables` is now the one TOML reader of a breakdown, for a file and a blob alike.
- Registration: `Source.ID_MINT_COLLISION`, the report schema, `REGISTRY`, `DISPATCH`, the CLI flag `--window-days N` (this source only, at least 1) and `--fail-unevaluable`, the contract's Sources, Check codes, Inputs and CLI rows; `scripts/detectors.py` row `("id-mint-collision", "id-mint-collision-check")` (not advisory) and the pixi task `id-mint-collision-check`.
- `.github/workflows/detectors.yml`: a step that fetches the remote's branch heads, then the blocking step `id-mint-collision --fail-unevaluable`, both before the receipt step, which stays last.
- The two pages that describe the detectors, the two generated pages (regenerated by their generators), the compiled skill re-anchored in place at 0.1.8 as the 83.11 Story did (its `models.py` and dispatcher lines moved by 6 and 22), and the scoped stamps with their `Surface reconcile` lines.

### Red then green

Each command ran from the lane worktree; every verdict is the command's exit code.

| Tests | Red, before the source existed | Green |
|---|---|---|
| `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_id_mint_collision.py -q` (25 tests at the first hand-back, 33 with the review's: AC 1 to 4) | exit 2, a collection error, `ImportError: cannot import name 'id_mint_collision'` | exit 0, 25 passed |
| `... pytest .../tests/unit/test_sources_store.py -q -k "<the five new tests>"` | exit 1, 5 failed (`AttributeError`: the readers do not exist) | exit 0, the file's 66 passed |
| `... pytest tests/scripts/test_detectors_doctor_sources.py -q -k id_mint_collision` (the row, not advisory, its pixi task) | exit 1, the row is not in `_DOCTOR_SOURCE_TASKS` | exit 0 |
| `... pytest tests/scripts/test_detectors_doctor_sources.py -q -k detectors_job` (AC 5: the fetch before the gate, no `--depth`) | with the workflow reverted to its base text: exit 1, no gate step | exit 0 |

The tests also fail when the source is broken, shown by mutation (each run reverted after): the window ignored, a tip main contains read, a tip HEAD contains read, text never or always differing, no-other-branch read as OK, a Story keyed by folder slug, white space significant, and reading the working tree rather than blobs each turn at least one named test red (the last, 18 tests).

Registration tests of existing modules, each red before it was edited and green after: `test_models` (the closed Source set), `test_sources_dispatch`, `test_sources_registry` (the `degrade_on_exception` call sites and its docstring list), `test_source_independence`, `test_sources_hunk_survival_counts` (the `--fail-unevaluable` refusal message), `test_public_contract` (four tests, the contract rows) and `test_skf_domain_skill` (two tests, the skill's anchors).

### Exit codes of the done checks

Run from the lane worktree with the tree clean at `a9509c6db1`; the one commit after it changes this plan alone. The first run of `detectors-ci`, at the first hand-back, predated the lines that cited the incident's ids and read 0; the review found it reading 1 at the head, and the run below is the one at the fixed head.

| Command | Exit |
|---|---|
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` | 0 (3353 passed) |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` | 0 (1632 and 4 passed; load average 17 to 12 on 16 cores) |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-aggregate-scripts-test` | 0 (86 passed) |
| `pixi run --frozen -e pyforge-guild detectors-ci` | 0 at `a9509c6db1` (the `id-mint-collision` row and `ad_citation_check` pass; `chain-completeness` stays advisory) |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-guild spec-surface-check` | 0, after the scoped stamps |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources ticket-trace --fail-unevaluable` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-lint --fail-unevaluable` | 0 |
| `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` | 0 (34 passed; run at the first hand-back, no scribe file changed since) |

### AC 6: the live runs

On the operator's clone, with a head that mints ids (the lane branch, which carries the integration branch's 32 minted ids), from the source's own command, three runs: 9.5 to 9.6 s wall, 100 other branches read, no finding. As a `detectors-ci` row (run beside the other detectors): 19.5 s, 98 branches read, 31 ids minted, no finding. A head that mints nothing reads no branch and takes 0.5 s.

The 2026-12-19 case, read-only from the operator's clone (origin/main pinned back to the commit both branches were cut from, in a scratch clone sharing its objects, so no ref of the clone was written):

- The real tips: `claude/nervous-goodall-7b102e` mints the incident's first capability id; `claude/dreamy-montalcini-eb2fa1` holds the next number, because that session renumbered before it committed. With the real tips the source is OK (exit 0): the collision never reached a commit.
- The state before that renumbering, rebuilt on a scratch branch of that clone from the dreamy tree with its capability id renamed back to the incident's first: exit 2, a FAIL naming that id, both branches and both texts, from either side (each with `HEAD` on one of the two). About 9 s.

Both branches are now contained in `origin/main`, so a run on the live refs no longer reads them.

Findings for the lead: none for the lane branch. A pairwise survey of every unmerged tip of the last 30 days (each tip's own additions over its merge base with `origin/main`) finds 625 ids held with different text, 624 of them requirement ids and one an Epic (167); nearly all are the stale `v7-w2-*` wave branches (an old wording of ids the converted tree holds now) against the live branches. They bite only a pull request that mints an id one of them also holds. The lead clears them by deleting those branches or by letting them age out of the window; the Epic 167 pair is `capability-id-map-post-fold-rows` against the integration branch.

### Review fixes (the review of 2026-12-19, verdict CHANGES)

- MEDIUM 1, the lane head reddened `detectors-ci` alone: this lane was cut before the merge that defines the incident's two capability ids, so a plan that cites them by id fails `ad_citation_check`. The two live-run notes above name them in words (the incident's first capability id, the next number), and `detectors-ci` ran again at `a9509c6db1`: exit 0.
- MEDIUM 2, stacked branches: an id both this branch and another tip hold at `git merge-base HEAD <tip>` is inherited from a shared ancestor `origin/main` does not contain, so it is no second mint and a later wording of it on one side is not a collision (`_inherited`; each merge base is read once). Three tests, red before the change (3 failed, the independent-mint test passing as the guard), green after: a child that edits an inherited id is OK from either side (HEAD on the lane, HEAD on the parent), a tip below a stacked HEAD that is reworded is OK, and two branches stacked on one unmerged ancestor that each mint an id still FAIL. The integration branch's head, run with the new code: OK, 31 ids, 104 branches read, 16.7 s wall at load average 21.
- LOW 1, this branch's own upstream: a rewrite (an amend, a rebase) leaves the old tip under `origin` until the push, and it is not contained in the rewritten HEAD. `refs/remotes/<remote>/<this branch>` and the configured upstream (`for-each-ref --format=%(upstream)`) are skipped. Three cases (tracked under its own name, tracked under another, untracked with the same name under the remote), red before the fix (all three cases, 3 failed), green after; each half of the rule turns a case red when removed.
- LOW 2, a tip that cannot be read is not a tip that was read: a test where the only other tip is an orphan expects the `id-mint-collision-unevaluable` WARN with `branches_read` 0 and `branches_unreadable` 1 (a FAIL under the flag). The mutant that counted it as read survived the 25 tests; it fails this one.
- LOW 3 and LOW 5 are judgment calls 2 and 4 below, recorded as the lead accepts them.
- LOW 4, `pyforge-doctor-live-test`: exit 0 at the fixed head (1632 and 4 passed), at load average 17 falling to 12 on 16 cores, so `test_check_speed_budget` held its 5 s CPU budget; the review's four failures of that one test were under load of 15 to 30, and `doctor check` is not in the new source's path.

### Judgment calls and deviations

1. The plan says the Detectors job fetches the remote's branch heads "at depth 1". It does not: `git fetch --depth=1` into a clone of full depth truncates the fetched tips' history (a test on a scratch repository: 4 commits became 2, and the repository read as shallow), which would cut what the steps above and this source's own merge bases read, and the job's checkout is already `fetch-depth: 0`. The step is `git fetch --no-tags --prune origin '+refs/heads/*:refs/remotes/origin/*'`, no depth, and a test pins that no `--depth` is there. The source reads each tip's own merge base with `origin/main`, which a depth-1 tip would not have.
2. A branch that mints no id passes at once (the lead accepts this reading of AC 3): it is one OK row and reads no other branch, so a quiet repository with no other open branch does not fail every pull request under `--fail-unevaluable`. "No other branch readable" is the WARN only when the branch mints at least one id (AC 3's case). The lead may read AC 3 as always; the change is two lines.
3. A tip contained in `HEAD` is not another branch (a tip behind this branch, or a pull request's own head inside CI's merge commit): it holds an earlier wording of this branch's own ids.
4. Main's newer ids are not compared (the review's LOW 3; the lead accepts it as other gates' remit): an id that `origin/main` gained after the merge base is not this source's, since main is not a branch it compares, as the intent says. Git conflicts on the merge in the usual append-at-the-end case; whether `ticket-trace` or `spec-lint` flags a requirement line written twice in a clean merge was not tested.
5. The local `detectors-ci` and `pr-preflight` read the remote-tracking refs the clone last fetched, so a local run needs `git fetch` first; the page says so.
6. The skill re-anchor touches files other lanes of this effort touch too (the doctor lanes of 86.2 and 86.3 add Sources to `models.py` and the dispatcher). After they merge, a script that recomputes every citation from the base commit's lines does it again; the lead can run it instead of resolving the line numbers by hand.
7. The scoped stamps ran through six Specs (doctor, scribe, unifying-strategy, pyforge-core, marshal, steward), each exposing the next co-governor, as the stamps' own notes describe.
