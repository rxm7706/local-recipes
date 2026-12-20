---
title: "139.23: the kit's ticket-tree builder writes what a reader's fixture needs"
type: chore
ticket: 23
created: '2026-12-12'
status: done
story: 139-23-the-kit-s-ticket-tree-builder-writes-what-a-reader-s-fixture-needs
spec: spec-pyforge-testing-charter
difficulty: medium
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py", "src/shared/packages/pyforge-testing-kit/tests/unit/", "src/shared/packages/pyforge-testing-kit/tests/meta/", "src/shared/packages/pyforge-testing-kit/README.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-testing-charter/contract.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-testing-charter/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-the-testing-kit-builds-a-ticket-tree-a-test-can.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - scripts/bmad_v7_convert.py
  - _bmad/method/scripts/tickets.py
warnings: []
deferred:
  - summary: >-
      The kit's import check skips every relative import (`from ..marshal import cli`, `from .flags import x`), so a
      relative import of a station's module in the builder or its tests is not reported.
    evidence: |-
      2026-12-12, the separate review of Story 139.23. In `src/shared/packages/pyforge-testing-kit/tests/meta/test_ticket_store_imports.py`
      the branch at lines 38 to 41 takes only an `ImportFrom` with level 0, and the `else: continue` after it skips the
      rest. No real file holds a relative import today. The review names the kit as the owner; it names no Story.
    location: src/shared/packages/pyforge-testing-kit/tests/meta/test_ticket_store_imports.py:38
    severity: medium
  - summary: >-
      An empty mapping under a frontmatter key is written as a bare `key:`, which YAML reads as `None`; for example
      `Initiative(frontmatter={"surface": {}})`. The fix is to write `key: {}`.
    evidence: |-
      2026-12-12, the separate review of Story 139.23 (the review called it low to medium). In
      `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py` the mapping branch at lines 191 to 193 writes
      `f"{indent}{key}:"` and then the nested lines, and writes nothing for an empty mapping. The review names the kit
      as the owner; it names no Story.
    location: src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py:191
    severity: low
  - summary: >-
      The kit's live test does not pin an entry's `covers`, the epic file's `covers`, the initiative's frontmatter
      `status`, `.memlog.md`, `deferred-work-ledger.md` or the program's `files`, and `Entry.table` is not in the live
      store; a unit test kills a mutant of each.
    evidence: |-
      2026-12-12, the separate review of Story 139.23. The live half's reader fixtures are
      `READER_INITIATIVES` in `src/shared/packages/pyforge-testing-kit/tests/unit/test_ticket_store_runs_the_script.py`, from line 141 to line 223. The review
      names the kit as the owner; it names no Story.
    location: src/shared/packages/pyforge-testing-kit/tests/unit/test_ticket_store_runs_the_script.py:141
    severity: low
  - summary: >-
      The wording of three statements about the builder differs from what the code and the script do, as the review
      read them: the script's `find` uses an entry's copy of `description` and `verify` only when no leaf file exists;
      `listed=False` is a problem for the script only for a plan with no story file; and a refused `files` path leaves
      the part of the store already written on disk, so "before the store is used" does not hold.
    evidence: |-
      2026-12-12, the separate review of Story 139.23. The sentences are in the docstring of `Entry` in
      `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py` (lines 72 to 75) and in the testing charter's `contract.md` (lines
      180 to 182 and line 206, in the initiative folder's `spec-pyforge-testing-charter/`). The review calls it a wording
      finding and names the kit as the owner; it names no Story.
    location: src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py:72
    severity: low
  - summary: >-
      Some refused `files` paths give an error that does not name the path: a NUL byte, a path that names a directory
      the builder wrote, and a path that goes through a file.
    evidence: |-
      2026-12-12, the separate review of Story 139.23. The checks are in the function that writes `files` in
      `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py`, lines 293 to 302. The review names the kit as the owner; it names no
      Story.
    location: src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py:293
    severity: low
  - summary: >-
      `_quoted`, which the docstring says writes a double-quoted string that both TOML and YAML read back as the text,
      leaves the character U+0085 as it is, and YAML folds that character to a space inside a double-quoted scalar.
      The function is older than this Story.
    evidence: |-
      2026-12-12, the separate review of Story 139.23. `_quoted` is defined at line 158 of
      `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py`. The review names the kit as the owner; it names no Story.
    location: src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py:158
    severity: low
  - summary: >-
      Five mutants of the builder survive its tests and are worth a test each: `_holds_mapping` recursing past depth 1;
      replace-in-place for `covers`; the refusal of an absolute path that points inside the folder; the order of the
      memlog against `files`; and an empty-string memlog.
    evidence: |-
      2026-12-12, the separate review of Story 139.23. `_holds_mapping` is at line 202 of
      `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py`; the entry's `covers` is written at line 321 and the memlog and
      `deferred-work-ledger.md` loop is at line 413 of the same file. The review names the kit as the owner; it names no
      Story.
    location: src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py:202
    severity: low
---

# 139.23: the kit's ticket-tree builder writes what a reader's fixture needs

## Intent

**Problem:** the builder of Story 139.3 (`pyforge.testing_kit.ticket_store`) writes an initiative ticket that holds
`type`, `title` and one heading, `[[epic]]` and `[[entry]]` tables with no `covers`, plans with frontmatter and no
body, and no file beside them, and it refuses a frontmatter value that is a list of mappings (a plan's `deferred:`
list) with a `ValueError`. Doctor's Story 83.1 stopped on 2026-12-12 because its fixture needs the initiative
ticket's requirement lines and its frontmatter mappings by Spec slug, and the other reader Stories (doctor's Epic 83,
scribe's Story 44.1, herald's Epic 74, steward's Epic 165) need more, read from their When and Then: `covers` on an
epic and on an entry, an epic file's frontmatter and body, a plan no entry names, a plan's body and `deferred:` list,
`verified:` lines under a requirement line, the initiative's `.memlog.md` and `deferred-work-ledger.md`, an entry's
`description` and `verify` text (scribe 44.1), an epic's retrospective, a plan's `.patch`, companion and run folders,
`archive-v6/` and the program's `migration-v6-v7/`.

**Approach:** few general fields, each keyword-usable, placed after Story 139.3's, each with a default that writes
what Story 139.3 writes: a frontmatter mapping and a body on the initiative ticket and the epic file, `covers` on an
epic (both of its places) and an entry, extra keys of an entry's table, a body on a plan, `listed=False` for an entry
whose story file and plan are written with no `[[entry]]` table (a plan no entry names), the text of the initiative's
`.memlog.md` and `deferred-work-ledger.md`, and other files by a path relative to the program's folder, an initiative
or an epic's folder, each with its text, a path that leaves its folder refused by name. A frontmatter list that holds
a mapping is written as a block list, as the converted plans hold their `deferred:` lists. Tests first, red on the
start commit's module.

## Boundaries & Constraints

- Change only `ticket_store.py`, the kit's tests, the kit's `README.md` and the one `contract.md` (that edit is one
  commit touching only that file). No change to `pyforge-core`, marshal's source or any reader.
- Story 139.3's public names keep their meaning and positional order; new fields go after the existing ones. Story
  139.3's tests are not edited, only added to.
- A call that names no new field writes byte for byte what the start commit's builder writes.
- The installed `tickets.py` (7.2.1) is the judge of the layout: a part it refuses is reported, never hidden.
- The provisional base is never merged: no commit touches `_bmad-output/` except this plan and the one `contract.md`.

## Acceptance Criteria

The Story's Given / When / Then / And (`archive-v6/epics.md` once the lead mints it; read from the lead's mint file
on 2026-12-12):

- **AC1:** package-half unit tests hold each new part by shape and import nothing but the kit and `pyforge-core`
  (`tests/meta/test_ticket_store_imports.py` covers each new test module).
- **AC2:** a store built by a call that names no new field is byte for byte what Story 139.3's builder writes, proven
  against the builder at the start commit on at least three inputs and kept as a test.
- **AC3:** a `live_tree` test builds a store that uses every new field, runs the installed `tickets.py` through
  `pyforge.core.ticket_tree`, and holds that `status` exits 0 for the program and each initiative with no problem,
  that `trace` declares each requirement id the test wrote and reports the cover the test gave, and that `find`
  still resolves each reference.
- **AC4:** a path that leaves the folder it is relative to is refused, naming the path.
- **AC5:** `contract.md` lists every new name and `test_public_contract.py` exits 0; no public name of Story 139.3
  changes or goes; `pixi run --frozen -e pyforge-testing-kit pyforge-testing-kit-test` exits 0.
- **AC6:** if the installed script refuses a part a reader Story needs, the Story stops and reports it.

## Binding

`spec-pyforge-testing-charter:TEST-CAP-8` (the lead amends its text on 2026-12-12); FR-265; works with
`spec-pyforge-core:CORE-CAP-17`; no AD moves.

## Verification

- `pixi run --frozen -e pyforge-testing-kit pyforge-testing-kit-test` (both halves), exit code read from a file.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q`.
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q`:
  no failing id that the start commit does not have.
- `pixi run --frozen -e pyforge-guild lint-types`.

## Result

Built on `v7-w2-kit` from `b04c01cc82`; the bar measured on `da95f0983b`:
`pyforge-testing-kit-test` exit 0 (package half 201 passed, live half 58 passed; at the start commit exit 1 with 2
errors in `test_public_contract.py`, repaired by `d32fe00769`); the store guard exit 0, 15 passed; steward's
trigger map 4 failed, 63 passed, the same four ids as the start commit; `lint-types` exit 0; the tree clean.

- AC1: `tests/unit/test_ticket_store_reader_fields.py` holds each new part by shape;
  `tests/meta/test_ticket_store_imports.py` lists it, the byte test and its oracle.
- AC2: `tests/unit/test_ticket_store_writes_what_139_3_wrote.py` compares four inputs with
  `tests/unit/_ticket_store_at_139_3.py`, the builder at `b04c01cc82`.
- AC3: `tests/unit/test_ticket_store_runs_the_script.py` (`live_tree`) builds a store with every new field and runs
  `status`, `trace` and `find`; a plan no entry names is the script's one `problems` line by design, so it is held
  in a second store with the exact line.
- AC4: `files` paths that leave their folder are refused naming the path, at the program, an initiative and an epic.
- AC5: `contract.md` rows rewritten (`f933a01791`, `1b7d56666e`); `test_public_contract.py` 17 passed.
- AC6: the installed script refused no part a reader needs.

Added on the lead's ask the same day: `Entry.description` and `Entry.verify` (`eb62d1179b`), the key names the
converted store's `tickets.toml` uses, and scribe's run folder, `archive-v6/` memlog and retro and epic memlog in
the live store (`da95f0983b`). `015868fbf6` takes tracked repository paths out of the tests' fixtures, which the
trigger map counted as reads outside the kit's package.

### Reviews and `done`, 2026-12-12 (the lead session)

**One review round.** The separate review of the lane `v7-w2-kit` (head `95a46d6402`) passed Story 139.23 with no
send-back. The same review passed the kit lane's commit for the two findings of the review of Story 139.3
(`53583bcfa7` on the lane, `f9a577d20e` as landed).

**What the review measured (the reviewer's figures).** The kit task exit 0 (201 + 58 passed); steward's trigger map 4
failed and 63 passed, the same four ids as the base; the store guard 15 passed; `lint-types` exit 0; the rows of
`contract.md` equal the fields of the dataclasses; the oracle copy of the builder is byte-identical to the module at
`b04c01cc82`; 63 mutants of the builder, 55 killed; 15 runs of mutants that only the live file can see, 8 killed by
the live file; 7 mutants of the import check. Two items are information only: the kit's shape differs from the real
store (the key order after `description` and `verify`, empty `covers`, `after` and `hitl` not written unless given,
double quotes, one-line `deferred:` text), and `Entry.table` keys replace the table only, not the story file or the
plan, as the contract documents. No fix is asked for either.

**The lead session's decisions on this Story**, made under the operator's standing word of 2026-12-11, 'Pre-approve,
keep final gate (Recommended)' (they are not the operator's words):
- The Story was minted on 2026-12-12 and released by the lead session, when doctor's Story 83.1 stopped because the
  builder of Story 139.3 writes too little for a reader's fixture; the capability TEST-CAP-8 of the testing charter was
  amended to say what the builder writes. Doctor's Story 83.1 gains this Story as a dependency. No public name of
  Story 139.3 changes.
- The fields `Entry.description` and `Entry.verify` were added to the Story's When on the lead's ask the same day,
  for scribe's fixtures.
- The plan's own deferral (the station-tests workflow still named the v6 contract path of the testing charter, line
  686) is closed: the fix lane of Stories 139.1 and 139.3 (`d53339917a` on the wave's branch) points the
  workflow at the converted contract, and the kit's `test_public_contract.py` reads the converted path (`ef00a7dd44`
  and `4ca57b55d4`).

**Commits on the wave's branch.** First `6427be7f2b` (the plan at draft) and last `def8228531` (the plan in review);
the builder's code and tests are `dd197af901`, `e04c0e4f0f`, `1e164eb92b`, `2d890a1d30` and `7a6e3de69a`, the byte
proof is `ef00a7dd44`, the contract test's path is `4ca57b55d4`, the README is `c197e99c86`, and the two rows of the
testing charter's `contract.md` are `e06ebc6226` and `de8b5b8ad3`.

**What stays open.** Seven deferrals in the front matter: one medium (the import check skips relative imports) and
six low (an empty mapping written as a bare key, the live half not pinning several fields, three sentences of
wording, error messages that do not name the path, the `_quoted` fold of U+0085, and five surviving mutants). The
review names the kit as owner and names no Story. There is no operator-run proof.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-kit` (provisional base `b04c01cc82`) from the lead's mint file of the Story,
  before the Story's entry is in this tree's `tickets.toml`. Status `draft`.
- 2026-12-12: `tickets.py status` on marshal's initiative exits 0 with one problem, this plan's own line: "ticket 23
  names no entry or leaf file in epic-marshal-runs-on-the-ticket-tree/tickets; skipped" (the entry is minted on the
  wave branch, not on this tree). Measured on the start commit: `pyforge-testing-kit-test` exit 1 (package half 137
  passed; live half 48 passed, 2 errors in `test_public_contract.py`, whose `CONTRACT` names the v6 path the
  conversion moved); store guard 15 passed; steward's trigger map 4 failed, 63 passed. Status `ready-for-dev`.
- 2026-12-12: built in commits `238c0d6ce3` (first set), `aa0ae145f2` (second set), `d8780b358f` (byte proof),
  `d32fe00769` (the contract test's path), `4af337f14c` (README) and `f933a01791` (`contract.md`); `53583bcfa7`
  closes findings D5 and D6 of the review of Story 139.3 and is not this Story's. Status `in-progress`.
- 2026-12-12: `015868fbf6` (test paths), `eb62d1179b` (`Entry.description`, `Entry.verify`), `1b7d56666e`
  (contract row), `da95f0983b` (scribe's six needs held live); the bar green on `da95f0983b`. One deferral: the
  workflow's live-half path list. Status `in-review`.
- 2026-12-12: the separate review passed the Story (one review round, no send-back); the deferral of the workflow's live-half path list is closed, since the fix lane of Stories 139.1 and 139.3 points the workflow at the converted contract; seven deferrals added from the review; the lead session's run on the landed tip `f12de1779b` found `tickets.py status` exit 0 with no problem, this plan joined to its entry (running note 78); closed `done` by the lead session's bookkeeping.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CORE-CAP-17`, `MARSHL-REQ-265` (FR-265) and `TEST-CAP-8`. Restored: `CORE-CAP-17` from `archive-v6/epics.md` line 13140 (Story 139.23's `**FR/AD:**` line: `spec-pyforge-core:CAP-17`); `MARSHL-REQ-265` from `archive-v6/epics.md` line 13140 (Story 139.23's `**FR/AD:**` line: `FR-265`); `TEST-CAP-8` from `archive-v6/epics.md` line 13140 (Story 139.23's `**FR/AD:**` line: `spec-pyforge-testing-charter:CAP-8`).
