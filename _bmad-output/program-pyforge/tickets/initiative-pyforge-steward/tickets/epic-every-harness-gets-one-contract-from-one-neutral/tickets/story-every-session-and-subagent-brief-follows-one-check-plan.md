---
title: "168.3: every session and subagent brief follows one checked-in template"
type: feature
ticket: 3
created: '2026-12-19'
status: done
story: 168-3-every-session-and-subagent-brief-follows-one-checked-in
spec: spec-pyforge-steward
difficulty: 'easy'
flag-exempt: docs-only   # a brief template, one AGENTS.md Policy line and the meta-test that holds the template's clauses; no runtime path (roster list)
surface: ["docs/reference/agent-brief-template.md", "AGENTS.md", "src/shared/packages/pyforge-steward/tests/meta/test_agent_brief_template.py", "docs/map.yaml", "docs/MAP.md", "docs-site/**", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md
  - AGENTS.md
  - .agents/memory/MEMORY.md
  - .agents/memory/feedback/parallel-mint-agents-brief.md
  - src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py
warnings: []
---

<intent-contract>

## Intent

**Problem:** On 2026-12-19 two side sessions minted the same doctor capability id, the lead put to the operator a question a session had already asked, and a session that another session had started duplicated a Story the lead was building. The rules each broke lived in the lead's briefs and private notes; the one team record near them, `parallel-mint-agents-brief`, covers capability and Epic numbers for chain-minting agents only. `mcp__*` tools pass the session hook by, since its matchers are the shell, the file tools and three submission tools. AGENTS.md's Policy says nothing of outside services or of starting another AI harness.

**Approach:** Operator ruling 2026-12-19 (ek), principle P5, and (er). A reference page, `docs/reference/agent-brief-template.md`, holds the template: each required clause is a short headed section with a stable marker the meta-test reads. The clauses: the ids the agent may mint, pre-assigned as exact ranges, and no other; no further session; a subagent uses the shell and the file tools only, never an `mcp__*` tool; a session puts its own blocking questions to the operator and never asks through the lead; the lead never re-asks a question a session has put, never relays a session's answer as a ruling, and checks the linked sessions before acting on a blocker; each agent's own scratch folder; nothing to an outside service and no other harness without the operator's ask; the hand-back. Each clause links the team-memory record scribe Story 46.1 promotes for it (hub `orchestration`). A steward meta-test, `test_agent_brief_template.py`, fails when a clause marker or a cited record is missing. AGENTS.md's Policy gains one line for ruling (er), within the 16,384-byte budget the parity test holds.

Ledger key: `168-3-every-session-and-subagent-brief-follows-one-checked-in`. Type / Effort / Deps: feature / easy / scribe Story 46.1. Lane group: mechanize.

### Living CAP citations

- STEWRD-CAP-204 (this Story builds it).
- SCRIBE-CAP-39 (the coordination records the template cites are promoted by scribe Story 46.1).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged tree; record the command and its exit code in the plan's Result.
- Read every verdict from its exit code, never through a pipe.
- Work in the Story's own worktree; commit with `git -C <worktree> commit`, a plain-English subject and no attribution line.
- Keep AGENTS.md within 16,384 bytes and 199 lines; the (er) line states the rule and points nowhere else.

**Never:**
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight` while another runs on the machine, or `tickets.py mark ... built|done`.
- Never write a home-directory path, or the name of a file in an agent's private memory, into a repository file.
- Never edit a dated Dream entry, a memlog line already written, or a plan at `done`.
- Never restate a rule in the template that a team record or AGENTS.md states; link it (point, don't copy).
- Never edit the `bmad:context` or SKF blocks of AGENTS.md.

## Acceptance Criteria

1. `docs/reference/agent-brief-template.md` holds each required clause under its marker; `test_agent_brief_template.py` fails on a copy with any one clause removed (one parametrized case per clause, shown failing before the template exists) and passes on the tree.
2. Every team-memory record the template links exists; the meta-test resolves each link.
3. AGENTS.md's Policy holds one line stating ruling (er); `wc -c < AGENTS.md` prints at most 16384 and `test_instruction_surface_parity.py` passes.
4. The page has the docs frontmatter (`sources:`, `verified:`) and its `docs/map.yaml` row; `docs-currency-check` and `governance-currency` exit 0.
5. Steward's live suite exits 0.
6. STEWRD-CAP-204's row in `pyforge-steward/oracle-map.md` names the modules and tests that realize it, replacing the `none` row minted with this Story, or keeps `none` with its reason in Notes; `test_oracle_map.py` passes.
7. STEWRD-CAP-204's capability-ledger row is written by `pyforge steward cutover plan --append`, and its id-map row by the id-map script's `--append-row` once that writer is on the integration branch; `capability-ledger-check` exits 0 with no warning for STEWRD-CAP-204.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_agent_brief_template.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild docs-currency-check` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild governance-currency` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` -- expected: exit 0

**Manual checks:**
- `spec-surface-check` exits 0 after the scoped stamps of the initiatives whose surface AGENTS.md is in.

## Result

Built 2026-12-19 on `sr-168-3-brief`, cut from the integration branch `shared-rules-2026-12-19` at `7a1acda36b`. Each verdict is read from its exit code, the
logs kept in the build's scratch folder. The status is `in-review`; the reviewer and the lead own what follows.

**What changed.**

- `docs/reference/agent-brief-template.md` is the template: eleven `## ` sections, one per clause (ids you may mint, no further sessions, no MCP tools, the
  session's own questions, what the lead does across sessions, the scratch folder, outside services and other harnesses, outward submission, deferral resolution
  lines, tests, the hand-back). Each holds the plain words a brief says, as a quotation to paste, and links the team-memory record that holds the rule and its reason
  (hub `orchestration`; the hub itself is linked at the top); none restates a record. The page has its `docs/map.yaml` row (`docs/MAP.md` re-rendered by
  `docs-map-render`) and the docs frontmatter.
- `tests/meta/test_agent_brief_template.py` (a live-tree module) holds the clause table and fails on a copy of the page that lacks any one heading, any token a clause must
  say, any record link a clause must hold, or a link that does not resolve; it reads AGENTS.md's Policy and fails on a Policy with no bullet, or two, stating ruling (er);
  and it checks the roster still holds the two `session_denials` rows the outward-submission clause names.
- AGENTS.md's Policy gains one line for ruling (er): "Nothing about this repo goes to an outside service, and no other AI harness or model session starts, without the
  operator's explicit ask." It is 15,842 bytes and 184 lines (the cap is 16,384 and 199), 542 bytes spare. The line points nowhere (the ruling's rule).
- `.github/workflows/pyforge-station-tests.yml`: the page joins `steward_live_paths`, because the new live-tree test reads it (the trigger map names a read it does not find
  there). The test resolves a link by joining it to the page's folder as a string, so it derives the file as a read, not `docs/reference` as a directory.
- `docs/reference/agents-md-on-trigger.md`: its source AGENTS.md moved, so it was re-verified by reading it. Its Policy detail lists every Policy line in full, so the (er)
  line was missing there; the bullet is added and `verified:` is today.
- `oracle-map.md`: STEWRD-CAP-204's `none` row now names the one test module (`live-tree`).

**Judgment calls the reviewer should check.**

1. The "Outward submission" clause has no team-memory record to link: no record states the `dry_run` rule. It points at the two roster rows (`outward-package-submission`,
   `outward-mcp-submission`), which the test checks exist, and says why a red run counts. A record for it is for scribe's hub to capture; this Story mints none.
2. The links to team-memory records are relative paths under `.claude/memory/`. Scribe Story 46.5 moves that folder; its lane re-points this page, and the test goes red on a link
   that does not resolve until it does.
3. The clause for the lead's rules is the one section that is not a quotation for a brief; it cites the three records and says so.
4. AGENTS.md's Read-on-trigger table names no row for the template (the plan's AC3 asks for the Policy line only). A row would cost about 110 bytes; whether to add one is the lead's.

**AC by AC.**

1. `test_agent_brief_template.py`, one parametrized case per clause (`test_the_tree_template_holds_the_clause`, `test_a_template_without_the_clause_reds`), plus one per record link and
   per token. Red first, against the tree before the template and the line existed: `PYTHONPATH=src/shared/packages/pyforge-steward/src:scripts pixi run --frozen -e pyforge-steward python -m
   pytest src/shared/packages/pyforge-steward/tests/meta/test_agent_brief_template.py -q -p no:cacheprovider`, 52 failed and 2 passed (the roster test and the positive control), exit 1,
   each failure the missing page (`FileNotFoundError`) or the missing Policy line. Green with the page and the line: 54 passed, exit 0.
2. The same module resolves every relative link of the page, and the 13 record links, to a file.
3. `wc -c < AGENTS.md` prints 15842; `test_instruction_surface_parity.py` (`-e pyforge-scribe`) 265 passed, exit 0; `test_agents_md_policy_holds_the_er_line` is in the module above.
4. `docs-currency-check` and `governance-currency`: see the note under the table. The page is stamped (`sources:` four, `verified: 2026-12-19`) and has its map row.
5. Steward's two suites, exit 0 (below).
6. The CAP-204 row names `meta/test_agent_brief_template.py` as `live-tree`. Red first: `test_oracle_map.py` with the old `none` row, 1 failed, exit 1 (`meta/test_agent_brief_template.py is named by no row
   of oracle-map.md`); green with the new row, 15 passed, exit 0.
7. Left for the lead, as the brief says: the capability-ledger row by `pyforge steward cutover plan --append` and the id-map row by the id-map script's `--append-row`. `test_capability_ledger_live.py`
   passes on this branch, which already carries the fourteen rows.

**The gates (final tree).**

| Command | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-steward pyforge-steward-test` | 0 (2983 passed, 3 skipped; the concurrency segment 33 passed) |
| `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` | 0 (2492 passed, 4 skipped; the serial segment 75 passed) |
| `pixi run --frozen -e pyforge-steward python -m pytest .../tests/meta/test_station_tests_trigger_map.py -q` | 0 (69 passed; it first failed, 1 failed, on `docs/reference` read from the new test, until the test stopped deriving the directory and the workflow listed the file) |
| `pixi run --frozen -e pyforge-scribe python -m pytest .../tests/meta/test_instruction_surface_parity.py -q` | 0 (265 passed) |
| `pixi run --frozen -e pyforge-scribe python -m pytest .../tests/meta/test_spec_not_behind_memlog.py -q` | 0 (34 passed) |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-guild spec-surface-check` | 0 (after one scoped stamp, `steward/pyforge-steward`, accepting the new test file) |
| `pixi run --frozen -e pyforge-guild memlog-fidelity-check` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources ticket-trace --fail-unevaluable` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources spec-lint --fail-unevaluable` | 0 |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 2 on the lane base's own findings, 0 with the integration branch's two repaired pages (see below) |
| `pixi run --frozen -e pyforge-guild governance-currency` | 1 on the lane base's own finding, 0 with the integration branch's repaired runbook (see below) |

The two currency gates fail on this branch only for findings the lane base already holds and the integration branch has since repaired: `docs/how-to/pixi-tasks.md` (a generated line that
`mason-cfe-surface-check`'s description changed), `docs/reference/agent-instruction-notes.md` (one dead reference) and the marshal sync runbook's `.claude/tools` reference. This lane
leaves those three files alone so that its merge does not conflict with the repairs. Proof that nothing else is red: with the integration branch's copies of those three files put into the
working tree, `docs-currency-check` and `governance-currency` each exit 0 and name nothing of this Story's; the copies were then removed. Before this Story's edit of
`docs/reference/agents-md-on-trigger.md` the check also flagged that page (one stale source), the finding this Story fixed.

`pyforge steward cutover plan --check` was not run: it fails on the fourteen new capabilities until the lead's rows land (on this branch, which carries them, the live ledger test passes).

### Review round (2026-12-19)

The independent review returned CHANGES (one high, two medium, five low). Each item below is one commit; the test came first and failed on the page or tree it names, and the
logs are in the build's scratch folder.

- **H1, the page's links out of `docs/` broke `docs-site-validate-links`.** The page now cites each team-memory record, the hub and AGENTS.md as a backticked repo-root path, as every
  other docs page does, and keeps real links for `docs/` pages only (the burn-down how-to, the roster). The meta-test reads the records from those tokens and fails a link that leaves
  `docs/` (`test_the_tree_template_links_nothing_outside_docs`, `test_a_link_that_leaves_docs_reds`). Red: 16 failed, 45 passed, exit 1; green: 61 passed. `pixi run --frozen --skip-deps -e site
  docs-site-validate-links` exit 0 ("All links valid", 164 files), and `pixi run --frozen -e site pages-check` exit 0 (it ran `npm ci` and the build).
- **M1, the id recipe skipped unpushed branches.** The `git branch -r` recipe is gone; the clause says "every open branch, local and remote", points at the first cited record for the command and
  at doctor Story 86.1's check. The phrase and the story are pinned as clause tokens, and `test_the_template_gives_no_weaker_recipe_than_its_record` fails on `git branch -r`. Red: 4 failed;
  green: 93 passed.
- **M2, the meta-test pinned headings and links, not words.** Each clause now has `quoted` words that must sit in its pasted blockquote (and `tokens` anywhere in its section); the lead's clause
  pins "never re-asks", "never relays" and "linked sessions"; `er_line_problems` requires "without the operator's explicit ask". The review's probes p4 to p8 are permanent tests, red first against the
  tree of the earlier round: a quotation replaced by filler (`test_a_quotation_replaced_by_filler_reds`, 10 clauses, p4, p5, p7), the lead's rules inverted (`test_the_leads_rules_inverted_reds`, p6,
  which first passed vacuously until it asserted the lead's tokens exist) and a Policy line that keeps the words and flips the rule (`test_a_policy_line_that_inverts_the_er_rule_reds`, p8).
  Red: 11 failed, 62 passed; green: 91 passed.
- **L1, the outward-submission clause generalised the roster row.** The rule is captured first as a team record under hub `orchestration`
  (`.claude/memory/feedback/never-run-an-outward-submission-tool-for-real-a-run-meant-to.md`, with the `Enforcement: hook` line in its text, since this base's `scribe capture` has no
  `--enforcement` flag; `test_team_memory_currency.py` and `test_team_memory_index.py` pass). The clause now says never run one for real, a red run included, use the tool's sanctioned dry form where it
  has one, and hand the operator the call; the roster rows name each tool's dry form; the record is cited. Red: 3 failed; green: 95 passed.
- **L2, the MCP reason held only for a subagent.** The quotation starts "Subagent:", and a sentence says a session's brief states which MCP tools it may call. Red: 3 failed; green: 94 passed.
- **L4, the beyond-plan clauses.** Outward submission, deferral resolution lines and tests are each labelled "When it applies", the intro says to leave one out of a brief it does not apply to, the header
  names (ep), and the burn-down how-to is the one link for (ep) (the preflight record is no longer cited there). Red: 5 failed; green: 99 passed.
- **L5, the CI path filter.** `.claude/memory/feedback` and `.claude/memory/hubs` join `steward_live_paths`; the trigger-map test accepts them. Red first:
  `test_the_steward_live_job_fires_on_each_folder_the_template_cites_records_from` fails on the workflow without them (1 failed, 100 passed); green: 101 passed.
- **The Read-on-trigger row, by another door.** The row was tried and cannot stand: with it, `test_agents_md_points_once_at_the_on_trigger_index` fails ("the Read-on-trigger table has 11 rows, not 9 kept
  plus one pointer"), the shape rulings D6, D32, D48 and D52 give the table (nine kept rows beside one pointer). AGENTS.md's `## Where things are` now carries the same pointer ("Briefing, starting or
  coordinating a session or subagent: `docs/reference/agent-brief-template.md`", 15,944 bytes and 185 lines, 440 bytes spare), and the on-trigger page's `## Where things are` and index row carry it too.
  Red first: `test_where_things_are_points_at_the_template`, 2 failed; green: 104 passed. The on-trigger page joins `steward_live_paths` because the test reads it (the trigger map named it). Moving the
  pointer into the table is an operator decision on those rulings; it is not made here.
- **L3 left for the lead**, who re-stamps at merge. This round's one scoped stamp (`steward/pyforge-steward`) accepts only `test_agent_brief_template.py`, and its memlog line names only that path.

Round-2 gates, final tree: see the table in the hand-back; every verdict is read from its exit code.
