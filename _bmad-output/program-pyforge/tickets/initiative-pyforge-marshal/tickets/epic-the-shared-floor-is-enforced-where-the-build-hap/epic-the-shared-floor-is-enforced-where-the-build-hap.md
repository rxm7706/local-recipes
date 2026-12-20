---
type: epic
title: "The shared floor is enforced where the build happens (spec-pyforge-core CAP-8..9)"
parent: initiative-pyforge-marshal
covers: [CORE-CAP-6, CORE-CAP-9, CORE-CAP-8, MARSHL-REQ-209]
sources: []
companions: []
after: []
status: done
risk: low
---

# The shared floor is enforced where the build happens (spec-pyforge-core CORE-CAP-8..9)

## Description

Minted 2026-09-19 from the marshal Dream's "2026-09-18 (later)" item (8) — routed to `spec-pyforge-core` (hosted here, as
Epic 14 was; its own Dream is archived into the marshal Dream). `pixi run --frozen -e pyforge-core pyforge-core-test` is
red on `main` today: 6 failed / 1855 passed, all MARSHL-CAP-5/MARSHL-CAP-7 conformance violations that accumulated between 09-07 and
09-15 and surfaced only because 50.4's hand-merge was verified on that suite. The Dream's causal claim is corrected in
the Spec: #1086's retirement of `pyforge-core.yml` was coverage-neutral — that lane and `pyforge-pip-install.yml` run the
same enumerated subset, and `tests/meta/*_sole_ownership.py` were never wired into any workflow. **HARD boundaries:** the
lane runs the pixi task, never a hand-enumerated file list; 52.1 lands before 52.2 (a gate born red is a gate nobody
trusts); 52.1 is hand-driven, not dispatched — half its files are warden/testing-kit, outside marshal's dispatch surface.

## Outcome

Minted 2026-09-19 from the marshal Dream's "2026-09-18 (later)" item (8) — routed to `spec-pyforge-core` (hosted here, as Epic 14 was; its own Dream is archived into the marshal Dream).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 52` (ledger key `epic-52`: done).
