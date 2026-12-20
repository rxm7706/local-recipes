---
type: epic
title: "A seed-adopted repo edits its own files and keeps an empty plan"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-12, MARSHL-CAP-15, MARSHL-REQ-108, MARSHL-REQ-123, MARSHL-REQ-124, MARSHL-REQ-126, MARSHL-REQ-116, MARSHL-REQ-120, MARSHL-REQ-121]
sources: []
companions: []
after: []
status: done
risk: low
---

# A seed-adopted repo edits its own files and keeps an empty plan

## Description

Minted 2026-10-12 from the station Dream's entry of the same date (seed accept and repo-owned managed artifacts), on the
operator's ruling "Sign off + fix story (Recommended)". Both stories fix shipped behaviour under the capabilities that
shipped the seed verbs, so no CAP is minted and no flag is added. It is a new epic because Epics 10-12, which shipped
the seed verbs, and Epic 86, whose Story 86.2 adopted this repo, are `done`. There are two stories, not one: Story 97.2
fixes a separate defect in `seed update`'s planning, found while checking the remedy that Story 97.1 corrects.
**HARD boundaries:**
- `.marshal/seed-state.yml` is written only through `seed.state.store.write_state`: never by hand, never by a second
  writer.
- The oracle's exclusion set and its recorded-skip table do not widen (K-02).
- `scripts/detectors.py`, `docs/dreams/README.md` and `.github/workflows/detectors.yml` are not edited to satisfy the
  guard. The manifest's class changes, not the repo's files.
- `update --force` keeps FR-101's meaning (discard local edits). No remedy says it accepts an edit.
- `model_version` stays `1.0.0`, and no migration is registered.

## Outcome

Minted 2026-10-12 from the station Dream's entry of the same date (seed accept and repo-owned managed artifacts), on the operator's ruling "Sign off + fix story (Recommended)".

## Requirements

- MARSHL-CAP-12: adopt onto a living repo
- MARSHL-CAP-15: seed update without touching team work
- MARSHL-REQ-108 (FR-86): `adopt` shall refuse, with a specific actionable message, when a managed region or managed file was hand-modified, unless the operator passes `--force` ← MARSHL-CAP-12, MARSHL-CAP-11
- MARSHL-REQ-123 (FR-101): `marshal seed update --force` shall map to Copier `run_recopy` semantics and require explicit confirmation ← MARSHL-CAP-15
- MARSHL-REQ-124 (FR-102): Genesis shall write one tool-owned state file recording `model_version`, `seed_model_version`, `adopted_at`, `last_update`, `mode`, `agents[]`, `managed[]`, `skips[]`, `legacy[]` and `migrations_applied[]` ← MARSHL-CAP-17
- MARSHL-REQ-126 (FR-104): Marshal shall validate state against a JSON schema on every read and report an invalid state file as a `state-invalid` finding, not a crash ← MARSHL-CAP-17
- MARSHL-REQ-116 (FR-94): `marshal seed update` shall write a plan and change nothing by default, and apply the plan only under `--run` ← MARSHL-CAP-15
- MARSHL-REQ-120 (FR-98): Update shall regenerate `copied-managed` files wholesale and recompute `generated-derived` files after the hash-guard checks pass ← MARSHL-CAP-15
- MARSHL-REQ-121 (FR-99): Update shall replace only the marked span of `hybrid-managed-region` files ← MARSHL-CAP-11, MARSHL-CAP-15

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-12, MARSHL-CAP-15 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 97` (ledger key `epic-97`: done).
