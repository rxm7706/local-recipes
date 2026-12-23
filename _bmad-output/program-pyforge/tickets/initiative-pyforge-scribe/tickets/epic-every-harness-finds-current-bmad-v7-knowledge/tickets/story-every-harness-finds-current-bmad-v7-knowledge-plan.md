---
title: "47.1: every harness finds current BMAD v7 knowledge"
type: docs
ticket: 1
created: '2026-12-22'
status: in-review
story: 47-1-every-harness-finds-current-bmad-v7-knowledge
spec: spec-pyforge-scribe
difficulty: easy
flag-exempt: docs-only
covers: [SCRIBE-CAP-44, SCRIBE-REQ-27]
surface: ["docs/reference/bmad-v7-agent-card.md", "docs/reference/bmad-v7-field-guides.md", "docs/how-to/configure-your-coding-agent.md", "docs/reference/agent-instruction-notes.md", "docs/reference/agents-md-on-trigger.md", ".claude/docs/bmad-v7-knowledge-base.md", ".agents/memory/**", "docs/dreams/pyforge-scribe.md", "docs/map.yaml", "docs/MAP.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml"]
---

# 47.1 plan

## Intent

Close the BMAD v7 knowledge-reach gap named in the 2026-12-22 Dream seed.

## Tasks

1. Add snapshot addendum section 16; do not rewrite the 2026-12-05 body.
2. Write `docs/reference/bmad-v7-agent-card.md` and `docs/reference/bmad-v7-field-guides.md`.
3. Extend the coding-agent how-to with BMAD boot and retrieval routing.
4. Point the on-trigger pitfall and notes page at the card.
5. Register new pages in `docs/map.yaml`, render MAP.md, copy docs-site pages.
6. Prove harness skill folders, recall, and codegraph; record Copilot/Devin probe status.

## Verification

- `pixi run -e pyforge-guild docs-map-hygiene-check`
- `pixi run -e pyforge-guild skill-lock-check`
- `pixi run -e pyforge-guild docs-currency-check`

## Result

Task 6, 2026-12-22:

- `.agents/skills/bmad/SKILL.md`, `.claude/skills/bmad/SKILL.md` and `.devin/skills/bmad/SKILL.md` exist.
- `pixi run -e pyforge-guild python scripts/harness_live_probe.py` exit 0. No session started.
- GitHub Copilot: binary absent (`copilot`). Live probe not run. Operator ask required for `--run`.
- Devin: binary absent (`devin`). Live probe not run. Operator ask required for `--run`.
- Claude Code and Cursor binaries installed. Live probes not run.
- `docs/reference/bmad-v7-agent-card.md` exists.
- Worktree `scribe recall "BMAD v7 is installed" --mode memory` exit 0, stdout `no grounded answer found`.
- Primary checkout `scribe recall "BMAD v7 is installed" --mode memory` exit 0, cited `.agents/memory/reference/bmad-skill-customization-mechanics-verified-live-2026-09-10.md`.
- Worktree `pixi run -e pyforge-guild codegraph status` exit 0: index present, 20468 files, 127102 nodes.
