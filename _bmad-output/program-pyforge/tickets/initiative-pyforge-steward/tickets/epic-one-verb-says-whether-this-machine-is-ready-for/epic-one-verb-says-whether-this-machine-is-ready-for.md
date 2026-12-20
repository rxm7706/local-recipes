---
type: epic
title: "One verb says whether this machine is ready for desktop, container or pod work (spec-pyforge-steward CAP-183)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5, STEWRD-CAP-167, STEWRD-CAP-175, STEWRD-CAP-176, STEWRD-CAP-183, STEWRD-REQ-56]
sources: []
companions: []
after: []
status: done
risk: low
---

# One verb says whether this machine is ready for desktop, container or pod work (spec-pyforge-steward STEWRD-CAP-183)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date (the open rows close, and one verb says whether a machine is ready) on the operator rulings of 2026-11-25: "this machine is missing several software / configutation items - becuase it was a new machine - shouldnt there be a way to check that all required software (docker, ocp etc) and all required configuration (gh, env variables) and all enviornments resolved and work on this new machine", "doccumentations procedures, autmation enviornment setup and checks should be part of onboarding a new developer, a new machine to build. test, verify and run pyforge locally - on a desktop, as a container, as a pod etc", answered "Plan and build now". A new macOS laptop met its missing pieces one failing lane at a time; `steward init` checked four tools from a hard-coded list and failed every machine without podman, and `validate-fast` with it. Three stories, built in order by one implementer: the tracked list of checks and the desktop profile (135.1), the container, pod, ocp and nkp profiles (135.2), and the tutorial that takes a bare machine to a ready verdict (135.3).
**HARD boundaries:**
- `steward init` stays read-only: it installs nothing, signs in to nothing, starts nothing and writes nothing; a probe inside an environment runs with `pixi run --as-is`, and a deep row runs only with `--deep`.
- No new duty: `init` is extended, and steward's duty count stays 31.
- A check another verb already makes is composed from that verb, never written twice; another station's verdict is read by its grammar and its exit code, never by import.
- A remedy that installs software or signs in is the operator's; a row never prints a secret, a token or the value of a variable.
- `docs/governance/machine-readiness.yaml` is a new tracked file beside the realization register, `A-only` until the root of record moves, when the second root rebuilds it under `docs/foundry/`.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date (the open rows close, and one verb says whether a machine is ready) on the operator rulings of 2026-11-25: "this machine is missing several software / configutation items - becuase it was a new machine - shouldnt there be a way to check that all required software (docker, ocp etc) and all required configuration (gh, env variables) and all enviornments resolved and work on this new machine", "doccumentations procedures, autmation enviornment setup and checks should be part of onboarding a new developer, a new machine to build.

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness
- STEWRD-CAP-167: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
- STEWRD-CAP-176: an NKP cluster is brought up, torn down and reported from one tracked config through `steward deploy nic`
- STEWRD-CAP-183: one read-only verb says whether this machine can do desktop, container or pod work, from a tracked list of checks
- DOCTOR-CAP-84: documentation currency: every mapped page is generated, authored-and-verified, or a pointer, and the change that invalidates a page reds the PR that made it
- STEWRD-REQ-56 (FR-57): `steward init` shall say, read-only, whether this machine can do desktop, container or pod work, from a tracked list of checks. ← STEWRD-CAP-183

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5, STEWRD-CAP-167, STEWRD-CAP-175, STEWRD-CAP-176, STEWRD-CAP-183 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 135` (ledger key `epic-135`: done).
