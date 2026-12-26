---
epic: epic-machine-contract-cyclonedx-sbom
date: '2026-07-25'
---

<!-- from v6 retros/epic-4-retro-2026-07-25.md -->

# pyforge-warden — Epic 4 Retrospective

**Epic:** 4 — Machine contract + CycloneDX SBOM · story 4.1 (1/1 done)
**Retro produced:** 2026-07-25 (per-epic individual; this retro was previously `optional` and never run)
**Facilitator:** Amelia (Developer, adapted) · **Project Lead:** rxm7706

> **Update 2026-07-25:** the lost specs were subsequently RECOVERED/regenerated into the tracked `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/` (see its README) — the contract (intent + ACs) is restored; this retro's reconstruction caveat applies only to the *retro's* own dev-narrative sources, not the specs.
>
> **Evidence-basis caveat:** like Epic 3, Epic 4 shipped before the current session and its spec file is **no longer on disk** (Tier-3 paper-trail loss). Reconstructed from sprint-status, the merged code (PR #104), and the SBOM behavior verified by the current suite. Single-story epic, so the reconstruction is proportionally small.

## Delivery snapshot

The machine-contract surface: **CycloneDX SBOM emission (4.1)** — a one-story epic. Warden can emit a CycloneDX bill-of-materials as an independent sibling artifact alongside its compliance verdict. **1/1 done, merged via PR #104.**

## What went well

- **The SBOM is an independent sibling artifact, not entangled with the verdict.** Its rendering and success are decoupled from the pass/fail decision — an SBOM-emission failure never changes the exit code. This clean separation is the same discipline later applied to 6.9's actuation payload (side-effect, never influences the verdict).
- **It extends the machine contract without touching the frozen core** — the `ComplianceReport` schema (frozen since 1.1) was untouched; the SBOM rides alongside.
- **A single, well-scoped story epic is a feature, not a gap** — one deliverable, one clean landing, no review-cap drama.

## Lessons

1. The "independent sibling artifact" pattern established here (SBOM decoupled from verdict) became a reusable principle — reapplied deliberately in Epic 6.9 (the fix-PR actuation payload flows only into a pass-through slot, never the verdict).
2. Small epics don't need ceremony; the retro's value here is mostly recording the decoupling principle for reuse.

## Action items

- None specific to Epic 4. (The standing paper-trail action item applies — Epic 4's spec was also lost.)

## Readiness

Merged and stable via PR #104; SBOM emission verified by the current green suite (the `test_sbom` / `test_cli_sbom` conformance tests). Reconstruction confidence: high for behavior (small, well-tested surface), low for the per-story dev narrative (spec lost).
