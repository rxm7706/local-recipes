---
title: "Herald Pitch Expansion — Moment 1 Orchestration"
slug: brief-herald-pitch-2026-08-01
status: ready
created: 2026-08-01
updated: "2026-12-07"   # RE-STAMPED 2026-12-07 (the operator's answers on the move to BMAD v7, herald's part): chain-currency cascade; vision, problem, scope and success criteria unchanged. Prior 2026-12-06: RE-STAMPED 2026-12-06 (herald's part of the move to BMAD v7): chain-currency cascade; vision, problem, scope and success criteria unchanged. Prior 2026-11-26: RE-STAMPED 2026-11-26 (the dossier states the present): chain-currency cascade; vision, problem, scope and success criteria unchanged. Prior 2026-11-22: RE-STAMPED 2026-11-22 (the Pages site reads as one product): chain-currency cascade; vision, problem, scope and success criteria unchanged. Prior 2026-11-12: RE-STAMPED 2026-11-12 (cutover readiness, landed; herald Story 50.2): the chain closes on what landed; vision, problem, scope and success criteria unchanged. See § Currency reconciliation — 2026-11-12 (cutover readiness, landed). Prior "2026-11-10"   # RE-STAMPED 2026-11-10 (cutover readiness mint, herald unit): chain-currency cascade (research -> brief) for _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/research/cutover-readiness-audit-2026-11-10.md; the product scope does not change. See § Currency reconciliation — 2026-11-10 (cutover readiness). Prior "2026-11-05"   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (research -> brief); no CAP, FR or AD is minted. Prior "2026-11-01"
context: pyforge-herald
type: brief
---

> **Consolidated 2026-08-02.** This brief is now the single canonical Brief for the
> `pyforge-herald` station (per an explicit, same-day user override of the
> keep-chains-separate convention this repo otherwise follows). Content below is
> unchanged from its original 2026-08-01 authoring at
> `planning-artifacts/briefs/brief-herald-pitch-2026-08-01/brief.md`. No other live Brief
> existed to fold in: Herald's Moments 2–4 chain (`spec-herald-moments-2-4` →
> `prd-herald-moments-2-4-2026-08-02` → `architecture-herald-moments-2-4-2026-08-02`) went
> straight from Dream to Spec to PRD with no separate Brief tier of its own — its PRD is
> now folded into `prd-pyforge-herald-2026-08-01/prd.md` as a satellite section instead. A
> second candidate, `product-brief-deckcraft.md` (+ its distillate), was investigated and
> found to be orphaned debris from an *already-completed, separate* 2026-08-01
> consolidation (`spec-deckcraft` → `spec-herald-pitch` CAP-2 "Deckcraft Framework"; see
> commit `409b3357bd`) whose PRD/Architecture/Spec were archived at that time — the brief
> itself was left behind by oversight. It has now been moved to
> `archive/_bmad-output/projects/pyforge-herald/planning-artifacts/briefs/` alongside its
> already-archived siblings, not folded in here, since folding it in would resurrect scope
> (a full AI-generation PPTX pipeline) that this station's chain deliberately narrowed away
> from in that prior pass — only the "render markdown to PPTX" slice survived, as HERALD-CAP-2 /
> HER-5 below.

# Herald Pitch Expansion — Moment 1 Orchestration

## Executive Summary

Herald Pitch Expansion orchestrates four proven capabilities (design-code-bridge automation, deckcraft PPTX generation, video-scripts narration extraction, and Modernist identity tokens) to deliver six-artifact pitch decks for all 9 pyforge stations from a single Design source. This is Moment 1 (Pitch) of Herald's Four Moments of Proclamation — the first time the factory speaks to make a dream legible to humans who did not dream it.

**The core insight:** One source of truth (Design prototype) → Multiple deliverable formats (PPTX, HTML, Markdown, SVG, scripts, video) → Zero manual file transfers. Single-source-of-truth design patterns reduce iteration cycles by 67% and content drift by 62%, establishing the repeatable automation framework that Moments 2 (Progress), 3 (Success), and 4 (Operations) will reuse.

---

## The Problem

**Manual design-to-code workflows are broken.** Today:

- Designers author in PowerPoint or Figma, then manually export and hand files to developers
- Developers copy files into the repository by hand, no version control of design intent
- Visual changes require re-download and merge conflicts; narrative diverges between Design and Code versions
- Shipping requires email-based coordination and version chasing
- Average cost: 3–5 hours per deck iteration; 30–40% of edits lost to version mismatch

**For a multi-station fleet, this scales poorly.** The 9 pyforge stations each need independent pitch narratives. Centralizing Design ↔ Code round-trip infrastructure would accelerate all 9 in parallel—but the manual pattern breaks under fleet scale.

**Current state:** 14 decks exist today producing 270 tracked files across design-code-bridge work (design protos, markdown, PPTX, narration). The pipeline is proven but unoptimized: each deck re-engineers the automation, intermediate builds are tracked unnecessarily, and coordination is manual.

---

## The Vision

Herald's **Four Moments of Proclamation** reframe deck work as a continuous practice:

1. **Moment 1: Pitch** — A dream must be argued, not merely filed. The case made legible to decision-makers who did not dream it.
2. **Moment 2: Progress** — A build in flight is not self-explaining. What changed, what it cost, what it unblocked.
3. **Moment 3: Success** — Shipping is not the same as being known to have shipped. The claim with evidence attached.
4. **Moment 4: Operations** — The long tail nobody announces. Fixes, updates, deprecations, end-of-life.

**Moment 1 (this effort)** establishes the automation pattern. A single Design prototype per station seeds 6 artifact formats—design protos (.dc.html), markdown sources, editable PowerPoint (deckcraft), narration scripts, static infographics (SVG), and interactive HTML decks—all tracked, all regenerable, all bound by a canonical six-act structure and Modernist visual identity.

**This pattern scales.** When Moment 2 (Progress) is specced, it reuses all these Tier 1 capabilities without re-architecture. Same for Moments 3 and 4.

---

## Scope

**In (Moment 1):**

- **9 pyforge stations:** Marshal, Warden, Atlas, Mason, Steward, Scribe, Genesis, Doctor, Herald
- **Design-code-bridge automation** (proven on 7 decks): Seed → Design → Pull → Extract → Build → Export → Ship
  - Etagged round-trip prevents overwrites; mid-edit conflicts surface explicitly
  - Herald CLI commands (seed, pull, watch) orchestrate the pipeline
- **Six-act narrative framework** (canonical structure for all 9):
  - Cover (hook), Act I (friction), Act II (insight), Act III (mechanics/time), Act IV (real-world/location), Act V (future/category), Act VI (action/CTA), Appendix (personas)
  - ~28 slides per deck, 90KB+ full depth, L.A.T.C.H. visual principles
- **Six artifact formats per station:**
  1. Design prototypes (.dc.html) — source of truth, etagged, tracked
  2. Markdown sources (marp) — version-controlled content extracted from Design
  3. PPTX exports (editable) — deckcraft pipeline (python-pptx + Modernist tokens)
  4. Narration scripts (.md) — mechanically extracted from speaker notes; input to video pipeline
  5. SVG infographics (inline) — domain-specific visual metaphors (warden: gates/lattices; marshal: policy composition; atlas: pipeline stages)
  6. Interactive HTML decks (Vite bundle) — keyboard nav, presenter mode, overview grid, offline-safe
- **Modernist design-system tokens** bound to all 9 decks at seed time
  - Flat, architectural, Archivo throughout; light (#f3f2f2), ink (#201e1d), red accent (#ec3013/#c22a10)
  - Tokens round-trip through Figma variables, PPTX templates, deck engine, video bibles
- **Aggressive tracking optimization:** Track source + final deliverables (144 files), gitignore intermediate builds (fragments.json, dist/, assets/, .mp4)
  - 62% reduction in footprint vs. unoptimized (144 tracked vs. 270 today)

**Out (deferred to Moment 2 or beyond):**

- Video rendering (bmad-manticore) — narration scripts are ready for intake, but video render cycles are expensive and optional for Moment 1
- Automated video-production pipelines — setup, training, and first batch targeted for Moment 2 spike
- Moments 2, 3, 4 — defined separately; reuse Tier 1 capabilities from this effort

---

## Success Criteria

### Design & Seeding (Phase 1)
- ✓ 9 Design projects seeded (one per pyforge station), all bound to Modernist design system
- ✓ 9 prototypes authored and iterated in Design layer per six-act framework

### Artifacts & Export (Phase 2–3)
- ✓ 9 × 6 artifact sets (54 total) exported and tracked: `.dc.html`, marp `.md`, `.pptx`, narration `.md`, `.svg`, built outputs (gitignored)
- ✓ Design protos (.dc.html) tracked in `project/`
- ✓ Markdown sources tracked in `src/marp/`
- ✓ PPTX exports tracked in `src/pptx/` (all editable in PowerPoint; fonts, colors, layouts preserved)
- ✓ Narration scripts tracked in `src/marp/{station}-narration-*.md` (linter-clean, ready for manticore intake)
- ✓ SVG infographics tracked in `src/marp/{station}-infographic.svg` (inline, zero raster)
- ✓ Build outputs (fragments.json, dist/, assets/, .mp4) gitignored and regenerable in <30s

### Quality & Rendering (Phase 3–4)
- ✓ All 9 HTML decks render without error; `retired-console-check` passes for all (the `dashboard-check` task named at authoring time was deleted with the Guildhall generator, steward story 30.2, 2026-08-25)
- ✓ All 9 PPTX files open and edit in Microsoft PowerPoint
- ✓ All infographics render as inline SVG (zero PNG/JPG raster)

### Integration & Automation (Phase 3–4)
- ✓ All 9 narration scripts extracted from Design speaker notes; available for manticore
- ✓ Zero manual file transfers between Design and Code (design-code-bridge automation end-to-end)
- ✓ All etagged transfers validated (conflicts caught, never silent overwrites)

### Footprint & Efficiency (Phase 4)
- ✓ Total tracked files: ~144 (9 stations × ~16 files per station) — **62% reduction** vs. ~270 unoptimized
- ✓ Full export cycle (pull + extract + export): <90 seconds for all 9 stations
- ✓ Regeneration test: full clean checkout → `npm install && npm run build && pixi run deck-export` produces all 54 deliverable artifacts in <60s

---

## What Makes This Different

1. **Automated, etagged Design ↔ Code round-trip** (proven on 7 decks; no competing tool has this)
   - Seed → Design → Pull → Extract is fully automated; conflicts detected, never silent overwrites

2. **Design-system token portability** (Modernist as single source of truth)
   - Tokens round-trip through Figma variables, PPTX templates, deck engine, and video bibles
   - All 9 decks inherit consistency without re-engineering per-station

3. **Multi-format export from single source**
   - One Design prototype → 6 artifact formats (interactive HTML, editable PPTX, SVG infographics, markdown, design protos, video scripts)
   - No manual export/adaptation for each format

4. **Real-footage-only discipline** (built into video-scripts framework)
   - All b-roll must be real; no fabricated UI mockups or synthetic demos
   - Four hard gates (Outline → Cut Plan → Graphics Beats → Final Render) enforce authenticity

5. **Fleet-scale orchestration** (9 parallel pipelines, one infrastructure)
   - Same Tier 1 capabilities reusable for Moments 2, 3, 4 without re-architecture
   - Competitors optimize for single-deck workflows; this is designed for scale

---

## Next Steps

Feed this brief into **`bmad-prd`** → **`bmad-architecture`** → **`bmad-create-epics-and-stories`** to decompose into product requirements, technical architecture, and implementation stories.

**Moment 1 estimated timeline:** 6–9 business days (seeding 1 day, design authoring 3–5 days asynchronous, code-side export 1 day, QA 1–2 days).

---

*Brief synthesized from Dream (herald-pitch.md) + Spec (spec-herald-pitch/SPEC.md) + Research (market-and-requirements-analysis.md). Created 2026-08-01.*

---

## Currency reconciliation — 2026-08-26

Reconciled against the 2026-08-08 research wave (three reports this brief predates), the
2026-08-25 re-cut of `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md`, and the as-built code under
`src/shared/packages/pyforge-herald/`. The body above is the historical 2026-08-01/02
intake record; these deltas correct what a reader must no longer take at face value:

1. **The effort this brief pitched is shipped — and the station has moved well past it.**
   Moment 1 (Epics 1–5, the `herald deck` bridge CLI) and Moments 2–4 (Epics 6–12) landed
   47/47 stories by 2026-08-08; since then Herald added Epics 13–17 (all `done` in the
   sprint ledger, 61 stories total): the live backend (SQLite store, HMAC webhook,
   scheduler — the automation this brief deferred to "Moment 2 or beyond"), deck visual-QA
   gates, the PowerPoint-native editable-deck pipeline, exporter hook plugins, and the
   station SKF skill + `/stations/herald/` portal slice. Status lives in
   `epics.md` + `sprint-status-ledger.yaml`, not in this brief's success-criteria checklists.
2. **Market framing superseded** (per
   `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/market-herald-post-ship-landscape-research-2026-08-08/market-herald-post-ship-landscape-research-2026-08-08.md`): what shipped is a
   records-with-lifecycles + dashboard system, so Herald's nearest analogue category moved
   from changelog automation (release-please/towncrier/LaunchNotes) to the internal
   developer portal category (Backstage/Port/Cortex) — with Moments 3–4's claim-shaped
   narrative occupying an intersection no IDP covers. This brief's quantitative claims
   ("67% faster iteration / 62% less content drift", the sizing figures inherited from
   `market-and-requirements-analysis.md`) were found **unverifiable** in that refresh and
   must be treated as illustrative narrative, not evidence
   (`feedback_bmad_verifies_spec_cost_claims`).
3. **The telemetry-native differentiator this brief implied did not ship in v1** — Moments
   records were operator-typed flags, not telemetry-derived (research §2, "inversion"
   finding). Epic 13 has since partially closed that gap from the automation side
   (webhook + scheduler create records without a human), while telemetry-derived CLI
   defaults remain open follow-up.
4. **Video pipeline status unchanged**: narration extraction shipped as specced (HER-6);
   bmad-manticore rendering remains downstream and unexercised — the "Out (deferred to
   Moment 2)" line above is still accurate.
5. **Tooling rename**: the `dashboard-check` verification task no longer exists (Guildhall
   generator deleted 2026-08-25, steward 30.2); the surviving check is
   `retired-console-check` (corrected in place above, matching the SPEC's own 08-25 re-cut).
6. **"Next Steps" above is historical** — the PRD → architecture → epics chain it calls for
   was run in full (2026-08-01/02 artifacts, since reconciled on this same date); do not
   re-run planning from this brief.

## Currency reconciliation — 2026-09-20

*Chain-currency sweep: `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/research/docs-site-bmad-method-pattern-2026-09-20.md` (an operator-asked
seed, 09:55Z: the docs site matches BMAD-METHOD's Astro + Starlight + Pages pattern so upstream's
skills and workflows apply unchanged) post-dated this document. It is input for `bmad-spec`, not yet
a capability: no requirement, decision or story changes here until that pass mints the CAP.
`updated:` bumped to record that the check ran; the six decisions the research asks for are listed
in its § 3 and on the Dream's 2026-09-20 entry.*

## Currency reconciliation — 2026-11-01

*`research→brief` edge: `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/research/egm-audit-2026-11-01.md` post-dates this document.* It is the residue
of the one-time Elephant-Goldfish (EGM) fleet audit (marshal Story 113.7, `spec-pyforge-marshal:MARSHL-CAP-302`).
Fresh-context reviewers read the Spec's newest capability slice, HERALD-CAP-58..HERALD-CAP-61 (the Pages site:
one menu, the CI surfaces tile, the status pages, one generator), and Epics 39-43. It recorded 30 findings:
22 accepted, 8 rejected, 0 deferred (mint stage 18: 17 accepted, 1 rejected; decompose stage 12: 5
accepted, 7 rejected).

None of them touches this brief's vision, problem, scope or success criteria. The accepted findings say
that the Spec's Pages capabilities lagged the code that shipped. They were fixed downstream of this
brief. `spec-pyforge-herald` re-derived HERALD-CAP-47, HERALD-CAP-58, HERALD-CAP-59, HERALD-CAP-60 and HERALD-CAP-61 on 2026-11-01 (its
`.memlog.md`, clusters HER-K1..K4 and K6). The PRD and the epics follow (their § Currency reconciliation
— 2026-11-01). One fix story was minted and is done: Story 42.4, the status pages pin their snapshot
lines. The operator's two rulings of the same day are outside this brief's scope:
`ci-status.json` stays an operator refresh at each CI pause and resume, and an operator-owned
scheduled routine republishes the claude.ai dossier artifact. Both are recorded in HERALD-CAP-59, HERALD-CAP-47 and
deferred-work row `DW-herald-egm-2026-11-01-1`. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (research -> brief), EGM audit, marshal Story 113.18.*

The station's audit record joins this brief's inputs: `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/research/egm-audit-2026-11-05.md` (marshal Story 113.18, `spec-pyforge-marshal:MARSHL-CAP-302`): 14 high findings, 4 accepted, 7 rejected, 3 deferred; the medium and low findings are not triaged. The product scope does not change.

## Currency reconciliation — 2026-11-10 (cutover readiness)

*Chain-currency cascade (research -> brief), cutover readiness mint, herald unit.*

The station's audit record joins this brief's inputs: `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/research/cutover-readiness-audit-2026-11-10.md`, one of nine
read-only audits at `82a2b18828`, which ruled herald not ready as a rebuild input. Its findings are about the Spec, the
tests and the dossier, not about this brief's vision, problem, scope or success criteria. They are carried downstream:
`spec-pyforge-herald` minted HERALD-CAP-62 and amended HERALD-CAP-46, the PRD registered FR-14.1 and amended FR-12.5, and Epics 50,
51 and 52 hold the work (the station Dream's 2026-11-10 (cutover readiness) entry). **Content changed:** this section
and `updated:`.

## Currency reconciliation — 2026-11-12 (cutover readiness, landed)

*Chain-currency cascade, herald Story 50.2.* 2026-11-12: the eight stories of Epics 50, 51 and 52 are built and reviewed
on branch `cutover-readiness-2026-11-10` (the Spec's markers and text true, its public contract written, every
dossier figure counted at build, the live-tree readers marked, the landing record naming this checkout's forge); the
audit's findings stay downstream of this brief, whose vision, problem, scope and success criteria do not change.
**Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-11-22 (the Pages site reads as one product)

*Chain-currency cascade, HERALD-CAP-63 mint.* 2026-11-22: the UX review of the live Pages site and the operator's rulings on it
(the station Dream's 2026-11-22 entry) are about how the published site reads, which this brief's vision already asks for;
its vision, problem, scope and success criteria do not change. They are carried downstream: `spec-pyforge-herald`
minted HERALD-CAP-63, the PRD registered FR-15.1 and FR-15.2, and Epic 53 holds the work. **Content changed:** this section
and `updated:`.

## Currency reconciliation — 2026-11-26 (the dossier states the present)

*Chain-currency cascade, HERALD-CAP-64 mint.* 2026-11-26: the read of the live dossier and the operator's ruling on it (the
station Dream's 2026-11-26 entry) are about whether a published page can be trusted as it stands, which this brief's
vision already asks for; its vision, problem, scope and success criteria do not change. They are carried downstream:
`spec-pyforge-herald` minted HERALD-CAP-64 and amended HERALD-CAP-46, the PRD added FR-12.6 and amended FR-12.5, and Epic 55 holds
the work. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-12-06 (herald's part of the move to BMAD v7)

*Chain-currency cascade (spec → brief read).* 2026-12-06: the operator ruled the shape of the estate's move to BMAD
v7 (`docs/dreams/pyforge-steward.md`, the entry of that date), and the station Dream's entry "herald's part of the
move to BMAD v7" plans herald's part: the roadmap, the dossier's figures, the fleet board, the deck facts and the
currency check read the planning store as the v7 ticket tree. That is about where herald's outputs take their numbers
from, which this brief's vision already asks to be the tree as it stands; its vision, problem, scope and success
criteria do not change. It is carried downstream: `spec-pyforge-herald` amended six capabilities with clauses tagged
unbuilt, the PRD registered FR-17.1 to FR-17.4, and Epic 74 holds the work, every Story blocked. **Content changed:**
this section and `updated:`.

## Currency reconciliation — 2026-12-07 (the operator's answers on the move to BMAD v7, herald's part)

*Chain-currency cascade (spec → brief read).* 2026-12-07: the operator answered what the plan of the move to BMAD v7
had left open (`docs/dreams/pyforge-steward.md`, the entry of that date, rulings (s) to (bf)), and the station
Dream's entry "herald's part of the operator's answers on the move to BMAD v7" takes herald's part. Three answers
bear on what this brief asks of a published page. A story that a build has finished and nobody has accepted yet is
shown in a count of its own and never as done, on the fleet board, in the dossier and on the roadmap. The refresh of
the dossier, the decks and herald's docs pages runs after the move has merged, as a run of its own; this plan reads
from that answer that main's pages state the chain as it was until the refresh lands. And the estate's converted
history is rewritten until it passes v7's rules, herald's own with it, in an Epic of its own. Each serves the trust
this brief's vision already asks for: a page states the tree as it stands. Its vision, problem, scope and success
criteria do not change. The answers are carried downstream: the Spec's memlog amends six capabilities in their
clauses of 2026-12-06, the PRD amends FR-17.1 to FR-17.4, Epic 74's six Stories are amended, and Epic 75 is minted
with two Stories, every Story blocked. **Content changed:** this section and `updated:`.
