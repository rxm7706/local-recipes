---
title: "168.6: a live run per installed harness proves what it loads"
type: chore
ticket: 6
created: '2026-12-19'
status: built
story: 168-6-a-live-run-per-installed-harness-proves-what-it-loads
spec: spec-pyforge-steward
difficulty: 'medium'
flag-exempt: detector-or-gate   # the probe judges a harness transcript against the files the harness should have loaded; no runtime code path (roster list)
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "docs/how-to/configure-your-coding-agent.md", "docs/reference/agents-md-on-trigger.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/**", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md", "scripts/harness_live_probe.py", "tests/scripts/test_harness_live_probe.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md
  - docs/how-to/configure-your-coding-agent.md
  - docs/how-to/run-a-deferral-burn-down.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml
warnings: []
---

<intent-contract>

## Intent

**Problem:** Instruction loading has been live-verified for Claude Code only. DW-FU-19-1-3, in scribe's deferred-work ledger, has been open since 2026-09-19: Gemini, Cursor, Copilot and Devin have no recorded load. The invariants card's re-read after compaction is unverified on Cursor and Antigravity, and the 2026-12-19 audit marks most of the harness table documented, not run. Stories 168.1 to 168.5 and scribe's Epic 46 change what each harness loads and from where.

**Approach:** Operator ruling 2026-12-19 (ek), principle P1. For each harness whose binary is installed on the machine (today `claude`, `cursor-agent` and `agy`; `codex`, `gemini`, `devin` and the Copilot CLI when installed), one session in a clean checkout of the integration branch's head is asked to quote the first and last lines of AGENTS.md, the team-memory index's first hub line, the invariants card's first clause and its MCP server list, or the harness's own listing of loaded files shows them. Ruling (er): each run starts on the operator's explicit ask, one harness at a time, or the operator runs it. The transcript excerpt, the binary's version and the date go into the Result. A harness found not loading a surface is a finding for the lead, never fixed by a workaround in this Story. DW-FU-19-1-3 gets a dated resolution line citing path:line evidence (ruling (ep)), or a dated line naming each harness and surface that stays unverified. A harness profile gains a verification record only for what a run proved.

Ledger key: `168-6-a-live-run-per-installed-harness-proves-what-it-loads`. Type / Effort / Deps: chore / medium / Stories 168.1 to 168.5; scribe Story 46.5. Lane group: proof.

### Living CAP citations

- STEWRD-CAP-207 (this Story builds it).
- SCRIBE-CAP-27 and SCRIBE-CAP-42 (what each harness is meant to load).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Record each run's binary version and date beside its excerpt.
- Ask the operator before each harness run, and record the ask in the Result.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`.
- Never start another harness's session without the operator's explicit ask for that run.
- Never record a verification the run did not show; a profile's `hook_live_verified` changes only on a run that denied a call.

## Acceptance Criteria

1. The Result holds one run per installed harness, each naming the binary's version, the date and the quoted line of each surface (AGENTS.md, the team-memory index, the invariants card, the MCP server list), and the operator's ask for that run.
2. DW-FU-19-1-3 carries a dated resolution line citing path:line evidence, or a dated line naming each harness and surface that stays unverified; `pixi run --frozen -e pyforge-guild deferred-work-check` exits 0.
3. The harness table of `docs/how-to/configure-your-coding-agent.md` states, per harness, the level a run proved and its date; `docs-currency-check` exits 0.
4. Any harness-profile change is a verification record a run's excerpt supports; steward's live suite and marshal's suite exit 0.
5. STEWRD-CAP-207's row in `pyforge-steward/oracle-map.md` names the modules and tests that realize it, replacing the `none` row minted with this Story, or keeps `none` with its reason in Notes; `test_oracle_map.py` passes.
6. STEWRD-CAP-207's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the id-map script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for STEWRD-CAP-207.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-guild deferred-work-check` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild docs-currency-check` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` -- expected: exit 0

**Manual checks:**
- The lead reads each excerpt against its surface before the Story moves to `in-review`.

## Result

First-pass build, 2026-12-19 (operator ruling: build now; tests, reviews and the full pre-flight later). Status `built`; the live runs are not done, because each starts on the operator's explicit ask (ruling (er)) and no session of another harness started in this build.

**Built.** `scripts/harness_live_probe.py` holds what a session must quote (the first and last non-comment lines of `AGENTS.md`, the first hub line of `.claude/memory/MEMORY.md`, item 1 of `.agents/rules/invariants-card.md` up to its first `;`, each server name of `.agents/mcp/servers.toml`), the one prompt, the grade of a transcript and the record this section keeps. Default mode lists the installed binaries and starts nothing. `--run <harness> --operator-ask "<ask>"` is the only path that starts a session (claude, cursor and antigravity have a scripted print mode; the others are run by hand and graded with `--grade`). `tests/scripts/test_harness_live_probe.py` (15 tests) runs it with a stub launcher.

**Red then green.** `pixi run --frozen -e pyforge-steward pytest tests/scripts/test_harness_live_probe.py -q -p no:cacheprovider` before the script existed: exit 1 (FileNotFoundError, `scripts/harness_live_probe.py`); after it: exit 0, 15 passed. `deferred-work-check`: exit 0 after the DW-FU-19-1-3 edit.

**Machine, 2026-12-19.** Installed: `claude`, `cursor-agent`, `agy`. Absent: `codex`, `gemini`, `copilot`, `devin`.

**Runs (AC1): none recorded.** Each of the three installed harnesses needs the operator's ask, then `python scripts/harness_live_probe.py --run <claude|cursor|antigravity> --operator-ask "<the ask>"` from a clean checkout of the integration head, and the printed record pasted here with its binary version, date and excerpt. Until then every surface of every harness stays unverified: AGENTS.md, the team-memory index, the invariants card and the MCP server list. No harness profile changed (`hook_live_verified` moves only on a run that denied a call).

**Acceptance criteria.** 1 open (no run). 2 built as the second branch: DW-FU-19-1-3 carries a dated blocker line naming each harness and surface that stays unverified. 3 built: the table "What a live run proved, per harness" in `docs/how-to/configure-your-coding-agent.md` states each harness's level (none yet) and date (not yet run). 4 holds trivially (no profile change). 5 built: STEWRD-CAP-207's oracle-map row names the script and its test. 6: the ledger and id-map rows already exist for STEWRD-CAP-207 (mode `B-only`); they move to `rebuild` when the Story is `done`, not by hand here.

**Not run in this pass:** `pyforge-steward-live-test`, `capability-ledger-check`, the full `pr-preflight`, a `Surface reconcile` memlog line and a scoped stamp. The workflow path lists (`.github/workflows/pyforge-station-tests.yml`) and the station trigger map do not yet name the new script; the `tests/scripts` lane runs its test whole.
