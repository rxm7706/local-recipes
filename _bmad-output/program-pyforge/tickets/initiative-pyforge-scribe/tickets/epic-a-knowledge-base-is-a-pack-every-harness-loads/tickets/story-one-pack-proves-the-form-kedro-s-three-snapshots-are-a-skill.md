---
id: 1
type: story
title: "one pack proves the form: Kedro's three snapshots are a skill"
parent: epic-a-knowledge-base-is-a-pack-every-harness-loads
covers: [SCRIBE-CAP-46, SCRIBE-REQ-30]
after: ["70.3"]
refined: false
hitl: true
risk: medium
flag-exempt: docs-only   # a skill folder of documentation and one config file; no command and no runtime path changes
surface: [".agents/skills/kedro-knowledge/**", ".claude/docs/kedro-knowledge-base.md", ".claude/docs/kedro-viz-knowledge-base.md", ".claude/docs/kedro-ecosystem-knowledge-base.md", "docs/governance/pyforge-knowledge-packs.toml", "docs/governance/estate-skills.toml", "docs/reference/skills-catalog.md", "docs/reference/bmad-estate-llms-full.md", ".agents/memory/reference/what-kedro-its-datasets-and-plugins-kedro-viz-and-vizro-do-w.md", ".agents/memory/hubs/skills-tooling.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md", "pixi.toml", "pixi.lock", "environment.yaml", "docs/reference/library-llms-full.md", ".github/workflows/detectors.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md", "scripts/pixi_version_registry.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# one pack proves the form: Kedro's three snapshots are a skill

## Description

Kedro's three snapshots leave `.claude/docs/` as the `kedro-knowledge` pack, laid and checked with the installed product `pyforge-knowledge-packs`, which this Story adds from PyPI to the estate's `pyforge-guild` environment: a card, `pack.toml`, the snapshots under `references/` with a record at each head, and the pack's questions. The estate's config arrives with this pack and holds Kedro's rows. No meta-test of the pack standard is written. Builds after steward Story 181.1, which lets the estate's list name a pack. The product is also added to the `detectors` feature of `pixi.toml` and to the pip fallback of the detectors workflow, and to every other environment that will run the estate's check, the conda-forge skill's `cfe` among them. Where the check finds a version that the tree holds apart from a record, the operator is shown it and either has the page brought up to date or writes a known gap with its reason and date; no agent writes a gap (the product's PRD, INV-14).

## Requirements

- **SCRIBE-CAP-46 — pack folder:** The repository shall hold the pack as `.agents/skills/kedro-knowledge/`, with a `SKILL.md`, a `pack.toml`, a `references/` folder and a questions file.
- **SCRIBE-CAP-46 — card:** `SKILL.md` shall say when to open the pack, how to use each snapshot, how its sources rank and where each version is read.
- **SCRIBE-CAP-46 — mark:** `SKILL.md` shall carry `knowledge-pack: "1"` under `metadata`.
- **SCRIBE-CAP-46 — name and description:** `SKILL.md` shall carry a `name` equal to its folder's name and a `description` that names Kedro, its datasets and plugins, and Kedro-Viz.
- **SCRIBE-CAP-46 — snapshots:** The three Kedro snapshots shall sit under `references/` with their bodies unchanged from `.claude/docs/`.
- **SCRIBE-CAP-46 — record:** Each snapshot shall carry at its head a record of its capture date, its refresh mode and the versions it was verified against.
- **SCRIBE-CAP-46 — questions:** The questions file shall hold at least ten questions, each with the snapshot file and the heading that answers it.
- **SCRIBE-CAP-46 — expect:** Each question shall carry an `Expect:` line whose strings are in the text under its source heading.
- **SCRIBE-CAP-46 — tool facts:** The pack's `pack.toml` shall name the upstream sources of the pack's tools.
- **SCRIBE-CAP-46 — config:** The Story shall add the estate's config, `docs/governance/pyforge-knowledge-packs.toml`, with the pack's row and pins.
- **SCRIBE-CAP-46 — places:** Each `pixi.lock` pin of the config shall name the environments and platforms it speaks for.
- **SCRIBE-CAP-46 — laid by the product:** The Story shall lay the config with `pyforge-knowledge-packs init` and the pack with `pyforge-knowledge-packs new`.
- **SCRIBE-CAP-46 — the estate's file:** Each call of the product in the estate shall pass `--config docs/governance/pyforge-knowledge-packs.toml`.
- **SCRIBE-CAP-46 — dependency:** The Story shall add the released product from PyPI to the `pyforge-guild` environment.
- **SCRIBE-CAP-46 — generated environment:** A `pixi.toml` change shall regenerate `environment.yaml` in the same change.
- **SCRIBE-CAP-46 — gate:** The estate's gate shall run the installed product's `check` on the pack, in place of a meta-test.
- **SCRIBE-CAP-46 — broken pack:** IF a scratch copy of the pack lacks its card, a record or its questions file, THEN the installed `check` shall not exit 0.
- **SCRIBE-CAP-46 — links:** `.claude/skills/` and `.devin/skills/` shall each hold a relative link to the pack.
- **SCRIBE-CAP-46 — pointers:** Each live file that named one of the three old paths shall name the pack.
- **SCRIBE-CAP-46 — file names:** Each snapshot shall keep under `references/` the file name it had in `.claude/docs/`.
- **SCRIBE-CAP-46 — estate list:** The Story shall add the pack's name to the knowledge group of `docs/governance/estate-skills.toml`.
- **SCRIBE-CAP-46 — catalogs:** The Story shall regenerate `docs/reference/skills-catalog.md` and `docs/reference/bmad-estate-llms-full.md`.
- **SCRIBE-CAP-46 — draft spine:** The pyforge-pipeline-workbench draft spine's lines that name the three Kedro files shall name the pack's files.

## Invariants & Boundaries

- Must not change: a snapshot's body below its record; the BMAD, conda-forge, Vizro and EGM files, which Story 50.2 moves.
- The three files leave `.claude/docs/` in this Story. Dated history keeps their old names.
- Builds after steward Story 181.1; this Story adds the pack's name to the group that Story makes.
- Of the pyforge-pipeline-workbench draft spine only the lines that name these three files change: three in its frontmatter and three links.
- The installed product holds the pack standard. This repository writes no test and no script of its own for it.
- No version moves. A version the tree holds apart from a record is shown to the operator, who has the page brought up to date or writes a known gap in the config with its reason and date. No agent writes a gap.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| present tree | the pack as landed | `check` exits 0; `skill-lock-check` exits 0 | the installed command; `pixi run -e pyforge-guild skill-lock-check` |
| a part is missing | scratch copies of the pack with no card, then no record, then no questions file | `check` does not exit 0; the message names the pack | the installed command on each copy, read from its exit code |
| body unchanged | each snapshot against its file at the merge base, the record set aside | no difference | a diff in the Story's proof |
| pointers | a search of live files for the three old paths | no hit outside dated history | a search in the Story's proof |
| generated pages | the tree as landed | `docs-currency-check` reports nothing on the two regenerated pages | the detector, read from its exit code |

Verify: `pyforge-knowledge-packs check --config docs/governance/pyforge-knowledge-packs.toml` exits 0 on the tree and does not exit 0 on a scratch copy of the pack with no card, no record or no questions file; `skill-lock-check` exits 0 with the pack; every live pointer to the three files names the pack; the lock of `pyforge-guild` holds a released `pyforge-knowledge-packs` from PyPI; the `detectors` and `cfe` environments import the product, and the detectors workflow's pip fallback installs it.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-knowledge-base-is-a-pack-every-harness-loads/epic-a-knowledge-base-is-a-pack-every-harness-loads.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-46
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-5

## Notes

- The product's standard holds a card to 150 lines and a pack that is no draft to at least ten questions, the two numbers this Story was first written with.
- The PRD has the estate's gate run the product's check from this Story, and Story 51.1 add the `knowledge-currency-check` task. It does not say how the gate calls the check before then.
- Unknown: has steward Story 181.1 landed? This Story needs the group that Story makes. The lead removes this line, and the question on the entry, once it has.
- Unknown: is release Keep of pyforge-knowledge-packs published to PyPI (scribe Epic 70 publishes it)? This Story lays the pack with the product. The lead removes this line, and the question on the entry, once it has.
- scribe:AD-10 still describes this repository's own tooling, which is not built. Where it differs from the PRD's section, the section is the later text. Shrinking AD-10 is scribe's architect's.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
