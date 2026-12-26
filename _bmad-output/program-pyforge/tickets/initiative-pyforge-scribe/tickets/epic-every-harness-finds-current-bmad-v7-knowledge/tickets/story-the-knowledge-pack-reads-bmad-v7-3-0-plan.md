---
title: "47.2: the knowledge pack reads BMAD v7.3.0"
type: docs
ticket: 2
created: '2026-12-22'
status: done
story: 47-2-the-knowledge-pack-reads-bmad-v7-3-0
spec: spec-pyforge-scribe
difficulty: easy
flag-exempt: docs-only
covers: [SCRIBE-CAP-44, SCRIBE-REQ-27]
surface: ["docs/reference/**", "docs/how-to/**", ".claude/docs/bmad-v7-knowledge-base.md", ".agents/memory/**", ".agents/rules/**", ".cursor/rules/**", "AGENTS.md", "CLAUDE.md", "docs/dreams/pyforge-scribe.md", "docs/map.yaml", "docs/MAP.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
baseline_revision: "fac006dd43a1726e68559324b4243252022e1158"
---

# 47.2 plan

## Intent

Keep SCRIBE-CAP-44's card current once steward Story 170.2 installs v7.3.0.

## Tasks

1. Update the operating card, the field-guide index and the boot how-to for v7.3.0.
2. Add a dated addendum to the snapshot; rewrite no earlier section.
3. Update the instruction files and the team-memory records that name the build skill.
4. Re-verify the pages whose sources moved.

## Verification

- `pixi run -e pyforge-guild docs-currency-check`
- `pixi run -e pyforge-guild docs-map-hygiene-check`
- `pixi run -e pyforge-guild detectors-ci`

## Result

The build session left no Result. These rows were read on 2026-12-23, after an independent review's findings on the card and the snapshot were fixed.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| SCRIBE-CAP-44 — the card | `docs/reference/bmad-v7-agent-card.md:43` names `bmad-agent-dev` and the parked `loop`; `:44` the plan or the result file; `:48` Doctor's linter; `:41` `bmad-distill` | read; `python -m pyforge.doctor.bmad_spec_lint.spec_lint --help` | pass; the command exists |
| SCRIBE-REQ-27 — the snapshot | `.claude/docs/bmad-v7-knowledge-base.md:8` sends an agent to section 17 first; `:1399` the four rows it replaces | read | pass |
| instruction files | `AGENTS.md:9` names `bmad-agent-dev`; `docs/reference/agents-md-on-trigger.md:191` names section 17 | `governance-currency`; `docs-currency`; scribe `tests/meta/test_instruction_surface_parity.py` | ok; exit 0; 266 passed |

## Review

Reviewed on 2026-12-23 by an independent session: one major finding (the card and the snapshot sent a reader to `spec_lint.py`, which v7.3.0 does not ship) and one minor (the card named only the plan file); both are fixed above. This build did not mark `done`. Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
