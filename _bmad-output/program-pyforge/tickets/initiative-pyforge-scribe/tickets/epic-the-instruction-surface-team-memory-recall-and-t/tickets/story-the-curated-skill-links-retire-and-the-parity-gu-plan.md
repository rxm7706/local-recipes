---
title: '44.7: the curated skill links retire, and the parity guard reads the one real skill tree'
type: chore
ticket: 7
created: '2026-12-12'
status: done
story: 44-7-the-curated-skills-name-skills-the-v7-install-holds
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/harness_projection.py", "src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py", "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py", "docs/how-to/configure-your-coding-agent.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-curated-skill-links-retire-and-the-parity-gu-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - docs/dreams/pyforge-scribe.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - docs/governance/bmad-module-set.toml
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-every-skill-is-a-real-folder-under-agents-skills-plan.md
warnings: []
deferred:
  - summary: >-
      Marshal's projection of skills into a loop home (spec-pyforge-marshal:CAP-6) takes `.claude/skills`, which
      since steward Story 164.9 holds only links, as its canonical skill tree; it is marshal's to re-point onto
      `.agents/skills`, and each loop home's `marshal adapters sync` is an operator act this Story did not run.
    evidence: |-
      2026-12-12. Story 44.7's And names both as out of this Story: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py`
      `run_adapters_sync` projects skills into a loop home's tree, and
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/skill_projection.py` line 70 reads
      `CANONICAL_SKILL_TREE_REL = ".claude/skills"` (read by the lead session on 2026-12-12, after the review).
      Closes when marshal's projection reads the one real tree and the operator has re-synced each loop home.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py:874
    severity: medium
  - summary: >-
      Steward's trigger map still declares `.agents/skills/**` and `.claude/skills/*/SKILL.md` as reads of
      `test_harness_projection.py`, which since this Story reads only the invariants card, the Cursor rule and
      the script.
    evidence: |-
      2026-12-12. `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` declares the
      five paths for the module; the test passes either way (67 passed on `472fdae4db`), so the declaration
      overstates the reads and hides nothing. It is steward's file, outside this Story's Surface. Closes when the
      row names only the card, the rule and the script.
    location: src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1898
    severity: low
---

<intent-contract>

## Intent

**Problem:** since steward Story 164.9 every skill is a real folder under `.agents/skills/`, and `.claude/skills/` and `.devin/skills/` hold only relative links to it (operator rulings 2026-12-07 (x), 'Several harnesses'; (aa), 'All seven'; (bd), 'One real tree for everything'). `scripts/harness_projection.py` still projects 18 curated skills as links into `.agents/skills/` and the eight depth-1 station links, so its check exits 2 on the tree (a real folder where its link belongs), and the parity module's skill guard still reads the curated tuple, a six-harness table and `.devin/skills` as a foreign tree. Scribe's live half is red on five tests.

**Approach:** the script loses its skill-link half and keeps rendering and checking the Cursor rule from the invariants card; `test_harness_projection.py` keeps only that rule's tests. The parity module's guard takes its skills from every git-listed `.agents/skills/*/SKILL.md` and its table from the seven harnesses the Skills CLI installs for, each with the one folder it scans, and names the clause, the skill and the harness for each break; a second guard holds each station skill's depth-1 `SKILL.md` link through `active`. This Story writes no link and no skill folder.

Ledger key: `44-7-the-curated-skills-name-skills-the-v7-install-holds` (the slug of the title it was minted with). Type / Effort / Deps: chore / M / steward:S-164.1 and steward:S-164.9 (both done). Flag: none (a chore).

### Readings this Story makes

1. **The harness table.** Its keys are the harness ids of `docs/governance/bmad-module-set.toml` (`harnesses`), and each maps to the one folder that file says it reads: `claude-code` `.claude/skills`, `devin` `.devin/skills`, and `cursor`, `antigravity`, `codex`, `github-copilot` and `gemini-cli` `.agents/skills`. A live test holds the table's keys equal to that list, so the table and the install cannot part. The old table's second folder for Cursor, Copilot and Devin (each also read `.claude/skills`, by their docs of 2026-11-29) is not kept: the Story's When gives each harness one folder, and through a link both reach one file anyway.
2. **The clauses, in the order the guard reads them for each skill and harness.** `no link`: a harness folder other than the real tree has no entry for the skill. `elsewhere`: its entry is a link that resolves elsewhere than the skill's real folder. `no SKILL.md`: the `SKILL.md` the harness reaches is not a file. `second SKILL.md`: that file lies outside the skill's real folder (a real copy in a harness folder, or a `SKILL.md` that links out of its folder). `names another directory`: that file's `name:` is not the skill's folder name. `foreign`: a tracked tree other than the three (`.github/skills`, `.cursor/skills`, `.codex/skills`) holds a skill. Each finding names the clause, the skill and the harness (the tree, for `foreign`).
3. **The station skills.** The guard of the depth-1 link names the eight stations as a tuple (the script's tuple leaves). Each station's `.agents/skills/pyforge-<s>/SKILL.md` must be a tracked link whose text is `active/pyforge-<s>/SKILL.md`, its `active` a link, and every harness must reach the file under `active/`. Skill Forge writes those links; no generator does.
4. **Which repository root marker.** The rewritten `test_harness_projection.py` finds the root by `.agents/rules` rather than `.claude/skills`, so it names no skills folder; the parity module's other tests that name `.claude/skills` (its root marker, the SKF end-state guard, the retired export result) are Story 44.11's.
5. **What is not changed here.** Scribe's governed surface: the two globs leave in the fold of steward Story 164.4, and the lead writes them (this Story edits no the initiative ticket). Steward's trigger-map test declares reads for `test_harness_projection.py` that now overstate them (`.agents/skills/**`, `.claude/skills/*/SKILL.md`); it is steward's file and passes either way, so it is reported, not changed. Marshal's projection into a loop home (spec-pyforge-marshal:MARSHL-CAP-6) is marshal's; each loop home's `marshal adapters sync` stays an operator act, recorded as a deferred row and not run.

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-12-06 and 2026-12-07; the clause tagged for this Story); FR-16; works with spec-pyforge-marshal:MARSHL-CAP-6; no AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red: on the untouched script, on a stub guard, or on a planted input.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never write a link or a skill folder; never run the Skills CLI, setup or `--write` on the live tree.
- Never edit a the initiative ticket, a memlog, `tickets.toml`, a ledger, a Dream or the spec-surface baseline.
- Never change steward's, marshal's or the workflow's files to hide a red; name the lane and the Story.

## Acceptance Criteria

**Given** the script projects 18 curated links and eight depth-1 links from one tuple, its check exits 2 on the one real tree, and the parity guard reads the curated tuple and a six-harness table
**When** the script loses its skill-link half and keeps the Cursor rule; `test_harness_projection.py` keeps only the rule's tests; the parity guard takes its skills from the real tree and its table from the seven harnesses
**Then** `python scripts/harness_projection.py` exits 0 on the tree, 1 when the Cursor rule drifts and 2 when the card is missing, and no line of it names a skills folder; `test_harness_projection.py` exits 0; the parity module exits 0, and its guard names the skill and the harness on each planted break (no link, a link that resolves elsewhere, a second `SKILL.md`, a `SKILL.md` that names another directory, a foreign tree), each with a mutation case asserting exactly that clause; each station skill reaches every harness through its depth-1 link through `active`
**And** no link or skill folder is written; one grep shows no other file imports the script's tuple; the spec-surface count under scribe's glob is recorded before and after; the Story stops and asks if a harness folder holds a real skill folder

**Commands (each verdict read from its exit code):**

- `.pixi/envs/pyforge-scribe/bin/python scripts/harness_projection.py` exits 0.
- `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` exits 0.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` and `pyforge-scribe-live-test` exit 0.

</intent-contract>

## Binding

- Capability: spec-pyforge-scribe SCRIBE-CAP-27 (the clause tagged `(unbuilt; Story 44.7)`); FR-16; works with spec-pyforge-marshal:MARSHL-CAP-6; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the entry of 2026-12-07 on the operator's answers; `docs/dreams/pyforge-steward.md`, rulings (x), (aa) and (bd) of 2026-12-07 and the entries of 2026-12-12 on Story 164.9.
- Epic: Epic 44, wave 2 of the execution branch; branch `v7-w2-scribe-a`, cut at `57b8643cb3`, built after Story 44.8 in one session (operator ruling of 2026-12-12, 'Group by station (Recommended)').
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.
- Spec surface, ledger key, `tickets.toml` Status line and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result (2026-12-12, build session; review is another session's)

Commits on `v7-w2-scribe-a`: `472fdae4db` (the change), and the commit that records this section. Logs are in the
build session's scratch folder `lane-scribe-a/`, named below.

- **No real folder in a harness folder (the stop-and-ask check).** `.claude/skills` holds 123 entries, all links;
  `.devin/skills` 119, all links; `.agents/skills` 123 entries, 122 real folders and the file
  `.export-manifest.json`, and no link; 119 git-listed
  `.agents/skills/*/SKILL.md`. Nothing to ask.
- **One grep before the tuple left** (`447-grep-readers.txt`): `git grep` for `harness_projection`,
  `CURATED_SKILLS`, `AGENTS_SKILLS`, `planned_links` and `agents_target` outside the script and its test finds the
  path in `.github/workflows/pyforge-station-tests.yml` (a trigger path), in marshal's
  `test_skill_projection_manifest_untracked.py` (a comment), in steward's trigger map (a declared read), and one
  import: the parity module's own `_curated_skills()`, which this Story removed. No other file imports the script.
- **Red first.** The rewritten `test_harness_projection.py` on the untouched script: exit 1, 5 failed, 3 passed
  (`447-red-projection-test.log`; the live check exited 2, the script named skills folders, and the fixtures
  without curated sources could not run). The parity guard on stub guards (`return []`): exit 1, 12 failed,
  127 passed (`447-mutant-stub-guards.log`). Six more mutants, each killed with exactly its case red:
  `.devin/skills` back in the foreign trees (2 failed: the devin case and the live test), the table cut to six
  harnesses (1 failed: the module-set test), the `elsewhere` clause removed (1 failed: the case then reads
  `second SKILL.md`, so the exact-clause assertion holds), the `second SKILL.md` clause removed (2 failed), the
  name clause removed (1 failed), the `active` check removed (1 failed). The file was restored byte for byte
  after the mutants (`cmp` clean).
- **Green.** `.pixi/envs/pyforge-scribe/bin/python scripts/harness_projection.py` exit 0 ("clean (the Cursor rule
  matches the invariants card)"); `grep -nE` for a skills folder in the script exit 1 (no line).
  `test_harness_projection.py` exit 0, 8 passed. The parity module exit 0, 139 passed.
- **Scribe's suite on the change** (`447-scribe-pkg.log`, `447-scribe-live.log`): `pyforge-scribe-test` exit 0,
  468 passed, 5 skipped (the five `test_graph_store_plane.py` cases that run in `pyforge-foundry-full`);
  `pyforge-scribe-live-test` exit 0, 350 passed, 1 skipped (`test_first_portal_slice.py:213`, Django not in the
  environment). On the start tree the live half was exit 1 with 5 failed; this Story turned all five green.
- **Lint.** `scripts/lint_types.py ruff` and `ruff-format` with the guild env on `PATH`: exit 0 each. The ruff
  format leg had found Story 44.8's new test unformatted; that fix is its own commit, `4b4428c828`.
- **Steward's trigger map** (`447-trigger-map.log`): `test_station_tests_trigger_map.py` in `pyforge-steward`,
  exit 0, 67 passed.
- **Spec surface, scribe's glob** (`447-start-spec-surface.log` before, `447-after-spec-surface.log` on
  `472fdae4db`): exit 2 both; scribe's drift-presumed lines 2048 before and 2048 after, 2047 of them under
  `.agents/skills/` both times, and `.claude/skills/pyforge-*/SKILL.md` matches no tracked file both times. The
  count moves only when the two globs leave scribe's surface (the lead's amendment): 2,056 files are tracked
  under `.agents/skills/` today.
- **Other lanes on `472fdae4db`.** `docs-currency-check` exit 2 and `governance-currency` exit 1, each with the
  same lines as on the start tree (`447-docs-currency.log`, `447-governance-currency.log`).
- **Outside the minted Surface.** `docs/how-to/configure-your-coding-agent.md`: its `verified:` moves from
  2026-12-03 to 2026-12-12, because it lists the parity module under `sources:`; the page says nothing about
  skills, so no sentence changed. `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py`
  (Story 44.8's, formatting only, `4b4428c828`).
- **Not done here, by the Story's text.** Scribe's two globs and the `Surface reconcile` line are the lead's. The
  baseline of steward Story 165.4's guard does not exist yet (`165-4-...: backlog`), so the parity table's row in it
  is that Story's. No link, skill folder, Skills CLI run or `--write` on the live tree.
- **Review and `done`, 2026-12-12 (the lead session).** One full review, on Sonnet and in a session separate from
  the build session (operator rulings (bx) and (ce)), on the lane's head `61de1452e4`: PASS, with no finding that
  sends the Story back. It ran `pyforge-scribe-test` (exit 0; 468 passed, 5 skipped) and `pyforge-scribe-live-test`
  (exit 0; 350 passed, 1 skipped; 5 failed on the start tree), `lint-types` and `skill-lock-check` (each exit 0),
  steward's trigger-map test (67 passed) and `scripts/harness_projection.py` (exit 0 clean, 1 on drift, 2 on a
  missing card); 13 and then 9 changes to the code under test, each caught by a case; it planted each clause and saw the skill and the harness named. Three corrections from the review are made
  here by the lead session, each read again on the merged tree: `.agents/skills` holds 123 entries, 122 real
  folders and one file; the first `deferred:` entry now says what marshal's projection does (it takes
  `.claude/skills` as its canonical tree); and `surface:` gains `docs/how-to/configure-your-coding-agent.md`,
  which the build commit changed. One finding of the review is not taken as a row: the guard's `foreign` line
  names the skill and the tree and no harness, and SCRIBE-CAP-27's success clause asks for the tree. Marshal's
  `test_skill_projection_manifest_untracked.py` fails two cases on the start tree and on this lane alike (a
  `.gitignore` line since steward Story 164.9); it is marshal's lane, red before this Story and not changed by
  it. The lead session merged the lane into the wave's branch (`0663e601ec`) and writes `done` here, in the wave's
  pull request, before it merges. Scribe's two skill-tree globs and SCRIBE-CAP-27's `(unbuilt; Story 44.7)` tags leave
  the Spec in one render that waits for steward Story 164.11, a decision of the lead session recorded on
  `docs/dreams/pyforge-steward.md` (the entry of 2026-12-12 on wave 2's order).

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-scribe-a` from the Story's text in `tickets.toml`, released by ruling (cb), 'Release all 75 (Recommended)'. Status `draft`, then `ready-for-dev` with the readings above, then `in-progress` as the tests were written red.
- 2026-12-12: `in-review` after `472fdae4db`, with the Result above and two deferred rows (marshal's loop-home projection; steward's trigger-map row).
- 2026-12-12: `done`, written by the lead session after the separate review passed (the Result's last bullet); one count, one `deferred:` summary and the `surface:` line corrected from the review.

## Criteria (Story 44.7)

As a harness that finds its skills in the folder the Skills CLI lays for it,
I want every skill of the one real tree to reach me as one `SKILL.md`, with no second projection beside the CLI's links,
So that a dispatch prompt never names a skill my harness cannot find, and no generator fights the layout the move installs.

**Type:** chore • **Effort:** M • **Deps:** steward:S-164.1, steward:S-164.9 (every skill is a real folder under `.agents/skills/`, and each harness folder holds only links) • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-12-06 and 2026-12-07; the clause tagged for this Story); FR-16; works with spec-pyforge-marshal:MARSHL-CAP-6; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `scripts/harness_projection.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, and scribe's governed surface where the fold of steward Story 164.4 leaves it (two globs leave)
**Given** `scripts/harness_projection.py` writes two sets of links from one tuple, `CURATED_SKILLS` (18 names, rulings D11 and D33): `.agents/skills/<name>` for each curated skill, and the depth-1 `SKILL.md` link of each of the eight station skills (ruling D39); it also renders the Cursor rule from the invariants card. `test_harness_projection.py` holds both sets of links, and the parity module's skill-discovery guard (`SKILL_DIRS`, `FOREIGN_SKILL_DIRS`, `skill_discovery_breaks`) holds each curated name reaching six harnesses and lists `.devin/skills` as a foreign tree. By the operator's rulings of 2026-12-07 (x), "Several harnesses", (aa), "All seven", and (bd), "One real tree for everything", every skill, the estate's own among them, is a real folder under `.agents/skills/` after the move, and `.claude/skills/` and `.devin/skills/` hold only relative links, one for each skill (steward Story 164.9). So no curated set of links is projected, and the Spec memlog's question OQ-CAP-27-2 is closed as having no object (decision of 2026-12-07). Read in the rehearsal's reports of that day: on the installed tree the generator's check exits 2, a real folder sitting where a link belongs; the eight station folders travel with their `active` link and their depth-1 `SKILL.md` link untouched; scribe's surface glob `.agents/skills/**` takes 2,923 files once the skills are real there; and git matches no path below a link. The text under (bd) says the estate's projection scripts retire; the operator has not confirmed that text, and this plan reads it as the skill-link half of this script
**When** `scripts/harness_projection.py` loses its skill-link half (`STATION_SKILLS`, `CURATED_SKILLS`, `AGENTS_SKILLS`, `CLAUDE_SKILLS`, `agents_target`, `planned_links`, and the checks and writes of links) and keeps rendering and checking the Cursor rule; `test_harness_projection.py` keeps only the tests of that rule; the parity module's guard takes its skills from the real tree (every git-listed `.agents/skills/*/SKILL.md`) and its table from the seven harnesses the Skills CLI installs for, each with the folder it scans (`.claude/skills` for Claude Code, `.devin/skills` for Devin, `.agents/skills` for Cursor, Antigravity, Codex, Copilot and Gemini CLI), so `.devin/skills` leaves `FOREIGN_SKILL_DIRS`; and scribe's governed surface drops the globs `.agents/skills/**` and `.claude/skills/pyforge-*/SKILL.md`, with a `Surface reconcile` line on the initiative's memlog (ruling (ak), "Line on the initiative memlog (Recommended)")
**Then** `python scripts/harness_projection.py` exits 0 on the execution branch's tree, 1 when the Cursor rule drifts from the card and 2 when the card is missing, and no line of the script names a skills folder; `test_harness_projection.py` exits 0; the parity module exits 0, and exits 1, naming the skill and the harness, on a fixture where a skill under `.agents/skills/` has no link in a harness folder that needs one, where its link resolves elsewhere than its real folder, where a harness reaches it through a second `SKILL.md`, where its `SKILL.md` names another directory, and where a tracked tree other than the three holds a skill, each with a mutation case that asserts exactly that clause is named; and each of the eight station skills reaches every harness through its depth-1 `SKILL.md` link, which follows `active` and which no generator rewrites
**And** this Story writes no link and no skill folder: the links are the Skills CLI's and steward Story 164.9's, and the layout's own check is that Story's and is not repeated here; the parity module's table is the one place scribe names `.claude/skills` and `.devin/skills` once Story 44.11 has landed, and its row in the baseline of steward Story 165.4's guard carries that reason; the script's other readers (steward's `test_station_tests_trigger_map.py`, marshal's `test_skill_projection_manifest_untracked.py` and the workflow `pyforge-station-tests.yml`) name its path, which does not move, and one grep before the tuple leaves shows that none imports it; marshal's projection into a loop home (spec-pyforge-marshal:MARSHL-CAP-6) is marshal's to re-point, and each loop home's `marshal adapters sync` stays an operator act, recorded as a deferred-work row and not run; from steward Story 164.9 until this Story lands the spec-surface check counts every skill file under scribe's glob, so the Story's evidence records that count before and after; and the Story stops and asks if a harness folder holds a real skill folder when it is built
**Status:** done (released by the operator on 2026-12-11; built and reviewed in separate sessions on 2026-12-12, and written `done` by the lead session in wave 2's pull request)
