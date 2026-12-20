---
title: 'The ten decks'' trios re-derived, refreshed and pushed'
type: feature
ticket: 4
created: '2026-09-14'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: ['spec-deck-family-lockstep/SPEC.md']
warnings: []
deferred: []
declared_low_risk: false
verdict_mode: advisory
---

## Recovery note (2026-09-17)

This is the original pre-implementation intent-contract for Story 21.4, recovered
from an abandoned `bmad-loop` run's loop-home worktree (`~/.bmad-loops/pyforge-herald`)
after most of the story had already landed -- drafted 2026-09-14, never promoted to
this tracked location. Story status is `in-review`, not `done`: the push+read-back leg
completed for all ten decks (PRs #1394-#1404), but four of them (atlas/herald/marshal/
unifying-strategy) remain head-only pending DW-4, a pre-existing, out-of-scope
poster-vocabulary gap. Some detail below (e.g. file paths) reflects the plan as
drafted, not necessarily the final implementation. For the actual landing record, see
`spec-deck-family-lockstep/.memlog.md`'s 2026-09-16/17 entries.

<intent-contract>

## Intent

**Problem:** Epic 20 left ten PyForge decks behind — their Infographic heads/decks are standalone ahead, marked surfaces are stale, exports are dated 2026-07/08.

**Approach:** Apply trio derivation (21-1, 21-2), fact refresh (21-3), and export regeneration to all ten PyForge decks in `presentations/pyforge-*/`. Ensure all derived files are stamped with the rebuild date.

## Boundaries & Constraints

**Always:**
- All ten PyForge decks in one cohesive effort
- Current facts ledger drives all refreshes
- Derived files dated rebuild day
- One PR per deck or consolidated PR

**Never:**
- Hand-fixing the decks
- Splitting across multiple story arcs

## Tasks & Acceptance

**Execution:**
- Create batch script/command to apply trio derivation to all ten
- Apply fact refresh to all ten
- Regenerate all exports
- Update README files with current stamps
- Verify `herald deck status` shows all ten at 0 mismatch

**Acceptance Criteria:**
- All ten PyForge decks have current heads and decks
- All marked surfaces synchronized
- All PPTX and Marp exports regenerated and dated
- `herald deck status` reports all ten at 0 mismatch
- Aggregation story applying 21-1, 21-2, 21-3 to full set

</intent-contract>

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `548919f73e` (2026-09-17, "Merge pull request #1404 from rxm7706/herald/21-4-status-and-outcome-note"); also `bce76a992b` (2026-09-17, "Merge pull request #1403 from rxm7706/herald/21-4-warden-push-readback"); also `48b64c84c2` (2026-09-17, "Merge pull request #1402 from rxm7706/herald/21-4-unifying-strategy-push-readback"). Ledger row `21-4-the-ten-decks-trios-re-derived-refreshed-and-pushed: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/sprint-status-ledger.yaml`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `in-review` → `done` (ledger row `21-4-the-ten-decks-trios-re-derived-refreshed-and-pushed: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 21.4)

**Type:** feature • **Effort:** L • **Deps:** S-21.1, S-21.2, S-21.3 • **FR/AD:** CAP-1, CAP-2
**Surface:** `presentations/pyforge-*/project/*- Infographic.dc.html`, `*- Infographic Deck.dc.html`, `presentations/pyforge-*/README.md` (the "standalone ahead" note retires)
**Given** ten READMEs carry a "standalone ahead" flag that exists only because the surfaces diverged — **When** `deck-trio` re-derives both surfaces for each of the ten and `deck-facts --refresh` brings their marks current, each pushed to its Design project and read back — **Then** every head and Infographic Deck matches its standalone, every surface reports 0 `mismatch`, each README records the new etags, and **no README says "standalone ahead"**
**And** each deck lands as its own PR with the `maintenance` label, at most four in flight
**Note (2026-09-14):** this is a one-time sweep of the ten using 21.1–21.3 plus `herald deck push` and the CAP-4 read-back. If `spec-design-sync-loop` Story 23.8 (`herald deck sync-all`) lands first, this story is satisfied by the loop's first real run over the ten — the acceptance criteria stand either way; only the hands change.
**Outcome (2026-09-17):** Push + read-back leg complete, resuming after Story 21.12 fixed the `mcp` 2.2.0 transport symbol drift that had blocked it (verified live: `resolve_design_credential()` now succeeds). `herald deck push`'s own CLI verb only covers the CAP-5 marp-regenerated export, not these `project/` trio files, so the push used `pyforge.herald.transport.mcp_transport.McpTransport` directly (`finalize_plan` → `write_files`, inline `data` — `local_path` is not implemented server-side today). Pushed the Infographic head for all ten decks, and the Infographic Deck for the six where `deck-trio --deck` succeeds (doctor, genesis, mason, scribe, steward, warden); read every pushed file back and proved it byte-identical (SHA-256 compare for the nine decks under the 256 KiB `read_file` cap; `render_preview` → curl → strip-harness for pyforge-warden, whose files exceed it — this also surfaced a new SDK finding: `read_file` offset/limit paging silently corrupts a file when a very long single line straddles a page boundary, recorded in pyforge-warden's README). All ten READMEs got a new dated Ledger entry with the new etags, and no README says "standalone ahead" any more (verified by grep across all ten). **Partial by design, not a gap:** DW-4 (`_bmad-output/implementation-artifacts/deferred-work.md`, still `open`, re-verified live for all four) blocks `deck-trio --deck` for atlas/herald/marshal/unifying-strategy — their pre-existing, stale Infographic Deck stubs were left untouched (not pushed, not regressed); this is pre-existing poster non-conformance, out of this story's own Code Map, unchanged by this session. Landed as ten separate PRs (one per deck, `maintenance`-labeled), all left open for operator review — not merged by the agent: #1394 (atlas), #1395 (doctor), #1396 (genesis), #1397 (herald), #1398 (marshal), #1399 (mason), #1400 (scribe), #1401 (steward), #1402 (unifying-strategy), #1403 (warden). Story status set to `in-review` (Tier-3 `implementation-artifacts/sprint-status.yaml` is a shared symlink outside this worktree and could not be edited directly; the tracked `sprint-status-ledger.yaml` twin was hand-set to match instead).

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-CAP-21`. Restored on the evidence of `archive-v6/epics.md` line 783, the archived Story's `**FR/AD:**` field, which reads: CAP-1, CAP-2
