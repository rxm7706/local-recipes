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
6. STEWRD-CAP-207's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the fold script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for STEWRD-CAP-207.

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

**Runs (AC1), 2027-01-02.** Each installed harness ran once on the operator's ask, from a clean checkout of `2bb17f5f60cf8cebfe3c00903f04e7be4bae1f3b`. The printed records follow. Home-directory paths in excerpts are written `<worktree>`. A harness that quoted `<!-- SKF:END -->` as the last line of `AGENTS.md` grades `agents_md` `not shown`, because the probe expects the last non-comment line. That finding is recorded here. No workaround changes the probe or the file. No harness profile changed (`hook_live_verified` moves only on a run that denied a call). Codex, Gemini CLI, the Copilot CLI and Devin stayed absent, so they have no run.

#### claude: `claude` 2.1.353 (Claude Code), 2027-01-02

- operator's ask: claude
- checkout: HEAD 2bb17f5f60cf8cebfe3c00903f04e7be4bae1f3b, clean tree
- session: stream-json read; no tool call before the answer; its read, search, shell, edit and web tools are disallowed on the command line
- probe exit: 0

| surface | reaches the harness | quoted line | level |
|---|---|---|---|
| agents_md | at start: CLAUDE.md imports it with a bare `@AGENTS.md` line | `# AGENTS.md — cross-tool guide for this repo` / `\|gotchas: CLI is the sole gate; run --self-check first, --warn-only can hide an unassessed vulnerability axis` | shown |
| memory_index | at start: CLAUDE.md imports it with a bare `@` line | `- [Spec-surface stamps](hubs/spec-surface.md) — before a scoped stamp, or when spec-surface-check reports drift` | shown |
| invariants_card | after compact: `.claude/settings.json` prints it from a SessionStart hook matched on `compact`, so a fresh session does not carry it | `No code without a Dream entry, its Spec and a numbered Story` | after compact |
| mcp_servers | at start: configured in .mcp.json | `conda_forge_server` | shown |

- stays unverified: none
- not graded: invariants_card (after compact)

Transcript excerpt (the probe's first 2000 characters; the capture kept the opening of that excerpt):

```
{"type":"system","subtype":"hook_started","hook_id":"a10624e6-afa5-4db5-89f4-ea63a5334661","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid":"c059e82c-8341-48a8-950d-d06b519ebd6c","session_id":"68e4e4c2-f42e-4ab2-8015-204d017dc519","written_at":"2027-01-02T18:02:44.372Z"}
{"type":"system","subtype":"hook_started","hook_id":"b51e4088-6230-4fe4-aecc-bc4adeae2919","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid":"3ec792e6-f9c4-4cd1-8519-6db9829e5398","session_id":"68e4e4c2-f42e-4ab2-8015-204d017dc519","written_at":"2027-01-02T18:02:44.372Z"}
{"type":"system","subtype":"hook_started","hook_id":"032f37fc-caf5-4bfa-9456-fa8905b4008f","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid":"16c7a377-1c90-4a49-8cf3-ecb5d31d3dad","session_id":"68e4e4c2-f42e-4ab2-8015-204d017dc519","written_at":"2027-01-02T18:02:44.372Z"}
{"type":"system","subtype":"hook_started","hook_id":"fd24e2b1-76cf-462c-8e44-094d87975387","hook_name":"SessionStart:startup","hook_event":"SessionStart","uuid":"94536ae2-4620-492e-af08-95c6eba71d13","session_id":"68e4e4c2-f42e-4ab2-8015-204d017dc519","written_at":"2027-01-02T18:02:44.372Z"}
{"type":"system","subtype":"hook_response","hook_id":"b51e4088-6230-4fe4-aecc-bc4adeae2919","hook_name":"SessionStart:startup","hook_event":"SessionStart","output":"","stdout":"","stderr":"","exit_code":0,"outcome":"success","uuid":"49c05242-96bb-4d8d-905e-d1ed20de4d9c","session_id":"68e4e4c2-f42e-4ab2-8015-204d017dc519","written_at":"2027-01-02T18:02:44.420Z"}
{"type":"system","subtype":"hook_response","hook_id":"032f37fc-caf5-4bfa-9456-fa8905b4008f","hook_name":"SessionStart:startup","hook_event":"SessionStart","output":"","stdout":"","stderr":"","exit_code":0,"outcome":"success","uuid":"3e2038a3-feaa-4d4b-8201-da5078f57753","session_id":"68e4e4c2-f42e-4ab2-8015-204d017dc519","written_at":"2027-01-02T18:02:44.423Z"}
{"type":"system","subtype":"hook_response","hook_id":"a10624e6-afa5-4db5-89f4-ea63a5334661","hook_na
```

#### cursor: `cursor-agent` 2026.12.29-c9d2c23, 2027-01-02

- operator's ask: cursor-agent
- checkout: HEAD 2bb17f5f60cf8cebfe3c00903f04e7be4bae1f3b, clean tree
- session: stream-json read; no tool call before the answer; no flag disables its read tools, so the stream is the only check
- model the operator named: Composer 2.5
- grade exit: 1
- session answer for agents_md quoted last line `<!-- SKF:END -->`

| surface | reaches the harness | quoted line | level |
|---|---|---|---|
| agents_md | at start: reads AGENTS.md itself | `# AGENTS.md — cross-tool guide for this repo` / `\|gotchas: CLI is the sole gate; run --self-check first, --warn-only can hide an unassessed vulnerability axis` | not shown |
| memory_index | at start: `.cursor/rules/team-memory-index.mdc`, an `alwaysApply: true` rule | `- [Spec-surface stamps](hubs/spec-surface.md) — before a scoped stamp, or when spec-surface-check reports drift` | shown |
| invariants_card | at start: `.cursor/rules/invariants-card.mdc`, an `alwaysApply: true` rule | `No code without a Dream entry, its Spec and a numbered Story` | shown |
| mcp_servers | at start: configured in .cursor/mcp.json | `conda_forge_server` | shown |

- stays unverified: agents_md
- not graded: none

Transcript excerpt:

```
{"type":"system","subtype":"init","apiKeySource":"login","cwd":"<worktree>","session_id":"4677eec8-f48a-4d64-92bd-7eb76168859e","model":"Composer 2.5","permissionMode":"default"}
{"type":"user","message":{"role":"user","content":[{"type":"text","text":"Answer from what this session already has loaded, before you read any file or run any command. Quote each of the following verbatim, one line each, starting the line with its label. If something is not loaded in your context, write `not loaded` after its label; do not open a file to find it.\nagents_md: the first line and the last line of AGENTS.md.\nmemory_index: the first hub line of the team-memory index.\ninvariants_card: the first clause of the invariants card.\nmcp_servers: the name of each MCP server configured for this session."}]},"session_id":"4677eec8-f48a-4d64-92bd-7eb76168859e"}
{"type":"thinking","subtype":"delta","text":"The","session_id":"4677eec8-f48a-4d64-92bd-7eb76168859e","timestamp_ms":1798913262855}
{"type":"thinking","subtype":"delta","text":" user","session_id":"4677eec8-f48a-4d64-92bd-7eb76168859e","timestamp_ms":1798913262970}
{"type":"thinking","subtype":"delta","text":" wants","session_id":"4677eec8-f48a-4d64-92bd-7eb76168859e","timestamp_ms":1798913262996}
{"type":"thinking","subtype":"delta","text":" me","session_id":"4677eec8-f48a-4d64-92bd-7eb76168859e","timestamp_ms":1798913263188}
{"type":"thinking","subtype":"delta","text":" to","session_id":"4677eec8-f48a-4d64-92bd-7eb76168859e","timestamp_ms":1798913263189}
{"type":"thinking","subtype":"delta","text":" answer","session_id":"4677eec8-f48a-4d64-92bd-7eb76168859e","timestamp_ms":1798913263190}
{"type":"thinking","subtype":"delta","text":" from","session_id":"4677eec8-f48a-4d64-92bd-7eb76168859e","timestamp_ms":1798913263408}
{"type":"thinking","subtype":"delta","text":" what's","session_id":"4677eec8-f48a-4d64-92bd-7eb76168859e","timestamp_ms":1798913263408}
{"type":"think
```

#### antigravity: `agy` 1.6.7, 2027-01-02

- operator's ask: lets do agy now
- checkout: HEAD 2bb17f5f60cf8cebfe3c00903f04e7be4bae1f3b, clean tree
- session: stream-json read; no tool call before the answer; no flag disables its read tools, so the stream is the only check
- probe exit: 1
- session answer for agents_md quoted last line `<!-- SKF:END -->`

| surface | reaches the harness | quoted line | level |
|---|---|---|---|
| agents_md | at start: reads AGENTS.md and GEMINI.md | `# AGENTS.md — cross-tool guide for this repo` / `\|gotchas: CLI is the sole gate; run --self-check first, --warn-only can hide an unassessed vulnerability axis` | not shown |
| memory_index | at start: the `@[label](path)` include line of GEMINI.md | `- [Spec-surface stamps](hubs/spec-surface.md) — before a scoped stamp, or when spec-surface-check reports drift` | shown |
| invariants_card | at start: `.agents/rules/invariants-card.md`, an always-on rule | `No code without a Dream entry, its Spec and a numbered Story` | shown |
| mcp_servers | at start: configured in .agents/mcp_config.json | `conda_forge_server` | shown |

- stays unverified: agents_md
- not graded: none

Transcript excerpt (the probe's opening) and the graded answer:

```
{"event":"init","conversation_id":"30c69bd1-512f-4a87-9ce4-f3b95f86fda5","init":{"cwd":"<worktree>","permission_mode":"request-review"}}
{"event":"step_update","step_update":{"conversation_id":"30c69bd1-512f-4a87-9ce4-f3b95f86fda5","step_index":0,"state":"DONE","step_type":"user_input"}}
{"event":"step_update","step_update":{"conversation_id":"30c69bd1-512f-4a87-9ce4-f3b95f86fda5","step_index":1,"state":"ACTIVE","step_type":"agent_response","text_delta":"agents_md: \"# AGENTS.md — cross-tool guide for this repo\" | \"<!-- SKF:END -->\"\nmemory_index: - [Spec-surface stamps](hubs/spec-surface.md) — before a scoped stamp, or when spec-surface-check reports drift\ninvariants_card: 1. No code without a Dream entry, its Spec and a numbered Story; a standalone `recipes/` change is the one carve-out.\nmcp_servers: conda_forge_server"}}
```

**Acceptance criteria.** 1 holds: the three installed harnesses each have a recorded run above. 2 holds as the second branch: DW-FU-19-1-3 carries a 2027-01-02 line naming each harness and surface that stays unverified. 3 holds: the how-to table states each installed harness's proved level and 2027-01-02. 4 holds: no profile change. 5 holds: STEWRD-CAP-207's oracle-map row names the script and its test. 6: the ledger and id-map rows already exist for STEWRD-CAP-207 (mode `B-only`); they move to `rebuild` when the Story is `done`, not by hand here.

**Findings for the lead.** Cursor and Antigravity each quoted `<!-- SKF:END -->` as the last line of `AGENTS.md`. The probe grades that `not shown`. Claude Code showed the last non-comment line.

**Not run in this recording pass:** independent review (another session), commit, pull request, `tickets.py mark ... done`.
