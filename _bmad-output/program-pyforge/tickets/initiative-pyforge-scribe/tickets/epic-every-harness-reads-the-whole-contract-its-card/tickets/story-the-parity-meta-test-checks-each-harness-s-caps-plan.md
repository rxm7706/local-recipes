---
title: '43.4: the parity meta-test checks each harness''s caps and skills and hooks'
type: feature
ticket: 4
created: '2026-11-30'
status: done
story: 43-4-the-parity-meta-test-checks-each-harness-s-caps-and-skills-and-hooks
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a meta-test that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py'
  - '.github/workflows/pyforge-station-tests.yml'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-4-the-parity-meta-test-checks-each-harness-s-caps-and-skills-and-hooks.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The parity module (`src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, 683 lines on 2026-11-30) checks pointers, duplicate H2s, memory paths, the SKF end state, the retired files and the first 16 KiB. It does not check four things the effort's rulings need (gap analysis section 4, "The parity meta-test checks only part of this"; Phase 3 item 21):

1. Each harness's byte window: Codex reads 32 KiB for the whole root-to-cwd chain (`harness-parity-research/01-harness-capability-matrix.md:433-436`), Antigravity 24,000 bytes per file (`01:282-286`), Devin 16 KiB per file (`01:366`), and the estate's own cap is 16 KiB (D6).
2. Skill discovery: which directory each harness scans (`01:548-560`).
3. Hook registration for each harness whose hook is live-verified (D8, D9).
4. Files that shadow `AGENTS.md`: Codex prefers `AGENTS.override.md` in a directory (`01:433-434`); Devin CLI reads `AGENTS.local.md`, `AGENT.md` and `.windsurf/rules` (`01:370-372`); Antigravity reads `.agents/AGENTS.md` and `.agents/GEMINI.md` (`01:282`).

**Approach:** Red first. Each clause is a pure function over a file map with its own fixture trees, plus one live assertion. Each clause has a mutation case that breaks it and asserts exactly that clause is named (the shape of `first_read_gaps`, `:664-683`). This Story lands after Story 43.1 cut the root and Story 43.3 wrote the links, so the live tree is already clean: a red shown on the live tree proves nothing. The red comes from the fixtures instead (review C17). Write each clause's fixture and mutation tests first, run them against a stub that returns `[]`, and show them exit 1 naming the row or harness the fixture breaks (AC1, AC2). Then write the function. The four clauses:

1. **`harness_window_breaks()`.** The rows are D6 (root `AGENTS.md` at most 16,384 bytes and under 200 lines), Devin, Antigravity and Codex.
   - Story 43.1's `test_agents_md_root_fits_the_d6_cap` is kept, not deleted, with its failure message (`AGENTS.md is <n> bytes and <m> lines; ruling D6 caps the root at 16384 bytes and 199 lines`), which 43.1's AC1 greps (third look, Medium). The D6 row checks the same limits on the fixture trees, and `test_agents_md_fits_every_harness_window` checks them live beside it; the row names `d6`.
   - Devin: every tracked `AGENTS.md` at most 16,384 bytes.
   - Antigravity: root `AGENTS.md`, `GEMINI.md` and each `.agents/rules/*.md` at most 24,000 bytes.
   - Codex: for each tracked `AGENTS.md`, the `AGENTS.md` files from the root down to its directory sum to at most 32,768 bytes.
   - Files under `archive/` and `tests/fixtures/` are out of scope.
   - Before 43.1: root 61,856 bytes, `src/shared/packages/pyforge-atlas/AGENTS.md` 9,250 bytes, so the atlas chain was 71,106. After 43.1 the root is at most 16,384 bytes, so the atlas chain is at most 25,634, under Codex's 32,768.
   - The blocked steward Stories 158.3, 158.4 and 158.5 land later, each in its own PR (ruling D37), and edit the cut file; this row holds their edits to the same windows (review B1). They may spend Story 43.1's 256-byte reserve up to 16,384 bytes, the D6 row's limit; 43.1's 16,128-byte line binds only its own cut (fourth look, F5).
2. **`skill_discovery_breaks()`.** Every name in `scripts/harness_projection.py`'s curated tuple (Story 43.3) reaches each of the six first-class harnesses through a directory that harness scans (`01:548-560`).
   - Claude: `.claude/skills` only, at depth 1. The eight station skills reach it through Story 43.3's `.claude/skills/pyforge-<station>/SKILL.md` links (ruling D39); the other curated skills already sit there.
   - Antigravity and Codex: `.agents/skills` only.
   - Cursor, Copilot and Devin: both.
   - Each hit is a `SKILL.md` at depth 1 whose frontmatter `name` equals the directory name.
   - One source file, reached by every harness (D39): every hit for a curated name, in every directory any harness scans, resolves (`os.path.realpath`) to the same `SKILL.md`. Cursor, Copilot and Devin see two paths for each curated name, both links to that one file; a hit that resolves to a second file reds, naming the harness and the name.
   - No `.github/skills`, `.cursor/skills`, `.codex/skills` or `.devin/skills` is tracked, so no third tree carries a curated name.
3. **`hook_registration_breaks()`.** For each packaged marshal profile (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/*.toml`) with `hook_live_verified` set (`claude.toml:45`, `cursor.toml:46` today), the harness's own file must register `.claude/hooks/pre-shell.py` on its pre-tool deny event. One table in the test names each harness's file and event:
   - claude: `.claude/settings.json` `PreToolUse`;
   - cursor: `.cursor/hooks.json` `preToolUse` and `beforeShellExecution` (`01:81-99`);
   - antigravity: `.agents/hooks.json` `PreToolUse` (`01:310-315`);
   - codex: `.codex/hooks.json` `PreToolUse` (`01:449-460`);
   - copilot: `.github/hooks/*.json` `preToolUse` (`01:208-221`);
   - devin: `.devin/hooks.v1.json` `PreToolUse` (`01:388-394`);
   - gemini: `.gemini/settings.json` `BeforeTool` (`01:316-321`).

   A verified profile with no table row reds, so a new harness must add its row. An unverified profile asserts nothing: Stories 158.3, 158.4 and 158.5 are blocked (D31) and land later, each in its own PR (D37), and their records land with them.
4. **`shadow_file_breaks()`.** No tracked `AGENTS.override.md` (any directory), `AGENT.md`, `AGENTS.local.md`, `.agents/AGENTS.md`, `.agents/GEMINI.md` or `.windsurf/`, outside `archive/` and test fixtures. This beside the existing `RETIRED_PATHS` (`:630`).
5. **CI's trigger list (review B11).** Add each path the new clauses read (`.cursor/hooks.json`, `.claude/hooks/pre-shell.py`, `.agents/`, `GEMINI.md`, every tracked `AGENTS.md`, and the hook files of the table as they come to exist) to `scribe_live_paths` and the `on.pull_request.paths` and `on.push.paths` lists in `.github/workflows/pyforge-station-tests.yml`. Steward's `test_station_tests_trigger_map.py` derives the list and must exit 0 (AC8). This is steward's surface: a co-governor memlog line on `spec-pyforge-steward`.

Ledger key: `43-4-the-parity-meta-test-checks-each-harness-s-caps-and-skills-and-hooks`. Type / Effort / Deps: feature / M / 43.1, 43.3, 158.2 (`.agents/hooks.json`) and marshal 136.2 (the Antigravity profile's record). Flag: `flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-27, amended 2026-11-30 and again under ruling D42 the same day (the success names each new clause and its mutation case, and one source file per curated skill); no AD moves. Under ruling D46, SCRIBE-CAP-27 stays `shipped` for its built part, and each clause this Story builds is tagged `(unbuilt; Story 43.4)` until it lands.

## Boundaries & Constraints

**Always:**
- Every vendor number in the test cites, in a comment, the vendor document's URL as the research matrix records it and the date it was read. Never cite the research file itself: it is a gitignored Tier-3 file no other checkout has (review D item).
- Read the curated tuple from the generator, and the verified harnesses from marshal's profiles; restate neither.
- A pure function per clause, with fixture trees for each break and its clean twin.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never skip a clause for a harness that is not installed; an unverified profile asserts nothing by design, and that is not a skip.
- Never write a profile's `hook_live_verified` field; only a live denial writes it (D9).
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the parity module checks neither the harness windows, nor skill discovery, nor hook registration, nor the files that shadow `AGENTS.md`
**When** it gains `harness_window_breaks`, `skill_discovery_breaks`, `hook_registration_breaks` and `shadow_file_breaks`, each with fixture trees, a live assertion and a mutation case per clause, the fixture cases shown red against a stub first
**Then** it exits 1, naming the clause, for an `AGENTS.md` past a harness's window, a curated skill a first-class harness cannot reach or reaches through a second file, a live-verified harness whose file does not register the session hook, or a tracked shadow file
**And** it exits 0 on the live tree once 43.1, 43.3 and 158.2 have landed, and scribe's suites and steward's trigger-map test pass

The guard tests are named: `test_harness_window_guard_names_each_broken_row`, `test_skill_discovery_guard_names_each_broken_harness`, `test_hook_registration_guard_names_each_broken_harness` and `test_shadow_file_guard_names_each_shadow` (fixtures and mutations); `test_agents_md_fits_every_harness_window`, `test_every_curated_skill_reaches_every_harness_from_one_file`, `test_every_live_verified_harness_registers_the_hook` and `test_no_tracked_file_shadows_agents_md` (live). Each guard returns the names it finds broken, and each fixture case asserts `== [<name>]`, so a stub's red reads `assert [] == ['<name>']`.

- **AC1 — The windows hold.** Red first, from a fixture (review C17: the live root already fits after 43.1): with `harness_window_breaks` a stub that returns `[]`, the named guard test exits 1 and the Codex fixture's case is named. Expected: exit 0 from the whole line.

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp" && pixi run --frozen -e pyforge-scribe python -m pytest "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py::test_harness_window_guard_names_each_broken_row" -q -p no:cacheprovider > "$HOME/.cache/pyforge-preflight-tmp/43-4-ac1-red.txt" 2>&1; test $? -eq 1 && grep -qF "assert [] == ['codex']" "$HOME/.cache/pyforge-preflight-tmp/43-4-ac1-red.txt"
  ```

  Expected after: exit 0. The line also runs Story 43.1's kept `test_agents_md_root_fits_the_d6_cap` by name and greps its message in the module, so deleting or rewording it reds this AC (fourth look, Low: no AC named the kept test).

  ```bash
  M=src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py; pixi run --frozen -e pyforge-scribe python -m pytest "$M::test_harness_window_guard_names_each_broken_row" "$M::test_agents_md_fits_every_harness_window" "$M::test_agents_md_root_fits_the_d6_cap" -q -p no:cacheprovider && grep -qF 'ruling D6 caps the root at 16384 bytes and 199 lines' "$M"
  ```

- **AC2 — Every curated skill reaches every harness from one file.** Red first, from a fixture: with `skill_discovery_breaks` a stub that returns `[]`, the named guard test exits 1 and the case with no depth-1 `.claude/skills` link names `claude`. Expected: exit 0 from the whole line.

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp" && pixi run --frozen -e pyforge-scribe python -m pytest "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py::test_skill_discovery_guard_names_each_broken_harness" -q -p no:cacheprovider > "$HOME/.cache/pyforge-preflight-tmp/43-4-ac2-red.txt" 2>&1; test $? -eq 1 && grep -qF "assert [] == ['claude']" "$HOME/.cache/pyforge-preflight-tmp/43-4-ac2-red.txt"
  ```

  Expected after: exit 0.

  ```bash
  M=src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py; pixi run --frozen -e pyforge-scribe python -m pytest "$M::test_skill_discovery_guard_names_each_broken_harness" "$M::test_every_curated_skill_reaches_every_harness_from_one_file" -q -p no:cacheprovider
  ```

- **AC3 — Every live-verified harness registers the hook.** Expected: exit 0.

  ```bash
  M=src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py; pixi run --frozen -e pyforge-scribe python -m pytest "$M::test_hook_registration_guard_names_each_broken_harness" "$M::test_every_live_verified_harness_registers_the_hook" -q -p no:cacheprovider
  ```

- **AC4 — No file shadows `AGENTS.md`.** Expected: exit 0.

  ```bash
  M=src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py; pixi run --frozen -e pyforge-scribe python -m pytest "$M::test_shadow_file_guard_names_each_shadow" "$M::test_no_tracked_file_shadows_agents_md" -q -p no:cacheprovider
  ```

- **AC5 — The whole module passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC6 — Scribe's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe pyforge-scribe-test
  ```

- **AC7 — Scribe's live-tree suite passes, PostgreSQL up first.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe-pg scribe-pg-up && pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test
  ```

- **AC8 — CI runs scribe's live tests when a file the clauses read changes (review B11).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q -p no:cacheprovider
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-11-30, and again under ruling D42 the same day); no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry (its Phase 3 clause on the parity meta-test) and the 2026-11-30 entry.
- Rulings: D6, D8, D9, D21, D31, D37 (the blocked Stories land later, onto the cut file), D39 (the depth-1 station links; one source file, reached by every harness) and D46 (SCRIBE-CAP-27 stays `shipped`, each 2026-11-30 clause tagged `(unbuilt; Story 43.n)`), recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 21).
- Epic: Epic 43, minted with this story.
- Ledger key: `43-4-the-parity-meta-test-checks-each-harness-s-caps-and-skills-and-hooks`.
- Landing: one branch and one PR for the ready Phase 3 Stories (ruling D30 as amended by D37); the last `AGENTS.md`-reading Story of the hand order, after 43.1.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5); `spec-pyforge-unifying-strategy` co-governs the parity module, and `spec-pyforge-steward` the workflow and its trigger-map test.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entries of 2026-11-29 and 2026-11-30 and the operator's rulings they name. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: the Fable review of the Phase 3 chain (`5018d3cb6f`), fixes applied with the operator's rulings D37, D39 and D42 of that day. A3 and D39: `skill_discovery_breaks` checks Claude Code at depth 1 of `.claude/skills` (the eight station links of Story 43.3), and "one source in each harness" becomes "one source file, reached by every harness": every hit for a curated name resolves to one `SKILL.md`. B1 and D37: the window row holds the blocked Stories' later edits to the cut file. B11: step 5 and AC8 put the files the clauses read in CI's scribe trigger list. C17: AC1 and AC2 take their red from fixtures run against a stub, named by test id with the failure text grepped; `-k` filters gave way to named tests. D items: test comments cite the vendor URL and read date, not the gitignored research file; ACs run `--frozen`; the live suite starts PostgreSQL first.
- 2026-11-30: the re-review of the fix commit (`ee376d331d`), under the operator's rulings D46 and D47 of that day. No 43.4 finding was open. D46: SCRIBE-CAP-27 stays `shipped`, and the clauses this Story builds (the window, skill-discovery, hook-registration and shadow-file clauses) read `(unbuilt; Story 43.4)` until it lands. Story 43.1's step 2b (re-review M3) names where the blocked steward Stories edit § Session guardrails after the cut. This Story's window row holds those later edits to the cap.
- 2026-11-30: the third look at `61b3b08a40`, under the operator's ruling D53 of that day. Medium: step 1 said 43.1's cap test was folded into the D6 row, but did not say whether `test_agents_md_root_fits_the_d6_cap` is deleted, and the row's failure text differed from what 43.1 AC1 greps. The test is kept, with its message; the D6 row adds the fixture and live checks beside it. Story 43.1 now stops and asks above 16,128 bytes, keeping 256 bytes for the blocked steward Stories' status lines; this row still holds the cap at 16,384. Rulings D49 to D52 change nothing in this Story, and no CAP text moves.
- 2026-11-30: the fourth look at `af667ccc03`, under the operator's ruling D59 of that day. Low: no AC named 43.1's kept `test_agents_md_root_fits_the_d6_cap`. AC1's after-line now runs it by name and greps its message in the module. F5: step 1 says the blocked steward Stories may spend 43.1's 256-byte reserve up to this row's 16,384 bytes. Rulings D57 and D58 change nothing in this Story, and no CAP text or AD moves.
- 2026-12-02: built on the scribe lane after 43.1's cut (`7812aa2ad9`). AC1 and AC2 red first: with each guard a stub that returns `[]`, the guard tests exit 1 with `assert [] == ['codex']` and `assert [] == ['claude']`; the hook-registration and shadow-file guard tests failed the same way. Then the four guards: AC1 to AC5 and AC8 exit 0, the module 126 passed, scribe's package suite passes. AC1 also needed 43.1's D6 message as a literal in the module, so `test_agents_md_root_fits_the_d6_cap` states "ruling D6 caps the root at 16384 bytes and 199 lines" verbatim. The live-verified harnesses read from marshal's profiles today are claude, cursor and antigravity. AC7: scribe's live suite passes except `test_spec_not_behind_memlog`, on marshal and steward memlog entries held for the end-of-PR render (the base's).

## Criteria from v6 epics.md (Story 43.4)

As a reviewer of an instruction-file change,
I want the parity meta-test to red a change that breaks any first-class harness,
So that parity is a gate, not a promise.

**Type:** feature • **Effort:** M • **Deps:** 43.1, 43.3, steward 158.2, marshal 136.2 • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (amended 2026-11-30, and again under D42); FR-16 (amended with SCRIBE-CAP-27); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a meta-test that judges)
**Surface:** `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, `.github/workflows/pyforge-station-tests.yml`, `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`
**Spec:** `planning-artifacts/specs/spec-43-4-the-parity-meta-test-checks-each-harness-s-caps-and-skills-and-hooks.md`
**Given** the parity module checks neither the harness windows, nor skill discovery, nor hook registration, nor the files that shadow `AGENTS.md`
**When** it gains `harness_window_breaks`, `skill_discovery_breaks`, `hook_registration_breaks` and `shadow_file_breaks`, each with fixture trees, a live assertion and a mutation case per clause, the fixture cases shown red against a stub first
**Then** it exits 1, naming the clause, for an `AGENTS.md` past a harness's window, a curated skill a first-class harness cannot reach or reaches through a second file, a live-verified harness whose file does not register the session hook, or a tracked shadow file
**And** it exits 0 on the live tree once 43.1, 43.3 and 158.2 have landed, and scribe's suites and steward's trigger-map test pass
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-16` (FR-16). Restored on the evidence of `archive-v6/epics.md` line 1885, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-27 (amended 2026-11-30, and again under D42); FR-16 (amended with CAP-27); no AD moves.
