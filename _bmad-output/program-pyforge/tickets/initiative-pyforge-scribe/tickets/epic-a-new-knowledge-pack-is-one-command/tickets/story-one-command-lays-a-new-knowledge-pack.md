---
id: 1
type: story
title: "one command lays a new knowledge pack"
parent: epic-a-new-knowledge-pack-is-one-command
covers: [SCRIBE-CAP-49, SCRIBE-REQ-35]
after: ['51.1', '51.2']
refined: true
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # a pixi task the repository runs on itself; no station command changes
surface: ["pixi.toml", "pixi.lock", "environment.yaml", "docs/how-to/pixi-tasks.md", "scripts/knowledge_pack_new*.py", "tests/scripts/test_knowledge_pack_new*.py", "tests/scripts/scripts-lib-test.txt", "docs/governance/estate-skills.toml", "docs/governance/pyforge-knowledge-packs.toml", ".agents/skills/pyforge-knowledge-packs/**", "docs/how-to/refresh-a-knowledge-pack.md", "docs/reference/skills-catalog.md", "docs/reference/bmad-estate-llms-full.md", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# one command lays a new knowledge pack

## Description

`pixi run -e pyforge-guild knowledge-pack-new <pack>` calls the installed product's `new` with `<pack>` as the tool and as `--name`, which lays the pack as a draft with its config row and links, and then writes the pack's name into the estate's skill list. This repository writes no scaffold script and no template folder. This Story also lays the product's own skill with `pyforge-knowledge-packs skill` and names it in the estate's skill list, so that agents here use the product (ruling 33).

## Requirements

- **SCRIBE-CAP-49 — lays:** WHEN a person runs `knowledge-pack-new` with a pack name, the task shall call the installed product's scaffold for that name.
- **SCRIBE-CAP-49 — config:** The task shall pass the estate's config to the scaffold.
- **SCRIBE-CAP-49 — estate list:** WHEN the scaffold exits 0, the task shall add the pack's name to the estate list's knowledge group.
- **SCRIBE-CAP-49 — failed scaffold:** IF the scaffold exits with another code, THEN the task shall leave the estate list unchanged and exit with that code.
- **SCRIBE-CAP-49 — options:** The task shall take the owner, refresh mode and snapshot file name, with `scribe` and `rewrite` as defaults.
- **SCRIBE-CAP-49 — ending:** IF the name does not end in `-knowledge`, THEN the task shall exit 2 and write nothing.
- **SCRIBE-CAP-49 — runbook:** The runbook shall name the task as the first step of adding a pack, and the removal of `draft` as the last.
- **SCRIBE-CAP-49 — task:** `pixi.toml` shall hold the task `knowledge-pack-new` in the `pyforge-guild` environment.
- **SCRIBE-CAP-49 — generated pages:** The Story shall regenerate `docs/how-to/pixi-tasks.md` and `environment.yaml`.

## Invariants & Boundaries

- The task is the estate's wiring. The scaffold, its template, the draft it lays and the refusal of a name that exists are the product's.
- The task adds one thing the product does not: the name in `docs/governance/estate-skills.toml`. This rewrite chooses that over teaching `skill-lock-check` to read the product's config, the other way the PRD leaves open.
- The refusal of a name without the ending is the estate's own rule.
- Must not change: scribe's commands; what `skill-lock-check` judges.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| lays a pack | a scratch copy, `knowledge-pack-new demo-knowledge` | the files, the links, the list name and the config row; `skill-lock-check` and `knowledge-currency-check` exit 0, and the check lists the draft | a test under `tests/scripts/` (new) |
| refuses | the same name again; a name without the ending | exit 2; nothing written | the same test |
| scaffold fails | a scaffold that exits 2 | the estate list is unchanged; exit 2 | the same test |
| options | an owner, a refresh mode and a file name given | the row and the record hold them | the same test |
| runbook | the runbook as landed | its first step of adding a pack names the task, and its last removes `draft` | a search in the Story's proof |
| red first | the tests before the task exists | fail | shown in the Story's proof |

Verify: in a scratch copy `knowledge-pack-new` lays a pack on which `knowledge-currency-check` and `skill-lock-check` exit 0, and the check lists the draft; a second run with the same name exits 2 and writes nothing; the runbook names the task as the first step of adding a pack The product's skill stands in the skills root, the estate's skill list names it, `skill-lock-check` exits 0 with it, and the check reports no `skill-older`.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-new-knowledge-pack-is-one-command/epic-a-new-knowledge-pack-is-one-command.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-49
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-5
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, section "Commands"

## Notes

- Assumption: the task's name is the lead's design (scribe:AD-10). How the task writes the name is the Story's to design.
- Unknown: is release Keep of pyforge-knowledge-packs published and locked in the estate's environment (scribe Epic 70 publishes it)? The task calls the product's scaffold. The lead removes this line, and the question on the entry, once it has.
- scribe:AD-10 still describes this repository's own tooling, which is not built. Where it differs from the PRD's section, the section is the later text. Shrinking AD-10 is scribe's architect's.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
