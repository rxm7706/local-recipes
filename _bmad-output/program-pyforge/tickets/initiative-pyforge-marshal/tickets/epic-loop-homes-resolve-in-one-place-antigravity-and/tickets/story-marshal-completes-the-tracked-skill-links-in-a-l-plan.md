---
title: '136.4: marshal completes the tracked skill links in a loop home'
type: bugfix
ticket: 4
created: '2026-11-30'
status: done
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
  - 'src/shared/packages/pyforge-marshal/tests/unit/'
  - 'src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py'
  - '.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/architecture/architecture-pyforge-marshal-2026-07-25/ARCHITECTURE-SPINE.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-4-marshal-completes-the-tracked-skill-links-and-the-tracked-mcp-json-in-a-loop-home.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-loop-homes-resolve-in-one-place-antigravity-and/tickets/story-marshal-merges-its-mcp-entry-into-the-tracked-mc-plan.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Scribe Story 43.3 starts tracking per-skill links under `.agents/skills/`, a tree that a loop home makes
for itself. A loop home is a git worktree of this repository on `loop/<slug>`.

43.3 force-adds the links while `/.agents/` stays ignored (`.gitignore:953-957`). Today `marshal adapters sync`
projects `.claude/skills` into `.agents/skills` as one directory symlink, recorded in
`.bmad-loop/skill-projection.json` (`core/skill_projection.py:31-37`, `cli/adapters.py:836-878`). I reproduced the
fast-forward in a scratch repository on 2026-11-30 (git 2.53.0). It replaces the ignored directory symlink with a real
directory that holds only the tracked links, silently and with exit 0. Every untracked skill disappears from that
tree. Then:
- **sync refuses.** `.agents/skills` exists and is not a symlink, so it emits `MRS-ADP-007` and the action `conflict`
  (`cli/adapters.py:850-862`). The missing skills never come back.
- **conform and preflight go red.** The manifest still records `.agents/skills`, so conform reports `modified` ("a
  real file or directory occupies this path", `core/conformance.py:196-203`). `marshal preflight`, which runs that
  check unconditionally, emits `MRS-CONFORM-001` at ERROR (`cli/adapters.py:1197-1209`).

**Not every tracked link points at `<canonical>/<same name>`** (Fable review of `5018d3cb6f`, finding B8). 43.3 links
the ten non-station skills as `.agents/skills/<name>` → `../../.claude/skills/<name>`, but the eight station skills as
`.agents/skills/pyforge-<s>` → `../../.claude/skills/pyforge-<s>/active/pyforge-<s>`, because their `SKILL.md` sits
below a versioned directory. Ruling D39 (2026-11-30) adds a generated depth-1 projection of those eight under
`.claude/skills/`, from 43.3's generator. Whatever path the projection and the tracked links take, an identity rule
that demands `<canonical>/<same name>` would call each station link `modified` and red conform (`MRS-CONFORM-001`,
ERROR) on every loop home once 43.3 lands. So a link's identity is read from its target's `SKILL.md`, not its path.

**The `.mcp.json` half of this Story as minted moved to Story 136.5** (ruling D40, 2026-11-30). Steward Story 158.1
lands no tracked `.mcp.json`; the tracked file waits for the Copilot CLI's record (steward Story 158.4, blocked), and
136.5 is blocked with it. This Story keeps its ledger key and spec path, so the key, its ledger rows and the path
scribe Story 43.3 cites do not move.

**Approach:**

**A. Per-skill layout (AD-36 amended, MARSHL-CAP-6 amended).** An entry `<tree>/<N>` is **skill `N`'s link** when it is a
symlink that resolves either to `<canonical>/<N>` (the links sync makes), or to a directory inside the canonical tree
whose `SKILL.md` frontmatter `name` is `N` (the station links 43.3 tracks, and D39's projection). The `SKILL.md` is read
through `FsPort`. Sync and conform decide a tree's layout from its live state, in one pure function in
`core/skill_projection.py`:
- **`directory`**, as today, when the tree path is absent or a symlink.
- **`per-skill`** when the tree path is a real directory and at least one of its entries is a skill's link. An empty
  real directory, or one with no skill's link, keeps today's `MRS-ADP-007` conflict.

In the per-skill layout, sync works entry by entry:
- **Missing skills:** it adds a relative link for each canonical skill the tree lacks
  (`.agents/skills/<name>` → `../../.claude/skills/<name>`). These links are untracked and ignored under `/.agents/`.
- **Existing entries:** it never touches one. An entry that is neither a skill's link nor one of its own links is
  named by `MRS-ADP-007`, per entry.
- **The manifest** records `{"layout": "per-skill", "links": [...]}`, the links sync created. Stale removal removes
  only those, so a tracked link is never removed.
- **The old directory symlink** recorded in the manifest, when the live tree is now per-skill, converts to the
  per-skill record with no conflict.

Conform checks each canonical skill in a per-skill tree. A skill's link is `link-target-confirmed`. A missing link is
`added` (never synced) or `removed`, and an entry that resolves outside the canonical tree, or to a `SKILL.md` with
another name, is `modified`; each names its skill. The check can still fail (AD-36).

`FsPort` gains `list_dir(path) -> tuple[str, ...]`, the entry names without following links.
`PROJECTION_MECHANISM_BY_PLATFORM` is unchanged; layout is not a platform branch.

**B. Live homes migrate with one sync each.** Nothing runs `adapters sync` unasked: `marshal refresh` fast-forwards
and renders policy, and never projects (`cli/refresh.py:226-406`). The first refresh past 43.3's merge replaces each
home's directory symlink with the tracked links, and preflight then reds with `MRS-CONFORM-001`. The migration is
`marshal adapters sync <slug>` once per home after that refresh: it converts the recorded directory projection to the
per-skill record (`test_sync_converts_a_recorded_directory_projection_to_per_skill_links`, and the real-git test of
AC3). The Phase 3 PR's description names that step for the operator.

That step is the operator's, and it falls due when the PR merges, so it is also written where it outlives the PR
(the re-review of `ee376d331d`, finding M7; AGENTS.md § Team memory). Scribe Story 43.3, whose merge causes the act,
writes both records (its step 11), and this Story cites them rather than minting its own:
- **The deferred-work row** `DW-scribe-43-3-1`, in scribe's `deferred-work-ledger.md`. It names the trigger (the first
  refresh past the merge), the command (`marshal adapters sync <slug>`, once for each loop home `marshal homes`
  lists), `MRS-CONFORM-001`, and the closing evidence (each home's preflight exits without `MRS-CONFORM-001`).
- **The team-memory record**, a `scribe capture --type project` record under `.claude/memory/project/`, naming the
  same act.

This Story's line in the PR description points at both; it is no longer the only record.

**C. Tests first, shown red.** No new finding code and no new exit code.

Ledger key: `136-4-marshal-completes-the-tracked-skill-links-and-the-tracked-mcp-json-in-a-loop-home`. Type / Effort /
Deps: fix / L / — (Story 136.7's independent review and its follow-ups land before this Story's first commit,
ruling D66, see Landing in the Binding; scribe Story 43.3
then tracks the links; hand order: this Story lands before 43.3, or in its commit, in the Phase 3 PR). Flag: none (`type: fix`, `spec-feature-flag-governance` Q1: it restores a working loop
home; a flag would keep the breakage reachable).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-6 (amended 2026-11-30: a tracked per-skill tree is completed beside its links, never
  replaced), with FR-41 and FR-42 amended with it. MARSHL-CAP-6 keeps `shipped` for its built part, and each clause the
  amendment added reads `(unbuilt; Story 136.4)` until this Story lands (ruling D46). AD-36 is amended. No new CAP
  and no new FR.

## Boundaries & Constraints

**Always:**
- Leave every tracked entry under `.agents/skills/` as it is.
- Remove only links that sync recorded as its own.
- Read a link's identity from its target's `SKILL.md` `name` when the target is not `<canonical>/<same name>`.
- Keep today's behaviour for these:
  - a tree path that is absent or a symlink;
  - an empty real directory, or one with no skill's link (`MRS-ADP-007`).
- Keep the home clean: `git status --porcelain` is empty after `adapters sync`.
- Re-point the marshal skill's citations of `cli/adapters.py`, `core/skill_projection.py` and `core/conformance.py`
  that move (`.claude/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md`).
- Cite scribe's `DW-scribe-43-3-1` and its team-memory record for the per-home migration, in the PR description
  and AC8; write no deferred-work row or team record of this Story's own for it (Approach B; M7).
- At landing, append one memlog `decision` to `spec-pyforge-marshal` that drops MARSHL-CAP-6's `(unbuilt; Story 136.4)` tags,
  with its full new text, for the lead's render (ruling D46).
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `mkdir -p "$HOME/.cache/pyforge-preflight-tmp"` and `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`;
  never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never commit, stage or push a loop home's skill links.
- Never run `marshal adapters sync` against a live loop home in this Story.
- Never add a finding code, an exit code or a platform-table row.
- Never edit `.gitignore` or the tracked links; they are herald's and scribe's.
- Never touch `.mcp.json` handling here; it is Story 136.5's.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** scribe Story 43.3 starts tracking `.agents/skills/<name>` links, some of them (the eight station skills)
pointing below a versioned directory. A loop home's fast-forward then silently replaces marshal's directory symlink,
`adapters sync` refuses with `MRS-ADP-007`, and preflight reds with `MRS-CONFORM-001`
**When** sync completes a per-skill tree with ignored links beside the tracked ones, and conform checks each skill,
reading a link's identity from its target's `SKILL.md` when the path is not `<canonical>/<same name>`
**Then** sync, conform and preflight pass on such a home, every canonical skill resolves under `.agents/skills`, a
tracked `pyforge-x` → `…/pyforge-x/active/pyforge-x` link is confirmed, and `git status --porcelain` is empty
**And** the old paths keep their behaviour, marshal's suites and `lint-types` exit 0, AD-36 reads as amended, and the
operator's per-home `adapters sync` is scribe's `DW-scribe-43-3-1` row and a team-memory record, not only a PR line

Tests that are red today, written first. Record each with its exit code (1) and the failing assertion's text in the
Spec Change Log. Import a name that does not exist yet inside the test, so the red is an assertion or
`AttributeError` (exit 1), not a collection error (exit 2).

| Test | What it proves | Red today because |
|---|---|---|
| `tests/unit/test_adapters_cli.py::test_sync_completes_a_tree_of_tracked_per_skill_links` | a real tree holding tracked links gains one ignored link per missing canonical skill; tracked entries are untouched | `MRS-ADP-007`, action `conflict`, for the whole tree |
| `…::test_sync_converts_a_recorded_directory_projection_to_per_skill_links` | a manifest recording the old directory symlink, over a live per-skill tree, becomes `{"layout": "per-skill", "links": [...]}` with no conflict | `MRS-ADP-007`; the manifest keeps the directory record |
| `…::test_sync_removes_only_links_it_created_when_the_tree_goes_stale` | when a canonical skill goes, sync removes its own recorded link and never a tracked link | `MRS-ADP-007`; nothing is removed, so the stale own link stays |
| `…::test_sync_names_a_foreign_entry_in_a_per_skill_tree` | an entry that is neither a skill's link nor sync's own gets `MRS-ADP-007` naming that entry; the other missing links are still added | today's `MRS-ADP-007` names the tree path `.agents/skills`, not the entry, and nothing is added |
| `…::test_sync_accepts_a_tracked_link_into_a_versioned_skill_directory` | a tracked `pyforge-x` → `../../.claude/skills/pyforge-x/active/pyforge-x`, whose `SKILL.md` names `pyforge-x`, is that skill's link: no link added, no finding | `MRS-ADP-007`, action `conflict` |
| `…::test_conform_per_skill_tree_completed_reports_confirmed` | a completed per-skill tree, a versioned tracked link included, is `link-target-confirmed` for each skill | one tree-level `modified` ("a real file or directory occupies this path") |
| `…::test_conform_per_skill_link_retargeted_reports_drift` | an entry resolving outside the canonical tree, or to a `SKILL.md` with another name, is `modified`, naming that skill | one tree-level `modified` that names no skill |
| `…::test_conform_per_skill_link_missing_reports_drift` | a canonical skill with no link is `added` (never synced) or `removed` (synced before), naming that skill | one tree-level `modified` that names no skill |
| `tests/unit/test_skill_projection.py::test_per_skill_layout_is_decided_from_live_state_alone` | the pure layout function answers `directory`, `per-skill` or a conflict from live state alone, never from the platform | the function does not exist (`AttributeError`) |
| `tests/unit/test_fs_local.py::test_list_dir_names_entries_without_following_links` | `list_dir` names a symlinked entry without following it | `FsPort` has no `list_dir` (`AttributeError`) |
| `tests/integration/test_init_worktree.py::test_adapters_sync_completes_tracked_per_skill_links_and_leaves_home_clean` | real git: the old directory symlink, a fast-forward to a `main` that tracks `.agents/skills/a` and `.agents/skills/pyforge-x` → `../../.claude/skills/pyforge-x/active/pyforge-x`, then sync: every canonical skill resolves, conform confirms each, and `git status --porcelain` is empty | `MRS-ADP-007` after the fast-forward |

Guards that must stay green unchanged:
- `tests/unit/test_adapters_cli.py:239` `test_first_sync_creates_symlink_for_non_canonical_tree`;
- `:304` `test_create_conflict_real_file_at_tree_path_is_refused`;
- `:568` `test_conform_modified_real_content_reports_drift`;
- `tests/meta/test_ad36_projection_mechanism_table.py`;
- `tests/meta/test_skill_projection_manifest_untracked.py` (scribe Story 43.3 moves its check-ignore case to an
  untracked path under the tree).

- **AC1 — Sync completes a per-skill tree.** Each named node passes. Expected: exit 0, 7 passed.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_sync_completes_a_tree_of_tracked_per_skill_links" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_sync_converts_a_recorded_directory_projection_to_per_skill_links" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_sync_removes_only_links_it_created_when_the_tree_goes_stale" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_sync_names_a_foreign_entry_in_a_per_skill_tree" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_sync_accepts_a_tracked_link_into_a_versioned_skill_directory" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_skill_projection.py::test_per_skill_layout_is_decided_from_live_state_alone" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_fs_local.py::test_list_dir_names_entries_without_following_links"
  ```

- **AC2 — Conform checks each skill.** Expected: exit 0, 3 passed.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_conform_per_skill_tree_completed_reports_confirmed" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_conform_per_skill_link_retargeted_reports_drift" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_conform_per_skill_link_missing_reports_drift"
  ```

- **AC3 — The migration on real git, home clean.** Expected: exit 0, 1 passed.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py::test_adapters_sync_completes_tracked_per_skill_links_and_leaves_home_clean"
  ```

- **AC4 — The guards and the projection meta-tests stay green.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest -q \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_first_sync_creates_symlink_for_non_canonical_tree" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_create_conflict_real_file_at_tree_path_is_refused" \
    "src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py::test_conform_modified_real_content_reports_drift" \
    src/shared/packages/pyforge-marshal/tests/meta/test_ad36_projection_mechanism_table.py \
    src/shared/packages/pyforge-marshal/tests/meta/test_skill_projection_manifest_untracked.py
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

- **AC8 — The operator's migration is a deferred-work row, scribe's** (M7). Scribe Story 43.3 lands after this Story,
  so run this on the PR's final HEAD, once 43.3 has landed. Scribe's ledger holds `DW-scribe-43-3-1`, naming
  `marshal adapters sync` and `MRS-CONFORM-001`; marshal's ledger mints no row for the act; and the ledger check
  passes. Expected: exit 0 from each command.

  ```bash
  python3 -c "import sys; t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md').read(); b=[x for x in t.split('\n### ') if x.startswith('DW-scribe-43-3-1:')]; sys.exit(0 if b and all(k in b[0] for k in ('marshal adapters sync','MRS-CONFORM-001')) else 1)"
  ! grep -q 'DW-marshal-136-4-' _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md
  pixi run --frozen -e pyforge-guild deferred-work-check
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-6 (amended 2026-11-30; FR-41 and FR-42 amended with it); AD-36 amended. No
  new CAP and no new FR: the skills half fits the capability that already owns it. MARSHL-CAP-133, MARSHL-CAP-1 and AD-43, bound here
  as minted, moved with the `.mcp.json` half to Story 136.5.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-11-30 entry on Phase 3 of the harness parity effort.
- Rulings:
  - D11 (curated skills on `.agents/skills`), D33 (the three loop skills join it), D39 (the station skills' depth-1
    projection under `.claude/skills/`) and D40 (the `.mcp.json` half moves to Story 136.5);
  - D30 as amended by D37 (the Phase 3 PR lands its ready Stories; blocked ones land later in their own PRs);
  - D66 (Story 136.7's independent review and its follow-ups land before this Story's first commit);
  - the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`,
    section 1 and section 6, Phase 3 item 14a.
- Epic: Epic 136.
- Ledger key: `136-4-marshal-completes-the-tracked-skill-links-and-the-tracked-mcp-json-in-a-loop-home` (the minted
  slug, kept when the title narrowed).
- Cross-station: scribe Story 43.3 (the tracked `.agents/skills/<name>` links, and D39's projection) lands after this
  Story, or in its commit. The `.gitignore` lines stay as they are.
- Landing: branch `harness-parity-phase3`, the Phase 3 PR (ruling D30 as amended by D37); one writer at a time.
  Marshal's hand order is doctor 78.3 with its independent review and its follow-ups (D66), 136.1, 136.7 with its
  independent review and its follow-ups (D66), 136.4, 136.2.
- Within marshal: Story 136.7's independent review and its follow-ups land before this Story's first commit (ruling
  D66; the sixth look at `8c4eb8103d`, H1, and the seventh look at `a68f8a10f1`, J1, which found that a 136.7 review
  follow-up landing after this Story would put this Story's commit in the rows' window).
  136.7 closes three deferred-work rows `fixed:` in one commit, and the full preflight's blocking
  `prove-rows --per-hunk` lane (steward Stories 157.1 and 157.2) judges every commit in
  `merge-base(origin/main, <fix commit>)..<fix commit>^` that touches a `.py` file a judged hunk of that fix commit
  touches as the rows' preparatory commit (ruling D58). This Story edits `adapters/fs_local.py` and `ports/fs.py`
  and closes no row. Landed first, its `list_dir` members would be pure adds no hunk of 136.7's fix commit uses, and
  its other hunks would not be pure adds, so both would read `unpinned` and red the full preflight. Landed after,
  it is in no row's window: no later fix commit in the Phase 3 PR touches its files. D66's fallback, a late
  follow-up that re-cites the latest row whose fix touched its lines, cannot serve here: this Story closes no row, so
  that row is one of 136.7's three and this Story's commit would still sit in its window. The order holds.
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

  Status `draft` until the Fable planning review passes it, then `ready-for-dev`. Nothing is implemented.
- 2026-11-30, after the Fable planning review of `5018d3cb6f` and the operator's rulings D37-D40 of that day: the
  `.mcp.json` half (MARSHL-CAP-133, MARSHL-CAP-1, AD-43 and nine of its tests) moved to Story 136.5, blocked with steward Story
  158.4 (D40); the title narrowed, and the ledger key and spec path kept their minted slug. B8: a link's identity is
  read from its target's `SKILL.md` `name`, with a versioned `pyforge-x` fixture in AC1, AC2 and AC3, and AD-36's
  "asserts each link's target" reworded. C11: the ACs name each node (AC1 had missed the "removes only its own links"
  test); every red row states why it is red; the two drift tests assert the skill they name, which today's tree-level
  check cannot; live homes migrate by one `adapters sync` each. Hand order: before scribe Story 43.3 only (B1).
  Finding 0: the Binding no longer names an unminted CAP id. Nothing is implemented.
- 2026-11-30, after the re-review of the fix commit `ee376d331d` and the operator's rulings D46 and D47 of that day:
  M7: the operator's per-home `marshal adapters sync <slug>` after the merge is recorded beyond the PR's description.
  Scribe Story 43.3, whose merge causes the act, writes the deferred-work row `DW-scribe-43-3-1` and a
  `scribe capture --type project` record (its step 11), and this Story cites them (AC8, on the PR's final HEAD) rather
  than minting a marshal row, so the act has one row and one record. D46: MARSHL-CAP-6
  keeps `shipped` for its built part, and the clauses its 2026-11-30 amendment added read `(unbuilt; Story 136.4)`
  until this Story lands (a memlog decision of that day, for the lead's render). Nothing is implemented.
- 2026-11-30, after the third look at `61b3b08a40` (rulings D49 to D53 of that day; none moves MARSHL-CAP-6): three low
  findings. AC8 found scribe's row with `startswith('DW-scribe-43-3-1')`, which also matches `DW-scribe-43-3-10`; it
  now matches `startswith('DW-scribe-43-3-1:')`, the fix scribe Story 43.3 takes. The surface names the tracked skill
  version directory, not the `active` link, which marshal's surface gate (`MRS-GATE-007`) cannot match. Every command
  carries `--frozen`. Story 136.7 (ruling D50) also edits `adapters/fs_local.py`, `ports/fs.py` and
  `tests/unit/test_fs_local.py`, different methods, one writer at a time. Nothing is implemented.
- 2026-11-30, after the sixth look at `8c4eb8103d` (its High H1; fix-now, no ruling): this Story lands after Story
  136.7's last fix commit, no longer only "one writer at a time". A commit of this Story before it would be
  judged as the preparatory commit of 136.7's three rows and read `unpinned` in the blocking `prove-rows --per-hunk`
  lane. The Deps note and the Binding give marshal's hand order: doctor 78.3's last fix commit, 136.1, 136.7, 136.4, 136.2.
  No AC, surface or CAP text moves. Nothing is implemented.
- 2026-11-30, after the seventh look at `a68f8a10f1` (its High J1; ruling D66 of that day): the independent review
  ran once, after every Story, so a 136.7 review follow-up would land after this Story and put this Story's
  `fs_local.py` and `ports/fs.py` commit in the rows' window, reading `unpinned`. Under D66, 136.7's independent
  review and its follow-ups land before this Story's first commit; the Deps note, the Rulings and the Binding say so,
  and note that D66's re-cite fallback cannot serve here, since this Story closes no row. No AC, surface or CAP text
  moves. Nothing is implemented.
- 2026-12-02, implemented in the marshal lane of the Phase 3 PR (ruling D70), after Story 136.7's independent review
  and its follow-ups (ruling D66; their last commit is `59cbb9c426`). Status `in-review`. Only the skill-links half; no `.mcp.json` handling (D40).
  - Red first, against the code before this Story (the 136.7 fix commit `a83878762d`, whose `cli/adapters.py`,
    `core/` and `ports/` files are unchanged since), each exit 1:
    - AC1: the five sync tests failed on today's tree-level refusal: `MRS-ADP-007` ("'…/.agents/skills' exists and is
      not a symlink -- refusing to project the canonical skill tree over it"), action `conflict`; the foreign-entry test
      found the finding naming `.agents/skills`, not `NOTES.md` and `elsewhere`. The layout test failed
      `AttributeError: module 'pyforge.marshal.core.skill_projection' has no attribute 'decide_tree_layout'`; the
      `list_dir` test `AttributeError: 'LocalFs' object has no attribute 'list_dir'`.
    - AC2: the confirmed test failed on one tree-level `MRS-CONFORM-001` ("… (modified: a real file or directory
      occupies this path …"); the retargeted and missing tests failed `KeyError: '.agents/skills/a'` and
      `KeyError: '.agents/skills/b'` (no check names a skill).
    - AC3, on real git: `assert 'MRS-ADP-007' not in {'MRS-ADP-007'}` after the fast-forward replaced the ignored
      directory symlink.
  - Added beside the spec's tests: `test_list_dir_raises_fs_error_for_a_missing_directory`,
    `test_a_link_into_a_versioned_skill_directory_is_identified_by_its_skill_md` and
    `test_skill_md_name_reads_the_frontmatter_name` (the pure identity rule and the frontmatter read the sync and
    conform paths share).
  - The canonical skills are the directories directly under `.claude/skills`, a hidden entry aside. A per-skill check
    is named `<tree>/<skill>` in conform's `checks`. A skill counts as synced before when the tree's record lists its
    link, or when the tree was projected whole as one directory symlink (so after the first fast-forward past scribe
    Story 43.3 a missing skill reads `removed` and preflight reds until the per-home `adapters sync`, as Approach B
    says).
  - No marshal skill citation names `cli/adapters.py`, `core/skill_projection.py`, `core/conformance.py`,
    `ports/fs.py` or `adapters/fs_local.py` by line, so none moved.
  - MARSHL-CAP-6's `(unbuilt; Story 136.4)` tags are not dropped here: the Always list asks for a memlog `decision` for the
    lead's render, but the Phase 3 lane protocol writes no `decision` line (scribe's spec-behind-memlog test reds one
    without a render), and ruling D71 pre-approves the end-of-PR `SPEC.md` render, which the coordinator runs and
    which drops the tags of landed Stories.
  - AC8 runs on the PR's final HEAD once scribe Story 43.3 has landed; this commit mints no marshal row for the
    per-home migration.

## Criteria from v6 epics.md (Story 136.4)

As an operator whose loop homes are worktrees of a repository that now tracks `.agents/skills/<name>` links,
I want `adapters sync`, `adapters conform` and `preflight` to complete and check that tracked tree in the home instead of refusing it,
So that every skill stays reachable for the `.agents/skills` harnesses and the home stays clean.

**Type:** fix • **Effort:** L • **Deps:** — (Story 136.7's independent review and its follow-ups land before this Story's first commit, ruling D66: this Story edits `adapters/fs_local.py` and `ports/fs.py`, and under ruling D58 a commit in the window of 136.7's three rows that touches a `.py` file their fix commit's judged hunks touch is judged as their preparatory commit, where this Story's hunks would read `unpinned`; scribe Story 43.3 then tracks the links; hand order in the Phase 3 PR: doctor 78.3 with its independent review and its follow-ups (D66), 136.1, 136.7 with its independent review and its follow-ups (D66), 136.4, 136.2, and this Story before 43.3, or in its commit) • **FR/AD:** spec-pyforge-marshal:MARSHL-CAP-6 (amended 2026-11-30; the clauses the amendment added tagged `(unbuilt; Story 136.4)`, D46); FR-41 and FR-42 (amended with it); AD-36 (amended); no CAP or FR minted. The `.mcp.json` half (MARSHL-CAP-133, FR-134, MARSHL-CAP-1 / FR-5, AD-43) moved to Story 136.5 (ruling D40); the ledger key keeps its minted slug.
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1: it restores a working loop home; a flag would keep the breakage reachable)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/skill_projection.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/conformance.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/fs.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/fs_local.py`, `src/shared/packages/pyforge-marshal/tests/unit/`, `src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py`, `.claude/skills/pyforge-marshal/*/pyforge-marshal/SKILL.md` (the tracked version directory `active` names), `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md`
**Spec:** `planning-artifacts/specs/spec-136-4-marshal-completes-the-tracked-skill-links-and-the-tracked-mcp-json-in-a-loop-home.md`
**Given** a loop home's fast-forward to a `main` that tracks per-skill links (reproduced 2026-11-30, git 2.53.0). It silently replaces marshal's ignored directory symlink (`.gitignore:953-957`). Then `adapters sync` refuses with `MRS-ADP-007` (`cli/adapters.py:850-862`) and preflight reds with `MRS-CONFORM-001`. The eight station links point below a versioned directory (`../../.claude/skills/pyforge-<s>/active/pyforge-<s>`), not at `<canonical>/<same name>`.
**When** sync and conform decide a tree's layout from its live state: a real directory holding at least one skill's link is per-skill, where a skill's link resolves to `<canonical>/<name>` or inside the canonical tree to a directory whose `SKILL.md` names that skill. Sync then adds ignored links for the skills it lacks, records only its own links, and removes only those. Conform checks each skill.
**Then** sync, conform and preflight pass on such a home, every canonical skill resolves under `.agents/skills`, a tracked versioned `pyforge-x` link is confirmed, and `git status --porcelain` is empty. The eleven named tests in the story spec go from red to green, each AC naming its nodes. Live homes migrate with one `marshal adapters sync <slug>` each after the refresh past 43.3's merge; that operator act is scribe Story 43.3's deferred-work row `DW-scribe-43-3-1` and its `scribe capture --type project` record, which this Story cites and checks on the PR's final HEAD rather than minting a row of its own (re-review M7).
**And** today's behaviour stands for an absent or symlinked tree and an empty or foreign real directory, with the existing tests at `test_adapters_cli.py:239`, `:304` and `:568` unchanged. No finding code or exit code is added. Marshal's suites and `lint-types` exit 0.
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-156` (FR-134), `MARSHL-REQ-5` (FR-5), `MARSHL-REQ-70` (FR-41) and `MARSHL-REQ-71` (FR-42). Restored: `MARSHL-REQ-156` from `archive-v6/epics.md` line 12684 (Story 136.4's `**FR/AD:**` line: `FR-134`); `MARSHL-REQ-5` from `archive-v6/epics.md` line 12684 (Story 136.4's `**FR/AD:**` line: `FR-5`); `MARSHL-REQ-70` from `archive-v6/epics.md` line 12684 (Story 136.4's `**FR/AD:**` line: `FR-41`); `MARSHL-REQ-71` from `archive-v6/epics.md` line 12684 (Story 136.4's `**FR/AD:**` line: `FR-42`).
