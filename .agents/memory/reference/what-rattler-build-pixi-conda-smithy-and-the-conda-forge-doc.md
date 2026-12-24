---
name: "what-rattler-build-pixi-conda-smithy-and-the-conda-forge-doc"
description: "conda-forge upstream facts: after the CFE skill open docs/reference/cfe-upstream-agent-card.md; a snapshot backs it"
metadata:
  type: reference
---

What rattler-build, pixi, conda-smithy and the conda-forge docs say was read against the conda-forge-expert skill on 2026-12-23 and each finding checked by a run or a read. For recipe work read .agents/skills/conda-forge-expert/SKILL.md first. Open docs/reference/cfe-upstream-agent-card.md when a claim about one of those tools or about conda-forge policy is about to go into a recipe, a page or a script, or when one of their pins moves; it names where each version is read and how to check a claim. The snapshot .claude/docs/cfe-upstream-knowledge-base.md is the dated record behind it: sections 2 to 5 hold the facts, section 6 the 145 findings with their status. .agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py turns red when an estate pin moves past the snapshot's verified-against record; correct the snapshot and the card before moving the record.
