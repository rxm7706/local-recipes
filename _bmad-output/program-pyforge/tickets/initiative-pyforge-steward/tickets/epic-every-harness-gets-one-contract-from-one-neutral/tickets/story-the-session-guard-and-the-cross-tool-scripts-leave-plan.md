---
title: "168.5: the session guard and the cross-tool scripts leave the Claude folder for neutral paths"
type: chore
ticket: 5
created: '2026-12-19'
status: done
story: 168-5-the-session-guard-and-the-cross-tool-scripts-leave
spec: spec-pyforge-steward
difficulty: 'hard'
flag-exempt: detector-or-gate   # moves the session guard, a gate, with the command-line wrappers its harnesses call; a flag would leave the guard at two paths on different machines (roster list)
surface: [".agents/scripts/**", ".claude/scripts/conda-forge-expert/**", ".gitignore", "AGENTS.md", "pixi.toml", ".github/workflows/**", "tests/scripts/**", "tests/durations/**", ".agents/skills/conda-forge-expert/**", "src/shared/packages/**", "docs/how-to/**", "docs/reference/**", "docs/explanation/**", "docs/tutorials/**", "docs/foundry/**", "docs/governance/flag-inventory/**", "docs/governance/machine-readiness.yaml", "scripts/**", "recipes/django-lasuite/SUITENUMERIQUE_SUMMARY.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md
  - .agents/hooks/pre-shell.py
  - .claude/settings.json
  - .cursor/hooks.json
  - .agents/hooks.json
  - .agents/scripts/conda-forge-expert/README.md
  - docs/reference/agent-instruction-notes.md
  - .gitignore
warnings: []
---

<intent-contract>

## Intent

**Problem:** The guard that denies for Claude Code, Cursor and Antigravity is `.claude/hooks/pre-shell.py`; Antigravity reaches it as `python3 ../.claude/hooks/pre-shell.py`. The 64 conda-forge-expert command-line wrappers every harness calls live in `.claude/scripts/conda-forge-expert/`. Both are cross-tool and sit under a Claude-only path: 29 tracked files cite the guard's path and 58 the wrappers'. Story 168.4's patch adds a denial of any session edit to the guard and to the hook registrations, so moving them is the operator's act.

**Approach:** Operator rulings 2026-12-19 (ek), principle P1, and (el). The wrappers move by `git mv` to `.agents/scripts/conda-forge-expert/`, `.gitignore` gaining `!/.agents/scripts/`, with every pixi task, test, workflow path filter, skill file and document re-pointed; the move follows the conda-forge-expert skill's three-place rule and is its own commit under a `retro(cfe):` subject with the skill's CHANGELOG. The guard moves to `.agents/hooks/pre-shell.py` (`!/.agents/hooks/` in `.gitignore`) by a patch: the `git mv`, the three hook registrations (`.claude/settings.json`, `.cursor/hooks.json`, `.agents/hooks.json`), the roster lines that name the guard's path and the hook tests' path constants, verified on a scratch clone. Every other file naming the guard's path (AGENTS.md's Session guardrails section, the how-tos, marshal's harness profiles, doctor's writer-lock source, the parity tests) is re-pointed on the branch so that it reads true once the patch lands; the Story records the order. `.claude/` keeps Claude Code's own settings, its remote-session bootstrap, its skill links and its documentation copy; team memory has already moved (scribe Story 46.5).

Ledger key: `168-5-the-session-guard-and-the-cross-tool-scripts-leave`. Type / Effort / Deps: chore / hard / Stories 168.1 and 168.4; scribe Story 46.5. Lane group: layout.

### Living CAP citations

- STEWRD-CAP-206 (this Story builds it).
- STEWRD-CAP-202 (the MCP server has already left `.claude/tools/`, Story 168.1).
- SCRIBE-CAP-43 (team memory has already moved, scribe Story 46.5).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Move files with `git mv` so their history follows.
- Keep each harness's hook registration in the form that harness documents.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`.
- Never edit or move the guard, a settings file, a hook-registration file, the roster's denial rows or `tests/scripts/test_pre_shell_hook.py` in the branch: they change in the operator's patch.

## Acceptance Criteria

1. With the patch applied on a scratch clone, `git ls-files .claude | grep -v '^.claude/skills/'` lists no guard, hook script other than the remote-session bootstrap, command-line wrapper or MCP server file.
2. With the patch applied, each of `.claude/settings.json`, `.cursor/hooks.json` and `.agents/hooks.json` names `.agents/hooks/pre-shell.py`, and `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q` and `test_instruction_surface_parity.py` exit 0.
3. With the patch applied, `git grep -n -e '.claude/hooks/pre-shell' -e '.claude/scripts/conda-forge-expert'` finds no line outside `archive/`, a memlog, a dated Dream entry and a plan at `done`.
4. Each pixi task that ran a wrapper runs from its new path; the conda-forge-expert meta suite (`test-ci-meta`), `mason-cfe-surface-check` and `cfe-rebuild-guard-check` exit 0.
5. `git apply --check` of the patch on the branch head exits 0; steward's two suites, `governance-currency` and `detectors-ci` exit 0 on the scratch clone with the patch applied.
6. STEWRD-CAP-206's row in `pyforge-steward/oracle-map.md` names the modules and tests that realize it, replacing the `none` row minted with this Story, or keeps `none` with its reason in Notes; `test_oracle_map.py` passes.
7. STEWRD-CAP-206's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the id-map script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for STEWRD-CAP-206.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_pre_shell_hook.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild test-ci-meta` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild governance-currency` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild detectors-ci` -- expected: exit 0

**Manual checks:**
- Each command above runs on the scratch clone with the patch applied; the Result names each log.
- `spec-surface-check` and `docs-currency-check` exit 0 on the branch.

## Result

First-pass build, 2026-12-19 (operator ruling: build and merge now; tests, reviews and the full preflight later).

**Order.** (1) This branch: the wrappers `git mv`'d to `.agents/scripts/conda-forge-expert/` under a `retro(cfe):` commit with the skill's CHANGELOG line; then every consumer re-pointed (pixi tasks, workflow path filters, station packages and their tests, `scripts/`, how-tos and references, AGENTS.md, the living planning documents, the mason fake CFE root fixture), `.gitignore` gaining `!/.agents/scripts/` and `!/.agents/hooks/`. (2) The operator's patch, `168-5-guard-move.patch`: the guard's `git mv` to `.agents/hooks/pre-shell.py` with its own text, the three hook registrations (Antigravity's is now `python3 ../.agents/hooks/pre-shell.py`, run from `.agents/`), the roster's `session-guard-write` `paths` and the two lines that name the guard, and `tests/scripts/test_pre_shell_hook.py`'s path constants and folder cases. Apply it with `git apply` on this branch's head, then commit; the guard half of `tests/scripts/test_cross_tool_scripts_live_in_the_neutral_folder.py` skips until it has.

**Built.** AC 4 (task paths; the three suites named there not run), AC 5's `git apply --check` (exit 0), AC 6 (the oracle-map row names the meta-test). AC 1 to 3 hold once the patch lands, except the lines left on purpose: `archive/`, memlogs, dated Dream entries, plans at `done`, the history lines of both CHANGELOGs, `SKILL.md` and `MANIFEST.yaml`, team-memory records that name the old wrapper path, `.steward/estate-refresh/*.json`, the doctor chain fixture, the scribe infographic decks, the container tickets, `tickets.toml`, capabilities files, ledgers, retros and research. AC 7: the ledger and id-map rows for STEWRD-CAP-206 were already on the branch.

**Run.** The new meta-test, first half: 5 passed, 4 skipped, exit 0 (written green; not yet shown red against the unchanged tree). On a scratch clone with the patch applied: `tests/scripts/test_pre_shell_hook.py` 921 passed, exit 0; `test_instruction_surface_parity.py` 265 passed, exit 0; the new meta-test and `test_mcp_call_holds_the_hooks_submission_set.py` pass. Not run: `test-ci-meta`, `mason-cfe-surface-check`, `cfe-rebuild-guard-check`, steward's two suites, `governance-currency`, `detectors-ci`, `spec-surface-check`, `docs-currency-check`, the regeneration of `docs/how-to/pixi-tasks.md`, and the spec-surface stamps the touched governed paths will need.
