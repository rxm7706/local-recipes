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

**Approach:** Red first: add `test_agents_md_root_fits_the_d6_cap` (at most 16,384 bytes and under 200 lines) to the parity module, and show it fails on today's file. Then:

1. Create `docs/reference/agents-md-on-trigger.md`, with a `docs/map.yaml` row and the generated `docs/MAP.md` registry line. Each section that leaves the root lands there under its own heading, verbatim, behind a `## Read on trigger` row with an observable trigger (`best-practices.md:51`). An incident note goes to `docs/reference/agent-instruction-notes.md` § *Moved from AGENTS.md* instead (the AGENTS.md rule on incident notes).
2. Cut the prose outside the managed blocks by hand, per the table below. § Session guardrails drops its typed rule count ("Eighteen of this file's own rules", "these eighteen rules") and points at the roster's `session_denials` for the list, so a later id needs no `AGENTS.md` edit (the planner's call of 2026-11-30).
3. Run `bmad-project-context` (intent `refresh`, a block exists) with the operator. Its ledger relocates the lines the table names, each one approved (`SKILL.md:35`, `:85`). If the operator declines relocations and the block stays above about 4.3 KB, stop and ask: no hand edit crosses the markers.
4. Shrink the SKF block through `skf-export-skill`; it stays at the root (ruling D32). Set a house-style snippet in `_bmad/custom/skf-export-skill.toml` `snippet_format_path` (`customize.toml:82`), keeping the lines the scripts parse (`snippet-format.md:11`): line 1 with `root:`, the `|IMPORTANT:` line, and the `|gotchas:` label. Then re-export the eight station skills in multi-skill mode, so the shared helper rebuilds the block. Moving the SKF index out of the root is not an option (D32).
5. Add `docs/reference/agents-md-on-trigger.md` to `governance-currency`'s governed documents (`scripts/governance_currency_check.py:57-64`), so a path that left `AGENTS.md` is still checked. This is marshal's surface: a co-governor memlog line on `spec-pyforge-marshal`.
6. Move the parity test `test_agents_md_claude_code_row_states_the_mod_version_and_the_pinned_mode` (`test_instruction_surface_parity.py:296-304`) to read the on-trigger doc's harness table, which moves with it.

No new nested `AGENTS.md`: Antigravity reads none below the workspace (`01:282-283`) and Codex reads only the root-to-cwd chain (`01:433-435`), so loading is not verified for every harness (`best-practices.md:53`). A package-scoped rule stays at the root as one path-qualified line. No scoped-rule files either: each harness's format (`.cursor/rules`, `.agents/rules`, `.github/instructions`, `.devin/rules`, `.claude/rules`) would need its own copy.

Ledger key: `43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap`. Type / Effort / Deps: docs / L / 157.3, 157.4, 158.1, 158.2, 43.2 (every Phase 3 Story that edits `AGENTS.md` lands first; this cut is the last `AGENTS.md` edit in the PR). Flag: none (`spec-feature-flag-governance` Q1: documentation).

### Disposition, section by section (bytes measured 2026-11-30; budget estimated)

| Section today | Lines | Bytes | Managed | Disposition | Root budget | Moved text goes to |
|---|---|---|---|---|---|---|
| `# AGENTS.md` and opening line | 1-4 | 149 | no | stays | 150 | — |
| `## Dream-first workflow` | 5-60 | 4,704 | no | stays as six one-line items; heading kept (42.3 test) | 750 | on-trigger doc § Dream-first workflow (the 2026-09-12 and 2026-11-01 rulings, the addressing detail) |
| markers and provenance line | 61-63 | 298 | block | skill rewrites the provenance line | 300 | — |
| `## local-recipes (PyForge)` | 64-67 | 1,146 | block | orientation, three or four sentences | 400 | on-trigger doc § Orientation |
| `## Policy` (with the ignore-marker pair) | 68-89 | 4,337 | block | one line per prohibition; line 73 goes (it repeats Dream-first item 1); the cutover clauses stay (`test_cutover_wording.py`) | 1,800 | on-trigger doc § Policy detail |
| `## Where things are` | 90-104 | 4,274 | block | pointers only; keeps `docs-site/src/content/dossier/dossier.yml` § A→B (herald `test_one_generator.py:147-149`) and `docs/reference/bmad-estate-llms-full.md` outside the table (`test_instruction_surface_parity.py:167`) | 600 | on-trigger doc § Where things are |
| `## Running and verifying` | 105-119 | 6,286 | block | keeps the merge-bar sentence verbatim and once (42.3 test), the session-default env, one preflight per machine | 900 | lint-types (line 111, 1,617 B), push and preflight scope (113, 1,122 B), env roster (114, 885 B), estate catalog (116, 424 B) → on-trigger doc |
| `## Known pitfalls` | 120-135 | 4,002 | block | keeps the two most general (`uv run` from the root; the `implementation-artifacts/` symlink) | 250 | the other twelve → on-trigger doc, one Read-on-trigger row per trigger |
| block end marker | 136-137 | 24 | block | stays | 24 | — |
| `## Behavioural guidelines (every harness)` | 138-171 | 2,866 | no | eight one-line principles, each bold (`test_instruction_surface_parity.py:314-339` needs at least 8) | 750 | item 3's rulings → on-trigger doc |
| `## Team memory — read at session start, every harness` | 172-206 | 2,626 | no | keeps the five tested phrases (`:225-240`) and one memory path | 450 | the five "entries every PR author hits" leave (their hubs index them) |
| `## How each harness loads this file` | 207-224 | 2,127 | no | one line naming `@AGENTS.md`, `context.fileName`, `chat.useAgentsMdFile`, `copilot-setup-steps.yml` (`:272-277`) | 250 | the table → on-trigger doc; its Claude-row test moves with it |
| `## Session guardrails (enforced, not asserted)` | 225-266 | 3,822 | no | the hook, its one declared list (`docs/governance/guild-roster.json` `session_denials`) and one status line per harness; no typed rule count | 550 | the enumerated list and its prose → on-trigger doc |
| `## Trunk, worktrees, PRs (session path)` | 267-277 | 660 | no | stays, cut | 250 | — |
| `## Scribe recall (session path)` | 278-293 | 797 | no | two lines | 200 | rest → on-trigger doc |
| `## Portability contract (why this stays framework-neutral)` | 294-313 | 1,237 | no | heading and one line | 120 | body → on-trigger doc |
| `## The tiers (do not cross them)` | 314-332 | 1,541 | no | four lines | 350 | — |
| `## Pre-PR Pre-flight Checklist & Station Invariants` | 333-436 | 9,146 | no | ten one-line items; item 10 keeps "so `detectors-ci` and" and "and a full-scope `pr-preflight` run" (`:543-625`) | 1,300 | each item's detail → on-trigger doc § Pre-PR item n |
| `## Dates, tags and versions (...)` | 437-468 | 2,321 | no | heading and two lines | 200 | table and rationale → on-trigger doc |
| `## Keeping the BMAD planning docs accurate` | 469-476 | 506 | no | heading and one line | 120 | — |
| `## Read on trigger` | 477-492 | 1,869 | no | one row per relocated section; keeps the estate-catalog row (`:140-169`) | 1,600 | — |
| SKF block | 493-553 | 7,117 | SKF | stays at the root (D32): compact snippets through `skf-export-skill` | 2,200 | quick-start, api and key-types lines stay in each skill's `SKILL.md` |
| **Total** | **553** | **61,856** | | | **about 13,500** | |

The `bmad:context` block goes from 20,365 bytes to about 4,300. The root lands near 13.5 KB: under the 16 KiB cap, over "about 10 KiB", which ruling D32 makes a target, not a gate.

Every H2 above stays as a heading. Tracked files cite them as "`AGENTS.md` § X" (`Policy` 62 times, `Pre-PR item` 22, `Behavioural guidelines` 15, `Running and verifying` 12; `git grep`, 2026-11-30), so no inbound link breaks.

### Living CAP citations

- spec-pyforge-scribe CAP-27, amended 2026-11-30 (the root fits every harness's window); CAP-29, amended 2026-11-30 (its harness table and Claude Code row are read on trigger from `docs/reference/agents-md-on-trigger.md`; SPEC.md:303-304 name `AGENTS.md`'s row today); CAP-30 and CAP-32 (the managed block states present truth and types no derived count), realized with no text change; no AD moves.

## Boundaries & Constraints

**Always:**
- Move text verbatim into `docs/reference/agents-md-on-trigger.md`; a reword happens only inside the root's one-line summary.
- Keep every H2 heading the table keeps; a heading that leaves needs every live inbound citation fixed in the same commit.
- Keep at the root everything the parity module and the station tests read, or move the test with the text (step 6).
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
**When** the prose outside the managed blocks is cut by hand, the block is cut through `bmad-project-context` and the SKF block, kept at the root (D32), through `skf-export-skill`, every relocated section lands verbatim in `docs/reference/agents-md-on-trigger.md` behind a Read-on-trigger row, and `governance-currency` reads that doc
**Then** the root is at most 16,384 bytes and under 200 lines, and the parity module asserts it, with a mutation case for each clause
**And** every H2 another file cites survives, § Session guardrails points at the roster's `session_denials` with no typed rule count, every station's tests that read `AGENTS.md` pass, and `governance-currency`, the docs map and spec-surface checks pass

- **AC1 — The parity module holds the cap.** Red first: the new test exits 1 on today's file. Expected after: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC2 — The hard cap holds (D6).** Expected: exit 0.

  ```bash
  python3 -c "import sys; b=open('AGENTS.md','rb').read(); sys.exit(0 if len(b)<=16384 and b.count(b'\n')<200 else 1)"
  ```

- **AC3 — The budget holds with the SKF block at the root (ruling D32): at most 14,336 bytes.** Expected: exit 0.

  ```bash
  python3 -c "import sys; b=open('AGENTS.md','rb').read(); sys.exit(0 if b'<!-- SKF:BEGIN' in b and b'<!-- SKF:END -->' in b and len(b)<=14336 else 1)"
  ```

- **AC4 — Every cited heading survives.** Expected: exit 0.

  ```bash
  python3 -c "import re,sys; t=open('AGENTS.md').read(); h={x.strip() for x in re.findall(r'^## (.+)$',t,re.M)}; need=['Dream-first workflow (MANDATORY — every agent, every framework)','Policy','Where things are','Running and verifying','Known pitfalls','Behavioural guidelines (every harness)','Team memory — read at session start, every harness','How each harness loads this file','Session guardrails (enforced, not asserted)','Trunk, worktrees, PRs (session path)','Scribe recall (session path)','The tiers (do not cross them)','Pre-PR Pre-flight Checklist & Station Invariants','Read on trigger']; m=[n for n in need if n not in h]; print(m); sys.exit(1 if m else 0)"
  ```

- **AC5 — Every named path resolves, the moved text included.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild governance-currency
  ```

- **AC6 — The new page is mapped.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild docs-map-hygiene-check
  ```

- **AC7 — The SKF block stays well formed and names every station.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-mason python -m pytest src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py -q -k skf
  ```

- **AC8 — Every station suite that reads `AGENTS.md` passes** (atlas, doctor, herald, marshal, mason, scribe and steward read it). Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild pyforge-station-tests
  ```

- **AC9 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-test
  ```

- **AC10 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-live-test
  ```

- **AC11 — The surface is reconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC12 — `governance-currency` governs the new page.** A test in `tests/scripts/test_governance_currency_check.py` asserts `docs/reference/agents-md-on-trigger.md` is in `governed_documents()` (red first), and the empty-root fixture at `:41-45` gains the page. Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild python -m pytest tests/scripts/test_governance_currency_check.py -q
  ```

- **AC13 — § Session guardrails types no rule count and points at the roster.** Expected: exit 0.

  ```bash
  python3 -c "import re,sys; t=open('AGENTS.md').read(); s=t.split('## Session guardrails',1)[1].split('\n## ',1)[0]; bad=re.search(r'(?i)\b(\d+|eighteen|nineteen|twenty|twenty-\w+)\b[^.\n]{0,30}\brules\b', s); sys.exit(0 if 'session_denials' in s and not bad else 1)"
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe CAP-27 and CAP-29 (each amended 2026-11-30); CAP-30 and CAP-32 realized; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-30 entry (Phase 3 of "the rulings and the lessons reach every harness").
- Rulings: D6 (about 10 KiB, under 200 lines, 16 KiB cap), D21, D30, D31 and D32 (the SKF index stays at the root; about 10 KiB is a target, not a gate), and the planner's call of 2026-11-30 (§ Session guardrails types no rule count and points at `session_denials`), recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 12).
- Epic: Epic 43, minted with this story.
- Ledger key: `43-1-the-agents-md-root-is-cut-to-about-10-kib-under-a-16-kib-cap`.
- Landing: one branch and one PR for all of Phase 3 (ruling D30). Inside the PR, the `AGENTS.md` edits land in this order: 157.3, 157.4, 158.x, 43.2, then this cut; 43.4 follows it.
- Co-governors: `spec-pyforge-marshal` (`scripts/governance_currency_check.py`), `spec-pyforge-doctor` (`docs/MAP.md`), `spec-pyforge-unifying-strategy` (the parity module and the eight `context-snippet.md` files); each gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4). Ruling D32 (2026-11-30, "Keep SKF index") settles the SKF question: the block stays at the root, the root lands near 13.5 KB under the 16 KiB cap, and AC3 bounds it with the block present.
