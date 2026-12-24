---
epic: epic-the-local-preflight-catches-what-ci-catches
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: steward Epic 169, the local preflight catches what CI catches

## Epic summary

- Tickets: one Story, 169.1, `done` (`tickets.py status` on the epic folder: total 1, done 1). No `built` row and no pending ticket. The Story has a plan and no Story file (`file: null`).
- Criteria: declared, the epic file's `## Requirements` (`STEWRD-REQ-75`, `STEWRD-CAP-208`) and `## Done when` (`epic-the-local-preflight-catches-what-ci-catches.md:28-35`).
- Sources checked: the epic file, `tickets/tickets.toml` and the plan; `.pre-commit-config.yaml`; `preflight.py`, `preflight_ci.py`, `preflight_receipt.py` (the named functions); `test_preflight_ci_job_setup.py` and the skip rule of `test_precommit_ruff_fix.py`; `pyforge-station-tests.yml`; `capability-ledger.yaml`; every initiative's `deferred-work-ledger.md`. The epic has no `.memlog.md`.
- Commits: `05e638db67` (the hook), `20c392d3f0` (the preflight), `d68ca298` and `5aff9314` (the review's two fixes), `9ea840ad` (the Story closed). `git log` shows no later change to `preflight.py` or `precommit_ruff_fix.py`.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: the tests that drive the real `pre-commit` skip where the suite runs in CI.** The review's main finding showed only under real `pre-commit`: the first hook staged its fixes, and a partly staged file then failed the commit (the plan, `:194-199`). The cases added for it skip when no `pre-commit` is found, and `pyforge-steward`, the environment CI's steward jobs install (`.github/workflows/pyforge-station-tests.yml:1780`), does not carry it (the plan, `:205-206`; `PRE_COMMIT_SKIP` in the test). Unless the runner has its own `pre-commit` on `PATH`, which I did not check, CI never runs them. Proposed: `pyforge-steward` takes `pre-commit`, or those cases move to a lane whose environment has it and fail, not skip, without it.
2. **Brief: a hook is tested through the tool that runs it, from the start.** The first tests called the script directly and passed while the hook broke `pre-commit`'s restore of unstaged work. Proposed: the brief for a hook Story names a commit through the real `pre-commit`, with a partly staged file, as a required case.
3. **Reviewer guidance: a check that compares with `origin` asks `origin`.** The first containment check trusted `refs/remotes/origin/main`, which a fetch had not moved, so a head missing new commits could earn a receipt (the plan's Review fix; `5aff9314`). Proposed: the rule goes into `docs/reference/agent-brief-template.md`.
4. **Automated check: a Story closed with two reds left as another station's.** At build, steward's live-tree half failed once (`DOCTOR-CAP-113`) and `spec-surface-check` exited 2 on a mason file (the plan, `:223-225` and `:234-237`), against the plan's criterion 9. Doctor Story 59.9 is `done` today; I did not re-run either check. Proposed: a base that is red on arrival gets a ledger row in the owning station before the Story is marked `done`.
5. **Tool economy: a new capability's side files are found one red gate at a time.** The live gates asked for a trigger-map declaration, an `oracle-map.md` row, a regenerated test architecture and eleven re-verified pages (the plan, `:189-192`). Steward Epic 167's retrospective (item 3) proposes one task for this.

No plan section states the review's verdict; a "Review fix" paragraph records its findings. The epic file has no `status:` key although its Story is `done`; steward Epic 171's retrospective (item 2) already proposes the check.

## Optional code follow-ups

- `CI_LANE_SETUP` is checked against two forms only: an earlier `*-install` step and a step's literal `env:` (`test_preflight_ci_job_setup.py`, its docstring). A CI job that sets something another way is not seen.

## Verdict

`accepted-with-open-items`. `## Done when` holds as far as the tracked code shows: Story 169.1 is `done`; the hook `ruff-fix-staged` is in `.pre-commit-config.yaml:34`; `preflight.py` keeps the lint lanes (`never_skipped_by_path`, `:972`), has `--fix` (`run_fix`, `:1074`) and the CI setup table (`CI_LANE_SETUP`, `:164`); `preflight_receipt.py:375` asks `preflight_ci.head_contains_base` before it posts a receipt.

What a closure check has to weigh:

- No test or suite ran in this pass. The proof is the plan's recorded exit codes, and two of them were not 0 (item 4).
- The epic's Outcome says a green full preflight means a head CI tests the way the preflight did. The run still exits 0 on a head that lacks `origin/main`; only the receipt is withheld and a warning printed. The epic's own boundary says the receipt is never the run's verdict, so a reader of the exit code alone is not told.
- The real-`pre-commit` cases (item 1): whether anything that gates a merge runs them.
- The hook is a `language: script` entry, so each worktree runs its own copy; a worktree older than 2026-12-20 has no such hook. Steward Epic 171's retrospective (item 1) proposes a check for that.

Open deferred rows that name the epic: none found in any initiative's ledger.

## Assumptions

- The scope is this epic alone.
- "Run what CI runs" in `STEWRD-REQ-75` was read as the Story's four gaps, which the Dream entry names, not as every step of every CI job.
- I read the code that each bullet names, not the whole of the three preflight modules, and no CI log.
