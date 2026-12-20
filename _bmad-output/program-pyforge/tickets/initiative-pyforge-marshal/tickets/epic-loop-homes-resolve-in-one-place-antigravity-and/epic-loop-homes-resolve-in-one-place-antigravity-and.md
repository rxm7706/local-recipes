---
type: epic
title: "Loop homes resolve in one place, Antigravity and Codex get dispatch profiles, and a loop home lives with the tracked skill links and .mcp.json (spec-pyforge-core:CAP-15; spec-pyforge-marshal:CAP-306, CAP-6 and CAP-133 amended)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-1, MARSHL-CAP-4, MARSHL-CAP-6, MARSHL-CAP-58, MARSHL-CAP-133, MARSHL-CAP-165, MARSHL-CAP-306, CORE-CAP-1, CORE-CAP-12, CORE-CAP-15, MARSHL-REQ-256, MARSHL-REQ-255, MARSHL-REQ-156, MARSHL-REQ-5, MARSHL-REQ-70, MARSHL-REQ-71, MARSHL-REQ-57]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Loop homes resolve in one place, Antigravity and Codex get dispatch profiles, and a loop home lives with the tracked skill links and .mcp.json (spec-pyforge-core:CORE-CAP-15; spec-pyforge-marshal:MARSHL-CAP-306, MARSHL-CAP-6 and MARSHL-CAP-133 amended)

## Description

Minted 2026-11-30 from the station Dream's entry of the same date, on Phase 3 of the harness parity effort. The
operator's rulings are D8, D9, D16, D17 and D21 of 2026-11-29, and D30, D31, D33 and D34 of 2026-11-30, with D37,
D38, D39 and D40 of the same day from the Fable planning review of `5018d3cb6f`, and D46 and D47 from its re-review of
the fix commit `ee376d331d` (an amended shipped CAP keeps `shipped` for its built part, and each clause the
amendment added reads `(unbuilt; Story n.m)` until that Story lands; the re-review's fixes applied), and D50 from the
third look at `61b3b08a40` (a marshal Story fixes the advisory-lock primitive in the Phase 3 PR, and 136.2 depends on
it), and D57 from the fourth look at `af667ccc03` (Cursor's record in `cursor.toml` stands until steward Story 158.7
writes a new one; 158.1 re-verifies Claude only). The fourth look's lock findings ride Story 136.7 with no ruling,
fix-now as the default, and so do the fifth look's at `5719903647` (its Medium on `sprint-ledger-sync` under win-64
and its 136/43 Lows). The seventh look at `a68f8a10f1` brought D66 (each row-fixing Story's independent review, and its
follow-ups, land before any dependent Story's first commit: doctor 78.3's before 136.1, and 136.7's before 136.4); its
Medium M-d and its 136.x Lows ride Story 136.7 and Story 136.1, fix-now. That look's D60 and D61 touch marshal's Cursor profile, not this Epic: dispatch reads the
tracked overlay `_bmad-output/harness-profiles/cursor.toml`, which marshal Story 137.1 (on `main`, in its own PR) and
steward Story 158.7 handle, and `--approve-mcps` stays in 158.7's probe, never in Cursor's `argv` or
`fix_only_argv`. No Epic 136 Story touches that overlay. They are recorded
in the Tier-3 gap analysis
`_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`,
sections 1 and 5 (item 7) and section 6, Phase 3 items 13c, 14a, 16b and 20. `spec-pyforge-core` is hosted here, as
Epics 14, 52, 63, 71 and 117 were.

The loop-home root is resolved in fourteen files, four different ways, and ten of them ignore `BMAD_LOOP_HOME_ROOT`.
MARSHL-CAP-306 names Antigravity "(Gemini)", but no profile launches `agy`, and Codex has no profile. Only `cursor-agent` and
`agy` are on this machine (D31), so the Codex Story is minted blocked. agy loads hooks only in a trusted folder,
matched by exact path, so marshal writes that trust for exactly the path `dispatch_worktree_path()` returns for the
run, and nowhere else, and refuses the run when that path is not trusted after the write (D34 restated by D38). Scribe
43.3 starts tracking `.agents/skills/<name>` links, and steward 158.4 (blocked) a root `.mcp.json` (D40). A loop
home's fast-forward then silently replaces marshal's derived directory symlink and its rendered `.mcp.json`, and sync,
conform and preflight go red. Marshal's Devin profile is a stub with a guessed argv, and steward 158.5 leaves its
correction to marshal. The advisory lock every marshal lock rides on, and 136.2's trust write with it, admits two
holders when three callers contend, so Story 136.7 fixes the primitive before 136.2 (D50). The Phase 3 PR lands the
ready Stories, with doctor Epic 78, steward Epics 157 and 158 and
scribe Epic 43; 136.3, 136.5 and 136.6 land later in their own PRs once the operator unblocks them (D30 as amended by
D37).

Noted 2026-12-07, from the station Dream's entry of that date: the operator ruled that after the move to BMAD v7
every skill is a real folder under `.agents/skills/` and each harness folder holds only links (operator rulings
2026-12-07 (x): 'Several harnesses', (aa): 'All seven' and (bd): 'One real tree for everything'). Story 136.4 is done
and stands as built, with `.claude/skills` as the canonical tree and the links under `.agents/skills` completed
beside the tracked ones; Story 139.21 re-points that projection at the move, and nothing here is rebuilt before it.
The three Stories still blocked here (136.3, 136.5 and 136.6) each name a file under `.claude/skills/pyforge-marshal/`
on their Surface; a Story built after steward's Story 164.9 edits that file at its place under
`.agents/skills/pyforge-marshal/`, and one built before it edits today's path. Story 136.3 waits on the curated set
of links scribe's Story 43.3 tracks (ruling D33); after the move that set has no object, since every skill sits in
the one tree, and what replaces it is scribe's to say (its Story 44.7). No Story of this Epic is re-keyed, and no
status moves.

**HARD boundaries:**
- The leaf stays a leaf: stdlib only, no station import, mypy strict. Each extraction retires every copy it replaces
  in the same story, and pins the copies the leaf cannot reach by path, shrink-only (AD-66, AD-67).
- With `BMAD_LOOP_HOME_ROOT` unset, every caller answers as before (AD-68). `seed_claude_consent.py` keeps its
  `~/.bmad-loops` scope (the operator decision of 2026-07-31). The front door never reads a home directory.
- A new dispatch profile ships with no `hook_live_verified` record. Only steward's live-verification Story for that
  harness writes it, from an observed denial (158.2 for Antigravity, 158.3 for Codex). An overlay may clear it, or
  repeat the packaged record verbatim, never set or change it (AD-27; ruling D60, which MARSHL-CAP-306's text carries since
  the sixth look at `8c4eb8103d`); the tracked Cursor overlay
  `_bmad-output/harness-profiles/cursor.toml` it covers is marshal Story 137.1's and steward Story 158.7's, not this
  Epic's.
- `gemini.toml`, `BMADLOOP_ADAPTER_BY_PROFILE` and the default `harness_preference` are unchanged. The one user
  setting of a harness marshal writes is D34's, restated by D38: the workspace trust of exactly the path
  `dispatch_worktree_path()` returns for the run, once, journaled, never changing an existing entry, under the
  settings file's advisory lock and re-read right before the launch; a profile with `[workspace_trust]` whose run
  worktree is not in the list after the write or at that re-read refuses with `MRS-DISP-003` (AD-11's write target
  (e), amended 2026-11-30). No other user setting of any harness, hook trust included, is written.
- A loop home never commits, stages or pushes its own skill links or its merged `.mcp.json`. The tracked `.mcp.json`
  never lists `marshal`. A tracked entry is never changed or removed, a hidden hand edit is refused, never discarded,
  and the home's `git status --porcelain` stays empty (AD-12, AD-36 and AD-43 as amended).
- No new exit code: the refusal is `MRS-DISP-003`'s, and the skip is `MRS-DISP-068`'s.
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-30 from the station Dream's entry of the same date, on Phase 3 of the harness parity effort.

## Requirements

- MARSHL-CAP-1: Marshal shall let an operator create an isolated, policy-composed, preflight-verified loop home and prove that several homes are isolated
- MARSHL-CAP-4: Marshal shall land a wave and keep every merged story's plan through teardown, with no one copying a file
- MARSHL-CAP-6: Marshal shall let an operator run the method on another agent and hold a dated artifact that proves it
- MARSHL-CAP-58: Marshal shall run loops for different projects simultaneously in per-loop worktrees with single-sourced Tier-3 state
- MARSHL-CAP-133: Marshal shall perform the manual refresh sequence on each stale home whose root checkout is clean and has no live run
- MARSHL-CAP-165: The session-harness layer shall be adapter-plural and profile-driven, with an ordered `harness_preference` policy key
- MARSHL-CAP-306: Marshal shall let each packaged dispatch profile carry `hook_live_verified`, the date a live session of that harness was denied by the session hook
- CORE-CAP-1: The shared leaf package under `src/shared/packages/` shall depend on no station, and any station may depend on it
- CORE-CAP-12: A companion `contract.md` beside this Spec shall name every module of `pyforge.core` and the capability that governs it
- CORE-CAP-15: `pyforge.core.loop_home` shall answer where bmad-loop homes live, through `loop_home_root_override(environ=None)` and the `BMAD_LOOP_HOME_ROOT` value
- MARSHL-REQ-256 (FR-256): One leaf function shall answer where bmad-loop homes live, honoring the `BMAD_LOOP_HOME_ROOT` override ← spec-pyforge-core:CORE-CAP-15
- MARSHL-REQ-255 (FR-255): Marshal shall run an unattended dispatch only on a harness whose deny hook is live-verified ← MARSHL-CAP-306
- MARSHL-REQ-156 (FR-134): `refresh` shall fast-forward only and refuse on a dirty worktree ← MARSHL-CAP-133
- MARSHL-REQ-5 (FR-5): Marshal shall verify at initialization that the run can start ← MARSHL-CAP-1
- MARSHL-REQ-70 (FR-41): Marshal shall make skills available in every tree that the configured adapters read from ← MARSHL-CAP-6
- MARSHL-REQ-71 (FR-42): Marshal shall detect divergence between the canonical skill tree and a projected tree ← MARSHL-CAP-6
- MARSHL-REQ-57 (FR-33): Marshal shall refresh the derived status surfaces at landing *(retired 2026-12-17 by marshal Story 139.25)* ← MARSHL-CAP-4

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-1, MARSHL-CAP-4, MARSHL-CAP-6, MARSHL-CAP-58, MARSHL-CAP-133, MARSHL-CAP-165, MARSHL-CAP-306 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 136` (ledger key `epic-136`: in-progress).
