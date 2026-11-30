---
title: '136.4: marshal completes the tracked skill links and the tracked .mcp.json in a loop home'
type: 'fix'
created: '2026-11-30'
status: 'draft'
story: 136-4-marshal-completes-the-tracked-skill-links-and-the-tracked-mcp-json-in-a-loop-home
spec: spec-pyforge-marshal
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/skill_projection.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/conformance.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/fs.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/fs_local.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/refresh.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/vcs.py'
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py'
  - 'src/shared/packages/pyforge-marshal/tests/unit/'
  - 'src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py'
  - 'src/shared/packages/pyforge-marshal/tests/meta/test_ad11_write_boundary.py'
  - '.claude/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/architecture/architecture-pyforge-marshal-2026-07-25/ARCHITECTURE-SPINE.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-4-marshal-completes-the-tracked-skill-links-and-the-tracked-mcp-json-in-a-loop-home.md'
context:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/SPEC.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/architecture/architecture-pyforge-marshal-2026-07-25/ARCHITECTURE-SPINE.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Two Phase 3 Stories start tracking files that a loop home makes for itself. A loop home is a git
worktree of this repository on `loop/<slug>`.

1. **Scribe Story 43.3 force-adds per-skill links under `.agents/skills/`, while `/.agents/` stays ignored**
   (`.gitignore:953-957`). Today `marshal adapters sync` projects `.claude/skills` into `.agents/skills` as one
   directory symlink, recorded in `.bmad-loop/skill-projection.json` (`core/skill_projection.py:31-37`,
   `cli/adapters.py:836-878`). I reproduced the fast-forward in a scratch repository on 2026-11-30 (git 2.53.0). It
   replaces the ignored directory symlink with a real directory that holds only the tracked links, silently and with
   exit 0. Every untracked skill disappears from that tree. Then:
   - **sync refuses.** `.agents/skills` exists and is not a symlink, so it emits `MRS-ADP-007` and the action
     `conflict` (`cli/adapters.py:850-862`). The missing skills never come back.
   - **conform and preflight go red.** The manifest still records `.agents/skills`, so conform reports `modified`.
     `marshal preflight`, which runs that check unconditionally, emits `MRS-CONFORM-001` at ERROR
     (`cli/adapters.py:1197-1209`).
2. **Steward Story 158.1 force-adds a root `.mcp.json` that lists `conda_forge_server` and not `marshal`** (the
   planner's ruling). Marshal's project policy declares `[mcp_servers.marshal]` (`marshal-policy.toml:1083`). Today
   `marshal init` renders `<home>/.mcp.json` only when the file is absent (`cli/init.py:471-505`, the check at
   `:487-489`; AD-43's seed-not-overwrite), and `/.mcp.json` is ignored so the home stays clean (Story 104.1,
   `.gitignore:36-40`). Reproduced on 2026-11-30:
   - the fast-forward that brings the tracked file in **silently overwrites the ignored rendered file**, so the
     `marshal` entry is gone;
   - **`marshal init` then skips**, because the file exists;
   - **`marshal preflight` reds with `MRS-PREFLIGHT-012`**: "MCP server 'marshal''s command None is not resolvable"
     (`cli/init.py:596-611`).

   Writing the entry into the tracked file makes the home dirty (` M .mcp.json`). Then `marshal refresh` refuses the
   home (`cli/refresh.py:273`, `MRS-REFRESH-003`), and so does `bmad-loop run`. With
   `git update-index --skip-worktree .mcp.json` the home reads clean and `git add -A` stages nothing. But the next
   `git merge --ff-only` that brings an upstream change to `.mcp.json` fails with "Your local changes to the following
   files would be overwritten by merge" (exit 1). Clearing the flag and restoring the file first lets the
   fast-forward through.

**Approach:**

**A. Per-skill layout (AD-36 amended, CAP-6 amended).** Sync and conform decide a tree's layout from its live state,
in one pure function in `core/skill_projection.py`:
- **`directory`**, as today, when the tree path is absent or a symlink.
- **`per-skill`** when the tree path is a real directory and at least one of its entries is a symlink resolving to
  `<canonical>/<same name>`. An empty real directory, or one with no such link, keeps today's `MRS-ADP-007`
  conflict.

In the per-skill layout, sync works entry by entry:
- **Missing skills:** it adds a relative link for each canonical skill the tree lacks
  (`.agents/skills/<name>` → `../../.claude/skills/<name>`). These links are untracked and ignored under `/.agents/`.
- **Existing entries:** it never touches one. An entry that is neither a link to its canonical skill nor one of its
  own links is named by `MRS-ADP-007`, per entry.
- **The manifest** records `{"layout": "per-skill", "links": [...]}`, the links sync created. Stale removal removes
  only those, so a tracked link is never removed.
- **The old directory symlink** recorded in the manifest, when the live tree is now per-skill, converts to the
  per-skill record with no conflict.

Conform checks link-target identity per canonical skill in a per-skill tree. A missing link is `added` (never synced)
or `removed`, and a link resolving elsewhere is `modified`. The check can still fail (AD-36).

`FsPort` gains `list_dir(path) -> tuple[str, ...]`, the entry names without following links.
`PROJECTION_MECHANISM_BY_PLATFORM` is unchanged; layout is not a platform branch.

**B. The `.mcp.json` merge (AD-43 amended, CAP-133 amended).** `_render_mcp_json` takes the `VcsPort`, and its
behaviour depends on the file:
- **Absent:** render, as today.
- **Present and untracked** (`VcsPort.tracked_paths_matching(home, ".mcp.json")` is empty), whether marshal's earlier
  render or an operator's hand edit: skip, as today.
- **Present and tracked:**
  1. Parse it. If it is malformed or has no `mcpServers` object, leave it and skip; preflight names it.
  2. Add each declared server it lacks. Never change or remove an entry already there.
  3. Write it atomically.
  4. Set skip-worktree on `.mcp.json` in that home's own index (`VcsPort.set_skip_worktree`), and report `merged`.
  5. If nothing is missing, it is `skipped`, with no write.

Preflight reads the merged file as it reads a rendered one. When a declared server is absent from a present file, the
message names `marshal init <slug>` instead of "command None".

`marshal refresh` adds one rule to its fast-forward step. When `.mcp.json` carries skip-worktree, refresh reads it and
compares it, as parsed JSON, with HEAD's tracked content plus the declared servers.
- If they are equal, it clears the flag, restores the tracked file, fast-forwards, and re-merges and re-flags.
- If they differ, that is a hand edit hidden by the flag. The home is refused with `MRS-REFRESH-003`, naming
  `.mcp.json`, and is left untouched.

`VcsPort` gains:
- `set_skip_worktree(worktree, rel)`;
- `clear_skip_worktree(worktree, rel)`;
- `is_skip_worktree(worktree, rel) -> bool`, read from `git ls-files -v`'s `S` tag;
- `restore_tracked(worktree, rel)`.

HEAD's content is read with the existing `file_text_at_ref` (`ports/vcs.py:495`).

**C. Tests first, shown red.** No new finding code and no new exit code.

Ledger key: `136-4-marshal-completes-the-tracked-skill-links-and-the-tracked-mcp-json-in-a-loop-home`. Type / Effort /
Deps: fix / L / scribe Story 43.3 and steward Story 158.1 are the two tracked files it coexists with. Hand order:
136.4 lands before them, or in the same commit, in the one Phase 3 PR. Flag: none (`type: fix`,
`spec-feature-flag-governance` Q1: it restores a working loop home; a flag would keep the breakage reachable).

### Living CAP citations

- spec-pyforge-marshal CAP-6 (amended 2026-11-30: a tracked per-skill tree is completed beside its links, never
  replaced) and CAP-133 (amended 2026-11-30: refresh restores and re-merges marshal's own merged `.mcp.json` around
  the fast-forward). CAP-1 (FR-5, preflight) is realized with no text change. AD-36 and AD-43 are amended. No CAP or
  FR is minted.

## Boundaries & Constraints

**Always:**
- Leave every tracked entry under `.agents/skills/` and every existing entry of a tracked `.mcp.json` as it is.
- Remove only links that sync recorded as its own.
- Keep today's behaviour for these:
  - a tree path that is absent or a symlink;
  - an empty real directory, or one with no link into the canonical tree (`MRS-ADP-007`);
  - an untracked `.mcp.json` (skipped, untouched).
- Keep the home clean: `git status --porcelain` is empty after `init`, after `adapters sync` and after `refresh`.
- Re-point the marshal skill's citations of `cli/init.py` and `cli/adapters.py` that move
  (`.claude/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md`).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never write `marshal` into the tracked `.mcp.json` in the repository (the planner's ruling).
- Never write `~/.claude.json` (AD-43).
- Never commit, stage or push a loop home's merged `.mcp.json` or its skill links.
- Never discard a hand edit: refresh refuses instead.
- Never add a finding code, an exit code or a platform-table row.
- Never edit `.gitignore` or the tracked links; they are scribe's and steward's.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** two Phase 3 Stories start tracking `.agents/skills/<name>` links (scribe 43.3) and a root `.mcp.json`
without `marshal` (steward 158.1). A loop home's fast-forward then silently replaces marshal's directory symlink and
its rendered `.mcp.json`. `adapters sync` refuses with `MRS-ADP-007`, preflight reds with `MRS-CONFORM-001` and
`MRS-PREFLIGHT-012`, and a merged tracked file would make the home dirty
**When** sync completes a per-skill tree with ignored links beside the tracked ones, and conform checks each link.
`init` merges the declared servers into a tracked `.mcp.json` and marks it skip-worktree in that home. Refresh restores
and re-merges that file around a fast-forward, and refuses a hidden hand edit
**Then** sync, conform and preflight pass on such a home, and every canonical skill resolves under `.agents/skills`.
`.mcp.json` lists both its tracked servers and `marshal`, and `git status --porcelain` is empty. A fast-forward past an
upstream `.mcp.json` change succeeds
**And** the old paths keep their behaviour, marshal's suites and `lint-types` exit 0, and AD-36 and AD-43 read as
amended

Tests that are red today, written first. Record each with its exit code (1) in the Spec Change Log.

| Test | What it proves | Red today because |
|---|---|---|
| `tests/unit/test_adapters_cli.py::test_sync_completes_a_tree_of_tracked_per_skill_links` | | `MRS-ADP-007`, action `conflict` |
| `…::test_sync_converts_a_recorded_directory_projection_to_per_skill_links` | | |
| `…::test_sync_removes_only_links_it_created_when_the_tree_goes_stale` | | |
| `…::test_sync_names_a_foreign_entry_in_a_per_skill_tree` | `MRS-ADP-007` for that entry only | |
| `…::test_conform_per_skill_tree_completed_reports_confirmed` | | `MRS-CONFORM-001`, `modified` |
| `…::test_conform_per_skill_link_retargeted_reports_drift` | | |
| `…::test_conform_per_skill_link_missing_reports_drift` | | |
| `tests/unit/test_skill_projection.py::test_per_skill_layout_is_decided_from_live_state_alone` | | |
| `tests/unit/test_fs_local.py::test_list_dir_names_entries_without_following_links` | | |
| `tests/unit/test_mcp_registration.py::test_render_merges_declared_servers_into_a_tracked_mcp_json` | | `skipped`, no `marshal` |
| `…::test_render_never_changes_an_existing_entry_of_a_tracked_mcp_json` | | |
| `…::test_render_leaves_a_malformed_tracked_mcp_json_untouched` | | |
| `tests/unit/test_init.py::test_preflight_accepts_a_tracked_mcp_json_after_init_merges_marshal` | | `MRS-PREFLIGHT-012` |
| `…::test_preflight_names_marshal_init_when_a_declared_server_is_missing` | | |
| `tests/unit/test_refresh.py::test_refresh_restores_a_merged_mcp_json_before_fast_forward_and_re_merges` | | |
| `…::test_refresh_refuses_a_hand_edit_hidden_by_skip_worktree` | `MRS-REFRESH-003` naming `.mcp.json` | |
| `tests/integration/test_init_worktree.py::test_init_merges_marshal_into_a_tracked_mcp_json_and_leaves_home_clean` | real git; `git ls-files -v .mcp.json` reads `S` | |
| `…::test_refresh_fast_forwards_past_an_upstream_mcp_json_change` | | git's "Your local changes … would be overwritten by merge" |
| `…::test_adapters_sync_completes_tracked_per_skill_links_and_leaves_home_clean` | real git: the old directory symlink, a fast-forward to a `main` that tracks `.agents/skills/a`, then sync | |

Guards that must stay green unchanged:
- `tests/unit/test_adapters_cli.py:239` `test_first_sync_creates_symlink_for_non_canonical_tree`;
- `:304` `test_create_conflict_real_file_at_tree_path_is_refused`;
- `:568` `test_conform_modified_real_content_reports_drift`;
- `tests/unit/test_mcp_registration.py:68` `test_render_skips_when_mcp_json_already_present` (untracked);
- `tests/unit/test_init.py:687` `test_init_second_run_does_not_overwrite_hand_edited_mcp_json` (untracked);
- `tests/integration/test_init_worktree.py:377` `test_init_rendered_root_mcp_json_leaves_home_clean`;
- `tests/meta/test_ad36_projection_mechanism_table.py`;
- `tests/meta/test_skill_projection_manifest_untracked.py`.

- **AC1 — The per-skill layout: sync and conform.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -k "per_skill or list_dir"
  ```

- **AC2 — The `.mcp.json` merge and preflight.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -k "tracked_mcp_json or marshal_init_when"
  ```

- **AC3 — Refresh restores and re-merges, or refuses a hidden edit.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_refresh.py -q -k mcp_json
  ```

- **AC4 — Both paths on real git, home clean.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py -q -k "tracked or upstream_mcp_json"
  ```

- **AC5 — The write boundary still holds.** The skip-worktree flag is recorded as a `VcsPort` write under the home,
  and `run_preflight` still makes no `VcsPort` write. Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta -q -k "ad11 or ad36 or skill_projection"
  ```

- **AC6 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-test
  ```

- **AC7 — Marshal's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-marshal pyforge-marshal-live-test
  ```

- **AC8 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal CAP-6 and CAP-133 (amended 2026-11-30; FR-41 and FR-134 amended with them);
  CAP-1 (FR-5, realized); AD-36 and AD-43 amended. No CAP-307 and no new FR: both halves fit capabilities that
  already own them.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort.
- Rulings:
  - D10 (tracked MCP config), D11 (curated skills on `.agents/skills`) and D30 (one PR);
  - the planner's ruling that the tracked `.mcp.json` does not list `marshal`;
  - the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`,
    section 1 and section 6, Phase 3 items 14a and 16b.
- Epic: Epic 136.
- Ledger key: `136-4-marshal-completes-the-tracked-skill-links-and-the-tracked-mcp-json-in-a-loop-home`.
- Cross-station: scribe Story 43.3 (the tracked `.agents/skills/<name>` links) and steward Story 158.1 (the tracked
  root `.mcp.json`) land after this Story, or in its commit. The two `.gitignore` lines stay as they are.
- Landing: branch `harness-parity-phase3`, one PR for all of Phase 3 (ruling D30); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a
  scoped stamp. That includes `spec-pyforge-core` as co-governor of `pyforge-marshal/src/**` (AGENTS.md pre-PR
  checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-30: minted in the planning commit of branch `harness-parity-phase3`, at the coordinator's request, from the
  station Dream's entry of that date. The git behaviour in Problem was reproduced that day in a scratch repository
  (git 2.53.0), which was deleted afterwards:
  - the fast-forward silently replaces an ignored directory symlink and an ignored `.mcp.json`;
  - a tracked `.mcp.json` with a local change is ` M`;
  - skip-worktree makes it clean, and `add -A` skips it;
  - a fast-forward with an upstream `.mcp.json` change fails, and clearing the flag and restoring the file lets it
    through.

  Status `draft` until the Fable planning review (ruling D30) passes it, then `ready-for-dev`. Nothing is
  implemented.
