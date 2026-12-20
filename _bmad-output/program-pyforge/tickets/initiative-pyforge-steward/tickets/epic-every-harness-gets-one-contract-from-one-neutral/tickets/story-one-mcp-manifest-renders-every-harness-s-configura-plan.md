---
title: "168.1: one MCP manifest renders every harness's configuration"
type: feature
ticket: 1
created: '2026-12-19'
status: done
story: 168-1-one-mcp-manifest-renders-every-harness-s-configuration
spec: spec-pyforge-steward
difficulty: 'medium'
flag-exempt: detector-or-gate   # a generator and the meta-test that judges its output; a gated generator leaves two sources of the configuration on different machines (roster list)
surface: [".agents/mcp/**", ".agents/mcp_config.json", ".cursor/mcp.json", ".gitignore", "scripts/mcp_manifest.py", "tests/scripts/test_mcp_manifest.py", "tests/scripts/**", "src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py", "src/shared/packages/pyforge-steward/tests/**", "pixi.toml", ".github/workflows/cfe-regression-net.yml", ".github/workflows/pyforge-station-tests.yml", ".agents/skills/conda-forge-expert/**", ".agents/skills/cf-atlas-legacy/**", "scripts/cap_citation_files.toml", "scripts/cfe_rebuild_guard_check.py", "scripts/mason_cfe_surface_check.py", "scripts/mcp_factory_stdio_translator.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/mcp/audit.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/atlas.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_cfe_commit.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/mcp/coverage.py", "src/shared/packages/pyforge-marshal/tests/**", "src/shared/packages/pyforge-mason/src/pyforge/mason/cfe.py", "src/shared/packages/pyforge-testing-kit/**", "tests/durations/pyforge-marshal.json", "docs/explanation/mcp-server-architecture.md", "docs/how-to/configure-your-coding-agent.md", "docs/how-to/antigravity-developer-startup.md", "docs/how-to/pixi-tasks.md", "docs/reference/agent-instruction-notes.md", "docs/reference/github-workflows.md", "docs/reference/library-llms-full.md", "docs/governance/machine-readiness.yaml", "docs/foundry/capability-ledger.yaml", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md
  - src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py
  - .cursor/mcp.json
  - .agents/mcp_config.json
  - .agents/mcp/conda_forge_server.py
  - .agents/mcp/mcp_call.py
  - scripts/harness_projection.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml
warnings: []
---

<intent-contract>

## Intent

**Problem:** Two harnesses read a hand-written MCP configuration, `.cursor/mcp.json` (Cursor) and `.agents/mcp_config.json` (Antigravity), each naming `pixi run --frozen -e cfe python .claude/tools/conda_forge_server.py`; Claude Code, VS Code Copilot chat and Gemini CLI have none checked in, and the server and its shell client `.claude/tools/mcp_call.py` live under a path only Claude Code's layout explains. Steward Story 158.1's meta-test, `test_tracked_mcp_configs.py`, holds each tracked file to one rule (rulings D10, D29 and D40): a configuration is tracked only when every harness that reads it has a live-verified MCP deny hook, and never with a per-tool filter in place of one. `.mcp.json` is read by Claude Code, the Copilot CLI and Devin, so it stays untracked until Stories 158.4 and 158.5 record their proofs, and marshal's `marshal init` renders a loop home's own untracked `.mcp.json`.

**Approach:** Operator ruling 2026-12-19 (ek), principle P1. A manifest, `.agents/mcp/servers.toml`, lists each server once: its name, command, arguments, environment and the harness rows that may read it. `scripts/mcp_manifest.py` renders each harness's file from it in the fields that harness documents (the field sets `test_tracked_mcp_configs.py` pins), with a check mode (exit 0 clean, 1 drift, 2 could not run) and a `--write` mode, the shape of `scripts/harness_projection.py`; it imports nothing from `pyforge`. It writes a file only where the 158.1 rule admits it, reading the harness-profile records the meta-test reads; each other target (`.mcp.json`, `.vscode/mcp.json`, the `mcpServers` entry of `.gemini/settings.json`) is reported `held`, naming the Story whose live proof would admit it. The conda-forge server and its shell client move by `git mv` to `.agents/mcp/`, `.gitignore` gains `!/.agents/mcp/`, and every reference outside the records that are never rewritten is re-pointed. `.claude/tools/gemini_server.py` is named by no generated file (ruling (er)) and stays where it is; its fate is the operator's question (Epic 168, Notes). A change to the conda-forge-expert skill's tree is its own commit under a `retro(cfe):` subject with the skill's CHANGELOG, as the team rule on that skill says.

Ledger key: `168-1-one-mcp-manifest-renders-every-harness-s-configuration`. Type / Effort / Deps: feature / medium / none. Lane group: deliver.

### Living CAP citations

- STEWRD-CAP-202 (this Story builds it).
- STEWRD-CAP-165 (every tracked MCP configuration holds to one rule from one table): its rule stays the judge of what is tracked.

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Render every tracked MCP file with the generator; never hand-edit a rendered file.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`.
- Never track `.mcp.json`, `.vscode/mcp.json` or a Gemini `mcpServers` entry while the 158.1 rule holds it; never add a per-tool filter to a configuration.
- Never name `gemini_server` in a generated configuration.

## Acceptance Criteria

1. `pixi run --frozen -e pyforge-guild python scripts/mcp_manifest.py` exits 0 on the tree; with a rendered file changed by hand it exits 1 naming the file; with the manifest missing it exits 2. Each case is a test in `tests/scripts/test_mcp_manifest.py`, shown failing before the script exists.
2. `.cursor/mcp.json` and `.agents/mcp_config.json` are byte-identical to what `python scripts/mcp_manifest.py --write` renders, and each names the conda-forge server at `.agents/mcp/conda_forge_server.py`.
3. The check mode's output names `.mcp.json`, `.vscode/mcp.json` and the Gemini entry as `held`, each with the Story that would admit it; `git ls-files .mcp.json .vscode/mcp.json` prints nothing, and `.gemini/settings.json` holds no `mcpServers` key.
4. `test_tracked_mcp_configs.py` gains a case that fails on a tracked harness file differing from a fresh render and a case that fails on a server a harness file names that the manifest lacks, each shown failing before the change; its existing cases still pass.
5. `git ls-files .claude/tools` prints nothing (ruling (et): the Gemini server left the repository under the archive rule), and `git grep -n -e '.claude/tools/conda_forge_server' -e '.claude/tools/mcp_call'` finds no line outside `archive/`, a memlog, a dated Dream entry, a plan at `done` and a dated command record or byte-for-byte former text (review of 2026-12-19, M1).
6. The server answers from its new path: `pixi run --frozen -e cfe python .agents/mcp/mcp_call.py` calling one read-only tool of the server exits 0 (the exact call recorded in the Result).
7. Steward's two suites, `test-ci-meta`, `governance-currency` and `detectors-ci` exit 0.
8. STEWRD-CAP-202's row in `pyforge-steward/oracle-map.md` names the modules and tests that realize it, replacing the `none` row minted with this Story, or keeps `none` with its reason in Notes; `test_oracle_map.py` passes.
9. STEWRD-CAP-202's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the fold script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for STEWRD-CAP-202.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-guild python scripts/mcp_manifest.py` -- expected: exit 0
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_mcp_manifest.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild test-ci-meta` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild detectors-ci` -- expected: exit 0

**Manual checks:**
- `pixi run --frozen -e pyforge-guild governance-currency`, `spec-surface-check`, `docs-currency-check` and `lint-types` each exit 0.
- `git diff origin/main...HEAD -- .mcp.json .vscode/mcp.json` prints nothing.

## Result

Built 2026-12-19 on `sr-168-1-mcp`, cut from the integration branch `shared-rules-2026-12-19` at `4588ba15bb`. Each verdict is read from its
exit code, the logs kept in the build's scratch folder. The status is `in-review`; the reviewer and the lead own what follows.

**What changed.** `.agents/mcp/servers.toml` lists the conda-forge server once; `scripts/mcp_manifest.py` (stdlib only, no `pyforge` import) renders
each harness's file from it in the fields that harness documents and reads the harness profiles' `hook_live_verified` records the 158.1 meta-test
reads. `.cursor/mcp.json` and `.agents/mcp_config.json` are its renders and name `.agents/mcp/conda_forge_server.py`; `.mcp.json`,
`.vscode/mcp.json` and the Gemini `mcpServers` entry are reported `held`, each with the Story that would admit it (Stories 158.4 and 158.5 for the first,
158.4 for the second, none yet for the third). The server and `mcp_call.py` moved by `git mv` to `.agents/mcp/` (`retro(cfe):` commit with the
skill's CHANGELOG), `.gitignore` gained `!/.agents/mcp/`, and every reference outside the records below is re-pointed: the skill's text and tests,
the CFE surface the guards share (the testing kit's `cfe_surface.py`, marshal's mirror, with `CFE_PRE_MOVE_FILES` so a reader of history still reads
the old name), doctor's atlas and factory sources, marshal's tool-surface coverage, the drift check's tool count, the machine-readiness probe, the CI
path filters, the docs, the generated pages (`docs-pixi-tasks`, `docs-github-workflows` re-run) and the planning store.

**Plan changes, by ruling.**

- Ruling (et) supersedes the Approach sentence and AC5's first clause on `gemini_server.py`: it left the repository under the archive rule, to
  `archive/.claude/tools/gemini_server.py`, with its credential test `test_gemini_server_auth.py` to
  `archive/.agents/skills/conda-forge-expert/tests/unit/` (a `retro(cfe):` commit with its own CHANGELOG note). `git ls-files .claude/tools` therefore
  prints nothing, not that file. The marshal initiative's surface no longer lists it. No generated file names it, and the manifest refuses a value that does.
- Ruling (es) supersedes "held, never rendered" for Claude Code's file: `python scripts/mcp_manifest.py --write-local` renders this clone's `.mcp.json` (kept
  untracked: `/.mcp.json` is ignored; an existing file the script did not render is kept unless `--force`), and a new `mcp-config` step at the end of
  `steward setup` runs it. The check still reports `.mcp.json` `held`. D10, D29 and D40 stand: `git ls-files .mcp.json .vscode/mcp.json` prints nothing.

**Found on the way, and fixed.**

- The server counted its data directory from its own file, so at the new depth it named `.agents/data/conda-forge-expert/cf_atlas.db`; it now asks
  `_paths.data_dir_or_cwd()`. Red first: `test_query_atlas_reads_the_one_data_directory`, 1 failed (`cf_atlas.db missing at` the `.agents/data/` path),
  exit 1; green with the other 55 tests of that module, exit 0. Its `SCRIPTS_DIR` now reaches `.agents/skills/` without the harness link, which is
  what deferral DW-steward-164-12-3 asked for (`.agents/mcp/conda_forge_server.py:21`); only its `location:` is re-pointed here, the ledger's owner closes it.
- `mcp_call.py` answered `{"error": "no response"}` for every tool, before the move too (checked against the old layout): the server answers a `tools/call`
  only after `notifications/initialized` and stops at end of input. Red first: `test_mcp_call_client.py`, 2 failed and 1 passed, exit 1; green, 3 passed,
  exit 0. A tool error (`isError`) now exits 1.
- The kit's, marshal's and the guards' definition of the CFE surface named the old path; the old path stays readable by history readers only.

**AC by AC.**

1. `pixi run --frozen -e pyforge-guild python scripts/mcp_manifest.py` exit 0 on the tree; exit 1 naming `.cursor/mcp.json` on a hand-changed copy; exit 2
   with the manifest missing (each a test, `tests/scripts/test_mcp_manifest.py`). Red first: `pixi run --frozen -e pyforge-ci python -m pytest
   tests/scripts/test_mcp_manifest.py -q` before the script existed, 28 failed and 1 passed (the one that holds already: no generated file names the Gemini server),
   exit 1, the exit-2 cases reading the script's own message because a missing script also exits 2; green after, 29 passed, exit 0.
2. The two files equal their render (the check compares bytes; both are rendered with `--write`).
3. The check prints `.mcp.json`, `.vscode/mcp.json` and `.gemini/settings.json (mcpServers)` as `held`; `git ls-files .mcp.json .vscode/mcp.json` prints
   nothing; `.gemini/settings.json` has no `mcpServers` key.
4. `test_tracked_mcp_configs.py` gained `test_a_tracked_config_differing_from_a_fresh_render_reds`,
   `test_a_tracked_config_naming_a_server_the_manifest_lacks_reds`, a positive control and a manifest-that-does-not-parse case, and its live-tree cases now
   hold the manifest and the new path. Red first: `PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts pixi run --frozen -e pyforge-steward python -m pytest
   src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py -q`, 6 failed and 9 passed, exit 1; green, 15 passed, exit 0.
5. `git ls-files .claude/tools` prints nothing (ruling (et)). `git grep -n -e '.claude/tools/conda_forge_server' -e '.claude/tools/mcp_call'` finds
   lines only in `archive/`, memlogs, two dated Dream entries, 36 plans at `done`, this plan, and what is left below. **Left, by judgment, for the lead:**
   (a) `.agents/skills/conda-forge-expert/CHANGELOG.md` and the version-history entries of `SKILL.md`, which are dated release records; (b) the four
   `archive-v6/` files; (c) the dated resolution and `verified:` lines of the four deferred-work ledgers; (d) `.agents/skills/cf-atlas-legacy/8.78.0/`,
   a compiled snapshot whose provenance map is pinned to its `source_commit`, and which already names the skill's pre-164.9 folder; (e) one recorded Cursor hook
   payload and one copied resolution-line fixture under the test fixtures; (f) `docs/foundry/capability-ledger.yaml`'s `cell:conda-forge-expert/mcp-server`
   `path:`, a ledger row the brief bars this lane from touching (a one-line patch is in the hand-back); (g) this plan's own account of the move; (h) three dated records that the first rewrite had changed and the review restored from the branch base (a command and its result in the PRD validation report and the 2026-06-07 sprint change proposal, a dated verification and the byte-for-byte former text of MASON-CAP-25 in mason's capabilities file).
6. `pixi run --frozen -e cfe python .agents/mcp/mcp_call.py validate_recipe '{"recipe_path": "recipes/2to3/recipe.yaml"}'` exit 0, answering
   `"passed": true` with `rattler_lint_ran: true`.
7. See the table below.
8. The CAP-202 row of `oracle-map.md` names `bootstrap.py` and six tests; `meta/test_oracle_map.py` passes (15 passed, exit 0).
9. Left for the lead, as the brief says: the ledger row by `pyforge steward cutover plan --append` and the id-map row by the fold script's `--append-row`.

**The gates (final tree).**

| Command | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-steward pyforge-steward-test` | 0 (2981 passed, 3 skipped; the concurrency segment 33 passed) |
| `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` | 1 (2424 passed, 4 skipped; the one failure is `meta/test_capability_ledger_live.py`, the fourteen `unmapped-capability` findings for the new capabilities, which are the lead's rows) |
| `pixi run --frozen -e pyforge-guild test-ci-meta` | 0 (8301 passed, 7 skipped) |
| `pixi run --frozen -e pyforge-guild detectors-ci` | 0 (chain-completeness advisory, 3 findings, as before) |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-guild governance-currency` | 0 |
| `pixi run --frozen -e pyforge-guild spec-surface-check` | 0 (after ten scoped stamps) |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 0 |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources ticket-trace --fail-unevaluable` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-lint --fail-unevaluable` | 0 |
| scribe's `tests/meta/test_spec_not_behind_memlog.py`, `-e pyforge-scribe` | 0 (34 passed) |

Also run and green: the CFE tests the move touched (111 passed, 13 skipped for a missing `cf_atlas.db`), the testing kit's surface and guard tests (82
passed), marshal's CFE-commit tests, doctor's atlas and factory source tests (127 passed) and `tests/scripts/test_mason_cfe_surface_check.py` with the
matcher test (35 passed). `pyforge steward cutover plan --check` was not run: it fails on the same fourteen capabilities until the lead's rows land.

**For the next lane.** `bootstrap.py`'s new code sits at the end of the module and `setup_steps` ends on a one-line change, so no line the steward skill's
provenance map cites moved; a lane that adds lines above them re-anchors the skill (`test_skf_steward_skill.py` names the anchor). The ten stamps appended a
line to seven memlogs and rewrote part of `scripts/.spec-surface-baseline.json`: merge with another lane by re-stamping, never by hand.

### Review round (2026-12-19)

The independent review returned CHANGES (one high, one medium, nine low). Each item below is one commit; the test came first and failed on the code it names.

- **H1, the shell client was a live route around the outward-submission denial.** With the handshake fixed, a Bash command running `mcp_call.py` could call `submit_pr`, whose `dry_run` defaults to false, and the hook sees no MCP call in it.
  `mcp_call.py` now refuses `submit_pr` and `prepare_submission_branch` unless the arguments carry `"dry_run": true` (the JSON value), and `migrate_to_v1` always, before any server starts: exit 2, the sanctioned form named, the tool name read lower-cased with `-` as `_` as the hook reads one.
  Red: 26 failed and 6 passed in `test_mcp_call_client.py` before the guard; green, 32 passed. (`retro(cfe):` commit with its CHANGELOG note.)
  The hook half is an operator patch kept outside the repository, with its tests, proven on a scratch copy of the tree: the unpatched copy fails 15 of the new cases in `test_pre_shell_hook.py` (a Bash command running the client with a submission tool is allowed), the patched copy passes the hook and denial-form suites (794 passed, 1 skipped). It extends `outward-package-submission` so a command running `mcp_call.py` is denied for a submission tool without a JSON-true `dry_run`, for `migrate_to_v1`, and for a tool operand it cannot read.
  This lane changed no hook, roster or settings file.
- **M1, dated records restored.** Three command records, one dated verification and one byte-for-byte former text are back as they stood at the branch base (the PRD validation report, the 2026-06-07 sprint change proposal, mason's capabilities file); AC5's exception list names "a dated command record or byte-for-byte former text", and the residue list above gains (h).
- **L2 and L3 recorded, not fixed:** two open steward deferrals, `DW-steward-168-1-review-2026-12-19-1` (a rendered `.mcp.json` goes stale for good once the manifest changes) and `-2` (`steward workspace start` renders none).
- **L4, stale `steward setup` help:** the verb's help line, `SetupDuty`'s docstring and the compiled skill's verb table (edited in place at its version; no line moves, so no citation moves) name the `.mcp.json` step; the generated cheat sheet is re-rendered. Red: `test_the_setup_verb_is_described_with_the_step_it_runs` and `test_the_skill_describes_setup_with_the_step_it_runs`, 2 failed; green with the steward skill, bootstrap and trigger-map modules, 104 passed.
- **L5, an unreadable rendered file:** `check`, `--write` and `--write-local` exit 2 naming the file and print no traceback (Python's own exit for one is 1, which reads as drift); `steward setup` counts exit 1 as drift only when the generator printed one of its `mcp-manifest:` lines, so `pixi run` in an unknown environment fails the step. Red: 4 failed (generator) and 1 failed (setup step); green, the generator's file (33 passed) and the step's tests.
- **L6, a hand-made `.mcp.json` link** is kept like any file the generator did not render; `--force` replaces the link, never its target; a directory still cannot run. Red: 2 failed; green with the whole file.
- **L7, the Gemini refusal** is case-folded and ignores `-`, `_` and spaces, in a server's name, command, arguments and environment. Red: 24 failed; green, 65 passed with the whole file.
- **L8, the client drains the server's error output** beside its standard output (the first 4,000 characters kept). Red: a server writing two million characters first waits out the 20-second watchdog (1 failed in 20.75 s); green, 34 passed. (`retro(cfe):` commit.)
- **L9, `mcp_call.py` is on the CFE surface** with the server (the testing kit, marshal's mirror, the two `cfe-regression-net` path filters, the generated workflows page and the durations file). Red: the kit's surface test, then `test_both_filters_fire_on_the_whole_cfe_surface`; green, 83 kit tests, 49 marshal, 74 steward trigger-map and net-path tests, 33 script tests.
- **L10, `DW-steward-164-12-3`** is closed `already fixed:` with path and line only (ruling (ep)): `.agents/mcp/conda_forge_server.py:21` names the real scripts folder from the repository root, and `:2165` takes the atlas path from the skill's resolver. `fixed:` was not used: its test-node rule asks for a hunk that a test reverts, and the move is a rename. `deferred-work-check` and `hunk-survival-check` exit 0.
- **Not touched, as ordered:** L1 (the dated documents rewritten path-only; AC5's list now says how to read them) and L11 (the manifest first landing in the Gemini retirement commit).

Six more scoped stamps (steward, mason, scribe, marshal's two Specs and the testing charter's), one for the unifying-strategy Spec and one for the doctor Spec (the two re-verified pages) record this round's paths on their memlogs.

Round-2 gates, final tree:

| Command | Exit |
| --- | --- |
| `python scripts/mcp_manifest.py` (`-e pyforge-guild`) | 0 |
| `-e pyforge-ci python -m pytest tests/scripts/test_mcp_manifest.py` | 0 |
| `-e pyforge-ci pyforge-doctor-scripts-test` (all of `tests/scripts`) | 0 |
| `-e pyforge-steward pyforge-steward-test` | 0 |
| `-e pyforge-steward pyforge-steward-live-test` | 1 (2425 passed, 4 skipped; the one failure is the fourteen `unmapped-capability` findings of `test_capability_ledger_live`) |
| `-e pyforge-guild test-ci-meta` | 0 |
| `-e pyforge-guild detectors-ci` | 0 (chain-completeness advisory, 3 findings, as before) |
| `-e pyforge-guild lint-types` | 0 |
| `-e pyforge-guild governance-currency` | 0 |
| `-e pyforge-guild docs-currency-check` | 0 |
| `-e pyforge-guild memlog-fidelity-check` | 0 |
| `-e pyforge-guild deferred-work-check` / `hunk-survival-check` | 0 / 0 |
| `-e pyforge-guild spec-surface-check` | 0 (after the stamps below) |
| `ticket-trace --fail-unevaluable` / `spec-lint --fail-unevaluable` | 0 / 0 |
| `-e pyforge-scribe` `test_spec_not_behind_memlog.py` | 0 |
| `-e cfe` the skill's client, atlas-guard, data-directory and consistency tests | 0 |

### Re-review round (2026-12-19)

The re-review passed with six notes. Before the merge the lead asked for the fixes instead of the deferral for L2 and for four of the notes; each is one commit, the test first where a test applies.

- **L2 fixed now.** `--write-local` records the sha256 of each `.mcp.json` it renders in `.mcp.json.sha256`, beside the file and ignored like it. A file whose digest still equals the record is the script's own, untouched render, so it is refreshed when the manifest moves; a file with no record, or one edited since, is kept as before; `--force` replaces either and records the new digest, a forced replacement of a hand-made link included.
  Red: 4 failed and 2 passed (the two that already held are the keep cases) before the change; green with the whole file. `DW-steward-168-1-review-2026-12-19-1` is closed `fixed:` in that commit, path and line only (ruling (ep)), naming its test nodes.
  `prove-row` for the row exits 0 (its first node fails without the fix and passes with it). `prove-row --per-hunk` first reported two hunks no node pinned, the symlink branch and the help text; a node each pins them now (two follow-up commits that re-cite the row). It still exits 1, and only for this reason: `scripts/mcp_manifest.py` was first written on this branch, so its first commit is a "preparatory" commit that is "not a pure add" to the row's location file. That holds for any `fixed:` row on code the same branch created, and `prove-rows --per-hunk` (the full preflight's blocking lane) reports the row the same way. The lead's choices: close the row with another verdict (`already fixed:`, as `DW-steward-164-12-3` was, or `obsolete:`), or drop the row, which this branch wrote and `main` does not hold.
- **N1.** `DW-steward-164-12-3`'s resolution now says `SCRIPTS_DIR`, still counted from the server's own file, resolves to the real folder with no link in the path.
- **N2.** AC5 reads: `git ls-files .claude/tools` prints nothing (ruling (et)).
- **N3.** `tests/scripts/test_mcp_call_holds_the_hooks_submission_set.py` reads the client and the hook as text and holds the client's `SUBMISSION_TOOLS` and `NEVER_FROM_HERE` equal to the hook's `_MCP_SUBMISSION_SHORT` and its always-denied name; the hook is read, never imported or changed. Planted copies show each kind of drift, and a scratch copy whose hook gained a tool turns the live test red (2 failed).
- **N5.** A run that cannot run writes nothing and reports nothing as written: `--write` and `--write-local` make the ending check first, so an unreadable tracked file stops them before the first render (exit 2, no `wrote:` line, no `.mcp.json`, no record).
- **Left as ordered:** N4 and N6 (notes on the review's own work and on the stamps' link path).

How-tos and the two "kept" messages now say what `--write-local` refreshes and what it keeps. Four more scoped stamps (herald, doctor, steward, marshal's core Spec) record this round's paths.

Re-review gates, final tree:

| Command | Exit |
| --- | --- |
| `python scripts/mcp_manifest.py` (`-e pyforge-guild`) | 0 |
| `-e pyforge-ci python -m pytest tests/scripts/test_mcp_manifest.py` | 0 (75 passed) |
| `-e pyforge-ci pyforge-doctor-scripts-test` (all of `tests/scripts`) | 0 |
| `-e pyforge-steward pyforge-steward-test` | 0 |
| `-e pyforge-steward pyforge-steward-live-test` | 1 (2425 passed, 4 skipped; the one failure is the fourteen `unmapped-capability` findings of `test_capability_ledger_live`) |
| `-e pyforge-guild test-ci-meta` | 0 |
| `-e pyforge-guild detectors-ci` | 0 (chain-completeness advisory, 3 findings, as before) |
| `-e pyforge-guild lint-types` / `governance-currency` / `memlog-fidelity-check` | 0 / 0 / 0 |
| `-e pyforge-guild docs-currency-check` | 0 |
| `-e pyforge-guild deferred-work-check` / `hunk-survival-check` | 0 / 0 |
| `-e pyforge-guild spec-surface-check` | 0 (after the stamps above) |
| `ticket-trace --fail-unevaluable` / `spec-lint --fail-unevaluable` | 0 / 0 |
| `prove-row DW-steward-168-1-review-2026-12-19-1 --station steward` | 0 |
| the same with `--per-hunk` | 1 (the preparatory commit, above) |
| `-e pyforge-scribe` `test_spec_not_behind_memlog.py` | 0 |
| `-e cfe` the skill's client, atlas-guard, data-directory and consistency tests | 0 |

**Lead's call on the L2 row (2026-12-19).** The re-review round fixed L2 in this branch, so the row `DW-steward-168-1-review-2026-12-19-1` that the first round opened for it was never deferred work: it is removed from steward's ledger rather than closed. A `fixed:` line could not pass `prove-rows --per-hunk`, because `scripts/mcp_manifest.py` was created on this same branch (its creating commit reads as a preparatory change, not a pure add). The fix and its tests are this Story's own; the row above names them for the record. `DW-steward-168-1-review-2026-12-19-2` (L3) stays open.
