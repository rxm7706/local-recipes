---
id: 4
type: story
title: "A new person can start from the folder's README"
parent: epic-pyforge-knowledge-packs-release-keep-passes-its-gates
covers: [KNWPCK-CAP-1]
invariants: [INV-2]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: [1]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: low
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A new person can start from the folder's README

## Description

The folder's `README.md` says how to start on a repository, from install to a first green check and a first red one; names every key of the config's schema 1; says what a green run does not mean and what the product does not protect against; says where each release's changes are written, how to move to a newer release and what happens to a bad one. `CHANGELOG.md` holds release Keep's changes.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. A test fails unless `README.md` has a section for getting started, for the config, for what a green run does not mean, for what the product does not protect against, for changes between releases, for moving to a newer release and for a bad release, unless it names every key of the config's schema, and unless `CHANGELOG.md` has an entry for the version in `pyproject.toml`; it is shown failing with each removed. A test runs the commands of the getting-started section that follow the install, in order, with the edits the section states, with the installed wheel on an empty fixture repository, and each ends with the exit value the section states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-release-keep-passes-its-gates/epic-pyforge-knowledge-packs-release-keep-passes-its-gates.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions, `pyforge-knowledge-packs:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
