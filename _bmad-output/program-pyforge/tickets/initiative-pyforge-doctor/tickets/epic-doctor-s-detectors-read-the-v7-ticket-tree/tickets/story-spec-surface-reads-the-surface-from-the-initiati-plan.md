---
title: "83.4: Spec-surface reads the surface from the initiative ticket, and its baseline is stamped once"
type: feature
ticket: 4
created: '2026-12-16'
status: done
story: 83-4-spec-surface-reads-the-surface-from-the-initiative-ticket-and-its-baseline-is-stamped-once
spec: spec-pyforge-doctor
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "scripts/spec_surface_check.py", "scripts/spec_surface_allowlist.txt", "tests/scripts/test_spec_surface_prune.py", "tests/scripts/scripts-lib-test.txt", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_spec_surface.py", "src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py", "src/shared/packages/pyforge-doctor/tests/fixtures/spec_surface_cutover/**", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - _bmad-output/program-pyforge/migration-v6-v7/homes-pyforge-doctor.tsv
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - scripts/planning_freeze_check.py
warnings:
  - >-
    Built on lane `v7-w2-doctor-f` from `48424758c1` (the folded wave tip `8d1da2b825` plus doctor Stories 83.7 and
    83.3, both under review). Doctor 83.7's fix is built in lane `v7-w2-doctor-f-fix`, not here. This Story changes
    `sources/chain.py` and `sources/store.py` after 83.3 in its own commits.
  - >-
    `scripts/.spec-surface-baseline.json` is re-stamped by the lead under the operator's approval, not by this
    Story's agent: the plan gives the stamp's exact commands and what `spec-surface-check` reads after them on a
    scratch clone.
deferred:
  - summary: >-
      The fold kept thirteen v6 planning paths in surface globs: marshal's `_bmad-output/projects/*/planning-artifacts/
      marshal-policy.toml` and its eight per-station copies (marshal's own and seven twins) and `upstream-register.json`, atlas's
      `deferred-work-ledger.md`, steward's `adoption-register.md` and `install-class-playbook.md`. Each now matches
      nothing (a stale-surface WARN), and each file's home in the initiative folder is governed by no Spec, only
      allowlisted by `_bmad-output/**`, so its drift is no longer measured. The fold's repair should re-point each glob
      to the home the conversion recorded (the twelve rows of `join.json` and the three v6-only rows of the parity
      file that name them).
    evidence: >-
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md` line 10 names
      `_bmad-output/projects/*/planning-artifacts/marshal-policy.toml`; `spec-surface` on this lane reports 35
      stale-surface WARNs, thirteen of them these (the review's count); the homes are in `_bmad-output/program-pyforge/migration-v6-v7/homes-pyforge-marshal.tsv`.
    location: scripts/bmad_v7_fold.py:28
    severity: medium
  - summary: >-
      The TEA generator moved from `_bmad/scripts/bmad_tea_playwright.py` to `scripts/bmad_tea_playwright.py` after the
      cutover (commit 0229e76680), but the testing charter's surface still names the old path: the glob is a
      stale-surface WARN and the new file is an `ungoverned` FAIL. Re-point the testing charter's surface to the new
      path (or allowlist it), with a Surface reconcile line.
    evidence: >-
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md` line 12 opens
      `pyforge-testing-charter: [_bmad/scripts/bmad_tea_playwright.py, ...`; `scripts/bmad_tea_playwright.py` is in
      the ungoverned list of `spec-surface` on this lane.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:12
    severity: medium
  - summary: >-
      `spec-surface-check` still exits 2 after the one stamp, on 128 `ungoverned` FAILs that other Stories of the move
      left: the 119 `.devin/skills/*` links and `skills-lock.json` of the skills move, `scripts/skill_lock_check.py`
      and `scripts/skill_tree_move.py`, the conversion's `scripts/bmad_v7_convert.py` and `scripts/bmad_v7_verify.py`,
      the fold's `scripts/bmad_v7_fold.py`, `scripts/bmad_v7_fold_check.py` and `scripts/bmad_v7_fold_guild.py`, and
      `scripts/bmad_tea_playwright.py`. 124 of them were ungoverned at the cutover already. Each needs a surface or an
      allowlist line from its owner (the skill paths are steward 164.11's).
    evidence: >-
      On a scratch clone of this lane, after `scripts/spec_surface_check.py --prune` and the scoped stamp of all 18
      keys, `python -m pyforge.doctor.sources spec-surface` reports 128 ungoverned FAILs and 35 stale-surface WARNs,
      nothing else; `scripts/spec_surface_allowlist.txt` names none of the 128.
    location: scripts/spec_surface_allowlist.txt:1
    severity: medium
  - summary: >-
      Surface globs that name `.claude/skills/...` (mason's `.claude/skills/conda-forge-expert/**` and
      `.claude/skills/mason-*/**`, scribe's `.claude/skills/pyforge-*/SKILL.md`, the unifying strategy's
      `.claude/skills/pyforge-*/**` and eight `.claude/skills/bmad-agent-*/**`, steward's two conda-forge-expert
      scripts, marshal's six bmad-sprint-planning and bmad-retrospective paths and one conda-forge-expert meta folder)
      match nothing since every skill became a real folder under `.agents/skills/` (git matches no path below a link):
      21 stale-surface WARNs by the review's count (19 in the build's), and the real files' drift is measured by no Spec. They move with the skill paths (steward
      164.11 owns the allowlist lines that name a skill path; the surfaces may be its or the fold's repair).
    evidence: >-
      `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md` line 10 names
      `.claude/skills/conda-forge-expert/**`; `spec-surface` on this lane reports it as a stale-surface WARN. Read at the
      close: steward Story 164.11's store patch (landed after this lane was cut) re-pointed mason's, steward's and the
      unifying strategy's globs; eight remain, marshal's seven (line 11 of `initiative-pyforge-marshal.md`) and scribe's one.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:11
    severity: low
  - summary: >-
      The stamp script's comment on its lock says the lock is written inline "since this script must stay stdlib-only",
      which no longer holds: the script imports the source's reader and needs PyYAML
    evidence: >-
      2026-12-12, the separate review of Story 83.4. `scripts/spec_surface_check.py` line 209 ends that sentence; the script
      imports `chain.spec_surface_state` and runs under `pyforge-guild`, and the plan's own Result says the prune test
      moved to `scripts-lib-test.txt` because the file needs PyYAML. No owner is named.
    location: scripts/spec_surface_check.py:209
    severity: low
  - summary: >-
      A first stamp given `--reason` names no governed-file count in its Surface reconcile line, because the reason
      replaces the text that carries the count; the lead's planned stamp is a first stamp
    evidence: >-
      2026-12-12, the separate review of Story 83.4. `scripts/spec_surface_check.py` line 405 builds
      `reason or f"{_FIRST_REASON}: {n} governed file(s)"`, so with `--reason` the count is gone. No owner is named.
    location: scripts/spec_surface_check.py:405
    severity: low
  - summary: >-
      The cutover parity test records its converted side once, at `48424758c1`, and the review asks that its docstring say
      so plainly: the converted report is a recording and not a read of today's tree
    evidence: >-
      2026-12-12, the separate review of Story 83.4. The docstring of
      `src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py` (lines 5 to 7) names
      `v7-governed.json.gz` as the files each key governs "as this Story's reader collects them ... at `48424758c1`"
      without saying that a later change to a surface does not move it. No owner is named.
    location: src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py:5
    severity: low
  - summary: >-
      MARSHL-CAP-235 speaks of the scoped stamp's `--spec NAME`, where the script now takes `<initiative>/<spec slug>`
    evidence: >-
      2026-12-12, the separate review of Story 83.4 named the capability as still speaking of a `--spec` in the form of
      before the move; `initiative-pyforge-marshal.md` line 539 reads "`--write-baseline --spec NAME` merges only that
      spec's entry" at this close. The line is capability text, left for the lead session.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:539
    severity: low
---

<intent-contract>

## Intent

**Problem:** on the converted tree `spec-surface` globs `_bmad-output/projects/*/planning-artifacts/specs/spec-*/SPEC.md`
and finds none: every Spec is folded into its initiative ticket, which keeps `surface` and `surface-drift-exclude` as
mappings by Spec slug (steward Story 164.4). The source reads no surface and FAILs 8,334 tracked files `ungoverned`
(exit 2 on `48424758c1`); the stamp script finds no Spec either, so no scoped stamp or prune can run.

**Approach:** the source and the stamp script read both lists, by Spec slug, from the nine initiative tickets through
the store adapter (`sources/store.py`, extended in a commit of its own); the stamp script imports the source's own
reader instead of restating it. A Spec is keyed `<initiative>/<spec slug>` (`doctor/pyforge-doctor`,
`marshal/pyforge-core`, `guild/pyforge-charter`), the form 83.3 gave the chain-sprawl baseline. Drift is reconciled by
a `Surface reconcile` line on the initiative's `.memlog.md` that names the Spec slug and the file's full path, and the
scoped stamp appends that line itself before it writes the baseline (ruling (ak)).

### Readings this Story makes

- **A Spec's surface**: the value of its slug in the initiative ticket's `surface` mapping: a list of globs, a scalar
  read as one glob, `[]` an explicit empty surface; a slug with no value, or a value of another shape, is one
  `spec-surface-unevaluable` WARN for that key, as an unreadable `SPEC.md` was. Its exclusions are its slug's value
  in `surface-drift-exclude`; its drift mode its slug's value in `surface-drift`, `memlog` when absent (no v6 Spec set
  one, and the fold keeps no such key).
- **A Spec's memlog** is its initiative's `.memlog.md`, which the adapter hands out. Several Specs share one
  (marshal's three, steward's five, the guild's four), so a Spec's contract hash is taken over the `Surface
  reconcile` lines of that memlog that name its slug, not over the whole file: a line for one Spec, the stamp's own
  among them, does not move another's contract and turn its gating `drift` FAIL into a `drift-presumed` WARN.
- **A line names a Spec** when it holds the phrase `Surface reconcile` and its slug as a word of its own: the bare slug,
  `spec-<slug>` or `<initiative>/<slug>`, not as part of a path (`src/shared/packages/pyforge-core/x.py` does not name
  `pyforge-core`). **It names a path** when it holds the full path bounded by a space, a quote, a bracket or
  punctuation, never as part of a longer path. Drift of a governed path is reconciled, as before, when the Spec's
  contract moved since the baseline and one of its lines names the path.
- **The stamp's line**: `- (event) Surface reconcile <date> (spec-surface stamp, <initiative>/<slug>): <reason>.
  Paths: <path> ...`, one per Spec stamped, naming each path that differs from the baseline entry (a first stamp
  names the count instead); the form `scripts/planning_freeze_check.py` already admits. Written before the baseline,
  under the baseline's lock; when a memlog cannot be written, nothing is written and the memlogs already written in
  that stamp are restored. The baseline then takes each Spec's contract hash as it reads after the append.
- **A tree with no planning store**: every surface is unknown, so the source reports one `spec-surface-unevaluable`
  WARN and suppresses coverage as for an unreadable Spec; the missing baseline stays a FAIL (the empty-tree partition
  of `test_sources_unmeasured.py` is unchanged).
- **`--prune`** keeps every key an initiative ticket names, readable surface or not, and every key of an initiative
  whose ticket cannot be read; it removes the rest; zero discovered initiatives over a non-empty baseline refuse.

## Boundaries & Constraints

**Always:** reach every store path through `sources/store.py`; show each new or restated test red first; read every
verdict from its exit code; keep every check code, `Source` member and exit code.

**Never:** edit a `tickets.toml`, a `SPEC.md`, an initiative ticket, a memlog, `contract.md` or the baseline
`scripts/.spec-surface-baseline.json`; run a bare `--write-baseline`; read `archive-v6/`.

## Acceptance Criteria

The Story's Given / When / Then / And, as `archive-v6/epics.md` § Story 83.4 holds them.

## Binding

- Capability: DOCTOR-CAP-88 and DOCTOR-CAP-59 (amended 2026-12-06 and 2026-12-07); FR-21, FR-33; no AD moves.
- Ruling (ak), 'Line on the initiative memlog (Recommended)'; bar: ruling (p), 'One bar (Recommended)'.

## Verification

**Commands:** the spec-surface unit tests and the stamp's tests; the cutover parity test; `spec-surface-check` on
the lane and on a scratch clone after the stamp; doctor's two halves and `tests/scripts` compared by failing test id
with the start commit (`48424758c1`); both cross-station ratchets; `lint-types`; the planning-store guard; the
retired-path guard.

## Result

Built on `v7-w2-doctor-f` from `48424758c1`; code complete at `b18e6e44fb`. Red logs in the lane's scratch folder
(`lane-doctor-f/b3/red/`).

**What changed.** `sources/chain.py` reads each Spec's `surface`, `surface-drift-exclude` (and `surface-drift`, which no
ticket writes) by slug from the nine initiative tickets through the adapter, keys it `<initiative>/<spec slug>`, and
judges drift against the Spec's own `Surface reconcile` lines on the initiative memlog (the v6 `SPEC.md` reader and its
four helpers are gone). `sources/store.py` hands out `initiative_memlog` (its own commit and test).
`scripts/spec_surface_check.py` imports the source's reader instead of restating it; `--spec`, `--accept` and `--prune`
take `<initiative>/<slug>`; a scoped stamp appends one line per Spec it stamps (`- (event) Surface reconcile <date>
(spec-surface stamp, <initiative>/<slug>): <reason>. Paths: ...`) under the lock, before the baseline, and restores
every memlog it wrote when one cannot be written; `--reason` is new. The names marshal's landing loads (`REPO_ROOT`,
`_live_state`, `_read_baseline`, `_unreconciled_paths`) keep their shapes, and the `drift` message still ends with
`--write-baseline --spec <key>`, which marshal parses. The three coverage-gate allowlist lines are dropped (the guild's
`coverage-gate-independence` now governs those scripts); the retired-path guard's baseline loses five rows.

**Then → test (red log).**
- Drift FAILs until the initiative memlog names slug and full path: `test_sources_chain_spec_surface.py::
  test_a_drifted_file_fails_until_the_initiative_memlog_names_its_spec_slug_and_full_path` (`red-83-4-unit.log`,
  `red-83-4-unit-final.log`: 48 of 65 fail on the source as it stood).
- A line under another Spec's slug does not reconcile: `::test_a_line_that_names_the_path_under_another_specs_slug_
  does_not_reconcile_it`; and `test_live_sources_chain_spec_surface.py::test_a_stamp_of_one_spec_does_not_move_a_
  sibling_specs_contract`.
- The scoped stamp appends the line before the baseline, and writes neither when the memlog cannot be written:
  `test_live_sources_chain_spec_surface.py::test_a_scoped_stamp_appends_the_line_naming_slug_and_path_before_it_
  writes_the_baseline`, `::test_a_scoped_stamp_writes_neither_line_nor_baseline_when_the_memlog_cannot_be_written`
  (`red-83-4-live.log`: 10 of 10 on the script as it stood; planted: `red-83-4-live-restore-removed.log`,
  `red-83-4-live-swallow.log`).
- Ungoverned: `test_sources_chain_spec_surface.py::test_ungoverned_tracked_file_reports_fail`.
- One `stale-surface` WARN per dead glob: `::test_dead_glob_reports_exactly_one_stale_surface_warn_naming_spec_and_glob`.
- `--prune` by initiative and slug, refusing over zero discovered: `tests/scripts/test_spec_surface_prune.py::
  test_a_dead_key_is_removed_and_printed`, `::test_zero_discovered_specs_over_a_non_empty_baseline_exits_1_and_leaves_
  the_file_untouched`, `::test_a_key_of_an_initiative_whose_ticket_cannot_be_read_stays` (`red-83-4-prune.log`: 10 of
  14; planted: `red-83-4-prune-refusal-removed.log`). The file now needs PyYAML, so it is listed in
  `tests/scripts/scripts-lib-test.txt` and runs in `pyforge-guild`.
- The guild's four Specs read for the first time: `::test_the_guilds_four_specs_are_read_for_the_first_time`.

**And: the cutover parity test.** `tests/unit/test_cutover_parity_spec_surface.py` over
`tests/fixtures/spec_surface_cutover/`: the v6 union, read by `0ecb71b28e`'s own reader on a clone of that commit, is
**8,369** files under 14 keys; the converted union, read by this Story's reader at `48424758c1`, is **8,402** files
under 18 keys; 12 v6 paths are joined by their homes (`join.json`, from the conversion's homes record);
`expected-differences.toml` holds **12 rows over 69 paths** (red on a planted file: `red-83-4-parity.log`):
v6-only, 12 moved planning files whose surface glob still names the v6 path (atlas 1, marshal 9, steward 2), the TEA
generator moved after the cutover (1), five marshal tests deleted after it; v7-only, the guild's six files (below) and
45 files added after the cutover by the move's other Stories.

**And: files the guild governs that an allowlist line also names.** `docs/dreams/README.md` and
`docs/dreams/pyforge-charter.md` (`guild/pyforge-charter`; `docs/dreams/**` stays for the other Dreams);
`docs/governance/coverage-thresholds.toml` (`guild/coverage-gate-independence`; `docs/governance/**` stays for what
remains there); `scripts/coverage_gate.py`, `scripts/coverage_gates_ci.py` and `scripts/run_station_coverage_gate.py`
(their own lines are dropped). Each file keeps its governance. No allowlist line that names a skill path was touched
(steward 164.11's).

**And: the one stamp.** For the lead, under the operator's approval, from the repository root of the merged tree:
`pixi run -e pyforge-guild python scripts/spec_surface_check.py --prune` (removes the 14 v6 keys), then one scoped stamp
naming all 18 keys: `pixi run -e pyforge-guild python scripts/spec_surface_check.py --write-baseline --spec
atlas/pyforge-atlas --spec doctor/pyforge-doctor --spec guild/coverage-gate-independence --spec
guild/feature-flag-governance --spec guild/one-chain-per-station --spec guild/pyforge-charter --spec
herald/pyforge-herald --spec marshal/pyforge-core --spec marshal/pyforge-marshal --spec marshal/pyforge-testing-charter
--spec mason/pyforge-mason --spec scribe/pyforge-scribe --spec steward/foundry-capability-ledger --spec
steward/foundry-regenerate-not-fold --spec steward/pyforge-steward --spec steward/pyforge-unifying-strategy --spec
steward/python-foundry-cutover --spec warden/pyforge-warden --reason "the one stamp from the converted tree (doctor
Story 83.4), keyed by initiative and Spec slug"`. It appends 18 lines to the nine memlogs and writes the baseline.
Run on a scratch clone of `b18e6e44fb`, both exit 0, and `spec-surface` then reports no `no-baseline`, `drift` or
`stale-allowlist`, but still exits 2 on 128 `ungoverned` FAILs the move's other Stories left (deferred below; 124 were
ungoverned at the cutover already) beside 35 `stale-surface` WARNs. So `spec-surface-check` does NOT exit 0 after the
stamp on this lane alone.

**Bar** (`48424758c1` → `b18e6e44fb`, failing ids): doctor unit 0 → 0; doctor live 104 → 104; speed 0 → 0;
`tests/scripts` (pyforge-ci) 7 → 7; scripts-lib 13 → 13 (the prune file now runs there and passes); aggregate 1 → 1;
core ratchet pass; steward ratchet 8 → 8, no line names a file of this Story; planning-store guard 1 → 1 (fold scripts
only); retired-path guard exit 0; `lint-types` exit 0. No new failing id; none repaired. Outside the bar: marshal's
`tests/meta/test_spec_surface_stamp.py` 0 → 13 failing of 17 and the conda-forge-expert skill's
`tests/meta/test_spec_surface_check.py` 1 → 11 failing of 13 (both build v6 `SPEC.md` fixtures; deferred below);
`spec-surface-check` exit 2 → 2 (8,334 `ungoverned` before; 128 `ungoverned`, 18 `no-baseline` and 35 `stale-surface`
WARNs after, the 18 cleared by the stamp).

**And: the follow-up after the review** (the lead's decision (3), 2026-12-16; the review's four findings and the lead's rulings on
the hand-back), on kit-built v7 stores:
`d819cdb150` marshal's `tests/meta/test_spec_surface_stamp.py` (15 tests, all passing; two cases retired, doctor's tests hold them);
`9760f859ac` the landing's reconcile writes the initiative memlog the stamp reads and commits it with the baseline, the three tests of
`test_dispatch_landing_live_tree.py` restated, `test_dispatch_landing.py` naming the initiative's memlog;
`d41dfbc0e2` doctor's live stamp tests for a sibling Spec's line and for the baseline-write failure;
`9f1d792e87` the conda-forge-expert skill's `tests/meta/test_spec_surface_check.py` (`retro(cfe):` v8.110.2, to be renumbered at landing
if 165.6's v8.110.2 lands first; 13 tests, 12 passing, the real-tree test stays red as before; one case retired);
`b606c77edf` a never-baselined Spec is touched by a path under its companion folder `<initiative folder>/<slug>/`, not the v6 spec folder.
The two `deferred:` entries this closes are removed from the frontmatter: the marshal and CFE stamp tests, and `dispatch_land.py:655`.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a1ce533209728c26e`), and no send-back. The first, on lane `v7-w2-doctor-f`
(`48424758c1..87814d43d9`), passed the Story with the lead session's fix-now work attached; the follow-up it asked for was
built by a session apart from the build (`a708de3970454820b`, `87814d43d9..be30f07797`), and the narrow re-review of that
follow-up passed it. So `review_loop_iteration` is 2.

Measures, as the reviewer took them. First round: the drift and reconcile plants are right; the scoped stamp restores the
memlogs when a memlog or the baseline cannot be written; the `--prune` plants are right and it refuses with no tickets
folder; the parity fixtures reproduce exactly (v6: 14 keys and 8,369 files at `0ecb71b28e`; converted: 18 keys and 8,402
files at `48424758c1`); the 36 carried surface lists are equal; a planted regression is named; the lead session's decision (2)
holds (a sibling's stamp cannot clear a drift FAIL); the tree with no store reads as stated; the 55 original tests are kept
and 4 added; after the stamp 128 files are ungoverned and 35 `stale-surface` WARNs remain (124 of the 128 were ungoverned at
the cutover). No new failing id. Of 17 mutants 14 were killed, 2 survived (the first and second deferrals of the review) and
1 is equivalent. The review also found the Story's change newly red outside the bar: 13 of marshal's stamp tests, 10 of the
conda-forge-expert skill's, and three more in marshal's `tests/unit/test_dispatch_landing_live_tree.py`. Re-review: the M7
mutant and both `_restore` mutants go red; the landing tests are restated and not weakened (a planted v6 memlog path is red);
the baseline-only-commit mutant is red in the package half and the live half; the companion-folder rule is held by six planted
mutants; each of the 3 retired tests is held by a named doctor test; no new failing id (marshal live half 64 to 50 in the lane's
way of counting, the skill's meta half 18 to 8, the landing's package tests 150 and 4 more).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The short key form `<initiative>/<spec slug>` is kept; the contract hash over a Spec's own Surface reconcile lines is
   accepted (the review holds that a sibling's stamp cannot clear a drift FAIL); the build's decisions (5) and (6) are accepted.
2. The marshal and conda-forge-expert stamp tests are restated on this lane now, the skill's in a `retro(cfe):` commit with a
   changelog entry, and reviewed with the Story. The review's three extra marshal tests, `dispatch_land.py:655` (test first),
   the untested `_spec_lines` branch (the M7 mutant) and the baseline-write failure branch went to the same follow-up session. At
   the lead session's second pass the never-baselined check (`dispatch_land.py:613`) reads the Spec's companion folder
   (`initiative_dir` and slug) as its own folder, test first, and the plan's two closed deferrals are removed.
3. The conda-forge-expert retro that landed second on one version takes the later number, by the team rule on renumbering: v8.110.3
   (`087e1842f4`, with `ab2d5222c1` for the skill's files and the changelog's `Files` line).
4. The Then's 'exits 0 after the stamp' is not met by this Story, since 128 files stayed ungoverned (decision (4) of the lead
   session): the integration change gives them surfaces or allowlist lines through their owners, and the lead session then
   runs the one scoped stamp, `--prune` first and then 18 literal `--spec` keys with `--reason`, never bare.
5. The status tag of DOCTOR-CAP-88, `(unbuilt; Story 83.4)`, reads `(built 2026-12-12; Story 83.4)`, since it names only this
   Story, which is done; the review found the tag true. DOCTOR-CAP-59 is not rendered: its text gives the key form as
   `initiative-pyforge-<name>/<spec slug>`, which the kept short form makes false as written, and the builder's amended sentence
   (the key form, `--reason`, and the prune test's environment, `pyforge-guild`) is in a hand-back message that is not kept. It
   is left for the lead session, with the contract rows (the two the review found true) and the how-to line of
   `docs/how-to/one-chain-station-ops.md`.
6. The review's low counts are corrected in this plan (thirteen stale `_bmad-output/projects` globs, not twelve; marshal's
   eight policy copies are its own and seven twins; twenty-one `.claude/skills` globs at the review, eight on the wave); its
   code comments, the first-stamp reason and the parity docstring are entries added above, and MARSHL-CAP-235's line is an
   entry for the lead session's capability text.
7. The follow-up's root handoffs are the integration change's: marshal's live tests `test_spec_surface_stamp.py` and
   `test_dispatch_landing_live_tree.py` and the skill's stamp test read `src/shared/packages/pyforge-core/src`,
   `src/shared/packages/pyforge-doctor/src`, `scripts/spec_surface_check.py` and `scripts/memlog.py`.

Landed on the wave's branch through a landing session (`a0f110ecc401d2f12`, lane `v7-w2-land-doctor-g`), with doctor Story 83.3's:
`393103f08f` (the plan, ready for dev) to `fb79bd7632` (the plan names the follow-up commits), 16 commits with the CFE renumber.
The lead session then put the cutover fixture's two files into `[lane.doctor]` of the v6 guard with their reason (the guard 1 to 0).
The landing session read marshal's stamp and landing tests at 169 passed, and `spec-surface` at exit 2 on the wave: 18
`no-baseline` findings (the stamp not yet made), 8 ungoverned scripts, one stale allowlist line (`.agents/skills/**`) and 24
`stale-surface` WARNs.

Stays open: eight deferral entries (three medium, five low); the lead session's one scoped stamp after the integration change;
the texts of decision 5 and the root handoffs of decision 7. No operator-run proof is owed beyond that stamp, which the plan assigns to the lead
session under the operator's approval.

## Spec Change Log

- 2026-12-16: written at ready-for-dev by the build session; moved to in-progress when the build began.
- 2026-12-16: moved to in-review by the build session; six findings outside the surface recorded under `deferred:`;
  the one stamp is the lead's, under the operator's approval (its commands are in the Result).
- 2026-12-12: `done`, closed by the lead session after two review rounds (a pass and the narrow re-review of the follow-up,
  passed by the second; `review_loop_iteration` is 2). Counts are corrected, locations written and four entries added;
  the Result's last part holds the reviews, the lead session's decisions and what stays open.

</intent-contract>
