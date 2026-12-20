---
title: "83.15: The flag inventory joins capabilities through the initiative ticket's requirement lines, entry `covers` and plan `surface`"
type: fix
ticket: 15
created: '2026-12-17'
status: done
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/flag_inventory.py", "tests/scripts/test_flag_inventory.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_caller_reach.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py", "docs/governance/flag-inventory/pyforge-atlas.md", "docs/governance/flag-inventory/pyforge-doctor.md", "docs/governance/flag-inventory/pyforge-herald.md", "docs/governance/flag-inventory/pyforge-marshal.md", "docs/governance/flag-inventory/pyforge-mason.md", "docs/governance/flag-inventory/pyforge-scribe.md", "docs/governance/flag-inventory/pyforge-steward.md", "docs/governance/flag-inventory/pyforge-warden.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/tickets.toml
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - docs/foundry/capability-id-map.yaml
  - scripts/flag_gate_check.py
warnings:
  - >-
    The covers join is narrower than the v6 text join it replaces, so the reports' counts moved a long way, and the
    unflagged runtime count each Smith mints against rose for four stations (see Result). The lead reads the counts
    before resolving DW-doctor-83-6 on them.
deferred:
  - summary: >-
      board keeps two v6 citation parsers no caller reaches: `_cited_cap_ids_by_spec` and
      `_spec_slug_anchor_pattern` (with `_expand_cap_token` and `_CAP_CITATION_RE`, which only they and one test
      reach). They had no caller before this Story; they are not this join's.
    evidence: >-
      `git grep -n _cited_cap_ids_by_spec` over `src/` and `scripts/` names only its definition in
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py`.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:183
    severity: low
  - summary: >-
      capability_effect keeps a `SPEC.md` reader no source reaches: `parse_spec_capability_verified_rows` with
      `_parse_spec_frontmatter_status`, `_capabilities_section_body` and `_parse_cap_blocks`; only its own tests call
      it since doctor Story 83.3 moved the verified-line read to the initiative ticket.
    evidence: >-
      `git grep -n parse_spec_capability_verified_rows` names its definition in
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py` and five calls in
      `src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py`.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:191
    severity: low
  - summary: >-
      The prefixes of the unifying-strategy Spec's `pap` and `daf` id spaces (PLTFRM, ACCEL) read under their prefix,
      not under a Spec slug, in the steward report and in caller reach's findings: `_prefix_specs` keeps the prefix
      table's `CAP`-space rows only.
    evidence: >-
      `docs/governance/flag-inventory/pyforge-steward.md` holds `### ACCEL (in-progress)` and `### PLTFRM
      (in-progress)`; `docs/foundry/capability-id-map.yaml` gives both to `pyforge-unifying-strategy` with `space:
      "daf"` and `"pap"`.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py:216
    severity: low
---

# 83.15: The flag inventory joins capabilities through the initiative ticket's requirement lines, entry `covers` and plan `surface`

## Intent

`scripts/flag_inventory.py` joined each station's capabilities over the v6 planning folder: open Specs from the
`spec-*/SPEC.md` folders of the initiative (which the fold removed), citing stories from `epics.md` through
`board._canonical_epics` and `capability_effect._story_surface_citations_by_cap`, and surface paths through the v6
planning-root branch of `capability_effect._resolve_surface_paths`. On the converted tree every report read 0 open
Specs and 0 rows, and the retired-path guard's baseline kept six rows for that join. The inventory now reads Doctor's
one capability join over the ticket tree, the one caller reach reads. The Story covers DOCTOR-CAP-104 (the one store
adapter; no text change).

## Boundaries & Constraints

- The join is Doctor's (`capability_effect._initiative_capabilities`), loaded through the inventory's one seam
  (`JOIN_NAMES`, now eight names of one module); the script still imports no `pyforge` module itself.
- `spec-feature-flag-governance` (guild-owned) moves no text; no capability text moves.
- The two smoke-feed baseline rows (`sources/factory.py`, `scripts/bmad_drift_check.py`) stay: an open operator
  question. Story 83.12's plan is not touched.
- How a prefix's status is read (this Story's to decide): the folded Specs keep no status of their own, so every Spec
  of an initiative takes the initiative ticket's `status`; a ticket whose status is one of the roster's
  `spec_statuses_ended_acts` holds no open Spec.

## Acceptance Criteria

- Given a kit-built store, when a `done` entry covers a capability with a plan `surface` naming a CLI verb module,
  then its row reads `runtime`.
- Given one covered only by entries short of `done`, then it reads `unresolved` and names how many citing stories have
  not landed; one no entry covers reads `unresolved`; a surface of documents only reads `planning`.
- The baseline's `offenders` holds 2 rows, none for `scripts/flag_inventory.py`, `sources/board.py` or
  `sources/capability_effect.py`.
- `python scripts/flag_inventory.py` exits 0 on the branch, every report reads `Open Specs read` above 0, and a second
  run is byte-identical.

## Binding

- Open Specs: the prefixes of the ticket's requirement lines `- <PREFIX>-CAP-<n>:`, each named by
  `capability_effect._prefix_specs` (the id map's `CAP`-space slug, else the prefix), with the ticket's `status`. Rows
  are the prefixed ids (`| ATLAS-CAP-1 |`); blocks sort by slug, rows by number.
- Citing stories: the entries whose `covers` names the prefixed id (an id named twice in one entry is one citation),
  each with `_entry_surface` (plan `surface`, else story file `surface`, else the description's `**Surface:**`) and
  its status; landed means `done`. Surface fragments resolve against the root, the package and the initiative folder.
- Flag column: a flagged story's text, and an exempt retrofit story's `Parent:` line, cite prefixed ids
  (`capability_effect._prefixed_caps_cited`: a bare id, `P-CAP-a..b`, `P-CAP-a..P-CAP-b`, `P-CAP-a/b`).
- Removed, with their tests: `capability_effect._caps_cited_on_spec_line`, `_caps_attributed_on_line`,
  `_iter_epics_story_citations`, `_story_surface_by_cap`, `_story_surface_citations_by_cap`,
  `_parent_caps_for_slug`, `_iter_story_spec_citations`, `_join_story_spec_surfaces`, the v6 planning-root branch of
  `_resolve_surface_paths`; `board._canonical_epics`, `board._parse_declared_cap_ids` (an inventory join name no
  other caller reached) and board's frontmatter reader that only `_canonical_epics` reached (`_frontmatter`,
  `_frontmatter_from_text`, `_continuation_scalar`, `_scalar`); the inventory's `landed_stories`, `open_spec_files`
  and `spec_folder_names`.
- Caller reach reads the same join; its findings are unchanged (the last covering entry's surface).

## Verification

- `python -m pytest tests/scripts/test_flag_inventory.py -q` (guild env, lane sources): 94 passed.
- `python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect*.py
  .../test_live_sources_capability_effect_caller_reach.py .../test_sources_board*.py
  .../meta/test_no_source_reads_a_retired_planning_path.py -q` (doctor env): 130 passed.
- `python src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py --root .`
  exits 0 against a 2-row baseline.
- `python scripts/flag_inventory.py` exits 0, twice, byte-identical.
- `python scripts/cap_citation_check.py` and `python scripts/v6_planning_path_check.py` exit 0 (review loop 1).

## Result

Red first, on the start tree `6211c987f1` with the new tests copied in (logs under
`~/.cache/pyforge-wave2-work/w3-doctor-b/`): `red-83-15-flag-inventory.log` (15 of the new and rewritten inventory
tests fail; the byte-identical test passes there too, since both runs were empty), `red-83-15-doctor-join.log` (9 of
the join's unit tests fail; `_parent_text`'s pin passes, the function is kept), `red-83-15-guard-baseline.log` (the
guard names the eleven constants of the six rows against the new baseline).

DW-doctor-83-12 closes: its six baseline rows left. DW-doctor-83-6 (every capability unresolved on the converted
tree) is satisfied by this regeneration. Each station's unresolved rows, of all rows, in the reports checked in at
`9b91f692e41e` (v6), at the start of this Story (converted tree, old script) and after:

| Station | v6 | start | after | Unflagged runtime v6 → after |
|---|---|---|---|---|
| atlas | 42 / 73 | 0 / 0 | 47 / 73 | 5 → 5 |
| doctor | 16 / 101 | 0 / 0 | 72 / 107 | 1 → 2 |
| herald | 18 / 67 | 0 / 0 | 35 / 67 | 5 → 13 |
| marshal | 218 / 326 | 0 / 0 | 256 / 337 | 3 → 44 |
| mason | 0 / 37 | 0 / 0 | 26 / 37 | 5 → 5 |
| scribe | 2 / 37 | 0 / 0 | 20 / 38 | 5 → 9 |
| steward | 77 / 229 | 0 / 0 | 181 / 251 | 13 → 15 |
| warden | 18 / 29 | 0 / 0 | 19 / 29 | 1 → 0 |

939 rows in all (the eight tickets' 939 capability lines). Of the unresolved rows after, most read "no entry's
`covers` names this CAP" (the v6 join cited a capability by any line of a story naming the Spec) or "the citing story
carries no `Surface:` line" (a `done` covering entry whose plan holds no `surface` and whose description no
`**Surface:**` field). The unflagged runtime count rose where a wide chore covering a capability lists CLI modules in
its plan's `surface`; flagged rows still join their keys (marshal 48 → 49).

### Reviews and `done`, 2026-12-17 (the lead session)

- Two rounds by one separate session (operator ruling (bx)), with Story 83.17 of the same lane. The full review: SEND
  BACK on two mechanical scripts-lane reds the Story caused (ten stale rows of `scripts/v6_planning_path_baseline.toml`,
  and nine findings of `cap_citation_check.py` from a pre-move capability form in the report template and the
  retired-path baseline's `about`); the join itself right. The narrow re-review of the fixes: PASS, both findings
  cleared and the two test gaps it found pinned. As the reviewers measured: an independent re-derivation of all 939
  rows of the eight reports, 0 mismatches, the flag column and the 16 exempt rows included; 14 mutants, 12 killed and
  the 2 survivors (the `held` branch, the number order) killed by the fix round's tests; `capability-effect`,
  `chain-sprawl` and `fold-complete` byte-identical before and after; doctor's package half 3230 passed and live half
  1632 passed; both ratchets 18 and 69 passed; after the fixes `v6_planning_path_check.py` and `cap_citation_check.py`
  exit 0 and `ticket-trace` reads 17 baselined gaps, 0 new.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the regenerated reports stand, though the unresolved counts rose under the `covers` join; the
  prune of the ten baseline rows outside the Surface is authorized; the plan's three deferrals are ingested by the
  wave's deferred-work intake. The review's informational notes stay notes: the unflagged runtime counts rose where a
  wide chore's plan lists CLI modules (as the table above shows). The Story closes DW-doctor-83-12, and DW-doctor-83-6
  resolves on its evidence; both rows are resolved in the wave's closeout.
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `6a8cf68320` (lane commits
  `8e71e20c58`, `755f825c82`, `a721086793`, `bb1921f3fd`, `fd7e368248` and `ccca980523`, with Story 83.17's).
- Open: three low deferrals (above): board's two unreached v6 citation parsers, capability_effect's unreached `SPEC.md`
  reader, and the unifying-strategy prefixes read under their prefix.

## Spec Change Log

- 2026-12-17, review loop 1 (send-back on two mechanical breaks, fixed in `bb1921f3fd` and `fd7e368248`):
  `scripts/v6_planning_path_baseline.toml` lost the ten rows whose files this Story cleared of v6 planning paths
  (`v6_planning_path_check.py --prune`, none added; an out-of-Surface edit the lead authorized); the report header and
  the parser's description cite `FTFLAG-CAP-7`, and the eight reports were regenerated (header and SHA lines only);
  the retired-path baseline's `about` and its writer cite `DOCTOR-CAP-104` again and name the remaining rows' owner,
  marshal Story 139.24. Two tests pin what mutants left open: a roster station the store holds no initiative for
  reads no open Spec (`if False` mutant of the `held` branch), and a Spec's rows read in number order (`sorted(caps)`
  mutant); each fails on its mutant (`red-83-15-review-held.log`, `red-83-15-review-order.log`). The plan names
  DOCTOR-CAP-104 in its text, as the done plans of this epic do (plans carry no `covers` field), so `ticket-trace`
  reads no new gap.
