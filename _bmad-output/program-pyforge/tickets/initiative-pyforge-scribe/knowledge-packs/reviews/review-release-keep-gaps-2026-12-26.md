# Release Keep's gaps before building, and the surfaces

Three fresh sessions read the work after ruling 45 on 2026-12-25 and 2026-12-26: commit `f5f489b1` (the sixteen gaps),
`70176c20` (the answers to the first, and the shared page's rules for a first release), and `a65ef9f8` with `345de028`
(the answers to the second, and the Story surfaces). None wrote what it read, and none changed anything. Their findings
follow as they wrote them, but for one spine citation given its qualified form. What became of each comes first.

## What became of each

| Read | Finding | Outcome |
|---|---|---|
| `f5f489b1` | 1 | Fixed: a risk of score 6 or more that names nothing is open |
| `f5f489b1` | 2 | Fixed: the release job and Story 70.3 run the workflow script on the real workflow |
| `f5f489b1` | 3 | Fixed: Story 70.3 makes each stale record again, or has it waived |
| `f5f489b1` | 4 | Fixed: Story 56.4 is built with `--hold-landing` |
| `f5f489b1` | 5 | Fixed: a comparison script with fixtures, run in the release job and before the tag |
| `f5f489b1` | 6 | Fixed: the history checks are gates run in a checkout and fail without history |
| `f5f489b1` | 7 | Fixed: the PRD's check for INV-6 |
| `f5f489b1` | 8 | Fixed: the author rule holds for the waivers |
| `f5f489b1` | 9 | Fixed: Story 69.1 lays the maintainer's name, and no e-mail address |
| `f5f489b1` | 10 | Fixed: `pip-audit` reads a requirements file exported from the lock |
| `f5f489b1` | 11 | Fixed: the test runs the commands after the install |
| `70176c20` | 1 | Fixed: interrupted writes recover in Stories 56.3, 58.2 and 62.1 |
| `70176c20` | 2 | Fixed: the dispatching session writes the Alone record after the runs |
| `70176c20` | 3 | Fixed: each new workflow rule is shown failing on a fixture |
| `70176c20` | 4 | Fixed: an export that lacks a package fails the gate |
| `70176c20` | 5 | Fixed: the rule says a test lane |
| `70176c20` | 6 | Fixed: the hand-over file names the exception and says every line |
| `70176c20` | 7 | Fixed: the spine names PRD 1.7.1 |
| `345de028` | 1 | Fixed: the four paths are in the surfaces and the policy entries. Scribe's scope mode is `warn`, so an outside path would have warned and not blocked |
| `345de028` | 2 | Fixed: the test design and Story 70.1 name what `gate-release` reads |
| `345de028` | 3 | Fixed: Stories 69.1 and 56.4 name their workflow files |

No further check read the last three fixes. After them, the full gate reds a policy glob with no tracked file, so
marshal's test lists the two planned paths until Story 69.1 makes them.

## Review of commit f5f489b1 (knowledge packs, release Keep, gaps before building)

Path keys, all under the repository worktree:

- `K` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe`
- `TD` = `K/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md`
- `PRD`, `SPINE`, `HANDOVER` = the PRD, architecture spine and hand-over file under `K/knowledge-packs/`
- `70.1`, `70.3`, `70.4`, `56.4` = the Story files under `K/tickets/` (the Verify line is line 24 in each)

### Blocker

None found.

### Should fix

1. `70.1:24` (and `TD:256`). The gate calls a risk open only while "a test or a record that its entry names is missing
   or fails". An entry that names nothing is therefore never open, so a risk of score 9 or 6 with an empty list passes.
   Only the entries of R-02, R-13 and R-18 are prescribed.
   Fix: say that an entry of score 6 or more that names no test and no record is open, and show it with a fixture.

2. `56.4:24`, `70.1:24` ("The entry of R-18 names the tests of Story 56.4's script alone"). The script's tests run on
   fixtures, and the script runs on the real workflow only by hand while 56.4 and 70.1 are built. A later edit (a wider
   tag filter, an unpinned action, a second job with `id-token`) passes every gate, with R-18 and INV-6 still green.
   Fix: 70.3 runs the script on the real workflow at the commit to be tagged, before the tag, and records the exit value.

3. `70.1:9` with `TD:266-268`. The records of 61.3 and 62.3 are made before 70.1, and 70.1 (help text, exit codes,
   `--version`, sandbox, scan findings, the 5 second budget) or a rehearsal fix in 70.2 is likely to change `src/`.
   `gate-release` then refuses those records, and no Story redoes the person's walk or the three sessions, so the only
   way through is a waiver.
   Fix: 70.3 says that each record that `gate-release` calls stale is redone on the release candidate before the tag
   (and `HANDOVER`'s acts table names it).

4. `56.4:24` and `56.4:36`, `HANDOVER:33-34`. 56.4 now needs a workflow run on its pull request and the run's address in
   the result file, but a dispatched session does not push, and only 69.1 and 70.1 say to build with `--hold-landing`.
   Without it marshal merges once the checks are green and the result file never holds the run.
   Fix: give 56.4 the Notes line that 70.1 has, and name 56.4 at `HANDOVER:34`.

### Small

5. `TD:154` and `TD:159`, `70.1:24`. The comparisons of `gates/lines.toml` with the PRD and of `gates/risks.toml` with
   the register run once, by command. No test fails for a risk left out or removed later, although `TD:154` says "Story
   70.1 shows each one failing", and nothing reads the PRD version that `lines.toml` names.
   Fix: 70.3 runs both comparisons again before the tag and records them; correct the sentence at `TD:154`.

6. `PRD:344-345` (INV-1, "read nothing outside itself") and `SPINE:209`, against `70.1:24`. The gate reads the git
   history of each signed record, which is outside the folder. A copy of the folder alone has no history, so there the
   gate must fail or skip the author check.
   Fix: say that the history checks are release gates run in a checkout, not lanes of INV-1's copy test, and that they
   fail where there is no history.

7. `PRD:361-364` (INV-6, "the release workflow starts on that tag form only"). 56.4 and knowledge-packs:AD-14 now also start it on a
   pull request.
   Fix: "publishes on that tag form only; a pull request run publishes nothing".

8. `TD:263-268`, `70.1:24`. The author check covers records only. A waiver that lets a stale record, a known
   vulnerability or an open risk of score 6 through can be written by any session; "of the operator's" is only a field.
   Fix: apply the author rule to `gates/waivers.toml`, with a fixture.

9. `70.1:24` ("the maintainer the folder's `pyproject.toml` names"). No Story lays that field, or says whether the name
   or the email is matched.
   Fix: 69.1 adds `maintainers` with an email, and the check compares the commit's author email.

10. `TD:281-282`, `70.1:24`. `pip-audit` does not read a pixi lock (from its documented inputs; not run), so "the
    package's locked dependencies" names nothing it can read, and the builder decides what is audited.
    Fix: name the input, for example the run dependencies exported from the lock as a requirements file.

11. `70.4:24` ("A test runs the getting-started commands, in order"). The section starts at install, which a test
    cannot run before publication or without a network, and a first red check also needs a file to be edited.
    Fix: "the commands after install, with the edits that the section states".

### The sixteen items

| Item | Status | Note |
|---|---|---|
| A1 | Partly | Sandbox, jobs by name and a removed line are answered; a risk left out and the PRD version are not (findings 1, 5) |
| A2 | Answered | As the workbench's ruling 113, limit stated; waivers stay unchecked (finding 8) |
| A3 | Answered | Compares `src/` and declared dependencies, not the lock, which a user does not install; see finding 3 |
| A4 | Answered | |
| A5 | Answered | The judgment on 60.5 is right: its line asserts the exact exit and code. Trial records stay the builder's own, said as a limit |
| A6 | Answered | 69.2's verify owes all five cases |
| A7 | Answered | Ruling 44 |
| B1 | Answered | |
| B2 | Answered | The tag-only jobs (`gate-release`, publish) still run first on the real tag |
| B3 | Answered | The rules are required; they are not rechecked after the build (finding 2) |
| B4 | Answered | |
| B5 | Answered | 70.4; see finding 11 |
| B6 | Answered | |
| B7 | Answered | |
| B8 | Answered | 69.2's verify holds escape, CR, LF, non-ASCII and `cp1252` |
| B9 | Answered | The judgment is right: INV-5 gives the rule and 69.1 the scan. See finding 10 for the scans added |

### Rulings and hand-over

Rulings 44 and 45 match the operator's answers in the lead session's local log: the question, the option chosen and
the option's line. The hand-over's counts hold: the 35 Story files compared with `fa404ab4` give 15 changed or new, all
`refined: false`. The one statement that is incomplete is at `HANDOVER:34` (finding 4).

### Not run

No test, detector or pixi task was run (the review is read-only, and another session's full gate was running). These
points could only be settled by running something:

- whether the sandbox tool the builder picks works on GitHub's Linux runners;
- whether `check` on a 5 MB lock ends under 5 seconds on the slowest runner;
- what `pip-audit` actually audits (finding 10);
- whether `detectors-ci` passes after 69.1. From reading only: `docs-currency` reds
  `docs/reference/station-verify-commands.md` when scribe's `verify_commands` grow. 69.1 requires `detectors-ci` exit 0,
  so the builder has to regenerate the page; this is not a finding.

## Review of commit 70176c20 (knowledge packs, release Keep, review answers and first-release rules)

Path keys, under the repository worktree:
`K` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe`; `KP` = `K/knowledge-packs`.
`TD`, `SPINE`, `HANDOVER` = test design, architecture spine, ready-to-build file under `KP`.
`69.1` and so on = Story files under `K/tickets/` (Verify is line 24; `tickets.toml` holds the same text).

The eleven findings of review 14 are answered. All 35 Verify lines match their `tickets.toml`. The count holds: 16
changed Stories plus 70.4, all `refined: false`.

### Blocker

None.

### Should fix

1. `62.1:24`, `56.3:24`, `58.2:24`. Page rule "a re-run after an interrupted install recovers" is not met. A `skill`
   run cut off before `SKILL.md` is written leaves a folder with no release, which every later run leaves and refuses
   with exit 2. `links` in `copy` mode does the same with a half copy that has no mark (`link-broken` each time). 58.2
   interrupts only just after the folder is made: cut off after the config block is added, the folder goes, the block
   stays, and `new` refuses from then on.
   Fix: 62.1 and 56.3 add "an interrupt while the folder is written leaves none, and the same command then succeeds";
   58.2 also interrupts after the block is added.

2. `69.1:24` against `69.1:36`. `trial-alone.md` must hold each system's answer from its run, but the dispatched
   session does not push, so no run exists while it works. The Note gives the lead only the run's address to write.
   The record is then missing (70.1 fails), or written with `pass` before any run.
   Fix: the Note and the Verify say the lead writes and commits `trial-alone.md` on the pull request's branch after the
   runs, before merging.

3. `70.1:24`. The workflow script is "extended to check those needs and exits 0 on the real workflow". An extension
   that checks nothing also exits 0, so the publish job could lose its sandbox or matrix need unseen. `TD`, table
   "Ways a release gate can pass", says 70.1 shows each way failing.
   Fix: add "each new rule shown failing on a fixture workflow".

4. `70.1:24`, `TD:285-287`. `pip-audit` now reads a file that a new export makes from the lock. An export that yields
   nothing passes having judged nothing; the planted finding is shown once and need not go through the export.
   Fix: the gate fails where the exported file lacks a package that the built metadata names, shown with a fixture.

### Small

5. `70.1:24` and `TD:161` against `TD:287`. "A lane that collects no test" fails, but the `pip-audit` lane has no test
   step by design (the `bandit` scan too). Read literally, the gate can never pass.
   Fix: "a test lane".

6. `HANDOVER:94-96`. The exceptions do not name two places short of the page's section: trial records are checked for
   neither author nor age (an agent's `pass` counts), and the workflow and comparison scripts are not run by
   `pixi run gate` or `gate-release` ("one command runs them all"). `HANDOVER:22` says "seven lines"; the raised page
   has nine, and its line 8 asks for these names.
   Fix: add both exceptions; say "every line of level 1".

7. `SPINE:33` says the PRD is version 1.7.0; this commit made it 1.7.1.
   Fix: 1.7.1.

### Not run

No test, detector or pixi task (read-only review).

## Review of commits a65ef9f8 and 345de028 (knowledge packs, release Keep)

Path keys, under the repository worktree:
`K` = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe`.
`69.1`, `56.4`, `70.1` = Story files under `K/tickets/` (surface is line 10, Verify line 25).

### Blocker

1. `K/marshal-policy.toml:302` (epic 69), `:313` (56), `:363` (70), and line 10 of `69.1`, `56.4`, `70.1`. Commit 345de028.
   These Stories add workflows or jobs, and repository files outside their surface must then change.
   - `ci-surface-gates-check` (repo scope, in `detectors-ci`) fails each push or pull-request job with no row in
     `docs/governance/ci-surfaces.yaml` or no pause fragment in its `if:` (`scripts/_ci_surface_gates_render.py:342-355`).
   - `docs-currency-check` (in `detectors-ci`) fails until `docs/reference/github-workflows.md` is regenerated.
   - A `setup-pixi` step with no site in `scripts/pixi_version_registry.py` fails
     `tests/scripts/test_workflows_and_scripts_do_what_they_name.py:424`.
   - `ci-surfaces.yaml` is on steward's spec surface, so its edit needs a `Surface reconcile` line on steward's memlog.
   So 69.1's "`detectors-ci` exits 0" cannot be met inside its surface.
   Fix: add those three files and `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md` to the
   Story surfaces and to the entries of epics 69, 56 and 70 (also 64, 67, 68 where a Story carries the workflow glob).

### Should fix

None.

### Small

2. `K/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md:261` and `70.1:21`. Commit
   a65ef9f8. Both say the gates read only files of the folder (and a record's history), but 70.1's Verify now has
   `gate-release` read the workflow, the PRD and the test design.
   Fix: add "but for the three paths `gate-release` is given" to both.

3. `69.1`, `56.4`. Commit 345de028. The surface admits only `.github/workflows/pyforge-knowledge-packs*`, and neither
   Story's wording names its workflow file, so another name is out of scope.
   Fix: name both files in the Stories.

### Checked, nothing found

- The seven findings of review 15 are answered. Count of 19 Stories at `refined: false` holds; 35 Verify lines match
  their `tickets.toml`.
- Every surface string of the 53 Stories is in its epic's entry. The policy file parses; existing entries are unchanged.

### Not run

No test, detector or pixi task. Finding 1 is read from the code.
