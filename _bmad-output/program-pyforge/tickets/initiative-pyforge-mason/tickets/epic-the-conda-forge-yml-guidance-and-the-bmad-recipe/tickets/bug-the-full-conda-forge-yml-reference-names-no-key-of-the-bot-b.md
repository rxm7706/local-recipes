---
id: 1
type: bug
title: "the full conda-forge.yml reference names no key of the bot block"
parent: epic-the-conda-forge-yml-guidance-and-the-bmad-recipe
covers: [MASON-CAP-26]
context: [docs/dreams/pyforge-mason.md, .agents/skills/conda-forge-expert/reference/conda-forge-yml-reference-full.md]
after: []
refined: true
hitl: false
risk: low
severity: P3
surface: [".agents/skills/conda-forge-expert/**"]
---

# the full conda-forge.yml reference names no key of the bot block

## Description

The generated page of the conda-forge-expert skill says it mirrors every key of `conda-forge.yml`. Its `bot` section holds
the name of a schema file and no key, so a reader learns nothing of `automerge`, `inspection` or `version_updates`. Its
`linter` section says `skip` takes a list of `Lints` and does not show what those names are or what each one means.

## Reproduction

At `9d469d589`, from the repository root:

- `grep -A4 '^### `bot`' .agents/skills/conda-forge-expert/reference/conda-forge-yml-reference-full.md` prints one line of
  content, "- **Type**: `cf_tick_schema.json`".
- `grep -c 'version_updates' .agents/skills/conda-forge-expert/reference/conda-forge-yml-reference-full.md` prints 0.
- Expected: the section lists the keys of the `bot` block with their types and defaults.

## Cause Hypothesis

conda-smithy's schema gives `bot` as a reference to a second schema at a web address. The generator follows only the
references inside the file it read, and it never reads conda-smithy's list of lint messages.

## Acceptance Criteria

- **BUG-01 — Bot keys:** WHEN the page is generated, the generator shall list every key of the `bot` block with its type and
  its default.
- **BUG-02 — Lint messages:** WHEN the page is generated, the generator shall list every lint message with its name, code, kind
  and whether `linter.skip` takes it.
- **BUG-03 — Way to the names:** The page's `linter` section shall link to the list of lint messages.
- **BUG-04 — No network:** WHEN a local file is given for each source, the generator shall write the page with no network
  call.
- **BUG-05 — Source not read:** IF a source cannot be read, THEN the generator shall write no page for that target and exit
  non-zero, naming the source.
- **BUG-06 — recipe.yaml page:** The generator shall write the recipe.yaml page as before.
- **BUG-07 — Regression tests:** WHEN the test suite runs, new regression tests shall fail without the fix and pass with it.
- **BUG-08 — No-change proof:** IF the reproduction passes on current code, THEN the implementer shall record proof in
  `bug-the-full-conda-forge-yml-reference-names-no-key-of-the-bot-b-result.md` without editing this file (superseding `BUG-01` to `BUG-07`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-conda-forge-yml-guidance-and-the-bmad-recipe/epic-the-conda-forge-yml-guidance-and-the-bmad-recipe.md
- dream — docs/dreams/pyforge-mason.md, 2027-01-01

## Notes

- Decision: 2027-01-01, operator: "keep both, extend the generator for bot and linter".
