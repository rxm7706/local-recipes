---
title: '33.2: Warden''s --doctor is gone, and --self-check is the one spelling'
type: bugfix
ticket: 2
created: '2026-11-26'
status: done
story: 33-2-warden-s-doctor-is-gone-and-self-check-is-the-one-spelling
spec: spec-pyforge-warden
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a removal, a type fix, a skill regeneration or a planning record; nothing is switched
surface:
  - 'src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py'
  - 'src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py'
  - '_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md'
  - 'src/shared/packages/pyforge-warden/README.md'
  - 'src/shared/packages/pyforge-warden/tests/integration/test_doctor.py'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/archive-v6/epics.md
  - docs/dreams/pyforge-warden.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Story 33.1 kept `--doctor` as an old spelling of `--self-check` for one release; the operator ruled it removed now.

**Approach:** Make `--self-check` a plain switch writing `args.doctor` (the JSON key stays), drop the custom action and the notice, test that `--doctor` is refused, and drop the old spelling from the contract, the how-to, the marketplace skill and the Frame. `steward init` already runs `--self-check` (Story 33.1).

Ledger key: `33-2-warden-s-doctor-is-gone-and-self-check-is-the-one-spelling`.

### Living CAP citations

- spec-pyforge-warden WARDEN-CAP-8 (no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.
- Keep the JSON document's `doctor` key.

**Never:**
- Never change an exit code.

## Acceptance Criteria

**Given** `--doctor` is an old spelling
**When** it is removed
**Then** `warden scan --doctor` exits 2 as an unrecognized argument
**And** the self-check and its JSON document are unchanged

- **AC1 — Warden's suite passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-warden pyforge-warden-test
  ```

- **AC2 — Warden's contract matches its parser.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-warden pyforge-warden-live-test
  ```

</intent-contract>

## Review (2026-11-26)

An independent `bmad-review` pass read the diff against the stated intent only (the skill files excluded, being regenerated). It found nothing blocking; for this story it found two stale descriptions of the removed spelling, both fixed: warden's package README (`run --doctor first`, the self-check paragraph) and steward's contract cell naming what `steward init` runs; and two source comments naming `--doctor`, reworded with the line count kept so the regenerated skill's citations hold. It confirmed nothing in scripts, workflows, tasks, docs-site, the Frames or steward init's data still invokes `--doctor`.

## Criteria from v6 epics.md (Story 33.2)

As a reader of a warden command line,
I want one spelling of the self-check,
So that the doctor station's name means only the doctor station.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-warden WARDEN-CAP-8 (no text change); FR-29; no AD moves
**Flag:** none (a removal on the operator's ruling)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py`, `src/shared/packages/pyforge-warden/tests/meta/test_public_contract.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/contract.md`, `docs/how-to/scan-for-compliance-with-warden.md`, `docs/foundry/marketplace/skills/warden/scan/SKILL.md`, `docs/foundry/marketplace/skills/warden/scan/steps.md`, `docs/foundry/marketplace/site/skills/warden/scan.html`, `docs/foundry/frames/stations/warden.frame.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/prd-pyforge-warden-2026-07-14/prd-pyforge-warden-2026-07-14.md`, `src/shared/packages/pyforge-warden/README.md`, `src/shared/packages/pyforge-warden/tests/integration/test_doctor.py`
**Spec:** `planning-artifacts/specs/spec-33-2-warden-s-doctor-is-gone-and-self-check-is-the-one-spelling.md`
**Given** Story 33.1 kept `--doctor` as an old spelling for one release
**When** the operator rules it removed now
**Then** `warden scan --doctor` is an unrecognized argument (exit 2) and `--self-check` runs the self-check
**And** the contract, the docs and the Frame name `--self-check` alone
**Status:** done
