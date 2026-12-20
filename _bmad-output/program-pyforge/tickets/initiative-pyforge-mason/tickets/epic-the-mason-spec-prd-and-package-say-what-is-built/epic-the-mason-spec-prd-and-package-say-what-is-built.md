---
type: epic
title: "The mason Spec, PRD and package say what is built (spec-pyforge-mason CAP-2, spec-pyforge-mason:CAP-8..CAP-35, CAP-37)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-2, MASON-CAP-5, MASON-CAP-6, MASON-CAP-8, MASON-CAP-27, MASON-CAP-37, MASON-REQ-59, MASON-REQ-63, MASON-REQ-64, MASON-CAP-9, MASON-CAP-10, MASON-CAP-11, MASON-CAP-12, MASON-CAP-13]
sources: []
companions: []
after: []
status: done
risk: low
---

# The mason Spec, PRD and package say what is built (spec-pyforge-mason MASON-CAP-2, spec-pyforge-mason:MASON-CAP-8..MASON-CAP-35, MASON-CAP-37)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit) and the operator's
rulings of 2026-11-10 ("Accept all", "Retire both", "Accept all, run mint"; `docs/dreams/pyforge-unifying-strategy.md`,
Realization log). The audit read MASON-CAP-1..MASON-CAP-7 as matching their code and the rest of the chain as saying less than the
truth: fourteen capability ids defined twice, the never-built Presenton set and the closed rebuild campaign marked
shipped, three modules in no capability, a 3.12 floor against decision D6's 3.14, and a `recipe update` help text that
promises a plan the default path never shows. MASON-CAP-37 is minted for the three sockets (the build-engine hook, the air-gap
distribution contract and the boot re-index). One station chain of the single cutover-readiness PR (branch
`cutover-readiness-2026-11-10`). **HARD boundaries:**
- `SPEC.md` is never hand-edited: memlog entries first, then the anchor-asserting script render, both self-validate
  passes logged.
- No behaviour changes and no flag is added (operator ruling 2026-11-10); `recipe.py::update()` keeps writing by default
  (operator ruling 2026-09-14).
- No CFE file, `recipes/**` file or `pixi.lock` is touched; the lock regeneration for the new floor is a steward request.
- A dated record (a `verified:` line, a currency-reconciliation section) keeps its words and is corrected by appending.
- Story 37.4 runs last in the station and is never dispatched beside another mason story.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit) and the operator's rulings of 2026-11-10 ("Accept all", "Retire both", "Accept all, run mint"; `docs/dreams/pyforge-unifying-strategy.md`, Realization log).

## Requirements

- MASON-CAP-2: `mason recipe`: the lifecycle, as a product face
- MASON-CAP-5: the CLI shell and output contract
- MASON-CAP-6: distribution
- MASON-CAP-8: Air-gapped browser rendering
- MASON-CAP-9: The image shall render AI-generated slide content into an editable `.pptx` with a real `docProps/thumbnail.jpeg`, using clean-room components (retired, never built).
- MASON-CAP-10: The deployed app shall select among three OpenAI-compatible LLM tiers purely via one env-var contract (retired, never built).
- MASON-CAP-11: The five confirmed recipes shall assemble into one pixi-locked, reproducibly-buildable OCI image with SBOM generation and signed attestation (retired, never built).
- MASON-CAP-12: The image shall deploy via a standard Helm chart on OpenShift with Restricted-SCC-compatible defaults and a versioned `/metrics` schema artifact (retired, never built).
- MASON-CAP-13: Recipe-maintainers shall get a weekly, non-build-blocking drift-detection harness comparing current upstream Presenton against the Fixture Set 1 baseline (retired, never built).
- MASON-CAP-27: the standardized discipline
- MASON-CAP-37: Mason ships three sockets: the build-engine hook, the air-gap distribution contract and the boot re-index
- MASON-REQ-59 (FR-59): Mason's build-engine hook, air-gap distribution registry and boot re-index shall each hold their contract. ← MASON-CAP-37
- MASON-REQ-63 (FR-63): Every git-tracked Containerfile shall follow the estate's one pixi base-layer convention, with pinned `FROM` tags and no credential-shaped `ENV` key. ← MASON-CAP-27
- MASON-REQ-64 (FR-64): The four recipe build workflows shall diff the changed-recipe set from the full remote-tracking ref `refs/remotes/origin/<base>`. ← MASON-CAP-28

## Done when

- Every story of this epic is done and requirements MASON-CAP-2, MASON-CAP-5, MASON-CAP-6, MASON-CAP-8, MASON-CAP-27, MASON-CAP-37 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 37` (ledger key `epic-37`: done).
- Decision: 2026-12-18 (mason Story 52.2, `tickets.py status` `undeclared_after` and `order_conflict`): Stories 37.1, 37.3 and 37.4 wait on Stories 38.1, 38.2, 38.3 and 39.1, so this Epic waits on Epics 38 and 39 in the initiative's `tickets.toml`, and its table moves after Epic 39's: the build order now puts the Epics a Story waits on first. No id changes.
- Decision: 2026-12-18 (mason Story 52.2; operator ruling (ds), 'Cover by Epic 37 (Recommended)', recorded on `docs/dreams/pyforge-steward.md`): `MASON-CAP-9` to `MASON-CAP-13`, the capabilities marked `(retired, never built)`, are covered by this Epic's Story 37.1, whose archived `FR/AD` line (`archive-v6/epics.md` line 4017, `spec-pyforge-mason:CAP-8..CAP-35 amended or re-marked`) re-marks them, as it covers `MASON-CAP-8`.
