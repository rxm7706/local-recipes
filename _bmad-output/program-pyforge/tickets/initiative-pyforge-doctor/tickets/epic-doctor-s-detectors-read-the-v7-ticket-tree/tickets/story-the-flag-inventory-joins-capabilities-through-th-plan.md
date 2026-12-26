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
warnings: []
deferred:
  - summary: >-
      capability_effect keeps a the initiative ticket reader no source reaches: `parse_spec_capability_verified_rows` with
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

On the converted tree every report read 0 open Specs and 0 rows, and the retired-path guard's baseline kept six rows
for that join. The inventory now reads Doctor's one capability join over the ticket tree, the one caller reach reads.
The Story covers DOCTOR-CAP-104 (the one store adapter; no text change).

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
- Caller reach reads the same join; its findings are unchanged (the last covering entry's surface).

## Verification

- `python -m pytest tests/scripts/test_flag_inventory.py -q` (guild env, lane sources): 94 passed.
- `python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect*.py
  .../test_live_sources_capability_effect_caller_reach.py .../test_sources_board*.py
  .../meta/test_no_source_reads_a_retired_planning_path.py -q` (doctor env): 130 passed.
- `python src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py --root .`
  exits 0 against a 2-row baseline.
- `python scripts/flag_inventory.py` exits 0, twice, byte-identical.
- `python scripts/cap_citation_check.py` and `python scripts/canonical_names_check.py` exit 0 (review loop 1).

## Result

Red first, on the start tree `6211c987f1` with the new tests copied in (logs under
`~/.cache/pyforge-wave2-work/w3-doctor-b/`): `red-83-15-flag-inventory.log` (15 of the new and rewritten inventory
tests fail; the byte-identical test passes there too, since both runs were empty), `red-83-15-doctor-join.log` (9 of
the join's unit tests fail; `_parent_text`'s pin passes, the function is kept), `red-83-15-guard-baseline.log` (the
guard names the eleven constants of the six rows against the new baseline).

DW-doctor-83-12 closes: its six baseline rows left. DW-doctor-83-6 (every capability unresolved on the converted
tree) is satisfied by this regeneration.

| Station | before the move | start | after | Unflagged runtime, before → after |
|---|---|---|---|---|
| atlas | 42 / 73 | 0 / 0 | 47 / 73 | 5 → 5 |
| doctor | 16 / 101 | 0 / 0 | 72 / 107 | 1 → 2 |
| herald | 18 / 67 | 0 / 0 | 35 / 67 | 5 → 13 |
| marshal | 218 / 326 | 0 / 0 | 256 / 337 | 3 → 44 |
| mason | 0 / 37 | 0 / 0 | 26 / 37 | 5 → 5 |
| scribe | 2 / 37 | 0 / 0 | 20 / 38 | 5 → 9 |
| steward | 77 / 229 | 0 / 0 | 181 / 251 | 13 → 15 |
| warden | 18 / 29 | 0 / 0 | 19 / 29 | 1 → 0 |

939 rows in all (the eight tickets' 939 capability lines). The unflagged runtime count rose where a wide chore
covering a capability lists CLI modules in its plan's `surface`; flagged rows still join their keys (marshal 48 →
49).

### Reviews and `done`, 2026-12-17 (the lead session)

- Two rounds by one separate session (operator ruling (bx)), with Story 83.17 of the same lane. The narrow re-review
  of the fixes: PASS, both findings cleared and the two test gaps it found pinned.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the regenerated reports stand, though the unresolved counts rose under the `covers` join; the
  prune of the ten baseline rows outside the Surface is authorized; the plan's three deferrals are ingested by the
  wave's deferred-work intake. The review's informational notes stay notes: the unflagged runtime counts rose where a
  wide chore's plan lists CLI modules (as the table above shows). The Story closes DW-doctor-83-12, and DW-doctor-83-6
  resolves on its evidence; both rows are resolved in the wave's closeout.
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `6a8cf68320` (lane commits
  `8e71e20c58`, `755f825c82`, `a721086793`, `bb1921f3fd`, `fd7e368248` and `ccca980523`, with Story 83.17's).

## Spec Change Log

- Two tests pin what mutants left open: a roster station the store holds no initiative for reads no open Spec (`if
  False` mutant of the `held` branch), and a Spec's rows read in number order (`sorted(caps)` mutant); each fails on
  its mutant (`red-83-15-review-held.log`, `red-83-15-review-order.log`). The plan names DOCTOR-CAP-104 in its text,
  as the done plans of this epic do (plans carry no `covers` field), so `ticket-trace` reads no new gap.
