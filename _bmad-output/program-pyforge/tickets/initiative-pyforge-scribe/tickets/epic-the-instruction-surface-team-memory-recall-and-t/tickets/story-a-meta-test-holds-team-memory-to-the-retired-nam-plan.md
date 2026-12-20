---
title: '44.8: a meta-test holds team memory to the retired-name rule'
type: feature
ticket: 8
created: '2026-12-12'
status: done
story: 44-8-a-meta-test-holds-team-memory-to-the-retired-name-rule
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a meta-test that judges; a gated gate reports a silent green (spec-feature-flag-governance Q2)
surface: ["src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py", "src/shared/packages/pyforge-scribe/tests/meta/data/team_memory_retired_names.toml", ".claude/memory/README.md", "docs/reference/agent-memory-lifecycle.md", "_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-44-8-a-meta-test-holds-team-memory-to-the-retired-name-rule.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - .claude/memory/README.md
  - src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py
warnings: []
deferred:
  - summary: >-
      The kept list's bound is 90 rows while the list holds 19, so the list can grow more than fourfold before
      `test_the_kept_list_stays_within_its_bound` fails; the bound should follow the list down as Story 44.9
      archives the kept rows.
    evidence: |-
      2026-12-12, the separate review of Story 44.8. `KEPT_ROW_LIMIT = 90` is the union the Story counted on
      2026-12-07 over whole records; the test's own reading finds 19 files, and the data file holds 19 kept rows.
      Closes when the bound is what the kept list holds after Story 44.9.
    location: src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:44
    severity: low
  - summary: >-
      `hits` returns nothing for a memory folder that holds no hub and no record, so once the kept list is empty
      a wrong path would pass the live-tree test with no text judged; a floor on the hubs and records read
      closes it.
    evidence: |-
      2026-12-12, the separate review of Story 44.8. `hits` globs `hubs/*.md` and each capture type's folder and
      adds nothing for a folder that is not there. The pass is not vacuous today: each of the 19 kept rows is a
      finding when its file is missing or no longer carries its name (`retired_name_findings`). Closes when the
      live-tree test asserts a floor on what it read, which Story 44.9 needs once it empties the kept list.
    location: src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:105
    severity: low
---

<intent-contract>

## Intent

**Problem:** the move to BMAD v7 retires planning artifacts that live team-memory rules still name (`SPEC.md`, `epics.md`, the sprint ledger and its Tier-3 feed, `bmad-spec` and the other removed planning skills, `scripts/bmad-switch`, the two 6.x reference files), and by ruling (bd), "One real tree for everything", a path below `.claude/skills/` is a path below a link that git neither stages nor diffs. No test reads a record's text for such a name, so a hub can send a session to a file or a skill the move removed.

**Approach:** a new meta-test in scribe's suite, `tests/meta/test_team_memory_retired_names.py`, reads every line of `MEMORY.md`, every line of each hub (the `Read when:` line and the entry lines among them), and each live record's description and *How to apply* text against a closed list of retired names; a `project` record is judged by its description alone, and nothing under `archive/.claude/memory/` is read. A tracked file under `tests/meta/data/` holds the closed list, each name with the ruling that retires it, and the kept list of today's offenders, each row with its reason and the names it carries. A kept row that lists a name its file no longer carries, or whose file is gone, fails the test, so the list only shrinks. `.claude/memory/README.md` gains one paragraph on the rule and where the list lives.

Ledger key: `44-8-a-meta-test-holds-team-memory-to-the-retired-name-rule`. Type / Effort / Deps: feature / M / steward:S-164.8 (done). Flag: none, `flag-exempt: detector-or-gate`.

### Readings this Story makes

1. **Where the closed list lives.** In the tracked data file, beside the kept list, not as string constants in the module. Steward's trigger map (`src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`, `scan_strings`) counts a string constant that equals a tracked two-segment path as a read of that path, and `scripts/bmad-switch` is still tracked until marshal's Story 139.17 removes it: as a constant it would be a read the scribe live job does not fire on. The test names a retired artifact; it reads none. The data file sits under scribe's package, which scribe's jobs already fire on. "The list is the test's own" holds: the file is the test's and no other reader takes it.
2. **What is judged, by the Story's When.** `MEMORY.md`: every line. A hub: every line (its title, its `Read when:` line and every entry line, whose text is its record's description). A `feedback` or `reference` record: its frontmatter `description` and its *How to apply* text, which runs from a `How to apply:` label (bold or plain) to the next `Why:`, `How to apply:` or `Source:` label, or to the end of the body. A `project` record: its description only. The body before the first label (the rule paragraph) and the *Why* text are not judged, as the Story's When names neither.
3. **How a name matches.** Each name matches as a literal not preceded by a letter, digit, `_` or `-`. A skill or script name (`bmad-spec`, `scripts/bmad-switch`, ...) must also not be followed by one, so `bmad-spec.toml` matches and a longer skill name does not; a file or path name (`epics.md`, `sprint-status`, `planning-artifacts/`) has no right edge, so `sprint-status-ledger.yaml` matches `sprint-status`. The `.claude/skills/` entry matches only a path below the folder (a character other than a space, a quote or a closing bracket follows the slash); the folder's bare name is not a match.
4. **The closed list.** The fourteen names the Story's When lists, the path prefix `.claude/skills/`, and the five other planning skills v7 removes (`bmad-prd`, `bmad-architecture`, `bmad-product-brief`, `bmad-prfaq`, `bmad-ux`; `.claude/docs/bmad-v7-knowledge-base.md`, the table of removed skills), which the Story's "at least" admits and SCRIBE-CAP-38's intent ("the move ... retires artifacts that team-memory rules name") covers. On the start tree none of the five adds a finding. `bmad-help` (renamed to `bmad`) is not a planning artifact and is not listed. `implementation-artifacts/` is not listed (ruling (ae)).
5. **The kept list's grain.** One row per file (a record, a hub or `MEMORY.md`), with the names that file carries today and a reason. A finding whose name is not in its file's row fails, so a kept record that gains a second retired name fails too. A planted line in a kept file that repeats a name the row already lists does not fail: the grain is the file, as SCRIBE-CAP-38's success words it ("names each kept record with its reason").

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-38 (minted 2026-12-06, amended 2026-12-07 on rulings (ae), (ao), (ax) and (bd)); FR-57; works with SCRIBE-CAP-36, whose index test does not move.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red: the live case on a tree without the kept list, each fixture case against a stub that finds nothing.
- Read every verdict from its exit code, never through a pipe.
- Assert on the check's own finding line, never on a traceback.

**Never:**
- Never move, archive, re-point or edit a team-memory record or a hub line (Story 44.9).
- Never edit a `SPEC.md`, a memlog, `epics.md`, a ledger or a Dream.
- Never read `archive/.claude/memory/`.

## Acceptance Criteria

**Given** live team-memory records, hubs and `MEMORY.md` that name retired planning artifacts, and no test that reads a record's text for one
**When** the test reads every `MEMORY.md` line, every hub line and each live record's description and *How to apply* text against the closed list, judges a `project` record by its description only, never reads `archive/.claude/memory/`, and starts from a tracked kept list of today's offenders, each row with its reason
**Then** it exits 0 on the live tree; exits 1, naming the file and the name, on a planted hub line, a planted *How to apply* line and a planted `MEMORY.md` trigger; exits 0 when the same name sits only in a *Why* paragraph or in an archived record; exits 1, naming the row, when a kept row's record no longer carries a listed name or no longer exists; fixture trees plant each case and its clean twin
**And** the test is shown red first on a tree without the kept list; `test_team_memory_index.py` exits 0 unchanged; `.claude/memory/README.md` says in one paragraph what the rule is and where the list lives; the test carries `live_tree` and no skip; the kept list holds at most 90 rows

**Commands (each verdict read from its exit code):**

- `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py` exits 0.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` and `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test`: no test this Story adds or touches fails; the live half's five start-tree failures are Story 44.7's.

</intent-contract>

## Binding

- Capability: spec-pyforge-scribe SCRIBE-CAP-38; FR-57; works with SCRIBE-CAP-36; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the entries of 2026-12-06 and 2026-12-07 on the move; `docs/dreams/pyforge-steward.md`, rulings (ae), (ao), (ax) and (bd) of 2026-12-07.
- Epic: Epic 44, wave 2 of the execution branch; this Story's branch is `v7-w2-scribe-a`, cut from the wave 2 branch at `57b8643cb3`, built in one session with Stories 44.7 and 44.3 (operator ruling of 2026-12-12, 'Group by station (Recommended)').
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)': both halves of scribe's suite, with each other lane left red named beside the Story that repairs it.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

**Built and committed; ready for review.** The build commit is `e3ddb82cb5`; the commit that writes this section moves the status to `in-review`.

- **Measured at the start (`57b8643cb3`), against the Story's Given.** The Given's counts (75 of 330, then 77 and 90 of 329) are of Epic 44's broad inventory pattern over whole records. The test's own reading (Readings 2 to 4) finds 19 files on the start tree: 15 records (14 feedback, 1 project), three hubs (`chain-planning`, 7 lines; `landing-ledger`, 2; `project`, 1) and `MEMORY.md` (line 19). By name: `SPEC.md` in 5 records and 2 hubs; `Tier-3 feed` in 3 records, 2 hubs and `MEMORY.md`; `epics.md` in 2 records and 2 hubs; `sprint-ledger-sync` and `.claude/skills/` in 3 records each; `bmad-spec` in 2; `bmad-create-epics-and-stories` and `bmad-correct-course` in 1. `memlog.py`, `sprint-status`, `planning-artifacts/`, the switch script, the two 6.x files and the five other removed planning skills appear in no judged text (they appear in *Why* text or the rule paragraph, which the Story's When does not judge). 329 live records (281 feedback, 39 project, 9 reference); 259 carry a *How to apply* label, 17 of them in plain or inline form.
- **Red first.** On the tree without the kept list (the data file holding only the closed list): `pytest test_team_memory_retired_names.py` exit 1, 1 failed and 54 passed; the live case names 36 file-and-name lines in those 19 files. Against a stub guard that finds nothing (a scratch copy): exit 1, 17 failed and 38 passed, every planted case and every kept-row case red (the clean twins, the data-file checks and the matcher's cases pass on the stub, as they should). Four mutants of the guard on scratch copies, each killed: judging a `project` record's *How to apply* (`test_a_project_record_is_judged_by_its_description_alone`), judging the whole body (`test_a_name_only_in_a_why_paragraph_is_not_judged` and the label test), dropping the per-name check of a kept row (`test_a_kept_record_that_gains_a_name_is_named`), and matching the folder's bare name (three edge cases).
- **Green.** With the 19 kept rows: the SCRIBE-CAP-38 success command, `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest test_team_memory_retired_names.py test_team_memory_index.py`, exit 0, 73 passed (55 new, 18 of the index test, which did not change). The kept list holds 19 rows, within the bound of 90.
- **Scribe's suite on `e3ddb82cb5`.** `pixi run --frozen -e pyforge-scribe pyforge-scribe-test`: exit 0, 468 passed and 5 skipped, as at the start (`test_live_tree_split.py` reads the new module and passes). `pyforge-scribe-live-test`: exit 1, 5 failed, 343 passed, 1 skipped (at the start: 5 failed, 288 passed, 1 skipped); the 55 new cases pass, and the five failures are the start tree's, in `test_harness_projection.py` (four) and `test_instruction_surface_parity.py` (one), which Story 44.7 repairs.
- **Other lanes, start and `e3ddb82cb5`, each read from its exit code.** `docs-currency-check` exit 2 both times with the same 11 failures and one warning (`docs/reference/agent-memory-lifecycle.md`, which lists the README as a source, is current after its re-verification). `governance-currency` exit 1 both times, the same 25 references in 4 documents (scribe's Stories 44.5 and 44.6). `bmad-estate-check` exit 2 both times (Story 44.3).
- **Outside the minted Surface.** `docs/reference/agent-memory-lifecycle.md`: it lists `.claude/memory/README.md` under `sources:`, so the README's change would stale it (the docs-pages hub's re-verify rule); re-read, one sentence on the rule, the test added to its sources, `verified: 2026-12-12`.
- **A session-hook denial met.** A read-only `ls` whose text named the switch script was denied by the hook's rule on that script; the route was dropped (the script is named only in the data file and in a parametrize case, never run).
- **Review and `done`, 2026-12-12 (the lead session).** One full review, on Sonnet and in a session separate from
  the build session (operator rulings (bx) and (ce)), on the lane's head `61de1452e4`: PASS, with no finding that
  sends the Story back. It ran `pyforge-scribe-test` (exit 0; 468 passed, 5 skipped) and `pyforge-scribe-live-test`
  (exit 0; 350 passed, 1 skipped), `lint-types` (exit 0), and 12 changes to the test's own logic, each of which a
  case of the test caught; it planted each clause the Story names and saw each named. It corrected two counts in
  the paragraph "Measured at the start" above, which the lead session measured again with the test's own reader
  on the merged tree and wrote here (`SPEC.md` in 5 records and 2 hubs; `epics.md` in 2 records and 2 hubs), and
  it left two low findings, now this spec's two `deferred:` entries (the kept list's bound; a floor on what the
  test reads). The lead session merged the lane into the wave's branch (`0663e601ec`) and writes `done` here, in
  the wave's pull request, before it merges.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-scribe-a` from the Story's text in `epics.md`, released by ruling (cb), 'Release all 75 (Recommended)'. Status `draft`, then `ready-for-dev` with the readings above, then `in-progress` as the tests were written red.
- 2026-12-12: `in-review`. Built and committed (`e3ddb82cb5`); the Result holds the evidence.
- 2026-12-12: `done`, written by the lead session after the separate review passed (the Result's last bullet); two counts corrected, two `deferred:` entries added from the review.

## Criteria from v6 epics.md (Story 44.8)

As a session that opens a hub when its trigger fires,
I want a test to fail when a rule a hub shows teaches a retired planning artifact,
So that team memory cannot send me to a file or a skill the move removed.

**Type:** feature • **Effort:** M • **Deps:** steward:S-164.8 (the execution branch's procedure) • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-38 (minted 2026-12-06); FR-57; works with SCRIBE-CAP-36, whose index test does not move; no AD moves
**Flag:** none — `flag-exempt: detector-or-gate` (`spec-feature-flag-governance` Q2: a meta-test that judges; a gated gate reports a silent green)
**Surface:** `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py` (new), a kept list under `src/shared/packages/pyforge-scribe/tests/meta/data/` (new), `.claude/memory/README.md`
**Given** on 2026-12-06, 75 of the 330 live records match the pattern (68 feedback, 4 project, 3 reference), 19 of them in the description a hub line shows; four hubs (`chain-planning`, `landing-ledger`, `spec-surface` and `project`) carry 20 matching lines, and `MEMORY.md` and `.claude/memory/README.md` two each; 115 of the 290 archived records match; and no test reads a record's text for a retired name. Counted again 2026-12-07 at `0c3827120e`: 77 of the 329 live records match the pattern; 16 name a `.claude/skills/` path (14 feedback, 2 reference), none in a line a hub shows; 2 name a retired 6.x file; 6 name `implementation-artifacts`; and 90 match the pattern or name such a path
**When** the test reads every hub line, every hub's `Read when:` line, every `MEMORY.md` line, and each live record's description and *How to apply* paragraph against a closed list of retired artifacts (the list is the test's own, and names at least `SPEC.md`, `memlog.py`, `bmad-spec`, `bmad-create-epics-and-stories`, `bmad-sprint-planning`, `bmad-correct-course`, `epics.md`, `sprint-status`, `sprint-ledger-sync`, `Tier-3 feed` and `planning-artifacts/`; and, by the operator's rulings of 2026-12-07, `scripts/bmad-switch` ((ao), "Remove it (Recommended)"), the two 6.x file names `bmad-method-llms-full.txt` and `bmad-skill-customization-mechanics.md` ((ax), "Retire both (Recommended)"), and a path below `.claude/skills/`, the folder's bare name not being one ((bd), "One real tree for everything": git stages and diffs nothing below a link); it does not name `implementation-artifacts/`, which stays ((ae), "Stays, add fresh-machine Story (Recommended)")); judges a `project` record by its description only; never reads `archive/.claude/memory/`; and starts from a tracked kept list of today's offenders, each row with its reason
**Then** the test exits 0 on the live tree; exits 1, naming the file and the name, on a planted hub line, a planted *How to apply* line and a planted `MEMORY.md` trigger that carries a listed name; exits 0 when the same name sits only in a record's *Why* paragraph or in an archived record; and exits 1, naming the row, when a kept row's record no longer carries a listed name or no longer exists, so the list only shrinks. Fixture trees plant each case and its clean twin
**And** the test is shown red first, on a tree without the kept list; `test_team_memory_index.py` exits 0 unchanged; `.claude/memory/README.md` says in one paragraph what the rule is and where the list lives; the test carries the `live_tree` marker and no skip; and the kept list holds at most 90 rows when the Story lands (the union counted 2026-12-07; the Story takes the count again when it is built)
**Status:** done (released by the operator on 2026-12-11; built and reviewed in separate sessions on 2026-12-12, and written `done` by the lead session in wave 2's pull request)

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-24` (FR-57). Restored on the evidence of `archive-v6/epics.md` line 2082, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-38 (minted 2026-12-06); FR-57; works with CAP-36, whose index test does not move; no AD moves.
