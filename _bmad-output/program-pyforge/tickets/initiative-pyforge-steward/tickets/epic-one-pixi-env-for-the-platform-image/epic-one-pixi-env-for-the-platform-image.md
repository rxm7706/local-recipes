---
type: epic
title: "One pixi env for the platform image (spec-platform-image-one-pixi-env)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-91, STEWRD-CAP-92, STEWRD-CAP-93]
sources: []
companions: []
after: []
status: done
risk: low
---

# One pixi env for the platform image (spec-platform-image-one-pixi-env)

## Description

**Retroactive.** All three CAPs shipped `59083b8391` (2026-08-25, "Fold the
platform image onto one python-agent-platform env") and were re-verified live
2026-09-11 (SPEC.md's own dated verification notes), but no story was ever
written, so `chain-completeness` flagged the Spec as undecomposed despite the
code being real, tested, and running. This epic documents what already
exists; no new implementation. Surface: `src/platform/Containerfile`,
`pixi.toml`/`pixi.lock`, `scripts/platform_image_pip_layer.py`,
`tests/packaging/test_platform_image_one_pixi_env.py` (repo-root `tests/`,
not `src/platform/tests/`).

## Outcome

Retroactive.

## Requirements

- STEWRD-CAP-91: one frozen env
- STEWRD-CAP-92: Containerfile drops the pip installer
- STEWRD-CAP-93: pixitainer-docker re-eval

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-91, STEWRD-CAP-92, STEWRD-CAP-93 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 57` (ledger key `epic-57`: done).
