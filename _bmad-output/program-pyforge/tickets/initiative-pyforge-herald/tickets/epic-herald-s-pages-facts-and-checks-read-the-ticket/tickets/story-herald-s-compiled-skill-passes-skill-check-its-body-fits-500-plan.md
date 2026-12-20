---
title: "74.7: Herald's compiled skill passes skill-check: its body fits 500 lines and the detail moves to references"
type: chore
ticket: 7
created: '2026-12-17'
status: done
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: [".agents/skills/pyforge-herald/0.1.11/pyforge-herald/SKILL.md", ".agents/skills/pyforge-herald/0.1.11/pyforge-herald/references/full-verb-contracts.md", ".agents/skills/pyforge-herald/0.1.11/pyforge-herald/references/full-api-reference.md", ".agents/skills/pyforge-herald/0.1.11/pyforge-herald/references/full-type-definitions.md", ".agents/skills/pyforge-herald/0.1.11/pyforge-herald/metadata.json", ".agents/skills/pyforge-herald/0.1.11/pyforge-herald/provenance-map.json", ".agents/skills/pyforge-herald/0.1.11/pyforge-herald/context-snippet.md", ".agents/skills/pyforge-herald/active", ".agents/skills/pyforge-herald/skill-brief.yaml", ".agents/skills/.export-manifest.json", "AGENTS.md", "scripts/v6_planning_path_baseline.toml", "src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-pages-facts-and-checks-read-the-ticket/tickets/story-herald-s-contract-test-docs-sources-skill-and-pe-plan.md
  - .agents/skills/skf-update-skill/references/body-split.md
  - .agents/skills/skf-create-skill/assets/compile-assembly-rules.md
warnings: []
deferred:
  - summary: "The compiled skill still cites capabilities as spec-pyforge-herald:CAP-n, where contract.md and the id map use HERALD-CAP-n"
    evidence: |-
      2026-12-17, the build of Story 74.7. `0.1.11/pyforge-herald/SKILL.md` holds 7 citations of the form `spec-pyforge-herald:CAP-n` and
      the three `references/*.md` files 10 more; `contract.md` holds 32 of the form `HERALD-CAP-n` and none of the old one,
      since steward Story 165.13 rewrote the estate's citations. A rebuild reads the source as it stands and keeps the skill's
      prose as written, and a tracked version folder is never edited, so the prose still names the capabilities in the old
      form. This Story moves text and adds none, so it left them; the next rebuild can carry the prefixed form in the brief's
      notes.
    location: ".agents/skills/pyforge-herald/0.1.11/pyforge-herald/SKILL.md:26"
    severity: low
  - summary: >-
      No test pins that the skill's `active` link, the `skill-brief.yaml` version, the export manifest's
      `active_version` and the `AGENTS.md` SKF row agree on one version.
    evidence: |-
      2026-12-17, the separate review of Story 74.7; the owner is the next herald skill Story. With `active` put back on
      0.1.10, only the two new tests of `test_skf_skill_and_persona.py` failed and the other 20 passed.
    location: src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py:126
    severity: low
  - summary: >-
      The test's body limits, `SKILL_CHECK_MAX_BODY_LINES` and `SKILL_CHECK_MAX_BODY_TOKENS`, are copies of
      skill-check's thresholds, so a later change of skill-check's own limits is not seen here.
    evidence: |-
      2026-12-17, the separate review of Story 74.7; the owner is the next herald skill Story. Nothing ties the two
      constants of `test_skf_skill_and_persona.py` to skill-check's configuration.
    location: src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py:213
    severity: low
  - summary: >-
      The compiled skill's `currency` row says "exit 2 is that the check could not run", but a currency script that is
      not found exits 1, as `references/full-verb-contracts.md` states.
    evidence: |-
      2026-12-17, the separate review of Story 74.7; the owner is the next rebuild. The reviewer ran `currency` with no
      script live: exit 1. The wording is 0.1.10's Common Workflows, carried; the reference is exact.
    location: .agents/skills/pyforge-herald/0.1.11/pyforge-herald/SKILL.md:116
    severity: low
---

# 74.7: Herald's compiled skill passes skill-check: its body fits 500 lines and the detail moves to references

## Intent

The operator's skill-check of 2026-12-17 scored the four skills the move rebuilt first (atlas 0.1.2, mason 0.1.3, steward 0.1.8,
warden 0.1.3) at 100/100 and herald 0.1.10 at 80/100: `body.max_lines` 858 over 500 (an error) and `body.max_tokens` about 7046
over 5000 (a warning). Herald's rebuild of the same day skipped skill-check, because the session hook refuses the Node package
runner. The skill is rebuilt through Skill Forge so that its body keeps the entry points, the grammar summary and the gotchas,
and the long sections are `references/*.md` files the body links, with no fact dropped.

## Boundaries & Constraints

- The rebuild is `skf-update-skill` (headless, Forge tier, from the module copy), then `skf-export-skill`: the provenance map's
  entries, the metadata and the `[AST]` anchors are the tools' own output, the `AGENTS.md` SKF row moves through the exporter.
  The tracked version folders 0.1.0 to 0.1.10 are not edited; the new one is 0.1.11, the `active` link and the brief move.
- No tool is run from the package runner's cache; skill-check stays the operator's step after the merge (ruling (cw)). The body is
  measured by script as skill-check counts it: lines of the body after the frontmatter, whitespace-split tokens.
- No `SPEC.md`, memlog, Dream, ledger, `tickets.toml`, generated page or settings file is edited.

## Acceptance Criteria

The Given / When / Then / And of entry 7 in this epic's `tickets.toml`.

## Binding

HERALD-CAP-62 (herald's skill and persona follow the store and the one skill; a fix-forward of Story 74.5). No capability text
moves: the capability's heading names herald's public contract, not the size of the compiled skill.

## Verification

- `pixi run -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py -q` (22 passed).
- Herald's two halves in `-e pyforge-herald`; core's `test_station_exclusions_only_shrink.py` and steward's
  `test_station_tests_trigger_map.py`; `ruff check`, `ruff format --check` and `mypy` on the changed test file;
  `scripts/v6_planning_path_check.py`; `scripts/bmad_estate_check.py`.

## Result

Built; in review. Commits on `v7-w3-herald-74-7` (start `509fc8b32e`): `1e3234eddb` (the rebuild, the tests, the guard's
baseline row) and this plan. Logs under `/home/rxm7706/.cache/pyforge-wave2-work/w3-herald-74-7/`.

**The rebuild.** `skf-update-skill pyforge-herald --headless` ran its stages with the shared helpers (`skf-source-tree`,
`skf-classify-changed-files`, `skf-extract-public-api`, `skf-structural-diff`, `skf-build-change-manifest`, `skf-hash-content`,
`skf-shard-body`, `skf-verify-provenance-completeness`, `skf-update-active-symlink`), run folder copy under
`update-run-folder-copy/`. The change detection found no export added, moved, changed or removed (73 unchanged, 73 re-extracted at
T1), so the work is the layout. The merge moved Quick Start's verb-by-verb prose, verbatim, into a Tier-2 section, `## Full Verb
Contracts`, and wrote a compact Quick Start in its place: the run-from-root commands, the Path B grammar, one table row per deck
verb (what it does, its gotcha, its citation), and the flag-off paragraph. `skf-shard-body.py --budget 400 --word-budget 4500
--skip-manual` then moved the three `## Full` sections to `references/full-verb-contracts.md` (233 lines),
`full-api-reference.md` (215) and `full-type-definitions.md` (124), each replaced by a `> See` link (`tier1_preserved` true,
`xref_ok` true, `under_budget` true, `under_word_budget` true). Both `[MANUAL]` blocks stay in place (`manual-verify` ok). The
snippet, the gotchas line and the `AGENTS.md` row keep their wording at v0.1.11; both gotchas are still stated in the body.

**Each Then, its test and its red.**
- The body is at most 500 lines and at most about 5000 tokens: `test_skill_body_fits_skill_check_limits` (lines after the
  frontmatter, `split("\n")`, and whitespace-split words) and `test_body_size_counts_lines_and_whitespace_split_tokens`
  (the counting itself on a planted body). Red on 0.1.10 with the `active` link put back on it: `body.max_lines: 858 > 500`
  (`red-0.1.10.log`); green on 0.1.11 with 315 lines and 2770 tokens (`green-0.1.11.log`). The planted counting test is red on a
  `splitlines` mutant (`mutants.log`).
- Every section moved is reachable by a link from the body: `test_every_reference_is_linked_from_the_body` (each
  `references/*.md` is linked from the body, each body link names a file, and a body that fits only by moving the detail has
  at least one reference): red on 0.1.10 (no references, `red-0.1.10.log`), green on 0.1.11; the planted
  `test_a_reference_the_body_does_not_link_is_found` is red on a mutant that finds nothing (`mutants.log`). The Quick Start links
  `full-verb-contracts.md` in its text, and the three `> See` links close the body.
- Herald's live half passes with the skill tests that pin its anchors: `test_ast_anchors_land_on_a_def_or_class` now reads
  SKILL.md and every `references/*.md`, and `test_ast_anchor_check_reads_the_references` plants an anchor off a def in a
  reference (red on a mutant that skips references, `mutants.log`). All 231 `[SRC]` and `[AST]` citations of the skill resolve in
  range; `skf-verify-provenance-completeness verify` passes (73 entries, none missing, orphaned or stale).
- The operator's skill-check on it reports validation PASS: an operator step after the merge (ruling (cw)); not run here.

**And.** No tool ran from the package runner's cache; the hook's refusal was not routed around. No fact dropped: every
non-empty line of the 0.1.10 body is in the 0.1.11 body or a reference, but the one that names the source commit (`0502d09f65`,
now `edef7ec09d`, the last commit touching the package). The provenance map's entries equal 0.1.10's; its `source_commit`,
`last_update` and `grounding` block differ. `metadata.json` differs in `version`, `generation_date` and `source_commit`.

**Outside the Surface.** `scripts/v6_planning_path_baseline.toml` gains the 0.1.11 `context-snippet.md` row in herald's group
(the guard reported it: the snippet names the skill's root through the harness link, as the 0.1.10 one does), with the 0.1.10
row's reason.

**Bar.** Failing ids, start (`509fc8b32e`) to end: herald package half 0 to 0 (1189 passed, 3 skipped, both); live half 0 to 0
(829 passed, 61 skipped, then 834 passed with the five new tests, 61 skipped); `tests/integration` 5 skipped, both. No new id.
Core's `test_station_exclusions_only_shrink.py` 18 passed; steward's `test_station_tests_trigger_map.py` 69 passed.
`ruff check`, `ruff format --check` and `mypy` clean on the test file; the v6 planning-path guard exits 0;
`bmad_estate_check.py` exits 0; `tests/scripts/test_v6_planning_path_check.py`, steward's
`test_steward_names_one_skill_root.py` and doctor's `test_no_reader_reaches_a_skill_through_a_harness_folder.py` pass (64).

**For the lead.** Spec-surface: the new version folder, the `active` link, the brief, the export manifest, the `AGENTS.md` SKF
block and the baseline row are governed files to reconcile. The `security` scan did not run (no `SNYK_TOKEN`), as in every
rebuild of the day. The forge data (gitignored) was seeded in this lane from the tracked 0.1.10 map.

### Reviews and `done`, 2026-12-17 (the lead session)

- One full review, by a separate session (operator ruling (bx)): PASS, no send-back, three low deferrals beside the
  builder's own. As the reviewer measured: the live `--help` of `pyforge herald` and its 11 deck verbs matches every
  Quick Start row and every command of the references; the body is 315 lines and 2770 tokens (0.1.10's 858 and 7046
  confirmed); of 763 non-empty 0.1.10 body lines one is missing, the line naming the source commit; the 231 `[SRC]` and
  `[AST]` citations resolve; the skill meta file 22 passed; 15 mutants, all killed; herald's live half 834 passed, 61
  skipped; the two cross-station ratchets 18 and 69 passed at the base and the head.
- The Story is the fix Story operator ruling (cw), 'After the merge, non-blocking (Recommended)', asks for when a
  skill-check fails: the operator's skill-check of herald 0.1.10 reported its body over the limits.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the prefixed-id form of the skill's citations waits for the next rebuild's brief (the
  builder's deferral); the `AGENTS.md` SKF block, which Story 44.11 also changed, keeps every row and takes the later
  `updated:` stamp.
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `6ffaa96894` (lane commits
  `1e3234eddb` and `2c4913b1ce`).
- Open: four low deferrals (above); the operator's skill-check of 0.1.11 after the merge (ruling (cw)).
