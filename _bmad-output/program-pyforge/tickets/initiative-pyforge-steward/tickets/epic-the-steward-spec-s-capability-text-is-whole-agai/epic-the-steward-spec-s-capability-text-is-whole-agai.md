---
type: epic
title: "The steward Spec's capability text is whole again, and the foundry inherits the amended rule (spec-one-chain-per-station CAP-5 amended, CAP-7)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-1, CAPBLT-CAP-2, REGEN-CAP-5, STEWRD-CAP-100, STEWRD-CAP-101, STEWRD-CAP-102, STEWRD-CAP-121, STEWRD-CAP-122, STEWRD-CAP-125, STEWRD-CAP-126, STEWRD-CAP-134, STEWRD-CAP-144, STEWRD-CAP-145, STEWRD-CAP-165, STEWRD-CAP-166, STEWRD-CAP-25, STEWRD-CAP-36, STEWRD-CAP-47, STEWRD-CAP-49, STEWRD-CAP-50, STEWRD-CAP-51, STEWRD-CAP-52, STEWRD-CAP-67, STEWRD-CAP-68, STEWRD-CAP-81, STEWRD-CAP-82, STEWRD-CAP-83, STEWRD-CAP-84, STEWRD-CAP-85, STEWRD-CAP-94, STEWRD-CAP-95, STEWRD-CAP-97, STEWRD-CAP-98, STEWRD-CAP-99]
sources: []
companions: []
after: []
status: done
risk: low
---

# The steward Spec's capability text is whole again, and the foundry inherits the amended rule (spec-one-chain-per-station CHNSTN-CAP-5 amended, STEWRD-CAP-7)

## Description

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit. Story 110.1 arrowed steward's first 31 FRs; this epic makes the capabilities they point at readable (23 placeholder titles — steward's own four duties among them — 29 'See absorbed' bullets, 147 cut bullets and 15 joined `verified:` lines restored from the pre-fold text), names the amended rule as pyforge-foundry's starting discipline on `spec-foundry-regenerate-not-fold`'s memlog (STEWRD-CAP-7), and classifies the three CAPs the one-PR effort mints in the capability ledger (`rebuild`). Epic 111 because draft PR #2274 claims Epic 109 and Story 110.1 took 110. A chore epic under `spec-one-chain-per-station` CHNSTN-CAP-5 as amended; no CAP, no flag, no PRD requirement changes.
**HARD boundaries:**
- `SPEC.md` is never hand-edited: memlog decision, then the script render, both self-validate passes logged; 168 capability lines before and after.
- No CAP id, order, provenance or status moves; no Epic 44 key moves; `spec-pyforge-unifying-strategy` is untouched.

## Outcome

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit.

## Requirements

- STEWRD-CAP-1: `steward keys`: one CLI for the credential lifecycle, host-gated
- CAPBLT-CAP-2: `detectors-ci` shall refuse unclassified or undated rows using a CAP heading extract, not wholesale SPEC bodies.
- REGEN-CAP-5: The operator shall be able to keep one starting contract across two git roots and compare behavior without copying BMAD trees or code.
- STEWRD-CAP-100: DB-GPT shall integrate through the pattern pap:AD-17's per-engine config switch selects: Pattern A, ASGI-mounted in-process, by default, or Pattern B, a Celery-dispatched sidecar.
- STEWRD-CAP-101: Celery over Redis shall carry LLM and AWEL work, workers calling the engines in-process or over the internal network, never through the public edge.
- STEWRD-CAP-102: The platform's environment shall be one conda-space solve from mirrored conda-forge, rendered into the container build, with Python 3.14 compatibility a tracked gate.
- STEWRD-CAP-121: The catalog shall let a future `skillsctl` feed plug in without reminting it.
- STEWRD-CAP-122: Hub Layer 3 shall keep buying and selling of Frames, Cogs, Ops and Guards across Hubs, and billing, on LC-3 of the archived `later-caps.md`.
- STEWRD-CAP-125: mybmad shall use the estate PostgreSQL and the estate Keycloak/OIDC, not its own.
- STEWRD-CAP-126: The host shall show mybmad after the same OIDC session.
- STEWRD-CAP-134: The Lexicon shall name and scope `Track` and `Gate`/`Guard`.
- STEWRD-CAP-144: Live collectors shall feed stamps from the Jira and Internal GH boards we own, never the vendor private project, starting only on an operator date.
- STEWRD-CAP-145: The BMAD projection onto Internal GH shall keep the ledger as source, its GH cards saying projected.
- STEWRD-CAP-165: Steward shall declare the protected refs once in `guild-roster.json`, prove the live rulesets match them, and let no session delete what would orphan commits.
- STEWRD-CAP-166: `docs/governance/ci-surfaces.yaml` shall declare every GitHub Actions surface and its local twin with its switch, switch class and owner.
- STEWRD-CAP-25: Doctor's suite-drift surfaces shall show channel-versus-recipe and recipe-versus-upstream drift, the GitHub-releases fallback unblinding the 7 npm-invisible packages.
- STEWRD-CAP-36: The designed twin-run contract shall measure the `edge-case-hunter` reviewer against a planted `file:line` defect under a per-trial budget ceiling.
- STEWRD-CAP-47: The scorecard board shall be neither a Canopy capability nor part of this first epic.
- STEWRD-CAP-49: Every outbound HTTP call shall go through `_http.py`, which resolves trust and auth from environment variables at call time, with no enterprise endpoint tracked.
- STEWRD-CAP-50: All atlas read-side CLIs shall answer from local state, with no network dependency.
- STEWRD-CAP-51: Bulk data acquisition shall use artifacts a mirror can serve verbatim, such as `current_repodata.json` over the sharded protocol.
- STEWRD-CAP-52: The Charter's Lexicon and the station roster shall map once to the paper's six shared abstractions, plus Organizational Memory.
- STEWRD-CAP-67: The live host shall answer a POST to `/stations/atlas/mcp` with dual-era MCP while the web image still imports Langflow.
- STEWRD-CAP-68: A pixi environment shall materialize mcp 2.x and the official SDK server without FastMCP 3 or Langflow.
- STEWRD-CAP-81: The platform shall consume PostgreSQL and Redis as backing services, never mandatorily self-hosted, keeping the self-hosted default fully supported.
- STEWRD-CAP-82: The platform chart shall offer a BYO-external-PostgreSQL overlay, additive to the self-hosted default, where `.Values.postgres.external.enabled` deploys no self-hosted Postgres.
- STEWRD-CAP-83: The platform chart shall offer a BYO-external-Redis overlay, additive to the self-hosted default, pointing the Redis URLs external when `.Values.redis.external.enabled` is true.
- STEWRD-CAP-84: `postgres-backup-cronjob.yaml` shall not run a shadow backup of an instance pyforge does not own, the handoff to the enterprise database team being documented.
- STEWRD-CAP-85: The operator shall be able to load `config.settings.local` and run mint and `manage.py` from the `platform-dev` pixi env without Docker, CRC or a second env.
- STEWRD-CAP-94: The platform shall consume object storage through an S3 client only, endpoint and credentials as configuration, never deploying a server in its image or chart.
- STEWRD-CAP-95: `pgsty/silo` shall become pixi-installable through a `conda-forge-expert`-authored recipe.
- STEWRD-CAP-97: A minimal `src/platform/` module shall resolve an S3 endpoint and credentials from configuration only and prove a put/get round trip against the local backend.
- STEWRD-CAP-98: A cookiecutter-django service with FastAPI integration shall be the platform's one control plane, with `env()`-split settings and health endpoints wired to K8s probes.
- STEWRD-CAP-99: Langflow shall join as a pluggable Django application by Pattern A: ASGI mount forwarding `/api/v1/`, `/health` and `/langflow/`, with `langflow_schema` isolation and no local-disk state.

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-1 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 111` (ledger key `epic-111`: done).
