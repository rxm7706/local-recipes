---
title: "113.18: The first automated audit lands its residue"
type: chore
ticket: 18
created: '2026-11-05'
status: done
baseline_revision: '836a2ee286'
review_loop_iteration: 1
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-chain-has-a-challenger-egm-goldfish-reviewer/tickets/story-the-first-fleet-audit-runs-and-lands-its-residue-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The first `marshal factory challenge --audit` ran on 2026-11-05 on `claude-sonnet-5-5`: 26 runs, 1,057 findings
(139 high, 680 medium, 238 low), 2 h 44 min, $45.11 at catalog rates. Its reports sit in gitignored Tier 3, and MARSHL-CAP-302 says a
report file alone is never the residue.

**Approach:** Nine Sonnet agents verified the 139 high findings against `main` at `836a2ee286`, and five more tried to overturn
the 73 rejections and ran a consequence check on the 22 accepts that change code, a test, a Spec, a story spec or a ledger. The
triage recommended 53 accepts, 68 rejections and 18 deferrals, and the operator ruled "Accept all 53". This story lands that
result as Story 113.7 landed the audit of 2026-11-01: one research file per station, one memlog event per accepted finding, a
re-derive where the contract changes, and the cascade. The accepted fixes to skills and recipes are parked on their own stories,
because a recompile pass and a recipe campaign are separate work.

Ledger key: `113-18-the-first-automated-audit-lands-its-residue`. Type / Effort / Deps: docs / M / Story 113.17.

### Living CAP citations

- **MARSHL-CAP-302** — one audit sweep says where the fleet stands; this story is the durable residue of its first automated run.
- **MARSHL-CAP-303** — an accepted finding travels the chain's only write path; the events go through `memlog.py` by hand, as Story 113.7's did.

## Acceptance Criteria

- **AC1 — The run is recorded.** The Tier-3 reports are under `_bmad-output/projects/pyforge-marshal/implementation-artifacts/egm/audit-2026-11-05/` in the primary checkout, with the triage in `triage-2026-11-05.md`; the marshal Dream's Realization log records the date and the headline counts.
- **AC2 — The residue.** Eight `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md` files, each with every high finding's decision, reason and carrier, the headline counts, and a count of the findings not triaged. Marshal's also carries the rules stage, the fleet totals and the three findings the triage added.
- **AC3 — The memlogs.** One `EGM audit 2026-11-05 finding <ID> accepted` event per accepted finding on its owning Spec, 53 in all, and the operator's ruling on marshal's memlog.
- **AC4 — The re-derives.** MARSHL-CAP-70, MARSHL-CAP-71 and MARSHL-CAP-72 (atlas), MARSHL-CAP-93 (doctor), MARSHL-CAP-35 (mason), MARSHL-CAP-32 (scribe) and MARSHL-CAP-26 with the Leak guard glossary line (warden) are re-derived from memlog capability entries, script-rendered, with both self-validate passes logged.
- **AC5 — The rules.** `AGENTS.md` carries RUL-A-F1 and RUL-A-F2, and RUL-A-F3 waits for the next `bmad-project-context` refresh on `DW-scribe-egm-2026-11-05-3`; `CHAIN-STANDARD.md` carries RUL-C-F3, RUL-C-F4 and RUL-C-F7; `docs/dreams/one-chain-per-station.md` carries RUL-C-F1.
- **AC6 — The notes.** Dated notes land on marshal Stories 113.1, 113.2, 113.4, 113.5 and 113.6, mason Stories 25.1, 25.2, 25.17 and 25.18 and warden Stories 16.2 and 16.4. Story 118.3's text takes STW-D-F6 and STW-M-F2, and its status does not move.
- **AC7 — What is parked has an owner.** Stories 113.19, 25.19 and 29.5 sit at `backlog` with tracked specs; each deferred finding is on a deferred-work row or names its story; the MCP runner decision is an operator-owned row.
- **AC8 — The gates.** `chain-completeness-check`, `dream-chain-check`, `deferred-work-check`, `ledger-regression-check`, `story-status-check` and `spec-surface-check` exit 0, and `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` exits 0.

## Boundaries & Constraints

- The 680 medium and 238 low findings are not triaged. The residue counts them as not triaged, never as rejected. Their text stays in the Tier-3 markers.
- The first-pass brief told verifiers that reviewer severity runs loud, and all 139 highs fell to medium or low. The residue says so.
- 446 findings came from the 12 runs that read an unrelated Dream entry. Only the high ones were corrected by hand.
- RUL-A-F3 is accepted and not applied. Its line sits in the `bmad:context` block, which only a refresh may change, and a refresh re-verifies the whole block.

**Never:**
- Never hand-edit a `SPEC.md`; never write a ledger directly; never accept a finding without the operator's word; never recompile a skill here; never move Story 118.3's status; never write a `cfe-local-build-*` field by hand.

</intent-contract>

## Binding

Parent: `spec-pyforge-marshal` MARSHL-CAP-302

- Dream: `docs/dreams/pyforge-marshal.md` § *2026-11-01 — A stranger reads the chain*, Realization log.
- Epic: Epic 113.

## Verification

- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` — expected: exit 0.
- `git grep -c 'EGM audit 2026-11-05 finding' -- '*.memlog.md'` — expected: 53 lines in all across the owning Specs.

## Spec Change Log

- 2026-11-05: minted and landed in one PR on the operator's rulings of 2026-11-05.
- 2026-11-05: an independent review on the diff found 1 high, 9 medium and 12 low. All are fixed here. The high: MARSHL-CAP-26's first re-derive licensed what the leak guard forbids. RUL-A-F3's first form was a hand edit of the `bmad:context` block, so it is undone and parked. The review also widened Story 25.19 to both tracks and added `--rebuild`, moved STW-R-F2 and STW-R-F3 from Story 29.5 to Story 118.3, and narrowed the atlas and scribe re-derives to what the code does.

## Criteria from v6 epics.md (Story 113.18)

As the operator who asked where the fleet stands,
I want the first `marshal factory challenge --audit` recorded on the chain, each high finding with a decision and a reason,
So that the audit leaves a list on the Specs that own the fixes, not a report on one machine.

**Type:** docs • **Effort:** M • **Deps:** Story 113.17 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-302 (FR-244) and MARSHL-CAP-303 (FR-245); no new CAP • the operator's rulings of 2026-11-05 ("Yes, set it up", "Accept all 53")
**Flag:** none (`spec-feature-flag-governance` Q1: documents and contract text, no behaviour)
**Surface:** `_bmad-output/projects/pyforge-<station>/planning-artifacts/research/egm-audit-2026-11-05.md` (eight), each station Spec's `.memlog.md` and `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/.memlog.md`, `SPEC.md` of spec-pyforge-atlas, spec-pyforge-doctor, spec-pyforge-mason, spec-pyforge-scribe and spec-pyforge-warden (with warden's `glossary.md`), `AGENTS.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`, `docs/dreams/one-chain-per-station.md`, every station Dream's Realization log, dated notes on marshal Stories 113.1, 113.2, 113.4, 113.5 and 113.6, mason Stories 25.1, 25.2, 25.17 and 25.18, warden Stories 16.2 and 16.4, the text of steward Story 118.3 and `[epic_surfaces]."118"` in steward's `marshal-policy.toml`, comment text in `.claude/hooks/pre-shell.py` and `docs/governance/guild-roster.json`, `docs/reference/agent-instruction-notes.md`, deferred-work rows, the chain-currency cascade on each touched station
**Spec:** `planning-artifacts/specs/spec-113-18-the-first-automated-audit-lands-its-residue.md`
**Given** the first automated sweep ran on 2026-11-05 on `claude-sonnet-5-5` (26 runs, 1,057 findings: 139 high, 680 medium, 238 low), its reports sit in gitignored Tier 3, 12 of its 24 Dream-bearing runs read an unrelated Dream entry, and two verification passes put 53 of the 139 highs forward to accept, 68 to reject and 18 to defer
**When** the operator accepts the 53 and the residue lands in one PR
**Then** eight `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md` files carry every high finding's decision and reason and count the 918 findings not triaged, one memlog event per accepted finding sits on its owning Spec, MARSHL-CAP-70, MARSHL-CAP-71 and MARSHL-CAP-72 (atlas), MARSHL-CAP-93 (doctor), MARSHL-CAP-35 (mason), MARSHL-CAP-32 (scribe) and MARSHL-CAP-26 (warden) are re-derived, and the rules, notes and Story 118.3 text changes land
**And** the work this PR does not do is parked with an owner: Stories 113.19, 25.19 and 29.5 at `backlog`, the deferred findings on deferred-work rows or a named story, the MCP-runner decision on an operator-owned row; Story 118.3's status does not move; `pr-preflight` at full scope exits 0
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-244` (FR-244) and `MARSHL-REQ-245` (FR-245). Restored: `MARSHL-REQ-244` from `archive-v6/epics.md` line 11479 (Story 113.18's `**FR/AD:**` line: `FR-244`); `MARSHL-REQ-245` from `archive-v6/epics.md` line 11479 (Story 113.18's `**FR/AD:**` line: `FR-245`).
