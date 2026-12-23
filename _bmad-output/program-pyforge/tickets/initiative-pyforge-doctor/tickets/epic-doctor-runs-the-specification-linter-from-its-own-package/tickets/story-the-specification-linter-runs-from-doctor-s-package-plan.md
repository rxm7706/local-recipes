---
title: "87.1: the specification linter runs from Doctor's package"
type: feature
ticket: 1
created: '2026-12-22'
status: done
story: 87-1-the-specification-linter-runs-from-doctor-s-package
spec: spec-pyforge-doctor
difficulty: medium
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green
covers: [DOCTOR-CAP-114, DOCTOR-REQ-43]
surface: ["src/shared/packages/pyforge-doctor/**", "tests/scripts/**", "scripts/**", "_bmad-output/program-pyforge/tickets/**", "docs/dreams/pyforge-doctor.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 87.1 plan

## Intent

Keep the `spec-lint` gate judging after BMAD v7.3.0, which ships no linter and deletes the installed one.

## Tasks

1. Write a test that runs the source on a fixture tree with no linter under `_bmad/`; run it red.
2. Move the v7.2.1 `spec_lint.py` into Doctor's package with its upstream licence notice, and read it there.
3. Point the tickets whose context names the old path at the new one.
4. Run both halves of the doctor suite in `-e pyforge-doctor`, and `ticket-trace`.

## Verification

- `pixi run -e pyforge-doctor pyforge-doctor-test`
- `pixi run -e pyforge-doctor pyforge-doctor-live-test`
- `pixi run -e pyforge-guild detectors-ci`

## Result

- `pyforge/doctor/bmad_spec_lint/`: BMAD-METHOD v7.2.1's `spec_lint.py` and the `frontmatter.py` it imports, byte for byte (commit `5b9138e610`), with upstream's MIT `LICENSE`; `tests/unit/test_sources_store.py` holds each file to its digest, and the package's ruff config leaves both out, so no formatter touches them.
- `store.packaged_spec_lint_script` replaces `store.checkout_spec_lint_script`; the `spec-lint` source reads the packaged file and never the BMAD install.
- Red first: `test_a_checkout_with_no_linter_under_bmad_still_measures_each_initiative` gave `spec-lint-unavailable` before the move.
- The `context:` line of 20 story and plan files names the packaged path; steward's fold test runs the packaged linter.
- `contract.md` carries the `frontmatter` import row; `pixi.toml`'s `spec-lint-check` description and the generated `docs/how-to/pixi-tasks.md` name the packaged linter; `environment.yaml` regenerated with no change.
- `pyforge-doctor-test` exit 0 (3507 passed); `pyforge-doctor-live-test` exit 0 (1653 passed).
- Not done here: the linter reads a ticket's status from a `-plan.md` beside it. A v7.3.0 `-result.md` file is not read by it; marshal Story 141.1 owns where a build writes its status.

## Review

Reviewed on 2026-12-23 by an independent session (pull request 12): pass. Left as found: the linter still lints a Story that is `done` only in a `-result.md` file, as this Result's last line says. Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
