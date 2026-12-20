---
title: "84.6: doctor's capability readers read a capability's former text from its initiative's capabilities companion"
type: chore
ticket: 6
created: '2026-12-18'
status: done
spec: spec-pyforge-doctor
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/tickets/tickets.toml", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_companion.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_readers_v7.py
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** STEWRD-CAP-200's rewrite shortens each capability line of an initiative ticket to one intent clause and
moves its former text, `<intent>. Success: <success>`, verbatim into the initiative's capabilities companion,
`capabilities-<slug>/capabilities-<slug>.md` (operator ruling 2026-12-18 (dm), 'Companion file (Recommended)'). Two
doctor readers split a capability line at `Success:`: `capability_ledger._intent_and_success` (called by
`iter_live_specs`, `capability_ledger.py:214` and `:235` at the start) and `_SpecIndex._load` in `one_chain.py` (`:684`
at the start). After a rewrite each would read an intent of one clause and an empty success, so the ledger's `stored`
evidence and the `fr-arrow-no-title-overlap` advisory would change, and a rule would leave the live tree. A third
reader, added 2026-12-18 on the lead's word after the separate review, reads a capability's records: `capability_effect`
(`iter_capability_verified_rows`, `capability_effect.py:253` at the start) takes the `verified:` lines from
`requirement.detail`, the indented sub-lines under the capability line. Ruling (dm) moves those sub-lines with the
line, into the capability's companion section, after the former-text paragraph and one blank line, as the same list
items; the reader would then find no record and report every terminal Spec's capability without one.

**Approach:** the store adapter (`sources/store.py`) gains `capability_companion(repo_root, initiative)`, which finds
the initiative's companion (`<initiative folder>/capabilities-<slug>/capabilities-<slug>.md`, `<slug>` the folder's name
without `initiative-`), parses it and returns `{<PREFIX>-CAP-n: former text}`; an initiative with no companion gives
`{}`. Both readers take a capability's former text from that mapping when it holds the id, and from the line otherwise,
then split it at `Success:` as before (each keeps its own splitter; the two splitters are not merged). The adapter
also gains `capability_sections(repo_root, initiative)`, `{id: CapabilitySection(text, detail)}`, where `text` is the
first paragraph (what `capability_companion` returns, whose contract is unchanged for the two readers above) and
`detail` the lines after it, stripped, blank lines dropped, as `Requirement.detail` holds a line's sub-lines.
`capability_effect.iter_capability_verified_rows` reads `section.detail` when the capability has a section, and
`requirement.detail` otherwise, and takes the last `verified:` line as before. No other source changes.

### Readings this Story makes

1. "an initiative whose capability line is one intent clause": the reader splits the companion's text at `Success:`;
   when the companion holds a section for the id, the line's own text is not read at all (the line is the intent clause,
   the section the former line).
2. A section is the paragraph under a `## <id>` heading, read to the first blank line or the next heading; later
   paragraphs are notes. Heading text is the id alone (backticks and trailing text are not accepted). The first section
   of an id wins, as `extract_caps` does for a Spec.
3. The companion's path is built from the folder the resolver hands back (`store.initiative_folder`), as the other
   companion helpers of the adapter do; no path pattern is repeated in the readers.
4. An unreadable companion raises `StoreUnavailable` (the adapter's rule for a file it cannot read): `capability_ledger`
   reports its one cannot-evaluate WARN, and `one_chain` and `capability_effect` skip that initiative's lines as each
   skips an unreadable ticket. Reading the line instead would hide a lost rule.
5. A section that exists is the capability's whole record (the lead's word after the review): its lines are read, and the
   line's own sub-lines are not, even when the section holds no `verified:` line. A capability whose records were
   moved only in part is then reported by `capability-effect-verified` (WARN), not read from two places. A section's
   records are the lines after its first paragraph: the three forms the tree holds, `- **verified:** ...`,
   `- verified: ...` and an indented `  - **verified:** ...`, are read alike (the line is stripped, the pattern is the
   reader's own).

### Living CAP citations

STEWRD-CAP-200 (converted history is rewritten until it passes v7's rules; its text names doctor's capability readers),
resting on DOCTOR-CAP-104 (every source reaches the store through the adapter) and DOCTOR-CAP-95 (the ledger's row
truth).

## Boundaries & Constraints

**Always:**
- Write each test first and run it red against the unchanged readers; read every verdict from its exit code.
- Reach the companion through `sources/store.py`; import nothing across stations that these modules do not already
  import.

**Never:**
- Never change an initiative ticket, a companion, the capability ledger or the id map; no initiative has a companion
  today, so the real tree's output does not change.
- Never change another doctor source (`capability_effect` joined this Story's three on 2026-12-18), the linter, a
  baseline or a detector's exit codes.

## Acceptance Criteria

- Each of `capability_ledger` and `one_chain` reads intent and success from a companion section when it exists.
- Each reads them from the line when the initiative has no companion or the section is missing.
- The adapter's mapping holds the first section of an id, only the first paragraph, and raises `StoreUnavailable` for an
  unreadable file; `capability_sections` adds the lines after the paragraph.
- `capability_effect` reads a capability's last `verified:` line from its companion section when it has one, and from the
  line's indented sub-lines otherwise.
- `capability-ledger` and `fr-without-cap` print the same findings on today's tree before and after.

</intent-contract>

## Binding

- `store.capability_companion(repo_root, initiative) -> Mapping[str, str]`: `{}` when `<folder>/capabilities-<slug>/
  capabilities-<slug>.md` is absent; else each `## <PREFIX>-CAP-n` section's first paragraph, its lines joined by one
  space, keyed by id.
- `capability_ledger.iter_live_specs` and `one_chain._SpecIndex._load` call it once per initiative, beside
  `store.initiative_ticket`.
- `store.capability_sections(repo_root, initiative) -> Mapping[str, CapabilitySection]`, `CapabilitySection(text,
  detail)`; `capability_companion` returns `{id: section.text}`. `capability_effect.iter_capability_verified_rows` calls
  `capability_sections` once per initiative, beside `store.initiative_ticket`.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` -- expected: exit 0

**Manual checks:**

- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 0.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- `pixi run --frozen -e pyforge-guild capability-ledger-check`, `capability-effect-check` and `fr-without-cap-check`:
  exit 0, and `python -m pyforge.doctor.sources <source> --json` over the real tree equal before and after.
- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings` on the Story file: exit 0.

## Result

Built 2026-12-18 on the integration branch's base (`9bab3a0565`); every command ran from the worktree root with
`DO_NOT_TRACK=1`, logs in `~/.cache/pyforge-wave2-work/completion/doctor-readers/`.

**Change.** `sources/store.py` gained `capability_companion(repo_root, initiative)`: the companion's path is built from
`initiative_folder` (`capabilities-<slug>/capabilities-<slug>.md`, `<slug>` the folder's name without `initiative-`);
no file gives `{}`; a file is read through `_read_text` (an unreadable one raises `StoreUnavailable` naming its path),
parsed after its frontmatter, outside HTML comments and fenced code, into the first paragraph under each level-two
`## <PREFIX>-CAP-n` heading (lines joined by one space; the first section of an id wins). `capability_ledger.iter_live_specs`
and `one_chain._SpecIndex._load` take `former.get(requirement.id, requirement.text)` where they took
`requirement.text`, and split it at `Success:` with the splitter each already had. No other source, test file,
ticket, ledger row or baseline changed.

**Red first.** New file `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_companion.py` (14
tests), run before the change:
`pixi run --frozen -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_companion.py -q -p no:cacheprovider --no-cov -rA`
exit 1, 10 failed and 4 passed (`red-1.log`). Red: the four adapter tests (`AttributeError`: no
`capability_companion`); `test_the_ledger_reader_takes_intent_and_success_from_the_companion_section` and
`test_the_chain_reader_takes_intent_and_success_from_the_companion_section` (success read as `''`, not the companion's
text); and `test_a_companion_with_no_section_for_the_id_leaves_the_line_read` and
`test_a_section_without_success_gives_an_empty_success`, each for both readers. Green before the change, so pins and
not red: `test_the_ledger_reader_reads_the_line_when_the_initiative_has_no_companion`,
`test_the_chain_reader_reads_the_line_when_the_initiative_has_no_companion` and
`test_a_companion_is_read_for_its_own_initiatives_lines_only` (both readers). After the change the same command exits 0,
14 passed (`green-1.log`). The no-companion pins were then proved with mutants (`mutants.log`): each reader reading the
companion with no line fallback fails them (5 of 14 red for each reader), each reader ignoring the companion fails its
companion tests (3 of 14 red), the adapter keeping the last section of an id or every paragraph fails its first-wins
test, and an adapter slug that keeps `initiative-` fails 9 of 14; seven mutants, seven killed, the sources restored by
`git checkout` after each.

**Findings unchanged on today's tree** (no initiative has a companion; before the change and after it):
`pixi run --frozen -e pyforge-guild capability-ledger-check` and `fr-without-cap-check` exit 0 and print byte-identical
output (`before-*.out`, `after-*.out`; 969 live extracts match 969 rows, and the `fr-arrow-no-title-overlap` advisories
of herald 10, marshal 12, mason 4, steward 8 and warden 10 are the same); `python -m pyforge.doctor.sources
capability-ledger --json` (1,168,688 bytes, its `stored` evidence holds every capability's intent and success) and
`fr-without-cap --json` are byte-identical (`cmp`, exit 0) before and after.

**Checks (exit codes).** `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` 0 (3246 passed);
`pyforge-doctor-live-test` 0 (1628 passed, then 4 passed); `pixi run --frozen -e pyforge-guild lint-types` 0 (the first
run exited 1 on `ruff format` of the new test file alone; formatted, then 0); `cap-citation-check` 0;
`ticket-trace-check` 0 (doctor: 78 uncovered, 30 epic-uncovered, 17 plan-missing-id, 43 undeclared-after, 2
order-conflict, each `0 new` against the baseline); `spec-lint-check` 0 (doctor 285 findings in 3 files, none in this
Story's file); `spec_lint.py --fail-on-findings` on this Story's file 0.

**Readers and tests that depend on a former wording:** none. `test_sources_capability_readers_v7.py` and
`test_capability_ledger.py` read the full line and pass unchanged.

**Plans touched that carry no `baseline_revision`:** this Story's own plan only (written by `tickets.py mark`; none
written or inferred).

**For the lead.** `spec-surface-check` exits 2 with four `drift` findings for doctor, the four files this Story
changed (`store.py`, `capability_ledger.py`, `one_chain.py`, the new test file): they need a `Surface reconcile` line
on doctor's initiative memlog and a scoped stamp, which this lane does not write. Once the rewrite lanes add
companions, `bmad-output-hygiene`'s orphan-file class reads each file under an initiative folder, so each companion
must be named by its ticket's `companions:` frontmatter and a References line, as the rewrite brief says.

### Separate review and its two test-gap findings, 2026-12-18

The separate review passed with no high or medium finding. Its two low test-gap findings were folded in a new commit
(no history rewrite), the sources unchanged:

- **Three adapter tests** (`test_a_section_inside_an_html_comment_is_not_read`,
  `test_a_section_inside_a_fenced_code_block_is_not_read` for ```` ``` ```` and `~~~`, and
  `test_a_heading_below_level_two_is_no_section_and_ends_the_one_before_it`) kill the three surviving mutants. Each
  mutant planted in `sources/store.py` and run with
  `pixi run --frozen -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_companion.py -q -p no:cacheprovider --no-cov -rf`
  (`mutants-2.log`): comments not blanked (`_without_comments(text).split` replaced by `text.split`, around line 1010)
  1 failed and 19 passed, red on the comment test; fenced code not skipped (`opened = None`, around line 1024) 2 failed
  and 18 passed, red on both fence cases; any heading level read as a section (the level-two test dropped, around
  line 1035) 1 failed and 19 passed, red on the sub-heading test. On the real code the same command exits 0, 20 passed
  (`green-2.log`).
- **One test per reader over an unreadable (invalid UTF-8) companion.** `test_the_ledger_reader_gives_one_unevaluable_warn_naming_an_unreadable_companion`:
  `capability_ledger.gather` returns exactly one WARN, `capability-ledger-unevaluable`, with `unevaluable` true and the
  companion's path in its message. `test_the_chain_reader_skips_the_initiative_whose_companion_is_unreadable`: doctor's
  capabilities resolve to `cap-not-defined` while the guild's still resolve. Mutants: the adapter swallowing the
  unreadable file and returning `{}` fails the adapter, ledger and chain tests (3 failed, 17 passed); `one_chain`
  falling back to the line when the companion cannot be read fails the chain test (1 failed, 19 passed).
- **Re-run checks (exit codes):** `pyforge-doctor-test` 0 (3252 passed); `lint-types` 0; `capability-ledger-check` 0 and
  `fr-without-cap-check` 0, output byte-identical to before the Story. `pyforge-doctor-live-test` exits 1: its live
  segment passed (1628) and its speed-budget segment ran 1 failed, 3 passed, the one red being
  `test_check_speed_budget.py::test_doctor_check_completes_within_the_five_second_budget` at a median of 7.17 s CPU
  against the 5.0 s budget, on a machine at load average 11 to 24 on 16 cores; the review measured the same test red on
  the base commit's sources (7.58 s) under the same load, and the change adds one `is_file()` stat per initiative.

### Third reader: `capability_effect` reads a capability's records from its section, 2026-12-18 (the lead's word)

Ruling (dm) moves the indented `verified:` sub-lines of a capability line with the line, into its companion section,
after the former-text paragraph and one blank line, as the same list items. `capability_effect.iter_capability_verified_rows`
was the one reader of those sub-lines (`requirement.detail`; no other source, script or test reads it). Changed:
`store.capability_sections` and `CapabilitySection(text, detail)` (`capability_companion` returns the `text` of each,
its contract unchanged for the two readers above), and `capability_effect` takes the section's `detail` when the
capability has a section and the line's sub-lines otherwise, then its last `verified:` line as before. The reader's
pattern matches the three forms alike: `- **verified:** ...`, `- verified: ...` and an indented `  - **verified:** ...`
(the form mason's companion keeps). The story file gained five requirements and a verification row, and its surface,
this plan's surface and the context of both name `capability_effect.py`; the entry's `description` in `tickets.toml`
still names the two readers (its text is not changed here).

- **Red first:** nine new test cases (seven functions) in the same file, run before the change (`red-3.log`), same command as above: exit 1,
  7 failed and 22 passed. Red: `test_the_adapter_returns_the_lines_after_a_sections_paragraph_as_its_detail`
  (`AttributeError`: no `capability_sections`), `test_the_verified_reader_takes_a_capabilitys_record_from_the_companion_section`
  for each of the three forms (record read as `None`), `test_a_section_without_a_record_is_read_as_having_none_whatever_the_line_holds`,
  `test_the_last_record_of_a_section_is_the_one_read` and
  `test_the_verified_reader_gives_no_row_for_an_initiative_whose_companion_is_unreadable`. Green before, so pins: the
  no-companion reader test and the section-missing reader test. After the change: exit 0, 29 passed (`green-3.log`).
- **Mutants** (`mutants-3.log`, script `bin/mutants3.py`): 16 planted in the adapter, the three readers and `one_chain`,
  16 killed, the sources restored after each. The new ones: `capability_effect` ignoring the companion (5 failed); reading
  the line's sub-lines when the section holds no record (1 failed, the section-wins test); swallowing an unreadable
  companion (1 failed); the adapter keeping no `detail` (5 failed); the adapter reading every paragraph as text (6
  failed). The earlier comment, fence, heading-level, swallow and first-wins mutants were re-run against the refactored
  parser and are killed (1, 2, 1, 4 and 1 failed).
- **Today unchanged:** with `PYTHONPATH` on a copy of the base commit's doctor package source against the lane's, over
  this tree, `python -m pyforge.doctor.sources <source> --json` is `cmp`-identical for `capability-effect` (436,469
  bytes), `capability-ledger`, `fr-without-cap`, `chain-sprawl` and `fold-complete`, every exit 0; the text output of
  `capability-effect-check` is identical too.
- **Against a real companion** (read-only, mason's lane worktree before it handed back; nothing written there):
  `iter_capability_verified_rows` with the lane's reader over mason's rewritten tree gives the same record for each of
  the 37 MASON capabilities as the base reader over the base tree (7 records, equal), and every other initiative's rows
  are equal; the base reader over the same rewritten tree finds 0 of the 7. That is the purpose of this change, shown on
  the lane's own file.
- **Checks (exit codes):** `pyforge-doctor-test` 0 (3261 passed); `pyforge-doctor-live-test` 0 (1628 passed, then the
  speed-budget segment 4 passed; the speed-budget test, red in the earlier run at a median of 7.17 s under a load
  average of about 22, passed in this one at a load average of about 21: it is load-dependent, not changed by this
  Story); `lint-types` 0; `capability-effect-check` 0, `capability-ledger-check` 0 and `fr-without-cap-check` 0, each
  byte-identical to before; `ticket-trace-check` 0 (doctor 78/30/17/43/2, each 0 new); `spec-lint-check` 0 (doctor 285
  findings, none in this Story's file; `spec_lint.py --fail-on-findings` on it 0); `cap-citation-check` 0.

- **Focused re-review, finding 1 (a test gap):** `test_a_sections_records_stay_inside_its_section` has two adjacent
  sections, the first holding a record, and asserts the second's `detail == ()`, its verified text `None` and it being
  the one capability reported without a record. Red against the planted mutant "do not reset `detail` at a heading"
  (`current, paragraph, open_paragraph = None, [], False` for the line that also resets `detail`, `store.py` near line
  1050): `pixi run --frozen -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_companion.py -q -p no:cacheprovider --no-cov -rf`
  exit 1, 1 failed and 29 passed (`mutant-4.log`); the source restored by `git checkout`, the same command exits 0, 30
  passed (`green-4.log`).

Open: nothing of this Story's. `spec-surface-check` needs the lead's `Surface reconcile` line for the five source and
test files (adds `capability_effect.py`), as above.

## Spec Change Log

- 2026-12-18: Story file refined and plan written at `ready-for-dev`, before any code.
- 2026-12-18, built: the adapter, both readers and 14 tests; checks as in Result.
- 2026-12-18, after the separate review (passed): three adapter tests and two reader tests added for its low test-gap
  findings; no source change.
- 2026-12-18, on the lead's word: the third reader (`capability_effect`), its seven new test functions and the adapter's
  `capability_sections`; the story file, this plan's surface and the context of both name `capability_effect.py`.
