---
id: 1
type: story
title: "an adopted repository gets the knowledge-pack pattern"
parent: epic-marshal-seed-lays-the-knowledge-pack-pattern
covers: [MARSHL-CAP-315, MARSHL-REQ-271]
after: []
refined: true
hitl: true
risk: medium
flag:
  key: pyforge.marshal.seed_knowledge_packs
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "marshal seed verifies the dependencies of its manifest as before; it does not verify pyforge-knowledge-packs"
  cleanup: "90 days after the flag is ON in every environment (Q4); marshal files the removal story"
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/**", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/seed.py", "src/shared/packages/pyforge-marshal/tests/unit/**", "src/shared/packages/pyforge-marshal/tests/meta/**", "docs/how-to/adopt-the-operating-model-with-marshal-seed.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-core/tests/unit/test_flags.py", "src/platform/tests/test_openfeature_file_flags.py", "docs/governance/flag-inventory/pyforge-marshal.md", ".agents/skills/pyforge-marshal/0.1.5/**", ".agents/skills/pyforge-marshal/skill-brief.yaml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# an adopted repository gets the knowledge-pack pattern

## Description

`marshal seed` names `pyforge-knowledge-packs` as a dependency it verifies and never installs, and tells an adopter the product's first command. It lays no registry, template pack, check or runbook.

## Requirements

- **MARSHL-CAP-315 — manifest:** The seed's manifest shall hold one `referenced` entry for `pyforge-knowledge-packs`, with a version floor.
- **MARSHL-CAP-315 — probe:** The seed shall probe `pyforge-knowledge-packs --version` on the path, as it probes `copier`, `pixi`, `tmux` and `bmad-loop`.
- **MARSHL-CAP-315 — missing:** IF the product is missing or below the floor, THEN `marshal seed check` shall report it by its artifact id.
- **MARSHL-CAP-315 — never installs:** The seed shall never install the product.
- **MARSHL-CAP-315 — lays no copy:** The seed shall lay no registry, template pack, check or runbook.
- **MARSHL-CAP-315 — no estate pack:** The seed shall lay no pack of this estate's.
- **MARSHL-CAP-315 — first command:** The adoption how-to shall tell an adopter the product's first command, `pyforge-knowledge-packs init`.
- **MARSHL-CAP-315 — taking a pack:** The adoption how-to shall say how an adopted repository takes a pack with the Skills CLI.
- **MARSHL-CAP-315 — flag off:** WHILE the flag is off, the seed shall neither verify nor report the product.

## Invariants & Boundaries

- Must not change: the state file's shape; what the seed does with its other artifacts.
- The manifest's header counts its entries; the counts move with the new entry.
- The adoption how-to is `docs/how-to/adopt-the-operating-model-with-marshal-seed.md`.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| absent | a scratch repository, the flag on, no product on the path | `marshal seed check` names it; nothing is installed | `src/shared/packages/pyforge-marshal/tests/unit/test_seed_knowledge_packs.py` (new) |
| below the floor | a stubbed `--version` below the floor | it is named | the same file |
| present | a stubbed `--version` at the floor | nothing is reported for it | the same file |
| lays nothing | an applying adopt | no registry, template pack, check or runbook is laid | the same file |
| flag off | a scratch repository, the flag off, no product | it is neither verified nor reported | the same file |
| how-to | the adoption how-to as landed | it names `pyforge-knowledge-packs init` and says how to take a pack with the Skills CLI | a search in the Story's proof |
| red first | the tests with the manifest entry removed | fail | shown in the Story's proof before the build |

Verify: on a scratch repository `marshal seed check` reports the product when it is absent or below the floor and installs nothing, and reports nothing when it is present; an applying `marshal seed adopt` lays no file for it; the adoption how-to names `pyforge-knowledge-packs init`; marshal's seed tests fail with the manifest entry removed

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-seed-lays-the-knowledge-pack-pattern/epic-marshal-seed-lays-the-knowledge-pack-pattern.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md, MARSHL-CAP-315
- dream — docs/dreams/pyforge-marshal.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, section "Commands"

## Notes

- Assumption: the flag's key is the lead's proposal. It is registered in the four places `docs/reference/story-spec-flag-block.md` names.
- Assumption: the floor is the first published release. The PRD names no floor.
- Unknown: is release Keep of pyforge-knowledge-packs published to PyPI, its first channel (scribe Epic 70 publishes it)? An adopter installs the product from there. The lead removes this line, and the question on the entry, once it has.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
