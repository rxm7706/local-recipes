---
title: "113.14: a challenge run has a ceiling, and --audit a section selector"
type: bugfix
ticket: 14
created: '2026-11-01'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-01.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/challenge_harness.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml
---

<intent-contract>

## Intent

**Problem:** a challenge run has no configured ceiling on time or size. Line numbers are at `03a7aff5d9`.

- The only bound is `_DEFAULT_TIMEOUT_S = 3600.0`
  (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/challenge_harness.py:31`, read at `:120`). The
  Constraint "every hard limit is expressed as configuration" (`SPEC.md:1161`) forbids a hard-coded limit, and the
  dispatch readiness hook, synchronous by MARSHL-CAP-300's choice, waits on it for up to an hour before launch (EGM audit
  MAR-M-D6).
- Targets and the Dream context are whole files with no selector. `audit_plan`
  (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py:484-498`) hands reviewers whole `SPEC.md`
  and `epics.md` files and the whole Dream; marshal's `epics.md` alone is 1,030,449 bytes, more than one reviewer's
  context, so an automated sweep cannot review it (MAR-E4). The 2026-11-01 audit ran by hand on slices for this reason.

**Approach (operator ruling 2026-11-01: `--audit` reviews each station's newest CAP slice and its epic range; story specs
are left to the readiness stage; L effort, parked at backlog):**
- **The ceiling.** `[challenge].timeout_s`, a per-stage map with a short `readiness` default, joins
  `CHALLENGE_BLOCK_KEYS` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py:69-71`) and
  `ChallengeConfig`; `ClaudeChallengeRunner` reads it in place of `_DEFAULT_TIMEOUT_S`. A turn cap joins the challenge
  argv if the claude profile supports one. A run past its timeout is unevaluable (exit 1), never a hang.
- **The selector.** A section selector (a Dream heading, a CAP range or an epic range) extracts a slice into a Tier-3
  target the way `write_drift_target` does, for `--target` and for the Dream context path.
- **The audit plan.** `audit_plan` reviews each station's newest CAP slice (mint) and the epic range that decomposes it
  (decompose) across the whole fleet, as ruled; story specs stay with the readiness stage.
- **The contract follows the code.** The memlog events for MAR-M-D6 and MAR-E4 and the operator's decision are already on
  `spec-pyforge-marshal` (commit `7dde4a0202`). Re-derive MARSHL-CAP-298, MARSHL-CAP-299 and MARSHL-CAP-302 with `bmad-spec` to name the
  ceiling and the selector, anchored on MARSHL-CAP-299's intent ("nothing about the challenger lives in code") and on
  `SPEC.md:1159` and `:1161`; MARSHL-CAP-300 records that the synchronous readiness wait is bounded by `timeout_s`. Then the
  cascade re-stamp and the scoped stamp.
- **After this story.** The first automated `marshal factory challenge --audit` runs only after this story lands
  (operator ruling 2026-11-01).
- **`type: fix`, no flag** (`spec-feature-flag-governance` Q1); the block is read only while
  `pyforge.marshal.egm_policy_block` is on, and `--audit` stays behind `pyforge.marshal.egm_audit`.

Ledger key: `113-14-a-challenge-run-has-a-ceiling-and-audit-a-section-selector`.
Type / Effort / Deps: fix / L / —.

### Living CAP citations

- **`spec-pyforge-marshal` MARSHL-CAP-298** (FR-240): every challenge run; its ceiling.
- **MARSHL-CAP-299** (FR-241): the `[challenge]` block gains `timeout_s`.
- **MARSHL-CAP-302** (FR-244): the audit sweep's plan and selector.
- **MARSHL-CAP-300** (FR-242): re-derived text only (the bounded readiness wait).
- This story mints no CAP. Origin: `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-01.md`
  (cluster MAR-CL9: MAR-M-D6, MAR-E4); the operator's ruling of 2026-11-01 on the audit scope.

## Acceptance Criteria

- **AC1 — The ceiling is configuration.** A `[challenge]` block with `timeout_s` validates and composes; the runner's
  timeout for a stage is the block's value, else the per-stage default (a short `readiness` default); no literal
  `3600` remains in `adapters/challenge_harness.py`
  (`src/shared/packages/pyforge-marshal/tests/unit/test_challenge_harness.py`).
- **AC2 — A timeout is unevaluable.** A stubbed session that outlives its timeout is killed and the verb exits 1 with
  outcome `error`; in dispatch the readiness hook reports `MRS-DISP-067` and the launch proceeds.
- **AC3 — The selector.** A Dream heading, a CAP range (`MARSHL-CAP-298..MARSHL-CAP-303`) and an epic range each slice into a Tier-3
  target file holding exactly that section, for `--target` and for the Dream context
  (`src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py`).
- **AC4 — The audit plan.** On a fixture fleet, `audit_plan` targets each station's newest CAP slice and its epic range,
  never a whole `SPEC.md`, `epics.md` or Dream, and no story spec.
- **AC5 — The contract.** MARSHL-CAP-298, MARSHL-CAP-299, MARSHL-CAP-300 and MARSHL-CAP-302 read as the Approach states, re-derived by `bmad-spec`
  (both self-validate passes logged); `spec-surface-check`, `chain-currency-sweep-check` and `chain-completeness-check`
  exit 0.
- **AC6 — Mutation.** Restoring the literal 3600 timeout fails AC1's test; returning whole files from `audit_plan` fails
  AC4's. Restore each.
- **AC7 — The suites.** `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` green.

## Boundaries & Constraints

**Always:**
- Write slices only under Tier 3 (`implementation-artifacts/egm/`); pass them as absolute paths.

**Ask first:**
- The default per-stage timeouts, and how "newest CAP slice" is chosen when a station's newest Dream entry spans more
  than one Spec.

**Never:**
- Never let a challenge block a dispatch past its configured ceiling; never review a story spec in `--audit`; never
  hand-edit `SPEC.md`.

</intent-contract>

## Binding

- Parent capability: `spec-pyforge-marshal` MARSHL-CAP-298 (FR-240).
- Parent capability: `spec-pyforge-marshal` MARSHL-CAP-299 (FR-241).
- Parent capability: `spec-pyforge-marshal` MARSHL-CAP-302 (FR-244).

Parent: `spec-pyforge-marshal` MARSHL-CAP-298, MARSHL-CAP-299 and MARSHL-CAP-302 (a fix; no CAP minted)

- Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-11-01 (the audit lands) entry.
- Research: `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-01.md` (MAR-CL9).
- Epic: Epic 113.
- Ledger key: `113-14-a-challenge-run-has-a-ceiling-and-audit-a-section-selector`.
- Deps: —.
- Surface: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py`,
  `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/challenge_harness.py`,
  `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py`,
  `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_harness.py`,
  `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py` and the re-derived `SPEC.md`; within
  `marshal-policy.toml` `[epic_surfaces]."113"`.
- Minted 2026-11-01 by the EGM fleet audit (marshal Story 113.7); parked at `backlog` outside the Story 113.7 landing PR
  (operator ruling 2026-11-01: L effort).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`).

**Run before the push:**
- `pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_challenge_harness.py src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py` — expected: pass.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-coverage-gate` — expected: exit 0.
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.
- `pixi run --frozen -e pyforge-guild spec-surface-check` — expected: exit 0 after the scoped stamps.

## Auto Run Result

Status: done

Summary (2026-11-01, landed in one PR with mason 25.17/25.18 and steward 118.7/118.8, operator 2026-11-01):
- Ask-first answered by the operator 2026-11-01 (marshal memlog `(decision)`): `readiness` 600 s, every other stage 3600 s; the newest CAP slice comes from the station's own Spec, the highest CAP plus the contiguous run citing the same newest `Dream entry <date>`, and the epic range is the epics whose heading names a slice CAP.
- AC1: `timeout_s` joins `CHALLENGE_BLOCK_KEYS` (a stage → positive finite seconds map; anything else excludes the layer, `MRS-POLICY-002`); `ChallengeConfig.timeout_for(stage)` falls back to `READINESS_TIMEOUT_S` / `STAGE_TIMEOUT_S`; `ChallengeRunner.run` takes the ceiling; no `3600` remains in `adapters/challenge_harness.py`.
- AC2: a session past its ceiling is killed (`ChallengeTimeout`), the verb exits 1 with outcome `error`; a timed-out dispatch readiness review reports `MRS-DISP-067` and the launch proceeds (`test_dispatch.py::test_a_timed_out_readiness_review_warns_and_the_launch_proceeds`). No turn cap: the packaged `claude` profile declares none.
- AC3: `--section` / `--dream-section` take `CAP-a..CAP-b`, `epic:N[..M][,...]` or `heading:<text>` and write the slice under `implementation-artifacts/egm/` (refused elsewhere); CAPs are read as bullets and as `### CAP-n — ` headings (mason writes MARSHL-CAP-14..MARSHL-CAP-35 as headings).
- AC4: `audit_plan` returns `AuditRun`s targeting each station's newest CAP slice (mint) and epic range (decompose), never a whole `SPEC.md`, `epics.md` or Dream, no story spec; the audit's decompose standard is the CAP slice; the Dream context is the cited entry, else the newest entry naming a slice CAP, else the newest entry, journaled as `dream_choice`; a station that cannot be sliced is a gap (exit 1). On main: marshal MARSHL-CAP-298..303 / Epic 113 (cited); atlas MARSHL-CAP-72, scribe MARSHL-CAP-32, steward MARSHL-CAP-178 (names-cap); herald MARSHL-CAP-61, warden MARSHL-CAP-26, mason MARSHL-CAP-35, doctor MARSHL-CAP-93 (newest); no gaps.
- AC5: MARSHL-CAP-298, MARSHL-CAP-299, MARSHL-CAP-300 and MARSHL-CAP-302 re-derived by script render (operator approval 2026-11-01), both self-validate passes on the memlog; FR-240/241/242/244 amended in place.
- AC6: restoring a literal 3600 fails `test_no_literal_ceiling_remains_in_the_harness`, `test_a_session_past_its_ceiling_is_a_timeout` and `test_runner_launches_the_claude_binary_and_logs_its_output`; returning whole files from `audit_plan` fails `test_the_audit_plan_targets_each_station_s_newest_cap_slice_and_its_epic_range` and `test_the_audit_prompts_never_name_a_whole_station_file`. Both restored byte-identical.
- AC7: the three challenge test files 227 passed; `pyforge-marshal-test` 13,736 passed with one failure outside this story (`test_conda_forge_expert_not_replaced`, the uncommitted CFE retro of Story 25.17, which clears once that lands in its `retro(cfe):` commit); coverage of the three modules 99.4 / 88.8 / 97.4 %; `lint-types` exit 0. Final numbers are the landing PR's preflight.

## Spec Change Log

- 2026-11-01: implemented. Deviations, flagged for the operator: the Dream-context fallback for a slice that cites no Dream entry (names-cap, else newest, journaled as `dream_choice`) and the gap rule are the session owner's choices, recorded as a marshal memlog `(decision)`; the audit's decompose standard narrows from the whole `SPEC.md` to the CAP slice (else the decompose run would still read the whole Spec); `marshal-policy.toml`'s commented `[challenge]` example gains the `timeout_s` key; mason's newest-entry Dream context (a CI/CD entry) is unrelated to MARSHL-CAP-35 until a Dream entry names it.
- 2026-11-01: minted from the EGM fleet audit (`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-01.md`, cluster MAR-CL9: MAR-M-D6, MAR-E4)
  and the operator's ruling of 2026-11-01 (`--audit` scope is each station's newest CAP slice and its epic range; story
  specs left to readiness; L effort, parked at backlog). `type: fix`, no flag, no CAP.

## Review Triage Log

- 2026-11-01 — independent review 1 (read-only, separate agent; diff against this spec): 1 major, 7 minor, 4 nits. Major: in `--audit` a station skill's `rules` run still read the whole station Dream (AC4) → fixed: it takes its station's mint Dream slice, or no Dream. Minor, all fixed: the Tier-3 guard was lexical (`..` escaped it; `artifact_dir` now refused when absolute or with `..`); a 401-digit `timeout_s` raised `OverflowError` from compose; fenced bullet CAPs counted; `caps_named_in` and `names_cap` disagreed on qualifiers and en-dash ranges (one rule now); an undecodable file crashed instead of refusing or gapping; duplicate headings were unselectable (`heading:<text>#N`); ad hoc slices shared one folder across runs (now the run folder). Nits 9 (a trailing non-dated heading joins the last dated Dream entry), 10 (the kill reaches only the direct child; the hook's wall time adds the version probe and two git status calls) and 12 (tiny ceilings accepted; a station block replaces the repo default's `timeout_s` whole) left as recorded.
- 2026-11-01 — re-review 2: fixes 1–7 and 11 verified; two new minor defects from the fixes: the session could rewrite its run-folder slices (→ a `Write(/{run_dir}/slices/**)` deny), and CAP dash ranges were unbounded and read a bare hyphen as a range (→ a hyphen range needs `CAP-` on the right; ascending, at most 500 wide). Nits: `AuditRun` docstring; an orphan run folder on refusal (now removed).
- 2026-11-01 — re-review 3: A, B and the nits verified fixed, no new defect; the four test files 407 passed; SPEC MARSHL-CAP-298/MARSHL-CAP-302 wording matches the code.

## Criteria from v6 epics.md (Story 113.14)

As the operator who will run the first automated audit,
I want a configured per-stage timeout on every challenge run and a section selector that slices a Dream heading, a CAP range or an epic range into a Tier-3 target,
So that no challenge holds a dispatch for an hour, no whole-file target overflows a reviewer's context, and `--audit` reviews each station's newest CAP slice and its epic range.

**Type:** fix • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-298 (FR-240), MARSHL-CAP-299 (FR-241) and MARSHL-CAP-302 (FR-244); a fix, no new CAP; AD-5, AD-35 • EGM audit 2026-11-01 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-01.md`, cluster MAR-CL9: MAR-M-D6, MAR-E4) • operator ruling 2026-11-01: `--audit` reviews each station's newest CAP slice and its epic range, and story specs are left to the readiness stage; L effort, parked at backlog outside the Story 113.7 landing PR
**Flag:** none (`spec-feature-flag-governance` Q1, a fix; the `[challenge]` block is read only while Story 113.2's `pyforge.marshal.egm_policy_block` is on, and `--audit` stays behind Story 113.5's `pyforge.marshal.egm_audit`)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/challenge.py` (`CHALLENGE_BLOCK_KEYS`, `ChallengeConfig`), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/challenge_harness.py` (`_DEFAULT_TIMEOUT_S`, `ClaudeChallengeRunner`), `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py` (`audit_plan`, the section selector beside `write_drift_target`), `src/shared/packages/pyforge-marshal/tests/unit/test_challenge_harness.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_factory_challenge.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md` (re-derived by `bmad-spec`, never by hand)
**Spec:** `planning-artifacts/specs/spec-113-14-a-challenge-run-has-a-ceiling-and-audit-a-section-selector.md`
**Given** `03a7aff5d9`, where the only bound on a challenge run is `_DEFAULT_TIMEOUT_S = 3600.0` (`adapters/challenge_harness.py:31`, `:120`), against the Constraint that every hard limit is configuration (`SPEC.md:1161`), dispatch waits on it for up to an hour, and `audit_plan` (`cli/challenge.py:484-498`) hands reviewers whole `SPEC.md`, `epics.md` and Dream files (marshal's `epics.md` alone is 1,030,449 bytes)
**When** the story lands
**Then** `[challenge].timeout_s`, a per-stage map with a short `readiness` default, joins `CHALLENGE_BLOCK_KEYS` and `ClaudeChallengeRunner` reads it in place of `_DEFAULT_TIMEOUT_S`, with a turn cap in the challenge argv if the claude profile supports one; a section selector (a Dream heading, a CAP range or an epic range) writes the slice to a Tier-3 target the way `write_drift_target` does, for `--target` and for the Dream context path; `audit_plan` reviews each station's newest CAP slice and its epic range across the fleet
**And** a run past its timeout is unevaluable (exit 1, never a hang); tests in `test_challenge_harness.py` and `test_factory_challenge.py` pin the timeout read, the selector's slices and the audit plan; MARSHL-CAP-298, MARSHL-CAP-299 and MARSHL-CAP-302 are re-derived to name the ceiling and the selector (anchored on MARSHL-CAP-299's intent and `SPEC.md:1159` and `:1161`), and MARSHL-CAP-300 records that the synchronous readiness wait is bounded by `timeout_s`; the first automated `marshal factory challenge --audit` runs only after this story (operator ruling 2026-11-01); cascade re-stamp and scoped stamp; `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` green
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-240` (FR-240), `MARSHL-REQ-241` (FR-241) and `MARSHL-REQ-244` (FR-244). Restored: `MARSHL-REQ-240` from `archive-v6/epics.md` line 11415 (Story 113.14's `**FR/AD:**` line: `FR-240`); `MARSHL-REQ-241` from `archive-v6/epics.md` line 11415 (Story 113.14's `**FR/AD:**` line: `FR-241`); `MARSHL-REQ-244` from `archive-v6/epics.md` line 11415 (Story 113.14's `**FR/AD:**` line: `FR-244`).
