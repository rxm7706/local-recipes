---
type: epic
title: "The docs site deploys to a second host from the same artifact (spec-pyforge-herald CAP-56)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-56, HERALD-REQ-42]
sources: []
companions: []
after: []
status: done
risk: low
---

# The docs site deploys to a second host from the same artifact (spec-pyforge-herald HERALD-CAP-56)

## Description

Minted 2026-09-28 (night) from the same Dream entry. The operator rejected a second Pages artifact.
The need is a second host, an internal GitHub Enterprise Pages site, for the one artifact AD-21
defines. Decision D6 is on the Spec memlog, and AD-21 is amended to "one artifact, N hosts". Both
stories follow Story 27.2, which assembles the artifact (station-local `Deps:`).

**HARD boundaries:**
- One artifact and one deploy caller per repository: `dashboard.yml` stays the only
  `actions/deploy-pages` caller, and no second workflow, assembler or artifact definition appears.
- Nothing in the artifact calls another origin at runtime: no fetch, XHR, script, stylesheet,
  font or image from another origin. No page calls the platform, and no host gets a CORS rule.
- The public site's URLs do not change.
- A vendored upstream file stays byte-identical to its recorded commit (AD-21 rule 5).
- `docs/map.yaml` is doctor's registry. Story 31.2 adds one row for its page and reconciles it on
  `spec-pyforge-doctor`.
- No `pixi.toml` change is expected; if one is needed, `environment.yaml` regenerates in the same
  PR.
- Story 31.1 carries the `pyforge.herald.pages_second_host` flag block, Story 31.2 is
  `flag-exempt: docs-only`, and every PR carries the `maintenance` label.

## Outcome

Minted 2026-09-28 (night) from the same Dream entry.

## Requirements

- HERALD-CAP-56: the docs site deploys to a second host from the same artifact
- HERALD-REQ-42 (FR-10.5): The Pages build shall deploy the same artifact to a second host, taking the site URL and base path from `actions/configure-pages` ← HERALD-CAP-56

## Done when

- Every story of this epic is done and requirements HERALD-CAP-56 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 31` (ledger key `epic-31`: done).
