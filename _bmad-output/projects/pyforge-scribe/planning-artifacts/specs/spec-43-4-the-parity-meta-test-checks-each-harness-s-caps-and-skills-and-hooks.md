---
title: '43.4: the parity meta-test checks each harness''s caps and skills and hooks'
type: 'feature'
created: '2026-11-30'
status: 'draft'
story: 43-4-the-parity-meta-test-checks-each-harness-s-caps-and-skills-and-hooks
spec: spec-pyforge-scribe
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a meta-test that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py'
  - '_bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-43-4-the-parity-meta-test-checks-each-harness-s-caps-and-skills-and-hooks.md'
context:
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-pyforge-scribe/SPEC.md
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/epics.md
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

**Approach:** Red first. Each clause is a pure function over a file map with its own fixture trees, plus one live assertion. Each clause has a mutation case that breaks it and asserts exactly that clause is named (the shape of `first_read_gaps`, `:664-683`). The four clauses:

1. **`harness_window_breaks()`.** The rows are D6 (root `AGENTS.md` at most 16,384 bytes and under 200 lines; Story 43.1's test is folded in as this row), Devin, Antigravity and Codex.
   - Devin: every tracked `AGENTS.md` at most 16,384 bytes.
   - Antigravity: root `AGENTS.md`, `GEMINI.md` and each `.agents/rules/*.md` at most 24,000 bytes.
   - Codex: for each tracked `AGENTS.md`, the `AGENTS.md` files from the root down to its directory sum to at most 32,768 bytes.
   - Files under `archive/` and `tests/fixtures/` are out of scope.
   - Today: root 61,856 bytes, `src/shared/packages/pyforge-atlas/AGENTS.md` 9,250 bytes, so the atlas chain is 71,106. After 43.1 it is about 22,800.
2. **`skill_discovery_breaks()`.** Every name in `scripts/harness_projection.py`'s curated tuple (Story 43.3) reaches each of the six first-class harnesses through a directory that harness scans.
   - Claude: `.claude/skills`.
   - Antigravity and Codex: `.agents/skills` only.
   - Cursor, Copilot and Devin: both.
   - Each hit is a `SKILL.md` at depth 1 whose frontmatter `name` equals the directory name.
   - No `.github/skills`, `.cursor/skills`, `.codex/skills` or `.devin/skills` is tracked, so a curated name has one source in each harness.
3. **`hook_registration_breaks()`.** For each packaged marshal profile (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/*.toml`) with `hook_live_verified` set (`claude.toml:45`, `cursor.toml:46` today), the harness's own file must register `.claude/hooks/pre-shell.py` on its pre-tool deny event. One table in the test names each harness's file and event:
   - claude: `.claude/settings.json` `PreToolUse`;
   - cursor: `.cursor/hooks.json` `preToolUse` and `beforeShellExecution` (`01:81-99`);
   - antigravity: `.agents/hooks.json` `PreToolUse` (`01:310-315`);
   - codex: `.codex/hooks.json` `PreToolUse` (`01:449-460`);
   - copilot: `.github/hooks/*.json` `preToolUse` (`01:208-221`);
   - devin: `.devin/hooks.v1.json` `PreToolUse` (`01:388-394`);
   - gemini: `.gemini/settings.json` `BeforeTool` (`01:316-321`).

   A verified profile with no table row reds, so a new harness must add its row. An unverified profile asserts nothing: Stories 158.3, 158.4 and 158.5 are blocked (D31), and their records land with them.
4. **`shadow_file_breaks()`.** No tracked `AGENTS.override.md` (any directory), `AGENT.md`, `AGENTS.local.md`, `.agents/AGENTS.md`, `.agents/GEMINI.md` or `.windsurf/`, outside `archive/` and test fixtures. This beside the existing `RETIRED_PATHS` (`:630`).

Ledger key: `43-4-the-parity-meta-test-checks-each-harness-s-caps-and-skills-and-hooks`. Type / Effort / Deps: feature / M / 43.1, 43.3, 158.2 (`.agents/hooks.json`) and marshal 136.2 (the Antigravity profile's record). Flag: `flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-scribe CAP-27, amended 2026-11-30 (the success names each new clause and its mutation case); no AD moves.

## Boundaries & Constraints

**Always:**
- Every vendor number in the test cites its line in `harness-parity-research/01-harness-capability-matrix.md` in a comment, with the date it was read.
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
**When** it gains `harness_window_breaks`, `skill_discovery_breaks`, `hook_registration_breaks` and `shadow_file_breaks`, each with fixture trees, a live assertion and a mutation case per clause
**Then** it exits 1, naming the clause, for an `AGENTS.md` past a harness's window, a curated skill a first-class harness cannot reach, a live-verified harness whose file does not register the session hook, or a tracked shadow file
**And** it exits 0 on the live tree once 43.1, 43.3 and 158.2 have landed, and scribe's suites pass

- **AC1 — The windows hold.** Red first: exit 1 (Codex's chain is 71,106 bytes before 43.1). Expected after: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q -k harness_window
  ```

- **AC2 — Every curated skill reaches every harness.** Red first: exit 1. Expected after: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q -k skill_discovery
  ```

- **AC3 — Every live-verified harness registers the hook.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q -k hook_registration
  ```

- **AC4 — No file shadows `AGENTS.md`.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q -k shadow_file
  ```

- **AC5 — The whole module passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q
  ```

- **AC6 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-test
  ```

- **AC7 — Scribe's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-scribe pyforge-scribe-live-test
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-scribe CAP-27 (amended 2026-11-30); no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-29 entry (its Phase 3 clause on the parity meta-test) and the 2026-11-30 entry.
- Rulings: D6, D8, D9, D21 and D31, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (section 6, Phase 3 item 21).
- Epic: Epic 43, minted with this story.
- Ledger key: `43-4-the-parity-meta-test-checks-each-harness-s-caps-and-skills-and-hooks`.
- Landing: one branch and one PR for all of Phase 3 (ruling D30); after 43.1.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5); `spec-pyforge-unifying-strategy` co-governs the parity module.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the Phase 3 planning commit from the station Dream's entries of 2026-11-29 and 2026-11-30 and the operator's rulings they name. Status `draft` until the Fable review passes it, then `ready-for-dev`. The ledger key starts at `backlog`; the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
