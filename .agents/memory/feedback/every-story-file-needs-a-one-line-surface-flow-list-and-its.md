---
name: "every-story-file-needs-a-one-line-surface-flow-list-and-its"
description: "Before approving a Story, give it a surface list and its epic the same strings, or it cannot be dispatched"
metadata:
  type: feedback
---

Every Story file needs a one-line surface: flow list, and its epic needs an [epic_surfaces] entry in the station's marshal-policy.toml with the same strings, before its wording is approved. Marshal refuses a Story file with no surface (MRS-DISP-070), then keeps only the strings both lists hold; an epic with no entry gets the station's default, which does not hold src/domains/. A clean tickets.py next does not show a Story can be dispatched, since it does not read surface. A Story that adds a workflow or a job also names docs/governance/ci-surfaces.yaml, docs/reference/github-workflows.md, scripts/pixi_version_registry.py and steward's .memlog.md. A string for a folder that does not exist yet goes into the policy entry on the branch that creates the folder: marshal's test of policy globs reds a glob with no tracked file behind it. Found on 2026-12-26: 53 planned knowledge-pack Stories declared no surface.

Enforcement: prose — whoever refines a Story; marshal dispatch refuses it with MRS-DISP-070
