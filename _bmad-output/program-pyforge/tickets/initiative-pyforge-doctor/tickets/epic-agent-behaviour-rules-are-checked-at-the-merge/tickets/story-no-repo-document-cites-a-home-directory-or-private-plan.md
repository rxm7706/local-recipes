---
title: "86.2: no repo document cites a home-directory or private-memory file"
type: feature
ticket: 2
created: '2026-12-19'
status: done
story: 86-2-no-repo-document-cites-a-home-directory-or-private-memory
spec: spec-pyforge-doctor
difficulty: 'medium'
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/home_path_citations.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/**", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_home_path_citations.py", "src/shared/packages/pyforge-doctor/tests/**", "scripts/detectors.py", "pixi.toml", ".agents/skills/conda-forge-expert/SKILL.md", ".agents/skills/conda-forge-expert/CHANGELOG.md", ".agents/skills/conda-forge-expert/config/skill-config.yaml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "_bmad-output/program-pyforge/**", ".claude/memory/**", "docs/how-to/run-and-understand-detectors.md", "tests/scripts/test_detectors_doctor_sources.py", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md
  - .agents/skills/conda-forge-expert/SKILL.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md
  - docs/reference/agent-instruction-notes.md
  - scripts/detectors.py
warnings: []
---

<intent-contract>

## Intent

**Problem:** `.agents/skills/conda-forge-expert/SKILL.md` links three files of an agent's private memory as authority, at lines 1669 and 2779 by relative links into a `memory/` folder and at line 4913 by a wiki-link; `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md` cites six the same way (lines 82, 105, 114, 136, 533 and 632). None resolves on another machine. `governance-currency` does not read skill bodies, and no detector reads for such citations, although `docs/reference/agent-instruction-notes.md` already says a repository document never cites a home-directory memory file. On 2026-12-19, 68 tracked files named the lead's home folder, most of them records that are never rewritten.

**Approach:** Operator ruling 2026-12-19 (ek), principle P4. A doctor source, `home-path-citations`, reads every tracked `.md`, `.mdc`, `.toml`, `.yaml`, `.yml` and `.json` file under the skills, the planning store, `docs/`, team memory and the root instruction files, and fails a citation of a file in a home directory (a link or path that starts `/home/<user>/`, `/Users/<user>/`, `~/` or `$HOME/` and ends in a file name) or of a file of an agent's private memory (a wiki-link of the form `[[feedback_<name>]]`, `[[project_<name>]]`, `[[reference_<name>]]` or `[[user_<name>]]`, or a link to such a note that resolves to no tracked file). A location named as a location (a folder, such as a default scratch directory) is not a citation, and neither is a pattern whose name is a placeholder in angle brackets, as in this plan. Records that are never rewritten (under `archive/`, a memlog, a dated Dream entry, a plan at `done`) are counted, not judged, and the count is reported. Recipe folders are outside it. The live citations are fixed in the Story: each conda-forge-expert link points at the skill section or team record that holds its rule (the rule stated in the skill where no shared record holds it, recipe rules belonging to the skill), committed alone under a `retro(cfe):` subject with the skill's CHANGELOG; each mason ticket citation the same way. Every other live hit the first run finds is fixed or reported to the lead. It is registered as a repo-scope row of `detectors-ci`.

Ledger key: `86-2-no-repo-document-cites-a-home-directory-or-private-memory`. Type / Effort / Deps: feature / medium / none. Lane group: mechanize.

### Living CAP citations

- DOCTOR-CAP-111 (this Story builds it).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe; doctor's sources exit 0, 2 or 130, never 1.
- Work in the Story's own worktree; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Count the hits by form before the fixes and after, in the Result.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`.
- Never add an exemption or a baseline that clears a finding the Story could fix.
- Never copy a private note's text into the repository without re-verifying it against today's tree.

## Acceptance Criteria

1. The source exits 2 on a fixture file for each citation form (each home-directory prefix with a file name; each wiki-link form; a link to a private note that resolves to no tracked file), and 0 on a fixture of each location form and of each placeholder form; tests in `test_sources_home_path_citations.py`, shown failing before the source exists.
2. A fixture citation under `archive/`, in a memlog, in a dated Dream entry and in a plan at `done` is counted and not judged.
3. `git grep -n -e '../../memory/' -e '\[\[feedback_' -- .agents/skills/conda-forge-expert/SKILL.md _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md` prints nothing, and each former link's rule is reachable from its line.
4. The source exits 0 on the live tree; `python scripts/detectors.py --list` shows it at repo scope and `detectors-ci` runs it.
5. Doctor's two suites, `pyforge-doctor-aggregate-scripts-test` and `test-ci-meta` exit 0.
6. DOCTOR-CAP-111's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the id-map script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for DOCTOR-CAP-111.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_home_path_citations.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-aggregate-scripts-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild test-ci-meta` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild detectors-ci` -- expected: exit 0

**Manual checks:**
- `lint-types`, `spec-surface-check` and `docs-currency-check` exit 0.
- The conda-forge-expert commit passes the skill's own commit-subject rule.

## Result

Built 2026-12-19 on the lane branch `sr-86-2-home-paths`. Acceptance Criteria 1 to 5 are met; Criterion 6's ledger row and
id-map row are the lead's (see the last section).

### What was built

- `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/home_path_citations.py`: the `home-path-citations` source.
  Registered as `Source.HOME_PATH_CITATIONS` (scope `repo`, subject `fleet`, owner `doctor`), dispatched in
  `sources/__main__.py`, in `data/report-schema.json`, in the contract (registry, check-code and input tables), as the pixi
  task `home-path-citations-check` and as the `detectors-ci` row `("home-path-citations", "home-path-citations-check")` of
  `scripts/detectors.py`. `python scripts/detectors.py --list` prints it as `repo    home-path-citations    subject=fleet
  owner=doctor`.
- Findings: one FAIL `home-path-citation` per judged citation (evidence `path`, `line`, `form`, `citation`; forms
  `home-abs`, `home-tilde`, `home-var`, `wiki-link`, `memory-link`), and one OK summary row `home-path-citations` last, whose
  evidence counts `files_scanned`, `judged`, `records_counted`, `records_by_class`, `locations_named` and `vendored_skipped`.
  A tree git cannot list, or one with no file in scope, is one `home-path-citations-unevaluable` WARN.
- Live fixes: `SKILL.md` (G2, G32 and the v8.54.3 history line), two history lines of the skill's `CHANGELOG.md` and its
  `automation/README.md` (a `retro(cfe):` commit with the CHANGELOG note, then a second `retro(cfe):` commit that
  regenerates `config/failure-catalog.yaml`, whose source hash moves with `SKILL.md`; no version number moved); the six
  citations of `feedstock-refresh.md` (the mason ticket); and every other live hit the first run found (below).
- The compiled doctor skill is re-anchored in place at 0.1.8 (`models.py` by 6 lines, `sources/__main__.py` by 4), as
  `1a9369e40b` did for the two sources before; the anchors were moved by mapping each cited line through the files' diff.

### Hits by form, before and after the fixes

Counted by the finished source over the tree at the branch point (`4588ba15bb`) and over this branch's tip.

| Form | Before | After |
|---|---|---|
| `home-abs` (`/home/<user>/`, `/Users/<user>/` and a file name) | 23 | 0 |
| `home-tilde` / `home-var` (`~/`, `$HOME/` and a file name, not a tool's own file) | 24 | 0 |
| `wiki-link` | 7 | 0 |
| `memory-link` (a link to a private note that resolves to no tracked file) | 3 | 0 |
| Judged citations, total (files) | 57 (24) | 0 (0) |
| Counted in records, not judged | 70 | 70 |

The 70 record citations are 9 under `archive/`, 4 in dated Dream entries, 53 in plans at `done` and 4 in memlogs. 845 files
of the skills `skills-lock.json` installs are skipped, as the vendor's text.

### Three readings the plan did not spell out

The first is ratified (below); the other two stand as built and the lead may rule otherwise.

1. Ratified on 2026-12-19 as the lead's reading of ruling (ek), principle P4 (a lead's decision, not an operator ruling), after
   the review of this Story: recorded on the doctor initiative's memlog as a `Surface reconcile` event (a `(decision)` line with
   no requirement-line change reds scribe's `test_spec_not_behind_memlog`) and stated in DOCTOR-CAP-111's companion paragraph;
   the requirement line does not move. A tool's own file at its fixed place under a hidden home folder (`~/.netrc`,
   `~/.claude.json`, `~/.pixi/config.toml`) is a location, not a citation: a hidden name at the home root with at most one
   folder below it (the `.config`, `.local/share` and `.local/state` roots are not counted as that folder; `.cache` is not
   a relaxed root, and `~/.cache/pyforge-preflight-tmp/` is the one documented scratch location, so a file under
   `~/.cache/<work>/` is a citation: the lead's tightening of 2026-12-19). Read literally, every home
   prefix with a file name is a citation, which leaves 260 more judged hits in 94 files (245 `~/`, 15 `$HOME/`; counted by
   the same source with the rule switched off) that tell a reader where a tool keeps its own file, and every Story of this
   effort that names a user-level settings file would fail the merge bar. A file deeper than that slot (a note under the
   agent's project folder, a work note under `~/.cache/<work>/`) and any `/home/<user>/` path stay citations. The rule is
   `_is_tool_slot` in the source and the tests `test_a_location_named_as_a_location_is_not_a_citation` and
   `test_a_file_deeper_in_a_tools_folder_than_its_own_slot_is_a_citation` hold it.
   The two sops lines (`docs/explanation/enterprise-deployment.md`, `docs/how-to/rotate-platform-secrets.md`) keep their
   reworded form, a file and the folder that holds it: the sops age key file `keys.txt`, in the `age` folder of `sops` under `.config`, is three names under that root,
   so the unchanged depth rule still reads it as a citation, and restoring it would red the gate. Raising the depth for
   `.config` would loosen the rule the lead tightened.
2. A skill that `skills-lock.json` installs is outside the scope. Five hits sat in three such skills; a one-line edit of a
   vendored skill folder fails the estate's lock checks, so the Story could not fix them. A lock that is absent or not
   JSON means every skill is judged.
3. The records the plan lists are the only ones counted. Deferred-work ledgers, research documents and dated reviews are
   judged, and the 23 ledger hits, 4 research hits, 5 review hits, 2 proposal hits, 2 deployment-guide hits and 4 epic-ticket hits
   were fixed: a path is taken out, the row's id, status and evidence stay.

### Red, then green

Each command ran from the worktree root. Red is the run against the tree before the source existed.

| Test | Red command and exit | Green |
|---|---|---|
| The source's unit file (62 tests) | `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_home_path_citations.py -q -x`: exit 2, `ImportError: cannot import name 'home_path_citations'` | exit 0, 62 passed |
| Vendored-skill tests, added after the first green | the same file, `-k "lock or vendor"`: exit 1, 1 failed (the skill the lock installs was judged) and 2 passed | exit 0 |
| The closed taxonomy | `tests/unit/test_models.py::test_source_taxonomy_is_exactly_this_closed_set`: exit 1 | exit 0 |
| The dispatch table | `tests/unit/test_sources_dispatch.py`: exit 2, `ImportError` | exit 0 |
| The `degrade_on_exception` call sites | `tests/unit/test_sources_registry.py`: exit 1 | exit 0 |
| Source independence | `tests/meta/test_source_independence.py`: exit 2, `AttributeError: type object 'Source' has no attribute 'HOME_PATH_CITATIONS'` | exit 0 |
| The `detectors-ci` row | `pixi run --frozen -e pyforge-doctor python -m pytest tests/scripts/test_detectors_doctor_sources.py -k home_path -q`: exit 1 | exit 0 (83 passed in the whole file) |
| The live tree | `python -m pyforge.doctor.sources home-path-citations` before the fixes: exit 2, 57 FAIL findings | exit 0, 0 judged |

The three contract tests (`test_sources_match_the_contract`, `test_inputs_name_every_source`,
`test_check_codes_match_the_contract`), the harness-folder guard
(`test_no_reader_of_doctors_reaches_a_skill_through_a_harness_folder`) and the two compiled-skill tests
(`test_skf_domain_skill.py`) failed in the first `pyforge-doctor-live-test` run (exit 1, 6 failed) and pass now.

### Exit codes at the tip

| Command | Exit |
|---|---|
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` | 0 (3377 passed) |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` | 0 (1634 passed, then 4) |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-aggregate-scripts-test` | 0 (83 passed) |
| `pixi run --frozen -e pyforge-guild test-ci-meta` | 0 (8301 passed, 7 skipped) |
| `pixi run --frozen -e pyforge-guild detectors-ci` | 0 (`home-path-citations` reads `pass`) |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-guild spec-surface-check` | 0 (after eight scoped stamps over seven Specs) |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources ticket-trace --fail-unevaluable` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-lint --fail-unevaluable` | 0 |
| `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` | 0 (34 passed) |
| `git grep -n -e '../../memory/' -e '\[\[feedback_' -- <the skill's SKILL.md> <the mason ticket>` | 1 (nothing printed) |

Every commit that touches the conda-forge-expert skill has a `retro(cfe):` subject and moves its `CHANGELOG.md`
(`mason_cfe_surface_check` is green in `detectors-ci`).

### Left for the lead

- Criterion 6: DOCTOR-CAP-111's capability-ledger row (`pyforge steward cutover plan --append`) and its id-map row (the fold
  script's `--append-row`). Until they land, the `capability-ledger` source reads `DOCTOR-CAP-111: post-PIN unclassified
  --append` (a WARN, exit 0).
- Several lanes add a doctor Source and re-anchor the compiled doctor skill: the shifts in `models.py` and
  `sources/__main__.py`, the `report-schema.json` enum, `_DEGRADE_CALL_SITES`, the contract tables and the scoped stamps
  will conflict on merge. After the merge, re-run the re-anchor (map each cited line through the diff of the two files, as
  here) and the scoped stamps, then `docs-detectors` and `docs-pixi-tasks`.

### Review fixes (2026-12-19)

The Story's review came back CHANGES (2 MEDIUM, 5 LOW). Each item is one commit; the plan stays at `in-review`.

- M1, the lead's reading (a lead's decision, not an operator ruling): the tool-file carve-out is recorded on the doctor
  initiative's memlog and stated in DOCTOR-CAP-111's companion paragraph; the EARS line does not move. A `(decision)` line
  with no requirement-line change reds scribe's `test_spec_not_behind_memlog` (run first: exit 1, "behind its memlog"), so
  it is a `Surface reconcile` event, the form the team-memory hub record prescribes (exit 0, 34 passed).
- M2: `.cache` is no longer a relaxed root, and `.cache/pyforge-preflight-tmp/` is the one documented scratch location. The
  test row now uses the real folder name; new rows hold that a file under the scratch folder passes and a file in any other
  work folder, a sibling folder of a similar name and a nested folder of the same name fail. Red first: 4 failed against the
  unchanged source (`pixi run --frozen -e pyforge-doctor python -m pytest <the unit file>`: exit 1, 7 failed with L3's three),
  then exit 0. The two sops lines keep their reworded form (above).
- L2: a sentence mark after a path is tested for a folder and for a file. Run on a scratch copy of the package with the
  trailing-mark strip removed, 5 of the 8 rows fail (exit 1); with the strip, all pass.
- L3: `file:///home/<user>/notes.md` and `file:///Users/<user>/notes.md` are citations, and so is one bare name directly under
  a person's home folder (`/home/<user>/NAME`); deeper, a bare name is a location, and a hidden folder still reads as a
  file until the tool-slot test clears it (the docstring says so). The new rule flagged the legacy atlas skill's compiled
  metadata, which names the repository root as a folder (three lines); `source_repo` and `source_root` are now ".".
  Red first: the two file: URL rows and the bare-name row failed (exit 1), then exit 0.
- L4: G32 lost the clause "confirm it is green on the Python you set" (the skill carries it nowhere else), the CHANGELOG
  note counts three links and the wiki-link, the failure catalog's source hash is regenerated, all in one `retro(cfe):`
  commit that moves the CHANGELOG; the mason ticket says "G62" in a separate commit.
- L5, reported and not edited: 13 tracked files outside the scanned roots name the lead's home folder: a harness-written
  operator file under `.bmad-loop/operator/`, `scripts/seed_claude_consent.py` (a docstring), `.vscode/settings.json`, an
  archived gist, and eight files of seven recipe folders (`recipes/podman-desktop/` twice, six `recipe.yaml` files).

Re-run at the tip: the unit file 79 passed; `pyforge-doctor-test` 3394 passed; `pyforge-doctor-live-test` exit 0 (1634 passed,
then 4); `pyforge-doctor-aggregate-scripts-test` 83 passed; `test-ci-meta` 8301 passed, 7 skipped; `detectors-ci`,
`home-path-citations-check`, `docs-currency-check`, `memlog-fidelity-check`, `spec-surface-check` and `lint-types` exit 0;
`ticket-trace` and `spec-lint` with `--fail-unevaluable` exit 0; scribe's `test_spec_not_behind_memlog` 34 passed. On the live
tree the source judges 0 citations and counts 85 in records (10 archive, 4 dated Dream entries, 67 plans at `done`, 4
memlogs; the bare-name rule widened the count from 70).

### Re-review fixes (2026-12-19)

The re-review passed with three LOW notes, each taken in its own commit; the plan stays at `in-review`.

- R1: the carve-out is worded as the source counts it, in DOCTOR-CAP-111's companion paragraph and the source docstring: a
  hidden name at the home root and the file with nothing between them (`~/.pixi/config.toml`); under `.config`,
  `.local/share` and `.local/state` one folder more (`~/.config/pip/pip.conf`); a note under `~/.claude/projects/` and a
  file under `~/.cache/<work>/` are citations. Wording only.
- R2: the paragraph states the vendored-skill skip (a skill that `skills-lock.json` installs is the vendor's text and is
  counted as skipped), which makes reading 2 above ratified too, with one `Surface reconcile` event on the doctor memlog,
  labelled the lead's call and not an operator ruling (scribe's `test_spec_not_behind_memlog`: exit 0, 34 passed).
- R3: two unit rows hold that `Clone it into ~/projects` and its `$HOME/` form are locations. With the bare-name rule applied to
  every form on a scratch copy of the package, both fail (exit 1, 2 failed); on the real source the unit file passes (81 tests).
