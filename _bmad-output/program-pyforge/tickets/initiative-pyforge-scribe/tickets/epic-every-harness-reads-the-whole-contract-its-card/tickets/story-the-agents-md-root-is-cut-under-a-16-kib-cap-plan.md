---
title: '43.1: the AGENTS.md root is cut under a 16 KiB cap'
type: chore
ticket: 1
created: '2026-11-30'
status: done
story: 43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap
spec: spec-pyforge-scribe
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'AGENTS.md'
  - 'docs/reference/agents-md-on-trigger.md'
  - 'docs/reference/agent-instruction-notes.md'
  - 'docs/map.yaml'
  - 'docs/MAP.md'
  - 'scripts/governance_currency_check.py'
  - 'tests/scripts/test_governance_currency_check.py'
  - 'src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py'
  - '_bmad/custom/skf-export-skill.toml'
  - '_bmad/custom/skf-snippet-format.md'
  - '.claude/skills/pyforge-*/*/pyforge-*/context-snippet.md'
  - '.claude/skills/.export-manifest.json'
  - 'pixi.toml'
  - 'docs/how-to/pixi-tasks.md'
  - '.github/workflows/pyforge-station-tests.yml'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/43-1-agents-md-draft.txt'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - AGENTS.md
  - .claude/skills/bmad-project-context/SKILL.md
  - .claude/skills/bmad-project-context/references/best-practices.md
  - .claude/skills/skf-export-skill/customize.toml
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `AGENTS.md` is 61,856 bytes and 553 lines (`wc -c -l AGENTS.md`, 2026-11-30, at `61a9c63eeb`). Ruling D6 sets the root at about 10 KiB and under 200 lines, with a hard cap of 16 KiB in the parity meta-test. Ruling D32 (2026-11-30, "Keep SKF index") keeps the SKF index at the root and estimated the root near 13.5 KB: the 10 KiB figure is a target, not a gate. The measurements below put the root higher, and ruling D48, worded by D52, settles the Read-on-trigger table (§ *The ruled outcome: nine rows and one index pointer row*). Story 42.3 only reordered it. Codex still stops adding files at 32 KiB, Antigravity truncates each file at 24,000 bytes and Devin at 16 KiB (`harness-parity-research/01-harness-capability-matrix.md:366`, `:433-436`, `:282-286`). Two managed blocks hold 44% of the file, and no hand edit may touch either:

- the `bmad:context` block (`AGENTS.md:61-136`, bytes 4,853 to 25,218): **20,365 bytes, 76 lines**. On its own it is 124% of the 16,384-byte cap. The cap cannot be met unless this block shrinks, and it moves only through `bmad-project-context`.
- the SKF block (`AGENTS.md:493-553`): **7,117 bytes, 61 lines**, written only by `skf-export-skill` (mason's `test_persona_consults_cfe.py:395-412`).

So 34,374 bytes are hand-editable prose. Even with all of it cut to nothing, the root would stay at 27,482 bytes.

**Approach:** Before `ready-for-dev` (review B10, 2026-11-30): draft the cut in a copy of `AGENTS.md`, per the table below, keep that copy as the tracked companion `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/43-1-agents-md-draft.txt`, and record its measured size and hash in the Spec Change Log as a bullet of its own, `- root measured (draft): <bytes> bytes, <lines> lines, sha256 <hex>`. AC3 measures the companion as the flip to `ready-for-dev` left it, so a number typed into this Spec cannot pass alone (fourth look, Medium); the final size is recorded the same way, without a hash. The table's budgets are estimates, except the `## Read on trigger` row, which the re-review measured (M1). One root row per relocated section put the root over the cap, so ruling D48, worded by D52, keeps the table's nine rows at the root and adds one pointer row to an index in the on-trigger doc. D48's sum was about 15.9 KB; the third look re-budgeted two rows, and the sum is now about 16.2 KB (§ *The ruled outcome* below). The cut keeps 256 bytes in reserve for the blocked steward Stories' status lines: if the draft passes 16,128 bytes, stop and ask the operator before any edit; the levers that remain are named in that section. 16,384 bytes and 199 lines are the only cap the parity module holds (D6); 16,128 bytes is this Story's stop-and-ask line, not a second cap, and it binds this cut only. The reserve is the blocked Stories' to spend: steward 158.3, 158.4 and 158.5 may take the root up to D6's 16,384 bytes, never past it (fourth look, F5), and an operator's cap ruling for this cut never lowers that bound (fifth look, Medium). About 10 KiB is a target (D32).

Red first: add `test_agents_md_root_fits_the_d6_cap` (at most 16,384 bytes and under 200 lines) to the parity module. Its failure message reads `AGENTS.md is <n> bytes and <m> lines; ruling D6 caps the root at 16384 bytes and 199 lines`. Show it fails on today's file (AC1). The test stays after this Story: Story 43.4 keeps it, with this message, beside its window guard (third look, Medium). Then:

1. Create `docs/reference/agents-md-on-trigger.md`, with a `docs/map.yaml` row and the generated `docs/MAP.md` registry line. Each section that leaves the root lands there under its own heading, verbatim, behind a row of the page's `## Index` that names an observable trigger (`best-practices.md:51`). The root's `## Read on trigger` keeps its nine rows and gains one pointer row to that index (ruling D48, worded by D52). Each of the twelve pitfalls that leave § Known pitfalls sits under a `### ` heading of its own in the page's § *Known pitfalls*, so each has its own index row. An incident note goes to `docs/reference/agent-instruction-notes.md` § *Moved from AGENTS.md* instead (the AGENTS.md rule on incident notes). Red first, add `test_agents_md_points_once_at_the_on_trigger_index` to the parity module (ruling D48). It asserts that the root's `## Read on trigger` table has exactly ten data rows, that the nine `When` cells it pins (those of `AGENTS.md` at the branch's merge-base with `origin/main`, verbatim; on 2026-11-30 the same nine as at `61a9c63eeb`) are among them, and that exactly one row names `docs/reference/agents-md-on-trigger.md`: dropping a kept row is the cheapest way under the cap, so the test reds it (fourth look, Medium). It also asserts that the page's `## Index` table names each of the page's other `## ` sections and each `### ` heading under its § *Known pitfalls* (third look, Low: the twelve pitfall rows). Before the page exists, its failure reads `docs/reference/agents-md-on-trigger.md is missing`; a section or pitfall with no index row is named (AC18).
2. Cut the prose outside the managed blocks by hand, per the table below. § Session guardrails drops its typed rule count ("Eighteen of this file's own rules", "these eighteen rules") and points at the roster's `session_denials` for the list, so a later id needs no `AGENTS.md` edit (the planner's call of 2026-11-30).
   - 2b (review M3). The section splits in two, and each half has one home. The root's § Session guardrails keeps the hook, the roster pointer and one status line per harness (the hook denies there, live-verified; or the rules are instruction-only there). The on-trigger doc's § *Session guardrails* takes the enumerated list and its prose, verbatim. A later Story that brings a harness under the hook (steward 158.3, 158.4 and 158.5, blocked; D37) edits two places only: that harness's status line at the root, and, for any prose, the on-trigger doc's § *Session guardrails*. `docs/reference/agents-md-on-trigger.md` is in scribe's Spec surface (SCRIBE-CAP-27), so such a Story lists it in its surface and carries a `spec-pyforge-scribe` co-governor memlog line.
3. Run `bmad-project-context` (intent `refresh`, a block exists) with the operator. Its ledger relocates the lines the table names, each one approved (`SKILL.md:35`, `:85`). The ledger keeps verbatim, in § Policy, the six phrases Story 43.2's `CARD_ANCHORS` pins inside the block for five card clauses (8a, 8b, 10a, 11a and 11b): "Never hand-edit a `SPEC.md`", "Never hand-edit `sprint-status-ledger.yaml`", "re-derive with `bmad-spec`", "no `Co-Authored-By` line and no AI attribution", "feedstock, staged-recipes or upstream PR without an explicit ask" and "Never flip a ledger `blocked` key". 43.2's mapping test reds a reworded one, so an entry that rewords one is declined (third look, Low). If the operator declines relocations and the block stays above about 4.3 KB, stop and ask: no hand edit crosses the markers.
4. Shrink the SKF block through `skf-export-skill`; it stays at the root (ruling D32). Set a house-style snippet in `_bmad/custom/skf-export-skill.toml` `snippet_format_path` (`customize.toml:82`), keeping the lines the scripts parse (`snippet-format.md:11`): line 1 with `root:`, the `|IMPORTANT:` line, and the `|gotchas:` label with its `[CARRIED]` marker. The kept lines measure about 5.0 KB today, 2,609 bytes of it the eight `|gotchas:` lines (review B10), which each skill's evidence report derives (`references/generate-snippet.md` § 3a). So the house style caps each `|gotchas:` line at two items and about 160 bytes, which brings the block to about 3,700. If a skill's gotchas resist the cap, its evidence report changes only through `skf-update-skill`: that skill's package files join this Story's surface, with a memlog line on the station Spec that governs them; past that, stop and ask. Then re-export the eight station skills in multi-skill mode, so the shared helper rebuilds the block and `.claude/skills/.export-manifest.json` (review C13). Moving the SKF index out of the root is not an option (D32). After the re-export, `python scripts/harness_projection.py` still exits 0: the export keeps the eight depth-1 `SKILL.md` links Story 43.3 tracks (ruling D39).
5. Add `docs/reference/agents-md-on-trigger.md` to `governance-currency`'s governed documents (`scripts/governance_currency_check.py:57-64`), so a path that left `AGENTS.md` is still checked. This is marshal's surface: a co-governor memlog line on `spec-pyforge-marshal`. The `governance-currency` task's description in `pixi.toml` (`[feature.guild-tasks.tasks.governance-currency]`) lists the governed documents, so it gains the page in the same commit, and `pixi run --frozen -e pyforge-guild docs-pixi-tasks` regenerates `docs/how-to/pixi-tasks.md`. A `pixi.toml` edit also runs `pixi run -e pyforge-steward pyforge steward estate reconcile` (AGENTS.md § Policy); a description changes no environment, so `environment.yaml` should not move.
6. Move the parity test `test_agents_md_claude_code_row_states_the_mod_version_and_the_pinned_mode` (`test_instruction_surface_parity.py:296-304`) to read the on-trigger doc's harness table, which moves with it.
   - 6b (review B9). Story 42.3's mutation `test_first_read_guard_names_each_clause_pushed_past_the_cut` (`:675-683`) moves a clause to the end of `AGENTS.md`. Once the root is under 16 KiB the end is still inside the first 16,384 bytes, so the guard reports nothing and the test is red for good. Red first on the cut file (AC14), then rewrite the mutation: remove the clause, append `FIRST_READ_BYTES` bytes of filler, then the clause, so the clause sits past the cut whatever the file's size.
7. Add each path the parity module now reads (`docs/reference/agents-md-on-trigger.md`) to `scribe_live_paths` and to the `on.pull_request.paths` and `on.push.paths` lists in `.github/workflows/pyforge-station-tests.yml` (review B11). Steward's `test_station_tests_trigger_map.py` derives the list; it must exit 0 (AC15). This is steward's surface: a co-governor memlog line on `spec-pyforge-steward`.

No new nested `AGENTS.md`: Antigravity reads none below the workspace (`01:282-283`) and Codex reads only the root-to-cwd chain (`01:433-435`), so loading is not verified for every harness (`best-practices.md:53`). A package-scoped rule stays at the root as one path-qualified line. No scoped-rule files either: each harness's format (`.cursor/rules`, `.agents/rules`, `.github/instructions`, `.devin/rules`, `.claude/rules`) would need its own copy.

Ledger key: `43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap`. Type / Effort / Deps: docs / L / doctor 78.2 and 78.3 (each re-exports the doctor skill, which moves the SKF block's doctor line), steward 157.3, 157.4, 158.1, 158.2 and 158.6, scribe 43.3 and 43.2. Every ready Phase 3 Story that edits `AGENTS.md` lands first, so this cut is the last `AGENTS.md` edit of the PR but 43.4 (review B1). The PR's one hand order: 157.3, 157.4, 158.1, 158.2, 158.6, then 43.3, 43.2, this cut, 43.4; doctor 78.2's and 78.3's SKF-line edits land before 43.3, and so before 43.1's cut (doctor's phrasing). The blocked steward Stories 158.3, 158.4 and 158.5 are not Deps: under ruling D37 each lands later in its own PR, onto the cut file. Each edits § Session guardrails at the post-cut homes step 2b names (its harness's status line at the root; any prose in the on-trigger doc's § *Session guardrails*, with a `spec-pyforge-scribe` co-governor line), spending the 256-byte reserve up to D6's 16,384 bytes, under the window test of Story 43.4 (fourth look, F5); a cap ruling for this cut binds the cut only and never lowers that bound (fifth look, Medium). Steward 158.7 (ruling D57: Cursor's re-verification, moved out of 158.1) is not a Dep either: it lands in its own later PR, and its surface names no `AGENTS.md` (should that change, it edits the cut file at the same homes, inside D6's cap). 158.1 stays a Dep; under D57 it re-verifies Claude only. Flag: none (`spec-feature-flag-governance` Q1: documentation).

### Disposition, section by section (bytes measured 2026-11-30; budget estimated, re-estimated after the review of 2026-11-30; the Read-on-trigger row measured in the re-review, M1; the Behavioural-guidelines and How-each-harness rows re-budgeted from terse drafts in the third look; root lines estimated in the fourth look)

A row that names a test keeps at the root what that test reads (review C14). Story 43.2's mapping test also pins each phrase its `CARD_ANCHORS` table names, one or more per card clause (re-review M2), so those phrases stay at the root too.

| Section today | Lines | Bytes | Managed | Disposition | Root budget | Root lines | Moved text goes to |
|---|---|---|---|---|---|---|---|
| `# AGENTS.md` and opening line | 1-4 | 149 | no | stays | 150 | 4 | — |
| `## Dream-first workflow` | 5-60 | 4,704 | no | stays as six one-line items; heading kept (42.3 test) | 750 | 9 | on-trigger doc § Dream-first workflow (the 2026-09-12 and 2026-11-01 rulings, the addressing detail) |
| markers and provenance line | 61-63 | 298 | block | skill rewrites the provenance line | 300 | 3 | — |
| `## local-recipes (PyForge)` | 64-67 | 1,146 | block | orientation, three or four sentences; keeps the cutover phrases `test_cutover_wording.py:26-33` reads in the block: "Dream plus memlog", "`archive/**/.memlog.md`" and "a Frame is a pointer" (review C14) | 500 | 4 | on-trigger doc § Orientation |
| `## Policy` (with the ignore-marker pair) | 68-89 | 4,337 | block | one line per prohibition; line 73 goes (it repeats Dream-first item 1); the cutover clauses stay (`test_cutover_wording.py`) | 1,800 | 21 | on-trigger doc § Policy detail |
| `## Where things are` | 90-104 | 4,274 | block | pointers only; keeps `docs-site/src/content/dossier/dossier.yml` § A→B (herald `test_one_generator.py:147-149`) and `docs/reference/bmad-estate-llms-full.md` outside the table (`test_instruction_surface_parity.py:167`) | 600 | 8 | on-trigger doc § Where things are |
| `## Running and verifying` | 105-119 | 6,286 | block | keeps the merge-bar sentence verbatim and once (42.3 test), the session-default env, one preflight per machine | 900 | 10 | lint-types (line 111, 1,617 B), push and preflight scope (113, 1,122 B), env roster (114, 885 B), estate catalog (116, 424 B) → on-trigger doc |
| `## Known pitfalls` | 120-135 | 4,002 | block | keeps the two most general (`uv run` from the root; the `implementation-artifacts/` symlink) | 250 | 4 | the other twelve → on-trigger doc, one `## Index` row per trigger (D48) |
| block end marker | 136-137 | 24 | block | stays | 24 | 2 | — |
| `## Behavioural guidelines (every harness)` | 138-171 | 2,866 | no | eight one-line principles, each bold (`test_instruction_surface_parity.py:314-339` needs at least 8); item 4 keeps the two clauses Story 43.2 adds for the card (the test fails before the fix; evidence read in this session) | 960 (a terse draft measured about 958 in the third look) | 11 | item 3's rulings → on-trigger doc |
| `## Team memory — read at session start, every harness` | 172-206 | 2,626 | no | keeps the five tested phrases (`:225-240`) and one memory path | 450 | 6 | the five "entries every PR author hits" leave (their hubs index them) |
| `## How each harness loads this file` | 207-224 | 2,127 | no | one line naming `@AGENTS.md`, `context.fileName`, `chat.useAgentsMdFile`, `copilot-setup-steps.yml` (`:272-277`), and Story 43.2's line naming the invariants card and its mechanisms (43.2's parity test pins it) | 520 (a terse draft measured about 517 in the third look) | 5 | the table → on-trigger doc; its Claude-row test moves with it |
| `## Session guardrails (enforced, not asserted)` | 225-266 | 3,822 | no | the hook, its one declared list (`docs/governance/guild-roster.json` `session_denials`) and one status line per harness; no typed rule count (step 2b: a later harness edits its own status line here) | 550 | 12 | the enumerated list and its prose → on-trigger doc § *Session guardrails* |
| `## Trunk, worktrees, PRs (session path)` | 267-277 | 660 | no | stays, cut | 250 | 5 | — |
| `## Scribe recall (session path)` | 278-293 | 797 | no | two lines, keeping the four phrases `tests/unit/test_navigation_owner.py:17-20` reads outside the block: "Marshal `codegraph`", "`.codegraph/codegraph.db`", "owns symbol navigation" and "Do not use `scribe recall --mode code` for symbols" (review C14) | 300 | 5 | rest → on-trigger doc |
| `## Portability contract (why this stays framework-neutral)` | 294-313 | 1,237 | no | heading and one line | 120 | 4 | body → on-trigger doc |
| `## The tiers (do not cross them)` | 314-332 | 1,541 | no | four lines | 350 | 7 | — |
| `## Pre-PR Pre-flight Checklist & Station Invariants` | 333-436 | 9,146 | no | ten one-line items, but item 10 keeps one sub-bullet in the shape `_governance_currency_bullet` reads (a line that starts `- \`governance-currency\` reds`, indented under the item, `test_instruction_surface_parity.py:544-557`), and that sub-bullet keeps "so `detectors-ci` and" and "and a full-scope `pr-preflight` run" (`:543-625`; third look, Low); item 2 keeps the on-disk `TMPDIR` clause Story 43.2 adds for the card | 1,350 | 14 | each item's detail → on-trigger doc § Pre-PR item n |
| `## Dates, tags and versions (...)` | 437-468 | 2,321 | no | heading and two lines | 200 | 5 | table and rationale → on-trigger doc |
| `## Keeping the BMAD planning docs accurate` | 469-476 | 506 | no | heading and one line | 120 | 4 | — |
| `## Read on trigger` | 477-492 | 1,869 | no | keeps its nine rows (the estate-catalog row among them, `:140-169`) and gains one pointer row to the on-trigger doc's `## Index` (ruling D48, worded by D52) | 2,030, measured | 17 | each relocated section's trigger → on-trigger doc § *Index* |
| SKF block | 493-553 | 7,117 | SKF | stays at the root (D32): compact snippets through `skf-export-skill`; the kept lines measure about 5.0 KB, and the house style's gotchas cap (step 4) brings them to about 3,700 | 3,700 | 37 | quick-start, api and key-types lines stay in each skill's `SKILL.md` |
| **Total** | **553** | **61,856** | | | **16,174 summed, about 16.2 KB: about 210 under the 16,384 cap and about 46 over the 16,128-byte stop-and-ask line (third look; D48 summed 15,894)** | **197 estimated, 2 under the 199-line cap (fourth look)** | |

The `bmad:context` block goes from 20,365 bytes to about 4,400. Ruling D32 estimated the root near 13.5 KB. The review of 2026-11-30 (B10) measured the kept SKF lines and put the total at about 16,200 (16,164 summed), with the Read-on-trigger table at 2,300 bytes. D48 measured that table at 2,030 and summed 15,894. The third look drafted two more rows tersely: § Behavioural guidelines at about 958 bytes against 850, and § How each harness at about 517 against 350, so the sum is 16,174. The fourth look added the Root lines column, which sums to about 197 of the 199 lines D6 allows, closer than the "near 190" the Spec said before. Each kept section was counted as its heading, a blank line, its kept lines and a blank line (no trailing blank inside the managed block); § Session guardrails as the hook line, the roster pointer and seven status lines (Claude Code, Cursor, Antigravity, Codex, Copilot, Devin, Gemini CLI); the SKF block as three lines a skill plus the helper's header, separators and markers (`managed-section-format.md`). About 10 KiB stays a target, not a gate (D32).

#### The ruled outcome: nine rows and one index pointer row (re-review M1; ruling D48, worded by D52, 2026-11-30)

**Why a ruling was needed.** The 2,300-byte Read-on-trigger budget was an estimate, and the measurement did not support it:

- Today the table is 1,869 bytes with its trailing blank line: the heading, intro line and table head 139 bytes, and nine rows 1,729 bytes (192 bytes a row).
- One row per relocated section or pitfall trigger would add 21 rows. They were drafted at the terse width in a scratch copy on 2026-11-30, with the nine kept rows unchanged:
  - with the full target path in each row, they average 122 bytes, and the table measures 4,437 bytes;
  - with a `§`-only target under one intro line that names the page, they average 81 bytes, and the table measures 3,663 bytes.
- With every other row at its estimate, the root then sums to about 18,300 or 17,500 bytes, 1,917 or 1,143 bytes over the 16,384-byte cap. No honest cut found fit while it kept one observable-trigger row per relocated section.

**The ruling.** Ruling D48 (2026-11-30, "One index pointer row") takes the first of the levers the re-review named. Ruling D52 (the third look, T5) words it as this section always implemented it: the root's Read-on-trigger table keeps its nine rows, the test-pinned estate-catalog row among them, plus one pointer row to the index. The table never becomes one row:

- At the root, `## Read on trigger` keeps its nine rows, the estate-catalog row among them (`test_instruction_surface_parity.py:140-169`).
- It gains one pointer row to the index in `docs/reference/agents-md-on-trigger.md`. The row the measurement used (162 bytes), which the implementer may reword within that size: `` | A section above that names no other target: its detail before the one-line summary | `docs/reference/agents-md-on-trigger.md`, whose index lists each trigger | ``.
- That page opens with `## Index`, a `When | Read` table with one row per relocated section or pitfall trigger. Each row carries the observable trigger the root row would have carried and names the section of the page that holds the text.
- Measured table: 2,030 bytes. With every other row at its estimate, the root summed to 15,894 bytes, about 15.9 KB: about 490 bytes under 16,384. The third look's re-budget of two rows puts the sum at 16,174 (the table above). About 10 KiB stays a target, not a gate (D32).
- The parity module holds the shape (AC18): the root table has exactly ten data rows, the nine kept `When` cells are the merge-base's verbatim (AC18 reads `git merge-base origin/main HEAD`, not a fixed commit), one row names the page, and the page's index names each of its sections and each of the twelve relocated pitfalls (fourth look, Medium: dropping a kept row was the cheapest way under the cap, and nothing checked it).

**The cost, stated.** The triggers of the relocated sections leave the always-loaded file. An agent must choose to open the index before it sees them, and `best-practices.md` § Retrieval says an index the agent must choose to fetch gets skipped. The operator accepted that cost to fit every harness's window (D48). The nine kept rows and each section's one-line summary at the root stay in context.

**The stop-and-ask rule holds, with a reserve (third look, Medium; its proof and its owner, fourth look).** D48's 490-byte margin is mostly spent: the two re-budgeted rows take about 280 bytes of it. The blocked steward Stories 158.3, 158.4 and 158.5 later lengthen their harnesses' root status lines by about 120 to 150 bytes (step 2b; their three hook paths alone are 89 bytes), after this cut has landed. So the cut keeps 256 bytes for them, and 16,128 bytes is the stop-and-ask line. That line is this Story's own planning rule, from the third look's margin Medium under D48's "43.1 keeps its stop-and-ask rule"; no row in section 1 of the gap analysis sets 16,128, so a Story that cites the line cites this Story (fourth look, Low).

- The line binds this cut only: the draft and the final size. The reserve is the blocked Stories' to spend: each may take the root up to D6's 16,384 bytes, never past it, and carries its own check (fourth look, F5), which reads 16,384 bytes whether or not this cut had a cap ruling (fifth look, Medium).
- The draft's measured size, recorded before `ready-for-dev`, decides. The draft itself is kept as the tracked companion `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/43-1-agents-md-draft.txt`, with both managed blocks' markers, and its bullet carries the companion's sha256. AC3 measures the companion as the flip left it, not a number typed into this Spec (fourth look, Medium). If the draft passes 16,128 bytes, stop and ask the operator before any edit.
- The final size at the commit that lands the cut is held to the same line.
- An operator's answer that lets the cut pass 16,128 bytes is recorded twice: in the Spec Change Log as a bullet of its own, `- cap ruling: D<n>, <bytes> bytes` (the most the ruling allows, at most 16,384), and as a `(decision)` entry in `../../../.memlog.md`, appended with `memlog.py`, whose text says "cap ruling" and names D<n> and those bytes. A bare `D<n>` passes nothing (fourth look, Medium). For a draft past the line, both are committed before the status flip.
- A cap ruling, like the 16,128-byte line, binds this cut only, never the blocked Stories: their bound stays D6's 16,384 bytes under any ruling, never the ruled bytes. So under a ruling their reserve is 16,384 bytes less the final size, which the final bullet records, and the ruling says whether that leaves room for their status lines (the fifth look's Medium: steward 158.3 to 158.5 AC8c read the same bound, 16,384 bytes, with no cap-ruling branch).
- A ruling that raises D6's 16,384-byte cap moves SCRIBE-CAP-27's text, so it needs its own decision and render (D27); AC1 and AC2 hold 16,384 until then.
- AC3 checks the companion against the draft bullet, the draft and final sizes against 16,128 or the ruled bytes, the ruling's memlog entry, and that the companion and the draft bullet were committed before `ready-for-dev`.
- The summed estimate (16,174) sits about 46 bytes over the line, so this stop is likely unless the draft measures under its estimates. D48 does not raise the cap.
- Lines: about 197 of 199 (the table's Root lines column). No line is reserved: the blocked Stories lengthen existing status lines and add none. If the draft passes 199 lines, the cut first drops the blank line after each H2 (about 20 lines; CommonMark needs none, and a blank line carries no rule), by hand outside the `bmad:context` block and only through `bmad-project-context` inside it; past that, stop and ask.

The levers that remain are:

- a deeper cut of another section, each deletion carried by one of the four grounds in `best-practices.md`;
- an operator ruling on the cap (D6), the reserve or the SKF block's place (D32).

Every H2 above stays as a heading. Tracked files cite them as "`AGENTS.md` § X" (`Policy` 62 times, `Pre-PR item` 22, `Behavioural guidelines` 15, `Running and verifying` 12; `git grep`, 2026-11-30), so no inbound link breaks.

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-27, amended 2026-11-30 (the root fits every harness's window); SCRIBE-CAP-29, amended 2026-11-30 (its harness table and Claude Code row are read on trigger from `docs/reference/agents-md-on-trigger.md`; SPEC.md:308-310 name `AGENTS.md`'s row today); SCRIBE-CAP-30 and SCRIBE-CAP-32 (the managed block states present truth and types no derived count), realized with no text change; no AD moves. Under ruling D46 both CAPs stay `shipped` for their built part, and each clause this Story builds is tagged `(unbuilt; Story 43.1)` until it lands (the memlog decisions of 2026-11-30 that follow D46).

## Boundaries & Constraints

**Always:**
- Move text verbatim into `docs/reference/agents-md-on-trigger.md`; a reword happens only inside the root's one-line summary.
- Keep every H2 heading the table keeps; a heading that leaves needs every live inbound citation fixed in the same commit.
- Keep at the root everything the parity module and the station tests read, or move the test with the text (step 6). That includes the phrases `test_cutover_wording.py` and `test_navigation_owner.py` read, and every line Story 43.2's card maps to.
- Keep the draft as the tracked companion and record its size and sha256 before `ready-for-dev`, and the final size before `done`; stop and ask if the draft or the final size passes 16,128 bytes (the 256-byte reserve, which the blocked steward Stories may spend up to 16,384, a bound no cap ruling lowers), and record an answer that lets it pass as `- cap ruling: D<n>, <bytes> bytes` and as a scribe memlog `(decision)` that says "cap ruling" and names both.
- The operator is present for the `bmad-project-context` run and approves each ledger entry.
- Run every station's two suites before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never hand-edit inside the `bmad:context` markers or the SKF markers.
- Never edit `_bmad/skf/config.yaml` `ides`, and never move the SKF block out of the root (ruling D32; SCRIBE-CAP-27's 2026-09-26 SKF end state holds).
- Never add a nested `AGENTS.md` for a rule that must apply before a session enters that directory.
- Never delete a line without one of the four grounds in `best-practices.md`; a relocation is not a deletion.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `AGENTS.md` is 61,856 bytes and 553 lines, its `bmad:context` block alone is 20,365 bytes and its SKF block 7,117 bytes, and Devin reads 16 KiB, Antigravity 24,000 bytes and Codex 32 KiB
**When** the measured draft is recorded before `ready-for-dev`, every other ready Phase 3 `AGENTS.md` edit has landed, the prose outside the managed blocks is cut by hand, the block is cut through `bmad-project-context` and the SKF block, kept at the root (D32), through `skf-export-skill`, every relocated section lands verbatim in `docs/reference/agents-md-on-trigger.md` behind a row of that doc's `## Index`, which one pointer row, added beside the root Read-on-trigger table's nine kept rows, names (ruling D48, worded by D52), and `governance-currency` reads that doc
**Then** the root is at most 16,384 bytes and under 200 lines, the parity module asserts it, with a mutation case for each clause, Story 42.3's first-read mutation still reds a clause pushed past the first 16,384 bytes, and the draft, kept as a tracked companion file, and the final size each sit at most 16,128 bytes or within an operator's cap ruling recorded in the Change Log and the scribe memlog, the draft recorded before `ready-for-dev`
**And** every H2 another file cites survives, the root's Read-on-trigger table holds exactly ten rows, its nine kept rows with their `When` cells unchanged and one more that names the on-trigger index, and that index names each relocated section and each of the twelve relocated pitfalls (D48, D52), § Session guardrails points at the roster's `session_denials` with no typed rule count, every station's tests that read `AGENTS.md` pass, and `governance-currency`, the docs map, the pixi-tasks page, steward's trigger-map test and spec-surface checks pass

- **AC1 — The parity module holds the cap.** Red first, on today's file: the named test exits 1 and its failure text names the D6 cap. Expected: exit 0 from the whole line.

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp" && pixi run --frozen -e pyforge-scribe python -m pytest "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py::test_agents_md_root_fits_the_d6_cap" -q -p no:cacheprovider > "$HOME/.cache/pyforge-preflight-tmp/43-1-ac1-red.txt" 2>&1; test $? -eq 1 && grep -q 'ruling D6 caps the root at 16384 bytes' "$HOME/.cache/pyforge-preflight-tmp/43-1-ac1-red.txt"
  ```

  Expected after the cut: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC2 — The hard cap holds (D6).** Expected: exit 0.

  ```bash
  python3 -c "import sys; b=open('AGENTS.md','rb').read(); sys.exit(0 if len(b)<=16384 and b.count(b'\n')<200 else 1)"
  ```

- **AC3 — The measured size is recorded, the stop-and-ask line held, the SKF block present (ruling D32: about 10 KiB is a target, not a gate; review B10; third look, Mediums; fourth look, Medium).** The Spec Change Log carries two bullets of their own: `- root measured (draft): <bytes> bytes, <lines> lines, sha256 <hex>`, written before `ready-for-dev`, and `- root measured (final): <bytes> bytes, <lines> lines`, written in the commit that lands the cut. The final bullet equals `AGENTS.md` as that commit left it, read with `git show`, never the live file: the blocked steward Stories edit `AGENTS.md` later (D37), so the live file is allowed to move (re-review, Low). The check also holds the stop-and-ask rule, reading the draft evidence at the parent of the commit that first set `status` to `ready-for-dev` (the oldest `git log -G` hit on the anchored status line), so only what was committed before the flip counts:
  - the draft bullet exists there, and the companion `43-1-agents-md-draft.txt` exists there with both managed blocks' markers, under 200 lines, its size, line count and sha256 equal to the bullet's, so a typed number cannot pass alone (fourth look, Medium);
  - the draft is at most 16,128 bytes, or at most the bytes of a `- cap ruling: D<n>, <bytes> bytes` bullet (never past 16,384) that is backed by a `(decision)` line of `../../../.memlog.md` saying "cap ruling" and naming that D<n> and those bytes, both as of that parent commit (a bare `D<n>`, or a ruling with no memlog decision, passes nothing; fourth look, Medium);
  - the final file, as the commit that writes the final bullet left it, holds all four managed-block markers, `bmad:context` as well as SKF, and its size is at most 16,128 bytes, or at most the bytes of such a bullet and decision as that same commit left the Spec and the memlog, never the live files: a ruling written after the cut landed passes nothing (fifth look, Low: the final check read only the SKF markers, and read the ruling live).

  The command was run on ten scratch-repository cases on 2026-11-30: it passes a draft and final under the line, and a ruled draft and final with their decision; it fails a typed size that differs from the companion, a draft or final over the line, a ruling with no memlog decision or whose decision lacks the phrase, a final over the ruled bytes, a draft bullet added in the flip commit itself, and a ruling committed after the flip. The fifth look's form was run again on scratch repositories on 2026-11-30, the cases recorded in the Spec Change Log. Expected: exit 0.

  ```bash
  S=_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-the-agents-md-root-is-cut-under-a-16-kib-cap-plan.md; D=_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/43-1-agents-md-draft.txt; M=_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md; python3 -c 'import hashlib,re,subprocess as sp,sys; S,D,M=sys.argv[1:4]; g=lambda *a: sp.run(["git",*a],capture_output=True).stdout; at=lambda c,p: g("show",c+":"+p) if c else b""; flip=(g("log","--format=%H","-G^status: \x27?ready-for-dev\x27?$","--",S).decode().split() or [""])[-1]; p=flip+"^" if flip else ""; ruled=lambda s,m: [int(x.group(2)) for x in re.finditer(r"^- cap ruling: (D\d+), (\d+) bytes$",s,re.M) if int(x.group(2))<=16384 and any(l.startswith("- (decision)") and "cap ruling" in l and re.search(r"\b"+x.group(1)+r"\b",l) and (x.group(2) in l or f"{int(x.group(2)):,}" in l) for l in m.splitlines())]; lim=lambda s,m: max([16128]+ruled(s,m)); mk=(b"<!-- bmad:context -->",b"<!-- /bmad:context -->",b"<!-- SKF:BEGIN",b"<!-- SKF:END -->"); s0=at(p,S).decode(); db=at(p,D); d=re.search(r"^- root measured \(draft\): (\d+) bytes, (\d+) lines, sha256 ([0-9a-f]{64})$",s0,re.M); ok=bool(d and db and all(k in db for k in mk) and (len(db),db.count(b"\n"),hashlib.sha256(db).hexdigest())==(int(d.group(1)),int(d.group(2)),d.group(3)) and db.count(b"\n")<200 and len(db)<=lim(s0,at(p,M).decode())); c=g("log","-1","--format=%H","-G^- root measured [(]final[)]: [0-9]+ bytes","--",S).decode().strip(); t=at(c,S).decode(); f=re.search(r"^- root measured \(final\): (\d+) bytes, (\d+) lines$",t,re.M); b=at(c,"AGENTS.md"); ok=ok and bool(f and all(k in b for k in mk) and (int(f.group(1)),int(f.group(2)))==(len(b),b.count(b"\n")) and len(b)<=lim(t,at(c,M).decode())); sys.exit(0 if ok else 1)' "$S" "$D" "$M"
  ```

- **AC4 — Every cited heading survives.** Expected: exit 0.

  ```bash
  python3 -c "import re,sys; t=open('AGENTS.md').read(); h={x.strip() for x in re.findall(r'^## (.+)$',t,re.M)}; need=['Dream-first workflow (MANDATORY — every agent, every framework)','Policy','Where things are','Running and verifying','Known pitfalls','Behavioural guidelines (every harness)','Team memory — read at session start, every harness','How each harness loads this file','Session guardrails (enforced, not asserted)','Trunk, worktrees, PRs (session path)','Scribe recall (session path)','The tiers (do not cross them)','Pre-PR Pre-flight Checklist & Station Invariants','Read on trigger']; m=[n for n in need if n not in h]; print(m); sys.exit(1 if m else 0)"
  ```

- **AC5 — Every named path resolves, the moved text included.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild governance-currency
  ```

- **AC6 — The new page is mapped.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild docs-map-hygiene-check
  ```

- **AC7 — The SKF block stays well formed and names every station.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-mason python -m pytest src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py -q -k skf
  ```

- **AC8 — Every station suite that reads `AGENTS.md` passes** (atlas, doctor, herald, marshal, mason, scribe and steward read it), PostgreSQL up first for scribe's live leg (re-review, Low). Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe-pg scribe-pg-up && pixi run --frozen -e pyforge-guild pyforge-station-tests
  ```

- **AC9 — Scribe's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe pyforge-scribe-test
  ```

- **AC10 — Scribe's live-tree suite passes, PostgreSQL up first.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe-pg scribe-pg-up && pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test
  ```

- **AC11 — The surface is reconciled.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild spec-surface-check
  ```

- **AC12 — `governance-currency` governs the new page.** A test in `tests/scripts/test_governance_currency_check.py` asserts `docs/reference/agents-md-on-trigger.md` is in `governed_documents()` (red first), and the empty-root fixture at `:41-45` gains the page. The file is stdlib-only, so CI runs it only in `pyforge-ci`, through `pyforge-doctor-scripts-test` (`.github/workflows/detectors.yml`, the `scripts-suite` job's stdlib part); the AC runs it there, then the CI task itself, which runs `tests/scripts` under `-n auto --dist loadgroup` (third look, Low). Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_governance_currency_check.py -q -p no:cacheprovider && pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test
  ```

- **AC13 — § Session guardrails types no rule count and points at the roster.** Expected: exit 0.

  ```bash
  python3 -c "import re,sys; t=open('AGENTS.md').read(); s=t.split('## Session guardrails',1)[1].split('\n## ',1)[0]; bad=re.search(r'(?i)\b(\d+|eighteen|nineteen|twenty|twenty-\w+)\b[^.\n]{0,30}\brules\b', s); sys.exit(0 if 'session_denials' in s and not bad else 1)"
  ```

- **AC14 — Story 42.3's first-read mutation survives the cut (review B9).** Red first, on the cut file before step 6b: the named test exits 1, its guard reporting nothing (`assert [] == [...]`). Expected: exit 0 from the whole line.

  ```bash
  mkdir -p "$HOME/.cache/pyforge-preflight-tmp" && pixi run --frozen -e pyforge-scribe python -m pytest "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py::test_first_read_guard_names_each_clause_pushed_past_the_cut" -q -p no:cacheprovider > "$HOME/.cache/pyforge-preflight-tmp/43-1-ac14-red.txt" 2>&1; test $? -eq 1 && grep -qF "assert [] == ['" "$HOME/.cache/pyforge-preflight-tmp/43-1-ac14-red.txt"
  ```

  Expected after step 6b: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py::test_first_read_guard_names_each_clause_pushed_past_the_cut" -q -p no:cacheprovider
  ```

- **AC15 — CI runs scribe's live tests when the new page changes (review B11).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q -p no:cacheprovider
  ```

- **AC16 — The pixi-tasks page carries the new `governance-currency` description.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild docs-pixi-tasks -- --check
  ```

- **AC17 — The SKF re-export keeps Story 43.3's links (ruling D39).** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python scripts/harness_projection.py
  ```

- **AC18 — Nine rows plus one pointer row at the root, exactly ten, and an index that names every relocated section and pitfall (ruling D48, worded by D52; fourth look, Medium).** Red first, before the page exists: the named test exits 1, and its failure text names the missing page. Expected: exit 0 from the whole line.

  ```bash
  T="$HOME/.cache/pyforge-preflight-tmp"; mkdir -p "$T" && pixi run --frozen -e pyforge-scribe python -m pytest "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py::test_agents_md_points_once_at_the_on_trigger_index" -q -p no:cacheprovider > "$T/43-1-ac18-red.txt" 2>&1; test $? -eq 1 && grep -q 'docs/reference/agents-md-on-trigger.md is missing' "$T/43-1-ac18-red.txt"
  ```

  Expected after the cut: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py::test_agents_md_points_once_at_the_on_trigger_index" -q -p no:cacheprovider
  ```

  The twelve relocated pitfalls each sit under a `### ` heading of the page's § *Known pitfalls*, and the index names each (third look, Low: the test checked `## ` sections only). Expected: exit 0.

  ```bash
  python3 -c 'import re,sys; t=open(sys.argv[1]).read(); idx=t.split("\n## Index",1)[1].split("\n## ",1)[0]; kp=t.split("\n## Known pitfalls",1)[1].split("\n## ",1)[0]; h=re.findall(r"^### (.+)$",kp,re.M); sys.exit(0 if len(h)==12 and all(x.strip() in idx for x in h) else 1)' docs/reference/agents-md-on-trigger.md
  ```

  The root table holds exactly ten data rows: the nine `When` cells of `AGENTS.md` at the branch's merge-base with `origin/main`, unchanged, and one row that names the page (fourth look, Medium: dropping a kept row was the cheapest way under the cap, and nothing checked it). The base is the merge-base, not a fixed commit (the seventh look at `a68f8a10f1`, a Low): `main` is merged into the branch before doctor 78.1's first commit, and the rows the cut keeps are the ones the branch starts from. On 2026-11-30 the nine `When` cells at `61a9c63eeb` and at `origin/main` (`d8c461bffe`) were the same. The command was run on 2026-11-30 against today's file (exit 1, nine rows) and three edited copies of it: one pointer row added (exit 0), then a kept row dropped, a kept `When` cell reworded, or a second pointer row (each exit 1). Expected: exit 0.

  ```bash
  python3 -c 'import subprocess,sys; rows=lambda t: [l for l in t.split("\n## Read on trigger",1)[1].split("\n## ",1)[0].split("<!-- SKF:BEGIN",1)[0].splitlines() if l.startswith("|")][2:]; when=lambda r: r.split("|")[1].strip(); mb=subprocess.run(["git","merge-base","origin/main","HEAD"],capture_output=True,text=True,check=True).stdout.strip(); base=rows(subprocess.run(["git","show",mb+":AGENTS.md"],capture_output=True,text=True,check=True).stdout); now=rows(open(sys.argv[1]).read()); ptr=[r for r in now if "docs/reference/agents-md-on-trigger.md" in r]; sys.exit(0 if len(base)==9 and len(now)==10 and len(ptr)==1 and sorted(when(r) for r in now if r not in ptr)==sorted(when(r) for r in base) else 1)' AGENTS.md
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe SCRIBE-CAP-27 and SCRIBE-CAP-29 (each amended 2026-11-30); SCRIBE-CAP-30 and SCRIBE-CAP-32 realized; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-30 entry (Phase 3 of "the rulings and the lessons reach every harness").
- Rulings: D6 (about 10 KiB, under 200 lines, 16 KiB cap), D21, D30 as amended by D37, D31, D32 (the SKF index stays at the root; about 10 KiB is a target, not a gate), D39 (the SKF re-export keeps the depth-1 station links), D46 (SCRIBE-CAP-27 and SCRIBE-CAP-29 stay `shipped`, each 2026-11-30 clause tagged `(unbuilt; Story 43.n)`), D47 (the re-review's fixes), D48 ("One index pointer row"), worded by D52 (the third look, T5: the root's Read-on-trigger table keeps its nine rows, the test-pinned estate-catalog row among them, plus one pointer row to the on-trigger doc's index), D53 (one render of the SPEC.md text the third look's fixes move; this Story's fixes move none), D57 (Cursor's re-verification leaves 158.1 for steward 158.7, its own later PR; 158.1 stays a Dep, re-verifying Claude only), D59 (one render of the SPEC.md text the fourth look's fixes move; this Story's fixes move none), and the planner's call of 2026-11-30 (§ Session guardrails types no rule count and points at `session_denials`), recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 12). The 16,128-byte stop-and-ask line and its 256-byte reserve are this Story's own planning rule (the third look's margin Medium, under D48's "43.1 keeps its stop-and-ask rule"), not a section-1 row; the blocked steward Stories may spend the reserve up to D6's 16,384 bytes (the fourth look, F5), a bound a cap ruling for this cut never lowers (the fifth look, Medium). D60 to D62 (the fifth look's rulings) touch no scribe Story; this Story's fifth-look fixes move no SPEC.md text.
- Epic: Epic 43, minted with this story.
- Ledger key: `43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap`.
- Landing: one branch and one PR for the ready Phase 3 Stories (ruling D30 as amended by D37: steward 158.3, 158.4 and 158.5 and marshal 136.3 each land later in their own PR). Inside the PR, the `AGENTS.md` edits land in this order: steward 157.3, 157.4, 158.1, 158.2 and 158.6, then scribe 43.3, 43.2, this cut, and 43.4; doctor 78.2's and 78.3's SKF-line edits land before 43.3, and so before 43.1's cut (doctor's phrasing).
- Co-governors: `spec-pyforge-marshal` (`scripts/governance_currency_check.py`), `spec-pyforge-doctor` (`docs/MAP.md`), `spec-pyforge-steward` (`.github/workflows/pyforge-station-tests.yml`), `spec-pyforge-unifying-strategy` (the parity module and the eight `context-snippet.md` files), and every Spec `spec-surface-check` names for `pixi.toml`, `docs/how-to/pixi-tasks.md` and `.claude/skills/.export-manifest.json`; each gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4). Ruling D32 (2026-11-30, "Keep SKF index") settles the SKF question: the block stays at the root, the root lands near 13.5 KB under the 16 KiB cap, and AC3 bounds it with the block present.
- 2026-11-30: the Fable review of the Phase 3 chain (`5018d3cb6f`), fixes applied with the operator's rulings D37 and D39 of that day. B1: Deps and the hand order now name doctor 78.2 and 78.3, steward 157.3, 157.4, 158.1, 158.2 and 158.6, and scribe 43.3 and 43.2; the blocked 158.3 to 158.5 land later onto the cut file (D37). B9: step 6b and AC14 keep Story 42.3's mutation red-capable under 16 KiB. B10: the budget is re-estimated at about 16,200 bytes; AC3 no longer gates at 14,336 bytes (D32 makes 10 KiB a target, so 16,384 is the only gate); the draft is measured and recorded before `ready-for-dev`; the house-style gotchas cap is the named lever. B11: step 7 and AC15 put the new page in CI's scribe trigger list. C13: the SKF re-export's `.claude/skills/.export-manifest.json` joins the surface. C14: the table keeps the phrases `test_cutover_wording.py` and `test_navigation_owner.py` read, and Story 43.2's card line. C17: AC1 names its test and greps its failure text. D items: the `governance-currency` task description and `docs/how-to/pixi-tasks.md` follow the new page (AC16); ACs run `--frozen`; the live suite starts PostgreSQL first. D39: AC17 holds Story 43.3's depth-1 links across the SKF re-export.
- 2026-11-30: the re-review of the fix commit (`ee376d331d`), fixes applied under the operator's rulings D46 and D47 of that day. M1: the Read-on-trigger table was drafted at the terse width in a scratch copy and measured. With one observable-trigger row per relocated section it measures 3,663 to 4,437 bytes, not the 2,300 estimated. The root then sums to about 17,500 to 18,300 bytes, over the cap. The Spec now says plainly that no honest cut found fits under 16,384 bytes with a row per trigger. It keeps the stop-and-ask rule and lists the three levers with their measured costs. No saving is assumed. M3: step 2b gives each half of § Session guardrails one post-cut home. The blocked steward Stories edit a harness's status line at the root, and prose in the on-trigger doc under a `spec-pyforge-scribe` co-governor line. M4: the surface names the snippets by the tracked version-directory glob `.claude/skills/pyforge-*/*/pyforge-*/context-snippet.md`, not the `active` link path, so marshal's surface gate (`MRS-GATE-007`) passes a dispatched 43.1. M2: the table pins each phrase of Story 43.2's per-clause `CARD_ANCHORS`. Lows: AC3 reads `AGENTS.md` at the commit that lands the cut, through `git show`, so a later D37 edit cannot red it; AC8 starts PostgreSQL first. D46: SCRIBE-CAP-27 and SCRIBE-CAP-29 keep `shipped`, and the clauses this Story builds read `(unbuilt; Story 43.1)` until it lands.
- 2026-11-30: operator ruling D48 ("One index pointer row") on the re-review's M1. Lever 1 is adopted: the root's `## Read on trigger` keeps its nine rows and gains one pointer row to the `## Index` of `docs/reference/agents-md-on-trigger.md`, whose rows carry each relocated section's trigger. Measured table 2,030 bytes; the root sums to 15,894 bytes, about 15.9 KB, about 490 under 16,384. The cost is stated: an agent must choose to open the index, and `best-practices.md` § Retrieval says such an index gets skipped. The stop-and-ask rule holds, since the margin sits within the estimates' error. § *The measured budget does not fit* becomes § *The ruled outcome: one index pointer row*; the table row, the Total, step 1, the Known-pitfalls row, the When and And lines, and the Binding follow; AC18 and its parity test `test_agents_md_points_once_at_the_on_trigger_index` hold the shape. D48 moves no CAP text: SCRIBE-CAP-27 says what left the root "is read on trigger from `docs/reference/agents-md-on-trigger.md`", and SCRIBE-CAP-29 that `AGENTS.md` names that doc in its Read-on-trigger table; both hold under one pointer row. The hand order now uses doctor's phrasing: doctor 78.2's and 78.3's SKF-line edits land before 43.3, and so before 43.1's cut.
- 2026-11-30: the third look at `61b3b08a40`, under the operator's rulings D52 and D53 of that day.
  - T5 and D52: D48's record now reads "nine rows plus one pointer row", which this Spec already implemented. The ruled-outcome heading, the Approach, step 1, the When and And lines, AC18's title and the Binding say so in those words.
  - Medium, the margin: terse drafts put § Behavioural guidelines at about 958 bytes and § How each harness at about 517, so their budgets are now 960 and 520, and the sum is 16,174. The blocked steward Stories add about 120 to 150 bytes of hook paths later. The cut keeps a 256-byte reserve, and 16,128 bytes is its stop-and-ask line, for the draft and for the final size. 16,384 stays the only cap the parity module holds.
  - Medium, the stop-and-ask check: AC3 now also asserts that the draft is at most 16,128 bytes, or that a `- cap ruling: D<n>` bullet was committed before the flip to `ready-for-dev`, and that the draft bullet was committed before that flip.
  - Medium, from 43.4: `test_agents_md_root_fits_the_d6_cap` stays, with its message.
  - Lows:
    - AC12 runs its file in `pyforge-ci`, as CI does, and then `pyforge-doctor-scripts-test`.
    - The SCRIBE-CAP-29 cite reads `SPEC.md:308-310`.
    - Pre-PR item 10 keeps the sub-bullet shape `_governance_currency_bullet` reads.
    - AC18 and its test check the twelve pitfall index rows.
    - Step 3 tells the `bmad-project-context` ledger to keep the six `CARD_ANCHORS` phrases inside § Policy verbatim.
    - The title drops "about 10 KiB"; the ledger key and the filename keep the minted slug, since a key is never re-derived after mint (doctor's `slugify_title`, Ruling 12).
  - No CAP text moves.
- 2026-11-30: the fourth look at `af667ccc03`, under the operator's rulings D57 and D59 of that day.
  - F5, the scribe side: 16,128 bytes binds this cut only, the draft and the final size. The 256-byte reserve is the blocked steward Stories' to spend: 158.3, 158.4 and 158.5 may take the root up to D6's 16,384 bytes, never past it, and carry their own check (the steward fixer aligns them). Under a cap ruling their reserve is 16,384 less the final size. The Approach, the Deps paragraph, the stop-and-ask section, the Always list and the Binding say so.
  - F5, the line budget: the table gains a Root lines column. It sums to about 197 of the 199 lines D6 allows, not "near 190". No line is reserved, since the blocked Stories lengthen existing status lines and add none. The first lever, if the draft passes 199 lines, is the blank line after each H2.
  - Medium, the stop-and-ask passed without proof:
    - The draft is kept as the tracked companion `43-1-agents-md-draft.txt` (now in the surface), and its bullet carries the companion's sha256. AC3 measures the companion as the parent of the `ready-for-dev` flip left it.
    - A cap ruling is a bullet naming D<n> and the bytes it allows, backed by a scribe memlog `(decision)` that says "cap ruling" and names both. A bare `D<n>` passes nothing.
    - AC18 and its test assert exactly ten data rows, with the nine `When` cells of `AGENTS.md` at `61a9c63eeb` unchanged.
    - Both commands were run on scratch cases on 2026-11-30: AC3 on ten repositories (two pass, eight fail as intended), AC18 on four copies of `AGENTS.md`.
  - Low: no section-1 row sets 16,128. The Binding and the stop-and-ask section name it as this Story's own planning rule, from the third look's margin Medium under D48.
  - D57: 158.1 stays a Dep and re-verifies Claude only. Steward 158.7, Cursor's re-verification, lands in its own later PR and is not a Dep; its surface names no `AGENTS.md`.
  - No CAP text and no AD moves (SCRIBE-CAP-27 holds 16,384 bytes and 200 lines; 16,128 and the row count are this Story's checks), so no memlog entry is written (the anti-churn rule of the round).
- 2026-11-30: the fifth look at `5719903647`, under the operator's rulings D60 to D62 of that day, none of which touches a scribe Story.
  - Medium, the cap ruling's reach: steward 158.3 to 158.5 AC8c capped the blocked Stories at a cap ruling's bytes, while this Spec gave them 16,384 bytes less the final size. One reading now holds: a cap ruling, like the 16,128-byte line, binds this cut only, and the blocked Stories' bound is D6's 16,384 bytes under any ruling. The Approach, the Deps paragraph, the stop-and-ask section, the Always list and the Binding say so. Steward's AC8c follows (its fixer drops the ruled-bytes branch).
  - Low, AC3's final check: it read only the SKF markers in the final file, and read the cap ruling from the live Spec and memlog. It now requires all four managed-block markers, and reads the final bullet, the ruling and its memlog decision as the commit that writes the final bullet left them. Run on nine scratch repositories on 2026-11-30 (`ac3_cases.py` in the planning scratch folder): it passes a final under the line, a ruled final whose ruling and decision land in the cut's commit, and a ruled draft whose ruling precedes the flip; it fails a final missing the `bmad:context` markers, a ruling written after the cut, a final over the line with no ruling, a final bullet that differs from the file, a ruling with no decision, and a final over the ruled bytes. HEAD's form passed the missing-marker and late-ruling cases.
  - No CAP text and no AD moves, so no memlog entry is written (the anti-churn rule).
- 2026-11-30: the seventh look at `a68f8a10f1`, under the operator's rulings D66 and D67 of that day, neither of which touches a scribe Story.
  - Low: AC18 read the nine kept `When` cells from `61a9c63eeb`, a fixed commit. It now reads them at `git merge-base origin/main HEAD`, so `main` merged in before doctor 78.1's first commit moves the base with it; step 1 and the Always list say the same. On 2026-11-30 the nine cells at `61a9c63eeb` and at `origin/main` (`d8c461bffe`) were the same. The new command was run that day: exit 1 on today's file (nine rows), exit 0 on a copy with one pointer row added, and exit 1 on that copy with a kept row dropped.
  - No CAP text and no AD moves, so no memlog entry is written (the anti-churn rule).
- 2026-12-02: the draft, on the scribe lane after 43.3 and 43.2 landed (`AGENTS.md` at `67f46e4e85`, 63,268 bytes). The companion `43-1-agents-md-draft.txt` cuts the prose per the table: each kept section is its one-line summary; the `bmad:context` block shown is the proposal the operator's `bmad-project-context` run settles, entry by entry (step 3); the SKF block shown keeps each skill's `root:`, `|IMPORTANT:` and `|gotchas:` lines, the gotchas capped at two items and 160 bytes, as the house style is to produce it through `skf-export-skill` (step 4); the Read-on-trigger table keeps its nine rows verbatim and adds the pointer row. The draft keeps every phrase the parity module, `test_cutover_wording.py`, `test_navigation_owner.py`, herald's dossier test, mason's SKF test and 43.2's 21 `CARD_ANCHORS` read (each checked against the draft), and the two Known pitfalls it keeps stay verbatim. It measures under the 16,128-byte stop-and-ask line, so no cap ruling is needed.
- root measured (draft): 14976 bytes, 183 lines, sha256 ae46ebac33607db8181c9ed9aeba037e733293bcbd3c775dcdc190fb7d3ce43e
- 2026-12-02: the cut. Ruling D81 (the operator, verbatim: "16,384 bytes (Recommended)") lets this cut land at up to 16,384 bytes; the draft (14,976) and the final size sit under 16,128, so no cap-ruling bullet is needed. Ruling D82 (verbatim: "One list, one yes (Recommended)"): the operator read `block-ledger.md` and the proposed `block.md` (56 entries, each retain, rewrite or relocate; nothing deleted) and answered, verbatim, "Approve all". The approved block is spliced between the `bmad:context` markers as `bmad-project-context`'s step 5 does, its provenance line naming `b3f8259faa`; nothing outside the markers changed with the splice. Step 4 ran `skf-export-skill` headless in multi-skill mode for the eight station skills with `--context-file AGENTS.md` and the house style `_bmad/custom/skf-snippet-format.md`: every snippet keeps line 1, its `|IMPORTANT:` line and a `|gotchas:` line of two items; no version had an evidence report with new gotchas, so each re-export carries its two chosen prior items once, marked `[CARRIED]`, as the skill's carry-forward rule says. The export rewrote only the eight active `context-snippet.md` files, their `last_exported` dates in `.export-manifest.json`, and the SKF block. Red first, each shown failing before its change: AC1 (63,268 bytes and 567 lines), AC18 (the page missing), AC12 (the page not governed) and AC14 (the first-read mutation, once the root fit in 16 KiB). After: the parity module passes (97), and AC2, AC4, AC5, AC7, AC12, AC13, AC15, AC17 and both AC18 commands exit 0; every station suite passes except the base's four `pyforge-marshal-test` failures and scribe's live `test_spec_not_behind_memlog` (memlog entries held for the end-of-PR render). AC6 and AC16 read generated pages (`docs/MAP.md`'s registry, `docs/how-to/pixi-tasks.md`), which are regenerated at the merge, not on the lane.
- root measured (final): 15032 bytes, 183 lines
- 2026-12-02: AC18's merge-base read fails closed in CI, now loudly skipped there. PR #2470's `scribe-live-test` CI
  job red `test_agents_md_points_once_at_the_on_trigger_index`: `git merge-base origin/main HEAD` exits 128, because CI
  checks a pull request out as its merge commit at depth 2 with no `origin/main` ref. `_kept_when_cells` now reads
  `refs/remotes/origin/main` by its full refname (marshal Story 62.1) and skips loudly when the checkout lacks it, as
  the testing kit's branch-diff guards do. The local full preflight, which `pyforge/preflight-full` requires, still
  runs the check. Red first in a `--depth 2 --single-branch` clone of the branch: the old test exits 1, the new one
  skips; in the worktree, 126 passed and none skipped.

## Criteria from v6 epics.md (Story 43.1)

As an agent on a harness that truncates `AGENTS.md`,
I want the root small enough for every harness to read whole,
So that no rule is cut off by a window I cannot see.

**Type:** docs • **Effort:** L • **Deps:** doctor 78.2, doctor 78.3, steward 157.3, 157.4, 158.1, 158.2, 158.6, 43.3, 43.2 • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 and SCRIBE-CAP-29 (each amended 2026-11-30); SCRIBE-CAP-30 and SCRIBE-CAP-32 realized; FR-16 (amended with SCRIBE-CAP-27); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `AGENTS.md`, `docs/reference/agents-md-on-trigger.md`, `docs/reference/agent-instruction-notes.md`, `docs/map.yaml`, `docs/MAP.md`, `scripts/governance_currency_check.py`, `tests/scripts/test_governance_currency_check.py`, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`, `_bmad/custom/skf-export-skill.toml`, `_bmad/custom/skf-snippet-format.md`, `.claude/skills/pyforge-*/*/pyforge-*/context-snippet.md` (the tracked version directories; re-review M4), `.claude/skills/.export-manifest.json`, `pixi.toml`, `docs/how-to/pixi-tasks.md`, `.github/workflows/pyforge-station-tests.yml`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/43-1-agents-md-draft.txt` (the measured draft; fourth look)
**Spec:** `planning-artifacts/specs/spec-43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap.md`
**Given** `AGENTS.md` is 61,856 bytes and 553 lines, its `bmad:context` block alone is 20,365 bytes and its SKF block 7,117 bytes, and Devin reads 16 KiB, Antigravity 24,000 bytes and Codex 32 KiB
**When** the measured draft is recorded before `ready-for-dev`, every other ready Phase 3 `AGENTS.md` edit has landed, the prose outside the managed blocks is cut by hand, the block is cut through `bmad-project-context` and the SKF block, kept at the root (D32), through `skf-export-skill`, every relocated section lands verbatim in `docs/reference/agents-md-on-trigger.md` behind a row of that doc's `## Index`, which one pointer row, added beside the root Read-on-trigger table's nine kept rows, names (ruling D48, worded by D52), and `governance-currency` reads that doc
**Then** the root is at most 16,384 bytes and under 200 lines, the parity module asserts it, with a mutation case for each clause, Story 42.3's first-read mutation still reds a clause pushed past the first 16,384 bytes, and the draft, kept as a tracked companion file, and the final size each sit at most 16,128 bytes or within an operator's cap ruling recorded in the Change Log and the scribe memlog, the draft recorded before `ready-for-dev`
**And** every H2 another file cites survives, the root's Read-on-trigger table holds exactly ten rows, its nine kept rows with their `When` cells unchanged and one more that names the on-trigger index, and that index names each relocated section and each of the twelve relocated pitfalls (D48, D52), § Session guardrails points at the roster's `session_denials` with no typed rule count, every station's tests that read `AGENTS.md` pass, and `governance-currency`, the docs map, the pixi-tasks page, steward's trigger-map test and spec-surface checks pass
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-16` (FR-16). Restored on the evidence of `archive-v6/epics.md` line 1837, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-27 and CAP-29 (each amended 2026-11-30); CAP-30 and CAP-32 realized; FR-16 (amended with CAP-27); no AD moves.
