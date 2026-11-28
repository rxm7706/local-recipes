---
title: '117.46: The golden-path promotion builds its three images at once'
type: 'chore'
created: '2026-11-28'
status: 'in-progress'
story: 117-46-the-golden-path-promotion-builds-its-three-images-at-once
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.github/workflows/platform-ci.yml'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `golden-path-promotion`'s build step runs three `docker build`s one after another: the platform image, the DB-GPT sidecar and the MCP-host sidecar. The step took 283 s on the push of `9e877bf7f5` and 359 s on the push of `b6572a4655`, and it is the promotion's longest step by far.

**Approach:** start the three builds at once, each writing its own log, then wait for each. Print every log in its own group, and exit non-zero if any build failed. The images are built from the same Containerfiles, under the same names, exactly as before, so their IDs and the record are unchanged; BuildKit runs concurrent builds side by side.

Ledger key: `117-46-the-golden-path-promotion-builds-its-three-images-at-once`.

### Living CAP citations

- spec-pyforge-steward CAP-175 / FR-49 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- A failed build reds the step, and its log is printed.

**Never:**
- Never change what is built, how it is tagged, or how its layers are stored.

## Acceptance Criteria

**Given** the promotion's build step
**When** it runs
**Then** the three images are built at once under their names, and the step ends when the longest build ends
**And** the record step after it finds all three

- **AC1 — A dispatched run.** The build step takes less than its 283 to 359 s, and the record and the gate pass.

</intent-contract>
