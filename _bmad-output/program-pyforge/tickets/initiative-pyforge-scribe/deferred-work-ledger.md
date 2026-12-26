---
doc_type: deferred-work-ledger
project: pyforge-scribe
date: 2026-07-31
status: promoted-verbatim
---

# pyforge-scribe — deferred-work ledger (TRACKED)

**Promoted verbatim from Tier-3 on 2026-07-31 to make it durable.**

`implementation-artifacts/deferred-work.md` is **gitignored**: it does not survive a
clone or a bmad-loop worktree teardown. Until today this project had **no tracked
ledger at all**, so its entire deferred-work record — 4 KB, 6 entries — existed
only in scratch space. Produced by the 2026-07-30/31 six-station fleet run and found
by `scripts/deferred_work_check.py`.

**This is a COPY, not a curation.** Bodies are unedited; nothing has been given a
resolution, re-severitied, or reconciled against what has since shipped. Treat entry
*status* fields as of their authoring date, not as current.

**The one intentional edit is id assignment.** bmad-loop's damping output writes either
no id or a generic `DW-<n>`, which collides the moment another story is damped. Each
entry here is keyed `DW-<story>-<n>` from its own `source_spec`, per the convention the
sibling ledgers and the detector both use.

---

### DW-1-2-1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-claude-md-wiring-team-memory-loads-automatically-plan.md`
  summary: `.claude/memory/MEMORY.md`'s own header documents a 200-line cap ("Claude Code truncates context past that length") but nothing enforces it in CI.
  evidence: Edge Case Hunter review of Story 1.2's `CLAUDE.md` wiring diff flagged that once the `@.claude/memory/MEMORY.md` import is live, silent truncation past 200 lines would drop later-appended team-memory entries from every session with no automated warning. Out of scope for Story 1.2 (which only wires the import) and Story 1.1 (which scaffolded the file) — no CI check currently exists anywhere in the repo for this file's line count.
  status: resolved
  resolution: 2026-11-29 — already fixed: test_team_memory_index.py holds MEMORY.md to 60 lines (deferral burn-down, Story 41.1)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/projects/pyforge-scribe/implementation-artifacts/spec-1-2-claude-md-wiring-team-memory-loads-automatically.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-1-2-2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-claude-md-wiring-team-memory-loads-automatically-plan.md`
  summary: In bmad-loop worktree sessions the team-memory index loads twice — once via the loop-home's ancestor `CLAUDE.md` and once via the worktree's — from two physical `.claude/memory/MEMORY.md` files that can diverge (home on `main`, worktree on a story branch).
  evidence: Observed live in the Story 1.2 review-pass-2 session: both the `CLAUDE.md` of the scribe loop home (under `~/.bmad-loops/pyforge-scribe/`) and the run-worktree `CLAUDE.md` were in context simultaneously (Claude Code loads ancestor-directory CLAUDE.md files), each resolving the relative import against its own tree. Once this change is on `main` and pulled by the 8 loop homes, every worktree session pays the index twice. Not fixable inside Story 1.2 (imports cannot be conditional); an inherent cost of the loop-home layout that should be recorded/accepted or mitigated at the bmad-loop level.
  status: open

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/projects/pyforge-scribe/implementation-artifacts/spec-1-2-claude-md-wiring-team-memory-loads-automatically.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-1-2-3

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-claude-md-wiring-team-memory-loads-automatically-plan.md`
  summary: bmad-loop leaves an untracked, un-gitignored `claude_hash.txt` (the story's HEAD commit hash) at the run-worktree root with no identifiable in-repo producer; any later `git add -A` automation would sweep it into a commit.
  evidence: Blind Hunter verified during Story 1.2 review pass 2: the file exists at the worktree root containing exactly `0671914e15e78cc45fdb98867a64ac49f3485f5f`, `git check-ignore` reports NOT IGNORED, and `grep -rn claude_hash` across repo scripts, hooks, `.bmad-loop/`, and settings finds no generator or consumer. Loop-machinery hygiene, not Story 1.2 content — fix belongs in bmad-loop (gitignore it or write it outside the worktree).
  status: resolved
  resolution: 2026-11-29 — already fixed: .gitignore ignores claude_hash.txt (deferral burn-down, Story 41.1)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 0/1 present (absent: _bmad-output/projects/pyforge-scribe/implementation-artifacts/spec-1-2-claude-md-wiring-team-memory-loads-automatically.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-1-2-4

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-claude-md-wiring-team-memory-loads-automatically-plan.md`
  summary: Nothing asserts the `@.claude/memory/MEMORY.md` import in root `CLAUDE.md` still exists and resolves — Claude Code silently ignores broken imports, so a rename/move of the memory index (or deletion of the import line) severs team memory with no failure signal anywhere.
  evidence: Story 1.2 review pass 2 confirmed no test, detector, or hook references the import (`scripts/bmad_drift_check.py` `check_coverage` walks only the `_bmad-output` project tree; no meta test greps `CLAUDE.md` for the line). Complements the already-ledgered 200-line-cap entry (different failure mode: severance vs truncation); a one-line check in an existing detector or meta-test would close both.
  status: resolved
  resolution: 2026-11-29 — fixed: the parity test requires a bare @.claude/memory/MEMORY.md line and the file (deferral burn-down, Story 41.2)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/projects/pyforge-scribe/implementation-artifacts/spec-1-2-claude-md-wiring-team-memory-loads-automatically.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-1-2-5

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-claude-md-wiring-team-memory-loads-automatically-plan.md`
  summary: Team memory is wired for Claude Code only — `AGENTS.md`, `.cursor/rules/`, `GEMINI.md`, and `.github/copilot-instructions.md` carry no pointer to `.claude/memory/MEMORY.md`, while `.claude/memory/README.md` claims the layer is loaded "into every session" for every agent.
  evidence: Verified in Story 1.2 review pass 2: grep across the cross-tool entry files finds no team-memory reference, and no story in `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/tickets.toml` (Epics 1–2, Stories 1.1–2.4) covers cross-tool exposure — the gap is real and unplanned, not merely sequenced later. `@import` is Claude-Code-specific syntax, so non-Claude agents never see the index.
  status: resolved
  resolution: 2026-11-29 — already fixed: AGENTS.md names the team-memory boot read and every harness loads it (deferral burn-down, Story 41.1)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 4/5 present (absent: _bmad-output/projects/pyforge-scribe/implementation-artifacts/spec-1-2-claude-md-wiring-team-memory-loads-automatically.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-1-2-6

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-claude-md-wiring-team-memory-loads-automatically-plan.md`
  summary: A future `MEMORY.md` entry containing a bare `@`-token (npm scope, GitHub handle) would be treated as a nested import attempt by Claude Code, since imports recurse into imported files — the scribe writer/README needs a backtick-all-`@`-tokens authoring rule.
  evidence: Raised by Edge Case Hunter in Story 1.2 review pass 2. Claude Code evaluates `@path` references recursively in imported files but not inside code spans; team-memory entries about npm packages plausibly contain `@scope/pkg` tokens. Guard belongs in `.claude/memory/README.md`'s entry schema and/or Story 1.3's `scribe capture` writer (backtick or escape `@`-tokens on write), both outside Story 1.2's edit-only-`CLAUDE.md` boundary.
  status: closed
  resolution: 2026-11-29 — obsolete: capture() never writes MEMORY.md, so a capture cannot inject an @ token into the imported index (deferral burn-down, Story 41.1)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec is Tier-3 (gitignored, not in clone); cited paths 1/2 present (absent: _bmad-output/projects/pyforge-scribe/implementation-artifacts/spec-1-2-claude-md-wiring-team-memory-loads-automatically.md); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-2-1-3

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md`
  summary: 87 of Scribe's 88 `memlog` graph nodes are titled `---` — every memlog with YAML frontmatter is effectively unidentifiable in the knowledge graph Scribe exists to build.
  evidence: Measured 2026-08-09 against the live repo: `compile.py::_node_from_text_file` derives `title` as the first non-empty line (`next((line.strip("# ").strip() for line in text.splitlines() if line.strip()), relpath)`). For a `.memlog.md` that first line is the frontmatter delimiter `---`, so the title is literally `---`. `_read_memlog_surface(Path("."))` returns 88 nodes, of which **87 are titled `---`**; the single exception (`spec: herald-pitch`) is a memlog with no frontmatter. The fix is small — skip frontmatter, or prefer the `topic:` field memlogs already carry — but it is a real defect in the graph's primary human-readable field, not a cosmetic one, since a graph of 87 identically-named nodes cannot be navigated.
  related: 17 memlogs additionally carry unparseable YAML frontmatter (an unquoted `:` inside `topic:`). That is latent today precisely BECAUSE nothing parses memlog frontmatter as YAML — if this defect is fixed by reading `topic:`, those 17 must be quoted in the same change or the fix will fail on them.
  status: resolved
  resolution: 2026-11-29 — fixed: the title is the topic: line, read as text so a colon in the value stays (deferral burn-down, Story 41.2)

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec present; cited paths 1/1 present; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-3-2: A transcript node's citation/id is derived only from the source file's basename (not a path relative to transcript_root), so two different transcript files sharing a basename under different subdirectories would collide into the same node id.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-reaches-the-raw-transcripts/tickets/story-transcripts-join-the-compile-sources-plan.md`
  summary: A transcript node's citation/id is derived only from the source file's basename (not a path relative to transcript_root), so two different transcript files sharing a basename under different subdirectories would collide into the same node id.
  evidence: Corroborated independently by two review passes (Blind Hunter and Edge Case Hunter). Currently unreachable: scan_transcripts() globs only *.jsonl directly in transcript_root (non-recursive), and default_transcript_root() always resolves to one flat directory, so no subdirectory structure can exist under it today. A real fix would require changing the citation format away from this story's own intent-contract, which explicitly fixed it as "<jsonl filename>:L<line>" with no directory path, matching Story 3.1's established provenance convention -- so it is out of this story's scope, not a defect in what was built here.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:_read_transcript_surface
  origin: spec-deferred 0bc7fb271ee1 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: done
  resolution: Story 26.1 (26-1-recall-breaks-ties-by-recency-and-scribe-s-other-open-deferrals-close)
  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:940-942 — transcript citation and node id from the path relative to transcript_root; tests/unit/test_compile.py:test_transcript_same_basename_in_subdirs_get_distinct_ids_and_citations

### DW-FU-3-2-2: The transcript surface is the only compile surface with no cost bound, and this story puts it on the unattended nightly path: every `scribe graph compile` now reads every *.jsonl under the transcript root whole into memory and runs an O(candidates x curated-sentences) difflib comparison, with no file cap, byte cap, timeout, or mtime-incremental pass.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-reaches-the-raw-transcripts/tickets/story-transcripts-join-the-compile-sources-plan.md`
  summary: The transcript surface is the only compile surface with no cost bound, and this story puts it on the unattended nightly path: every `scribe graph compile` now reads every *.jsonl under the transcript root whole into memory and runs an O(candidates x curated-sentences) difflib comparison, with no file cap, byte cap, timeout, or mtime-incremental pass.
  evidence: Raised independently by all four review layers. Measured on this machine: the production root for the owning repo (~/.claude/projects/-home-rxm7706-UserLocal-Projects-Github-rxm7706-local-recipes) holds 27 files totalling 631MB, roughly 4x the 161MB the owning Dream cites. Every other surface has a ceiling (`max_commits=100`, `_MAX_DOC_TEXT_CHARS=20_000`, `timeout=30` on `git log`); this one has none. Story 3.1 only ever drove `scan_transcripts()` interactively. Out of scope on this story's own intent authority, not a defect in what was built: `Block If: None` asserts every design choice is resolved, and the Approach mandates reusing `scan_transcripts()` exactly, so bounding it means either changing Story 3.1's scanner or pre-filtering ahead of it -- both new design decisions. The spec's own frontmatter open question ("Scan economics over 161MB+: incremental by transcript mtime vs full sweeps -- decide at 3.1") was never decided at 3.1 and is still open.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:_read_transcript_surface
  origin: spec-deferred 8822027f8d86 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: done 2026-08-27 — Story 3.3. `scan_transcripts()` now enforces a file-count cap (256) and total-byte budget (1 GiB) allocated newest-first, a 30s per-file timeout (partial results kept, warned), and an mtime+size-keyed scan cache beside the graph store (`transcript-scan-cache.json`) that resolves the spec's open scan-economics question as incremental-by-mtime with a full-fidelity fallback. Dedup stays post-cache so curated-overlap semantics are unchanged. Live re-measure at close: 25 files / 651MB scanned in 2.2s cold, 0.3s cached.

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — done — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to done; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

### DW-FU-3-2-3: The `pyforge-scribe/spec-pyforge-scribe` spec-surface baseline is stale for 12 files, and the spec's .memlog.md carries no provenance entry for Story 3.1 or 3.2, so the governed-surface reconcile for Epic 3 has never been done.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-reaches-the-raw-transcripts/tickets/story-transcripts-join-the-compile-sources-plan.md`
  summary: The `pyforge-scribe/spec-pyforge-scribe` spec-surface baseline is stale for 12 files, and the spec's .memlog.md carries no provenance entry for Story 3.1 or 3.2, so the governed-surface reconcile for Epic 3 has never been done.
  evidence: `python -m pyforge.doctor.sources spec-surface` reports 12 drift-presumed warnings for pyforge-scribe/spec-pyforge-scribe. Six are this story's own files (compile.py, models.py, recall.py, test_compile.py, test_recall.py, test_supersession.py); two are Story 3.1's, never stamped (transcripts.py, test_transcripts.py); four predate Epic 3 (README.md, pixi.toml, pyproject.toml, graph_store.py). Deliberately NOT reconciled inside this review pass: the remedy the detector names is a spec-scoped `--write-baseline --spec pyforge-scribe/spec-pyforge-scribe`, which stamps all twelve at once and would silently absorb six files of drift this story neither caused nor verified -- exactly the failure mode the repo's own "three checks before a scoped stamp, never a bare --write-baseline" convention warns against. Wants its own scoped reconcile (memlog entry naming the paths, then the stamp), the same shape as commit b513e29aee did for marshal Story 11.4 on this branch.
  location: scripts/.spec-surface-baseline.json + _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md
  origin: spec-deferred b3e49633a441 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: done
  resolution: Story 26.1 (26-1-recall-breaks-ties-by-recency-and-scribe-s-other-open-deferrals-close)
  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — scripts/.spec-surface-baseline.json:5152 — the pyforge-scribe/spec-pyforge-scribe entry; `pixi run -e pyforge-guild spec-surface-check` exits 0 with no drift for it after the memlog reconcile

### DW-FU-3-2-4: `recall.answer()` ranks candidates by token overlap and tie-breaks on node id ascending, never consulting `valid_from`, so between two equally-overlapping nodes the alphabetically-earlier id wins -- which for date-ordered session filenames is usually the OLDER, since-reversed statement.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-reaches-the-raw-transcripts/tickets/story-transcripts-join-the-compile-sources-plan.md`
  summary: `recall.answer()` ranks candidates by token overlap and tie-breaks on node id ascending, never consulting `valid_from`, so between two equally-overlapping nodes the alphabetically-earlier id wins -- which for date-ordered session filenames is usually the OLDER, since-reversed statement.
  evidence: Verified in `recall.py::answer()`: `scored.sort(key=lambda pair: (-pair[0], pair[1].id))`, and its own docstring states the id tie-break is deliberate, "for reproducibility". Pre-existing Story 2.x recall behaviour, not introduced here -- but this story is what makes it bite: transcript nodes are the first surface where two nodes routinely make contradictory claims about the same decision across time, and (per the already-rejected supersession finding) `_apply_supersession()` has no path to invalidate a transcript node, so the superseded statement stays `is_current` indefinitely. Fixing it means choosing a recency policy for ties, which is a new design decision for recall, not a defect in what this story built.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py:answer
  origin: spec-deferred c7a73445c0be — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-08-23 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: done
  resolution: Story 26.1 (26-1-recall-breaks-ties-by-recency-and-scribe-s-other-open-deferrals-close)
  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

  verified: 2026-10-03 — src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py:173 (_lexical_rank_key: overlap, then newer valid_from, then id) and :258 (the sort); tests/unit/test_recall.py:test_lexical_tie_break_prefers_newer_valid_from

### DW-CANOPY-2026-08-24

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/sprint-change-proposal-2026-08-24-canopy/sprint-change-proposal-2026-08-24-canopy.md`
  summary: Canopy CAP-14 (FR-35/FR-36) graph durability and semantic recall are steward Epic 28's vehicle — not a new scribe Epic 4. The unifying-strategy Dream's BS-1 "dual-driver Scribe engine" (SQLite local vs PostgreSQL production) was written as if already shipped; ground truth is a **single** v1 adapter — `FlatFileGraphStore` (JSON at `.claude/data/pyforge-scribe/graph.json`) behind the `GraphStore` port (Story 2.1 / AD-5). SQLite-over-RWX is explicitly rejected; multi-pod durability is PostgreSQL/pgvector under `scribe_schema` (parent AD-1 / parent AD-5).
  evidence: Phase 5 correct-course 2026-08-24; steward `tickets.toml` Epic 28 Stories 28.1–28.2; scribe `spec-2-1-graphstore-port-flat-file-v1-adapter.md` (shipped); `technical-scribe-capture-promotion-graph-2026-08-08.md`. Scribe five-tier gaps (portal, MCP, skill, persona) delegate to steward Epics 19/21/29 — not scribe-local epics.
  status: resolved
  resolution: 2026-11-29 — already fixed: steward 28-1, 28-2 and epic-28 are done (deferral burn-down, Story 41.1)
  vehicle: `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/tickets.toml` Epic 28

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec present; cited paths 2/3 present (absent: .claude/data/pyforge-scribe/graph.json); ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic

## DW-OM-2026-08-24 — Operating-model obligations (all eight stations)

- source_spec: cross-cutting (pyforge-unifying-strategy Grounding Q1–Q8; steward SCP operating-model, §6 revisited)
  summary: Estate OM + CAP-18: shared hook-spec in pyforge-core; Warden Epic 9 is the PR-gate retrofit; this station extracts one process hook spec (today's backend = default plugin).
  owner: station planning (this file) + steward (Canopy FRs) + warden (PR-gate hook specs)
  status: open
  recorded: 2026-08-24
  close_when: steward S-32.1 done; scribe S-4.1 done (GraphStore on shared contract; FlatFileGraphStore default plugin); no competing CI verdict

  verified: 2026-08-26 — still-open — 2026-08-26 fleet hygiene first CAP-4 stamp at HEAD d7853d7983; ledger status mapped to still-open

  verified: 2026-09-02 — still-open — mechanical re-verification at HEAD 933039db67 (operator-directed fleet-wide refresh 2026-09-02): source_spec path absent at HEAD; no repo paths cited; ledger status mapped to still-open; agent judgment not applied — a re-read against live code is still owed where the claim is semantic


## DW-SCRIBE-2026-09-09-ADR-INTEROP — Should Scribe READ pre-existing `docs/adr/`-style files in a target repo?

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md` (body § Open Questions, Q3 — closed 2026-09-09; this is the half that was split off rather than answered)
  summary: `scribe capture --type decision` will NOT adopt `docs/adr/` numbering (decided 2026-09-09, operator, fleet-readiness decision batch row scribe-B1 — a fourth `--type` value breaks AD-3's byte-identical parity with Claude Code's user-local auto-memory schema, which is CAP-1's own success criterion, and a second numbering scheme is the synonym-into-prose Charter CAP-4 forbids). The separable half is READING: if Scribe is ever installed in a target repo that already keeps `docs/adr/`-style decision records, should `scribe graph compile` treat that directory as a seventh named compile surface (read-only, provenance-cited, never written back)?
  evidence: `docs/adr/` does not exist in THIS repo, so nothing here can motivate or test it — the question only becomes real when a second consumer repo exists, which is also the trigger `spec-pyforge-scribe`'s "No plugin/marketplace packaging until a second consumer repo exists" Non-goal already names. `compile.py:6-27` enumerates six named surfaces plus one optional gated extra (`SCRIBE_GRAPHIFY_EXTRA`), so the shape for adding a seventh read-only surface already exists and needs no new mechanism. `spec-pyforge-scribe` Non-goal "No cross-repo synchronization — each repo's Scribe instance is self-contained" bounds it: read-in-place only, never a sync.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py
  origin: fleet-readiness decision batch 2026-09-09 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/research/fleet-readiness-decision-batch-2026-09-09.md`, § 2.1 row scribe-B1) — filed as deferred work rather than left as an open contract question
  severity: low
  recorded: 2026-09-09
  status: open
  close_when: a second consumer repo exists AND it keeps `docs/adr/`-style records — otherwise this stays a hypothetical and closes as a Non-goal

  verified: 2026-09-11 — still-open — mechanical re-verification at HEAD 3ff14108f1 (operator-directed fleet coverage sweep 2026-09-11): source_spec present; location path present; docs/adr/ still absent at HEAD (evidence claim holds); compile.py still enumerates six named surfaces (see file header); ledger status mapped to still-open; agent judgment not applied — the close_when trigger (a second consumer repo keeping docs/adr/-style records) has not occurred

### DW-8-1-1: scribe_graph_freshness_check.py's SCHEDULE_PERIOD_HOURS (24) is a hand-maintained duplicate of the .timer unit's OnCalendar=*-*-* 02:30:00 cadence, with no test asserting the two stay in sync.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-in-effect-the-compile-runs-on-a-schedule/tickets/story-the-nightly-compile-gets-a-trigger-the-estate-ow-plan.md`
  summary: scribe_graph_freshness_check.py's SCHEDULE_PERIOD_HOURS (24) is a hand-maintained duplicate of the .timer unit's OnCalendar=*-*-* 02:30:00 cadence, with no test asserting the two stay in sync.
  evidence: If a future change edits the timer's schedule without also updating the hardcoded 24 in scripts/scribe_graph_freshness_check.py, the detector silently reports the wrong freshness window. The module's own comment already documents this as a deliberate trade-off ("no cheap runtime value for one nightly cadence"), and the detector is advisory-only (never a PR gate), so the blast radius is a briefly wrong label rather than a red gate.
  location: scripts/scribe_graph_freshness_check.py:176
  origin: spec-deferred 99da4d682388 — promoted from Tier-3 (`implementation-artifacts/deferred-work.md` DW-5), moved from bmad-loop's own generic damped id to this ledger's DW-<story>-<n> convention on promotion so a future damped story minting its own "DW-5" cannot collide with it
  severity: low
  reason: Settling this properly would need a test parsing the .timer's OnCalendar= value and asserting it equals SCHEDULE_PERIOD_HOURS.
  promoted: 2026-09-12 — hand-promoted from Tier-3, renamed per operator-directed fleet hygiene sweep
  status: done
  resolution: Story 26.1 (26-1-recall-breaks-ties-by-recency-and-scribe-s-other-open-deferrals-close)
  verified: scripts/scribe_graph_freshness_check.py:48 — scheduled_period_hours(); tests/scripts/test_scribe_graph_freshness_check.py:test_schedule_period_matches_nightly_timer_unit

### DW-8-1-2: The "four consecutive scheduled runs are recorded" half of the Trigger-fires-on-schedule matrix row cannot be closed by this diff — it requires real elapsed time on an operator's own machine.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-in-effect-the-compile-runs-on-a-schedule/tickets/story-the-nightly-compile-gets-a-trigger-the-estate-ow-plan.md`
  summary: The "four consecutive scheduled runs are recorded" half of the Trigger-fires-on-schedule matrix row cannot be closed by this diff — it requires real elapsed time on an operator's own machine.
  evidence: No repo-local test or diff can assert that scheduled firings actually occurred over multiple nights; this is only observable on the operator machine that installs the trigger and lets it run.
  location: spec-8-1 I/O & Edge-Case Matrix, row "Trigger fires on schedule"
  origin: spec-deferred fcd967ca9b2b — promoted from Tier-3 (`implementation-artifacts/deferred-work.md` DW-6), moved from bmad-loop's own generic damped id to this ledger's DW-<story>-<n> convention on promotion so a future damped story minting its own "DW-6" cannot collide with it
  severity: low (unverified — no severity recorded in the original Tier-3 entry)
  reason: Per this dispatch's own instructions, this becomes an operator_actions item at HALT (status: awaiting-operator) rather than a code defect. Only real elapsed time on an operator's own machine, running the installed trigger across four consecutive scheduled firings, can close it.
  promoted: 2026-09-12 — hand-promoted from Tier-3, renamed per operator-directed fleet hygiene sweep
  seen-again: 2026-11-10 — evidence from the cutover-readiness audit (`research/cutover-readiness-audit-2026-11-10.md` § SHOULD RECHECK, S3): the primary checkout's `.claude/data/pyforge-scribe/graph.json` was dated 2026-11-06 02:47 at the audit, four days old, so the graph there had not been rebuilt for four nights and four consecutive scheduled runs are not on record. Recorded by Story 31.3; the row stays open for the operator.
  status: open

### DW-FU-19-1: The per-tool pointer files (`GEMINI.md`, `.github/copilot-instructions.md`, `.cursor/rules/*.mdc`) are not in `governance-currency`'s `DOCUMENTS`, so a skill, script or path named there can rot unnoticed; only `AGENTS.md` and `CLAUDE.md` are checked. Extending `DOCUMENTS` is a marshal change (`spec-fleet-consistency-standard` CAP-6 owns the script) — Dream item (8).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-session-contract-reaches-every-harness/tickets/story-one-agents-md-reached-natively-or-by-a-one-line-plan.md`
  summary: The per-tool pointer files (`GEMINI.md`, `.github/copilot-instructions.md`, `.cursor/rules/*.mdc`) are not in `governance-currency`'s `DOCUMENTS`, so a skill, script or path named there can rot unnoticed; only `AGENTS.md` and `CLAUDE.md` are checked. Extending `DOCUMENTS` is a marshal change (`spec-fleet-consistency-standard` CAP-6 owns the script) — Dream item (8).
  evidence: `scripts/governance_currency_check.py` `DOCUMENTS = (_bmad-output/EXEMPLAR-STANDARD.md, AGENTS.md, CLAUDE.md, docs/reference/test-charter.md)`; PR #1513's GEMINI.md carried a wrong coverage-gate command that no detector saw.
  location: scripts/governance_currency_check.py
  origin: spec-deferred 34593f74f8b6 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: done
  resolution: Story 26.1 (26-1-recall-breaks-ties-by-recency-and-scribe-s-other-open-deferrals-close)
  verified: 2026-10-03 — scripts/governance_currency_check.py:56-75 — _DOCUMENTS_STATIC and governed_documents() (:67) add GEMINI.md, .github/copilot-instructions.md and every .cursor/rules/*.mdc; tests/scripts/test_governance_currency_check.py:test_governed_documents_include_pointer_files

### DW-FU-19-1-2: `AGENTS.md` is 476 lines and `CLAUDE.md` 357 after this story; Claude Code's guidance is under 200 lines per instruction file and BMAD's is 'only what is expensive to rediscover'. A Copilot or Devin session loads both. The shrink (nested `AGENTS.md` per station, path-scoped `.claude/rules/` and `.github/instructions/*.instructions.md`, CLAUDE.md deduplicated against the import) is Dream item (4), a later `bmad-agent-po` pass.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-session-contract-reaches-every-harness/tickets/story-one-agents-md-reached-natively-or-by-a-one-line-plan.md`
  summary: `AGENTS.md` is 476 lines and `CLAUDE.md` 357 after this story; Claude Code's guidance is under 200 lines per instruction file and BMAD's is 'only what is expensive to rediscover'. A Copilot or Devin session loads both. The shrink (nested `AGENTS.md` per station, path-scoped `.claude/rules/` and `.github/instructions/*.instructions.md`, CLAUDE.md deduplicated against the import) is Dream item (4), a later `bmad-agent-po` pass.
  evidence: `wc -l AGENTS.md CLAUDE.md` on the branch; code.claude.com/docs/en/memory 'Size: target under 200 lines per CLAUDE.md file'.
  location: AGENTS.md
  origin: spec-deferred 0db509152f6a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-FU-19-2: Recall over the station MCP (`/stations/scribe/mcp`) so a harness that cannot run pixi at all (a hosted agent with only HTTP tool access) can still ask team memory — Dream item (7), the second half. The Guild-env half landed here.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-session-contract-reaches-every-harness/tickets/story-scribe-capture-and-recall-run-from-the-session-d-plan.md`
  summary: Recall over the station MCP (`/stations/scribe/mcp`) so a harness that cannot run pixi at all (a hosted agent with only HTTP tool access) can still ask team memory — Dream item (7), the second half. The Guild-env half landed here.
  evidence: Copilot cloud agent sessions have a 59-minute cap and only what `copilot-setup-steps.yml` installs; Devin sessions boot from a machine snapshot. Both can run pixi; a pure-MCP consumer (the hosted design service, a hosted reviewer) cannot.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py
  origin: spec-deferred be4d79b9014a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-09-19 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — already fixed: django_scribe_portal/mcp_asgi.py serves start_recall and get_recall (deferral burn-down, Story 41.1)

### DW-FU-19-1-3: the instruction-surface parity (CAP-27) is live-verified on Claude Code only; Gemini, Cursor, Copilot (cloud agent / CLI / VS Code chat) and Devin are docs-only until an operator runs one session each

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-session-contract-reaches-every-harness/tickets/story-one-agents-md-reached-natively-or-by-a-one-line-plan.md`
  summary: Story 19.1's evidence for "every harness loads `AGENTS.md`" is documentary for every harness but Claude Code (research doc § 5). Needed, one session each, by someone with the seat: Gemini CLI at the repo root → `/memory show` lists `AGENTS.md` then `GEMINI.md`; a Cursor Agent chat that quotes the verified block's attribution bullet; VS Code Copilot chat → the reply's **References** lists `AGENTS.md` (and `/instructions` in the Copilot CLI); a Devin session → "Accessed Knowledge" shows `AGENTS.md`-derived entries, plus the app-side Repo Setup (`pixi install -e pyforge-guild`) and a "land one story" Playbook. Record each result in the research doc's § 5 table and, on any miss, open a story under Epic 19.
  evidence: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/multi-harness-instruction-surface-2026-09-19.md` § 5 (honesty table); Cursor's account was out of usage on 2026-09-19; no Devin seat in the session.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/research/multi-harness-instruction-surface-2026-09-19.md
  severity: medium
  status: open
  raised: 2026-09-19 — Owner: scribe. Asked of the operator in the 2026-09-19 session; recorded here so the ask survives the session.
  reason: named blocker: an operator act per harness (ruling (er), 2026-12-19: each live run starts on the operator's explicit ask). 2026-12-19, steward Story 168.6 built the probe, `scripts/harness_live_probe.py`, and no run under it is recorded yet, so these stay unverified: Claude Code, Cursor and Antigravity (binaries installed), and Codex, Gemini CLI, the Copilot CLI and Devin (binaries absent, so run by an operator who has the seat), each for AGENTS.md, the team-memory index, the invariants card and the MCP server list
  recorded: 2026-12-19
  close_when: each installed harness has one recorded run (binary version, date, the quoted line of each surface and the operator's ask) in steward Story 168.6's Result, and this row carries a dated resolution line citing path:line evidence, or a dated line naming each harness and surface that stays unverified

### DW-FRR-5-2: Follow-up review still recommended for story 5.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-owns-remaining-skill-persona-and-one-port/tickets/story-first-portal-slice-one-recall-query-plan.md`
  summary: Story 5.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 5.2 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-owns-remaining-skill-persona-and-one-port/tickets/story-first-portal-slice-one-recall-query-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  resolved: 2026-10-08 (dispatch-land finalize: Merge pyforge-scribe/5-2 into main)
  status: closed

### DW-FRR-1-1: Follow-up review still recommended for story 1.1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-package-scaffold-direct-capture-into-team-memory-plan.md`
  summary: Story 1.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 1.1 landed on origin/main (Merge pyforge-scribe/21-1 into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-package-scaffold-direct-capture-into-team-memory-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  resolved: 2026-10-09 (dispatch-land finalize: Merge pyforge-scribe/1-1 into main)
  status: closed

### DW-FRR-3-1: Follow-up review still recommended for story 3.1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-reaches-the-raw-transcripts/tickets/story-the-scanner-surfaces-what-sessions-said-but-memo-plan.md`
  summary: Story 3.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 3.1 landed on origin/main (Merge pyforge-scribe/23-1 into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-reaches-the-raw-transcripts/tickets/story-the-scanner-surfaces-what-sessions-said-but-memo-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  resolved: 2026-10-09 (dispatch-land finalize: Merge pyforge-scribe/3-1 into main)
  status: closed

### DW-FRR-3-2: Follow-up review still recommended for story 3.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-reaches-the-raw-transcripts/tickets/story-transcripts-join-the-compile-sources-plan.md`
  summary: Story 3.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-reaches-the-raw-transcripts/tickets/story-transcripts-join-the-compile-sources-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-4-1: Follow-up review still recommended for story 4.1

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-graphstore-on-the-shared-plugin-contract/tickets/story-register-graphstore-as-cap-18-plugins-plan.md`
  summary: Story 4.1 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: Story 4.1 landed on origin/main (Merge <slug>/<key> into main); Story 66.2 backfill carried the recommended follow-up review.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-graphstore-on-the-shared-plugin-contract/tickets/story-register-graphstore-as-cap-18-plugins-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  resolved: 2026-10-08 (dispatch-land finalize: Merge pyforge-scribe/4-1 into main)
  status: closed

### DW-FRR-6-2: Follow-up review still recommended for story 6.2

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-compile-surface-extras-graphify-and-cocoinde/tickets/story-the-cocoindex-incremental-ingest-extra-plan.md`
  summary: Story 6.2 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-compile-surface-extras-graphify-and-cocoinde/tickets/story-the-cocoindex-incremental-ingest-extra-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-FRR-6-3: Follow-up review still recommended for story 6.3

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-compile-surface-extras-graphify-and-cocoinde/tickets/story-the-graph-node-staleness-flag-plan.md`
  summary: Story 6.3 landed with `followup_review_recommended: true`; the recommended independent follow-up review has not run and nothing else carries the recommendation.
  evidence: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-compile-surface-extras-graphify-and-cocoinde/tickets/story-the-graph-node-staleness-flag-plan.md
  origin: dispatch-followup-review
  severity: low
  promoted: 2026-10-03 — Story 66.2 backfill
  reason: bmad-loop wave landing — the loop's own follow-up budget governed the recommendation.
  status: closed

### DW-scribe-5-2: MCP run_recall remains a stub; portal slice AC targets /stations/scribe/ POST only.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-owns-remaining-skill-persona-and-one-port/tickets/story-first-portal-slice-one-recall-query-plan.md`
  summary: MCP run_recall remains a stub; portal slice AC targets /stations/scribe/ POST only.
  evidence: django_scribe_portal/mcp_asgi.run_recall returns synthetic completed payload without PortalClient recall job; out of Story 5.2 intent contract.
  location: src/shared/packages/django-scribe/src/django_scribe_portal/mcp_asgi.py
  origin: spec-deferred e7d4cd4629dc — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-08 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: closed
  resolution: Steward Story 119.2: run_recall runs `scribe recall` from the closed verb table (spec-pyforge-unifying-strategy CAP-20).

### DW-scribe-5-2-2: Real PortalClient.call through emit/verify/subprocess recall still lacks a golden-PEM integration test.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-owns-remaining-skill-persona-and-one-port/tickets/story-first-portal-slice-one-recall-query-plan.md`
  summary: Real PortalClient.call through emit/verify/subprocess recall still lacks a golden-PEM integration test.
  evidence: Follow-up patched chrome_home POST with mocked submit_recall; subprocess argv wiring in django_pyforge.assertion.client._grammar_recall remains unexercised in tests (grep shows no scribe recall PortalClient.call test).
  location: src/shared/packages/django-pyforge/src/django_pyforge/assertion/client.py
  origin: spec-deferred 789037494e0a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium (unverified)
  promoted: 2026-10-08 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — fixed: PortalClient.call runs scribe recall and the query follows -- (deferral burn-down, Story 41.2)

### DW-scribe-1-1: CLI capture tests omit MEMORY.md index assertions that library tests already cover.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-package-scaffold-direct-capture-into-team-memory-plan.md`
  summary: CLI capture tests omit MEMORY.md index assertions that library tests already cover.
  evidence: test_capture.py asserts memory_index_line counts; test_cli.py happy-path and slug-collision cases assert files only on current HEAD.
  location: src/shared/packages/pyforge-scribe/tests/unit/test_cli.py:113
  origin: spec-deferred a3531003945e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-08 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — fixed: the CLI happy path and the collision case assert the hub lines, and MEMORY.md stays put (deferral burn-down, Story 41.2)

### DW-scribe-1-1-2: No CLI test that capture without .claude/memory/ exits 2 and writes nothing.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-package-scaffold-direct-capture-into-team-memory-plan.md`
  summary: No CLI test that capture without .claude/memory/ exits 2 and writes nothing.
  evidence: test_missing_memory_root_fails_loudly_instead_of_auto_creating covers capture() only; graph compile has a CLI missing-root test on a different subcommand.
  location: src/shared/packages/pyforge-scribe/tests/unit/test_capture.py:162
  origin: spec-deferred e884592a0536 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-08 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-11-29 — fixed: capture without .claude/memory exits 2 and creates no directory (deferral burn-down, Story 41.2)

### DW-scribe-1-1-3: Optional hardening for rare OSError/UTF-8/Windows lock edge paths in capture().

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-team-memory-capture-promotion/tickets/story-package-scaffold-direct-capture-into-team-memory-plan.md`
  summary: Optional hardening for rare OSError/UTF-8/Windows lock edge paths in capture().
  evidence: Not in Story 1.1 I/O matrix; normal local capture path uses UTF-8 scaffold and stdlib locking already exercised by concurrency regression test.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py:411
  origin: spec-deferred e8e747ba4c1b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-10-08 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-scribe-103-3-1: The three apscheduler-backend tests in `tests/scripts/test_scribe_install_nightly_trigger.py` run in no CI step

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-ci-estate-and-environment-reports-say/tickets/story-pyforge-ci-is-stdlib-only-as-its-tasks-say-plan.md`
  summary: `test_apscheduler_backend_writes_runner_and_warns_no_persistence`, `test_apscheduler_backend_bakes_graphstore_owner` and `test_apscheduler_backend_refuses_cleanly_without_pixi` carry `@_needs_apscheduler` (a `skipif` on a `try: import apscheduler`). `apscheduler` is declared only in the `pyforge-scribe` feature (Story 8.1), and the only CI step that runs the file is the Detectors `scripts-suite` job, whose environments (`pyforge-ci`, `pyforge-doctor`, `pyforge-guild`) none carry it, so the three tests only ever skip. Steward Story 103.3's stdlib-only definition (the comment above `pyforge-ci = …` in `pixi.toml`) names this as its one exception. Follow-up, scribe's call: run the file (or those three tests) in a `pyforge-scribe` step, or declare `apscheduler` where a library step runs, or retire the backend's tests.
  evidence: Story 103.3 independent review of `b1270318ed`, finding 1 (2026-10-17). `tests/scripts/test_scribe_install_nightly_trigger.py:25`-`:35` (the try-import and `_needs_apscheduler`), `:252`, `:268`, `:282` (the three tests); `pixi.toml` `apscheduler = ">=3.11.3"` only under `[feature.pyforge-scribe.dependencies]`; `pixi list --frozen -e pyforge-guild` and `-e pyforge-doctor` carry no `apscheduler` (read at `40afdc3cf1`); `grep -rn scribe_install_nightly_trigger .github/workflows pixi.toml` names no test step.
  location: tests/scripts/test_scribe_install_nightly_trigger.py:252
  origin: steward Story 103.3 independent review, 2026-10-17 (finding 1; no implementation)
  owner: scribe
  severity: low
  promoted: 2026-10-17 — recorded with steward Story 103.3's review fixes
  status: open

### DW-scribe-29-1-1: 25 capabilities of the scribe flag inventory stay `unresolved`: the join cannot reach their code, so the CAP-7 retrofit cannot judge whether they are reachable at runtime.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-pre-rule-scribe-runtime-capability-sits-be/tickets/story-every-session-reads-one-derived-picture-of-the-b-plan.md`
  summary: 25 rows of `docs/governance/flag-inventory/pyforge-scribe.md` read `unresolved` after the join fix (doctor Story 51.1): 23 CAPs no story cites on a line naming the Spec, 2 whose Surface paths no longer exist. They are not the retrofit's debt (operator ruling R7 of 2026-10-26): a row the join cannot classify is a planning gap, not a capability known to be reachable.
  evidence: Regenerated 2026-10-26 on the fixed join (landed stories only, best class across citing stories). The residue is the inventory's blind spot by construction: a CAP joins only through a citing story's `Surface:` line in `tickets.toml` or a story spec's `Parent:` line. The follow-up shape is Doctor's: let the join also read each capability's own `verified:` sub-bullet citations (they name `file:line`), then re-measure; a station backfills `Surface:` lines only where a capability turns out runtime.
  location: docs/governance/flag-inventory/pyforge-scribe.md
  origin: spec-deferred — recorded by hand in the CAP-7 retrofit PR (operator ruling R7, 2026-10-26)
  severity: low
  promoted: 2026-10-26 — the retrofit chain commit
  status: resolved
  resolution: 2026-11-29 — already fixed: the flag inventory now reports 2 unresolved CAPs, not 25 (deferral burn-down, Story 41.1)

### DW-scribe-egm-2026-11-05-1: Nothing fails if the catalog's Read-on-trigger row leaves AGENTS.md (SCR-D-F1)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md`; EGM audit 2026-11-05 (marshal Story 113.18)
  summary: Nothing fails if the catalog's Read-on-trigger row leaves AGENTS.md (SCR-D-F1)
  evidence: a guard covers only typed counts in the bmad:context block (Story 23.2).
  location: src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
  origin: EGM audit 2026-11-05 (marshal Story 113.18)
  fix: add the pointer assertion to the parity test.
  owner: scribe
  severity: low
  promoted: 2026-11-05 — EGM audit landing (marshal Story 113.18)
  reason: deferred by triage: a test gap with no running failure.
  status: resolved
  resolution: 2026-11-29 — fixed: the parity test slices AGENTS.md from `## Read on trigger` to the next `## ` heading and requires a table row naming `docs/reference/bmad-estate-llms-full.md` there (`test_instruction_surface_parity.py::_read_on_trigger_rows`); `test_the_read_on_trigger_check_fails_when_only_the_row_is_removed` proves deleting the row fails it. (deferral burn-down, Story 41.2)

### DW-scribe-egm-2026-11-05-2: Four of the seven digested catalog sections have no drift test (SCR-M-F3)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md`; EGM audit 2026-11-05 (marshal Story 113.18)
  summary: Four of the seven digested catalog sections have no drift test (SCR-M-F3)
  evidence: only installed, skills and harness have a test that moves a source and expects exit 1.
  location: src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py
  origin: EGM audit 2026-11-05 (marshal Story 113.18)
  fix: add the four drift cases.
  owner: scribe
  severity: low
  promoted: 2026-11-05 — EGM audit landing (marshal Story 113.18)
  reason: deferred by triage: a test gap with no running failure.
  status: resolved
  resolution: 2026-11-29 — fixed: phases, suite, pins and cadence each have a drift case (deferral burn-down, Story 41.2)

### DW-scribe-egm-2026-11-05-3: Accepted finding RUL-A-F3 waits for the next bmad-project-context refresh

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md`; EGM audit 2026-11-05 (marshal Story 113.18)
  summary: Accepted finding RUL-A-F3 waits for the next bmad-project-context refresh
  evidence: the operator accepted the text 2026-11-05; the line sits in AGENTS.md's bmad:context block, which only a refresh may change, and a refresh re-verifies the whole block and stamps its date and SHA.
  location: AGENTS.md (bmad:context block, the Policy line on the foundry target tree)
  origin: EGM audit 2026-11-05 (marshal Story 113.18)
  fix: at the next bmad-project-context refresh, say 'never mint a lasting src/shared/packages/ package (a new package directory; files in an existing station package are not new paths)'.
  owner: scribe
  severity: low
  promoted: 2026-11-05 — EGM audit landing (marshal Story 113.18)
  reason: a full refresh is its own reviewed pass, and the line misleads nobody into a wrong write today.
  status: done
  resolution: Story 32.1 (32-1-agents-md-states-the-writer-lock-and-the-seed-as-the-operator-ruled-them), built 2026-11-11 on branch `cutover-readiness-2026-11-10`; closed by Story 31.3
  verified: AGENTS.md:31 — the Policy line reads "never mint a lasting `src/shared/packages/` package (a new package directory; files in an existing station package are not new paths)"; the `bmad:context` block was refreshed by `bmad-project-context` and stamped `Verified 2026-11-11 against 72f3e3158f` (AGENTS.md:6); Story 32.1's AC5 (`grep -c 'files in an existing station package are not new paths' AGENTS.md`) prints 1

### DW-scribe-cutover-2026-11-10-1: `scribe capture` has no `--supersedes` flag, so supersession stays library-only

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-scribe-spec-and-its-public-contract-say-what/tickets/story-the-scribe-spec-says-what-the-code-does-plan.md`; cutover-readiness audit 2026-11-10 (MUST 5)
  summary: `scribe capture` has no `--supersedes` flag, so spec-pyforge-scribe:CAP-2's supersession is reachable only through the library call `capture(supersedes=)`; no record under `.claude/memory/` carries a `supersedes:` line.
  evidence: `src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py:54` (`capture`) takes `supersedes`; `cli.py` has no flag for it (`grep -n supersedes cli.py` finds nothing); 0 of the 83 records under `.claude/memory/{feedback,project,reference}/` carry the field (measured 2026-11-11, after Story 32.2 moved 40 superseded receipts to the archive; the audit counted 0 of 119 at `82a2b18828`). The operator ruled on 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the second addendum) that the flag stays library-only in this change and a deferred row holds the ask; Story 31.2 made CAP-2 say the CLI door is not built.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py (capture_cmd)
  origin: cutover-readiness plan 2026-11-10, deferral row 1 (operator question 3); written by Story 31.3
  fix: a later dated entry on `docs/dreams/pyforge-scribe.md` asks for the CLI door and `bmad-agent-po` amends spec-pyforge-scribe:CAP-2; a Story then adds the flag (exclusive with `--promote` and `--transcripts`; exit 2 when the named record does not exist) behind its kill switch, records it in `contract.md`, and relinks the superseded records.
  owner: scribe
  severity: medium
  promoted: 2026-11-11 — Story 31.3 (cutover-readiness change, branch `cutover-readiness-2026-11-10`)
  reason: operator ruling 2026-11-10: library-only for now; a new flag is new public surface, and this change adds no product behaviour (ruling R4).
  status: open

### DW-scribe-cutover-2026-11-10-2: Five scribe tests skip in `-e pyforge-scribe` and run in no CI job

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-suite-is-an-oracle-a-second-root-can-ru/tickets/story-the-suite-splits-on-live-tree-and-postgres-and-n-plan.md`; cutover-readiness audit 2026-11-10 (SHOULD S2)
  summary: the plane GraphStore's four live round trips and the portal's cited-recall render skip in the only environment scribe's suite runs in, and no CI job runs them elsewhere.
  evidence: `src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plane.py:48`, `:79`, `:107` and `:127` `importorskip` duckdb and `pyforge.atlas.duckdb_writer`; `tests/meta/test_first_portal_slice.py:213` `importorskip`s django. Story 33.1's guard (`tests/meta/test_live_tree_split.py`) lists these skip sites by name, each with its reason, so a sixth cannot join silently. No CI environment carries scribe's suite together with atlas's DuckDB writer or with django.
  location: src/shared/packages/pyforge-scribe/tests/unit/test_graph_store_plane.py; src/shared/packages/pyforge-scribe/tests/meta/test_first_portal_slice.py:213
  origin: cutover-readiness plan 2026-11-10, deferral row 2; written by Story 31.3
  fix: run the round trips in a task whose environment holds scribe with duckdb and pyforge-atlas (`pyforge-foundry-full` does), or move them into atlas's suite; host the portal render in django-scribe's suite (a shared request to steward).
  owner: scribe (relay: steward, atlas)
  severity: low
  promoted: 2026-11-11 — Story 31.3 (cutover-readiness change, branch `cutover-readiness-2026-11-10`)
  reason: named blocker: environment composition and django-scribe's suite are steward's, the plane driver's writer is atlas's, and no environment carries the packages together in CI.
  resolution: 2026-11-25, steward Story 136.6 (branch `named-blocker-rows-2026-11-25`; operator ruling 2026-11-25 "All 22 rows"; "No new lane") - the five plane tests (five, not the four the row counted) and the portal render test run by node id through the pixi task scribe-plane-and-portal-test in -e pyforge-foundry-full, a step of the lint-types job; a skip fails the step. They still skip in -e pyforge-scribe, and the skip reasons and tests/meta/test_live_tree_split.py name the task that runs them.
  status: resolved

### DW-scribe-cutover-2026-11-10-3: The scribe PRD traces requirements to 9 of the Spec's 35 capabilities

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-scribe-spec-and-its-public-contract-say-what/tickets/story-the-scribe-planning-chain-follows-the-spec-plan.md`; cutover-readiness audit 2026-11-10 (SHOULD S5)
  summary: the PRD's requirement arrows reach spec-pyforge-scribe:CAP-1 to CAP-4, CAP-27, CAP-28 and CAP-33 to CAP-35; CAP-5 to CAP-26 and CAP-29 to CAP-32 have no requirement, and stories cite them directly.
  evidence: `prds/prd-pyforge-scribe-2026-07-25/prd.md` § 4: FR-1 to FR-17 and FR-51 to FR-54, each with one `← CAP-n` arrow (re-checked 2026-11-11 in Story 31.3's re-stamp). CHAIN-STANDARD § 2 asks that every requirement cite a defined capability; no rule or detector asks the reverse, and `fr-without-cap` is green.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/prd-pyforge-scribe-2026-07-25/prd-pyforge-scribe-2026-07-25.md
  origin: cutover-readiness plan 2026-11-10, deferral row 3; written by Story 31.3
  fix: re-derive the PRD through `bmad-agent-pm` so each capability a user can see has a traced requirement.
  owner: scribe
  severity: low
  promoted: 2026-11-11 — Story 31.3 (cutover-readiness change, branch `cutover-readiness-2026-11-10`)
  reason: no rule requires it, and a PRD re-derive is a planning effort of its own.
  status: open

### DW-scribe-cutover-2026-11-10-4: No scheduled pass re-derives each Spec from its memlog and compares it with the rendered file

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-and-the-seed/tickets/story-a-spec-that-is-behind-its-memlog-reds-scribe-s-l-plan.md`; cutover-readiness audit 2026-11-10 (SHOULD S6)
  summary: the seed is Dream plus memlog, but nothing re-derives each live the initiative ticket from its `.memlog.md` into scratch on a schedule and compares the result with the rendered file; `memlog-fidelity-check --compare` runs only by hand.
  evidence: `scripts/memlog_fidelity_check.py` (steward Story 44.13) checks that a memlog exists and offers `--compare` as a manual run; Story 32.3's `tests/meta/test_spec_not_behind_memlog.py` holds the deterministic half (a non-bookkeeping entry with no later render reds the suite) and cannot judge whether a render followed its entries faithfully.
  location: scripts/memlog_fidelity_check.py; src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py
  origin: cutover-readiness plan 2026-11-10, deferral row 4; written by Story 31.3
  fix: one operator-run comparison pass per release of the seed, its result recorded per Spec folder.
  owner: scribe (relay: steward Story 44.13)
  severity: medium
  promoted: 2026-11-11 — Story 31.3 (cutover-readiness change, branch `cutover-readiness-2026-11-10`)
  reason: the re-derive is an LLM session per Spec folder and is not deterministic, so it cannot run as a test.
  status: open

### DW-scribe-cutover-2026-11-10-5: `scribe index move-list` and its half of `scribe index refresh` stay in the code after spec-pyforge-scribe:CAP-34 retired

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-scribe-spec-and-its-public-contract-say-what/tickets/story-the-scribe-spec-says-what-the-code-does-plan.md`; operator ruling 2026-11-10 (second addendum)
  summary: CAP-34 is retired (`(retired 2026-11-10: ...)`): the package fold `scribe index move-list` was built for is retired by operator ruling 2 of 2026-11-10, no caller remains, and B does not rebuild it. The verb, its module and its test, and the move-list half of `scribe index refresh`, stay until a Story removes them.
  evidence: `src/shared/packages/pyforge-scribe/src/pyforge/scribe/extras/move_list.py`; `tests/unit/test_extras_move_list.py`; the `scribe index move-list` row of `specs/spec-pyforge-scribe/contract.md`, marked retired with CAP-34; spec-pyforge-scribe:CAP-33's off-mode runs `index build` then `index move-list`. No story of the cutover-readiness change plans the removal, so the ruling sends it here.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/extras/move_list.py
  origin: cutover-readiness plan 2026-11-10, deferral row 5 (operator question 4), as ruled in the second addendum; written by Story 31.3
  fix: a Story removes the verb, `extras/move_list.py`, its test and contract row, and the move-list half of `scribe index refresh` (CAP-33's text follows), then drops CAP-34's success clause.
  owner: scribe
  severity: low
  promoted: 2026-11-11 — Story 31.3 (cutover-readiness change, branch `cutover-readiness-2026-11-10`)
  reason: this change adds or removes no product behaviour (ruling R4); the removal is its own Story.
  status: open

### DW-scribe-cutover-2026-11-10-7: A contract change recorded as a bookkeeping memlog event passes the behind-memlog test

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-and-the-seed/tickets/story-a-spec-that-is-behind-its-memlog-reds-scribe-s-l-plan.md`; cutover-readiness audit 2026-11-10 (SHOULD S6)
  summary: `tests/meta/test_spec_not_behind_memlog.py` treats `Surface reconcile` and `Story N.M landed` events as bookkeeping, as `scripts/fleet_scan.py` classifies them, so a reconcile that says "no capability moves" while changing a capability's behaviour passes.
  evidence: the audit's own scribe case: the 2026-11-06 event that changed the portal recall argv of spec-pyforge-scribe:CAP-21 (`--` and an optional `--mode`) was recorded as a reconcile. The candidate rule (a reconcile naming a path a success clause names) fires on 268 of 2,356 reconcile events fleet-wide and still misses that case (measured at the 2026-11-10 plan).
  location: src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py
  origin: cutover-readiness plan 2026-11-10, deferral row 7; written by Story 31.3
  fix: the periodic re-derive comparison (DW-scribe-cutover-2026-11-10-4), or a memlog convention that a reconcile touching a capability's proof names the capability id.
  owner: scribe
  severity: low
  promoted: 2026-11-11 — Story 31.3 (cutover-readiness change, branch `cutover-readiness-2026-11-10`)
  reason: no deterministic rule separates such an event from a routine reconcile.
  status: closed
  resolution: 2026-11-29 — duplicate of DW-scribe-cutover-2026-11-10-4: the row's own remedy is that re-derive pass (deferral burn-down, Story 41.1)

### DW-scribe-cutover-2026-11-10-10: spec-pyforge-unifying-strategy:CAP-14 does not name the durable GraphStore's schema or the plane driver

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-scribe-spec-and-its-public-contract-say-what/tickets/story-the-scribe-spec-says-what-the-code-does-plan.md`; cutover-readiness audit 2026-11-10 (MUST 4, SHOULD S3)
  summary: no Spec names the four governed changesets that define `scribe_schema` or the DuckDB plane driver, so a rebuild cannot derive the durable store from any Spec; the capability is steward's, and scribe's Spec carries a decided Non-goal against a parallel one.
  evidence: `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md:406` (`CAP-14 — Scribe's graph outlives one file.`) names no driver and no schema (0 matches for `pyforge-scribe-1` on 2026-11-11); the changesets exist: `src/platform/db/changelog/changes/pyforge-scribe-{1-pgvector-extension,2-graph-nodes,3-app-role-grants,4-graph-nodes-stale-column}.sql`. Story 31.2 pointed scribe's Non-goal *Not CAP-14* at the steward capability and the changesets. Steward accepted the shared request as Story 124.5 (wave BUILD-7), which re-derives that Spec.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md (CAP-14)
  origin: cutover-readiness plan 2026-11-10, deferral row 10; written by Story 31.3
  fix: steward:S-124.5 amends spec-pyforge-unifying-strategy:CAP-14 to name the GraphStore port, its three drivers, the four changesets and the two driver tests; scribe closes this row when it lands.
  owner: scribe (relay: steward)
  severity: medium
  promoted: 2026-11-11 — Story 31.3 (cutover-readiness change, branch `cutover-readiness-2026-11-10`)
  reason: another station's Spec and files.
  status: resolved
  resolution: 2026-11-29 — already fixed: CAP-14 names the GraphStore port, three drivers and four changesets (the initiative ticket, Story 124.5, deferral burn-down, Story 41.1)

### DW-scribe-review-2026-11-24-1: Recall's stale guard never fires on the Postgres and plane stores

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-documentation-says-what-the-tree-does/tickets/story-the-shelf-the-front-doors-and-the-dossier-say-wh-plan.md` (found by the review that story carries)
  summary: reviewer-reported: `compiled_at` is set only when the store has that attribute, and `PostgresGraphStore` and `PlaneGraphStore` have none, so a stale answer is never withheld on the backends that serve `--semantic`. Also: `index refresh` fingerprints fewer targets than graphify ingests, so an edit under `src/platform/**` or `scripts/**` reads unchanged; the DSN split drops `sslmode`; lock and plugin errors escape as tracebacks.
  evidence: `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:241-242,1170`; `recall.py:299-302`; `cli.py:170-174,537,556-559`; `graph_store_pg.py:62-63`. All four reproduced 2026-11-25 by Story 35.1, each by a failing test before its fix; the commands and what each showed are the story spec's Reproduction record.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:241
  origin: the repository review of 2026-11-24 at main `7da08791f3` (nine read-only reviewers; findings marked reviewer-reported were not re-traced by the session lead); written by doctor Story 61.1
  fix: persist `compiled_at` in both stores; fingerprint every graphify target; keep the DSN query string.
  owner: scribe
  severity: medium
  promoted: 2026-11-24 — doctor Story 61.1 (the documentation review, branch `docs-verify-2026-11-24`)
  reason: a code, tooling or Spec change outside a documentation story's surface; each needs its own Story under the owning Spec (operator ruling 2026-09-29).
  resolution: 2026-11-25, branch `review-defects-2026-11-25` (scribe Story 35.1, `35-1-the-stale-guard-fires-on-every-store-and-refresh-the-dsn-and-the-cli-s-errors-follow-the-contract`; operator rulings of 2026-11-25 "can we close and complete these too" and, in session, "amend the scribe Spec too and restore that fix") — all four defects reproduced by a failing test against the tree before any fix, none ruled not a defect and none left open. (1) The stale guard on the PostgreSQL and plane stores: reproduced and fixed, with the Spec amended - `test_recall.py::test_every_store_keeps_compiled_at_across_commit_and_reload` and `::test_every_store_withholds_a_source_committed_after_compiled_at` exited 1 on the unchanged stores (`AttributeError: 'PostgresGraphStore' object has no attribute 'compiled_at'`, the same for `PlaneGraphStore`, and a node served after the later commit); both stores now keep the compile time as one reserved row (`models.COMPILED_AT_ROW_ID`) of the node relation they already have, DML only, with no column, relation or changeset, and the row is never a graph node; `spec-pyforge-scribe` CAP-26 is amended by a memlog correction and a re-derive of 2026-11-25, its non-goal "PostgreSQL / plane `compiled_at` columns" rewritten to a dedicated column or a schema change. (2) The refresh's fingerprinted targets: reproduced and fixed - `test_cli.py::test_index_refresh_fingerprints_every_graphify_target` exited 1 on the unchanged tree (an edit under `src/platform` read unchanged); a refresh with no `--target` fingerprints every target of `DEFAULT_GRAPHIFY_TARGETS` that exists. (3) The DSN's query string: reproduced and fixed - `test_graph_store_pg.py::test_postgres_dsn_keeps_query_string` exited 1 on the unchanged tree (the DSN was cut at its `?`); `_normalize_dsn` keeps it. (4) Lock and plugin errors as tracebacks: reproduced and fixed - `test_cli.py -k "lock_timeout or plugin_error"` exited 1 on the unchanged tree; the capture lock (`--type`/`--text` and `--promote`), the graph-store lock (`graph compile`, `index build`, both `index refresh` modes) and a `PluginError` from `open_graph_store` end as one line on stderr with exit 2, a code `contract.md` lists.
  status: resolved

### DW-scribe-35-1-1: The compiled scribe skill says only the flat-file store keeps the compile time

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-stale-guard-fires-on-every-store-and-refresh/tickets/story-the-stale-guard-fires-on-every-store-and-refresh-plan.md` (found by the review of that story)
  summary: the compiled station skill's staleness paragraph says recall withholds a node committed after `compiled_at` "where the store keeps one; the flat-file store does"; since Story 35.1 every shipped store keeps the compile time (flat file, PostgreSQL, plane), so the skill understates the behaviour, and its source citation for `models.py` predates that story's edit of the file.
  evidence: `.claude/skills/pyforge-scribe/active/pyforge-scribe/SKILL.md:78-89` (the paragraph; `[SRC:src/pyforge/scribe/models.py:L145-L157]` at line 79); `src/shared/packages/pyforge-scribe/src/pyforge/scribe/models.py:125-130` (`COMPILED_AT_ROW_ID`, added by Story 35.1, which moved the lines below it); `graph_store_pg.py` and `graph_store_plane.py` (each store's `compiled_at`).
  location: .claude/skills/pyforge-scribe/active/pyforge-scribe/SKILL.md:78
  origin: the independent review of scribe Story 35.1, 2026-11-25 (branch `review-defects-2026-11-25`); written by that story
  fix: run `skf-update-skill` on the `pyforge-scribe` skill so the staleness paragraph says every shipped store keeps the compile time (flat file, PostgreSQL, plane) and the source citation range for `models.py` is refreshed; never a hand edit of the compiled skill.
  owner: scribe
  severity: low
  promoted: 2026-11-25 — Story 35.1 (branch `review-defects-2026-11-25`)
  reason: named blocker: an SKF-compiled skill is regenerated by its own tool, operator-attended
  resolution: 2026-11-25, steward Story 134.3 (branch `open-rows-and-onboarding-2026-11-25`) - the compiled station skill was regenerated with skf-update-skill and exported (pyforge-scribe 0.1.1); [MANUAL] blocks are unchanged. The scribe skill's API reference was then corrected through skf-test-skill and skf-update-skill's test-report route (main's signature, index_move_list, the PlaneGraphStore constructor) and re-exported.
  status: resolved

### DW-scribe-37-3-1: The compiled scribe skill says capture appends to MEMORY.md

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-session-loads-the-hubs-not-every-record/tickets/story-scribe-capture-files-each-record-s-line-under-a-plan.md` (found by the review of Epic 37)
  summary: the compiled station skill says a direct capture writes "an index line on `MEMORY.md`" and that capture's write path is `.claude/memory/<type>/` "plus `MEMORY.md` index"; since Story 37.3 capture appends the line to a hub under `.claude/memory/hubs/` (`--hub`, default the type's own) and never writes `MEMORY.md`, and the skill does not list `--hub`.
  evidence: `.claude/skills/pyforge-scribe/active/pyforge-scribe/SKILL.md:229` and `:330`; `src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py` (module docstring, `_require_hub`, `_append_hub_line`).
  location: .claude/skills/pyforge-scribe/active/pyforge-scribe/SKILL.md:229
  origin: the independent review of scribe Epic 37, 2026-11-28 (branch `memory-two-tier-2026-11-28`); written by Story 37.3
  fix: run `skf-update-skill` on the `pyforge-scribe` skill so its capture workflow and architecture lines name the hub write path and `--hub`.
  owner: scribe
  severity: low
  promoted: 2026-11-28 — Story 37.3 (branch `memory-two-tier-2026-11-28`)
  reason: named blocker: an SKF-compiled skill is regenerated by its own tool, operator-attended
  resolution: 2026-11-28, scribe Story 38.1 (`38-1-the-scribe-station-skill-is-rebuilt-with-skf-update-skill`, branch `inbox-and-scribe-skill-2026-11-28`) - the compiled skill was rebuilt with skf-update-skill and exported as pyforge-scribe 0.1.3; it describes the hub write path, `--hub` and `--description`, and no longer says capture writes `MEMORY.md`.
  status: resolved

### DW-scribe-audit-2026-11-29-1: A scribe ledger row's origin line was hand-rewritten beyond status and resolution

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: A hand edit of the row beyond status and resolution: its `origin:` line was rewritten from 'ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)' to 'ingested from spec frontmatter by scripts/deferred_work_intake.py' (the promoted: line's wording). Not recorded in the Story 41.2 Spec Change Log; no reason given. `location:` is untouched.
  evidence: At HEAD on 2026-11-30 (re-read by scribe Story 42.2): Line 419 reads the original 'origin: spec-deferred e884592a0536 -- ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)'; git diff against the pre-PR main has no origin: line change. The audit's evidence: python3 row-level diff of the ledger at origin/main vs HEAD: the only field change beyond status/resolution in all four slice ledgers (herald, warden, doctor, scribe) is this line.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md
  origin: the PR #2460 audit of 2026-11-29, MINOR finding 55 of 74 (row DW-scribe-1-1-2, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md:419`); the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; minted by scribe Story 42.2
  fix: Restore the original origin: text, or record why in the story spec.
  severity: low
  status: resolved
  resolution: 2026-11-30 — already fixed: the row's `origin:` line reads as the intake wrote it, the `spec-deferred` marker with its fingerprint and "ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)" (_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md:420), and `git diff` against the pre-PR main of before that pull request shows no change of an `origin:` line.

### DW-scribe-audit-2026-11-29-2: The origin line was edited and 89 rows had blank-line churn, including a lost separator

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: A row line other than status:/resolution: was edited: the origin: line. Also 89 rows (marshal 34, steward 21, atlas 16, mason 16, herald 2) have blank-line-only churn, and marshal DW-FU-46-1 lost the blank line that separated it from DW-FU-46-1-2.
  evidence: At HEAD on 2026-11-30 (re-read by scribe Story 42.2): The origin: line is restored at line 419; git diff of every ledger against the pre-PR main shows only status:/resolution: edits plus new rows, with no blank-line churn. The audit's evidence: git diff origin/main..HEAD: '- origin: spec-deferred e884592a0536 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)' / '+ origin: spec-deferred e884592a0536 — ingested from spec frontmatter by scripts/deferred_work_intake.py' (commit ce96baa7ab). Marshal ledger line 7591 area: '-' blank line removed before '### DW-FU-46-1-2'.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md
  origin: the PR #2460 audit of 2026-11-29, MINOR finding 56 of 74 (row DW-scribe-1-1-2, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md:419`); the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; minted by scribe Story 42.2
  fix: Restore the original origin: line and the separating blank lines.
  severity: low
  status: resolved
  resolution: 2026-11-30 — already fixed: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md:419` — The origin: line is restored at line 419; git diff of every ledger against the pre-PR main shows only status:/resolution: edits plus new rows, with no blank-line churn.

### DW-scribe-audit-2026-11-29-3: The row closed as a duplicate drops the row's alternative remedy and a different symptom

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-rulings-and-the-lessons-reach-every-harness/tickets/story-the-audit-s-minors-and-reopened-rows-are-written-plan.md`
  summary: Closed as 'duplicate of DW-scribe-cutover-2026-11-10-4: the row's own remedy is that re-derive pass'. The row's fix is 'the periodic re-derive comparison (-4), OR a memlog convention that a reconcile touching a capability's proof names the capability id'; the resolution drops the OR. The defect (test_spec_not_behind_memlog treats reconcile events as bookkeeping) is a different symptom from -4's (no scheduled pass), and -4 stays open, so this is 'subsumed', not 'duplicate'.
  evidence: At HEAD on 2026-11-30 (re-read by scribe Story 42.2): DW-scribe-cutover-2026-11-10-7 is still 'status: closed' with 'duplicate of DW-scribe-cutover-2026-11-10-4: the row's own remedy is that re-derive pass'; the -4 text is unchanged. The audit's evidence: Row text lines 577-590 vs DW-scribe-cutover-2026-11-10-4 (status: open, fix: 'one operator-run comparison pass per release').
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md
  origin: the PR #2460 audit of 2026-11-29, MINOR finding 57 of 74 (row DW-scribe-cutover-2026-11-10-7, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/deferred-work-ledger.md:577`); the Tier-3 `AUDIT-FINDINGS.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only; minted by scribe Story 42.2
  fix: Acceptable to close if the resolution says 'subsumed by -4' and -4's text gains the reconcile-as-bookkeeping blind spot; otherwise leave open.
  severity: low
  status: open

### DW-scribe-43-3-1: Each loop home needs one `marshal adapters sync` after the tracked skill links land

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-the-curated-skills-reach-every-harness-through-o-plan.md`
  summary: Story 43.3 tracks eighteen curated skill links under `.agents/skills/` (force-added under the unchanged `/.agents/` ignore rule). Every loop home is a git worktree of this repository, so its first `marshal refresh` past the merge replaces the home's `.agents/skills` directory symlink with the tracked links. Its preflight then reds `MRS-CONFORM-001` until `marshal adapters sync <slug>` runs once for that home, which completes the per-skill tree beside the tracked links (marshal Story 136.4, Approach B). Only the operator runs it.
  evidence: `scripts/harness_projection.py` writes the links; `git ls-files -s .agents/skills` lists eighteen mode-120000 entries once 43.3 lands. Marshal Story 136.4 (`6eab68b882`) makes sync complete a tree of tracked per-skill links instead of refusing it (`MRS-ADP-007`), and conform checks each link; a home that has not run sync since the refresh still holds the old projection, which conform reads as a conflict.
  location: .agents/skills
  origin: scribe Story 43.3 step 11 (the re-review's M7, ruling D47; the coordinator's dedupe of 2026-11-30: this row is the one record of the act, marshal Story 136.4 cites it); minted by that Story
  fix: after the first `marshal refresh` past the merge, run `marshal adapters sync <slug>` once for each loop home `marshal homes` lists; then run each home's preflight.
  owner: scribe
  severity: low
  reason: named blocker: an operator act on each live loop home (the Story never runs `marshal adapters sync` against a live loop home)
  recorded: 2026-12-02
  status: open
  close_when: each loop home `marshal homes` lists has run `marshal adapters sync <slug>` once since the merge, and each home's preflight exits without `MRS-CONFORM-001`

### DW-scribe-43-2-1: Copilot, Codex and Devin cloud have no documented way to re-read the invariants card after compaction

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-a-compact-invariants-card-is-re-injected-after-c-plan.md`
  summary: Story 43.2 re-injects the invariants card (`.agents/rules/invariants-card.md`) after compaction only where a harness documents a mechanism. Copilot (cloud agent and CLI), Codex and Devin cloud document none: whether their custom instructions, `AGENTS.md` or hook output come back after compaction is not stated, so a session on them can lose the card's rules mid-run.
  evidence: harness capability matrix of 2026-11-29 (Tier-3 `harness-parity-research/01-harness-capability-matrix.md` under pyforge-steward's `implementation-artifacts/deferral-triage-2026-11-29/`, provenance only): Copilot `preCompact` is observational and `sessionStart` takes `additionalContext` at session start only (`01:220`, `:266-270`); Codex `PostCompact` exists, re-injection "docs silent" (`01:491-494`); Devin cloud "Docs silent for cloud" (`01:425-426`). Stories 158.3, 158.4 and 158.5, which own those harnesses' hook files, are blocked (ruling D31).
  location: .agents/rules/invariants-card.md
  origin: scribe Story 43.2 step 6 (ruling D6; the Fable review's B12, 2026-11-30); minted by that Story
  fix: when steward Stories 158.3 (Copilot), 158.4 (Codex) and 158.5 (Devin) unblock, re-read each vendor's current documentation; where a post-compaction hook or re-read is documented, wire the card through it in that Story and observe one compaction, as Story 43.2 did for Claude Code.
  owner: scribe
  severity: low
  reason: named blocker: Stories 158.3, 158.4 and 158.5 are blocked (D31) and land later, each in its own PR (D37)
  recorded: 2026-12-02
  status: open
  close_when: each of Copilot, Codex and Devin cloud either re-reads the card after an observed compaction, or its current documentation is re-read when its Story unblocks and still names no mechanism (then the row records that and stays open for the next re-check)

### DW-scribe-43-2-2: Cursor, Antigravity and Devin CLI carry the invariants card as an always-on rule, unverified after compaction

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-a-compact-invariants-card-is-re-injected-after-c-plan.md`
  summary: Cursor (`.cursor/rules/invariants-card.mdc`, `alwaysApply: true`, rendered by `scripts/harness_projection.py`), Antigravity (`.agents/rules/invariants-card.md`, `trigger: always_on`) and Devin CLI (the same `.mdc` rule, honoured at session start) load the invariants card as an always-on rule, but no vendor document states that such a rule survives compaction; only Claude Code's `SessionStart` `compact` hook is documented and observed.
  evidence: harness capability matrix of 2026-11-29 (Tier-3, provenance only, as in DW-scribe-43-2-1): Cursor's docs are silent on rule re-injection; a forum post says always-apply rules sit in a section summarization does not rewrite, and another says alwaysApply is sometimes not applied at conversation start (`01:43`, `:154-156`, `:163-165`); Antigravity says loaded rules "remain active" after `/compact` but does not describe re-injection (`01:296-297`, `:355-357`); Devin CLI applies the rule at session start, and its `PostCompaction` hook is unverified (`01:377-378`, `:392`, `:426`).
  location: .cursor/rules/invariants-card.mdc
  origin: scribe Story 43.2 step 6 (the Fable review's B12, 2026-11-30); minted by that Story
  fix: run one live compaction in each harness (`agy` `/compact`; `cursor-agent`, if it has on-demand compaction; Devin CLI), then ask the agent to quote card item 3; record each result with the harness version in this row, and wire Devin CLI's `PostCompaction` hook if the rule does not survive.
  owner: scribe
  severity: low
  reason: named blocker: a live session in each harness, attended (ruling D73: live checks go through the coordinator)
  recorded: 2026-12-02
  status: open
  close_when: each of Cursor, Antigravity and Devin CLI has one recorded compaction after which the agent quoted a card item, or a recorded observation that it did not and the mechanism that now carries the card

### DW-scribe-43-review-2026-12-02-1: the parity meta-test reads a hook registration as present from a substring of its command

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-the-parity-meta-test-checks-each-harness-s-caps-plan.md`
  summary: `hook_registration_breaks` accepts any command under the event key that contains the hook script's path, so a matcher of `^$`, an `echo` of the path, or a `NoSuchTool` matcher all leave `test_every_live_verified_harness_registers_the_hook` passing
  evidence: review mutations (three scratch edits, each exit 0); `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` `hook_registration_breaks`
  location: src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
  origin: Phase 3b independent review of marshal 136.1/136.2 and scribe 43.1-43.4 at `2d18f9b51c` (2026-12-02; `review-136-43.md` in the Phase 3 side-session notes), finding L1
  fix: give each harness the tool names its registering matcher must cover (Antigravity run_command, write_file, edit_file, call_mcp_tool; Claude Bash, Edit, Write, NotebookEdit and the MCP tools), require an interpreter token before the script path, and add a mutation case each
  owner: scribe
  severity: low
  status: open

### DW-scribe-43-review-2026-12-02-2: the moved Session guardrails section types a rule count no detector reads

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-the-agents-md-root-is-cut-under-a-16-kib-cap-plan.md`
  summary: `docs/reference/agents-md-on-trigger.md`'s moved § Session guardrails says "Twenty-one of this file's own rules", true today (24 session_denials, 21 plus 3 steward), but the next roster id makes it stale and nothing checks it
  evidence: `docs/reference/agents-md-on-trigger.md` § Session guardrails; `docs/governance/guild-roster.json` session_denials
  location: docs/reference/agents-md-on-trigger.md
  origin: Phase 3b independent review of marshal 136.1/136.2 and scribe 43.1-43.4 at `2d18f9b51c` (2026-12-02; `review-136-43.md` in the Phase 3 side-session notes), finding L4
  fix: reword the sentence to point at `session_denials` without a number at the next guardrails Story (steward 158.3 to 158.5), or add a governance-currency rule for typed counts there
  owner: scribe
  severity: low
  status: open

### DW-scribe-43-review-2026-12-02-3: the bmad:context provenance line carries words the approved block does not

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-the-agents-md-root-is-cut-under-a-16-kib-cap-plan.md`
  summary: `AGENTS.md`'s bmad:context provenance line adds ", the operator's approval under ruling D82" to the approved block.md's "(scribe Story 43.1 cut)"; everything else inside the markers matches the approved block line for line
  evidence: `AGENTS.md` the provenance line inside the bmad:context markers; the approved `block.md` (Phase 3 side-session notes, scribe-43-1-drafts)
  location: AGENTS.md
  origin: Phase 3b independent review of marshal 136.1/136.2 and scribe 43.1-43.4 at `2d18f9b51c` (2026-12-02; `review-136-43.md` in the Phase 3 side-session notes), finding L5
  fix: restore the approved wording at the next bmad-project-context refresh, or record the deviation in 43.1's Change Log
  owner: scribe
  severity: low
  status: open

### DW-scribe-43-review-2026-12-02-4: some dropped SKF gotchas survive only in older skill versions

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-the-agents-md-root-is-cut-under-a-16-kib-cap-plan.md`
  summary: the SKF house style (two gotchas a skill, D32) dropped about 36 of 58 prior gotcha items from the root; most still live in each active SKILL.md, but some (doctor "monitor requires --fleet", herald "deck exports needs --json", steward "MCP runs 3 read-only targets") survive only in older version directories' context-snippet.md
  evidence: the review's per-item script (scratch); `.claude/skills/pyforge-*/active/pyforge-*/SKILL.md`
  location: .claude/skills/pyforge-doctor/active/pyforge-doctor/SKILL.md; .claude/skills/pyforge-herald/active/pyforge-herald/SKILL.md; .claude/skills/pyforge-steward/active/pyforge-steward/SKILL.md
  origin: Phase 3b independent review of marshal 136.1/136.2 and scribe 43.1-43.4 at `2d18f9b51c` (2026-12-02; `review-136-43.md` in the Phase 3 side-session notes), finding L6
  fix: check through skf-update-skill that each dropped gotcha is stated in its active SKILL.md, and add the ones that are not
  owner: scribe
  severity: low
  status: open

### DW-scribe-43-review-2026-12-02-5: harness_projection.py --write exits 1 after it removes a retired link

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-reads-the-whole-contract-its-card/tickets/story-the-curated-skills-reach-every-harness-through-o-plan.md`
  summary: `check()` judges a retired link from git's index even when `require_tracked` is false, so `--write` prints drift and exits 1 after a successful removal, though its docstring says post-write reminders are not drift
  evidence: review reproduction in scratch (write rc 1); `scripts/harness_projection.py` `check`
  location: scripts/harness_projection.py
  origin: Phase 3b independent review of marshal 136.1/136.2 and scribe 43.1-43.4 at `2d18f9b51c` (2026-12-02; `review-136-43.md` in the Phase 3 side-session notes), finding L8
  fix: report a retired-but-still-indexed entry as a reminder after --write, or have --write run `git rm --cached` itself
  owner: scribe
  severity: low
  status: open

### DW-scribe-44-7: Marshal's projection of skills into a loop home (spec-pyforge-marshal:CAP-6) takes `.claude/skills`, which since steward Story 164.9 holds only links, as its canonical skill tree; it is marshal's to re-point onto `.agents/skills`, and each loop home's `marshal adapters sync` is an operator act this Story did not run.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-curated-skill-links-retire-and-the-parity-gu-plan.md`
  summary: Marshal's projection of skills into a loop home (spec-pyforge-marshal:CAP-6) takes `.claude/skills`, which since steward Story 164.9 holds only links, as its canonical skill tree; it is marshal's to re-point onto `.agents/skills`, and each loop home's `marshal adapters sync` is an operator act this Story did not run.
  evidence: 2026-12-12. Story 44.7's And names both as out of this Story: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py` `run_adapters_sync` projects skills into a loop home's tree, and `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/skill_projection.py` line 70 reads `CANONICAL_SKILL_TREE_REL = ".claude/skills"` (read by the lead session on 2026-12-12, after the review). Closes when marshal's projection reads the one real tree and the operator has re-synced each loop home.
  location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py:874
  origin: spec-deferred fd623ff90c91 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — the code half is done, `CANONICAL_SKILL_TREE_REL` now reads `.agents/skills` (src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/skill_projection.py:82); what remains is the operator's `marshal adapters sync` of each loop home, an operator act no session runs (the Story's own text); needs the operator

### DW-scribe-44-7-2: Steward's trigger map still declares `.agents/skills/**` and `.claude/skills/*/SKILL.md` as reads of `test_harness_projection.py`, which since this Story reads only the invariants card, the Cursor rule and the script.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-curated-skill-links-retire-and-the-parity-gu-plan.md`
  summary: Steward's trigger map still declares `.agents/skills/**` and `.claude/skills/*/SKILL.md` as reads of `test_harness_projection.py`, which since this Story reads only the invariants card, the Cursor rule and the script.
  evidence: 2026-12-12. `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` declares the five paths for the module; the test passes either way (67 passed on `472fdae4db`), so the declaration overstates the reads and hides nothing. It is steward's file, outside this Story's Surface. Closes when the row names only the card, the rule and the script.
  location: src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1898
  origin: spec-deferred c70f18d97dc5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — steward's trigger map still declares `.agents/skills/**` and `.claude/skills/*/SKILL.md` as reads of scribe's test_harness_projection.py (src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:2091-2092); the file is another station's, so the fix is in the shared-file proposals

### DW-scribe-44-8: The kept list's bound is 90 rows while the list holds 19, so the list can grow more than fourfold before `test_the_kept_list_stays_within_its_bound` fails; the bound should follow the list down as Story 44.9 archives the kept rows.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-a-meta-test-holds-team-memory-to-the-retired-nam-plan.md`
  summary: The kept list's bound is 90 rows while the list holds 19, so the list can grow more than fourfold before `test_the_kept_list_stays_within_its_bound` fails; the bound should follow the list down as Story 44.9 archives the kept rows.
  evidence: 2026-12-12, the separate review of Story 44.8. `KEPT_ROW_LIMIT = 90` is the union the Story counted on 2026-12-07 over whole records; the test's own reading finds 19 files, and the data file holds 19 kept rows. Closes when the bound is what the kept list holds after Story 44.9.
  location: src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:44
  origin: spec-deferred 3862aedfe5cd — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: the bound follows the list; `KEPT_ROW_LIMIT` is 7 (src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:47) and the kept list holds 7 rows, and the bound test fails above and below it (src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:257-261)

### DW-scribe-44-8-2: `hits` returns nothing for a memory folder that holds no hub and no record, so once the kept list is empty a wrong path would pass the live-tree test with no text judged; a floor on the hubs and records read closes it.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-a-meta-test-holds-team-memory-to-the-retired-nam-plan.md`
  summary: `hits` returns nothing for a memory folder that holds no hub and no record, so once the kept list is empty a wrong path would pass the live-tree test with no text judged; a floor on the hubs and records read closes it.
  evidence: 2026-12-12, the separate review of Story 44.8. `hits` globs `hubs/*.md` and each capture type's folder and adds nothing for a folder that is not there. The pass is not vacuous today: each of the 19 kept rows is a finding when its file is missing or no longer carries its name (`retired_name_findings`). Closes when the live-tree test asserts a floor on what it read, which Story 44.9 needs once it empties the kept list.
  location: src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:105
  origin: spec-deferred edd270491f64 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: the live test asserts a floor on what it read; `HUB_FLOOR` is 10 and `RECORD_FLOOR` is 200 (src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:50-51) and the live test adds `read_floor_findings` to its findings (src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:212)

### DW-scribe-44-3: Steward's adoption register still routes the 15 `mc-*` skills of manticore to herald, and the tree holds none of them.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-estate-catalog-reads-the-skills-lock-the-mod-plan.md`
  summary: Steward's adoption register still routes the 15 `mc-*` skills of manticore to herald, and the tree holds none of them.
  evidence: `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/adoption-register.md` line 37 has the row; `ls .agents/skills` lists no `mc-*` folder and `skills-lock.json` names none. The estate catalog quotes the register's cells as they read (AD-2), so it repeats the row. Fix: say in the row that the skills come with a manticore studio and are not installed here, or drop it, then regenerate the catalog.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/adoption-register.md:37
  origin: spec-deferred 9c5d369eec51 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-26 — still-open — the row still routes `mc-*` (_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/adoption-register.md:37)


### DW-scribe-44-3-2: The page's count of a module's skills counts every name the record lists, also one the tree does not hold, where v7's own reader counts the names present.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-estate-catalog-reads-the-skills-lock-the-mod-plan.md`
  summary: The page's count of a module's skills counts every name the record lists, also one the tree does not hold, where v7's own reader counts the names present.
  evidence: 2026-12-12, the separate review of Story 44.3, planted on a scratch clone: `bmad-ghost` added to the `skills` list of `bmod-method` makes § 1 read 14 and § 2 read 13. Line 954 takes `len(module.members)`; upstream filters to the names present (`.agents/skills/bmad/scripts/setup.py` line 1583). No record of the real tree lists an absent name. Closes when the count is of the names the tree holds, with that planted case as a test.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py:954
  origin: spec-deferred e53605575ff7 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — fixed: the module table's skill count is of the listed names the tree holds, as upstream filters them, so a name with no folder is not counted and section 1 agrees with section 2 (src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py:954), tested by `src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py::test_a_modules_skill_count_is_of_the_names_the_tree_holds`

### DW-scribe-44-3-3: Three edges of reading a module record differ from v7's own reader: a byte-order mark is refused, a record file git ignores inside a listed folder is still read, and two codes that differ only by case are two modules.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-estate-catalog-reads-the-skills-lock-the-mod-plan.md`
  summary: Three edges of reading a module record differ from v7's own reader: a byte-order mark is refused, a record file git ignores inside a listed folder is still read, and two codes that differ only by case are two modules.
  evidence: 2026-12-12, the separate review of Story 44.3, each planted on a scratch clone. A record is read as plain UTF-8 (line 456) where upstream reads `utf-8-sig`: a mark on `bmod-method/bmod.toml` gives exit 2, "not valid TOML" (it fails closed). A `bmod.toml` that git ignores inside a git-listed folder gives exit 0 and the same page, so "git-listed" is true of the folder and not of the record file. Upstream refuses two module codes that differ only by case (`setup.py` line 1753); the catalog renders two modules. None occurs on the real tree. Closes when each edge reads as upstream's does or is refused by name, with a test.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py:456
  origin: spec-deferred b4c7d2e5c2e9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — three edges, one row: the byte-order mark is a one-word change at src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py:456, but the git-ignored record file and the codes that differ only by case need new lines in `read_records` (:448) and `read_installed` (:462), and the compiled skill anchors `[AST:src/pyforge/scribe/catalog.py:L519]`, `:L580` and `:L601` below them in .agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/references/full-api-reference.md, so the change needs the anchors re-pointed (shared `.agents/**`, in the proposals); none occurs on the real tree

### DW-scribe-44-3-4: The guard that keeps a skill outside a module out of the phase table is held by no test.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-estate-catalog-reads-the-skills-lock-the-mod-plan.md`
  summary: The guard that keeps a skill outside a module out of the phase table is held by no test.
  evidence: 2026-12-12, the separate review of Story 44.3: with `skill.kind != KIND_MODULE` removed from `read_help` (line 585) all 55 cases of the catalog's test file pass. No clause of the Then binds it and no record of the real tree is affected. Closes when a case fails with the guard removed.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py:585
  origin: spec-deferred f0aaa24b231a — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-12 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — pinned: the guard that keeps a skill outside a module out of the phase table (`skill.kind != KIND_MODULE` in src/shared/packages/pyforge-scribe/src/pyforge/scribe/catalog.py:585) is now held by `src/shared/packages/pyforge-scribe/tests/unit/test_catalog_bmad_estate.py::test_a_skill_outside_every_module_is_kept_out_of_the_phase_table_though_its_record_holds_a_help_table`, which fails with the guard removed (planted mutant, exit 1)

### DW-scribe-44-2: `_scope_prefix` (`recall.py` line 134) is called for each node by `_citation_in_scope` (line 156), which costs about 4.2 s per 100,000 nodes, and no test pins the prefix's trailing `/`.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-a-scoped-planning-recall-admits-the-station-s-in-plan.md`
  summary: `_scope_prefix` (`recall.py` line 134) is called for each node by `_citation_in_scope` (line 156), which costs about 4.2 s per 100,000 nodes, and no test pins the prefix's trailing `/`.
  evidence: 2026-12-12, the separate review of Story 44.2. No owner Story is named by the review or by the lead session.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py:156
  origin: spec-deferred 471d8dbda3c6 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — fixed: a scoped recall resolves the scope's prefix once and passes it to the per-node scope test, not once for each node (src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py:246, src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py:156), tested by `src/shared/packages/pyforge-scribe/tests/unit/test_recall.py::test_a_scoped_recall_resolves_the_scope_prefix_once_and_not_for_each_node`; the prefix's trailing `/` is now pinned by `src/shared/packages/pyforge-scribe/tests/unit/test_recall.py::test_a_folder_whose_name_only_begins_like_an_initiatives_is_not_in_its_scope`, which fails with the `/` removed (planted mutant, exit 1)

### DW-scribe-44-10: Marshal's policy file still lists `.claude/docs/bmad-method-llms-full.txt`, one of the two 6.x files this Story retires

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-bmad-v7-snapshot-and-its-pointers-say-v7-is-plan.md`
  summary: Marshal's policy file still lists `.claude/docs/bmad-method-llms-full.txt`, one of the two 6.x files this Story retires
  evidence: 2026-12-12, the separate review of Story 44.10. `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml` line 279 names the file; the line is marshal's, outside this Story's Surface. Owner: marshal; the review names no Story.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml:279
  origin: spec-deferred c73f43af7b0f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-scribe-44-10-2: The record that BMAD v7 is not installed stays live beside the new record that it is, until the operator answers OQ-CAP-38-1; its hub line and the new one stand two lines apart

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-bmad-v7-snapshot-and-its-pointers-say-v7-is-plan.md`
  summary: The record that BMAD v7 is not installed stays live beside the new record that it is, until the operator answers OQ-CAP-38-1; its hub line and the new one stand two lines apart
  evidence: 2026-12-12, the separate review of Story 44.10. `.claude/memory/hubs/skills-tooling.md` line 22 links `bmad-v7-is-not-installed-here-before-any-work-that-names-v7` and line 27 links the new `bmad-v7-is-installed-here-before-work-that-names-a-bmad-skil`; the scribe CLI has no verb that archives a record. Owner: the operator. On the operator's yes, the record moves to the archive folder of reference records and line 22 goes.
  location: .claude/memory/hubs/skills-tooling.md:22
  origin: spec-deferred 227db9f8bef2 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-18 — already fixed by scribe Story 44.9 (done): the record that BMAD v7 is not installed is in the archive folder of reference records (bmad-v7-is-not-installed-here-before-any-work-that-names-v7.md:1) and its hub line is gone, so `.claude/memory/hubs/skills-tooling.md:25` names only the record that v7 is installed.

### DW-scribe-44-12: `pyforge.core.ticket_tree` reads each story file and plan strictly (`read_text(encoding="utf-8-sig")`), so an invalid byte raises a bare `UnicodeDecodeError` that names no file, and it reads an initiative whole, so one bad file fails `read_statuses` for every ticket of that initiative. The compile now degrades that initiative's ticket index and in-flight plans to one warning naming the file; a finer cost, only the bad file's own ticket, needs the reader to raise `TicketTreeError` naming the file... [truncated, 541 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-joins-plans-through-core-s-ticket-ro-plan.md`
  summary: `pyforge.core.ticket_tree` reads each story file and plan strictly (`read_text(encoding="utf-8-sig")`), so an invalid byte raises a bare `UnicodeDecodeError` that names no file, and it reads an initiative whole, so one bad file fails `read_statuses` for every ticket of that initiative. The compile now degrades that initiative's ticket index and in-flight plans to one warning naming the file; a finer cost, only the bad file's own ticket, needs the reader to raise `TicketTreeError` naming the file... [truncated, 541 chars total]
  evidence: 2026-12-12, `src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py` lines 122 (`_frontmatter`) and 146 (`_breakdown`) on `f12de1779b`; `compile.py` `_unreadable_ticket_files` (line 503 on `52b675d794`) finds the file the error does not name. `pyforge-core` is marshal's (Story 139.1), outside this Story's Surface. The separate review of Story 44.12 kept it low; owner: the core `ticket_tree` owner (marshal Epic 139), with no Story minted (the lead session's decision of 2026-12-12).
  location: src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:122
  origin: spec-deferred 8c31d604284e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — pyforge-core's reader still reads each file strictly, `read_text(encoding="utf-8-sig")` at src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:134 and :158, so an invalid byte still raises a bare `UnicodeDecodeError` that names no file; pyforge-core is marshal's (the row's own owner), so the fix is in the shared-file proposals

### DW-scribe-44-12-2: The compile's other file reads (memlogs, retrospectives, epic and initiative tickets, companion run folders, named docs) go through `_node_from_text_file` or `_node_from_planning_pointer`, which read with `errors="replace"`, so an invalid byte never aborts them, but a file that cannot be opened (a permission error) still aborts the whole compile. The Story's When names story files and plans only.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-joins-plans-through-core-s-ticket-ro-plan.md`
  summary: The compile's other file reads (memlogs, retrospectives, epic and initiative tickets, companion run folders, named docs) go through `_node_from_text_file` or `_node_from_planning_pointer`, which read with `errors="replace"`, so an invalid byte never aborts them, but a file that cannot be opened (a permission error) still aborts the whole compile. The Story's When names story files and plans only.
  evidence: 2026-12-12, `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py` on `52b675d794`: `_node_from_text_file` at line 831 reads at line 833 and `_node_from_planning_pointer` at line 691 reads at line 693, neither catching `OSError`; their callers catch nothing either, but the plan read this Story added (line 640). It stays a low deferral with no owner named (the lead session's decision of 2026-12-12).
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:833
  origin: spec-deferred 30431e1040d7 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — the other file reads still catch nothing: `_node_from_text_file` reads at src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:833 and `_node_from_planning_pointer` at :693; a per-file guard and its warning add lines before `source_committed_after` (:1184), which the compiled skill anchors at .agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/references/full-api-reference.md:119, so the lane may not make the change without that anchor re-pointed (shared `.agents/**`, in the proposals), and it touches seven surfaces, more than an hour

### DW-scribe-44-12-3: The package README says the compile reads "one pointer each for the ticket index"; past the pointer bound the index is now the numbered parts of one pointer (`part:<n>/<total>`), which the README does not say.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-joins-plans-through-core-s-ticket-ro-plan.md`
  summary: The package README says the compile reads "one pointer each for the ticket index"; past the pointer bound the index is now the numbered parts of one pointer (`part:<n>/<total>`), which the README does not say.
  evidence: 2026-12-12, `src/shared/packages/pyforge-scribe/README.md` lines 60 to 64 on `52b675d794`; the README is outside this Story's Surface. It joins the two docs deferrals of Story 44.1 (the lead session's decision of 2026-12-12).
  location: src/shared/packages/pyforge-scribe/README.md:63
  origin: spec-deferred c1fcf01dc365 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — corrected: the package README now says the ticket index is the numbered parts of one pointer (`part:<n>/<total>`) once its titles pass the pointer bound, and that each capability section of an open initiative's companion is a node (src/shared/packages/pyforge-scribe/README.md:63-68)

### DW-scribe-44-12-4: `_pointer_parts` leaves each part the room the bound leaves after the head, so a head over about 3,900 characters (the path and the initiative ticket's title) gives parts over the 4,000-character bound, and an index with no epic or ticket line whose head alone is over the bound gives no part, so no node and no warning. The head is a repository-relative path and a title, far short of that in any real tree.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-joins-plans-through-core-s-ticket-ro-plan.md`
  summary: `_pointer_parts` leaves each part the room the bound leaves after the head, so a head over about 3,900 characters (the path and the initiative ticket's title) gives parts over the 4,000-character bound, and an index with no epic or ticket line whose head alone is over the bound gives no part, so no node and no warning. The head is a repository-relative path and a title, far short of that in any real tree.
  evidence: 2026-12-12, `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py` line 1337 on `0805116039` (`room = _MAX_POINTER_TEXT_CHARS - len("\n".join(head)) - ...`), measured by calling `_pointer_parts`: a head of 3,954 characters with 39 lines of about 66 gives 39 parts, the longest 4,042; a head of 4,040 characters with empty sections gives 0 parts. The reviewer of this Story found it, and the re-review's caveat on the capability text is this line: "each part at most 4,000 characters" holds for a head under about 3,900 characters.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1337
  origin: spec-deferred 148c54204cb3 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — the fix is written and tested (the head line cuts the title at 120 characters, patch kept in the lane's scratch folder) but `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` exits 1 on any fix in compile.py while Story 45.4's commit, which changed the hunks at src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:613 and :618, is in the window as an unpinned preparatory hunk; the line stays as it reads at src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1367 until that commit is on origin/main, when the patch applies as it is

### DW-scribe-44-1: `docs/how-to/schedule-the-scribe-nightly-compile.md` (lines 42 to 47) says the compile reads retros and in-flight story specs, the earlier store's surfaces; it should name the ticket tree as the compile's module docstring now does. It lists no compile source, so `docs-currency` does not red it.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-reads-the-planning-store-as-the-tick-plan.md`
  summary: `docs/how-to/schedule-the-scribe-nightly-compile.md` (lines 42 to 47) says the compile reads retros and in-flight story specs, the earlier store's surfaces; it should name the ticket tree as the compile's module docstring now does. It lists no compile source, so `docs-currency` does not red it.
  evidence: 2026-12-12, read on `13de5b8393`: the page's text points at "the later additions the `compile.py` module docstring lists", whose lines 6 to 12 this Story rewrote. Outside this Story's Surface.
  location: docs/how-to/schedule-the-scribe-nightly-compile.md:44
  origin: spec-deferred bdfb4e26e203 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — corrected: the page's list of what the compile reads now names the planning store read as the BMAD v7 ticket tree (open initiative tickets and their capability sections, in-flight plans, epic retrospectives and planning pointers), as the module docstring does (docs/how-to/schedule-the-scribe-nightly-compile.md:46, src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:11)

### DW-scribe-44-1-2: `docs/reference/agent-memory-lifecycle.md` (line 48) says `scribe graph compile` rebuilds the graph from "the Spec memlogs, git history, retros and CHANGELOGs"; it should say the compile reads the planning store as the ticket tree. It lists `compile.py` and `cli.py` under `sources:` with `verified: 2026-12-12`, so `docs-currency` does not red it today.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-reads-the-planning-store-as-the-tick-plan.md`
  summary: `docs/reference/agent-memory-lifecycle.md` (line 48) says `scribe graph compile` rebuilds the graph from "the Spec memlogs, git history, retros and CHANGELOGs"; it should say the compile reads the planning store as the ticket tree. It lists `compile.py` and `cli.py` under `sources:` with `verified: 2026-12-12`, so `docs-currency` does not red it today.
  evidence: 2026-12-12, read on `13de5b8393`; `docs-currency` on `0758726639` names no finding for the page. Outside this Story's Surface.
  location: docs/reference/agent-memory-lifecycle.md:48
  origin: spec-deferred 8da77e2437e9 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — corrected: the page now says the compile rebuilds the graph from `.claude/memory/`, git history, CHANGELOGs and the planning store read as the BMAD v7 ticket tree, and its verified date moves to 2026-12-19 so the docs-currency check reads the page as current against compile.py (docs/reference/agent-memory-lifecycle.md:48, docs/reference/agent-memory-lifecycle.md:8)

### DW-scribe-44-1-3: The compile finds a ticket's plan by its own rule, `compile.py` line 1251 in `_in_flight_plans` (line 1241, with `_LEAF_TICKET_TYPES` at line 453): a `*.md` of a `tickets/` folder whose frontmatter names a `ticket` and whose `type` is not `story`, `spike` or `bug`. That repeats the ticket-tree reader's rule for a plan, and the compile counts an in-flight plan that joins no ticket, where the reader skips it. `pyforge.core.ticket_tree.TicketRow` now carries the `story` and `plan` paths (landed on... [truncated, 619 chars total]

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-reads-the-planning-store-as-the-tick-plan.md`
  summary: The compile finds a ticket's plan by its own rule, `compile.py` line 1251 in `_in_flight_plans` (line 1241, with `_LEAF_TICKET_TYPES` at line 453): a `*.md` of a `tickets/` folder whose frontmatter names a `ticket` and whose `type` is not `story`, `spike` or `bug`. That repeats the ticket-tree reader's rule for a plan, and the compile counts an in-flight plan that joins no ticket, where the reader skips it. `pyforge.core.ticket_tree.TicketRow` now carries the `story` and `plan` paths (landed on... [truncated, 619 chars total]
  evidence: 2026-12-12, the separate review of Story 44.1. Read again on the wave's branch at `f12de1779b`: line 1251 holds the rule above. Owner: scribe Story 44.12, minted by the lead session on 2026-12-12 and in build, which reads in-flight plans from `TicketRow.plan`, so that a plan that joins no ticket yields no node. The plan named no owner before, since no Story of Epic 44 after this one had `compile.py` on its Surface.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1251
  origin: spec-deferred 4e30374f81cc — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: the compile no longer finds a plan by a rule of its own; `_in_flight_plans` and `_LEAF_TICKET_TYPES` are gone and each in-flight plan is read from `TicketRow.plan` of the ticket-tree reader, so a plan that joins no ticket yields no node (src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:625-642, row.plan at :636; scribe Story 44.12), held by `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py::test_in_flight_plans_compile_and_no_other_story_does`

### DW-scribe-44-1-4: The ticket-index pointer is cut at the 4,000-character pointer bound (`_MAX_POINTER_TEXT_CHARS`, applied at `compile.py` line 1297), so on the real converted tree the entry titles are dropped from the pointer of seven of the eight initiatives that have a ticket index; their indexes hold 103 to 660 entries.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-reads-the-planning-store-as-the-tick-plan.md`
  summary: The ticket-index pointer is cut at the 4,000-character pointer bound (`_MAX_POINTER_TEXT_CHARS`, applied at `compile.py` line 1297), so on the real converted tree the entry titles are dropped from the pointer of seven of the eight initiatives that have a ticket index; their indexes hold 103 to 660 entries.
  evidence: 2026-12-12, the separate review of Story 44.1. The lead session kept this a deferral and not a send-back: the Then is met on the kit-built fixture, an index of 103 to 660 entries cannot fit the existing 4,000-character bound, and every epic has its own pointer. Owner: scribe Story 44.12, which gives the index a bound of its own or one pointer for each epic, so that every entry title is in the compiled graph.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1297
  origin: spec-deferred cab8d2741791 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: the ticket index is no longer cut at the pointer bound; past it the index is the numbered parts of one pointer, each within the bound and each cited at the index, so every entry title reaches the compiled graph (src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1341 and :1384; scribe Story 44.12), held by `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py::test_the_ids_of_a_large_index_are_the_plain_id_then_three_digit_parts_in_the_stores_order`

### DW-scribe-44-1-5: The compile reads a ticket index under `except (tomllib.TOMLDecodeError, ticket_tree.TicketTreeError)` (`compile.py` lines 1283 and 1284), which misses the `UnicodeDecodeError` that `read_statuses` raises on a file with an invalid UTF-8 byte, so one such file crashes the whole compile. The earlier store's compile read with `errors="replace"`.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-reads-the-planning-store-as-the-tick-plan.md`
  summary: The compile reads a ticket index under `except (tomllib.TOMLDecodeError, ticket_tree.TicketTreeError)` (`compile.py` lines 1283 and 1284), which misses the `UnicodeDecodeError` that `read_statuses` raises on a file with an invalid UTF-8 byte, so one such file crashes the whole compile. The earlier store's compile read with `errors="replace"`.
  evidence: 2026-12-12, the separate review of Story 44.1. Owner: scribe Story 44.12, which turns a file the compile cannot read into a warning that names it and lets the compile finish with the other nodes.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1284
  origin: spec-deferred 45383180bf29 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: the compile reads the ticket index under `except (tomllib.TOMLDecodeError, UnicodeDecodeError, OSError)` and the ticket rows under `except (ticket_tree.TicketTreeError, UnicodeDecodeError, OSError)`, each a warning that names the file and lets the compile finish (src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1355 and :495; scribe Story 44.12), held by `src/shared/packages/pyforge-scribe/tests/unit/test_compile.py::test_a_story_file_or_plan_that_cannot_be_read_costs_a_warning_naming_it_and_the_compile_exits_0`

### DW-scribe-44-1-6: `tests/meta/test_no_store_path_literals.py` scans each line for the three names (`NAMES`, line 23; the scan, line 54), so a literal split across two strings passes, and scribe's `README.md` and `ops/` folder are not scanned. The AST check of `recall.py` in `test_recall.py` has the same gap for a concatenated `"_bmad-output/" + "projects/"`.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-compile-reads-the-planning-store-as-the-tick-plan.md`
  summary: `tests/meta/test_no_store_path_literals.py` scans each line for the three names (`NAMES`, line 23; the scan, line 54), so a literal split across two strings passes, and scribe's `README.md` and `ops/` folder are not scanned. The AST check of `recall.py` in `test_recall.py` has the same gap for a concatenated `"_bmad-output/" + "projects/"`.
  evidence: 2026-12-12, the separate review of Story 44.1. No owner Story is named by the review or by the lead session.
  location: src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py:54
  origin: spec-deferred 7b0262b4b7af — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — pinned: the package scan now reads the package's README.md and `ops/` folder as well as `src/` and `tests/` (src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py:25-26) and finds a name that a Python source splits across strings, by the line that starts the split (`split_name_lines`, src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py:76), as `src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py::test_a_planted_name_in_the_readme_or_the_ops_folder_is_named` and `src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py::test_a_name_split_across_two_strings_is_named_by_the_line_that_starts_it` plant them, each failing when its reading is removed (three planted mutants, exit 1); the AST check of recall.py folds a sum of constants too (src/shared/packages/pyforge-scribe/tests/unit/test_recall.py:835), and `src/shared/packages/pyforge-scribe/tests/unit/test_recall.py::test_the_constant_check_names_the_line_of_a_planted_constant` plants a sum of two and of three, which failed before (exit 1)

### DW-scribe-44-4: The memlog test carries its own reading of a container ticket's requirement and invariant sections (`ticket_lines`), a near copy of `section_lines` in v7's ticket script, because that script is a `uv` script that needs PyYAML and `pyforge.core` holds no reader of a container's lines; the two can drift (a fence whose info string holds a backtick is one case they read differently).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-memlog-and-contract-tests-follow-the-store-a-plan.md`
  summary: The memlog test carries its own reading of a container ticket's requirement and invariant sections (`ticket_lines`), a near copy of `section_lines` in v7's ticket script, because that script is a `uv` script that needs PyYAML and `pyforge.core` holds no reader of a container's lines; the two can drift (a fence whose info string holds a backtick is one case they read differently).
  evidence: 2026-12-12, the build of Story 44.4. `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py` reads the sections named by `LINE_SECTIONS`; the script's header declares `dependencies = ["pyyaml>=6.0.2,<7"]` and its `_container_invariants` and `declared_spec_items` read the same sections through `section_lines`. Closes when `pyforge.core` (marshal) offers a reader of a container's requirement and invariant lines and the test imports it.
  location: src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py:122
  origin: spec-deferred 3c61e1f8c0c5 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — `pyforge.core` still holds no reader of a container's requirement and invariant lines (a search of src/shared/packages/pyforge-core/src for one finds none, read 2026-12-19), so the test keeps its own `ticket_lines` (src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py:122); the row closes when marshal's pyforge-core offers the reader, which is another station's code

### DW-scribe-44-4-2: The shape checks of `load_known` (an object of initiative to rows, each row with the four keys and an initiative owner) have no test that plants a known-rows file of a wrong shape.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-memlog-and-contract-tests-follow-the-store-a-plan.md`
  summary: The shape checks of `load_known` (an object of initiative to rows, each row with the four keys and an initiative owner) have no test that plants a known-rows file of a wrong shape.
  evidence: 2026-12-12, the separate review of Story 44.4. Its mutants R21 and R22, which weaken those checks, survived; the checks are older than this Story. The asserts are on lines 214 to 221 of `tests/meta/test_spec_not_behind_memlog.py`, and the known-rows file holds `{}`, so no live case reaches them. A case that writes a wrong-shaped file to a scratch path and calls `load_known` closes it.
  location: src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py:214
  origin: spec-deferred ddd6771361d8 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — pinned: `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py::test_load_known_refuses_a_file_of_the_wrong_shape` plants a known-rows file of each wrong shape (not an object, a key that names no initiative, an empty or non-list rows value, a row with missing or extra keys, an unknown owner) against the checks of `load_known` (src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py:211), and each of five planted mutants that weaken one check fails it (exit 1)

### DW-scribe-44-6: Five docs pages outside this Story still link to the chain standard under `docs/governance/`, which steward Story 164.10 moved into the guild's initiative; the docs-site link check exits 1 on them (not on this Story's two pages).

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-on-trigger-and-notes-pages-and-the-harness-r-plan.md`
  summary: Five docs pages outside this Story still link to the chain standard under `docs/governance/`, which steward Story 164.10 moved into the guild's initiative; the docs-site link check exits 1 on them (not on this Story's two pages).
  evidence: 2026-12-16, the build of Story 44.6. `node docs-site/scripts/validate-doc-links.js` names `docs/MAP.md` (generated), `docs/dreams/one-chain-per-station.md`, `docs/explanation/one-chain-lock-and-mop.md`, `docs/how-to/driving-a-pyforge-station-backlog.md` and `docs/how-to/one-chain-station-ops.md`, each linking `governance/spec-one-chain-per-station/CHAIN-STANDARD.md`; the chain standard is now `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`. None of the five changed in this Story. Closes when each links the moved standard and `docs/MAP.md` is regenerated.
  location: docs/how-to/one-chain-station-ops.md:1
  origin: spec-deferred ebad134dc05e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: none of the five pages links the chain standard at its old place; docs/how-to/one-chain-station-ops.md:3 names the moved standard, `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`, and `node docs-site/scripts/validate-doc-links.js` exits 0 (all links valid, read 2026-12-19)

### DW-scribe-44-6-2: `governance-currency` still reds four references of `_bmad-output/EXEMPLAR-STANDARD.md` (marshal's, Story 32.1's Surface): a Spec folder under `docs/governance/` the fold removed and three planning skills of the earlier release that v7 removed.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-on-trigger-and-notes-pages-and-the-harness-r-plan.md`
  summary: `governance-currency` still reds four references of `_bmad-output/EXEMPLAR-STANDARD.md` (marshal's, Story 32.1's Surface): a Spec folder under `docs/governance/` the fold removed and three planning skills of the earlier release that v7 removed.
  evidence: 2026-12-16, the build of Story 44.6. `python scripts/governance_currency_check.py` names `_bmad-output/EXEMPLAR-STANDARD.md` lines 164 (the charter's Spec folder under `docs/`), 170 (the PRD skill of that release), 171 and 390 (its architecture skill). No Story of the move names the file; the full check exits 1 on it, on five lines of `AGENTS.md` (Story 44.5's) and on marshal's moved `SYNC-RUNBOOK.md` (marshal Story 139.15's).
  location: _bmad-output/EXEMPLAR-STANDARD.md:164
  origin: spec-deferred e48c39176deb — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: `python scripts/governance_currency_check.py` exits 0 (every skill, script and path named in 14 governed documents resolves, read 2026-12-19), and _bmad-output/EXEMPLAR-STANDARD.md:164 now reads the charter Spec as folded into the guild

### DW-scribe-44-6-3: `AGENTS.md` still states the earlier store's chain in the lines the on-trigger page now leads (Specs, the epic list file, the sprint-ledger sync and the earlier store's tiers), and the text handed for line 140 would red the Read-on-trigger parity test

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-on-trigger-and-notes-pages-and-the-harness-r-plan.md`
  summary: `AGENTS.md` still states the earlier store's chain in the lines the on-trigger page now leads (Specs, the epic list file, the sprint-ledger sync and the earlier store's tiers), and the text handed for line 140 would red the Read-on-trigger parity test
  evidence: 2026-12-12, the separate review of Story 44.6. `AGENTS.md` lines 8, 11, 27, 65, 66 and 105 (and, beside them, 114 and 115) state the earlier store's chain; the text handed for line 140 reds `test_agents_md_points_once_at_the_on_trigger_index` because `_kept_when_cells` (`test_instruction_surface_parity.py` line 1119) reads the merge base's cell. Owner: Story 44.5, which changes the guard with the text.
  location: AGENTS.md:8
  origin: spec-deferred b6633c7a9de7 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: AGENTS.md no longer states the earlier store's chain in the lines the row names; AGENTS.md:5 opens the Dream-first workflow and AGENTS.md:12 states the v7 form of the project rule, and the file names no epic list file, sprint ledger sync or planning-folder tier (read 2026-12-19); the text handed for line 140 is moot, `_kept_when_cells` (src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py:1139) reading the merge base's cell as before

### DW-scribe-44-6-4: A bare `CAP-17` stays in a line of the on-trigger page, which the parity guard does not judge (a bare id is not read)

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-on-trigger-and-notes-pages-and-the-harness-r-plan.md`
  summary: A bare `CAP-17` stays in a line of the on-trigger page, which the parity guard does not judge (a bare id is not read)
  evidence: 2026-12-12, the separate review of Story 44.6, which named line 84 before its fix deleted three lines above it. `docs/reference/agents-md-on-trigger.md` line 81 reads "2026-09-12, minted on the CAP-17 run-state gap". No owner is named.
  location: docs/reference/agents-md-on-trigger.md:81
  origin: spec-deferred 8cabcd6b2b69 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: docs/reference/agents-md-on-trigger.md:81 now reads `UNIFY-CAP-17`, a prefixed id, where the row found a bare `CAP-17`

### DW-scribe-44-6-5: An unterminated `governance-currency:ignore-start` marker leaves the rest of its file unjudged, in the parity guard and in `governance_currency_check.py`

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-on-trigger-and-notes-pages-and-the-harness-r-plan.md`
  summary: An unterminated `governance-currency:ignore-start` marker leaves the rest of its file unjudged, in the parity guard and in `governance_currency_check.py`
  evidence: 2026-12-12, the separate review of Story 44.6. `scripts/governance_currency_check.py` reads a region from `_IGNORE_START` (line 102) to its end marker; no check names a start with no end, and the review planted one that no guard named. No owner is named.
  location: scripts/governance_currency_check.py:102
  origin: spec-deferred 72904c6aab0b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — the row has two halves and the second is not scribe's: `_strip_ignored` of scripts/governance_currency_check.py:115 still blanks every line after an ignore-start with no end marker (the guild's script, in the proposals with its exact change); scribe's half, `live_lines` of src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py:1363, is left with it so that one change closes both

### DW-scribe-44-6-6: The scribe live job's path filter and `scribe_live_paths` do not name `docs/reference/agent-instruction-notes.md`, which the parity module now reads

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-on-trigger-and-notes-pages-and-the-harness-r-plan.md`
  summary: The scribe live job's path filter and `scribe_live_paths` do not name `docs/reference/agent-instruction-notes.md`, which the parity module now reads
  evidence: 2026-12-12, the separate review of Story 44.6, kept by the build's own note: one new line inside the already failing `test_every_read_and_declared_glob_fires_its_job` reads `scribe_live: read docs/reference/agent-instruction-notes.md`. `.github/workflows/pyforge-station-tests.yml` lists the page in an earlier job's list (line 456) and not in `scribe_live_paths` (line 467). Owner: the wave's integration change (the lead session's), which adds the root handoff.
  location: .github/workflows/pyforge-station-tests.yml:467
  origin: spec-deferred 1bdd88beca50 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: .github/workflows/pyforge-station-tests.yml:506 lists docs/reference/agent-instruction-notes.md inside `scribe_live_paths` (opened at :472), so the scribe live job's path filter names the page the parity module reads

### DW-scribe-44-6-7: The Known pitfalls body of the on-trigger page has no stray-line guard, so a line like the six `NEW` lines the review found there would pass

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-on-trigger-and-notes-pages-and-the-harness-r-plan.md`
  summary: The Known pitfalls body of the on-trigger page has no stray-line guard, so a line like the six `NEW` lines the review found there would pass
  evidence: 2026-12-12, the narrow re-review of Story 44.6's fix. `index_stray_lines` (`src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py` line 1219) reads the `## Index` section only; the fix deleted the three stray lines before pitfall headings and no guard holds that region. A later scribe fix; no Story is named.
  location: src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py:1219
  origin: spec-deferred 2d0b3df15e3b — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — pinned: `pitfall_stray_lines` (src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py:1282) holds the `## Known pitfalls` body to headings, bullets and their wrapped lines, `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py::test_the_on_trigger_known_pitfalls_hold_only_headings_and_bullets` judges the live page and `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py::test_pitfall_stray_line_guard_names_each_break` plants a stray line before a heading, after a bullet and as a paragraph; a mutant guard that finds nothing fails three of its cases (exit 1)

### DW-scribe-44-5: Two of marshal's seed templates still name the Spec skill of the earlier release, which v7 removed, so the Story's one grep of the retired names over the root's three sections and the three templates finds three lines, all in the templates.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-root-contract-claude-md-and-the-invariants-c-plan.md`
  summary: Two of marshal's seed templates still name the Spec skill of the earlier release, which v7 removed, so the Story's one grep of the retired names over the root's three sections and the three templates finds three lines, all in the templates.
  evidence: 2026-12-16, the build of scribe Story 44.5. The grep names `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/dream-first-workflow.md.j2` lines 3 and 10 and `portability-contract.md.j2` line 5; `tiers.md.j2` and the root's three sections name none. The templates are marshal's (Story 139.17 moved them and reads `done`); no folder of that skill sits under `.agents/skills/`. Closes when the templates name the initiative ticket written through `bmad-agent-po` instead. The separate review named Story 139.17's follow-up or the lead session as the owner.
  location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/dream-first-workflow.md.j2:3
  origin: spec-deferred 6d34977d5b27 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: medium
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-26 — obsolete: the templates name the initiative's own file and `bmad-agent-po` (src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/dream-first-workflow.md.j2:3 and :13, src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/portability-contract.md.j2:5), and `git grep` for the removed skill's name over src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates finds nothing (exit 1, read 2026-12-26)
  verified: 2026-12-19 — still-open — marshal's seed templates still name that skill: src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/dream-first-workflow.md.j2:3 and :10 and src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/portability-contract.md.j2:5; they are another station's code, so the fix is in the shared-file proposals, not in this lane

### DW-scribe-44-5-2: The block's Policy line and the card's item 11 still forbid flipping "a ledger `blocked` key"; in v7 the sprint ledger is gone and `blocked` is a plan's `status`, so the clause names a key no file holds.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-root-contract-claude-md-and-the-invariants-c-plan.md`
  summary: The block's Policy line and the card's item 11 still forbid flipping "a ledger `blocked` key"; in v7 the sprint ledger is gone and `blocked` is a plan's `status`, so the clause names a key no file holds.
  evidence: 2026-12-16, the build of scribe Story 44.5. `AGENTS.md` line 36 (inside the `bmad:context` block) reads "Never flip a ledger `blocked` key, and never dispatch outward work without operator confirmation"; the card `.agents/rules/invariants-card.md` item 11 is anchored to it. The Story names neither line; the block moves only through `bmad-project-context`. Closes when the Policy line and the card name a plan's `blocked` status.
  location: AGENTS.md:36
  origin: spec-deferred e53ab583140e — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — AGENTS.md:36 still reads "Never flip a ledger `blocked` key" and .agents/rules/invariants-card.md:18 still says "no ledger `blocked` key flip"; both are shared files this lane may not edit (the block moves only through `bmad-project-context`), so the exact change is in the shared-file proposals

### DW-scribe-44-5-3: The notes page keeps the line "Never switch the active BMAD project of a checkout", which names the retired switch's rule; the root contract no longer carries it

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-root-contract-claude-md-and-the-invariants-c-plan.md`
  summary: The notes page keeps the line "Never switch the active BMAD project of a checkout", which names the retired switch's rule; the root contract no longer carries it
  evidence: 2026-12-12, the separate review of Story 44.5. `docs/reference/agents-md-on-trigger.md` line 119 still reads it; the page is Story 44.6's (done), and the line stays under the operator's ruling (ao). The next block refresh or a later page Story may move it.
  location: docs/reference/agents-md-on-trigger.md:119
  origin: spec-deferred 081358efc764 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — not a defect: the line now states the v7 form, to set `BMAD_ACTIVE_PROJECT=pyforge-<station>` and write the initiative by its physical path (docs/reference/agents-md-on-trigger.md:119), which AGENTS.md:12 states in short; it names no retired marker or symlink switch

### DW-scribe-44-11: Skill Forge's config makes the managed section of `AGENTS.md` name every station skill's root through the harness link, so scribe's `root:` line still reads `.claude/skills/pyforge-scribe/` after the export; the Story's And says it names the real folder.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-scribe-skill-and-persona-are-rebuilt-on-the-plan.md`
  summary: Skill Forge's config makes the managed section of `AGENTS.md` name every station skill's root through the harness link, so scribe's `root:` line still reads `.claude/skills/pyforge-scribe/` after the export; the Story's And says it names the real folder.
  evidence: 2026-12-17. `_bmad/skf/config.yaml` sets `snippet_skill_root_override: .claude/skills/`; the export of pyforge-scribe 0.1.4 wrote `|[pyforge-scribe v0.1.4]|root: .claude/skills/pyforge-scribe/` into the managed section and into `0.1.4/pyforge-scribe/context-snippet.md`, as the herald, steward, atlas, mason and warden rebuilds did. The config is steward's file and this Story may not edit it. Closes when steward changes the override to `.agents/skills/` and each station's skill is exported again.
  location: _bmad/skf/config.yaml:21
  origin: spec-deferred 74d160c86c40 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — _bmad/skf/config.yaml:27 still sets `snippet_skill_root_override: .claude/skills/`, so the managed section still names `.claude/skills/pyforge-scribe/`; the file is steward's and `_bmad/**` is a shared file this lane may not edit (in the proposals); each station's skill is exported again after it changes

### DW-scribe-44-11-2: Scribe's group of the baseline file of the planning-path guard is not empty after this Story: 50 rows remain without a reason, each a file of another Story's.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-scribe-skill-and-persona-are-rebuilt-on-the-plan.md`
  summary: Scribe's group of the baseline file of the planning-path guard is not empty after this Story: 50 rows remain without a reason, each a file of another Story's.
  evidence: 2026-12-17. After this Story the group holds 50 rows with no reason (the 44.9 team-memory records and hubs, the two `docs/reference` pages, `AGENTS.md`'s SKF block and one line of the bmad:context block, `pixi.toml:13`, the compact-observed fixture, and `test_compile.py`, `test_recall.py` and `test_spec_not_behind_memlog.py`, which plant a path of the earlier store) and 24 rows with a written reason. The Story's And asks for the group empty but for the parity module's row; that holds only for the rows this Story's surface owns (the persona, the brief and the nine re-pointed tests, all removed).
  location: the baseline file of the planning-path guard, its line 393
  origin: spec-deferred c40d9f90ab85 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — obsolete: the row's premise, 50 rows of scribe's group with no reason, no longer holds; the group is 49 rows and each carries a written reason (the baseline file of the planning-path guard, its lines 350-400, read 2026-12-19: Skill Forge output, a statement about history, or held until marshal's feed retires); the guard and its baseline file have since left the tree (`git ls-files 'scripts/*planning_path*'` prints no line, exit 0, read 2026-12-26)

### DW-scribe-44-11-3: One generated phrase of the rebuilt skill's Overview is stale.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-scribe-skill-and-persona-are-rebuilt-on-the-plan.md`
  summary: One generated phrase of the rebuilt skill's Overview is stale.
  evidence: 2026-12-17. Line 59 of `0.1.4/pyforge-scribe/SKILL.md` says "T1 by ast-grep, with `GraphSchemaMissing` read by eye at T1-low", while `index_move_list`'s signature is also carried at T1-low in the map. It is generated text, so it was not edited by hand; the next rebuild writes it from the map. `skill-check` itself was not run (the session hook refuses the Node package runner); the operator runs it.
  location: .agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/SKILL.md:59
  origin: spec-deferred a18d2cf8ba66 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — the generated phrase still reads "T1 by ast-grep, with `GraphSchemaMissing` read by eye at T1-low" at .agents/skills/pyforge-scribe/0.1.4/pyforge-scribe/SKILL.md:59-60; it is generated text under `.agents/**`, a shared file this lane may not edit, and the next rebuild of the skill writes it from the map (the operator runs `skill-check`)

### DW-scribe-44-11-4: No test holds the verbs and flags of the skill's Quick Start table and of `references/full-cli-contracts.md` against the live Typer app, so a renamed flag in the skill's text goes unseen.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-scribe-skill-and-persona-are-rebuilt-on-the-plan.md`
  summary: No test holds the verbs and flags of the skill's Quick Start table and of `references/full-cli-contracts.md` against the live Typer app, so a renamed flag in the skill's text goes unseen.
  evidence: 2026-12-17, the separate review of Story 44.11; the owner is scribe's next skill Story. With `--hub NAME` changed to `--topic NAME` and `--scope SLUG` to `--project SLUG` in the Quick Start table, scribe's live half still passed (456, exit 0). The reviewer checked every verb and flag by hand against `--help`: all real.
  location: src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py:1
  origin: spec-deferred 0c0bfb69ebcd — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — pinned: `cli_text_problems` (src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py:150) holds each verb row and contract heading of the skill's text to the live Typer tree, `src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py::test_the_verbs_and_flags_the_active_skill_names_are_the_live_apps` judges the active skill and `src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py::test_a_renamed_verb_or_flag_in_the_skill_text_is_named` plants the renamed `--hub`, `--scope`, `graph compile`, an alternative, a leaf verb and `--check`; each of two planted mutants of the guard fails three cases (exit 1)

### DW-scribe-44-11-5: The skill test's `[SRC]` citation check holds only that a cited file exists and the cited lines are in range, not that the lines say what the sentence cites.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-scribe-skill-and-persona-are-rebuilt-on-the-plan.md`
  summary: The skill test's `[SRC]` citation check holds only that a cited file exists and the cited lines are in range, not that the lines say what the sentence cites.
  evidence: 2026-12-17, the separate review of Story 44.11; the owner is scribe's next skill Story. `src_citation_problems` checks file and line bounds; the reviewer spot-checked 20 citations by hand, and all land.
  location: src/shared/packages/pyforge-scribe/tests/meta/test_skill_follows_the_v7_store.py:96
  origin: spec-deferred 0d653985f8f7 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — a reliable rule needs the cited symbol and not the sentence's words: a token-overlap check of each of the 70 `[SRC:...]` citations of the active skill against its cited lines, measured 2026-12-19, passes 57, finds no backticked token before 7 and fails 6 (for instance the pointer-surface citation at src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:648-662, whose statuses sit at :458), which is too noisy for a guard; the owner is scribe's next skill Story, as the row says

### DW-scribe-44-9: Twenty team-memory records outside Story 44.9's literal list name a retired artifact in their rule paragraph or *How to apply* and are classed only provisionally; none is edited

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-team-memory-rules-that-name-a-retired-artifa-plan.md`
  summary: Twenty team-memory records outside Story 44.9's literal list name a retired artifact in their rule paragraph or *How to apply* and are classed only provisionally; none is edited
  evidence: 2026-12-17, Story 44.9's phase 1 table, tier C of the lead's `classes.md` for Story 44.9 (a wave-2 work file, outside the repository) (12 re-point in place, 2 archive held for the Tier-3 feed, 6 keep text), found by `scripts/canonical_names_check.py` and by the closed list; the lead session's decision of 2026-12-17 ruled tiers A and B only. Each stays in the scribe lane of the baseline file of the planning-path guard with the reason 'waits on the follow-up Story'. A reading of the table's two memlog rows (`a-union-merge-of-a-memlog-keeps-both-sides-frontmatter-updat`, `agents-record-memlog-entries-as-their-own`) is due first: `docs/reference/agents-md-on-trigger.md:461` shows `scripts/memlog.py append --workspace` is still the v7 route, so the table's 'memlog.py retires' reading for them was wrong and they may need no edit. Named follow-up Story, not minted here: 'the tier C team-memory rules that name a retired artifact are re-pointed, held or archived' (scribe, after 44.9).
  location: .claude/memory/feedback/parallel-mint-agents-brief.md:8
  origin: spec-deferred 2be27657fb7f — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — the twenty records are team memory under `.claude/memory/` (for instance .claude/memory/feedback/parallel-mint-agents-brief.md:8), a shared path this lane may not edit, and each stays in scribe's lane of the baseline file of the planning-path guard (its lines 350-400) with a written reason; the named follow-up Story (the tier C records re-pointed, held or archived) is not minted

### DW-scribe-44-9-2: Four team-memory records that govern the Tier-3 feed or the loop home stay as written until marshal retires the feed

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-team-memory-rules-that-name-a-retired-artifa-plan.md`
  summary: Four team-memory records that govern the Tier-3 feed or the loop home stay as written until marshal retires the feed
  evidence: 2026-12-17, the lead session's decision and Story 44.9's Phase 2 reads. `copy-tier-3-feeds-between-worktree-and-primary-by-exact-key` and `keep-chain-keys-out-of-the-feed-until-the-chain-merges` (kept-list rows, class 3 for now) and, outside the kept list, `flip-the-story-to-done-before-asking-to-merge` and `feed-reports-intent-run-reports-fact`, because the feed's sync task and its promote script still exist at this tip and the feed retires with marshal Stories 139.24 (a bmad-loop release that adds a ticket mode) and 139.26. The loop-home record `a-loop-home-needs-the-top-level-bmad-output-implementation-a` is held too: its reason names the installer's module config, since removed, and `marshal init` still writes the link (`cli/init.py`), so what a v7 loop reads there is marshal 139.24's to settle (Phase 2 read, class changed from re-point to held). Each is archived or reworded when those Stories land; the two kept-list rows then go and `KEPT_ROW_LIMIT` falls with them.
  location: .claude/memory/feedback/copy-tier-3-feeds-between-worktree-and-primary-by-exact-key.md:8
  origin: spec-deferred 8211ae9f8a73 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-26 — obsolete: the feed's sync task and its promote script are not in the tree, so nothing holds these records as written; three of the four are not tracked, and the fourth, .agents/memory/feedback/feed-reports-intent-run-reports-fact.md:1, holds no name the names file rules out (docs/governance/canonical-names.toml:248)
  verified: 2026-12-19 — still-open — the Tier-3 feed has not retired: its sync task is still in pixi.toml and its promote script still exists, so the four records stay as written (.claude/memory/feedback/copy-tier-3-feeds-between-worktree-and-primary-by-exact-key.md:8) until marshal Stories 139.24 and 139.26 land; `.claude/**` is a shared path this lane may not edit

### DW-scribe-44-9-3: The record `spec-md-renders-need-operator-approval-in-session` was archived on one observation, a render of two status tags into a ticket's requirement line that met no refusal; a write to a ticket's requirement lines under the permission classifier was not measured, so the rule may need recapturing for tickets.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-team-memory-rules-that-name-a-retired-artifa-plan.md`
  summary: The record `spec-md-renders-need-operator-approval-in-session` was archived on one observation, a render of two status tags into a ticket's requirement line that met no refusal; a write to a ticket's requirement lines under the permission classifier was not measured, so the rule may need recapturing for tickets.
  evidence: 2026-12-17, the separate review of Story 44.9 (its fifth deferral, a watch); the owner is scribe. The observation is the close of steward Story 164.16 (`initiative-pyforge-steward.md`, STEWRD-CAP-151's two tags); the v7 gate on those lines is `.claude/hooks/pre-shell.py` (a decision entry in the memlog first) and the policy of `AGENTS.md`. If a classifier refusal shows up, the rule is recaptured for tickets.
  location: spec-md-renders-need-operator-approval-in-session.md:8, in the archive folder of feedback records
  origin: spec-deferred 4e7fb9e9f4fa — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open
  verified: 2026-12-19 — still-open — a watch with nothing seen: no classifier refusal of a write to a ticket's requirement lines has shown up in this lane's Stories (read 2026-12-19), so the archived record (spec-md-renders-need-operator-approval-in-session.md:8) is not recaptured; the archive and `.claude/**` are not this lane's to edit, and the team memory holds no record of the rule (`ls .agents/memory/feedback/spec-md-renders-need-operator-approval-in-session.md` exit 2). The row closes when a refusal is observed and recaptured, or the operator drops the watch.

### DW-scribe-44-9-4: No test holds that each hub line of the team memory equals its record's description; scribe's index test passed with a hub line edited to differ.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/tickets/story-the-team-memory-rules-that-name-a-retired-artifa-plan.md`
  summary: No test holds that each hub line of the team memory equals its record's description; scribe's index test passed with a hub line edited to differ.
  evidence: 2026-12-17, the separate review of Story 44.9 (a note older than the Story, a gap in Story 44.8's index test); the owner is scribe. With one hub line edited, `test_team_memory_index.py` still passed (18); the reviewer's own script found 0 mismatches over 332 hub lines and 332 records.
  location: src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py:132
  origin: spec-deferred ec5b15d61879 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-17 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: resolved
  resolution: 2026-12-19 — pinned: the index test now judges each hub entry's text against its record's description (`_hub_line_findings`, src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py:102), and `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_index.py::test_index_guard_names[hub-line-differs-from-its-record]` plants a hub line that differs and names it; it failed before the check was added (exit 1) and the live tree has no such line

### DW-scribe-46-5: The old memory path `.claude/memory/` stays in text that SCRIBE-CAP-43's success sentence does not except: dated sections of the PRD and architecture documents, dated research, retrospectives, deferred-work ledgers, the descriptions of finished tickets in `tickets.toml` files, and two quotes of the legacy spec in scribe's PRD.

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-rule-an-agent-learns-reaches-every-harness/tickets/story-team-memory-moves-to-a-neutral-home-plan.md`
  summary: The old memory path `.claude/memory/` stays in text that SCRIBE-CAP-43's success sentence does not except: dated sections of the PRD and architecture documents, dated research, retrospectives, deferred-work ledgers, the descriptions of finished tickets in `tickets.toml` files, and two quotes of the legacy spec in scribe's PRD.
  evidence: 2026-12-24, the second closure check of Epic 46 and the lead's search after it: `git grep -l '.claude/memory' -- . ':!archive'`. The standing text the check named was corrected on that date (the scribe and charter Dreams, scribe's PRD and architecture spine, MARSHL-CAP-49 and one marshal invariant). The last closure check of the epic, on the same date, found undated text in the PRD's addendum and the product brief, which was then corrected, and history the summary does not name: the archive folders of the earlier store, the compiled skill's folders `0.1.0` to `0.1.3`, one record under `.bmad-loop/operator/`, a dated note in `scripts/seed_claude_consent.py`, a comment in `scripts/spec_surface_allowlist.txt`, boundary lines of done epics, the deck source `presentations/pyforge-scribe/src/slides/fragments/06-what-scribe-owns.html`, the evidence of doctor Story 30.4, scribe's `specs/43-1-agents-md-draft.txt` and one steward plan at `built` (the live run per installed harness). What is left describes its own day. The success sentence (`_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md:187`) excepts an archive, a dated Dream entry, a memlog, a plan at done and a dated deck, and no other record. Closes when the operator accepts these as records or the sentence names them.
  location: _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md:187
  origin: spec-deferred 78342e0715e3 — ingested from spec frontmatter `deferred:` (hand-driven build-auto; marshal Story 25.6)
  severity: low
  promoted: 2026-12-24 — ingested from spec frontmatter by scripts/deferred_work_intake.py
  status: open

### DW-scribe-46-6: A private note with an empty body stops a promotion batch half-written

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-rule-an-agent-learns-reaches-every-harness/tickets/story-the-promotion-works-from-any-worktree-refuses-rece-plan.md`
  summary: A private note with an empty body stops a promotion batch half-written
  evidence: 2026-12-24. A note with an empty body is classified as promotable; `capture()` then refuses it with "capture text must not be blank" (`src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py:117`) in the middle of the batch. The reviewer's probe of three notes wrote the first and stubbed its source before the error. `refuse_bad_enforcement_notes` closed the same outcome for a bad enforcement line alone. Closes when a promotion checks every note for an empty body before its first write.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/promote.py:311
  origin: the review of scribe Story 46.2's final fix, written by hand
  severity: low
  status: open

### DW-scribe-46-7: Three odd shapes of a capture's text write a record with two enforcement lines, and one branch of the batch check has no test

- source_spec: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-rule-an-agent-learns-reaches-every-harness/tickets/story-the-promotion-works-from-any-worktree-refuses-rece-plan.md`
  summary: Three odd shapes of a capture's text write a record with two enforcement lines, and one branch of the batch check has no test
  evidence: 2026-12-24. `scribe capture --text` accepts an indented enforcement line as the first line, one after a bare carriage return and one after U+2028, and writes a second line beside it; the check of Story 46.3 then rejects the record. Beside it, a change that made the batch check read every note, not only the promotable ones, left 213 tests passing, so no test holds that a note that is not promoted cannot stop the batch. Closes when the three shapes are read as the line or refused, and a test holds the branch.
  location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py:48
  origin: the review of scribe Story 46.2's final fix, written by hand
  severity: low
  status: open
