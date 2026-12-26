---
id: 3
type: story
title: "A harness's link folder is proposed from a dated table, and a link is made or repaired"
parent: epic-knowledge-packs-install-and-prepare-a-repository
covers: [KNWPCK-CAP-1, E01-L04, E01-L05]
invariants: [INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/research/t4-harness-loading.md]
after: [2]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A harness's link folder is proposed from a dated table, and a link is made or repaired

## Description

`init --harness` proposes link folders from the package's dated table, whose schema is in `contracts/`; `links` makes or repairs the entries; where a link cannot be made the product says so and names the `copy` setting. `links` in `copy` mode reads a card's pack mark with a reader of its own, which the card rules of Story 57.2 then use.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. For Claude Code `.claude/skills/` is proposed, with the day its vendor's page was read; in a checkout where links arrive as plain files, `links` replaces, in both modes, a plain file at a pack's name whose whole text is the relative path to that pack's folder, and leaves any other plain file there, printed as `link-broken`, exit 2; a link folder that itself resolves to the skills root gets no entry, `links` exits 0 and every pack folder is byte-equal afterwards, in both modes; `copy` mode round-trips; in `copy` mode a folder whose card names the same pack and carries the mark is replaced, and one whose card has no mark is left as it is and reported as `link-broken`; in `copy` mode a symbolic link at a pack's name is unlinked, never followed, and replaced by the copy; in `symlink` mode an entry for a pack that is a link to a place outside the skills root is replaced by the link to the pack, and nothing is written where it pointed; any other link in a link folder that points outside the skills root is left, and `links` prints `link-broken` for it and exits 2; a folder of the repository's own where a pack's entry belongs is left, and `links` prints `link-broken` and exits 2, while a folder of another name is neither touched nor printed; `--harness` with a name that the table does not hold exits 2 with the design system's sentence for it and writes nothing; a fault that stands for Windows without the right to make links gives the message and exit 2. A `skills-root`, `link-folders` value that leaves the root, by `..` or through a link, makes `links` exit 2 with `path-leaves-root` and write nothing. An interrupt raised while `links` writes a copy leaves no folder at the pack's name, and a second `links` succeeds.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-install-and-prepare-a-repository/epic-knowledge-packs-install-and-prepare-a-repository.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E01`, lines 4, 5
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions of the first release, `knowledge-packs:AD-9`, `knowledge-packs:AD-11`, `knowledge-packs:AD-15`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md

## Notes

- The run on Windows itself is in Epic 70's matrix.
