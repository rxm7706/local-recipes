---
title: '163.1: estate verify holds the Guild to 3 GiB'
type: chore
ticket: 1
created: '2026-12-04'
status: done
story: 163-1-estate-verify-holds-the-guild-to-3-gib
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/estate_verify.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/prds/prd-pyforge-steward-2026-07-25/prd.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-163-1-estate-verify-holds-the-guild-to-3-gib.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
---

<intent-contract>

## Intent

**Problem:** after the 2026-12-04 estate refresh, STEWRD-CAP-5's bound of 2.5 GiB (2,560 MiB) no longer fit the Guild. It
measured 2,749 MiB in the refresh's own verify and 2,750 MiB in Story 161.1's. Against the 2,412 MiB it measured before
the refresh, it grew by 337 MiB, and 240 MiB of that is litellm. headroom-ai pulls litellm in from 0.40.0 on: conda-forge
has no 0.38 or 0.39, and 0.40.0, 0.41.0 and 0.42.0 all depend on `litellm >=1.96.2,<2.0`. The operator ruled on
2026-12-04: "increase limit to 3 gb".

**Approach:**
- `GUILD_SIZE_BOUND_MIB` becomes 3072, which is 3 GiB in `du -sm` units.
- STEWRD-CAP-5's success is rendered from a memlog decision entry, so that it reads 3 GiB (3,072 MiB).
- FR-34 cites "STEWRD-CAP-5's bound" by reference, so its text does not move; a currency note in the PRD records the change.
- `cfe`'s 2.5 GiB bound (STEWRD-CAP-188) stays as it is.

Ledger key: `163-1-estate-verify-holds-the-guild-to-3-gib`.

### Living CAP citations

- STEWRD-CAP-5 (amended: the bound reads 3 GiB, 3,072 MiB).
- No AD moves.

## Boundaries & Constraints

**Never:**
- Never move `cfe`'s bound or any pin in this story.

## Acceptance Criteria

**Given** STEWRD-CAP-5 bounds the Guild at 2.5 GiB (2,560 MiB) and the Guild measures 2,750 MiB after the 2026-12-04 refresh
**When** STEWRD-CAP-5's success reads 3 GiB (3,072 MiB) and `GUILD_SIZE_BOUND_MIB` is 3072
**Then** a verify's `guild-bound` row reads `ok` at 2,750 MiB and at 3,072 MiB, and `red` above 3,072 MiB
**And** `cfe`'s 2.5 GiB bound (STEWRD-CAP-188) is unchanged

- **AC1.** Expected: `test_the_guild_bound_is_cap_5s_3_gib_in_mib`,
  `test_a_guild_at_or_under_the_bound_is_ok[measured-2026-12-04]` and `test_guild_bound_row` (the bound plus one is red)
  pass.
- **AC2.** Expected: STEWRD-CAP-5's success in `SPEC.md` reads "3 GiB (3,072 MiB)", and STEWRD-CAP-188's text is unchanged.

</intent-contract>

## Verification

```bash
pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py -q
```

## Evidence (2026-12-04)

**Red first.** With the tests asking for 3072 and the constant still 2560, two tests failed:
`test_the_guild_bound_is_cap_5s_3_gib_in_mib` and `test_a_guild_at_or_under_the_bound_is_ok[measured-2026-12-04]`.
With the constant at 3072, `test_a_guild_at_or_under_the_bound_is_ok` still held a literal 2560 for the row's
`bound_mb`, and it now reads 3072. All 38 tests in the file pass.

**The measurement the ruling rests on.** `du -sm .pixi/envs/pyforge-guild` read:
- 2,749 MiB in the refresh's own verify;
- 2,750 MiB in Story 161.1's full verify;
- 2,412 MiB on `origin/main` before the refresh (893ded44f3).

The per-package sizes (file blocks summed from each package's `conda-meta` record, hardlinks counted once) are in Story
161.1's spec and in the steward Dream entry "The estate verify after a refresh reads true".

## Independent review (2026-12-04)

A separate reviewer read the diff at 2d06832f86. Findings taken:
- The bound test's docstring no longer calls the Guild "mostly litellm". It now says litellm is 240 MiB of the 337 MiB
  the Guild grew by.
- This spec states which measurement each figure comes from (2,749 MiB or 2,750 MiB), and why the cut-off is 0.40.0.

Findings not taken:
- **The SPEC.md route.** It was rendered by an anchor-asserting script with the operator's approval in session. That is
  the sanctioned form under the session hook, which blocks a direct SPEC.md write (team memory
  `spec-md-renders-need-operator-approval-in-session`).
- **The red-first count.** The reviewer derived four failures by reading the tests. The run showed two: the test that
  compared `bound_mb` still held 2560 then, so its other cases passed.
- **Stale STEWRD-CAP-5 wording.** The STEWRD-CAP-5 heading's "size bound restated 2026-09-28" marker, and its "lands under" wording,
  are older text. Changing them needs another render, so they wait for the next render of STEWRD-CAP-5.

## Criteria from v6 epics.md (Story 163.1)

As the operator verifying a refreshed estate,
I want the Guild bound to be the one I ruled,
So that a verify reds on the Guild's growth past 3 GiB and not on the litellm the refresh brought.

**Type:** chore • **Effort:** S • **Deps:** steward 161.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-5 (amended: the bound reads 3 GiB, 3,072 MiB); no AD moves; FR-34 cites STEWRD-CAP-5's bound by reference and does not move
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/estate_verify.py`, `src/shared/packages/pyforge-steward/tests/unit/test_estate_verify.py`, `../../../initiative-pyforge-steward.md` (rendered from the memlog)
**Spec:** `planning-artifacts/specs/spec-163-1-estate-verify-holds-the-guild-to-3-gib.md`
**Given** STEWRD-CAP-5 bounds the Guild at 2.5 GiB (2,560 MiB) and the Guild measures 2,750 MiB after the 2026-12-04 refresh
**When** STEWRD-CAP-5's success reads 3 GiB (3,072 MiB) and `GUILD_SIZE_BOUND_MIB` is 3072
**Then** a verify's `guild-bound` row reads `ok` at 2,750 MiB and at 3,072 MiB, and `red` above 3,072 MiB
**And** `cfe`'s 2.5 GiB bound (STEWRD-CAP-188) is unchanged
**Status:** done
