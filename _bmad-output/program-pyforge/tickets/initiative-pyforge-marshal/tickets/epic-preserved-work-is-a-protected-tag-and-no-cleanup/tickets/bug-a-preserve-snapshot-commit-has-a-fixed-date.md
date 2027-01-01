---
id: 25
type: bug
title: "a preserve snapshot commit has a fixed date"
parent: epic-preserved-work-is-a-protected-tag-and-no-cleanup
covers: [MARSHL-CAP-287]
after: []
refined: true
hitl: false
risk: low
severity: P2
context: ["docs/dreams/pyforge-marshal.md", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-preserved-work-is-a-protected-tag-and-no-cleanup/epic-preserved-work-is-a-protected-tag-and-no-cleanup.md"]
surface: ["src/shared/packages/pyforge-marshal/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/specs/**", "_bmad-output/projects/pyforge-marshal/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/preserve-manifests/**", ".gitignore", "pixi.toml", "pixi.lock", "environment.yaml", "scripts/.spec-surface-baseline.json", "src/shared/packages/pyforge-core/src/pyforge/core/preserve_refs.py", "src/shared/packages/pyforge-core/src/pyforge/core/process.py", "src/shared/packages/pyforge-core/src/pyforge/core/landing_evidence.py", "src/shared/packages/pyforge-core/tests/**", "scripts/**", "tests/scripts/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad/custom/bmad-agent-dev.toml", "docs/how-to/**", "docs/MAP.md", "docs/governance/preserve-purge-list.json", "docs/governance/preserve-retirements.yaml", ".github/workflows/copilot-setup-steps.yml", ".agents/memory/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/.memlog.md"]
---

# a preserve snapshot commit has a fixed date

## Description

The preserve snapshot commit has no fixed date. A marshal test that reads that commit fails at random.

## Reproduction

1. Make a dirty git tree and call snapshot_worktree_commit twice, 1.1 seconds apart.
2. The first identity is not the second. On 2026-12-31 the ids were `3bc695fe49e2d3122633de19f70d274ad30d3b38` then `d8068bc964518989350253b9833274da7f8aeef5`.

## Cause Hypothesis

The snapshot commit is written with no author date and no committer date.

## Acceptance Criteria

- **BUG-01 — date:** The preserve snapshot commit shall carry one fixed author date and one fixed committer date.
- **BUG-02 — stable:** WHEN two snapshot commits are taken 1.1 seconds apart on one dirty tree, they shall share one identity.
- **BUG-03 — no-change proof:** IF two runs already read the same identity, THEN the implementer shall record that proof in the result file without editing this ticket.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-preserved-work-is-a-protected-tag-and-no-cleanup/epic-preserved-work-is-a-protected-tag-and-no-cleanup.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-31

## Notes

- Decision: 2026-12-31 — this bug is Wave 4 step 1d. It lands in the same PR as the other step 1 fixes.
- The snapshot commit is written in pyforge-core preserve refs.
