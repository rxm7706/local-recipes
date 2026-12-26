---
id: 2
type: story
title: "the standard says how knowledge packs grow"
parent: epic-a-new-knowledge-pack-is-one-command
covers: [SCRIBE-REQ-38]
after: [1]
refined: true
hitl: false
risk: low
flag-exempt: no-new-user-surface   # two settings in a config file and a line in a how-to
surface: ["docs/governance/pyforge-knowledge-packs.toml", "docs/how-to/refresh-a-knowledge-pack.md", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# the standard says how knowledge packs grow

## Description

The limits on growth are the product's standard, and the estate's numbers stand in its config, which a repository may set. The rule for when a tool joins a family pack is on the product's page, and the estate's runbook points there.

## Requirements

- **SCRIBE-REQ-38 — numbers:** The estate's config shall set `max-packs` to 12 and `min-snapshot-lines` to 300.
- **SCRIBE-REQ-38 — limit:** IF the config lists more than twelve packs, THEN `knowledge-currency-check` shall exit 1.
- **SCRIBE-REQ-38 — family rule:** The runbook shall point at the product's page for when a tool gets its own pack or joins a family pack.

## Invariants & Boundaries

- The numbers twelve and 300 are the operator's ruling of 2026-12-25: '12 packs, 300 lines (Recommended)'. Ruling 21 of the product's Dream makes them defaults that a repository may set.
- The product counts the packs in the config, not in the estate's skill list.
- The product reads 300 lines as: a pack that is no draft and whose only snapshot is shorter fails (PRD `E02`, line 6, proposed).
- The product's standard and its page hold the rules. This repository writes no test of its own for them.
- Builds after Story 54.1, which edits the same runbook; the runbook arrives with Story 51.2.
- Must not change: an existing pack's name.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| numbers | the config as landed | it sets 12 and 300 | a search in the Story's proof |
| at the limit | a scratch copy whose config lists twelve packs | no finding on the count; the limits in force are printed | the check task on the copy |
| over the limit | a scratch copy whose config lists thirteen | exit 1; the message names the limit | the check task on the copy |
| rule | the runbook as landed | it points at the product's page | a search in the Story's proof |

Verify: the config sets twelve packs and 300 lines; `knowledge-currency-check` prints the limits in force and exits 1 on a scratch copy with thirteen packs; the runbook points at the product's page

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-new-knowledge-pack-is-one-command/epic-a-new-knowledge-pack-is-one-command.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-REQ-38
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-5

## Notes

- Unknown: is release Keep of pyforge-knowledge-packs published and locked in the estate's environment (scribe Epic 70 publishes it)? The standard is the product's. The lead removes this line, and the question on the entry, once it has.
- scribe:AD-10 still describes this repository's own tooling, which is not built. Where it differs from the PRD's section, the section is the later text. Shrinking AD-10 is scribe's architect's.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
