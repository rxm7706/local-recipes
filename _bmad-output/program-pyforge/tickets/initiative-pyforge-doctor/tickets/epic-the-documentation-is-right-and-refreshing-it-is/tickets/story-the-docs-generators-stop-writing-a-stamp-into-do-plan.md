---
title: '30.6: The docs generators stop writing a stamp into `docs/map.yaml`, and a page''s own header keeps its derivation'
type: chore
ticket: 6
created: '2026-12-17'
status: done
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/_docs_gen_common.py", "scripts/docs_detectors.py", "scripts/docs_environments.py", "scripts/docs_github_workflows.py", "scripts/docs_pixi_tasks.py", "scripts/docs_roadmap.py", "scripts/docs_skills_catalog.py", "scripts/docs_station_cli.py", "scripts/docs_station_verify.py", "docs/map.yaml", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/docs-map-schema.json", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py", "tests/scripts/conftest.py", "tests/scripts/test_docs_gen_common.py", "tests/scripts/test_docs_detectors.py", "tests/scripts/test_docs_environments.py", "tests/scripts/test_docs_github_workflows.py", "tests/scripts/test_docs_pixi_tasks.py", "tests/scripts/test_docs_skills_catalog.py", "tests/scripts/test_docs_station_cli.py", "tests/scripts/test_docs_station_verify.py", "tests/scripts/test_docs_roadmap.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - scripts/_docs_gen_common.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/docs-map-schema.json
warnings:
  - >-
    Built on doctor's lane `v7-w3-doctor-a` from the integration branch tip `6211c987f1`, with Story 83.16 after it in
    the same lane (it touches `scripts/fleet_scan.py` and its own test only). Doctor's lane b (`sources/store.py`,
    `scripts/flag_inventory.py`, `sources/board.py`, `sources/capability_effect.py`) shares none of this Story's files.
  - >-
    DOCTOR-CAP-84 states the map stamp in two sentences; the build amends nothing in `initiative-pyforge-doctor.md`
    (a memlog decision and a render are the lead's). The Result holds the current and the proposed sentences.
deferred:
  - summary: >-
      Steward's estate reconcile watches `docs/map.yaml` under the comment "the docs generators restamp the map entry of
      each page they write", which no generator does after this Story
    evidence: >-
      `src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py` `WATCH_PATHS` lists `docs/map.yaml`
      so the reconcile fingerprints it; a page's row can still change (a new page), so the path may stay, the comment
      is false. Steward's file, not this Story's.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/estate_reconcile.py:43
    severity: low
---

<intent-contract>

## Intent

**Problem:** every regeneration of a generated docs page also wrote a `stamp:` (`derived_at` and `tree`) into the
page's row of `docs/map.yaml`, a file in doctor's surface. On 2026-12-17 thirteen commits touched the map for that
reason alone, and each cost a memlog line, a scoped stamp and a second commit (the "restamp in two commits" rule).
No check reads the row's `stamp:`; `docs-currency` compares a generated page's body with its header stripped.

**Approach:** the stamp lives in the page's own header and nowhere else. `write_generated_page` no longer takes a
stamp and never opens `docs/map.yaml`; `update_map_stamp` and its list dumper are removed; the eight generators stop
passing the stamp; the eight existing `stamp:` keys leave the map once, by a script that kept every other byte; and the
docs-map schema no longer names `stamp`, so a stray one is a schema error and not a quiet leftover.

</intent-contract>

## Boundaries & Constraints

**Always:** show each new test red on the untouched tree; keep a generated page's header as it is (`derived_at`,
`tree` with its `-dirty` rule, `head_stamp` and `stamped_render` unchanged); remove the existing `stamp:` keys by a
script, not by hand.

**Never:** edit a the initiative ticket, a memlog, `.claude/memory/`, `AGENTS.md`, a generated page or `docs/MAP.md` (the lead
regenerates); touch `scripts/docs_bmad_estate.py` (its generator is scribe's CLI and never wrote a map stamp); change
doctor's `sources/store.py`, `board.py` or `capability_effect.py`, `scripts/flag_inventory.py` (lane b).

## Acceptance Criteria

The Story's Given / When / Then / And, as entry 6 of this epic's `tickets.toml` holds them (operator ruling (cp),
'Yes, drop the map stamp (Recommended)').

## Binding

- Capability: DOCTOR-CAP-84, text amended by the lead (a memlog decision and a render): see the Result for the
  sentences. No AD moves. Flag: none (type chore).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it, and the
  wave 3 build brief (`build-wave3.md`).

## Verification

**Commands:** `tests/scripts/test_docs_*.py` (guild env); the doctor unit test `test_sources_docs_currency.py`;
doctor's two halves compared by failing test id with the start commit (`6211c987f1`); the two cross-station
ratchets; every generator run on a scratch clone of the commit with `docs/map.yaml`'s hash compared before and after;
`docs-currency` and `spec-surface` on the same clone.

## Result

Built on `v7-w3-doctor-a` from `6211c987f1`: `96e3e94310` (code and tests).

**Then, each with its test** (red logs in the lane's scratch folder `/home/rxm7706/.cache/pyforge-wave2-work/w3-doctor-a/`):

- Regenerating a page leaves `docs/map.yaml` byte-identical, red on today's generator and green after: one
  `test_main_leaves_docs_map_yaml_byte_identical` in each of the seven generator test files (`docs_pixi_tasks`,
  `docs_environments`, `docs_detectors`, `docs_skills_catalog`, `docs_station_cli`, `docs_github_workflows`,
  `docs_station_verify`), each running the generator's `main` on a scratch tree whose map holds a stamp-less row and
  asserting the row's bytes are the same and the page header still carries `derived_at` and `tree`; the eighth
  generator, `docs_roadmap`, and the helper are held by `test_no_docs_generator_hands_a_stamp_to_the_write_helper`
  and `test_the_common_module_has_no_map_stamp_writer`. Red log `red-306-scripts.log` (ten failures, each an
  assertion: seven on the map's bytes, three on the guards).
- The existing stamp keys are gone: `test_the_real_registry_holds_no_stamp_key` (red in the same log, eight rows).
- The schema no longer names the key: `test_load_map_yaml_rejects_a_derivation_stamp_on_a_row` in doctor's
  `test_sources_docs_currency.py`, red `red-306-schema.log` (`DID NOT RAISE ValidationError`).
- Tests that stated the old behaviour were restated, none skipped: the five `update_map_stamp` tests are removed with
  the function; `test_write_generated_page_records_the_passed_in_stamp_without_recomputing` became
  `..._leaves_docs_map_yaml_byte_identical`; `test_scoped_stamp_ignores_the_map_yaml_its_own_write_updates` became
  `..._ignores_an_edit_of_docs_map_yaml` (an edit of the registry still never dirties another page's stamp); the
  idempotence test asserts the registry is the same after two writes and holds no `stamp`.
- On a scratch clone of `96e3e94310` all eight generators ran (`pixi-tasks`, `environments`, `detectors`,
  `github-workflows`, `skills-catalog`, `station-verify`, `station-cli`, `roadmap`); `docs/map.yaml`'s sha256 was the
  same after, and each page differed in its two header lines only.
- `docs-currency` reads the same on the clone at `6211c987f1` and at `96e3e94310` (one finding, `station-cheat-sheet.md`
  stale against its generator in that environment, already there at the start). `spec-surface` after the regeneration
  names `docs/map.yaml` (its baseline hash is the old text: the lead's scoped stamp once) and the Story's own source
  files, and `docs/how-to/pixi-tasks.md` (closed by the fix pass, below).

**For the lead, DOCTOR-CAP-84** (`initiative-pyforge-doctor.md:155`), two sentences state the map stamp.

Current, the first: "`docs/map.yaml` (machine twin of `MAP.md`; `MAP.md` rendered from it) records for every page inside
the map's scope its quadrant, owner station, `kind ∈ {generated, authored, pointer}`, `sources` and, for generated pages,
a `derived_at` + `tree` stamp."

Proposed: "... `sources` and, for generated pages, the `generator` that derives it; the `derived_at` + `tree` stamp of a
generated page is written in the page's own header and never in the map."

Current, the second: "a generated row names a generator under `scripts/docs_*.py`, and its stamp carries `-dirty` only
when that generator's own sources or the page body differ from HEAD."

Proposed: "a generated row names a generator under `scripts/docs_*.py`, and the stamp in the page's own header carries
`-dirty` only when a source the row declares, or the page body, differs from HEAD; a regeneration writes the page and
never `docs/map.yaml`, so it is committed with the change that moved its sources."

**The two-commit restamp rule** (the Story's And) is stated in `.claude/memory/feedback/a-docs-generator-docs-roadmap-docs-pixi-tasks-stamps-tree-sh.md`
(and its line in `.claude/memory/hubs/docs-pages.md`), and the map's own stamps in
`.claude/memory/feedback/after-a-change-stamps-spec-pyforge-doctor-s-spec-surface-bas.md` (and its line in
`.claude/memory/hubs/spec-surface.md`), `.claude/memory/feedback/regenerate-github-workflows-doc-only-for-trigger-changes.md`
("rewrites only the stamps in that page and in `docs/map.yaml`; revert those two files") and
`.claude/memory/feedback/estate-reconcile-stamps-doctor-then-stamp-each-next-governor.md` ("`docs/map.yaml`'s stamps");
the lead edits them. No page of `docs/how-to/`, `AGENTS.md` or `CLAUDE.md` states it.

**Suites** (start `6211c987f1`, end `7a16b89d6b`, one run of each for both Stories, in the lane's scratch folder
`w3-doctor-a/`): doctor's package half 3219 passed, then 3220 passed (the schema test is the one new); the live half
1631 passed and one failing id, `tests/unit/test_check_speed_budget.py::test_doctor_check_completes_within_the_five_second_budget`
(6.5 s against 5 s on a machine at load 35 to 65), at the start and at the end, no new id; `tests/scripts` files of both
Stories 157 passed, then 187; six more `tests/scripts` files that read the map or the fleet scan, 685 passed; the core
ratchet 18 passed and the steward ratchet 69 passed, both times.

### Reviews and `done`, 2026-12-17 (the lead session)

- Two rounds by one separate session (operator ruling (bx)). The full review: SEND BACK on one narrow finding, a
  regeneration that rewrote only the header of `docs/how-to/pixi-tasks.md` and so drifted spec-surface (the Spec Change
  Log above holds the fix). The narrow re-review of the fix: PASS on the four points asked, with one blocking
  integration item. As the reviewers measured: doctor's package half 3220 passed; the live half 1631 passed and one id
  failed, the speed-budget test at a load of 35 to 48, as at the start; the docs generator tests 97 passed, then 99
  after the fix; 16 mutants of the first round, all killed but the roadmap `main` one, which the fix's new test kills;
  4 mutants of the fix, all killed; on a clean clone all eight generators leave `docs/map.yaml`'s sha256 unchanged and
  seven print `unchanged (no content change)`; no reader of the map's `stamp` key is left.
- Built under operator ruling (cp), 'Yes, drop the map stamp (Recommended)', which amends DOCTOR-CAP-84, and released by
  operator ruling (cr), "release the four churn Stories and build 71.15 first".
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the schema's strictness stands (a stray `stamp` key on a row is refused); the re-review's
  blocking item is applied at integration, `tests/scripts/test_docs_roadmap.py` listed in
  `tests/scripts/scripts-lib-test.txt` (`b3bdf0adf4`); the four team-memory records and two hub lines that stated the
  two-commit restamp and map-stamp rules now state the new one (`625691b861`); the plan's deferral, the false comment in
  steward's `estate_reconcile.py`, is fixed at integration (`c4ab91b66b`) and its row is resolved in the wave's
  closeout; the close renders DOCTOR-CAP-84's two sentences (`9f09debcf5`).
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `3bc45ddada` (lane commits
  `96e3e94310`, `59c1f7a5b7`, `7af7cc1c3b` and `bc43fda427`, with Story 83.16's), then `b3bdf0adf4`, `625691b861` and
  `c4ab91b66b`. Epic 30's ticket reads `done` with this close.
- Open: nothing of this Story's; its one deferral was fixed at integration.

## Spec Change Log

**Fix pass 1, after the separate review sent the Story back (operator ruling (bx), one narrow finding).** The review
measured, on a clean scratch clone of `0ae2170520`, that regenerating the eight pages left `docs/map.yaml` byte-identical
and `spec-surface` at six drift lines (the Story's own edits), then at seven: a new one,
`docs/how-to/pixi-tasks.md changed`, caused by the regeneration alone, since doctor's baseline holds that page's hash and
a regeneration rewrote its two header lines. The Then's "`spec-surface` exits 0 after a regeneration with no memlog line
and no stamp" was not met for that page (the builder had recorded it as a deferral; it is a finding, not a deferral).

The fix is `7af7cc1c3b`, in `write_generated_page` (`scripts/_docs_gen_common.py`): when the render and the page on
disk are equal with the stamp header stripped, as `--check` compares them, the page is not written and the run prints
`unchanged (no content change)`. Its tests (red log `red-306-fix.log`, two failures before the change):
`test_write_generated_page_leaves_a_page_whose_body_is_unchanged_as_it_is` (a header-only difference leaves the bytes
as they were; a body that moved is still written with its new header) and the restated
`test_stamped_render_write_is_idempotent[body v1-False]` (a body-equal render leaves the page as committed; the dirty
row still carries its new stamp). The reviewer's low deferral is closed too: `tests/scripts/test_docs_roadmap.py`
drives `docs_roadmap.main` with its render stubbed and asserts `docs/map.yaml` byte-identical; a mutant that makes
`main` rewrite the map fails it (`mutant-roadmap-main.log`). The roadmap's own data stays tested in herald.

Trade-off, for the lead: a page's header now names the last real derivation (its body's last change), not the last
run; nothing reads it and `docs-currency` strips it. A regeneration whose body moves still drifts
`docs/how-to/pixi-tasks.md` by design (`pixi.toml` is shared surface and the doctor stamp follows it).

Measured on a clean scratch clone of `7af7cc1c3b`: `spec-surface` before, six drift lines, all this Story's own files
(`docs/map.yaml`, `scripts/docs_github_workflows.py`, `scripts/docs_station_verify.py`, `docs-map-schema.json`,
`test_sources_docs_currency.py`, herald's `scripts/docs_roadmap.py`); all eight generators run; `docs/map.yaml` sha256
the same; seven print `unchanged (no content change)` and write nothing; `docs_station_cli` writes its page because its
body differs in this environment (the station-cheat-sheet finding `docs-currency` already carried at the start); the
page is in no baseline; `spec-surface` after, the same six lines, the two lists identical (`fix-drift-before.txt`,
`fix-drift-after.txt`).

After the fix: the eleven `tests/scripts` docs files, 116 passed (they were 114 and 187 with the fleet-scan files);
the doctor `docs_currency` and `docs_map_hygiene` unit tests, 110 passed.

Spec text: DOCTOR-CAP-84's proposed second sentence stands as written above, and may add: "a generated page whose body
is unchanged is not rewritten".

None by this Story: DOCTOR-CAP-84's text is the lead's to amend by a memlog decision and a render.

2026-12-17, the close (the lead session): DOCTOR-CAP-84's two sentences are rendered by a memlog decision of the lead
session (`9f09debcf5`), the first as proposed above and the second with the re-review's clause on a page whose body is
unchanged.
