---
title: '44.11: the scribe skill and persona are rebuilt on the v7 store'
type: chore
ticket: 11
created: '2026-12-17'
status: done
story: 44-11-the-scribe-skill-and-persona-are-rebuilt-on-the-v7-store
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: [".agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/SKILL.md", ".agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/metadata.json", ".agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/provenance-map.json", ".agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/context-snippet.md", ".agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/references/full-cli-contracts.md", ".agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/references/full-api-reference.md", ".agents/skills/pyforge-scribe/active", ".agents/skills/pyforge-scribe/skill-brief.yaml", ".agents/skills/.export-manifest.json", ".agents/skills/bmad-agent-scribe/SKILL.md", ".agents/skills/bmad-agent-scribe/customize.toml", ".agents/skills/bmad-agent-scribe/transcripts/scribe-recall-e2e.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/marshal-policy.toml", "AGENTS.md", "scripts/v6_planning_path_baseline.toml", "src/shared/packages/pyforge-scribe/tests/meta/test_no_harness_skill_path.py", "src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py", "src/shared/packages/pyforge-scribe/tests/meta/test_station_persona.py", "src/shared/packages/pyforge-scribe/tests/meta/test_skf_skill_ownership.py", "src/shared/packages/pyforge-scribe/tests/meta/test_guild_env_membership.py", "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py", "src/shared/packages/pyforge-scribe/tests/meta/test_cutover_wording.py", "src/shared/packages/pyforge-scribe/tests/meta/test_sentinel_intake.py", "src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py", "src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py", "src/shared/packages/pyforge-scribe/tests/unit/conftest.py", "src/shared/packages/pyforge-scribe/tests/unit/test_extras_move_list.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md
  - docs/dreams/pyforge-scribe.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred:
  - summary: >-
      Skill Forge's config makes the managed section of `AGENTS.md` name every station skill's root through the
      harness link, so scribe's `root:` line still reads `.claude/skills/pyforge-scribe/` after the export; the Story's
      And says it names the real folder.
    evidence: |-
      2026-12-17. `_bmad/skf/config.yaml` sets `snippet_skill_root_override: .claude/skills/`; the export of
      pyforge-scribe 0.1.4 wrote `|[pyforge-scribe v0.1.4]|root: .claude/skills/pyforge-scribe/` into the managed
      section and into `0.1.4/pyforge-scribe/context-snippet.md`, as the herald, steward, atlas, mason and warden
      rebuilds did. The config is steward's file and this Story may not edit it. Closes when steward changes the
      override to `.agents/skills/` and each station's skill is exported again.
    location: _bmad/skf/config.yaml:21
    severity: low
  - summary: >-
      Scribe's group of the `v6_planning_path_baseline.toml` is not empty after this Story: 50 rows remain without a reason, each a file
      of another Story's.
    evidence: |-
      2026-12-17. After this Story the group holds 50 rows with no reason (the 44.9 team-memory records and hubs, the
      two `docs/reference` pages, `AGENTS.md`'s SKF block and one line of the bmad:context block, `pixi.toml:13`, the
      compact-observed fixture, and `test_compile.py`, `test_recall.py` and `test_spec_not_behind_memlog.py`, which
      plant a v6 store path) and 24 rows with a written reason. The Story's And asks for the group empty but for the
      parity module's row; that holds only for the rows this Story's surface owns (the persona, the brief and the
      nine re-pointed tests, all removed).
    location: scripts/v6_planning_path_baseline.toml:393
    severity: low
  - summary: >-
      One generated phrase of the rebuilt skill's Overview is stale.
    evidence: |-
      2026-12-17. Line 59 of `0.1.4/pyforge-scribe/SKILL.md` says "T1 by ast-grep, with `GraphSchemaMissing` read by
      eye at T1-low", while `index_move_list`'s signature is also carried at T1-low in the map. It is generated
      text, so it was not edited by hand; the next rebuild writes it from the map. `skill-check` itself was not run
      (the session hook refuses the Node package runner); the operator runs it.
    location: .agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/SKILL.md:59
    severity: low
  - summary: >-
      No test holds the verbs and flags of the skill's Quick Start table and of `references/full-cli-contracts.md`
      against the live Typer app, so a renamed flag in the skill's text goes unseen.
    evidence: |-
      2026-12-17, the separate review of Story 44.11; the owner is scribe's next skill Story. With `--hub NAME` changed
      to `--topic NAME` and `--scope SLUG` to `--project SLUG` in the Quick Start table, scribe's live half still
      passed (456, exit 0). The reviewer checked every verb and flag by hand against `--help`: all real.
    location: src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py:1
    severity: low
  - summary: >-
      The skill test's `[SRC]` citation check holds only that a cited file exists and the cited lines are in range,
      not that the lines say what the sentence cites.
    evidence: |-
      2026-12-17, the separate review of Story 44.11; the owner is scribe's next skill Story. `src_citation_problems`
      checks file and line bounds; the reviewer spot-checked 20 citations by hand, and all land.
    location: src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py:96
    severity: low
---

<intent-contract>

## Intent

**Problem:** the compiled scribe skill 0.1.3 cited the station contract at its v6 `planning-artifacts` path, said the estate catalog read the v6 manifests and `bmad-help.csv` and the `.claude/skills/` directories git lists, and quoted `recall_cmd`'s `--scope` help text from before Story 44.2; the persona `bmad-agent-scribe` loaded the removed `_bmad/bmm/config.yaml` and consulted the skill through the harness folder; scribe's `marshal-policy.toml` and twelve test files named `.claude/skills/` paths, which match nothing git lists now that those are links.

**Approach:** the brief is re-pointed (contract at its ticket-tree place, version 0.1.4, a Carry note for the readers Stories 44.1 to 44.3 and 44.12 left), the skill is rebuilt from it with `skf-update-skill` and exported with `skf-export-skill` (headless, no hand edit of the skill), the persona activates as steward Story 165.10 left every station persona's, the policy's two lines and the tests name the real tree, and two new checks hold the result.

Ledger key: `44-11-the-scribe-skill-and-persona-are-rebuilt-on-the-v7-store`. Type / Effort / Deps: chore / M / Stories 44.1 to 44.4, 44.6, 44.7 (done), steward 164.2, 164.7, 164.9, 165.4 (done). Flag: none (a chore).

### Readings this Story makes

1. **What a rebuild writes by hand.** None of the skill. The tracked `provenance-map.json` is the forge map with `source_repo` prefixed to each `source_file` (team memory, the rule on running `skf-update-skill`, items 5 and 6), made by the earlier rebuilds' `pkg_map.py`; `metadata.json` carries the run's `source_commit`, the contract's v7 path in `doc_sources` (the update refreshes `doc_sources` for a docs-only skill only) and `stats` as the earlier rebuilds left them (every documented export is the public API, coverage 1.0: the run's own counts read `exports_public_api` 1 and `public_api_coverage` 62.0 from the package barrel).
2. **The harness folder in tests.** A root marker names `.agents/skills` (the marker the move keeps). A file that must name a harness folder to do its work (the parity module's table of the folder each harness scans and its planted lines, the catalog tests that plant a harness folder of links, the projection test's plant, the persona test's plant of a v6 activation, the retired-name table) stays, each with its written reason in the baseline and in `PINS` of `test_no_harness_skill_path.py`, as doctor's tests did (`test_station_persona.py`, `test_sources_*.py`).
3. **The persona.** Step 1 passes `--project-root`, step 5 loads the core config through `resolve_config.py`, and the consult path is `.agents/skills/pyforge-scribe/active/pyforge-scribe/SKILL.md`: the same text steward's persona carries.
4. **The SKF block's root line.** It keeps `.claude/skills/pyforge-scribe/` because Skill Forge's config sets `snippet_skill_root_override`; the export is not hand-edited (a deferral above).

## Boundaries & Constraints

**Always:**
- Write each test first and show it red: on the untouched tree or on a planted input.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never write a link or a real folder into `.claude/skills/` or `.devin/skills/`.
- Never edit a `SPEC.md`, a memlog, a ledger, a Dream, a `tickets.toml` or a generated page; never hand-edit the compiled skill, its anchors or the SKF block.
- Never run a tool from the package runner's cache (`skill-check` is the operator's step).

## Acceptance Criteria

**Given** the skill 0.1.3, its brief, the persona, scribe's policy and twelve test files described above
**When** the brief is re-pointed, the skill rebuilt and exported, the persona and policy re-pointed and the tests moved to the real tree
**Then** every `[SRC]` and `[AST]` citation of 0.1.4 resolves at its line; the skill names `contract.md` at the initiative's folder and no `planning-artifacts` path; `test_station_persona.py` and `test_skf_skill_ownership.py` exit 0; the persona's activation names no `_bmad/bmm/config.yaml`; no file under scribe's package outside `PINS` and no line of scribe's `marshal-policy.toml` names a `.claude/skills/` path; `bmad-estate-check` exits 0
**And** the SKF block of `AGENTS.md` moved only through `skf-export-skill` (its scribe row, v0.1.3 to v0.1.4, and the date of the section's marker), the root stays within its cap; the version folders already tracked are not edited; no link or folder was written into `.claude/skills/` or `.devin/skills/`

**Commands (each verdict read from its exit code):**

- `pytest src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py src/shared/packages/pyforge-scribe/tests/meta/test_no_harness_skill_path.py src/shared/packages/pyforge-scribe/tests/meta/test_station_persona.py src/shared/packages/pyforge-scribe/tests/meta/test_skf_skill_ownership.py` in `-e pyforge-scribe` exits 0.
- `python scripts/v6_planning_path_check.py` exits 0; `python scripts/bmad_estate_check.py` exits 0.
- `pyforge-scribe-test` and `pyforge-scribe-live-test` exit 0.

</intent-contract>

## Binding

- Capability: spec-pyforge-scribe SCRIBE-CAP-2, SCRIBE-CAP-16 and SCRIBE-CAP-32 (as amended; no further text change), SCRIBE-CAP-28 (amended 2026-12-07; the clause tagged for this Story: the compiled skill read at its real path) and SCRIBE-CAP-4 (the contract companion); no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the entries of 2026-12-07 on the operator's answers and of 2026-12-12 on this Story; `docs/dreams/pyforge-steward.md`, rulings (x), (aa), (bd) and (y) of 2026-12-07.
- Epic: Epic 44, wave 3 of the execution branch; lane `v7-w3-scribe-44-11`, cut at `6211c987f1`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result (2026-12-17, build session; review is another session's)

Commits on `v7-w3-scribe-44-11` (cut at `6211c987f1`): `e53afc5615` (persona), `1d76237615` (policy lines), `1912ff544e` (tests and the two new checks), `29b1fd70cd` (brief), `30839109e0` (the rebuild), `692bfb3b22` (baseline), and the commit that records this plan. Logs are in the build session's scratch folder `w3-scribe-44-11/`.

- **Start bar** (`start-pkg.log`, `start-live.log`): package half 573 passed, 5 skipped, exit 0; live half 434 passed, 1 skipped, exit 0; no failing id. Core's `test_station_exclusions_only_shrink.py`: 18 passed (`start-ratchet-core.log`); steward's `test_station_tests_trigger_map.py`: 69 passed (`start-ratchet-steward.log`).
- **Each Then, red first.**
  - Persona (activation v7, no v6 module config, no harness skill path): `red-persona.log`, 3 failed on the untouched persona (`test_live_persona_activation_is_v7`, `test_the_persona_names_no_skill_path_under_a_harness_folder`, `test_persona_is_bmad_launcher_not_skf_compiled`), 19 passed after.
  - Contract at the initiative's folder, no v6 planning path, no retired source, brief at the v7 contract, policy lines, version: `red-skill-follows-v7-store.log`, 5 failed on 0.1.3, the old brief and the old policy (the contract in the skill, the contract in the brief, the stale lines of the skill, the harness path in the brief, the policy), 12 passed on 0.1.4. The `[SRC]` citation check and the version check are red on planted inputs (`test_a_citation_past_the_end_or_in_a_missing_file_is_named`, `test_a_brief_version_that_is_not_the_active_version_is_named`); on 0.1.3 the citations resolved already (Stories 44.2 and 44.3 re-anchored them in place).
  - No harness skill path in scribe's package: `red-no-harness-path.log`, run on the package at `6211c987f1` plus the new module: 1 failed naming 27 lines in nine files, 11 passed (the planted-input cases).
  - `test_skf_skill_ownership.py` (provenance of all 62 entries and the AST anchors): green on 0.1.4.
- **The rebuild.** `skf-update-skill` then `skf-export-skill`, headless, run by a Sonnet helper session on the lane (tier Forge; the `SKF_UPDATE_RESULT_JSON` status `success`, 0.1.3 to 0.1.4, the `SKF_EXPORT_RESULT_JSON` status `success`; run folders in `skf-run-folders/`). 62 exports documented (52 before; added `LockEntry`, `LockedSource`, `Module`, `PhaseRow`, `classify`, `read_lock`, `read_lock_versions`, `read_records`, `read_skf`, and `GraphSchemaMissing`, which the package lazily re-exports in `__all__`; updated `read_help`, `read_installed`, `read_skills`, `recall_cmd`); the three [MANUAL] blocks preserved; no `planning-artifacts`, `bmad-help.csv`, `.claude/skills/` or `.devin/skills/` string in `SKILL.md`. I checked the Catalog and `--scope` text against `scribe recall --help` and `catalog.py`. `skill-check` was not run. The export rewrote only scribe's row of the managed section of `AGENTS.md` (v0.1.3 to v0.1.4, the `[CARRIED]` marker lifted) and the date of the section's marker; the file is 16,372 bytes and 184 lines, under the caps.
- **Body fits skill-check (fix-now, the lead's request after the rebuild).** The 0.1.4 body measured 699 lines and 5397 whitespace-split words (709 lines with the frontmatter), over skill-check's 500 lines (error) and 5000 tokens (warning), as herald 0.1.10's did. I reshaped it **in place at 0.1.4**, not as 0.1.5, because 0.1.4 had not left this lane (herald bumped to 0.1.11 because 0.1.10 was already on the integration branch). `restructure.py` (scratch) moved Quick Start's verb-by-verb prose, verbatim, into a Tier-2 `## Full CLI Contracts` and put one table line per verb, with its gotcha and the SRC citations the old prose carried, in Quick Start; `skf-shard-body.py ... --budget 400 --word-budget 4500 --skip-manual` then moved Full CLI Contracts and Full API Reference to `references/full-cli-contracts.md` and `references/full-api-reference.md` (181 and 144 lines), each replaced by a linked `> See` pointer; Full Type Definitions stayed inline, the budget being met. **Body: 394 lines and 3073 whitespace-split words** (helper: 393 lines, 3073 words). The three [MANUAL] blocks stay in the body; the frontmatter is byte-identical; every non-blank line of the old body is in the new body or a reference (0 missing). `skf-verify-provenance-completeness.py verify` against the forge map: `pass`, 62 exports and 62 entries, 0 stale, 0 citation findings, 149 skill citations scanned (the references included), 80 matched; `skf-validate-output.py`: 0 issues. The brief carries the layout so the next rebuild reproduces it. Tests (`test_skill_body_fits_skill_check_limits`, `test_every_reference_is_linked_from_the_body`, red on the 699-line body in `red-body-limits.log`: `body.max_lines: 699 > 500` and no reference file; plus the reference-reading SRC, AST-anchor and stale-text checks and their planted cases) pass: package half 585 passed, 5 skipped; live half 456 passed, 1 skipped (`end3-pkg.log`, `end3-live.log`); the steward ratchet still fails only the three handoff-declaration cases named above (`end3-ratchet-steward.log`).
- **After the helper.** The tracked `provenance-map.json` of 0.1.4 was a copy of 0.1.3's; I rewrote it from the forge map with `source_repo` prefixed (62 entries) and set its `source_commit` and `grounding` to the contract's v7 path and `29b1fd70cd`; `metadata.json` got the same commit, the contract's v7 path in `doc_sources` and the stats reading above.
- **End bar** (`end-pkg.log`, `end-live.log`): package half 585 passed, 5 skipped, exit 0 (573 before; the 12 new cases are `test_no_harness_skill_path.py`); live half 451 passed, 1 skipped, exit 0 (434 before; 5 persona cases and the 12 of `test_skill_follows_the_v7_store.py`); no new failing id. Core's ratchet 18 passed (`end-ratchet-core.log`). Steward's trigger-map ratchet (`end2-ratchet-steward.log`): 66 passed, 3 failed, all one cause: `test_skill_follows_the_v7_store.py` hands the repository root to `initiative_dir` and is not in `ROOT_HANDOFF_INPUTS` (the first run also named two path-like literals of the new modules as reads, which I removed). The entry is the lead's (steward's file); it is in the hand-back.
- **Guards.** `python scripts/v6_planning_path_check.py` exit 0 with scribe's group cut by the 11 rows this Story's files no longer need; `python scripts/bmad_estate_check.py` exit 0 (the skill's frontmatter description did not move, so no catalog re-render); steward's brief validator test for the stations' briefs passes on the new brief. `ruff check` and `ruff format --check` on the 12 changed Python files: exit 0.
- **For the lead.** Marshal's `test_policy_globs_follow_the_store.py` lists the two old scribe policy globs as excepted lines owned by this Story; with the policy re-pointed that test's `test_the_lists_only_shrink[scribe]` is red until the two entries are removed (`marshal-glob-test.patch` in the scratch folder applies cleanly; it is marshal's file, so this Story did not edit it). Spec surface: the 0.1.4 files and `scripts/v6_planning_path_baseline.toml` join scribe's reconcile; `scripts/.spec-surface-baseline.json` lists only the 0.1.3 files.
- **Review.** Separate session; a failed review sends the Story back.

### Reviews and `done`, 2026-12-17 (the lead session)

- One full review, by a separate session (operator ruling (bx)): PASS, no send-back, two low deferrals (above) and a
  nit: the references are 180 and 143 lines by `wc -l`, not 181 and 144, and the body 393 by `wc -l` (394 is the
  test's `split("\n")` count); no limit is near. As the reviewer measured: the persona's activation commands run
  (`resolve_customization.py` and `resolve_config.py`, exit 0) and name the real skill path; every verb's `--help` exits
  0 and every flag the skill names is live; 73 `[SRC]` and 79 `[AST]` citations resolve; 62 provenance entries, 0
  misses; the body 3073 tokens; scribe's package half 585 passed, 5 skipped, and live half 456 passed, 1 skipped; 15
  mutants, all killed. The builder's three deferrals match what the reviewer measured.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the builder's decisions stand; the 0.1.4 body, 709 lines with its frontmatter, is sharded in
  place at 0.1.4, as herald 74.7 did, since 0.1.4 had not left the lane; the `AGENTS.md` SKF block keeps every row and
  takes the later `updated:` stamp where herald 74.7 also changed it. At integration: steward's `ROOT_HANDOFF_INPUTS`
  declares the new skill test's root handoff and CI's `scribe_live_paths` names scribe's marshal policy
  (`66b5c18249`); steward's persona test reads scribe's content skill at its real path, the third integration edit the
  review found (`dbe148218e`); marshal's policy-glob test drops the two scribe lines it held (`0860122995`); steward's
  skill-path test drops scribe's policy from its waiting list (`5aa8c361bc`); and steward's persona test leaves the v6
  planning-path baseline (`9eadfee0cd`). The close renders SCRIBE-CAP-28's `(unbuilt; Story 44.11)` tag as built
  (`1de022ad18`).
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `1450d6c692` (lane commits
  `e53afc5615` to `aaa7e8b0f1`), then the five integration commits above. Epic 44's ticket reads `done` with this close.
- Open: five low deferrals (the builder's three and the review's two); the operator's skill-check of scribe 0.1.4 after
  the merge (operator ruling (cw), 'After the merge, non-blocking (Recommended)').
