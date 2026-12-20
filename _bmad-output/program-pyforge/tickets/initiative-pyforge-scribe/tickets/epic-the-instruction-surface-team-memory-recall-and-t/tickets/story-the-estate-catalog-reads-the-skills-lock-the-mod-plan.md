---
title: '44.3: the estate catalog reads the skills lock, the module records and the one real skill tree'
type: chore
ticket: 3
created: '2026-12-12'
status: done
story: 44-3-the-estate-catalog-reads-the-skills-lock-and-the-module-records
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py", "src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py", "scripts/bmad_estate_check.py", "docs/reference/bmad-estate-llms-full.md", "_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-44-3-the-estate-catalog-reads-the-skills-lock-and-the-module-records.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - docs/governance/bmad-module-set.toml
  - skills-lock.json
  - .agents/skills/bmad/scripts/bmod_utils.py
  - .agents/skills/bmad/scripts/setup.py
  - .agents/skills/bmad/scripts/modules.py
warnings: []
deferred:
  - summary: >-
      Steward's adoption register still feeds v6 and retired names into the estate catalog: the bmad-method hazards
      cell names the v6 manifest, and the routing table names bmod-tea and skills neither the lock nor the tree holds.
    evidence: |-
      2026-12-12, scribe Story 44.3 build. The catalog quotes register cells as they read (AD-2). In
      `docs/reference/bmad-estate-llms-full.md` § 4 the bmad-method row's hazards cell reads "pipeline-truth reads
      conda-meta, not `_bmad/_config/manifest.yaml`" (adoption-register.md:15, which also gives bmad-method as 6.12.0
      against the 7.2.1 pins), and the routing rows quote `bmod-tea` as a routed skill (:36), the five builder skills
      (:37), `mc-*` (15) (:38) and `bmad-cis-*` (10) (:44), none of which `skills-lock.json` or `.agents/skills/`
      holds. The Story's Then says no rendered line names `manifest.yaml`, a `bmod-*` folder as a skill, or a skill
      neither the lock nor the tree holds; every line the generator writes itself meets it, these quoted cells do
      not. The register is steward's companion, and no Story was found that repairs these cells (steward Story 164.6,
      done, had the register on its Surface). The lead session decided on 2026-12-12 that CAP-32's clause and
      the Story's Then judge the lines the generator itself writes, with a register cell quoted as it reads; the
      register's rows still need their upkeep. Closes when rows 15, 36, 37, 38 and 44 of the register read as the
      v7 estate is, with steward's `test_adoption_register.py` restated in the same change (it asserts that a
      `bmad-cis-*` row exists in § 2).
    location: _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/adoption-register.md:15
    severity: medium
  - summary: >-
      The page's count of a module's skills counts every name the record lists, also one the tree does not hold,
      where v7's own reader counts the names present.
    evidence: |-
      2026-12-12, the separate review of Story 44.3, planted on a scratch clone: `bmad-ghost` added to the `skills`
      list of `bmod-method` makes § 1 read 14 and § 2 read 13. Line 954 takes `len(module.members)`; upstream
      filters to the names present (`.agents/skills/bmad/scripts/setup.py` line 1583). No record of the real tree
      lists an absent name. Closes when the count is of the names the tree holds, with that planted case as a test.
    location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py:954
    severity: low
  - summary: >-
      Three edges of reading a module record differ from v7's own reader: a byte-order mark is refused, a record
      file git ignores inside a listed folder is still read, and two codes that differ only by case are two modules.
    evidence: |-
      2026-12-12, the separate review of Story 44.3, each planted on a scratch clone. A record is read as plain
      UTF-8 (line 456) where upstream reads `utf-8-sig`: a mark on `bmod-method/bmod.toml` gives exit 2, "not valid
      TOML" (it fails closed). A `bmod.toml` that git ignores inside a git-listed folder gives exit 0 and the same
      page, so "git-listed" is true of the folder and not of the record file. Upstream refuses two module codes that
      differ only by case (`setup.py` line 1753); the catalog renders two modules. None occurs on the real tree.
      Closes when each edge reads as upstream's does or is refused by name, with a test.
    location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py:456
    severity: low
  - summary: >-
      The guard that keeps a skill outside a module out of the phase table is held by no test.
    evidence: |-
      2026-12-12, the separate review of Story 44.3: with `skill.kind != KIND_MODULE` removed from `read_help`
      (line 585) all 55 cases of the catalog's test file pass. No clause of the Then binds it and no record of the
      real tree is affected. Closes when a case fails with the guard removed.
    location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py:585
    severity: low
---

<intent-contract>

## Intent

**Problem:** `scribe catalog bmad-estate` reads `_bmad/_config/manifest.yaml` and `_bmad/_config/bmad-help.csv`, which the v7 cleanup of steward Story 164.2 removed, so the check and `bmad-estate-check` exit 2 on the tree and two `scripts-lib-test` cases fail with them. It also lists skills from `.claude/skills/`, which since steward Story 164.9 holds only links below which git lists nothing, and it groups skills by name prefixes of skills v7 retired.

**Approach:** the catalog reads the installed modules, their versions and their skills from the module records (`bmod.toml` with `[bmod]`), each skill's source, ref and content hash from the tracked `skills-lock.json`, a skill's module from its own record and its phase from its own record's `[skill.help]`, and lists the skills from every git-listed, not-ignored `.agents/skills/*/SKILL.md`. A skill the lock does not hold is shown with no ref, as Skill Forge's when Skill Forge's own record of its install lists it, and as the estate's own otherwise. The page is re-rendered with `scribe catalog bmad-estate --write`.

Ledger key: `44-3-the-estate-catalog-reads-the-skills-lock-and-the-module-records` (the slug of the title it was minted with). Type / Effort / Deps: chore / M / steward:S-164.1, steward:S-164.2 and steward:S-164.9 (all done on the wave's branch). Flag: none (a chore).

### Readings this Story makes

1. **The stop-and-ask, answered by the lead session.** Two records carry `[bmod]` and no `skills` key: `.agents/skills/bmad-creative-agent-director/bmod.toml` (code `creative`, version `7.2.1`) and `.agents/skills/bmad-founder-agent-advisor/bmod.toml` (code `founder`, version `7.2.1`); each also holds a `[skill]` table. The answer is a decision of the lead session under the operator's standing word of 2026-12-11, ruling (cd), 'Pre-approve, keep final gate (Recommended)', which covers the plan assumptions left to the operator, upstream's v7.2 default first; it is not the operator's words. It takes upstream's own reading, confirmed here in bmad-method 7.2.1's scripts: `parse_bmod_table` (`.agents/skills/bmad/scripts/bmod_utils.py:150`) requires `code` (line 151) and `version` (line 154) and reads `skills` as optional (line 157, `None` when the key is absent, line 171); upstream's discovery (`.agents/skills/bmad/scripts/setup.py:1564`, `discover_installation`) takes a module's skills from `member_names` (`setup.py:1772` to `1777`): the `skills` list when the key is present, else the record's own folder when the record also holds `[skill]`; and the remove mode gathers the record's folder with the listed skills (`.agents/skills/bmad/scripts/modules.py:383`) but deletes it as the record, apart from the member skills (`modules.py:489` and `490`). So a record with `[bmod]` and no `skills` key is a module whose one skill is its own folder, and the catalog does not stop on it. The stop holds for a record that lacks `version` (or `code`), for a `skills` key that is present and not a list of names, and for a record that is not valid TOML: each is `could-not-run`, exit 2, naming the record. Scribe reads the records with `tomllib`; no upstream script is imported.
2. **The record folders, read narrower than the answer's second point.** The answer says the folder that holds every record counts as a skill of its module, as `modules.py:383` gathers it. The Story's Then says no rendered line names a `bmod-*` folder as a skill, and SCRIBE-CAP-32 says a record folder is read as a record. This build follows upstream's discovery (`member_names`), which counts the record's own folder as a skill only when the record carries no `skills` key: `bmod-core-tools`, `bmod-method`, `bmod-tea` and `bmod-toolsmith` are shown in § 1's `Record` column as their modules' records, never as skills, and `bmad-creative-agent-director` and `bmad-founder-agent-advisor` are shown as "the record's own folder" of `creative` and `founder`. The page says which skills come from the `skills` list and which is the record's own folder. The lead may rule otherwise.
3. **The sources that are not BMOD modules.** Measured on `61de1452e4`: the lock holds 58 entries; the tree 123 entries, 120 skill folders (119 with a git-listed `SKILL.md`, and `cf-atlas-legacy` with its `active/*/SKILL.md`), the folders `knowledge` and `shared` with none, and one file; no lock entry is missing from the tree. 41 records: 4 `bmod-*` (core-tools 11, method 13, tea 9, toolsmith 2), the two above, and 35 skill records naming their module. 23 lock entries are in no record's `skills` list: the two single-skill modules and the four record folders (all now read as above), and 17 from sources `docs/governance/bmad-module-set.toml` names as non-module sources (`bmad-loop`, `utility`, `labs`). These 17 are shown as "locked, with no module record", grouped by the lock's own `source` (ruling (h) for the utility and labs skills, ruling (z) for bmad-loop's three), with their ref and hash; no module is invented. None failed the Then, so nothing stopped.
4. **A skill outside the lock.** Skill Forge's when Skill Forge's own record of its install, `_bmad/_config/skf-manifest.yaml` (which SCRIBE-CAP-32 keeps as a source while Skill Forge writes it), lists `<skf_folder>/<skill>/SKILL.md`; the estate's own otherwise. Neither has a ref, and neither is reported missing. `docs/governance/estate-skills.toml` is not read. The Then's "names `manifest.yaml`" is read as the v6 file `_bmad/_config/manifest.yaml`; the page names `_bmad/_config/skf-manifest.yaml` as a source, and the test's pattern excludes it.
5. **The lock in the disagreement table.** A member's lock version is the ref of each lock entry whose `source` is the member's GitHub repository (from its URL in `suite-members.yaml`); a release tag `vX` reads as `X`, a commit ref as it stands. It joins the register version, the `pixi.toml` floor and the local recipe; a disagreement is rendered, never resolved.
6. **A second record of one module code** is set aside, as upstream's `select_module_records` (`setup.py:1734`) keeps the first by folder name; it is named in § 1, never listed as a skill.
7. **What the generator quotes.** A register cell is quoted as the register reads (AD-2). Two of those quotes fail the Then's last clause as written: § 4's `bmad-method` hazards cell names `_bmad/_config/manifest.yaml`, and § 4's routing table quotes rows that name `bmod-tea` as a routed skill and skills neither the lock nor the tree holds (`bmad-cis-*`, the five builder skills, `mc-*`). Every line the generator writes itself meets the clause. Held for the lead; a deferred row names the register.
8. **The reader names stay.** `read_installed`, `read_help` and `read_skills` keep their names with the v7 sources (the module records, each skill's `[skill.help]`, the one real tree), so the compiled scribe skill 0.1.3, which cites `catalog.py` by line, is re-anchored in place by the team rule rather than left with citations to removed names; its rebuild is Story 44.11's.

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-32 (amended 2026-12-06, and 2026-12-07 on the operator's rulings (y), (z) and (bd); the clauses tagged `(unbuilt; Story 44.3)`); FR-59; the Constraints *The catalog derives, never decides* and *No station internals for a constant* hold; no AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red: on the untouched catalog, on a planted input or on a mutant restored byte for byte.
- Read every verdict from its exit code, never through a pipe.
- Run the scribe write verb only through this worktree's own environment, from its root.

**Never:**
- Never edit a `SPEC.md`, a memlog, `epics.md`, a ledger, a Dream or the spec-surface baseline.
- Never change `skills-lock.json`, `docs/governance/bmad-module-set.toml`, `docs/governance/estate-skills.toml`, `scripts/skill_lock_check.py`, or a file Stories 44.8 and 44.7 changed.
- Never import upstream's scripts into scribe; read the records with scribe's own TOML reading.
- Never hand-edit `docs/reference/bmad-estate-llms-full.md`.

## Acceptance Criteria

The Story's Given / When / Then / And in `epics.md` (heading `### Story 44.3:`), unchanged.

## Verification

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py` exits 0.
- `pixi run --frozen -e pyforge-guild scribe catalog bmad-estate --check` exits 0.
- `pixi run --frozen -e pyforge-guild bmad-estate-check` exits 0.
- `tests/scripts/test_bmad_estate_check.py::test_committed_catalog_matches_its_sources` and `tests/scripts/test_docs_bmad_estate.py::test_the_committed_catalog_is_current_in_this_checkout` pass in `pyforge-guild`.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` and `pyforge-scribe-live-test` exit 0.

</intent-contract>

## Binding

- Capability: spec-pyforge-scribe SCRIBE-CAP-32 (the clauses tagged `(unbuilt; Story 44.3)`); FR-59; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the entries on the move; `docs/dreams/pyforge-steward.md`, rulings (c), (h), (x), (y), (z), (aa) and (bd), and the entries of 2026-12-11 and 2026-12-12 on Stories 164.1, 164.2 and 164.9.
- Epic: Epic 44, wave 2 of the execution branch; branch `v7-w2-scribe-b`, cut from the earlier scribe lane at `61de1452e4`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's, for the wave.

## Result (2026-12-12, build session; review is another session's)

Commits on `v7-w2-scribe-b`: `ee73f51b75` (the catalog, its test, the CLI help and the detector's docstring),
`1b706db6d3` (the scribe skill re-anchored), `af4de62757` (the page re-rendered; the CLI how-to's date),
`a58d1bbe6b` (the types mypy asked for), `398365bf2a` (the skill's citations follow), and the commit that records
this section. Logs are in the build session's scratch folder `lane-scribe-b/`, named below.

- **Measured before the change** (on `61de1452e4`): `bmad-estate-check` exit 2, "cannot read
  _bmad/_config/manifest.yaml" (`start-bmad-estate-check.log`); the two `scripts-lib-test` cases exit 1, 2 failed
  (`start-two-cases.log`); `docs-currency` exit 2 with 13 findings, one of them the catalog's generator unable to
  run (`start-docs-currency.log`); `governance-currency` exit 1, 30 lines, none on the catalog
  (`start-governance-currency.log`); `pyforge-scribe-test` exit 0, 468 passed, 5 skipped; `pyforge-scribe-live-test`
  exit 0, 350 passed, 1 skipped. The tree and lock counts are in reading 3.
- **Red first.** The rewritten `test_catalog_bmad_estate.py` on the untouched `catalog.py`: exit 1, 8 failed, 1
  passed, 44 errors (`443-red-untouched-catalog.log`; the fixture could not find the lock and record constants,
  `SECTION_SOURCES` named neither, the guard named four `.claude` constants in the old module, and the git tests'
  tree reader was missing). The one that passed, the no-network and no-station-internals guard, is shown red by
  mutant m9. Nine mutants on the finished module, each killed with its own case red and the file restored byte for
  byte (`cmp` clean), run again on the final source (`mutants/final/`): m1 a record folder listed as a skill (2
  failed), m2 the tree read through the links folder (1), m3 the version check removed (1), m4 a `.claude`
  constant planted (1), m5 the `skills` key check removed (3), m6 the lock left out of the disagreements (2), m7
  the absent-module branch removed (1), m8 a record without `skills` given no skill (1), m9 a `urllib` import
  planted (1). The scribe skill's provenance and anchor tests went red with the rewrite (exit 1, 2 failed,
  `443-skf-ownership-after.log`) and green after the re-anchor (5 passed).
- **Green.** `test_catalog_bmad_estate.py` exit 0, 55 passed. `pixi run --frozen -e pyforge-scribe scribe catalog
  bmad-estate --write` from the worktree root exit 0; a second write left the file byte-identical (`sha256sum -c`
  OK). The guild env's `scribe catalog bmad-estate --check` exit 0; `bmad-estate-check` exit 0 (turned green); the
  two `scripts-lib-test` cases exit 0, 2 passed (turned green). `_bmad/_config/` holds only `skf-manifest.yaml`.
- **The page.** Six modules with version and lock ref (core-tools, creative, founder, method, toolsmith 7.2.1 at
  `v7.2.1`; tea 4.10.3 at `v4.10.3`); 116 skills, each once: 37 under their modules, 17 under the three locked
  sources with no module record, Skill Forge's 16 and the estate's own 46 with no ref; no lock entry outside the
  tree; `knowledge` and `shared` named as folders with no `SKILL.md`. No line names `bmad-help.csv`,
  `installShims` or a `.claude/skills/` path, and no skill table holds a `bmod-*` row or a duplicate row. One line
  names `_bmad/_config/manifest.yaml` and § 4's routing table names `bmod-tea` and skills neither the lock nor the
  tree holds, each inside a cell quoted from steward's register (reading 7; the deferred row).
- **Scribe's suite on the final source** (`final2-scribe-pkg.log`, `final2-scribe-live.log`): `pyforge-scribe-test`
  exit 0, 495 passed, 5 skipped (the five `test_graph_store_plane.py` cases, lines 55, 87, 151, 189 and 210, that
  run in `pyforge-foundry-full`); `pyforge-scribe-live-test` exit 0, 350 passed, 1 skipped (`test_first_portal_slice.py:213`,
  Django not in the environment).
- **Lint and the shared checks.** `pixi run --frozen -e pyforge-guild lint-types` exit 0 (`final-lint-types-2.log`;
  its first run found five mypy errors in the new module, fixed in `a58d1bbe6b`); `skill-lock-check` exit 0;
  `steward-share-tree-test` exit 0, 4 passed.
- **Other lanes on the final source.** `docs-currency` exit 2 with 12 findings, the start's 13 less the catalog's
  generator warning, which turned green (`after-docs-currency-2.log`); `governance-currency` exit 1, the same 30
  lines as the start (`after-governance-currency.log`); `spec-surface` exit 2, the same lines as the earlier lane's
  run on its final source (`after-spec-surface.log`). Steward's suite, once at the end (`final-steward-pkg.log`, `final-steward-live.log`): `pyforge-steward-test` exit 0, 2736 passed, 4 skipped, then 33 passed; `pyforge-steward-live-test` exit 0, 2137 passed, 4 skipped, then 74 passed, the start tree's counts. `pixi run --frozen -e pyforge-guild bmad-estate-check` exit 0.
- **Outside the minted Surface.** The scribe skill 0.1.3, re-anchored in place by the team rule for a change that
  moves lines a compiled station skill cites: `.agents/skills/pyforge-scribe/0.1.3/pyforge-scribe/SKILL.md` (24
  export anchors and 6 source ranges into `catalog.py`, and a dated note naming what still describes the earlier
  reader), `provenance-map.json` (24 `source_line` values, the source commit, grounding date and spec),
  `metadata.json` (the source commit), and `.agents/skills/pyforge-scribe/skill-brief.yaml` (a carry note). The
  skill's signatures and prose for the catalog are Story 44.11's rebuild. `docs/how-to/station-cli-operations.md`:
  its `verified:` moves from 2026-12-06 to 2026-12-12, because it lists scribe's `cli.py` under `sources:`; its
  scribe claims were re-read against the source and no sentence changed.
- **Spec surface, for the lead's reconcile lines.** spec-pyforge-scribe: `catalog.py`, `cli.py`,
  `test_catalog_bmad_estate.py`, `scripts/bmad_estate_check.py`, and the four skill files above.
  spec-pyforge-unifying-strategy: `catalog.py`, `cli.py`, `test_catalog_bmad_estate.py`. spec-pyforge-core:
  `catalog.py`, `cli.py`. spec-pyforge-doctor: `docs/how-to/station-cli-operations.md`. The page is under the
  `docs/reference/**` allowlist row.

**Review and `done`, 2026-12-12 (the lead session).** One full review, on Sonnet and in a session separate from the
build session (operator rulings (bx) and (ce)), on the lane's head `ccd83e9b62`: PASS, with no finding that sends the
Story back. It counted the tree with a script of its own (116 skills in four groups and 4 `bmod-*` record folders) and
found the page's groups the same, name for name; checked the 54 module and locked rows against the lock, the 6 module
rows against the records, and the 37 phase rows against each record; ran `pyforge-scribe-test` (exit 0; 495 passed, 5
skipped) and `pyforge-scribe-live-test` (exit 0; 350 passed, 1 skipped), `lint-types`, `bmad-estate-check` and
`skill-lock-check` (exit 0 each); saw the new test file red on the catalog of `61de1452e4` and 55 passed at the head;
made 22 changes of its own to the catalog on a scratch clone (21 caught; the one not caught is the fourth `deferred:`
entry); planted 13 inputs for the refusals; and re-rendered the page to the same bytes. `scripts-lib-test` exits 1 on
one case there, `test_detectors_blocking_step_is_green_on_this_branch[deferred-work]`, which this Result did not name:
the detector reads the `deferred:` entries the intake had not taken yet, at `61de1452e4` too, and the lead session's
intake at this close clears it.

The lead session's decisions, each under operator ruling (cd) and recorded on the Dream, not the operator's words.
The Then's last clause and SCRIBE-CAP-32's judge the lines the generator itself writes, and a cell of steward's adoption
register is quoted as it reads: the catalog derives and never decides (AD-2), so it cannot clean a quoted cell, and
the first `deferred:` entry keeps the register's upkeep. A `bmod-*` folder is a module's record and not a skill, and a
record with no `skills` key is a module of one skill, its own folder, as upstream's `member_names` reads
(`.agents/skills/bmad/scripts/setup.py` lines 1772 to 1777); the second sentence of the lead session's earlier answer
in the build brief, that a record's folder always counts as a skill, was wrong and is withdrawn. The re-anchor of
skill 0.1.3 in place stands, and Story 44.11 is told that the skill still documents the old reader. Merged into the
wave's branch as `bdddf51361`.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-scribe-b` from the Story's text in `epics.md`, released by ruling (cb), 'Release all 75 (Recommended)'. Status `draft`, then `ready-for-dev`, then `in-progress` as the tests were written red.
- 2026-12-12: the stop-and-ask answered by the lead session under ruling (cd), 'Pre-approve, keep final gate (Recommended)' (reading 1; a decision of the lead session, not the operator's words). `in-review` after `398365bf2a`, with the Result above and one deferred row (steward's register cells the catalog quotes).
- 2026-12-12: `done`: the separate review passed on `ccd83e9b62`; three `deferred:` entries added from it and the first restated; written `done` by the lead session after the merge into the wave's branch (`bdddf51361`).

## Criteria from v6 epics.md (Story 44.3)

As an agent that opens `docs/reference/bmad-estate-llms-full.md` before it invokes a BMAD skill,
I want the catalog derived from what the v7 install records and from the one tree the skills are real in,
So that the estate picture names the modules and skills that are installed, and no file the move deleted.

**Type:** chore • **Effort:** M • **Deps:** steward:S-164.1, steward:S-164.2, steward:S-164.9 (every skill is a real folder under `.agents/skills/`) • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-32 (amended 2026-12-06, and 2026-12-07 on the operator's rulings (y), (z) and (bd)); FR-59; the Constraints *The catalog derives, never decides* and *No station internals for a constant* hold; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py`, `src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py` (the `catalog bmad-estate` help text), `src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py`, `scripts/bmad_estate_check.py` (its docstring names the v6 manifests and the skills folder), `docs/reference/bmad-estate-llms-full.md` (re-rendered by `scribe catalog bmad-estate --write`)
**Given** `read_installed` reads the core version, the modules and the `installShims` flag from `_bmad/_config/manifest.yaml`; `read_help` reads phase, sequence and module from `_bmad/_config/bmad-help.csv`; and `_family_for` groups skills by name prefix (`bmad-testarch-`, `bmad-cis-`, the builder names). The rehearsal's cleanup removed both files and left `_bmad/_config/skf-manifest.yaml` (the snapshot's section 14.3). v7 renames the `bmad-testarch-*` skills, removes the `bmad-cis-*` and builder skills, and records what is installed in `skills-lock.json` and in each module's record (`bmod.toml`), with each skill's phase in its own record (the snapshot's sections 2.4 and 3). `SKILLS_RELPATH` in `catalog.py` is `.claude/skills`, and the catalog lists every git-listed, not-ignored `.claude/skills/*/SKILL.md`. By the operator's rulings of 2026-12-07 (x), "Several harnesses", (aa), "All seven", and (bd), "One real tree for everything", every skill is a real folder under `.agents/skills/` after the move and `.claude/skills/` holds only links, below which git lists nothing (the rehearsal's one-tree report); by (y), "Outside, from conda package (Recommended)", Skill Forge's skills are in no lock; by (z), "Lock at released tag (Recommended)", bmad-loop's three are in it; and the Skills CLI lays each module's record folder (`bmod-*`) beside the skills (the layout report)
**When** the catalog reads the installed modules, their versions and their skills from the module records, each skill's source, ref and content hash from the tracked `skills-lock.json`, a skill's family from the module its record names, and its phase from its own record; the skills are listed from every git-listed, not-ignored `.agents/skills/*/SKILL.md`; a skill the lock does not hold is shown as what the tree makes it (Skill Forge's, laid from the conda package `pixi.lock` pins; the estate's own, tracked in no lock); a `bmod-*` folder is read as a module's record and not as a skill (this plan's choice from the layout report); the retired skills and the `installShims` line leave the render; and `SECTION_SOURCES` names the lock and the records
**Then** `pixi run -e pyforge-guild scribe catalog bmad-estate --check` exits 0 on the execution branch's tree, which has no `_bmad/_config/manifest.yaml`; it exits 1 after a fixture moves a version in a module record or a ref in the lock without a re-render, and 2 when the lock is missing or unreadable; the rendered page names every installed module with its version and the ref the lock pins, every skill under the module that owns it, and the skills ruling (h) keeps as plain tracked skills; a skill outside the lock is rendered with no ref and is never reported as missing; on a fixture tree whose `.claude/skills/` holds only links each skill is listed once; and no line the generator itself writes names `manifest.yaml`, `bmad-help.csv`, `installShims`, a `.claude/skills/` path as the skills' folder, a `bmod-*` folder as a skill, or a skill that neither the lock nor the tree holds, while a cell of steward's adoption register is quoted as it reads (amended 2026-12-12 by the lead session under operator ruling (cd): the catalog derives and never decides, AD-2, so it cannot clean a quoted cell)
**And** the generator still makes no network call and imports no `pyforge.<station>` internals; `--write` with no source change leaves the file byte-identical; `pixi run -e pyforge-guild bmad-estate-check` exits 0, 1 on drift and 2 when it cannot run; `test_catalog_bmad_estate.py` pins the three exit codes and the digest set against `SECTION_SOURCES`; a version that disagrees between the lock, the `pixi.toml` pins and a member's recipe is rendered as a disagreement and never resolved; the suite's members are the ones steward Story 164.6 leaves in `recipes/bmad-suite/suite-members.yaml` (operator rulings 2026-12-07 (aq): 'All four leave (Recommended)' and (ar): 'Leave the suite (Recommended)'), which the catalog reads and never types; a unit test fails when `catalog.py` holds a string constant that names `.claude/skills`; the Story stops and asks if a module record lacks its version or its skill list
**Status:** done (released by the operator on 2026-12-11; built and reviewed in separate sessions on 2026-12-12, and written `done` by the lead session in wave 2's pull request)

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-26` (FR-59). Restored on the evidence of `archive-v6/epics.md` line 2007, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-32 (amended 2026-12-06, and 2026-12-07 on the operator's rulings (y), (z) and (bd)); FR-59; the Constraints *The catalog derives, never decides* and *No station internals for a constant* hold; no AD moves.
