---
title: 'Free-inheritance verification (SM-4) -- recheck 2026-08-20'
type: chore
ticket: 4
created: '2026-08-20'
updated: '2026-08-27'
status: done
blocking_condition: 'cleared -- see Resolution record 2026-08-27 (was: unmet external dependency -- Mason v1 has not shipped; no new CFE MINOR since baseline)'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-5-context.md'
warnings: []
baseline_revision: '4397583a7687c989086673c1ac82cea94a531238'
---

<intent-contract>

## Intent

**Problem:** SM-4 ("free inheritance") requires observing a *real* post-ship CFE MINOR version
bump against a shipped Mason `recipe` verb. The prior run (2026-08-15, `spec-5-4-free-inheritance-
verification.md`) found both preconditions unmet and recorded a CFE baseline of `v8.81.0` to make
a future recheck fast. This run re-verifies that baseline five days later.

**Approach:** Re-check both Block-If conditions against current repo state only; do not repeat the
full investigation. If either is still unmet, HALT blocked again with a refreshed baseline. Do not
fabricate, simulate, or backport a CFE change to manufacture evidence.

## Boundaries & Constraints

**Always:** the eventual observation compares a `mason recipe <verb>` invocation's behavior
before/after a real CFE MINOR release, recorded with the CFE version and date, per the story's AC.

**Block If:** Mason v1 (Epics 1-5, including sibling story 5.5) has not been declared done -- HALT
blocked. No real CFE MINOR version has landed since the recorded baseline (`v8.81.0`,
2026-07-29) -- HALT blocked. Either condition alone is sufficient; this run hits both:
- `sprint-status.yaml` (Tier-3 feed, checked 2026-08-20): `epic-5: backlog`; `5-4-free-inheritance-
  verification: backlog` (this story); `5-5-rule-2-conda-forge-expert-retrospective: backlog`.
  Epic 5 is not done.
- `.claude/skills/conda-forge-expert/CHANGELOG.md` top entry (checked 2026-08-20): still
  **v8.81.0** (Jul 29, 2026, current) -- unchanged from the recorded baseline.

**Never:** simulate, mock, or hand-roll a "CFE improvement" to produce a passing observation. Never
edit the CFE surface to manufacture a bump (Rule 1; the Story 5.2 governance test would catch it
regardless). Never mark SM-4 satisfied without a dated, real observation.

</intent-contract>

## Code Map

- `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/prd-pyforge-mason-2026-07-25/prd-pyforge-mason-2026-07-25.md`
  §7 (SM-4 definition, line 829) and §10 D-4 ("Revisit when SM-1 and SM-4 are both demonstrated",
  line 971) -- unchanged since the prior run; re-read in full this session, content identical.
- `_bmad-output/implementation-artifacts/sprint-status.yaml` -- authoritative live story-status
  feed; confirms Epic 5 / 5.4 / 5.5 are all still `backlog` as of 2026-08-20.
- `.claude/skills/conda-forge-expert/CHANGELOG.md` -- source of the "did a real CFE MINOR bump
  land" signal. Still **v8.81.0** as of 2026-08-20 -- no change since the prior baseline.
- `src/shared/packages/pyforge-mason/src/pyforge/mason/recipe.py` -- the CFE-dependent verb family
  (AD-6); the eventual observation subject once both preconditions clear.

## Tasks & Acceptance

**Execution (deferred until both Block If conditions clear):**
- [ ] Confirm Mason v1 is declared done -- Epics 1-5 all `done` in `sprint-status.yaml`, including
      5.5's closing retrospective.
- [ ] Confirm a CFE MINOR version has shipped after that ship point (`CHANGELOG.md` top entry
      version greater than the baseline recorded at ship time).
- [ ] Identify the specific `mason recipe <verb>` whose behavior the new MINOR release changed; run
      it and compare against a pre-recorded baseline run, with no Mason code change in between.
- [ ] Record the observation -- CFE version, date, verb, and the behavior delta -- as a dated entry
      under PRD §7 SM-4, and mark it satisfied.

**Acceptance Criteria:**
- Given a CFE MINOR version bump landing after Mason ships, when the affected Mason verb is
  re-run, then the improved behaviour is observed and the Mason repository shows no corresponding
  change.
- Given the observation, when it is recorded, then SM-4 is marked satisfied with the CFE version
  and the date.

## Design Notes

This is a periodic recheck, not new implementation -- there is no code to write today, matching the
prior run's own finding. Re-invoke this spec once both Block-If conditions clear; at that point the
"Execution" checklist above is the entire remaining task.

## Verification

**Manual checks (if no CLI):**
- `sprint-status.yaml`: Epics 1-5 all `done` (including 5.5) confirms the ship precondition.
- `.claude/skills/conda-forge-expert/CHANGELOG.md` top entry version > `8.81.0` with a MINOR bump
  confirms the CFE-side precondition.

## Auto Run Result

Status: `blocked`
Blocking condition: **unmet external dependency -- Mason v1 has not shipped; no new CFE MINOR
version has landed since the recorded baseline**

**Summary:** Independently re-verified both Block-If conditions against live repo state on
2026-08-20. Both still hold:

- **Epic 5 not done.** `_bmad-output/implementation-artifacts/sprint-status.yaml` (lines 69-75):
  `epic-5: backlog`; `5-4-free-inheritance-verification: backlog` (this story, not yet closed);
  `5-5-rule-2-conda-forge-expert-retrospective: backlog`. Stories 5.1-5.3 are `done`, but the epic
  itself and its two remaining stories are open.
- **No new CFE MINOR version.** `.claude/skills/conda-forge-expert/CHANGELOG.md` top entry (line 5)
  is still **v8.81.0** (Jul 29, 2026) -- byte-identical to the baseline recorded in the prior run
  (`spec-5-4-free-inheritance-verification.md`, 2026-08-15). No release has shipped in the
  intervening five days.

Per the intent contract, either condition alone is sufficient to block; this recheck hits both, so
the Execution checklist above was NOT performed -- its four items remain unchecked `[ ]`. No CFE
change was fabricated, simulated, or backported, and nothing under `.claude/skills/conda-forge-
expert/` or any recipe surface was touched. This is the expected, designed outcome for this recheck,
not a failure.

**Action taken:** none beyond this spec file's own status/result fields. No other file was created,
edited, or deleted; `sprint-status.yaml` and the PRD were left unmodified.

**Recommendation:** re-invoke this recheck again once Story 5.5 lands and Epic 5 is declared `done`
in `sprint-status.yaml`, and periodically thereafter until `CHANGELOG.md`'s top entry advances past
`8.81.0` with a MINOR bump.

## Resolution record — 2026-08-27

Both Block-If conditions cleared the day after this recheck, and the story closed for real on
2026-08-21 — but **the closing run's spec was never promoted from Tier-3** (the known gap class
this directory's README documents from the Phase-1 audit). Verified 2026-08-27: the only 5-4
files in gitignored `implementation-artifacts/` are byte-identical twins of the two tracked
`blocked` run records — no third (closing) spec exists anywhere, because the close was a
hand-driven operator decision recorded directly in `epics.md`, not a bmad-loop run that drafted
a spec. **This dated record stands in for the never-written closing-run spec**, and this file's
`status:` now reflects the story's real state.

**Landing evidence** (each SHA verified `git merge-base --is-ancestor <sha> main`):

- **The external event** the Execution checklist waited on: CFE MINOR **v8.82.0** landed
  2026-08-20 via merge `604549100a` (Story 5.5's Rule-2 closing retrospective, bmad-loop run
  `20260820-140534-3fbe`), followed same-day by PATCH passes v8.82.1–v8.82.3 — clearing the
  "no new CFE MINOR since baseline v8.81.0" condition. Story 5.5 went `done` in the tracked
  ledger the same day (commit `68ffab9ab4`, which also marked this story `blocked` — matching
  this file), clearing the ship-point condition.
- **The close itself**: commit `7a05d20034` (2026-08-21, on main's first-parent chain —
  "mason: Story 5.4 free-inheritance verification — SM-4 recorded, Epic 5 closed"). It
  executed this spec's Execution checklist in substance: zero Mason change in the CFE merge
  (`git diff --name-only 604549100a~1 604549100a -- src/shared/packages/pyforge-mason` empty);
  the affected verb identified (`optimize_recipe` → `recipe_optimizer.py`, whose
  `_read_conda_forge_python_floor()` v8.82.0 repaired) with an executed A/B; the verb re-run
  green through the inherited code (`mason recipe optimize recipes/channels --format json` →
  `status: ok`). The commit recorded the dated SM-4 satisfaction block in `epics.md` § Story
  5.4 (the AC's designated record; the PRD §7 location this spec named was superseded by that
  operator choice), flipped `5-4-free-inheritance-verification` and `epic-5` to `done` in the
  tracked ledger, and opened `DW-5-4-1` in `deferred-work-ledger.md`.
- **The honest caveat carried forward**: SM-4 is recorded *provisionally* — the observed MINOR
  was produced by Mason's own closing retro (not an organic external effort), and the live
  `python_min` floor (3.10) coincides with the old fallback, so the verb-level output delta is
  latent. `DW-5-4-1` (open, severity low) owns re-confirmation at the next organic CFE MINOR
  or the next floor bump — that residual is deferred work, not a blocked story, which is why
  this file reads `done` rather than re-blocked.

## Criteria from v6 epics.md (Story 5.4)

As the **product owner**,
I want **evidence that a CFE improvement reaches Mason with no change to Mason**,
So that **the core argument for wrapping is demonstrated on real data**.

**Acceptance Criteria:**

**Given** a CFE MINOR version bump landing after Mason ships
**When** the affected Mason verb is re-run
**Then** the improved behaviour is observed
**And** the Mason repository shows no corresponding change

**Given** the observation
**When** it is recorded
**Then** SM-4 is marked satisfied with the CFE version and the date

*Effort: XS. Realizes SM-4. Depends on an external event; may complete after v1 ships.*

**SM-4 SATISFIED — CFE v8.82.0, 2026-08-21** (provisional; re-verify tracked as `DW-5-4-1`).
The external event occurred 2026-08-20: CFE MINOR v8.82.0 landed (merge `604549100a`, followed
same-day by PATCH passes v8.82.1–v8.82.3). Verified three ways on 2026-08-21:
(1) **Zero Mason change** — `git diff --name-only 604549100a~1 604549100a -- src/shared/packages/pyforge-mason`
is empty; only CFE surface files moved. (2) **The improvement reaches a Mason verb** — the
`optimize_recipe` adapter wraps `recipe_optimizer.py` (`cfe.py` `_CFE_SCRIPTS`), whose
`_read_conda_forge_python_floor()` v8.82.0 repaired: executed A/B shows the pre-8.82.0
`parents[3]` walk resolves `.claude/` as repo root (pinning file unreachable — the hardcoded
`3.10` fallback fired on every call since it shipped), while the new `_paths.get_repo_root()`
resolves the real root and finds `.pixi/envs/local-recipes/conda_build_config.yaml`. Every
network-touching verb likewise inherits `_http.py`'s v8.82.x JFrog host-gating. (3) **The
affected verb re-runs green through the inherited code** — `mason recipe optimize
recipes/channels --format json` → `status: ok`, real STD-002 suggestion returned.
**Provenance note, recorded honestly:** v8.82.0 was produced by this effort's own closing
retrospective (Story 5.5, Rule 2), not by an unrelated effort. The live `python_min` floor
(`3.10`) currently coincides with the old fallback, so the verb-level output delta materializes
only when conda-forge bumps the floor. Both caveats are why this record is provisional:
`DW-5-4-1` re-confirms at the next organic CFE MINOR (one produced outside Mason's own chain).

**SM-4 re-verified — CFE v8.91.7, 2026-10-04** (Story 27.2 closes `DW-5-4-1`). Organic CFE
MINOR/PATCH chain since v8.82.0 includes doctor Story 41.x test-only bumps and mason Story
27.2's v8.91.6–8.91.7 surface work — all outside `src/shared/packages/pyforge-mason/`.
Re-ran `pixi run --frozen -e pyforge-mason pyforge mason recipe optimize recipes/ironcalc
--format json` → `status: ok`, `suggestions_found: 0` (inherits `_paths.get_repo_root()` floor
read and v8.82.x host-gating with no Mason diff). Same command on `recipes/channels` still
surfaces STD-002 for the co-located legacy `meta.yaml`, confirming the verb still reads live
CFE optimizer output without a Mason code change.
