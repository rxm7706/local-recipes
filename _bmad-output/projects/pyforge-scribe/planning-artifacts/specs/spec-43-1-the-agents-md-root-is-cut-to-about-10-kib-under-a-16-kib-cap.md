---
title: '43.1: the AGENTS.md root is cut to about 10 KiB under a 16 KiB cap'
type: 'docs'
created: '2026-11-30'
status: 'draft'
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
  - '.claude/skills/pyforge-atlas/active/pyforge-atlas/context-snippet.md'
  - '.claude/skills/pyforge-doctor/active/pyforge-doctor/context-snippet.md'
  - '.claude/skills/pyforge-herald/active/pyforge-herald/context-snippet.md'
  - '.claude/skills/pyforge-marshal/active/pyforge-marshal/context-snippet.md'
  - '.claude/skills/pyforge-mason/active/pyforge-mason/context-snippet.md'
  - '.claude/skills/pyforge-scribe/active/pyforge-scribe/context-snippet.md'
  - '.claude/skills/pyforge-steward/active/pyforge-steward/context-snippet.md'
  - '.claude/skills/pyforge-warden/active/pyforge-warden/context-snippet.md'
  - '.claude/skills/.export-manifest.json'
  - 'pixi.toml'
  - 'docs/how-to/pixi-tasks.md'
  - '.github/workflows/pyforge-station-tests.yml'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap.md'
context:
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/SPEC.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/epics.md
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

**Problem:** `AGENTS.md` is 61,856 bytes and 553 lines (`wc -c -l AGENTS.md`, 2026-11-30, at `61a9c63eeb`). Ruling D6 sets the root at about 10 KiB and under 200 lines, with a hard cap of 16 KiB in the parity meta-test. Ruling D32 (2026-11-30, "Keep SKF index") keeps the SKF index at the root, so the root lands near 13.5 KB: the 10 KiB figure is a target, not a gate. Story 42.3 only reordered it. Codex still stops adding files at 32 KiB, Antigravity truncates each file at 24,000 bytes and Devin at 16 KiB (`harness-parity-research/01-harness-capability-matrix.md:366`, `:433-436`, `:282-286`). Two managed blocks hold 44% of the file, and no hand edit may touch either:

- the `bmad:context` block (`AGENTS.md:61-136`, bytes 4,853 to 25,218): **20,365 bytes, 76 lines**. On its own it is 124% of the 16,384-byte cap. The cap cannot be met unless this block shrinks, and it moves only through `bmad-project-context`.
- the SKF block (`AGENTS.md:493-553`): **7,117 bytes, 61 lines**, written only by `skf-export-skill` (mason's `test_persona_consults_cfe.py:395-412`).

So 34,374 bytes are hand-editable prose. Even with all of it cut to nothing, the root would stay at 27,482 bytes.

**Approach:** Before `ready-for-dev` (review B10, 2026-11-30): draft the cut in a scratch copy of `AGENTS.md`, per the table below, and record its measured size in the Spec Change Log as a bullet of its own, `- root measured (draft): <bytes> bytes, <lines> lines` (AC3 reads it, and the final size the same way). The table's budgets are estimates; the review measured a realistic root of 15.5 to 17 KB. If the draft passes 16,384 bytes, stop and ask the operator before any edit; the levers are named in step 4. 16,384 bytes and 199 lines are the only gate (D6); about 10 KiB is a target (D32).

Red first: add `test_agents_md_root_fits_the_d6_cap` (at most 16,384 bytes and under 200 lines) to the parity module. Its failure message reads `AGENTS.md is <n> bytes and <m> lines; ruling D6 caps the root at 16384 bytes and 199 lines`. Show it fails on today's file (AC1). Then:

1. Create `docs/reference/agents-md-on-trigger.md`, with a `docs/map.yaml` row and the generated `docs/MAP.md` registry line. Each section that leaves the root lands there under its own heading, verbatim, behind a `## Read on trigger` row with an observable trigger (`best-practices.md:51`). An incident note goes to `docs/reference/agent-instruction-notes.md` § *Moved from AGENTS.md* instead (the AGENTS.md rule on incident notes).
2. Cut the prose outside the managed blocks by hand, per the table below. § Session guardrails drops its typed rule count ("Eighteen of this file's own rules", "these eighteen rules") and points at the roster's `session_denials` for the list, so a later id needs no `AGENTS.md` edit (the planner's call of 2026-11-30).
3. Run `bmad-project-context` (intent `refresh`, a block exists) with the operator. Its ledger relocates the lines the table names, each one approved (`SKILL.md:35`, `:85`). If the operator declines relocations and the block stays above about 4.3 KB, stop and ask: no hand edit crosses the markers.
4. Shrink the SKF block through `skf-export-skill`; it stays at the root (ruling D32). Set a house-style snippet in `_bmad/custom/skf-export-skill.toml` `snippet_format_path` (`customize.toml:82`), keeping the lines the scripts parse (`snippet-format.md:11`): line 1 with `root:`, the `|IMPORTANT:` line, and the `|gotchas:` label with its `[CARRIED]` marker. The kept lines measure about 5.0 KB today, 2,609 bytes of it the eight `|gotchas:` lines (review B10), which each skill's evidence report derives (`references/generate-snippet.md` § 3a). So the house style caps each `|gotchas:` line at two items and about 160 bytes, which brings the block to about 3,700. If a skill's gotchas resist the cap, its evidence report changes only through `skf-update-skill`: that skill's package files join this Story's surface, with a memlog line on the station Spec that governs them; past that, stop and ask. Then re-export the eight station skills in multi-skill mode, so the shared helper rebuilds the block and `.claude/skills/.export-manifest.json` (review C13). Moving the SKF index out of the root is not an option (D32). After the re-export, `python scripts/harness_projection.py` still exits 0: the export keeps the eight depth-1 `SKILL.md` links Story 43.3 tracks (ruling D39).
5. Add `docs/reference/agents-md-on-trigger.md` to `governance-currency`'s governed documents (`scripts/governance_currency_check.py:57-64`), so a path that left `AGENTS.md` is still checked. This is marshal's surface: a co-governor memlog line on `spec-pyforge-marshal`. The `governance-currency` task's description in `pixi.toml` (`[feature.guild-tasks.tasks.governance-currency]`) lists the governed documents, so it gains the page in the same commit, and `pixi run --frozen -e pyforge-guild docs-pixi-tasks` regenerates `docs/how-to/pixi-tasks.md`. A `pixi.toml` edit also runs `pixi run -e pyforge-steward pyforge steward estate reconcile` (AGENTS.md § Policy); a description changes no environment, so `environment.yaml` should not move.
6. Move the parity test `test_agents_md_claude_code_row_states_the_mod_version_and_the_pinned_mode` (`test_instruction_surface_parity.py:296-304`) to read the on-trigger doc's harness table, which moves with it.
   - 6b (review B9). Story 42.3's mutation `test_first_read_guard_names_each_clause_pushed_past_the_cut` (`:675-683`) moves a clause to the end of `AGENTS.md`. Once the root is under 16 KiB the end is still inside the first 16,384 bytes, so the guard reports nothing and the test is red for good. Red first on the cut file (AC14), then rewrite the mutation: remove the clause, append `FIRST_READ_BYTES` bytes of filler, then the clause, so the clause sits past the cut whatever the file's size.
7. Add each path the parity module now reads (`docs/reference/agents-md-on-trigger.md`) to `scribe_live_paths` and to the `on.pull_request.paths` and `on.push.paths` lists in `.github/workflows/pyforge-station-tests.yml` (review B11). Steward's `test_station_tests_trigger_map.py` derives the list; it must exit 0 (AC15). This is steward's surface: a co-governor memlog line on `spec-pyforge-steward`.

No new nested `AGENTS.md`: Antigravity reads none below the workspace (`01:282-283`) and Codex reads only the root-to-cwd chain (`01:433-435`), so loading is not verified for every harness (`best-practices.md:53`). A package-scoped rule stays at the root as one path-qualified line. No scoped-rule files either: each harness's format (`.cursor/rules`, `.agents/rules`, `.github/instructions`, `.devin/rules`, `.claude/rules`) would need its own copy.

Ledger key: `43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap`. Type / Effort / Deps: docs / L / doctor 78.2 and 78.3 (each re-exports the doctor skill, which moves the SKF block's doctor line), steward 157.3, 157.4, 158.1, 158.2 and 158.6, scribe 43.3 and 43.2. Every ready Phase 3 Story that edits `AGENTS.md` lands first, so this cut is the last `AGENTS.md` edit of the PR but 43.4 (review B1). The PR's one hand order: 157.3, 157.4, 158.1, 158.2, 158.6, then 43.3, 43.2, this cut, 43.4; doctor 78.2 and 78.3 land before this cut. The blocked steward Stories 158.3, 158.4 and 158.5 are not Deps: under ruling D37 each lands later in its own PR, onto the cut file. Each edits § Session guardrails at its post-cut home (the root's one status line per harness, or the moved list in the on-trigger doc), under the window test of Story 43.4. Flag: none (`spec-feature-flag-governance` Q1: documentation).

### Disposition, section by section (bytes measured 2026-11-30; budget estimated, re-estimated after the review of 2026-11-30)

A row that names a test keeps at the root what that test reads (review C14). Story 43.2's mapping test also pins each line the invariants card maps to, so those lines stay at the root too.

| Section today | Lines | Bytes | Managed | Disposition | Root budget | Moved text goes to |
|---|---|---|---|---|---|---|
| `# AGENTS.md` and opening line | 1-4 | 149 | no | stays | 150 | — |
| `## Dream-first workflow` | 5-60 | 4,704 | no | stays as six one-line items; heading kept (42.3 test) | 750 | on-trigger doc § Dream-first workflow (the 2026-09-12 and 2026-11-01 rulings, the addressing detail) |
| markers and provenance line | 61-63 | 298 | block | skill rewrites the provenance line | 300 | — |
| `## local-recipes (PyForge)` | 64-67 | 1,146 | block | orientation, three or four sentences; keeps the cutover phrases `test_cutover_wording.py:26-33` reads in the block: "Dream plus memlog", "`archive/**/.memlog.md`" and "a Frame is a pointer" (review C14) | 500 | on-trigger doc § Orientation |
| `## Policy` (with the ignore-marker pair) | 68-89 | 4,337 | block | one line per prohibition; line 73 goes (it repeats Dream-first item 1); the cutover clauses stay (`test_cutover_wording.py`) | 1,800 | on-trigger doc § Policy detail |
| `## Where things are` | 90-104 | 4,274 | block | pointers only; keeps `docs-site/src/content/dossier/dossier.yml` § A→B (herald `test_one_generator.py:147-149`) and `docs/reference/bmad-estate-llms-full.md` outside the table (`test_instruction_surface_parity.py:167`) | 600 | on-trigger doc § Where things are |
| `## Running and verifying` | 105-119 | 6,286 | block | keeps the merge-bar sentence verbatim and once (42.3 test), the session-default env, one preflight per machine | 900 | lint-types (line 111, 1,617 B), push and preflight scope (113, 1,122 B), env roster (114, 885 B), estate catalog (116, 424 B) → on-trigger doc |
| `## Known pitfalls` | 120-135 | 4,002 | block | keeps the two most general (`uv run` from the root; the `implementation-artifacts/` symlink) | 250 | the other twelve → on-trigger doc, one Read-on-trigger row per trigger |
| block end marker | 136-137 | 24 | block | stays | 24 | — |
| `## Behavioural guidelines (every harness)` | 138-171 | 2,866 | no | eight one-line principles, each bold (`test_instruction_surface_parity.py:314-339` needs at least 8); item 4 keeps the two clauses Story 43.2 adds for the card (the test fails before the fix; evidence read in this session) | 850 | item 3's rulings → on-trigger doc |
| `## Team memory — read at session start, every harness` | 172-206 | 2,626 | no | keeps the five tested phrases (`:225-240`) and one memory path | 450 | the five "entries every PR author hits" leave (their hubs index them) |
| `## How each harness loads this file` | 207-224 | 2,127 | no | one line naming `@AGENTS.md`, `context.fileName`, `chat.useAgentsMdFile`, `copilot-setup-steps.yml` (`:272-277`), and Story 43.2's line naming the invariants card and its mechanisms (43.2's parity test pins it) | 350 | the table → on-trigger doc; its Claude-row test moves with it |
| `## Session guardrails (enforced, not asserted)` | 225-266 | 3,822 | no | the hook, its one declared list (`docs/governance/guild-roster.json` `session_denials`) and one status line per harness; no typed rule count | 550 | the enumerated list and its prose → on-trigger doc |
| `## Trunk, worktrees, PRs (session path)` | 267-277 | 660 | no | stays, cut | 250 | — |
| `## Scribe recall (session path)` | 278-293 | 797 | no | two lines, keeping the four phrases `tests/unit/test_navigation_owner.py:17-20` reads outside the block: "Marshal `codegraph`", "`.codegraph/codegraph.db`", "owns symbol navigation" and "Do not use `scribe recall --mode code` for symbols" (review C14) | 300 | rest → on-trigger doc |
| `## Portability contract (why this stays framework-neutral)` | 294-313 | 1,237 | no | heading and one line | 120 | body → on-trigger doc |
| `## The tiers (do not cross them)` | 314-332 | 1,541 | no | four lines | 350 | — |
| `## Pre-PR Pre-flight Checklist & Station Invariants` | 333-436 | 9,146 | no | ten one-line items; item 10 keeps "so `detectors-ci` and" and "and a full-scope `pr-preflight` run" (`:543-625`); item 2 keeps the on-disk `TMPDIR` clause Story 43.2 adds for the card | 1,350 | each item's detail → on-trigger doc § Pre-PR item n |
| `## Dates, tags and versions (...)` | 437-468 | 2,321 | no | heading and two lines | 200 | table and rationale → on-trigger doc |
| `## Keeping the BMAD planning docs accurate` | 469-476 | 506 | no | heading and one line | 120 | — |
| `## Read on trigger` | 477-492 | 1,869 | no | one row per relocated section (about 20 new rows); keeps the estate-catalog row (`:140-169`) | 2,300 | — |
| SKF block | 493-553 | 7,117 | SKF | stays at the root (D32): compact snippets through `skf-export-skill`; the kept lines measure about 5.0 KB, and the house style's gotchas cap (step 4) brings them to about 3,700 | 3,700 | quick-start, api and key-types lines stay in each skill's `SKILL.md` |
| **Total** | **553** | **61,856** | | | **about 16,200** | |

The `bmad:context` block goes from 20,365 bytes to about 4,400. Ruling D32 estimated the root near 13.5 KB; the review of 2026-11-30 (B10) measured the kept SKF lines and the read-on-trigger rows, and these budgets now total about 16,200, about 200 bytes under the 16 KiB cap. That margin is too thin to trust an estimate, so the draft's measured size, recorded before `ready-for-dev`, decides. About 10 KiB stays a target, not a gate (D32).

Every H2 above stays as a heading. Tracked files cite them as "`AGENTS.md` § X" (`Policy` 62 times, `Pre-PR item` 22, `Behavioural guidelines` 15, `Running and verifying` 12; `git grep`, 2026-11-30), so no inbound link breaks.

### Living CAP citations

- spec-pyforge-scribe CAP-27, amended 2026-11-30 (the root fits every harness's window); CAP-29, amended 2026-11-30 (its harness table and Claude Code row are read on trigger from `docs/reference/agents-md-on-trigger.md`; SPEC.md:303-304 name `AGENTS.md`'s row today); CAP-30 and CAP-32 (the managed block states present truth and types no derived count), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Move text verbatim into `docs/reference/agents-md-on-trigger.md`; a reword happens only inside the root's one-line summary.
- Keep every H2 heading the table keeps; a heading that leaves needs every live inbound citation fixed in the same commit.
- Keep at the root everything the parity module and the station tests read, or move the test with the text (step 6). That includes the phrases `test_cutover_wording.py` and `test_navigation_owner.py` read, and every line Story 43.2's card maps to.
- Record the draft's measured size before `ready-for-dev`, and the final size before `done`; stop and ask if the draft passes 16,384 bytes.
- The operator is present for the `bmad-project-context` run and approves each ledger entry.
- Run every station's two suites before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never hand-edit inside the `bmad:context` markers or the SKF markers.
- Never edit `_bmad/skf/config.yaml` `ides`, and never move the SKF block out of the root (ruling D32; CAP-27's 2026-09-26 SKF end state holds).
- Never add a nested `AGENTS.md` for a rule that must apply before a session enters that directory.
- Never delete a line without one of the four grounds in `best-practices.md`; a relocation is not a deletion.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `AGENTS.md` is 61,856 bytes and 553 lines, its `bmad:context` block alone is 20,365 bytes and its SKF block 7,117 bytes, and Devin reads 16 KiB, Antigravity 24,000 bytes and Codex 32 KiB
**When** the measured draft is recorded before `ready-for-dev`, every other ready Phase 3 `AGENTS.md` edit has landed, the prose outside the managed blocks is cut by hand, the block is cut through `bmad-project-context` and the SKF block, kept at the root (D32), through `skf-export-skill`, every relocated section lands verbatim in `docs/reference/agents-md-on-trigger.md` behind a Read-on-trigger row, and `governance-currency` reads that doc
**Then** the root is at most 16,384 bytes and under 200 lines, the parity module asserts it, with a mutation case for each clause, and Story 42.3's first-read mutation still reds a clause pushed past the first 16,384 bytes
**And** every H2 another file cites survives, § Session guardrails points at the roster's `session_denials` with no typed rule count, every station's tests that read `AGENTS.md` pass, and `governance-currency`, the docs map, the pixi-tasks page, steward's trigger-map test and spec-surface checks pass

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

- **AC3 — The measured size is recorded, the SKF block present (ruling D32: about 10 KiB is a target, not a gate; review B10).** The Spec Change Log carries two bullets of their own: `- root measured (draft): <bytes> bytes, <lines> lines`, written before `ready-for-dev`, and `- root measured (final): <bytes> bytes, <lines> lines`, which equals the landed file. Expected: exit 0.

  ```bash
  python3 -c "import re,sys; b=open('AGENTS.md','rb').read(); t=open('_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap.md').read(); d=re.search(r'^- root measured \(draft\): \d+ bytes, \d+ lines$',t,re.M); f=re.search(r'^- root measured \(final\): (\d+) bytes, (\d+) lines$',t,re.M); sys.exit(0 if b'<!-- SKF:BEGIN' in b and b'<!-- SKF:END -->' in b and d and f and (int(f.group(1)),int(f.group(2)))==(len(b),b.count(b'\n')) else 1)"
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

- **AC8 — Every station suite that reads `AGENTS.md` passes** (atlas, doctor, herald, marshal, mason, scribe and steward read it). Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild pyforge-station-tests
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

- **AC12 — `governance-currency` governs the new page.** A test in `tests/scripts/test_governance_currency_check.py` asserts `docs/reference/agents-md-on-trigger.md` is in `governed_documents()` (red first), and the empty-root fixture at `:41-45` gains the page. Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_governance_currency_check.py -q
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

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe CAP-27 and CAP-29 (each amended 2026-11-30); CAP-30 and CAP-32 realized; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-30 entry (Phase 3 of "the rulings and the lessons reach every harness").
- Rulings: D6 (about 10 KiB, under 200 lines, 16 KiB cap), D21, D30 as amended by D37, D31, D32 (the SKF index stays at the root; about 10 KiB is a target, not a gate) and D39 (the SKF re-export keeps the depth-1 station links), and the planner's call of 2026-11-30 (§ Session guardrails types no rule count and points at `session_denials`), recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 12).
- Epic: Epic 43, minted with this story.
- Ledger key: `43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap`.
- Landing: one branch and one PR for the ready Phase 3 Stories (ruling D30 as amended by D37: steward 158.3, 158.4 and 158.5 and marshal 136.3 each land later in their own PR). Inside the PR, the `AGENTS.md` edits land in this order: steward 157.3, 157.4, 158.1, 158.2 and 158.6, then scribe 43.3, 43.2, this cut, and 43.4; doctor 78.2 and 78.3 land before this cut.
- Co-governors: `spec-pyforge-marshal` (`scripts/governance_currency_check.py`), `spec-pyforge-doctor` (`docs/MAP.md`), `spec-pyforge-steward` (`.github/workflows/pyforge-station-tests.yml`), `spec-pyforge-unifying-strategy` (the parity module and the eight `context-snippet.md` files), and every Spec `spec-surface-check` names for `pixi.toml`, `docs/how-to/pixi-tasks.md` and `.claude/skills/.export-manifest.json`; each gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4). Ruling D32 (2026-11-30, "Keep SKF index") settles the SKF question: the block stays at the root, the root lands near 13.5 KB under the 16 KiB cap, and AC3 bounds it with the block present.
- 2026-11-30: the Fable review of the Phase 3 chain (`5018d3cb6f`), fixes applied with the operator's rulings D37 and D39 of that day. B1: Deps and the hand order now name doctor 78.2 and 78.3, steward 157.3, 157.4, 158.1, 158.2 and 158.6, and scribe 43.3 and 43.2; the blocked 158.3 to 158.5 land later onto the cut file (D37). B9: step 6b and AC14 keep Story 42.3's mutation red-capable under 16 KiB. B10: the budget is re-estimated at about 16,200 bytes; AC3 no longer gates at 14,336 bytes (D32 makes 10 KiB a target, so 16,384 is the only gate); the draft is measured and recorded before `ready-for-dev`; the house-style gotchas cap is the named lever. B11: step 7 and AC15 put the new page in CI's scribe trigger list. C13: the SKF re-export's `.claude/skills/.export-manifest.json` joins the surface. C14: the table keeps the phrases `test_cutover_wording.py` and `test_navigation_owner.py` read, and Story 43.2's card line. C17: AC1 names its test and greps its failure text. D items: the `governance-currency` task description and `docs/how-to/pixi-tasks.md` follow the new page (AC16); ACs run `--frozen`; the live suite starts PostgreSQL first. D39: AC17 holds Story 43.3's depth-1 links across the SKF re-export.
