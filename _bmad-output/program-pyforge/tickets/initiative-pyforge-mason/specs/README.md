# pyforge-mason — story specs (tracked, durable)

Per-story specs live here, **tracked in git**, not in gitignored
`implementation-artifacts/`. In a spec-driven build the spec *is* the
contract — see `CLAUDE.md` § *Spec-driven, framework-neutral layout*, "Story
specs are durable (tracked), NOT Tier-3." After a story merges, its spec is
promoted from the run's `implementation-artifacts/` into this directory and
committed here as the source of record.

**Status (2026-08-10, Phase 1 audit):** all 10 done stories (Epic 1
complete; Epics 2-5 backlog, 28 stories) have a spec here — the 2026-08-08
claim of "no promotion gap" was false: specs 1-5..1-10 lived only in
gitignored Tier-3 and were promoted by the audit (the warden-loss failure
mode, caught before a teardown could eat them).

This directory held a Dream-level Spec for a Mason-owned satellite
Dream (`spec-conda-forge-expert-rebuild/SPEC.md`, distinct from the
per-story `spec-<epic>-<story>-...md` files above; absorbed, it moved to
`archive/_bmad-output/projects/pyforge-mason/planning-artifacts/specs/` on 2026-10-27 with the other
absorbed pointer Specs, Story 36.1, spec-one-chain-per-station:CHNSTN-CAP-11, and its live
`campaign-state.yaml` was carried into `spec-pyforge-mason/`) — `status: in-progress`
as of 2026-08-27 (was `draft` at the 2026-08-08 triage, `ready` from
2026-08-10): decomposed into Epic 6 (done) and Epic 12 (backlog); see its
own § Decomposition record. Historical pointer:
`archive/_bmad-output/DREAM-TRIAGE-2026-08-08.md`.
