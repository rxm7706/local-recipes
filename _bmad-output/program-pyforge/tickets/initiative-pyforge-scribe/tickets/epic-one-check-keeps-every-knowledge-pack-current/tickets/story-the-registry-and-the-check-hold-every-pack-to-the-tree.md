---
id: 1
type: story
title: "the registry and the check hold every pack to the tree"
parent: epic-one-check-keeps-every-knowledge-pack-current
covers: [SCRIBE-CAP-47, SCRIBE-REQ-31]
after: ['50.2']
refined: true
hitl: true
risk: medium
flag-exempt: detector-or-gate   # the Story wires a check into the gate; a switch would make it a silent green
surface: ["pixi.toml", "pixi.lock", "environment.yaml", "scripts/knowledge_currency_check.py", "tests/scripts/test_knowledge_currency_check.py", "tests/scripts/scripts-lib-test.txt", "docs/governance/pyforge-knowledge-packs.toml", "docs/reference/detectors.md", "docs/how-to/pixi-tasks.md", ".agents/skills/conda-forge-expert/tests/meta/**", ".agents/skills/conda-forge-expert/CHANGELOG.md", ".agents/skills/conda-forge-expert/SKILL.md", ".agents/skills/conda-forge-expert/INDEX.md", ".agents/skills/conda-forge-upstream-knowledge/**", ".agents/memory/reference/what-rattler-build-pixi-conda-smithy-and-the-conda-forge-doc.md", "docs/reference/agents-md-on-trigger.md", "docs/reference/cfe-upstream-agent-card.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# the registry and the check hold every pack to the tree

## Description

The estate's config already holds every pack's rows, so this Story adds what is left: a task named `knowledge-currency-check` that runs the installed product's check and joins the estate's detectors. The conda-forge snapshot's test hands over to it: in the lane that blocks a pull request today, the test that compared the snapshot with the pin is replaced by one that runs the check and fails where the check fails, so that lane still blocks. The detectors workflow only reports; the local `detectors-ci` is the other blocking place. `scripts/knowledge_currency_check.py` only runs the product's check, because `scripts/detectors.py` finds a check by that form of name; it holds no check logic.

## Requirements

- **SCRIBE-CAP-47 — task:** `pixi run -e pyforge-guild knowledge-currency-check` shall run the installed product's `check` with the estate's config.
- **SCRIBE-CAP-47 — exit code:** The task shall exit with the exit code of the installed `check`.
- **SCRIBE-CAP-47 — caller:** `scripts/knowledge_currency_check.py` shall run the installed product's `check` and exit with its exit code.
- **SCRIBE-CAP-47 — detector:** `scripts/detectors.py` shall list that script's check at repo scope.
- **SCRIBE-CAP-47 — next step:** The config's `refresh-page` setting shall name `docs/how-to/refresh-a-knowledge-pack.md`.
- **SCRIBE-CAP-47 — hand-over, pins:** The installed `check` shall judge the conda-forge snapshot's five pins before the old test is replaced.
- **SCRIBE-CAP-47 — hand-over, test:** In a `retro(cfe):` commit with its CHANGELOG entry, a test that runs the check shall replace the old one.
- **SCRIBE-CAP-47 — hand-over, pointers:** Each live pointer to the replaced test shall name the check.
- **SCRIBE-CAP-47 — hand-over, snapshot:** The conda-forge snapshot shall record the hand-over in a dated addendum.
- **SCRIBE-CAP-47 — gaps of the day:** The Story shall show the operator each version the tree holds apart from a record. The operator writes each gap; no agent does.
- **SCRIBE-CAP-47 — generated pages:** The Story shall regenerate `docs/reference/detectors.md`, `docs/how-to/pixi-tasks.md` and `environment.yaml`.

## Invariants & Boundaries

- Must not change: a pin, the lock, a snapshot's body.
- The config and each pack's rows arrive with Stories 50.1 and 50.2. The join, the readers, the exit codes and the list of known gaps are the product's; this Story builds none of them.
- The requirement line and companion of SCRIBE-CAP-45 name the test that is replaced; they change through `bmad-agent-po` in this Story.
- The conda-forge pins name the environments that build recipes, so the check reads what the removed test read.
- The runbook that the setting names arrives with Story 51.2; this Story names its path.
- The paths of the removed test are named on the memlog of each initiative that governs them.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| present tree | the config and the packs as landed | exit 0 | `pixi run -e pyforge-guild knowledge-currency-check`, read from its exit code |
| record behind | a scratch copy whose record is one version behind, for each kind of pin the estate holds | exit 1; the message names the pack, the pin, both versions and the runbook | the task on each copy |
| unreadable | a scratch copy whose config is not valid TOML | exit 2 | the task on the copy |
| detector | `scripts/detectors.py --list` | the check is listed at repo scope | the command's output |
| hand-over | the tree as landed | the old comparison is gone, the test that runs the check is there with its CHANGELOG entry and the five pins are judged | a search and the task's output in the Story's proof |
| red first | each new test with the wiring it guards removed | fail | shown in the Story's proof before the fix |

Verify: `knowledge-currency-check` exits 0 on the tree, 1 on a copy whose record is behind for each kind of pin, naming the pack, the pin and both versions, and 2 on an unreadable config; `scripts/detectors.py` lists it at repo scope; in a `retro(cfe):` commit the conda-forge test is replaced by one that runs the check, shown failing on a moved pin in every environment that runs it, and the check judges the five pins

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-one-check-keeps-every-knowledge-pack-current/epic-one-check-keeps-every-knowledge-pack-current.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-47
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-5

## Notes

- Assumption: the config's path and the task's name are from the lead's design (scribe:AD-10).
- `scripts/detectors.py` discovers a detector from a `scripts/*_check.py` file or a doctor source, so the task's caller takes that form.
- Unknown: is release Keep of pyforge-knowledge-packs published and locked in the estate's environment (scribe Epic 70 publishes it)? The task runs the installed check. The lead removes this line, and the question on the entry, once it has.
- scribe:AD-10 still describes this repository's own tooling, which is not built. Where it differs from the PRD's section, the section is the later text. Shrinking AD-10 is scribe's architect's.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
