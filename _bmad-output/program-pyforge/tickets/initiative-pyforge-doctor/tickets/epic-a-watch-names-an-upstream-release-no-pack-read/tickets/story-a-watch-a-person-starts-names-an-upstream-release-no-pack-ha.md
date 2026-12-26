---
id: 1
type: story
title: "a watch a person starts names an upstream release no pack has read"
parent: epic-a-watch-names-an-upstream-release-no-pack-read
covers: [DOCTOR-CAP-116, DOCTOR-REQ-45]
after: []
refined: true
hitl: true
risk: low
flag-exempt: detector-or-gate   # an opt-in source that only warns; it has no entry point a switch could gate
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/knowledge_upstream_watch.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json", "src/shared/packages/pyforge-doctor/tests/unit/**", "src/shared/packages/pyforge-doctor/tests/meta/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md", ".agents/skills/pyforge-doctor/0.1.8/**", ".agents/skills/pyforge-doctor/skill-brief.yaml", "pixi.toml", "pixi.lock", "environment.yaml", "docs/how-to/pixi-tasks.md", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# a watch a person starts names an upstream release no pack has read

## Description

A thin doctor source that a person starts calls the installed product's watch and reports what it says, as advice: each pack whose upstream holds a release newer than its record. The watch asks the network, so the source only warns.

## Requirements

- **DOCTOR-CAP-116 — source:** Doctor shall offer a source, `knowledge-upstream-watch`, that runs only when a person starts it.
- **DOCTOR-CAP-116 — call:** The source shall call the installed product's `pyforge-knowledge-packs watch` with the estate's config.
- **DOCTOR-CAP-116 — ask:** The source shall pass to `watch` only the ask that the person gave it.
- **DOCTOR-CAP-116 — newer release:** WHEN `watch` names a newer release, the source shall name the pack, the recorded version and the newer release.
- **DOCTOR-CAP-116 — current:** WHEN `watch` names no newer release, the source shall name no pack.
- **DOCTOR-CAP-116 — cannot read:** IF `watch` exits 2, THEN the source shall exit 2 and name what `watch` could not read.
- **DOCTOR-CAP-116 — never fails a merge:** The source shall not exit 1.
- **DOCTOR-CAP-116 — not in the bar:** `detectors-ci` shall not run the source.
- **DOCTOR-CAP-116 — no request of its own:** The source shall open no network connection of its own.

## Invariants & Boundaries

- Each pack names its upstream sources in its `pack.toml`. The requests, the comparison, commit pins among them, and what a request carries are the product's.
- `watch` takes the person's ask on the call, never from a file or the environment.
- Must not change: the exit codes or the dispatcher rows of Doctor's other sources.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| newer release | a stubbed `watch` answer with a release above a pack's record | the pack, its recorded version and the newer release are named; exit 0 | a unit test with the recorded answer |
| current | a stubbed answer with no newer release | no pack is named; exit 0 | the same test file |
| cannot read | a stubbed `watch` that exits 2 | exit 2; what could not be read is named | the same test file |
| not in the bar | the detector list | the source is not in `detectors-ci` | Doctor's dispatcher test |

Verify: with a stubbed `watch` answer the source names the pack, its recorded version and the newer release; when `watch` exits 2 the source exits 2 and names what could not be read; it never exits 1; `detectors-ci` does not run it

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-a-watch-names-an-upstream-release-no-pack-read/epic-a-watch-names-an-upstream-release-no-pack-read.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-116
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, scribe:AD-10
- dream — docs/dreams/pyforge-doctor.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-5
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, section "Commands"

## Notes

- Unknown: is release Prove of pyforge-knowledge-packs published and locked in the estate's environment (scribe Story 67.2 publishes it)? The source calls the product. The lead removes this line, and the question on the entry, once it has.
- Unknown: have scribe Stories 50.1 and 50.2 landed? They bring the config and the packs that the watch reads. The lead removes this line, and the question on the entry, once it has.
- scribe:AD-10 still describes this repository's own tooling, which is not built. Where it differs from the PRD's section, the section is the later text. Shrinking AD-10 is scribe's architect's.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
