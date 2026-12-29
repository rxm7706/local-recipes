---
id: 1
type: story
title: "Every station help imports no heavy library"
parent: epic-every-station-installs-as-its-front-alone
covers: [UNIFY-CAP-22, UNIFY-REQ-1]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: detector-or-gate   # the Story adds a check that judges --help imports
surface: ["src/shared/packages/pyforge-marshal/**", "src/shared/packages/pyforge-herald/**", "src/shared/packages/pyforge-scribe/**", "src/shared/packages/pyforge-steward/**", "src/shared/packages/pyforge-warden/**", "src/shared/packages/pyforge-doctor/**", "src/shared/packages/pyforge-mason/**", "src/shared/packages/pyforge-atlas/**", "tests/packaging/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md"]
---

# Every station help imports no heavy library

## Description

One shared test runs each station CLI with --help and fails when a blocked module loads. No packaging change. Blocked modules: marshal copier, jinja2, pydantic, psutil; herald PIL, pptx, httpx2; scribe pydantic; steward jsonschema, yaml; warden cyclonedx; doctor jsonschema; mason packaging; atlas none. Scribe --help may load typer and rich, which print that help.

## Requirements

Verify: The shared --help test exits 0 on all eight stations when none of the named blocked modules is loaded, and a planted import of a named module makes it fail. Scribe --help may load typer and rich.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-station-installs-as-its-front-alone/epic-every-station-installs-as-its-front-alone.md
