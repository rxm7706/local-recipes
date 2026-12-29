---
id: 2
type: story
title: "Herald installs as its front alone"
parent: epic-every-station-installs-as-its-front-alone
covers: [UNIFY-CAP-22, UNIFY-REQ-2]
after: [1]
refined: true
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # herald keeps its verbs; heavy parts move behind extras
surface: ["src/shared/packages/pyforge-herald/**", "pixi.toml", "pixi.lock", "environment.yaml", "tests/packaging/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md"]
---

# Herald installs as its front alone

## Description

A plain herald install does not require playwright, pillow, python-pptx, boto3, fastapi or asgiref. Rendering, slides, publishing and webhook hosting are the extras rendering, slides, publishing and webhook-host, the same in pyproject.toml and the member pixi.toml. The install-split gate accepts each of those extras.

## Requirements

Verify: A plain pyforge-herald install does not require playwright, pillow, python-pptx, boto3, fastapi or asgiref, answers --help with none of PIL, pptx or httpx2 loaded, and each of rendering, slides, publishing and webhook-host installs its part.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-station-installs-as-its-front-alone/epic-every-station-installs-as-its-front-alone.md
