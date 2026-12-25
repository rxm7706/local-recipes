---
epic: epic-the-estate-s-bmad-packages-come-from-conda-forge
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: steward Epic 173, the estate's bmad packages come from conda-forge

## Epic summary

- Tickets: Stories 173.1 to 173.4, all `done` (`tickets.py status` on the epic folder: total 4, done 4). No `built` row and no pending ticket. The commits run from `bf436258` to `3572711b`, all on 2026-12-24.
- Review rounds, from each result file's `## Review`: 173.1 a first build that stopped, then six reviews (five FAIL, the sixth PASS); 173.2 three (FAIL, FAIL, PASS); 173.3 two (`FAIL (code)`, then `FAIL (wording)`); 173.4 one (`FAIL (wording)`).
- Criteria: declared, the epic file's `## Requirements` and `## Done when`.
- Sources checked: the epic file, its `.memlog.md` and `tickets.toml`; the four Story and result files; `git log --grep '173\.'`; the steward initiative's `deferred-work-ledger.md`; `pixi.lock`, `docs/governance/bmad-module-set.toml`, `skills-lock.json` and the workflows that name a skill folder; the review reports of 173.1 rounds 1 to 6, 173.2 rounds 1 to 3, 173.3 and 173.4 (session files, not tracked; the later rounds' reports in part).

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a command that tracked code starts is one some environment holds.** Story 173.2 took TEA's conda package out of the lock while warden's scanner still looked `tea-test-review` up on `PATH`; its report did not say the scanner had not run, and only the first review found it (the 173.2 result file, `deferred:` and `## Review`). The same Story left `bmad-tea-install --help` in `upgrade.py`, which 173.3 replaced, and left `mybmad` with no launcher (`DW-steward-173-2-2`). Proposed: a meta-test that, for each executable a lock change removes, fails on tracked code that still names it in `which(...)` or an argument list.
2. **Automated check or brief rule: a page's command is run in the form that shows what it does.** Story 173.3's first build ran most of the pages' commands in their help form; its first review found that the TEA install command laid branch heads, `upgrade bmad-core` without `--apply` moved nothing, a `build.sh` exited 1, and a local npm install wrote into the repository root. `test_provision_install_class_playbook.py` now holds part of this. The second review noted an installer command with no module list and the typed `v7.3.0` of `docs/how-to/manticore-studio.md` as still unheld (the 173.3 result file, last paragraph). Proposed: the `verify` line of a Story that writes commands asks for each to be run, or marked not run.
3. **Reviewer guidance: the wording-failure rule is written where a later check can read it.** Stories 173.3 and 173.4 end on `FAIL (wording)`, the lead's corrections and no `Verdict:` line. Records of steward 179.1 and marshal 142.5 name an operator's rule of 2026-12-24 for closing so; the 173.3 and 173.4 records do not. `git grep` of `_bmad-output`, `docs`, `.agents/memory` and `AGENTS.md` for that rule found no decision line that states it. Proposed: one memlog decision, and each record closed under it names it.
4. **Reviewer guidance: cut a passage that fails twice.** The last three of 173.1's six rounds were corrections of one passage of its result file, and no code changed in them (result file, `## Review`). The passage restated in prose what two schemas and two commands accept. Proposed: `docs/reference/agent-brief-template.md` says that after a second failure the passage becomes the command and its output.
5. **Automated check: a comparison test fails when its source is missing.** With Skill Forge 14.0.2 installed, the two tests that compared the tree with the package skipped and the file exited 0 (the 173.1 result file, `## The first build`). Those two tests are gone. Proposed: review guidance, or a meta-test, against a `skipif` on an input the lock is meant to provide.
6. **Planning: read what the new build ships before minting a major move.** 173.1's first build stopped because the 14.0.2 conda package holds no skill folder (`bf436258`), and the Story was re-planned after a ruling (`d020649c`). Proposed: the ticket entry for a major move names what the new package holds.
7. **Tool economy: the session hook's refusal of quoted text.** A reviewer of 173.1 (round 2) had a follow-up grep refused by the hook's install rule, and a reviewer of 173.3 (round 2) had an append to its report refused because the text quoted package-manager commands. Proposed: the refusal says that the match was inside quoted text and names the file tools as the way to write or search it. The denial itself stays.

## Optional code follow-ups

- `test_preflight_scratch.py:304` interrupts its own process from a 0.3 second timer; on a loaded machine the interrupt ended the whole session once (the 173.2 result file). I found no ledger row for it.
- `DW-steward-173-2-2` lists what remains of `mybmad` and leaves out `src/platform/db/sqlmigrate-map.yaml:32` and `suite.py:251-256` (173.2, third review); both still stand.

## Verdict

`accepted-with-open-items`. What a closure check has to weigh, by `## Done when` line:

1. Stories done: holds.
2. The lock: holds as read on `2d7714bc`. The `conda:` records of `pixi.lock` that name bmad are `bmad-eval-quality`, `bmad-loop` and `bmad-method`, all from conda-forge; there is no `mybmad` record. The test's red run is recorded (173.2 result file); I did not run the test.
3. The module set holds `skf` at `v14.2.0` (`bmad-module-set.toml:186-190`) and `skills-lock.json` holds 17 entries of that repository at that ref. `skill-lock-check` exit 0 is recorded in the 173.1 result file; I did not run it.
4. The register: a test holds the version cells. The provisioning commands are **not all borne out**: the 173.3 result file says no install was run, and the dashboard builds were run against a stub `rattler-build`.
5. The filters: holds. In the three workflows that name `.claude/skills` as a path, each such line has its `.devin/skills` twin (`pyforge-station-tests.yml:1937` is a comment).

- Open deferred row of medium severity: `DW-steward-164-7-2`, no session has shown Skill Forge 14 compiling, exporting or updating a skill. The high row `DW-steward-173-2-1` reads `resolved` by warden Story 40.1.
- Open low rows: `DW-steward-164-7`, which waits for the operator on the amendment rules Skill Forge 14 does not check; `164-7-3` and `164-7-4`, verified as superseded and still `open`; `173-2-2` (the `mybmad` capability lines are the operator's); `173-3-5`.
- Requirement copies: the ten lines of the epic file equal the initiative ticket's lines.
- Not found: a review of the corrections that closed 173.3 (`023e72a8`) and 173.4, and in any of the four result files a `detectors-ci` or full `pr-preflight` at exit 0.

## Assumptions

- The scope is the epic alone. The marshal-only drift stage of the retrospective skill does not apply.
- No test, check or gate was run for this file; `tickets.py status` and reads of the tree are all that ran.
- The review reports are session files; what is taken from them is restated by Story and round because the files will not outlive the effort.
