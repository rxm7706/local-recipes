---
title: "167.1: a capability minted after the fold gets its id-map row"
type: chore
ticket: 1
created: '2026-12-19'
status: done
story: 167-1-a-capability-minted-after-the-fold-gets-its-id-map-row
spec: spec-pyforge-steward
difficulty: 'medium'
flag-exempt: planning-ledger-only   # a mode of the fold script that writes the capability id map, a planning ledger, and nothing else; no runtime path a flag could switch (roster list)
surface: ["scripts/bmad_v7_fold.py", "src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py", "docs/foundry/capability-id-map.yaml", "docs/foundry/capability-ledger.yaml", "docs/how-to/one-chain-station-ops.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-fold-script-writes-a-new-capability-s-id-map/epic-the-fold-script-writes-a-new-capability-s-id-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-fold-script-writes-a-new-capability-s-id-map/tickets/tickets.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-fold-script-writes-a-new-capability-s-id-map/tickets/story-a-capability-minted-after-the-fold-gets-its-id-map-row-plan.md", "docs/governance/bmad-v7-conversion-judgments.toml", "docs/reference/roadmap.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md"]
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - scripts/bmad_v7_fold.py
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py
  - .claude/hooks/pre-shell.py
warnings: []
---

<intent-contract>

## Intent

**Problem:** `docs/foundry/capability-id-map.yaml` has one row per capability, and its one writer is `write_map` in
`scripts/bmad_v7_fold.py`, which `run()` calls after folding a Spec folder still present under an initiative (and
`scripts/bmad_v7_fold_guild.py` after the guild fold). Every station's Specs are folded, so a run says "nothing to
fold"; `--repair` rewrites citations and markers, never rows; `pyforge steward cutover plan` writes the capability
ledger, never the map. A capability minted after the fold therefore has no row, steward's `cutover plan --check`
reports it `unmapped-capability`, and the session hook refuses a hand edit of the map, naming the fold script as its
writer. Doctor's two capabilities minted after the fold needed this writer for their rows: chain-completeness reading
an initiative's `Parked:` and `Dropped:` lines (DOCTOR-CAP-108), and the exemption of verbatim folded Dream text from
status-body-consistency (DOCTOR-CAP-109). Their Stories merged into this branch and the writer has run for both (Result).

**Approach:** operator ruling 2026-12-19 (ej), 'Build a row writer (Recommended)', on the steward Dream's entry of that
day. A new mode of the fold script, `--append-row <PREFIX>-CAP-<n>` (repeatable), reads each id's capability line,
`- <PREFIX>-CAP-<n>: <text>`, under `## Requirements` of the initiative ticket the prefix table names for its prefix
(`load_table`, `by_prefix`, `split_fm`, `requirement_lines_any`), builds the row as `map_rows` builds the fold's rows
(`cited_as` from the table's `cited_by`, `ledger` from its `ledger_prefix`, the handle the line's text with its status
marker taken out, the marker `status_marker` reads or `(ready <today>)`, the provenance `""`, since no Spec absorbed
a capability minted after the fold), inserts it after the last row of its prefix, and writes the whole map through `write_map`,
which round-trips the tracked map byte for byte, so the file changes by the new row only. It checks every id before it
writes and refuses, map unchanged and exit 1, an id that has a row, an id whose line its ticket does not hold, an id
not of the form `<PREFIX>-CAP-<n>` and a prefix the table lacks. The mode is explicit, one id at a time, rather than
"every line with no row": a typo'd id on a ticket then mints no row silently, and each refusal names the id it judged.

Ledger key: `167-1-a-capability-minted-after-the-fold-gets-its-id-map-row`. Type / Effort / Deps: chore / medium /
none. Flag: exempt, `planning-ledger-only` (the mode writes a planning ledger; no runtime path).

### Living CAP citations

STEWRD-CAP-201 (a capability minted after the fold keeps an id that resolves; this Story builds it), beside
STEWRD-CAP-195 (every capability keeps an id that resolves through the fold).

## Boundaries & Constraints

**Always:**
- Write each new test first and run it red against the unchanged script; record the command and its exit code here.
- Read every verdict from its exit code, never through a pipe.
- Write the map only through the fold script; STEWRD-CAP-201's own row comes from the mode this Story adds.

**Never:**
- Never hand-edit `docs/foundry/capability-id-map.yaml`, an archive copy, a dated Dream entry or another plan's status.
- Never flip a `blocked` key of the capability ledger.
- Never run a bare `spec_surface_check.py --write-baseline`, a full `pr-preflight`, or `tickets.py mark ... built|done`.

## Acceptance Criteria

1. `python scripts/bmad_v7_fold.py --root . --append-row <PREFIX>-CAP-<n>` appends one row for a capability line of
   the prefix's initiative ticket that has no row, after the last row of its prefix, in the fold's row form; every
   other byte of the map is unchanged.
2. Each refusal (an id with a row, an id with no line, an id of another form, a prefix the table lacks) exits 1 with
   the reason on stderr, and the map is byte-identical to before.
3. STEWRD-CAP-201's row in the tracked map is the one the mode writes.
4. STEWRD-CAP-201 has a capability-ledger row, written by `pyforge steward cutover plan --append`, and
   `pyforge steward cutover plan --check` and `capability-ledger-check` exit 0.
5. The how-to that tells how a new capability lands names the writer.
6. Steward's two suites exit 0.

</intent-contract>

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-steward pyforge steward cutover plan --check` -- expected: exit 0

**Manual checks:**
- `pixi run --frozen -e pyforge-guild capability-ledger-check`, `spec-surface-check`, `docs-currency-check`,
  `memlog-fidelity-check`, `deferred-work-check`, `lint-types` and `detectors-ci` each exit 0.
- `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources ticket-trace --fail-unevaluable` and
  `... spec-lint --fail-unevaluable` exit 0.
- `git diff` of the map from before the writer ran shows the one STEWRD-CAP-201 row and nothing else.

## Result

Built 2026-12-19 on branch `id-map-row-writer-2026-12-19` (cut from `origin/main` `be640d0003`); handed to review at
`in-review`. `built` and `done` are the lead's.

**The mode.** `--append-row <PREFIX>-CAP-<n>`, repeatable, alone: `--append-new` (every line with no row) was not
built, because an explicit id keeps a typo'd line from minting a row silently and lets each refusal name the id it
judged. `--append-row` with `--check`, `--repair` or `--station` is a usage error (exit 2).

**Test first.** Ten new cases in `src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py`, committed
alone in `057a299d02` and run against the unchanged script:
`pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_bmad_v7_fold.py -q -k "append_row or appended_row or one_refused_id"`
exited 1, `10 failed, 74 deselected`: in every case the script exited 2 on `unrecognized arguments: --append-row`,
where a case wants 0 (a row written), 1 (a refusal) or 2 with `--append-row: not allowed with` (a usage error). After `e22f0eb7ea` the same command exited 0, `10 passed`; the two fold test files
whole exit 0, `105 passed`. The fold judgments' `line` numbers in `docs/governance/bmad-v7-conversion-judgments.toml`
moved with the script (the judgments test holds them).

**STEWRD-CAP-201's own row** (`e779705987`): `pixi run --frozen -e pyforge-steward python scripts/bmad_v7_fold.py
--root . --append-row STEWRD-CAP-201` exited 0; `git diff` of the map shows the one nine-line row after
STEWRD-CAP-200 and nothing else. A rerun exited 1, `refused: STEWRD-CAP-201 already has a row in
docs/foundry/capability-id-map.yaml`, the map byte-identical.

**Ledger** (`524b7d3246`): `pyforge steward cutover plan --append` exited 0, `1 added` (`defaulted-row
STEWRD-CAP-201`); its mode set to `B-only` with a note, like STEWRD-CAP-195 (the lead's reading), and its `state` and
`defaulted` dropped. No `blocked` key moved.

**Exit codes on the final tree** (all from WT's root, `--frozen`):

| Command | Exit |
| --- | --- |
| `-e pyforge-steward pyforge-steward-test` | 0 (2974 passed, 3 skipped; 33 passed) |
| `-e pyforge-steward pyforge-steward-live-test` | 0 (2430 passed, 4 skipped; 75 passed) |
| `-e pyforge-steward pyforge steward cutover plan --check` | 0 (0 findings, 73 warnings, as on `be640d0003`) |
| `-e pyforge-guild lint-types` | 0 |
| `-e pyforge-guild spec-surface-check` | 0 (after the two scoped stamps of `d7e967d17f`) |
| `-e pyforge-guild docs-currency-check` | 0 |
| `-e pyforge-guild memlog-fidelity-check` | 0 |
| `-e pyforge-guild capability-ledger-check` | 0 (970 rows) |
| `-e pyforge-guild deferred-work-check` | 0 |
| `-e pyforge-guild detectors-ci` | 0 (chain-completeness advisory, 3 findings on marshal and the guild, none steward's) |
| `-e pyforge-guild python -m pyforge.doctor.sources ticket-trace --fail-unevaluable` | 0 |
| `-e pyforge-guild python -m pyforge.doctor.sources spec-lint --fail-unevaluable` | 0 |
| `-e pyforge-scribe python -m pytest .../tests/meta/test_spec_not_behind_memlog.py -q` | 0 (34 passed) |
| `-e pyforge-guild python scripts/bmad_tea_playwright.py --all --check` | 0 |

**What the live gates asked for.** `test_oracle_map.py` wanted STEWRD-CAP-201's row in `oracle-map.md`;
`tea_playwright_check` wanted Story 167.1 in `test-architecture.md` (regenerated); `docs-currency-check` wanted the
roadmap regenerated; `ad_citation_check` refused doctor's two waiting capabilities cited by ids no line on this branch
defines, so they are named by what they do. Scribe's behind-its-memlog test refused a companion-only correction
entry this branch had appended (no requirement line followed it); `248ae566b8` drops it, so against `main` the memlog
gains only the minting decision and the surface reconcile line.

**After the doctor Stories merged.** The ids of those two capabilities, DOCTOR-CAP-108 and DOCTOR-CAP-109, are on this
branch now, and the writer ran for them (`3d9f1d5542`: `--append-row DOCTOR-CAP-108 --append-row DOCTOR-CAP-109`, their
rows after `DOCTOR-CAP-107`, nothing else in the map changed). So they no longer wait on this Story; the statements above
that say so, and that their ids are not on this branch, read as the branch stood before the merge.
