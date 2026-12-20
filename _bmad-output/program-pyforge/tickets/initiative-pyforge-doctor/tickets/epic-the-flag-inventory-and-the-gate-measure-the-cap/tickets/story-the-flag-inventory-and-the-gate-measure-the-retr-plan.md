---
title: "51.1: the flag inventory and the gate measure the retrofit as ruled"
type: bugfix
ticket: 1
created: '2026-10-26'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
context:
  - scripts/flag_inventory.py
  - scripts/flag_gate_check.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py
  - docs/governance/guild-roster.json
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - tests/scripts/test_flag_inventory.py
  - tests/scripts/test_flag_gate_check.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py
---

<intent-contract>

## Intent

**Problem:** the retrofit (spec-feature-flag-governance FTFLAG-CAP-7) is minted against two numbers the inventory reports: runtime rows with no flag, and warned specs. Measured on 2026-10-26 at `97c8211773`, neither was the ruling's number.
- **The join lost rows.** `capability_effect._story_surface_by_cap` joins a CAP to the *last* `epics.md` story block that cites it. Steward Story 111.1 (done) cites `spec-pyforge-steward:STEWRD-CAP-1` through `spec-pyforge-steward:STEWRD-CAP-168` on one line with a planning-only Surface, so every steward CAP read `unresolved` and twelve runtime rows vanished; marshal 108.1 did the same to marshal DOCTOR-CAP-1, DOCTOR-CAP-2 and DOCTOR-CAP-3. The join also admits a story at any status, so `spec-python-foundry-cutover` CUTOVR-CAP-6 read `runtime` because blocked Story 44.9 names `cli.py` in its Surface.
- **The warning counted history.** The gate's `flag-pre-rule` warned on every pre-rule `type: feature` spec: 840, of which 826 are `done`. Scope ruling 3 (2026-09-28) names the warned population as *stories already in backlog*; a done story's capability is retrofitted at the CAP (one flag per CAP), and its spec is never rewritten.
- **CAPs were attributed to every Spec on a line.** `_caps_cited_on_spec_line` gives each CAP on a line to every Spec the line names, so steward Story 13.5's `spec-pyforge-steward:STEWRD-CAP-107 (<- spec-scratch-worktree-lifecycle CAP-4, CAP-5)` made steward DOCTOR-CAP-5 `runtime`, and Story 86.1's `spec-pyforge-unifying-strategy UNIFY-CAP-10 over the DOCTOR-CAP-6 seam ... spec-python-foundry-cutover` made two unbuilt cutover capabilities `runtime`. The same reading let a retrofit story for `spec-pyforge-core` CORE-CAP-11 that names the station's inventory file gate the station Spec's DOCTOR-CAP-11 too.
- **The flag platform cannot flag itself.** A capability whose code is the flag reader is covered only by an exempt retrofit story (operator ruling R4), which the inventory could not read.

**Approach:**
- Doctor gains `_story_surface_citations_by_cap`: every citing story of each CAP, `epics.md` order then story specs, deciding nothing. The caller-reach detector keeps `_story_surface_by_cap` (last-wins) unchanged.
- Doctor gains `_caps_attributed_on_line`: each CAP token belongs to the nearest Spec mention on its left (else the first on its right); a mention inside a parenthetical speaks until the group closes; a mention of a Spec that is not open keeps its CAPs out of every open Spec; an open Spec's bare name inside a path (`.../pyforge-steward.md`) is not a mention. A `spec-<name>` token counts as a mention only when it names a tracked Spec folder, open or ended (`spec-surface-check` is a tool, `spec-21-4` a story file). The citations join and the inventory's flag and cover reads use it.
- In the citations join a story block also ends at the next `## ` heading, so an epic heading and its intro never join the story above them (the last-wins join keeps its reading).
- Measured and not adopted: dropping `type: fix` stories from a CAP's runtime reach would leave 35 runtime rows with no evidence (marshal `status`, `watch`, steward `workspace clean` among them), so a fix story's code `Surface:` still counts.
- The inventory joins through landed stories only (an `epics.md` story whose ledger key reads `done` in the tracked `sprint-status-ledger.yaml`; a story spec with `status: done`) and keeps the best-classified Surface (runtime over module over planning over unresolved; a tie keeps the earliest). A project with an `epics.md` and no readable ledger is exit 2.
- The gate's `flag-pre-rule` warns only on a spec whose status is not in `ENDED_STORY_STATUSES` (`done`, `superseded`); the inventory's warned list follows, so report and gate cannot disagree.
- The roster gains `flag_retrofit_cover_exemptions` (`["flag-infrastructure", "detector-or-gate"]`: R4's value, and the operator's amendment of 2026-10-26 for a capability that is itself a gate; a governance act with its `$comment`); the inventory reads an exempt story under that value whose `Parent:` line cites the Spec and CAP as the CAP's cover (`exempt: <value> (<story key>)`), never counted unflagged. A prose citation covers nothing. The script holds no copy of the value.

Ledger key: `51-1-the-flag-inventory-and-the-gate-measure-the-retrofit-as-ruled`.
Type / Effort / Deps: fix / M / none.

### Living CAP citations

- **`spec-pyforge-doctor` DOCTOR-CAP-20** — the per-station flag inventory (Story 34.4) this fix corrects; the gate is Story 34.2's.
- **`spec-feature-flag-governance` FTFLAG-CAP-2 and FTFLAG-CAP-7** — the gate and the retrofit; rulings R4, R6 and R8 of 2026-10-26.
- **Charter section 6** — the evaluator stays outside every station package; Doctor's join is imported, never re-implemented.

## Acceptance Criteria

- **AC1 — A later chore cannot hide a landed row.** A done story citing `DOCTOR-CAP-1..DOCTOR-CAP-2` with a planning Surface after a done story whose Surface names `cli.py` leaves DOCTOR-CAP-1 `runtime`.
- **AC2 — Only a landed story joins.** A `blocked` story's Surface does not classify its CAP; the row reads `no landed story cites this CAP (1 citing story not done)`; a story spec at `in-review` does not join through its Parent line.
- **AC3 — Best class wins.** Among landed citations ordered module, none, runtime, the row reads `runtime`.
- **AC4 — The warning.** A pre-rule feature spec at `done` or `superseded` is not warned; at `blocked` it is.
- **AC5 — The cover.** An exempt story under `flag-infrastructure` whose `Parent:` line cites the CAP reads `exempt: flag-infrastructure (<key>)` and is not counted; the same story citing the CAP only in prose covers nothing; `docs-only` covers nothing; a tree key is named before a cover.
- **AC8 — Attribution.** On `spec-a CAP-1 (<- spec-x CAP-2), CAP-3`, spec-a holds DOCTOR-CAP-1 and DOCTOR-CAP-3 and nothing holds DOCTOR-CAP-2; on `spec-a CAP-1 ... spec-b`, spec-b holds nothing; a bare name in a path is not a mention; `spec-surface-check` is no mention.
- **AC9 — Block boundary.** An epic heading and intro that cite a CAP never join the story that precedes them in the citations join.
- **AC6 — No ledger is exit 2** naming `sprint-status-ledger.yaml`, nothing written.
- **AC7 — The scripts suite's import pin holds** (no new stdlib import in `flag_inventory.py`); the inventory names no exemption value.

## Boundaries & Constraints

**Always:**
- Keep the caller-reach detector's join as it was; the inventory reads the new citations join.

**Never:**
- Never read the Tier-3 feed; the tracked ledger is the twin of record. Never rewrite a done spec to clear a warning.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-doctor` DOCTOR-CAP-20 (the flag inventory); the Guild rulings R4, R6, R8 of 2026-10-26 on `spec-feature-flag-governance` FTFLAG-CAP-7.
- Dream: `docs/dreams/pyforge-doctor.md` § *Realization log*, the 2026-10-26 (the inventory and the gate measure the retrofit as ruled) entry.
- Epic: Epic 51, minted with this story.
- Ledger key: `51-1-the-flag-inventory-and-the-gate-measure-the-retrofit-as-ruled`.
- Deps: none.
- Minted 2026-10-26 in one chain commit; built in the same PR (the DOCTOR-CAP-7 retrofit effort: marshal Epic 110, steward Epic 114, atlas Epic 42, scribe Epic 29, doctor Epic 51).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_flag_inventory.py tests/scripts/test_flag_gate_check.py -q` — expected: pass (AC1–AC7).
- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py -q` — expected: pass.
- `pixi run --frozen -e pyforge-guild flag-inventory` — expected: exit 0, eight reports regenerated.
- `pixi run --frozen -e pyforge-guild flag-gate-check` — expected: exit 0.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — expected: pass.

## Auto Run Result

Status: done

Summary: built and reviewed in the DOCTOR-CAP-7 retrofit PR (2026-10-26).

## Spec Change Log

- 2026-10-26: minted from the station Dream's entry of 2026-10-26 at the operator's approval of the DOCTOR-CAP-7 retrofit sheet (R1–R8).

## Review Triage Log

- (none yet)

## Criteria from v6 epics.md (Story 51.1)

As the Smith who mints retrofit stories against the flag inventory, and the operator who reads the gate's warnings,
I want the inventory to join a capability through its landed citing stories only and keep the best-classified Surface, the gate's `flag-pre-rule` warning to cover live pre-rule specs only, and an exempt retrofit story under a roster-declared value to read as a capability's cover,
So that a later chore citing a CAP range cannot hide a runtime row, a blocked story cannot make an unbuilt capability runtime, a done story's historical spec is never rewritten to clear a warning, and the flag platform's own capability is covered without a recursive flag.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-20 (the flag inventory, Story 34.4) and the gate (Story 34.2) under the Guild flag rule (spec-feature-flag-governance, the gate and retrofit capabilities; operator rulings R4, R6 and R8 of 2026-10-26); Charter section 6
**Flag:** none (`type: fix`; a detector-or-gate change)
**Surface:** `scripts/flag_inventory.py`, `scripts/flag_gate_check.py`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py` (`_story_surface_citations_by_cap`, `_iter_epics_story_citations`, `_iter_story_spec_citations`), `docs/governance/guild-roster.json` (`flag_retrofit_cover_exemptions`), `tests/scripts/test_flag_inventory.py`, `tests/scripts/test_flag_gate_check.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py`, `docs/governance/flag-inventory/*.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-51-1-the-flag-inventory-and-the-gate-measure-the-retrofit-as-ruled.md`
**Given** at `97c8211773` the inventory read 30 runtime rows while the checked-in reports said 49, because steward Story 111.1's one-line citation of `spec-pyforge-steward:STEWRD-CAP-1` through `spec-pyforge-steward:STEWRD-CAP-168` with a planning Surface won the last-wins join, and the gate warned on 840 specs of which 826 are done
**When** the join reads landed stories only and keeps the best class, the warning narrows to live specs, and the roster names `flag-infrastructure` as the one cover value
**Then** the regenerated inventories read every runtime row from a landed story, each CAP attributed to the Spec it sits beside (steward DOCTOR-CAP-5 and cutover DOCTOR-CAP-6 and DOCTOR-CAP-10 stop reading `runtime`), the gate warns on the 13 live pre-rule specs only, a cover comes only from a `flag-infrastructure` story's `Parent:` line, and the inventory exits 2 naming the ledger when a project with an `epics.md` has none
**And** `detectors-ci`, the scripts suite and `pyforge-doctor-test` stay green; the caller-reach detector's own last-wins join is unchanged
Epic 52 was never used; done epic keys never move.
