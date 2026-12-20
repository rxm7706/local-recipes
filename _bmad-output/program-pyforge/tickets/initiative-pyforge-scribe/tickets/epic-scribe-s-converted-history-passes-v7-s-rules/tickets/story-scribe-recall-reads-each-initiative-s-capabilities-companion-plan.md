---
title: "scribe recall reads each initiative's capabilities companion"
type: chore
ticket: 4
status: done
created: '2026-12-19'
spec: spec-pyforge-scribe
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-s-converted-history-passes-v7-s-rules/epic-scribe-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md
  - src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py
  - src/shared/packages/pyforge-scribe/tests/unit/test_compile.py
  - src/shared/packages/pyforge-scribe/tests/unit/scribe_ticket_tree_fixture.py
  - docs/dreams/pyforge-steward.md
---

# Plan: scribe recall reads each initiative's capabilities companion (Story 45.4, STEWRD-CAP-200)

## Intent

**Problem:** operator ruling (dm) of 2026-12-18 moved each capability line's former text (`<intent>. Success:
<success>`, and its verified sub-bullets) into `<initiative dir>/capabilities-<slug>/capabilities-<slug>.md`, under an
exact `## <PREFIX>-CAP-n` heading. The compile reads an initiative's run folders only for the kinds in
`_COMPANION_KINDS` (`compile.py:460`: brief, prd, architecture), and each of those as a pointer that never carries a
body (`SCRIBE-CAP-20`). So after the ruling a `scribe recall` of a capability's `Success:` text finds nothing: the text
lives only in a file the compile does not read. Scribe's companion is 79,457 characters, and a `kind=doc` node's text is
bounded at `_MAX_DOC_TEXT_CHARS` = 20,000 (`compile.py:165`), so one node for the whole file would hold only its first
sections.

**Approach:** read the companion as the Spec's own text, like the initiative ticket (`SCRIBE-CAP-13`: one `kind=doc`
node, body kept), and not as a pointer: a new reader beside `_initiative_ticket_node`, called from `_read_spec_surface`
for each initiative whose ticket is not closed (`status` not `done` or `dropped`). It finds each directly nested
`capabilities-*` run folder with its main file `<folder>/<folder>.md` (the layout the rewrite lanes lay), splits that
file at each exact `## <PREFIX>-CAP-n` heading, and writes one `kind=doc` node for each section: id
`doc:<companion path>#<PREFIX>-CAP-n`, title the capability id, `text` the section from its heading to the next `## `
heading (the former-text paragraph and any `verified:` sub-bullets), `citation` the companion's repo-relative path (so
scoped recall and staleness work as for the ticket index's numbered parts). The frontmatter and the introduction before
the first section are no node.

The test is written first and shown red: a fixture initiative whose companion has three sections, the third past the
first 20,000 characters, compiles to a node for each, the third holding its `Success:` clause; the fixture's marshal
initiative, which has no companion, yields none; a closed initiative's companion yields none.

## Boundaries & Constraints

**Always:** the initiative ticket's node and the pointer nodes stay as they are; every node id the compile wrote before
the Story is unchanged; a companion with no `## <PREFIX>-CAP-n` heading yields no node and no warning (a missing tree is
zero nodes, `SCRIBE-CAP-13`); the module names no v6 tracking artifact
(`test_compile_module_names_no_v6_tracking_artifact`).

**Never:** a change to a requirement line, a companion's text, an archive copy or a Dream; `_COMPANION_KINDS` gains no
`capabilities` kind (that set builds pointers, which carry no body); a change to scribe's exit codes, `contract.md` or
the CLI.

## Acceptance Criteria

The story file's nine EARS clauses
(`story-scribe-recall-reads-each-initiative-s-capabilities-companion.md`, section Requirements) are the criteria; this
plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` -- expected: exit 0

**Manual checks:**

- the new compile test, run on its own, exits 1 before the change and 0 after it (the red record is in Result).
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` exits 0 (PostgreSQL on 127.0.0.1:5433 was already
  listening; nothing is started).
- `pixi run --frozen -e pyforge-guild lint-types` exits 0.
- `pixi run --frozen -e pyforge-guild scribe graph compile` then `scribe recall "<a Success phrase of a companion>"
  --mode planning` cites a section of that companion (the real tree: what could and could not be shown is in Result).
- `uv run --no-cache _bmad/method/scripts/spec_lint.py --fail-on-findings` on the Story file exits 0.

## Result

**Start, read 2026-12-19 on branch `v7c-scribe`:** `compile.py` reads a run folder's main file as a pointer for the
three kinds in `_COMPANION_KINDS` (`compile.py:460`) and reads no `capabilities-*` folder, so `scribe graph compile`
compiled no node that cites scribe's companion (79,457 characters, 38 sections, the largest `SCRIBE-CAP-27` at 16,194
characters, under the bound of 20,000 that one doc node's text keeps). Warden's and mason's companions, on the
integration branch, are 40,625 and 63,874 characters, their largest sections 8,214 and 4,670.

**The change** (all in `compile.py`, written so that no line before `source_committed_after` moves: the compiled skill
`pyforge-scribe` 0.1.4 anchors `[AST:...compile.py:L1184]` and `test_ast_anchors_land_on_a_def_or_class` reds on a
shifted anchor):

- `_read_spec_surface` (line 611): the docstring keeps its two lines, and the one `nodes.append(node)` becomes
  `nodes.extend([node, *_capability_section_nodes(folder, repo_root)])`, so a closed initiative's companion is read
  as little as its ticket (`SCRIBE-CAP-13`).
- After `_companion_pointer_nodes` (line 1285 on): `_CAPABILITIES_KIND`, `_CAPABILITY_HEADING_RE` (an exact
  `## <PREFIX>-CAP-n` line, trailing blanks allowed), `_capability_sections` (the lines of each section, up to the next
  `## ` heading) and `_capability_section_nodes` (one `kind=doc` node for each section: id
  `doc:<companion path>#<capability id>`, title the id, text the section cut at `_MAX_DOC_TEXT_CHARS`, citation the
  companion's path).
- `_COMPANION_KINDS` is unchanged: that set builds pointers.

**Red first.** The fixture (`scribe_ticket_tree_fixture.py`) gained scribe's companion (three sections; its first two
hold 24,500 characters of filler, so the third starts past 20,000) and warden's, which reads `done`; three tests in
`test_compile.py` read it. Run at the starting `compile.py` (the change reverted by `git show HEAD:<path>`, restored
after):

`PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe pytest
src/shared/packages/pyforge-scribe/tests/unit/test_compile.py -q -p no:cacheprovider -k "capabilities_companion or
without_a_companion or closed_initiatives_companion"` -- **exit 1, 2 failed, 1 passed**:

| Test | Red before the change | After |
| --- | --- | --- |
| `test_fixture_capabilities_companion_compiles_one_doc_node_for_each_section` | failed: `assert set() == {the three section ids}` | passes |
| `test_fixture_compile_without_a_companion_writes_every_node_but_its_sections` | failed: the same set difference (the compile with and without the companion folder differs by no node) | passes |
| `test_fixture_closed_initiatives_companion_compiles_no_node` | passed (a guard: nothing is read before the change) | passes; red under mutant M1 |

Two unit tests of the reader were added with the change (their red record is the mutants): the section split, its
heading exactness and its folders (`test_capability_sections_come_from_each_direct_capabilities_run_folder_alone`), and
the cut at the doc bound (`test_a_capability_section_is_cut_at_a_doc_nodes_bound_alone`). Mutants run on the final code
(each killed, then the file restored byte for byte, `diff` empty): **M1** the hook reads a closed initiative's
companion: 2 failed (the closed test and the without-companion test); **M2** the `[:_MAX_DOC_TEXT_CHARS]` cut removed:
1 failed (the bound test); **M3** any `## ` heading starts a section: 3 failed (the section test, the without-companion
test and the heading-exactness test).

**Checks (exit codes read directly, 2026-12-19):**

| Check | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` | 0 (590 passed, 5 skipped; 585 before, five tests added) |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` | 0 (459 passed, 1 skipped; PostgreSQL on 127.0.0.1:5433 was already listening, nothing started) |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 (after `ruff format` of the two test files and one mypy narrowing in `_capability_sections`) |
| `spec_lint.py --fail-on-findings` on the Story file | 0 |
| `tickets.py trace` on scribe's initiative | exit 0, `clean: true`, 64 declared ids, none uncovered |

**The real tree.** `pixi run --frozen -e pyforge-guild scribe graph compile` on this branch compiled 1,358 nodes, 38 of
them sections of scribe's companion (none cut at the bound), and `scribe recall "In a shallow clone the same rule judges
the change under test and the shrink rule is not applied" --mode planning --scope scribe` answered with the
`## SCRIBE-CAP-35` section (a section 35 of 38, past the 60,000th character), source `capabilities-pyforge-scribe.md`.
Warden's companion is not on this branch (it is on the integration branch): this branch's code was run on a scratch
mini-repo that holds only a read-only copy of the integration branch's warden initiative folder
(`scribe-2/warden_recall.py`): 29 `WARDEN-CAP-n` section nodes, and a recall of "zero prompts in any mode, including
local workstation mode, where --bypass still takes its reason inline" (a `WARDEN-CAP-1` Success phrase) answered with
`capabilities-pyforge-warden.md#WARDEN-CAP-1`. Not shown: a recall in the integration worktree itself, whose graph
this Story does not write.

**Follow-up on the same Story, in Story 45.3's docs commit:** `compile.py`'s module docstring now names the capability sections (line-neutral, so
the anchor `compile.py:L1184` holds), the package README and the two pages that say what the compile reads were corrected, and the memory lifecycle
page's `verified:` date moved to 2026-12-19, because this Story's change to `compile.py` had made `docs-currency-check` red it. Story 45.3's `prove-rows` run
found a second effect: while this Story's commit is not on `origin/main`, no `fixed:` row whose fix touches `compile.py` can pass `--per-hunk` (rule 6, `prove_row.py:1580`);
`DW-scribe-44-12-4` is held for that reason.

**For the lead (not this Story's):** (1) `compile.py` is governed by two surfaces, so `spec-surface-check` reads
`drift: fail` for `scribe/pyforge-scribe` (`compile.py`, `test_compile.py`, `scribe_ticket_tree_fixture.py`) and
`marshal/pyforge-core` (`compile.py`): each needs a `Surface reconcile` line on its initiative's memlog and a scoped
stamp, which this lane does not write. (2) `SCRIBE-CAP-13`'s line names the initiative ticket and not its companion;
whether it gains the companion goes through `bmad-agent-po` (see the story file's Notes).

**Review revision (2026-12-19, the separate review's CHANGES).** The plan's `type` moves from `feature` to `chore`: a `type: feature` plan with no `flag:` block or
`flag-exempt:` value reds `flag_gate_check`, and the Story adds no behaviour behind a flag: recall finds what it found before ruling (dm) moved the capability text into the companion (the lead's call).
Review lows left as they are: L2 (a `## ` line in a fenced block, or a duplicated heading, in a companion; none occurs in the four real companions) and L3 (`SCRIBE-CAP-13`'s wording, the open question above).

