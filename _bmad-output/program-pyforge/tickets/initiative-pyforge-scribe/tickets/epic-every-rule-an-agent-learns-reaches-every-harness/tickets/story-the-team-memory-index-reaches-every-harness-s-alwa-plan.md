---
title: "46.4: the team-memory index reaches every harness's always-on surface"
type: feature
ticket: 4
created: '2026-12-19'
status: done
story: 46-4-the-team-memory-index-reaches-every-harness-s-always
spec: spec-pyforge-scribe
difficulty: 'medium'
flag-exempt: detector-or-gate   # a generator and the meta-test that judges its output; a gated gate is a silent green (roster list)
surface: ["scripts/harness_projection.py", "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md", ".github/instructions/**", ".cursor/rules/**", ".gitignore", "src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py", "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py", "docs/how-to/configure-your-coding-agent.md", "docs/how-to/antigravity-developer-startup.md", "docs/reference/agents-md-on-trigger.md", ".claude/memory/README.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md
  - scripts/harness_projection.py
  - CLAUDE.md
  - GEMINI.md
  - .gemini/settings.json
  - .github/copilot-instructions.md
  - .cursor/rules/invariants-card.mdc
  - .claude/memory/MEMORY.md
  - src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
warnings: []
---

<intent-contract>

## Intent

**Problem:** Only Claude Code loads the team-memory index, through the bare `@.claude/memory/MEMORY.md` import in `CLAUDE.md`. Cursor, Antigravity, Copilot, Devin, Gemini CLI and Codex are told in AGENTS.md to read it, and must spend a tool call to do so. `scripts/harness_projection.py` renders one file today, the Cursor copy of the invariants card. AGENTS.md is at 15,702 of its 16,384 bytes and the card at 1,541 of 2,048, so the index cannot ride in either.

**Approach:** Operator ruling 2026-12-19 (ek), principle P1. `scripts/harness_projection.py` gains a table of harness rows for the index, each naming its surface and the vendor behaviour it rests on, with the level the repository can claim (documented or live-verified): Claude Code, the existing `CLAUDE.md` import; Gemini CLI and Antigravity, a bare `@` import of the index in `GEMINI.md`; Cursor, a rendered rule `.cursor/rules/team-memory-index.mdc` with `alwaysApply: true`, the index's links rewritten to repository-root paths (Devin's command-line agent reads `.cursor/rules/*.mdc`); Copilot, the always-on instruction file the current Copilot documentation names for the cloud agent, the CLI and VS Code chat, either a generated block of `.github/copilot-instructions.md` or a `.github/instructions/*.instructions.md` file applied to every path, the choice and the documentation's address recorded; Codex, no surface, with its reason (it reads AGENTS.md alone, which has no room). The check mode reds a copy that is missing, differs from a fresh render or is untracked (the `.cursor/` and `.agents/` folders are ignored, so each copy is force-added); `--write` renders. The parity meta-test gains a case per harness row.

Ledger key: `46-4-the-team-memory-index-reaches-every-harness-s-always`. Type / Effort / Deps: feature / medium / none. Lane group: deliver.

### Living CAP citations

- SCRIBE-CAP-42 (this Story builds it).
- SCRIBE-CAP-27 (the instruction surface each harness reads) and SCRIBE-CAP-36 (the index it renders).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree, and run `scribe capture` from it, never from the primary checkout; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Render every copy with the generator; never hand-edit a rendered copy.
- Keep each `@` import line bare: a backticked import is an inert code span.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`; never hand-edit `MEMORY.md` except to add a new hub's line.
- Never add the index's text to AGENTS.md or to the invariants card.

## Acceptance Criteria

1. `pixi run --frozen -e pyforge-guild python scripts/harness_projection.py` exits 0 on the tree, and exits 1 on a copy that is missing, differs from a fresh render or is untracked; each case a test in `test_harness_projection.py`, shown failing first.
2. Each harness row of the generator's table names a surface or a reason, and `test_instruction_surface_parity.py` fails on a row with neither.
3. Each rendered copy's links resolve from the repository root.
4. `GEMINI.md` holds a bare `@` import of the index, and the Copilot surface holds the rendered index; both files stay within their parity line caps.
5. `wc -c < AGENTS.md` prints at most 16384 and `wc -c < .agents/rules/invariants-card.md` at most 2048; `test_instruction_surface_parity.py` passes.
6. Scribe's two suites exit 0.
7. SCRIBE-CAP-42's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the fold script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for SCRIBE-CAP-42.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-guild python scripts/harness_projection.py` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` -- expected: exit 0

**Manual checks:**
- `governance-currency`, `docs-currency-check` and `spec-surface-check` exit 0.

## Result

**Start, read 2026-12-19 on branch `sr-46-4-index`:** `scripts/harness_projection.py` rendered one file, the Cursor copy of
the invariants card; only `CLAUDE.md` (a bare `@.claude/memory/MEMORY.md` line) carried the team-memory index into a
harness's context. `AGENTS.md` stood at 15,702 bytes of 16,384 and the card at 1,541 of 2,048, and both are unchanged.

**The change.**

- `scripts/harness_projection.py` gains `INDEX_ROWS` (line 110), one `IndexRow` for each of the seven harnesses the Skills
  CLI installs for (the parity module's `SKILL_DIRS` keys). A row names its kind, its surface, the vendor behaviour it rests
  on, the documentation address and the level the repository can claim, or, for Codex, a reason. The renderers
  (`render_index`, line 227; `render_cursor_index_rule`; `render_index_block`; `render_copy`, line 271), the import judge
  (`import_present`, line 260) and the check (`_index_findings`, line 377; `check`, line 430; `write`, line 454) work from the
  table. The team-memory folder is named by one assignment, `TEAM_MEMORY_DIR` (line 65), so Story 46.5's move is that line, a
  `--write`, and a re-pointed import line in each of `CLAUDE.md` and `GEMINI.md`.
- The rows. Claude Code: the existing `CLAUDE.md` import, the one row live-verified (every Claude Code session lists the index
  among its project instructions). Gemini CLI: a bare `@./.claude/memory/MEMORY.md` line in `GEMINI.md` (the Memory Import
  Processor; its source accepts a path that starts with `.`, `/` or a letter). Antigravity: an
  `@[Team memory index](.claude/memory/MEMORY.md)` line in the same file, because its rules documentation says only the
  `@[label](path)` form inlines a file and a bare `@path` is rewritten to a path reference (Gemini CLI skips this form, so the
  two lines do not double). Cursor and Devin: the one rendered rule `.cursor/rules/team-memory-index.mdc` with
  `alwaysApply: true`; Devin's command-line agent documents that it reads `.cursor/rules/*.mdc` and treats that setting as
  always active. Copilot: a generated block of `.github/copilot-instructions.md` (below). Codex: no surface, its reason
  recorded (it reads one file for each directory, has no import, and `AGENTS.md` has no room).
- **The Copilot choice.** GitHub's custom-instructions support table lists `.github/copilot-instructions.md` for the cloud
  agent, the CLI and VS Code chat, and its text says repository-wide instructions apply to all requests made in the
  repository, where a `.github/instructions/*.instructions.md` file applies only to requests about files its `applyTo` glob
  matches. So the always-on surface is the repository-wide file, and the index is a block between two HTML-comment markers
  that `--write` replaces in place, the hand-written addendum ahead of it untouched.
- Each rendered copy is the index with every folder-relative link target rewritten to a repository-root path (the intro's
  code-span mentions of `hubs/<name>.md` and `README.md` stay as the index words them; its first line names the folder). The
  imported copies inline the index as written, so their links stay relative to the folder.
- `GEMINI.md` gains the two import lines (22 lines of its 60); `.github/copilot-instructions.md` holds 20 hand-written lines
  and a 38-line block, set apart by one blank line. `pointer_breaks` counts a file's lines whole, except in the one file a `rendered-block` row names (the Copilot
  instructions), where the block is exempt up to the length of the render of the index (bounded by SCRIBE-CAP-36's 60 lines)
  and a hand-written line past 60 still reds (review round 1, M1).
- Docs re-read and corrected: `docs/how-to/configure-your-coding-agent.md` (a table of the seven rows and how to refresh the
  copies), `docs/how-to/antigravity-developer-startup.md` (step 3 now has `agy` ask which hubs the index lists, and
  names `/memory show` as Gemini CLI's; its `verified:` moved after the read), `docs/reference/agents-md-on-trigger.md` § *Team memory* and `.claude/memory/README.md`
  (a new hub line is followed by `--write` and a force-add).

**Red first.** Tests were committed before the change ("Add the failing tests for the team-memory index delivery ...").
Against the unchanged `scripts/harness_projection.py`:

`pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_harness_projection.py
src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q -p no:cacheprovider` -- **exit 1, 79
failed, 205 passed**: 27 in `test_harness_projection.py` and 52 in `test_instruction_surface_parity.py`.
Every failure was an absent name of the script (`TEAM_MEMORY_INDEX`, `TEAM_MEMORY_DIR`, `INDEX_ROWS` rows,
`strip_generated_blocks`), the 205 that passed being tests this Story did not touch. In the generator module they are the new
cases (the render, ten drift cases, the untracked case for each of five files, the missing index, a link where a copy belongs,
two generated blocks, the in-place replace, the one-constant re-point) and the card's own tests, whose fixture now carries the
index. In the parity module they are the row guard (seven live rows and nine planted breaks), the seven copy cases and eleven
planted copy breaks, the link cases, Codex's reason, the shared Cursor copy, the budget case, and the pointer guard's cases,
which now strip a generated block through the script.

**Green, after the change** (every verdict read from its exit code):

- `pixi run --frozen -e pyforge-guild python scripts/harness_projection.py` -- exit 0 (`clean`).
- The two modules above, the command of the Verification section -- exit 0, 285 passed.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` -- exit 0, 601 passed, 5 skipped.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` -- exit 0, 548 passed, 1 skipped.
- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py`
  (with the suite's `PYTHONPATH`) -- exit 0, 34 passed.
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`
  (the workflow's scribe live paths already cover each file the generator reads) -- exit 0, 69 passed.
- In `-e pyforge-guild`: `lint-types` 0, `governance-currency` 0, `bmad-cursor-mdc-check` 0, `capability-ledger-check` 0 (986
  extracts, 986 rows), `docs-currency-check` 0 (it first reddened `docs/how-to/antigravity-developer-startup.md` for the
  `GEMINI.md` change; read and corrected as above), `memlog-fidelity-check` 0, `python -m pyforge.doctor.sources ticket-trace
  --fail-unevaluable` 0, `python -m pyforge.doctor.sources spec-lint --fail-unevaluable` 0, `spec-surface-check` 0 after two
  scoped stamps (`scribe/pyforge-scribe` for the seven paths it named, `steward/pyforge-unifying-strategy`, a co-governor of the
  two scribe meta-tests).
- `wc -c < AGENTS.md` prints 15702 and `wc -c < .agents/rules/invariants-card.md` prints 1541.

**Acceptance Criteria.**

1. Met: the script exits 0 on the tree; `test_the_generator_reds_a_copy_that_is_missing_or_differs_from_a_fresh_render`
   (`test_harness_projection.py:324`, ten cases) and `test_an_untracked_index_copy_is_drift` (line 346, five files) exit 1.
2. Met: `harness_row_breaks` and `test_each_harness_row_names_a_surface_or_a_reason`
   (`test_instruction_surface_parity.py:2759`), with nine planted breaks at line 2789 (a row with neither a surface nor a reason
   among them).
3. Met: `test_a_rendered_copy_links_resolve_from_the_repository_root` (line 2809) for the three harnesses with a rendered
   copy, and `dangling_links` reds a planted link (line 2816).
4. Met: `GEMINI.md` holds the bare lines, `.github/copilot-instructions.md` the rendered index; both pass the pointer cap.
5. Met: the byte counts above; the parity module passes.
6. Met: both suites exit 0.
7. Left to the lead, by the brief: SCRIBE-CAP-42's ledger and id-map rows were already on the branch at its cut, and
   `capability-ledger-check` exits 0.

**Judgement calls for the reviewer and the lead.**

- Antigravity has its own include line, which ruling (ek) did not name ("a bare `@` import of the index in GEMINI.md" for both
  Gemini CLI and Antigravity). Its documentation says a bare `@path` there is only a path reference, which is the read the
  ruling set out to remove.
- Only Claude Code's row is live-verified. The Cursor, Devin, Gemini CLI, Antigravity and Copilot rows are documented
  behaviour, read on 2026-12-19, not seen working here (no installed binary or an account out of usage); `agy` is on the
  machine's path, but starting a session of it is an outside-model session that ruling (er) leaves to the operator's ask.
- `bmad-build.mdc` and `bmad-build-auto.mdc` (generated by `scripts/bmad_cursor_mdc_check.py`, not always-on) still say
  "Read or @file `.claude/memory/MEMORY.md`"; they stay for Story 46.5 to re-point with the rest.
- The scoped stamps and the memlog lines they appended touch `scripts/.spec-surface-baseline.json`, the scribe and steward
  `.memlog.md`; the lane merges that touch the same files will conflict on those and on the plan's status line, and are
  resolved by uniting the memlog lines.

**Review round 1 (the review of 2026-12-19 returned CHANGES: one MEDIUM, six LOW), one commit for each item.** For M1, L4 and
L3 the new cases were run red before the change: M1 on a scratch copy of the test module that held the previous
`pointer_breaks`, the others against the unchanged script, each with `pixi run --frozen -e pyforge-scribe python -m pytest
<module> -q -p no:cacheprovider -k "<the new cases>"`.

- **M1, the pointer cap.** `pointer_breaks` strips a generated block only in a file that a `rendered-block` row of `INDEX_ROWS`
  names (today `.github/copilot-instructions.md`), and there only up to the length of the render of the index
  (`generated_block_lines` in the script); every other pointer file is counted whole. Red: **exit 1, 5 failed, 15 passed**
  (a marker-wrapped 300-line block planted in `GEMINI.md`, `.cursor/rules/specs.mdc`, `.cursorrules` and a fixture file
  reds nothing; nor does a 300-line block in the Copilot file). Green: the two modules exit 0.
- **L4, code regions.** `import_present` reads code regions as Gemini CLI's `findCodeRegions` does (every run of backticks
  pairs with the next run of the same length). Red: **exit 1, 3 failed, 8 passed** (an odd backtick above the line with a
  later span or fence; the generator case in a fixture `GEMINI.md`). The live `GEMINI.md` is outside every region.
- **L3.** `GEMINI.md` no longer writes the Antigravity include sequence in prose; a parity case holds that `@[` appears
  only on the row's own line of `CLAUDE.md` and `GEMINI.md`. Red: **exit 1, 1 failed, 1 passed**.
- **L2.** `docs/how-to/antigravity-developer-startup.md` step 3: `agy` is checked by asking which hubs the index lists
  and which pixi environment is the session default; `/memory show` is named as Gemini CLI's command. The page was read
  again and its `verified:` stays 2026-12-19. No test: a documentation change.
- **L1.** The Cursor row's `source` is `https://docs.grok.com/build/agents-window/rules`, the address
  `cursor.com/docs/context/rules` redirects to (308, checked 2026-12-19), and its `basis` says that page is a Grok Build page
  and never names the product Cursor (only the `.cursor/rules` path). The level stays `documented`: the page documents
  `.cursor/rules/*.mdc` with `alwaysApply: true` applied to every chat session, and carries that address as its canonical URL.
  The `.mdc` copy itself is unchanged. No test: a data change.
- **L5, for Story 46.5.** The generator names the folder once (`TEAM_MEMORY_DIR`, `scripts/harness_projection.py:65`), and
  `git grep -l '\.claude/memory'` lists 463 files at this commit: 126 inside the memory folder itself (records, hubs, README),
  197 under `_bmad-output/` (memlogs, plans, research, retros), 25 under `docs/`, 16 under `archive/`, 7 under
  `presentations/`, and the rest below. Dated Dream entries, memlogs, plans at `done`, retros, decks and the archive stay as
  written; the sites that move, by kind:
  - *Generator and its tests:* `test_harness_projection.py:107` (the fixture index's first line) and `:351` (the
    untracked-copy case); `test_instruction_surface_parity.py:89` (`_MEMORY_PATH`, the regex of the memory paths AGENTS.md
    cites), `:337`, `:1753` (a comment) and `:1776` to `:1780` (the retired-file guard's fixture). The rendered copies and the
    Copilot block follow by `--write`.
  - *Instruction files:* `AGENTS.md:70` (the boot line that parity `:337` asserts), `CLAUDE.md:48` and `:53` (the import),
    `GEMINI.md:21` and `:22` (the two import lines; hand-written, judged by the table, never rewritten), and
    `.cursor/rules/bmad-build.mdc:31` and `bmad-build-auto.mdc:31`, which `scripts/bmad_cursor_mdc_check.py:35` generates (edit
    the generator, then `bmad-cursor-mdc-generate`; a hand edit reds `bmad-cursor-mdc-check`).
  - *Scripts and their data:* `scripts/flag_gate_check.py:80` and `:157` (an exempt-prefix list), `scripts/seed_claude_consent.py`
    (lines 24, 29, 45, 47, 50), `scripts/cap_citation_files.toml:23`, `scripts/fleet_picture.py:98`,
    `scripts/v6_planning_path_baseline.toml` (19 lines), and, re-stamped rather than edited, `scripts/.spec-surface-baseline.json`.
  - *Config and CI:* `pixi.toml:1650`, `src/shared/packages/pyforge-scribe/pyproject.toml:8` and its `pixi.toml`,
    `.github/workflows/pyforge-station-tests.yml:477` and `:542`, `.github/workflows/substrate-nightly.yml:17`,
    `docs-site/src/content/dossier/dossier.yml` (lines 1300, 1321, 1329, 1354) and the three `tests/durations/*.json` files
    that name test ids.
  - *Scribe source:* `capture.py` (3 sites), `cli.py` (6), `compile.py` (6), `models.py` (3), `promote.py` (4), `transcripts.py`
    (7), `__init__.py` (1) and the package `README.md`.
  - *Other tests:* scribe `tests/unit` (11 files) and `tests/meta` (`test_station_persona.py`, `test_team_memory_index.py`,
    `test_team_memory_retired_names.py` and its `data/team_memory_retired_names.toml`); steward `tests/meta` (2 files);
    marshal (6 source files under `src/pyforge/marshal/` and 11 test files); `src/platform/tests/test_warden_fleet_inventory.py`;
    `tests/scripts/` (3 files); `.agents/skills/conda-forge-expert/tests/meta/test_operator_liveness_instructions.py`.
  - *Skills and agent files:* `.agents/skills/pyforge-scribe/` (six versions, with `skill-brief.yaml`),
    `.agents/skills/bmad-agent-scribe/` (`SKILL.md`, `customize.toml`), `.claude/docs/bmad-v7-knowledge-base.md`, and one
    `.bmad-loop/operator/` record.
  - *Docs prose (25 under `docs/`, 6 of them dated Dreams that stay):* `docs/how-to/configure-your-coding-agent.md` (the new
    section and its table), `antigravity-developer-startup.md` (its `GEMINI.md` row and step 3), `detect-concurrent-agent-activity.md`,
    `monitor-the-fleet.md`, `pixi-tasks.md`, `reconcile-spec-surface.md`, `schedule-the-scribe-nightly-compile.md`,
    `station-cli-operations.md`, `troubleshoot-bmad-agent-loops.md`; `docs/reference/agents-md-on-trigger.md` (§ *Team memory*, and
    the records it names), `agent-instruction-notes.md`, `agent-memory-lifecycle.md`, `bmad-estate-llms-full.md`,
    `skills-catalog.md`, `station-cheat-sheet.md`, `station-state.md`, `story-spec-flag-block.md`;
    `docs/explanation/pyforge-estate-overview.md`; `docs/governance/flag-inventory/pyforge-scribe.md`; and
    `.claude/memory/README.md`.
- **L6, left as the review left it, unverified.** (a) Copilot code review is not a row; whether it reads only a leading part of
  an instruction file is not stated by the pages read, and the file is now 4,635 bytes with the index after its first 1.3 KB.
  (b) The Devin row rests on the Devin CLI page; the Devin cloud agent is covered by no page read. (c) The imported copies
  (Claude Code, Gemini CLI, Antigravity) inline the index with folder-relative links; only the rendered copies resolve every
  link from the repository root.
- The plan's `surface` gains `.claude/memory/README.md` and `docs/how-to/antigravity-developer-startup.md`.

**Green after round 1** (verdicts from exit codes): `scripts/harness_projection.py` check 0; the two modules 0, 305 passed;
`pyforge-scribe-test` 0, 601 passed, 5 skipped; `pyforge-scribe-live-test` 0, 568 passed, 1 skipped; `test_spec_not_behind_memlog.py`
0; in `-e pyforge-guild`: `bmad-cursor-mdc-check` 0, `governance-currency` 0, `docs-currency-check` 0, `spec-surface-check` 0 (two
scoped stamps: `scribe/pyforge-scribe` for `GEMINI.md`, the script and the two modules, and `steward/pyforge-unifying-strategy`
for the two modules), `memlog-fidelity-check` 0, `capability-ledger-check` 0, `lint-types` 0, `ticket-trace` and `spec-lint`
with `--fail-unevaluable` 0. `AGENTS.md` 15702 bytes, the card 1541.
