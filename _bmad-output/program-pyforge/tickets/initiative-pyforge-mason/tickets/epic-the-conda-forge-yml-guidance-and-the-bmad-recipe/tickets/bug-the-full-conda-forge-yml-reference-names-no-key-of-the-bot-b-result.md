---
title: "the full conda-forge.yml reference names no key of the bot block"
ticket: 1
status: built
baseline_revision: "9d469d589e00bc9eed296dbe00c2eb03f58c2a50"
---

# 55.1 result

MASON-CAP-26. Minted 2027-01-01 on the operator's ask of that date (the mason Dream's entry).

`G` is `.agents/skills/conda-forge-expert/scripts/gen_yml_reference.py`, `T` is
`.agents/skills/conda-forge-expert/tests/unit/test_gen_yml_reference.py`, and the page is
`.agents/skills/conda-forge-expert/reference/conda-forge-yml-reference-full.md`.

## Fix

`inline_external_refs` in `G` puts the schema the `bot` key points at in the page's own schema, so the existing renderer lists
its keys and its definitions. `render_lint_messages` writes conda-smithy's `linter-messages.json` as a table. Each source is
read by `load_source`, from a local file or its address.

## Acceptance

| Criterion | Evidence |
|---|---|
| BUG-01 | `test_the_page_lists_every_key_of_the_bot_block`; the committed page lists the 8 keys, held by `test_the_committed_page_names_every_key_of_the_bot_block`. |
| BUG-02 | `test_the_page_says_which_lint_messages_linter_skip_takes`; the committed page lists 97 messages, and `test_the_committed_page_has_a_row_for_every_name_linter_skip_takes` holds them to conda-smithy's own list of names. |
| BUG-03 | The same test reads the link in the `linter` section. |
| BUG-04 | The tests replace `urlopen` with a function that raises, and the page is written from three local files. |
| BUG-05 | `test_a_source_that_cannot_be_read_writes_no_page`, once for each of the three sources: exit 2, the source named, no page. |
| BUG-06 | The recipe.yaml page rendered from one schema by the code before and after is the same text, and equals the committed page. |
| BUG-07 | With `G` and the page taken back to `9d469d589`, 7 of the 11 tests `T` had then fail; with the fix all 12 pass. |
| BUG-08 | Not used: the reproduction failed on the baseline. |

The `linter` names were in the page before this fix, in the definition `Lints`. What was missing was their meaning and a way
to them from the `linter` section.

## Review

Review 1, 2027-01-01, an independent agent that did not build this: every criterion met, with two findings.

| Finding | Severity | Answer |
| --- | --- | --- |
| Three lint messages whose documentation is only a link showed the link and not what they say | low-medium | `describe_lint` takes the message's text there; the test uses upstream's form of the link |
| No test read the committed page's lint table, a hint or a retired message, or a bot key's type and default | low-medium | one new test and three more assertions |
