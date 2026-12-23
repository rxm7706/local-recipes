---
title: "47.2: the knowledge pack reads BMAD v7.3.0"
type: docs
ticket: 2
created: '2026-12-22'
status: in-review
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
