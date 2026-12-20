---
title: '136.5: marshal merges its MCP entry into the tracked .mcp.json in a loop home'
type: bugfix
ticket: 5
created: '2026-11-30'
status: blocked
story: 136-5-marshal-merges-its-mcp-entry-into-the-tracked-mcp-json-in-a-loop-home
spec: spec-pyforge-marshal
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/refresh.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/vcs.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/'
  - 'src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py'
  - '.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/architecture/architecture-pyforge-marshal-2026-07-25/ARCHITECTURE-SPINE.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-5-marshal-merges-its-mcp-entry-into-the-tracked-mcp-json-in-a-loop-home.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-loop-homes-resolve-in-one-place-antigravity-and/tickets/story-marshal-completes-the-tracked-skill-links-in-a-l-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-session-hook-reaches-every-first-class-harne/tickets/story-the-session-hook-covers-the-copilot-cloud-agent-plan.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** A tracked root `.mcp.json` that lists `conda_forge_server` and not `marshal` is coming (the planner's call
of 2026-11-30: marshal's MCP server carries `marshal_preserve_push`, an outward push no hook gates). Ruling D40
(2026-11-30) puts it in steward Story 158.4: the Copilot CLI reads the root `.mcp.json`, so no tracked file lands until
Copilot's MCP denial is recorded. Marshal's project policy declares `[mcp_servers.marshal]`
(`marshal-policy.toml:1083`). Today `marshal init` renders `<home>/.mcp.json` only when the file is absent
(`cli/init.py:471-505`, the check at `:487-489`; AD-43's seed-not-overwrite), and `/.mcp.json` is ignored so the home
stays clean (Story 104.1, `.gitignore:36-40`). A loop home is a git worktree of this repository on `loop/<slug>`.
Reproduced on 2026-11-30 (git 2.53.0, in a scratch repository):
- the fast-forward that brings the tracked file in **silently overwrites the ignored rendered file**, so the
  `marshal` entry is gone;
- **`marshal init` then skips**, because the file exists;
- **`marshal preflight` reds with `MRS-PREFLIGHT-012`**: "MCP server 'marshal''s command None is not resolvable"
  (`cli/init.py:596-611`).

Writing the entry into the tracked file makes the home dirty (` M .mcp.json`). Then `marshal refresh` refuses the
home (`cli/refresh.py:273`, `MRS-REFRESH-003`), and so does `bmad-loop run`. With
`git update-index --skip-worktree .mcp.json` the home reads clean and `git add -A` stages nothing. But the next
`git merge --ff-only` that brings an upstream change to `.mcp.json` fails with "Your local changes to the following
files would be overwritten by merge" (exit 1). Clearing the flag and restoring the file first lets the fast-forward
through.

This was the `.mcp.json` half of Story 136.4 as minted; ruling D40 moved it here, blocked with 158.4.

**Blocked (rulings D31, D37 and D40).** This Story unblocks on every act that unblocks steward Story 158.4, which its
Intent names: the operator's Copilot cloud agent session, that session's environment and the Copilot CLI's install
and sign-in, and the recorded Devin answer 158.4 waits for (whether Devin reads the root `.mcp.json`; the re-review
of `ee376d331d`, M17 and a low finding), since the tracked file reaches every harness that reads it. This Story lands
in 158.4's PR, before 158.4's tracked `.mcp.json` or in its commit, once the operator unblocks 158.4. It does not land
in the Phase 3 PR (D37). Only the operator flips the ledger key from `blocked`.

**The comparison clause is rendered, tagged unbuilt.** The refresh rule below compares the merged file with HEAD's
tracked content plus the entries `init` recorded as merged (Fable review of `5018d3cb6f`, finding C11: comparing with
the servers the policy declares now would refuse a home forever after a policy change). MARSHL-CAP-133 read "equals the
tracked content plus the declared servers" (the re-review of `ee376d331d`, M6). Rulings D46 and D47 (2026-11-30)
approve the render that corrects it to "equals HEAD's tracked content plus the entries init recorded": MARSHL-CAP-133 keeps
`shipped` for its built part, and each clause its 2026-11-30 amendment added reads
`(unbuilt; Story 136.5, blocked)` until this Story lands (the memlog decision of that day).

**Approach (AD-43 amended, MARSHL-CAP-133 amended).** `_render_mcp_json` takes the `VcsPort`, and its behaviour depends on
the file:
- **Absent:** render, as today.
- **Present and untracked** (`VcsPort.tracked_paths_matching(home, ".mcp.json")` is empty), whether marshal's earlier
  render or an operator's hand edit: skip, as today.
- **Present and tracked:**
  1. Parse it. If it is malformed or has no `mcpServers` object, leave it and skip; preflight names it.
  2. Add each declared server it lacks. Never change or remove an entry already there.
  3. Write it atomically.
  4. Record the entries it added, where nothing can stage them and no `.gitignore` line is needed (for example the
     home's per-worktree git directory, beside the index that holds the flag).
  5. Set skip-worktree on `.mcp.json` in that home's own index (`VcsPort.set_skip_worktree`), and report `merged`.
  6. If nothing is missing, it is `skipped`, with no write.

Preflight reads the merged file as it reads a rendered one. When a declared server is absent from a present file, the
message names `marshal init <slug>` instead of "command None".

`marshal refresh` adds one rule to its fast-forward step. When `.mcp.json` carries skip-worktree, refresh reads it and
compares it, as parsed JSON, with HEAD's tracked content plus the entries `init` recorded.
- If they are equal, it clears the flag, restores the tracked file, fast-forwards, and re-merges, re-records and
  re-flags it against the servers the policy declares now.
- If they differ, that is a hand edit hidden by the flag. The home is refused with `MRS-REFRESH-003`, naming
  `.mcp.json`, and is left untouched.

`VcsPort` gains:
- `set_skip_worktree(worktree, rel)`;
- `clear_skip_worktree(worktree, rel)`;
- `is_skip_worktree(worktree, rel) -> bool`, read from `git ls-files -v`'s `S` tag;
- `restore_tracked(worktree, rel)`.

HEAD's content is read with the existing `file_text_at_ref` (`ports/vcs.py:495`).

**Live homes migrate with one `init` each.** The first refresh past 158.4's merge fast-forwards a home whose
`.mcp.json` was marshal's ignored render: git overwrites it with the tracked file, with no flag set, so refresh has
nothing to restore. Preflight then names `marshal init <slug>`, and that one run merges `marshal`, records it and sets
the flag (`test_init_merges_marshal_into_a_tracked_mcp_json_and_leaves_home_clean` starts from exactly that home). The
PR's description names the step for the operator.

**What a bmad-loop isolation worktree sees** (the planner's call of 2026-11-30, recorded here and in AD-43). bmad-loop
seeds configs into its run worktrees (`.gitignore:37-38`), but a run worktree checks out the tracked `.mcp.json`, which
lacks `marshal`, and no `marshal init` runs there. A session in it reaches marshal through the `marshal` CLI, not MCP.

**Tests first, shown red.** No new finding code and no new exit code.

Ledger key: `136-5-marshal-merges-its-mcp-entry-into-the-tracked-mcp-json-in-a-loop-home`, `blocked`. Type / Effort /
Deps: fix / M / none; it unblocks with steward Story 158.4 (blocked), which carries the tracked `.mcp.json`, depends
on this Story, and lands after it, or in its commit, in one PR (the re-review's M17: the two Stories no longer depend
on each other). Flag: none (`type: fix`, `spec-feature-flag-governance` Q1: it keeps a loop home working once the file
is tracked; a flag would keep the breakage reachable).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-133 (amended 2026-11-30: refresh restores and re-merges marshal's own merged `.mcp.json`
  around the fast-forward, comparing it with HEAD's tracked content plus the entries `init` recorded; each added clause
  reads `(unbuilt; Story 136.5, blocked)` until this Story lands, ruling D46), with FR-134 amended with it. MARSHL-CAP-1
  (FR-5, preflight) is realized with no text change. AD-43 is amended. No new CAP and no new FR.

## Boundaries & Constraints

**Always:**
- Leave every existing entry of a tracked `.mcp.json` as it is.
- Keep today's behaviour for an untracked `.mcp.json` (skipped, untouched).
- Keep the home clean: `git status --porcelain` is empty after `init` and after `refresh`.
- Re-point the marshal skill's citations of `cli/init.py`, `cli/refresh.py`, `ports/vcs.py` and `adapters/vcs_git.py`
  that move (`.claude/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md`).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `mkdir -p "$HOME/.cache/pyforge-preflight-tmp"` and `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`;
  never `PYFORGE_PREFLIGHT_SKIP=1` on the branch.
- At landing, append one memlog `decision` to `spec-pyforge-marshal` that drops MARSHL-CAP-133's
  `(unbuilt; Story 136.5, blocked)` tags, with its full new text, for the render (ruling D46).

**Never:**
- Never start this Story while its ledger key reads `blocked`, and never flip that key: the operator does.
- Never write `marshal` into the tracked `.mcp.json` in the repository (the planner's call).
- Never write `~/.claude.json` (AD-43).
- Never commit, stage or push a loop home's merged `.mcp.json` or its merge record.
- Never discard a hand edit: refresh refuses instead.
- Never add a finding code, an exit code or a `.gitignore` line.
- Never compare the merged file with the servers the policy declares now; the comparison is with HEAD's tracked
  content plus the entries `init` recorded, as MARSHL-CAP-133 reads.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** steward Story 158.4 tracks a root `.mcp.json` without `marshal`. A loop home's fast-forward then silently
replaces marshal's rendered `.mcp.json`, `init` skips the present file, preflight reds with `MRS-PREFLIGHT-012`, and a
merged tracked file would make the home dirty
**When** `init` merges the declared servers into a tracked `.mcp.json`, records what it added, and marks the file
skip-worktree in that home. Refresh restores and re-merges that file around a fast-forward, comparing it with HEAD's
tracked content plus the recorded entries, and refuses a hidden hand edit
**Then** `.mcp.json` lists both its tracked servers and `marshal`, `git status --porcelain` is empty, preflight passes,
a fast-forward past an upstream `.mcp.json` change succeeds, and a policy change after `init` does not refuse the home
**And** an untracked `.mcp.json` keeps its behaviour, marshal's suites and `lint-types` exit 0, and AD-43 reads as
amended

Tests that are red today, written first. Record each with its exit code (1) and the failing assertion's text in the
Spec Change Log. Import a name that does not exist yet inside the test, so the red is exit 1, not a collection error.

| Test | What it proves | Red today because |
|---|---|---|
| `tests/unit/test_mcp_registration.py::test_render_merges_declared_servers_into_a_tracked_mcp_json` | a tracked file lacking `marshal` gains it, the result is `merged`, and the added entries are recorded | the render skips a present file: `skipped`, no `marshal` |
| `…::test_render_never_changes_an_existing_entry_of_a_tracked_mcp_json` | an existing `conda_forge_server` entry unlike anything declared stays equal while `marshal` is added | `marshal` is not added |
| `tests/unit/test_init.py::test_preflight_accepts_a_tracked_mcp_json_after_init_merges_marshal` | preflight passes on a merged tracked file | `MRS-PREFLIGHT-012` |
| `…::test_preflight_names_marshal_init_when_a_declared_server_is_missing` | the finding names `marshal init <slug>` | the message reads "command None is not resolvable" |
| `tests/unit/test_refresh.py::test_refresh_restores_a_merged_mcp_json_before_fast_forward_and_re_merges` | a flagged file equal to HEAD plus the recorded entries is cleared, restored, fast-forwarded, re-merged and re-flagged | refresh never clears or restores the flag; the new `VcsPort` methods do not exist |
| `…::test_refresh_refuses_a_hand_edit_hidden_by_skip_worktree` | `MRS-REFRESH-003` naming `.mcp.json`; the home is untouched | the flag hides the edit, so the home reads clean and refresh fast-forwards it |
| `…::test_refresh_keeps_a_home_whose_declared_servers_changed_after_init` | a policy change after `init` does not refuse the home, and the re-merge writes the newly declared entry | refresh does not merge, so the newly declared entry never lands |
| `tests/integration/test_init_worktree.py::test_init_merges_marshal_into_a_tracked_mcp_json_and_leaves_home_clean` | real git: a home with marshal's ignored render fast-forwards to a `main` that tracks `.mcp.json` without `marshal` (the live-home migration); `init` merges `marshal`, `git ls-files -v .mcp.json` reads `S`, and `git status --porcelain` is empty | `init` skips the present file: no `marshal`, and the tag reads `H` |
| `…::test_refresh_fast_forwards_past_an_upstream_mcp_json_change` | real git: refresh passes a flagged, merged file through a fast-forward that changes `.mcp.json` upstream, then re-merges | git's "Your local changes … would be overwritten by merge" |

Written first, green today, and green after (the render skips any present file today):
- `tests/unit/test_mcp_registration.py::test_render_leaves_a_malformed_tracked_mcp_json_untouched`.

Guards that must stay green unchanged:
- `tests/unit/test_mcp_registration.py:68` `test_render_skips_when_mcp_json_already_present` (untracked);
- `tests/unit/test_init.py:687` `test_init_second_run_does_not_overwrite_hand_edited_mcp_json` (untracked);
- `tests/integration/test_init_worktree.py:377` `test_init_rendered_root_mcp_json_leaves_home_clean`.

- **AC1 — The merge, its record, and preflight.** Expected: exit 0, 5 passed.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_mcp_registration.py::test_render_merges_declared_servers_into_a_tracked_mcp_json" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_mcp_registration.py::test_render_never_changes_an_existing_entry_of_a_tracked_mcp_json" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_mcp_registration.py::test_render_leaves_a_malformed_tracked_mcp_json_untouched" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_init.py::test_preflight_accepts_a_tracked_mcp_json_after_init_merges_marshal" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_init.py::test_preflight_names_marshal_init_when_a_declared_server_is_missing"
  ```

- **AC2 — Refresh restores and re-merges, keeps a home after a policy change, or refuses a hidden edit.** Expected:
  exit 0, 3 passed.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_refresh.py::test_refresh_restores_a_merged_mcp_json_before_fast_forward_and_re_merges" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_refresh.py::test_refresh_refuses_a_hand_edit_hidden_by_skip_worktree" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_refresh.py::test_refresh_keeps_a_home_whose_declared_servers_changed_after_init"
  ```

- **AC3 — Both paths on real git, home clean.** Expected: exit 0, 2 passed.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py::test_init_merges_marshal_into_a_tracked_mcp_json_and_leaves_home_clean" \
    "src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py::test_refresh_fast_forwards_past_an_upstream_mcp_json_change"
  ```

- **AC4 — The guards stay green, and the write boundary holds.** The skip-worktree flag and the merge record are
  writes under the home, and `run_preflight` makes no `VcsPort` write. Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_mcp_registration.py::test_render_skips_when_mcp_json_already_present" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_init.py::test_init_second_run_does_not_overwrite_hand_edited_mcp_json" \
    "src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py::test_init_rendered_root_mcp_json_leaves_home_clean" \
    src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py
  ```

- **AC5 — Marshal's package suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-test
  ```

- **AC6 — Marshal's live-tree suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC7 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-133 (amended 2026-11-30; FR-134 amended with it; its added clauses, the
  corrected comparison among them, read `(unbuilt; Story 136.5, blocked)`, rulings D46 and D47); MARSHL-CAP-1 (FR-5,
  realized); AD-43 amended. No new CAP and no new FR. Moved here from Story 136.4 with the `.mcp.json` half (ruling
  D40).
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort.
- Rulings:
  - D10 (tracked MCP config), D31 (harnesses not on this machine are minted blocked), D37 (blocked Stories land later
    in their own PRs) and D40 (no tracked `.mcp.json` until Copilot's record; 136.4's `.mcp.json` half waits with it);
  - D46 (an amended shipped CAP tags each added clause unbuilt until its Story lands) and D47 (the re-review's fixes
    and their render);
  - the planner's call of 2026-11-30 that the tracked `.mcp.json` does not list `marshal`, and that bmad-loop
    isolation worktrees reach marshal through its CLI;
  - the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`,
    section 1 and section 6, Phase 3 item 16b.
- Epic: Epic 136.
- Ledger key: `136-5-marshal-merges-its-mcp-entry-into-the-tracked-mcp-json-in-a-loop-home`, `blocked` (D40). It
  unblocks with steward Story 158.4, on every act 158.4 names (its Copilot acts and the recorded Devin answer). Only
  the operator flips the key.
- Cross-station: steward Story 158.4 carries the tracked root `.mcp.json` (D40), depends on this Story, and lands after
  it, or in its commit, in one PR. This Story depends on nothing. Steward's tracked-MCP-config meta-test needs to read
  the index copy (`git show :.mcp.json`; the
  Fable review's low finding on 158.1), or a loop home's merged, flagged copy reds it; that test is steward's. The
  `.gitignore` lines stay as they are.
- Landing: steward Story 158.4's PR, after the operator unblocks Copilot (D37); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp. That includes `spec-pyforge-core` as co-governor of `pyforge-marshal/src/**` (AGENTS.md pre-PR
  checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code, once the key is unblocked.

## Spec Change Log

- 2026-11-30: minted `blocked` after the Fable planning review of `5018d3cb6f` (finding A4) and the operator's rulings
  D37 and D40 of that day, from the `.mcp.json` half of Story 136.4 as minted (its Problem, Approach B and nine of its
  tests). Changed on the way (finding C11): the ACs name each node (136.4's `-k mcp_json` had missed the
  `MRS-REFRESH-003` test); refresh compares with the recorded entries, not the servers declared now, which needs a
  MARSHL-CAP-133 render before code; a test keeps a home whose policy changed; the malformed-file test, green today, is a
  guard, and the never-changes test now also asserts the merge; live homes migrate with one `init` each; the bmad-loop
  isolation worktree's missing `marshal` entry is recorded here and in AD-43. Nothing is implemented.
- 2026-11-30, after the re-review of the fix commit `ee376d331d` and the operator's rulings D46 and D47 of that day:
  - M6: the render waits no more. MARSHL-CAP-133's comparison clause reads "equals HEAD's tracked content plus the entries
    init recorded", and each clause its 2026-11-30 amendment added reads `(unbuilt; Story 136.5, blocked)` until this
    Story lands (a memlog decision of that day, for the lead's render). The Never rule on a separate render approval
    becomes a rule on the comparison itself.
  - M17: Deps read none; steward Story 158.4 depends on this Story and unblocks it, so the two no longer depend on each
    other.
  - Low: the unblock act names every act that unblocks 158.4, the recorded Devin answer included, not Copilot's alone.

  Nothing is implemented.
- 2026-11-30, after the third look at `61b3b08a40` (rulings D49 to D53 of that day; none moves MARSHL-CAP-133): two low
  findings. Every command carries `--frozen`, and the surface names the tracked skill version directory
  (`.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md`), not the `active` link, which marshal's surface gate
  (`MRS-GATE-007`) cannot match. Nothing is implemented.

## Criteria from v6 epics.md (Story 136.5)

As an operator whose loop homes are worktrees of a repository that will track a root `.mcp.json` without `marshal`,
I want `marshal init`, `preflight` and `refresh` to merge marshal's entry into that tracked file in the home and keep it there,
So that marshal's MCP entry stays present and the home stays clean.

**Type:** fix • **Effort:** M • **Deps:** — (it unblocks with steward Story 158.4, blocked, which carries the tracked `.mcp.json`, ruling D40, depends on this Story, and lands after it or in its commit, in 158.4's own PR once the operator unblocks 158.4, D37; re-review M17) • **FR/AD:** spec-pyforge-marshal:MARSHL-CAP-133 (amended 2026-11-30; its comparison reads HEAD's tracked content plus the entries init recorded, and each added clause is tagged `(unbuilt; Story 136.5, blocked)`, D46 and D47); FR-134 (amended with it); MARSHL-CAP-1 / FR-5 (realized); AD-43 (amended); no CAP or FR minted
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1: it keeps a loop home working once the file is tracked; a flag would keep the breakage reachable)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/refresh.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/vcs.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py`, `src/shared/packages/pyforge-marshal/tests/unit/`, `src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py`, `src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py`, `.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md` (the tracked version directory `active` names), `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md`
**Spec:** `planning-artifacts/specs/spec-136-5-marshal-merges-its-mcp-entry-into-the-tracked-mcp-json-in-a-loop-home.md`
**Given** a loop home's fast-forward to a `main` that tracks a root `.mcp.json` without `marshal` (reproduced 2026-11-30, git 2.53.0). It silently replaces marshal's ignored rendered `.mcp.json` (`.gitignore:36-40`). Then `init` skips the present file, preflight reds with `MRS-PREFLIGHT-012` (`cli/init.py:596-611`), and merging into the tracked file would make the home dirty.
**When** `init` merges each declared server a tracked `.mcp.json` lacks, never changing an existing entry, records what it added, and sets skip-worktree on it in that home. `refresh` restores and re-merges that file around a fast-forward, comparing it with HEAD's tracked content plus the recorded entries, and refuses a hidden hand edit with `MRS-REFRESH-003`.
**Then** `.mcp.json` lists its tracked servers and `marshal`, `git status --porcelain` is empty, preflight passes, a fast-forward past an upstream `.mcp.json` change succeeds, and a policy change after `init` does not refuse the home. The nine named tests in the story spec go from red to green, each AC naming its nodes. Live homes migrate with one `marshal init <slug>` each, which preflight names. A bmad-loop isolation worktree sees the tracked file without `marshal` and reaches marshal through its CLI.
**And** an untracked `.mcp.json` keeps its behaviour, with the existing tests at `test_mcp_registration.py:68`, `test_init.py:687` and `test_init_worktree.py:377` unchanged. No finding code or exit code is added. Marshal's suites and `lint-types` exit 0.
**Status:** blocked (D40: no tracked `.mcp.json` until the Copilot CLI's record exists; unblocks with steward Story 158.4, on every act 158.4 names: the operator's Copilot cloud agent session, its environment, the Copilot CLI's install and sign-in, and the recorded Devin answer; lands later in 158.4's PR, D37)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-156` (FR-134) and `MARSHL-REQ-5` (FR-5). Restored: `MARSHL-REQ-156` from `archive-v6/epics.md` line 12700 (Story 136.5's `**FR/AD:**` line: `FR-134`); `MARSHL-REQ-5` from `archive-v6/epics.md` line 12700 (Story 136.5's `**FR/AD:**` line: `FR-5`).
