---
title: "46.5: team memory moves to a neutral home"
type: chore
ticket: 5
created: '2026-12-19'
status: done
story: 46-5-team-memory-moves-to-a-neutral-home
spec: spec-pyforge-scribe
difficulty: 'hard'
flag-exempt: docs-only   # a move of team-memory records with the paths that read them; a flag would split team memory between two homes on different machines (roster list)
surface: [".claude/memory/**", ".agents/memory/**", ".gitignore", "CLAUDE.md", "AGENTS.md", "GEMINI.md", ".github/copilot-instructions.md", ".github/instructions/**", ".cursor/rules/**", "scripts/**", "src/shared/packages/pyforge-scribe/**", ".agents/skills/pyforge-scribe/**", ".agents/skills/bmad-agent-scribe/**", ".agents/skills/conda-forge-expert/tests/meta/test_operator_liveness_instructions.py", ".github/workflows/pyforge-station-tests.yml", ".github/workflows/substrate-nightly.yml", "docs/how-to/**", "docs/reference/**", "docs/explanation/**", "docs/governance/flag-inventory/pyforge-scribe.md", "docs-site/src/content/dossier/dossier.yml", "pixi.toml", "src/platform/tests/test_warden_fleet_inventory.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md
  - .claude/memory/README.md
  - CLAUDE.md
  - AGENTS.md
  - .gitignore
  - scripts/harness_projection.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py
warnings: []
deferred:
  - summary: "The old memory path `.claude/memory/` stays in text that SCRIBE-CAP-43's success sentence does not except: dated sections of the PRD and architecture documents, dated research, retrospectives, deferred-work ledgers, the descriptions of finished tickets in `tickets.toml` files, and two quotes of the legacy spec in scribe's PRD."
    evidence: "2026-12-24, the second closure check of Epic 46 and the lead's search after it: `git grep -l '.claude/memory' -- . ':!archive'`. The standing text the check named was corrected on that date (the scribe and charter Dreams, scribe's PRD and architecture spine, MARSHL-CAP-49 and one marshal invariant). What is left describes its own day. The success sentence (`_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md:185`) excepts an archive, a dated Dream entry, a memlog, a plan at done and a dated deck, and no other record. Closes when the operator accepts these as records or the sentence names them."
    location: "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md:185"
    severity: low
---

<intent-contract>

## Intent

**Problem:** Team memory lives at `.claude/memory/`, a Claude-only path, while every harness is meant to read it. On 2026-12-19, 111 tracked files outside the archive, the planning store and the Dreams name that path (instruction files, skills, scribe's code and tests, workflows, documents), and 126 records name it among themselves.

**Approach:** Operator ruling 2026-12-19 (el). The records, hubs, index and README move by `git mv` to `.agents/memory/`, the plan's proposed home (Epic 46, Notes), and `.gitignore` gains `!/.agents/memory/`. Scribe's team-memory path is one declared constant that capture, recall, compile and promote read; the tests, the bare `@` import in `CLAUDE.md`, AGENTS.md's boot line (within its byte budget), the harness copies (re-rendered by Story 46.4's generator), the skills, the workflows' path filters and the documents are re-pointed. A dated deck, a versioned skill folder kept as history, a memlog, a dated Dream entry and a plan at `done` keep their text; the Result lists each such remainder. `archive/.claude/memory/` stays as written, and a record pruned after the move goes under `archive/.agents/memory/`, which the README's pruning section says. The operator's private pointer stubs keep their old target; re-pointing them is the lead's act.

Ledger key: `46-5-team-memory-moves-to-a-neutral-home`. Type / Effort / Deps: chore / hard / Stories 46.1 to 46.4. Lane group: layout.

### Living CAP citations

- SCRIBE-CAP-43 (this Story builds it).
- SCRIBE-CAP-36, SCRIBE-CAP-41 and SCRIBE-CAP-42 (the index, the currency test and the harness copies, which move with it).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree, and run `scribe capture` from it, never from the primary checkout; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Move with `git mv` so each record's history follows.
- Re-render every harness copy with the generator after the move.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`; never hand-edit `MEMORY.md` except to add a new hub's line.
- Never rewrite a record's text in the move beyond the paths it names.
- Never move `archive/.claude/memory/`.

## Acceptance Criteria

1. `git ls-files .claude/memory` prints nothing, and `git ls-files .agents/memory | wc -l` equals the count `git ls-files .claude/memory | wc -l` gave before the move.
2. `git grep -n '.claude/memory'` finds no line outside `archive/`, a memlog, a dated Dream entry, a plan at `done`, a dated deck and a versioned skill folder kept as history; the Result lists each remainder.
3. A test shows `scribe capture` writing under `.agents/memory/` from the primary checkout and from a linked worktree, and `scribe recall --mode memory` reading it.
4. `CLAUDE.md` holds the bare import `@.agents/memory/MEMORY.md`; `python scripts/harness_projection.py` exits 0.
5. `test_team_memory_index.py`, `test_team_memory_retired_names.py`, `test_team_memory_currency.py` and `test_instruction_surface_parity.py` pass; AGENTS.md stays within 16,384 bytes.
6. Scribe's two suites, `governance-currency`, `docs-currency-check` and `detectors-ci` exit 0.
7. SCRIBE-CAP-43's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the fold script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for SCRIBE-CAP-43.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild python scripts/harness_projection.py` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild governance-currency` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild docs-currency-check` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild detectors-ci` -- expected: exit 0

**Manual checks:**
- `spec-surface-check` exits 0 after the scoped stamps the touched surfaces need.
- A Claude Code session opened on the branch head lists the index among its loaded files (`/memory`).

## Result

First-pass build (operator ruling 2026-12-19: tests, reviews, full preflight and fixes later).

**Built**
- AC1: 422 tracked files under `.claude/memory` before the move; `git ls-files .claude/memory` prints nothing and `git ls-files .agents/memory | wc -l` prints 422 after `git mv` (the one record whose file name still carried the retired organisation name, `the-2736-ft-...`, took its hub link's name `the-2736-ft-...` in the same move so the index test holds).
- AC3: `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_home.py` shows `scribe capture` writing under `.agents/memory/` from a primary checkout and from a linked worktree, and `scribe recall --mode memory` reading it. It was not run red first against the unchanged tree (first-pass ruling); it passes now.
- AC4: `CLAUDE.md` holds the bare `@.agents/memory/MEMORY.md`; `python scripts/harness_projection.py --write` then `python scripts/harness_projection.py` exit 0.
- AC5: `test_team_memory_index.py`, `test_team_memory_retired_names.py`, `test_team_memory_currency.py`, `test_instruction_surface_parity.py` and the new test pass in one run (457 passed, exit 0); AGENTS.md is 15,944 bytes.
- The one declared constant is `TEAM_MEMORY_DIR` / `TEAM_MEMORY_ROOT` in `pyforge/scribe/models.py`; the CLI (capture, promote, graph compile, recall's compile) and the promotion pointer stub read it. `.gitignore` gains `!/.agents/memory/`; `pyforge-station-tests.yml` path filters gain `.agents/memory/**`.
- AC7: the SCRIBE-CAP-43 ledger and id-map rows already exist; `capability-ledger-check` exits 0.

**Not run, left for the later pass**
- AC6 (`pyforge-scribe-test`, `pyforge-scribe-live-test`, `governance-currency`, `docs-currency-check`, `detectors-ci`) and the manual checks.
- `scripts/.spec-surface-baseline.json`: the `README.md` key moved with the file, its sha is stale; a scoped stamp and the `Surface reconcile` line follow.
- The ledger row's `note` still reads "never built".

**Remainders that keep `.claude/memory`** (AC2)
- `archive/` (including `archive/.claude/memory/`, which stays as written; the one archived record whose file name carried the retired organisation name was renamed in place to `...-ot-ft-cdo-...` so a live record's citation resolves).
- `.memlog.md` files, plans at `done`, and the dated research, retro, PRD, brief and architecture documents under `_bmad-output/program-pyforge/`.
- Container tickets, `tickets.toml` files and `deferred-work-ledger.md` files there, which change only through `bmad-agent-po` with a memlog line first.
- `docs/dreams/*.md` (dated entries), `presentations/` (dated decks), the versioned skill folders `.agents/skills/pyforge-scribe/0.1.0` to `0.1.3` kept as history, and the operator record `.bmad-loop/operator/8-1-...json`.
