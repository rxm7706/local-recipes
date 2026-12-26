# pyforge-atlas — story specs (tracked, durable)

Same spec-durability remediation as pyforge-warden (see the repo-wide convention in
`CLAUDE.md` § *Spec-driven layout* → "Story specs are durable (tracked), NOT Tier-3").
Story specs are the per-story intent contract; they must survive worktree teardown and
live in every clone. This directory (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/`, Tier-2, **git-tracked**)
is that durable home. The pre-existing `spec-pyforge-atlas/` subdir is the Dream-level
**Spec** (the initiative ticket + memlog); the `spec-<story>.md` files here are the per-story
specs.

## Provenance of the set (final, 2026-07-25)

The 32 tracked specs fall into two classes — and the split is not "how much survived,"
it is **how each story was originally built**:

| Class | Count | Stories | What the tracked spec is |
|---|---|---|---|
| **Contract + reconstructed narrative** | 20 | B9, B10, C1–C2, D1–D3, E1–E2, F1–F4, G1–G3, H1–H4 | **No original ever existed.** These waves ran through the migration's **in-session agent loop**, which never emitted a story file. The tracked spec = Intent + ACs **verbatim from `tickets.toml`** + a dev narrative reconstructed from the merged record (PR body + `main` commits). |

### The 20 were never lost — they never existed as files

Earlier notes in this repo framed the 20 as "lost to the 2026-07-19 truncation." **That was
wrong**, and is corrected here. No such file exists in `implementation-artifacts/`,
`.bmad-loop/runs/` (which never existed for atlas), any git worktree, git history, or on disk.
**There is nothing to recover — only to honestly reconstruct.**

### Two independent reconstructions of the 20 (both evidence-based; nothing invented)

1. **In each tracked spec** (this dir) — the `## Dev narrative — recovered from the merged record`
   section: the story's PR body (#82–#102, the real dev summary) + its `main` commit log (the
   review-fix commits are the review-triage trail for B10 / E1 / F3 / G2).
2. Each spec here cross-links its retro file. See the archive's own `README.md` for its honesty caveats.

## How each class was recovered

- The only source that preserved them: atlas dev sessions ran on `claude.ai/code` (web), so their transcripts are not
  in the local `~/.claude/projects/` store, and no run-worktree snapshots or git history held them either (confirmed
  by a full scan of 448 local transcripts, all refs, reflog, 123 dangling objects, and the parked fork). The local
  `claude --from-pr` resume path was also tried and **does not** hydrate a web session's transcript (it spawns fresh
  local sessions) — retrieval of anything web-only is web-UI-only.
- **The 20 reconstructions** — from `tickets.toml` (Intent + ACs) + the merged PRs/commits, cross-checked
  against the web-session archive. Verbatim originals do not exist to recover.

Migration is COMPLETE (32/32, PRs #58–#105 merged to `main`).

## Dream-level Specs (2026-08-08)

This directory also holds Dream-level Specs (`spec-<dream-slug>/SPEC.md`, distinct from the
per-story specs above): `spec-kedro-org-tooling-adoption` (`status: draft`, fold-in-ready as a
small audit-and-decide story), plus the pre-existing `spec-pyforge-atlas-intelligence-platform`,
`spec-microsoft-org-sweep`, `spec-upstream-discovery`.
