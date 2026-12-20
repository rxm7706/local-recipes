---
title: "the plans and entries of marshal's initiative pass the ticket trace"
type: chore
ticket: 2
status: done
created: '2026-12-19'
story: 140-2-the-plans-and-entries-of-marshal-s-initiative-pass-the-ticket-trace
spec: spec-pyforge-marshal
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-s-converted-history-passes-v7-s-rules/epic-marshal-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
---

# Plan: the plans and entries of marshal's initiative pass the ticket trace (Story 140.2, STEWRD-CAP-200)

## Intent

**Problem:** the conversion of 2026-12 left marshal's tree with 623 gaps in doctor's `ticket-trace` source (`tickets.py trace` and `status`): 463 requirement ids that no epic covers (all 265 `MARSHL-REQ` ids, 173 `MARSHL-CAP`, 17 `CORE-CAP` and 8 `TEST-CAP`; the conversion kept no `FR-n` cover and lost each cover that a range or a satellite Spec's name hid), 6 ids that an epic declares and no entry covers, 126 undeclared waits and 12 order conflicts between epics, 10 plans that miss an id their entry covers, and this Story's own plan, a conversion stub with no context.

**Approach:** the session path of ruling (dg) on lane branch `v7c-marshal`, with rulings (dj), (dq) and (dr) of 2026-12-18 (`docs/dreams/pyforge-steward.md`). No requirement line and no memlog entry changes in this Story (Story 140.1 did both); the ids `tickets.py trace` declares stay the same 602.

- **Covers restored (ruling (dj)).** Each id that an archived Story's `**FR/AD:**` line names is covered by that Story's entry: the entry's `covers` in its epic's `tickets/tickets.toml`, the epic's `covers` in the initiative's `tickets/tickets.toml` and in its own file, the parent's current line in the epic file's `## Requirements` (the 51 epics that have the section; the done epics without one declare through `covers`), and a `## Covers (v7 ids)` section on the entry's plan that cites `archive-v6/epics.md` line and the words that name the id. The reader expands a range (`CAP-1..CAP-4`, `FR-66..FR-127`), resolves a satellite Spec's `spec-x CAP-n` through `docs/foundry/capability-id-map.yaml`'s `cited_as`, stops the FR/AD text at the Story's `**Surface:**` line, and takes a bare `CAP-n` only in a list a qualified one opened or where the Epic itself declares the id (Epics 79, 93, 126 and 128).
- **Ids left, ruled 2026-12-19 (rulings (dz) and (ea), recorded on `docs/dreams/pyforge-steward.md` by the lead).** The 89 ids without archived-Story proof were listed with proposals in `uncovered-proposals.md` (scratch `/home/rxm7706/.cache/pyforge-wave2-work/completion/marshal/uncovered-proposals.md`). (dz): group B, all 63, are covered as proposed, each on the entry of the Story that covers the id's PRD arrow (the entry's plan says 'Ruled' and names the arrow). (ea): `MARSHL-REQ-141` is covered by Epic 7 (Story 7.5); `MARSHL-CAP-93`, `MARSHL-CAP-94` and `MARSHL-CAP-95` (group C) are on one `Dropped:` Notes line of the initiative ticket and the 22 shipped capabilities of group D on one `Parked:` Notes line, each id named one by one. (eb): the seven covers of six ids restored on a bare `CAP-n` in an Epic that declares the id stay. The two Notes lines are not requirement lines and carry no memlog entry.
- **Waits (rulings (dr)).** Each entry wait on a Story of another epic is declared on its epic in the initiative's `tickets/tickets.toml` (`after = [{ epic = n, needs = "..." }]`), and the epics that ran against their waits are put in dependency order, a dated `Decision:` line on each moved epic's Notes. For each mutual pair of done epics (2 and 4, 8 and 10, 114 and 116, 115 and 117) the earlier epic's wait on the later one leaves the machine-read `after` of its entries and stays as a note on the entry, with its archive line, as ruling (dr) says. One loop is not a pair: Epic 2 waits on Epic 3, Epic 3 on Epic 6, Epic 6 on Epic 2; its closing wait (Story 6.5 on Story 2.1) is kept as a note in the same way, by operator ruling (ec) of 2026-12-19, which extends (dr) to loops of done epics.
- **Plans name ids and context.** Six done plans (139.2, 139.12, 139.25, 139.26, 139.28, 50.5) gain a line that names the ids their entry covers; this plan carries the six `context` paths its story file declares and names `STEWRD-CAP-200`.

## Boundaries & Constraints

**Always:** a restored cover cites its archived line; each plan keeps its `status` and `baseline_revision`; the ids `tickets.py trace` declares stay 602.

**Never:** a change to a requirement line, the memlog, a plan's `status` or `baseline_revision`, `tickets.py`, doctor's source or its baseline, a Dream, an `archive/` or `archive-v6/` file, or marshal's code; a `Parked:` or `Dropped:` line.

## Acceptance Criteria

The story file's clauses (`story-the-plans-and-entries-of-marshal-s-initiative-pass-the-ticke.md`, section Requirements) are the criteria; this plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: exit 0
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/tickets.py trace _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal` declares the same 602 ids and reports `clean: true`: `uncovered_ids` empty, 25 ids on the `Parked:` and `Dropped:` lines (`parked_ids`).
- `tickets.py status` reports no `undeclared_after`, no `order_conflict` and the same ticket counts apart from Epic 140.
- `pixi run --frozen -e pyforge-guild ticket-trace-check` reports no finding for `pyforge-marshal`.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`, `chain-currency-sweep-check -- --project pyforge-marshal`, `memlog-fidelity-check`, `v6-planning-path-check` and scribe's `test_spec_not_behind_memlog.py` exit 0.
- `spec_lint.py --fail-on-findings` over the files doctor's source hands for marshal exits 0.
- `git diff e05a1a8692 -- _bmad/method/scripts src/shared/packages/pyforge-doctor` is empty.

## Result

**Starting count, read 2026-12-19 at `e05a1a8692` (the lane's base), doctor's `ticket-trace` source and `tickets.py trace`/`status`:** 623 gaps. **End: 0**, after the operator's rulings of 2026-12-19.

| Class | Start | End (lane head) |
| --- | --- | --- |
| `uncovered` (requirement ids no epic covers) | 463 | **0** (438 covered, 25 on the initiative's `Parked:` and `Dropped:` Notes lines) |
| `epic-uncovered` (ids an epic declares, no entry covers) | 6 | 0 |
| `undeclared-after` (entry waits into an epic its own epic does not declare) | 126 | 0 |
| `order-conflict` (epic waits on an epic later in build order) | 12 | 0 |
| `plan-missing-id` | 10 (9 plans of Epics 139 and 50, and this plan's `STEWRD-CAP-200`) | 0 |
| `plan-missing-context` | 6 (this plan) | 0 |

`tickets.py trace`: `clean: true`; declares the same 602 ids before and after (265 `MARSHL-REQ`, 312 `MARSHL-CAP`, 17 `CORE-CAP`, 8 `TEST-CAP`), `uncovered_ids` empty, `parked_ids` 25, no dangling cover, no covers drift. doctor's `ticket_trace.gaps` for marshal: empty. `tickets.py status`: the same 624 tickets by status as before, apart from Stories 140.1 and 140.2 (`backlog` to `in-review`); no `undeclared_after`, no `order_conflict`, no `unpinned_after`.

- **Covers restored from the archive (374 ids, ruling (dj)):** 234 `MARSHL-REQ`, 118 `MARSHL-CAP`, 14 `CORE-CAP` and 8 `TEST-CAP`, on 396 entries in 97 epics: the five edits per cover (initiative `covers`, epic file `covers:`, epic `## Requirements` where the epic has the section, entry `covers`, `## Covers (v7 ids)` on the plan with the archive line and the words that name the id). Evidence reader (scratch `ev.py`): ranges expanded (`CAP-1..CAP-4`, `FR-66..FR-127`), a satellite Spec's `spec-x CAP-n` resolved through `docs/foundry/capability-id-map.yaml` `cited_as`, the text stopped at the Story's `**Surface:**` line. A first pass without that stop restored ten covers that rested on words in `**Surface:**` text; they were found by comparing the two readings and the pass was redone from the clean state (nothing of it is in the history of this branch).
- **Covers ruled 2026-12-19 (64 ids), operator rulings recorded on `docs/dreams/pyforge-steward.md` by the lead:**
  - **(dz)** group B of `uncovered-proposals.md`, all 63 ids, covered as proposed: each on the entry of the Story that covers the id's PRD arrow (16 epics: 2, 3, 4, 5, 7, 13, 14, 50, 51, 52, 108, 110, 114, 117, 118, 139); the entry's plan says 'Ruled' and names the arrow.
  - **(ea)** `MARSHL-REQ-141` (`FR-119`) covered by Epic 7 (Story 7.5, which covers `MARSHL-REQ-140` on the same arrow `MARSHL-CAP-18`).
- **Notes lines written 2026-12-19 on the initiative ticket (ruling (ea)), ids one by one, no memlog entry (Notes lines are not requirement lines):** `Dropped:` `MARSHL-CAP-93`, `MARSHL-CAP-94`, `MARSHL-CAP-95` (the Guildhall console's retired capabilities); `Parked:` the 22 shipped capabilities `MARSHL-CAP-46`, `-49`, `-57`, `-59`, `-88`, `-97`, `-98`, `-100`, `-101`, `-130`, `-131`, `-142`, `-145`, `-146`, `-147`, `-153`, `-191`, `-203`, `-216`, `-217`, `-218`, `-219` (named in full on the line).
- **Waits:** 45 epic-level `after` edges declared on 26 epics; 17 epics moved in the initiative's breakdown (Epics 6, 2, 4, 5, 14, 7 to 13, 114 to 118; accepted by the lead), each with a dated `Decision:` line in its Notes; six entry waits kept as notes by ruling (dr) (Stories 2.7, 8.5, 114.2, 114.3, 115.4) and ruling **(ec)**, which extends (dr) to loops of done epics (Story 6.5's wait on 2.1, closing the loop of Epics 2, 3 and 6).
- **Bare `CAP-n` covers (ruling (eb)):** the seven covers of six ids restored where the Epic itself declares the id (`MARSHL-CAP-229`, `-261`, `-277`, `-283`, `-288`, `-305`; Stories 79.1, 79.2, 93.1, 126.1, 128.1) stay.
- **Surface:** the re-point of the `surface-drift-exclude` globs (line 15) with line 11, in Story 140.1, is accepted by the lead.
- **Plans:** six done plans name the ids their entry covers; this plan names `STEWRD-CAP-200` and carries the six context paths.
- **Review fold, 2026-12-19 (the separate review's findings L6 to L8):** the list of plans without a `baseline_revision` (last section) gains the seven plans it lacked and its counts are restated (168 of the 415 plans changed, with the two plans of Stories 140.1 and 140.2; 166 of the 413 other plans); the `Decision:` line of Epic 13 no longer names an empty list of Epics and says that no Epic waits on it; the note of Story 6.5's entry names ruling (ec), which extends ruling (dr) to the loop of Epics 2, 3 and 6, and so does the table of entry waits above. No requirement line, no memlog entry, no plan `status` and no `baseline_revision` changes in this Story.

**Checks (exit code of each, re-run 2026-12-19 after the rulings):** `tickets.py trace` `clean: true`; `ticket-trace-check` 0 (`ticket-trace: ok -- pyforge-marshal: 602 requirement ids declared, as many as the ticket's lines; the trace and the tree's order report no gap`); `spec-lint-check` 0 (`pyforge-marshal: no lint finding`); `spec_lint.py --fail-on-findings` over the 142 files 0; `chain-currency-sweep-check -- --project pyforge-marshal` 0; `memlog-fidelity-check` 0; `v6-planning-path-check` 0; `pyforge-marshal-test` 0; `pyforge-marshal-live-test` 0 (716 passed); `pyforge-deps-test` (`-e pyforge-ci`) 0; scribe `test_spec_not_behind_memlog.py` 0 (26 passed); `git diff e05a1a8692 -- _bmad/method/scripts src/shared/packages/pyforge-doctor` empty; outside the initiative's folder the lane changed one file, `src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py` (Story 140.1).

### Covers, epics and entries (before and after)

Entries whose `covers` gained ids (396), by the entry's ref in its epic:

| Entry | Ids added to its `covers` |
| --- | --- |
| 1.1 | MARSHL-REQ-84, MARSHL-REQ-86 |
| 1.2 | MARSHL-REQ-56 |
| 1.3 | MARSHL-REQ-78, MARSHL-REQ-79, MARSHL-REQ-82, MARSHL-REQ-83 |
| 1.10 | MARSHL-REQ-78, MARSHL-REQ-79, MARSHL-REQ-80 |
| 1.4 | MARSHL-REQ-1, MARSHL-REQ-2 |
| 1.5 | MARSHL-REQ-3 |
| 1.6 | MARSHL-REQ-4, MARSHL-REQ-8 |
| 1.7 | MARSHL-REQ-5, MARSHL-REQ-7, MARSHL-REQ-76 |
| 1.8 | MARSHL-REQ-6 |
| 1.9 | MARSHL-REQ-84, MARSHL-REQ-85, MARSHL-REQ-86 |
| 1.12 | MARSHL-REQ-30 |
| 1.11 | MARSHL-REQ-28 |
| 1.13 | MARSHL-REQ-81, MARSHL-REQ-86 |
| 6.1 | MARSHL-REQ-77, MARSHL-REQ-80 |
| 6.2 | MARSHL-REQ-70 |
| 6.3 | MARSHL-REQ-71 |
| 6.4 | MARSHL-REQ-72 |
| 6.5 | MARSHL-REQ-73 |
| 6.6 | MARSHL-REQ-74 |
| 6.7 | MARSHL-REQ-75 |
| 6.8 | MARSHL-REQ-87 |
| 6.9 | MARSHL-REQ-5, MARSHL-REQ-78 |
| 3.1 | MARSHL-REQ-18 |
| 3.2 | MARSHL-REQ-18 |
| 3.3 | MARSHL-REQ-10, MARSHL-REQ-81, MARSHL-REQ-9 |
| 3.4 | MARSHL-REQ-11 |
| 3.5 | MARSHL-REQ-12 |
| 3.6 | MARSHL-REQ-13, MARSHL-REQ-14 |
| 3.7 | MARSHL-REQ-15, MARSHL-REQ-16, MARSHL-REQ-17 |
| 3.8 | MARSHL-REQ-19, MARSHL-CAP-90 |
| 3.9 | MARSHL-REQ-20 |
| 3.10 | MARSHL-REQ-21, MARSHL-CAP-89 |
| 3.11 | MARSHL-REQ-32 |
| 3.12 | MARSHL-REQ-33, MARSHL-CAP-20 |
| 3.13 | MARSHL-REQ-34, MARSHL-CAP-123, MARSHL-CAP-124, MARSHL-CAP-125 |
| 2.1 | MARSHL-REQ-42, MARSHL-REQ-43, MARSHL-REQ-44 |
| 2.2 | MARSHL-REQ-49 |
| 2.3 | MARSHL-REQ-45 |
| 2.4 | MARSHL-REQ-46 |
| 2.5 | MARSHL-REQ-47 |
| 2.6 | MARSHL-REQ-48 |
| 2.7 | MARSHL-REQ-51, MARSHL-CAP-99 |
| 2.8 | MARSHL-REQ-35 |
| 4.1 | MARSHL-REQ-54 |
| 4.2 | MARSHL-REQ-55, MARSHL-REQ-6 |
| 4.3 | MARSHL-REQ-50, MARSHL-REQ-56 |
| 4.4 | MARSHL-REQ-52, MARSHL-REQ-53, MARSHL-REQ-59 |
| 4.5 | MARSHL-REQ-57 |
| 4.6 | MARSHL-REQ-58 |
| 4.7 | MARSHL-REQ-60 |
| 4.8 | MARSHL-REQ-61, MARSHL-CAP-211 |
| 4.9 | MARSHL-REQ-57 |
| 4.10 | MARSHL-REQ-62, MARSHL-CAP-92 |
| 4.11 | MARSHL-REQ-22, MARSHL-CAP-9 |
| 4.12 | MARSHL-REQ-23, MARSHL-CAP-209 |
| 4.13 | MARSHL-REQ-25 |
| 4.14 | MARSHL-REQ-26, MARSHL-CAP-91 |
| 4.15 | MARSHL-REQ-27 |
| 5.1 | MARSHL-REQ-63 |
| 5.2 | MARSHL-REQ-64 |
| 5.3 | MARSHL-REQ-65 |
| 5.4 | MARSHL-REQ-66, MARSHL-REQ-67 |
| 5.5 | MARSHL-REQ-68 |
| 5.6 | MARSHL-REQ-69, MARSHL-CAP-205, MARSHL-CAP-207 |
| 5.7 | MARSHL-REQ-29, MARSHL-CAP-96 |
| 5.8 | MARSHL-REQ-31, MARSHL-CAP-113, MARSHL-CAP-114 |
| 5.9 | MARSHL-REQ-36, MARSHL-CAP-212, MARSHL-CAP-214, MARSHL-CAP-215 |
| 5.10 | MARSHL-REQ-37, MARSHL-CAP-143 |
| 5.11 | MARSHL-REQ-196 |
| 14.1 | MARSHL-REQ-179 |
| 14.2 | MARSHL-REQ-180, CORE-CAP-2 |
| 14.3 | MARSHL-REQ-181, MARSHL-REQ-182, MARSHL-REQ-183, CORE-CAP-3, CORE-CAP-4 |
| 14.4 | MARSHL-REQ-184, MARSHL-REQ-185 |
| 7.2 | MARSHL-REQ-148 |
| 7.5 | MARSHL-REQ-140, MARSHL-REQ-88, MARSHL-REQ-93, MARSHL-CAP-18, MARSHL-REQ-141 |
| 7.6 | MARSHL-REQ-142 |
| 8.1 | MARSHL-REQ-130, MARSHL-REQ-132 |
| 8.4 | MARSHL-REQ-133 |
| 8.5 | MARSHL-REQ-134 |
| 9.4 | MARSHL-REQ-103 |
| 9.5 | MARSHL-REQ-91 |
| 10.4 | MARSHL-REQ-107, MARSHL-REQ-108, MARSHL-REQ-109 |
| 10.5 | MARSHL-REQ-110, MARSHL-REQ-111, MARSHL-REQ-112, MARSHL-REQ-113, MARSHL-REQ-114, MARSHL-REQ-115 |
| 10.6 | MARSHL-REQ-101, MARSHL-REQ-102, MARSHL-REQ-103, MARSHL-REQ-104, MARSHL-REQ-105, MARSHL-REQ-106, MARSHL-REQ-109 |
| 10.7 | MARSHL-REQ-100, MARSHL-REQ-94, MARSHL-REQ-95, MARSHL-REQ-96, MARSHL-REQ-97, MARSHL-REQ-98, MARSHL-REQ-99 |
| 11.1 | MARSHL-REQ-136, MARSHL-REQ-137, MARSHL-REQ-138, MARSHL-REQ-139 |
| 11.4 | MARSHL-REQ-116, MARSHL-REQ-120, MARSHL-REQ-121, MARSHL-REQ-122, MARSHL-REQ-123 |
| 11.5 | MARSHL-REQ-117 |
| 11.6 | MARSHL-REQ-147, MARSHL-REQ-149 |
| 12.1 | MARSHL-REQ-144 |
| 12.5 | MARSHL-REQ-145, MARSHL-REQ-146, MARSHL-REQ-148 |
| 13.1 | MARSHL-REQ-186, MARSHL-REQ-189, MARSHL-CAP-235, MARSHL-CAP-238 |
| 13.2 | MARSHL-REQ-187, MARSHL-REQ-189, MARSHL-CAP-236 |
| 13.3 | MARSHL-REQ-188, MARSHL-CAP-237 |
| 13.4 | MARSHL-REQ-188 |
| 13.5 | MARSHL-REQ-190, MARSHL-CAP-241 |
| 13.6 | MARSHL-REQ-191, MARSHL-CAP-240 |
| 13.7 | MARSHL-REQ-24, MARSHL-CAP-239 |
| 15.1 | MARSHL-CAP-132, MARSHL-REQ-155, MARSHL-REQ-156, MARSHL-REQ-157 |
| 15.2 | MARSHL-CAP-231, MARSHL-CAP-232, MARSHL-REQ-158, MARSHL-REQ-159, MARSHL-REQ-160, MARSHL-REQ-161 |
| 16.1 | MARSHL-CAP-82, MARSHL-REQ-162, MARSHL-REQ-163, MARSHL-REQ-164, MARSHL-REQ-165 |
| 17.1 | MARSHL-REQ-166, MARSHL-REQ-167, MARSHL-REQ-168 |
| 17.2 | MARSHL-REQ-169 |
| 17.3 | MARSHL-REQ-172, MARSHL-REQ-174 |
| 17.4 | MARSHL-REQ-170, MARSHL-REQ-171, MARSHL-REQ-173 |
| 18.1 | MARSHL-CAP-21, MARSHL-CAP-22, MARSHL-REQ-175, MARSHL-REQ-176 |
| 18.2 | MARSHL-CAP-23, MARSHL-CAP-24, MARSHL-REQ-177, MARSHL-REQ-178 |
| 19.1 | MARSHL-REQ-151, MARSHL-REQ-154 |
| 19.2 | MARSHL-REQ-152 |
| 19.3 | MARSHL-REQ-153 |
| 19.4 | MARSHL-REQ-154, MARSHL-REQ-193, TEST-CAP-5 |
| 19.5 | MARSHL-REQ-152, TEST-CAP-3, TEST-CAP-4 |
| 20.1 | MARSHL-CAP-50, MARSHL-REQ-38 |
| 20.2 | MARSHL-CAP-51, MARSHL-REQ-38 |
| 20.3 | MARSHL-CAP-52, MARSHL-REQ-38, MARSHL-REQ-39 |
| 20.4 | MARSHL-CAP-61, MARSHL-CAP-62, MARSHL-REQ-39 |
| 20.5 | MARSHL-CAP-63, MARSHL-REQ-39 |
| 20.6 | MARSHL-CAP-75, MARSHL-REQ-40 |
| 20.7 | MARSHL-CAP-76, MARSHL-CAP-77, MARSHL-REQ-40 |
| 20.8 | MARSHL-CAP-126, MARSHL-REQ-41 |
| 20.9 | MARSHL-CAP-127, MARSHL-REQ-41 |
| 20.10 | MARSHL-CAP-128, MARSHL-REQ-41 |
| 20.11 | MARSHL-CAP-129, MARSHL-REQ-41 |
| 20.12 | MARSHL-REQ-38 |
| 21.1 | MARSHL-REQ-192 |
| 21.2 | MARSHL-REQ-192 |
| 21.3 | MARSHL-REQ-192 |
| 21.4 | MARSHL-REQ-192 |
| 21.5 | MARSHL-REQ-192 |
| 22.1 | MARSHL-REQ-193 |
| 22.2 | MARSHL-REQ-193 |
| 22.3 | MARSHL-REQ-193 |
| 22.4 | MARSHL-REQ-193 |
| 22.5 | MARSHL-REQ-193 |
| 22.6 | MARSHL-CAP-164, MARSHL-REQ-193 |
| 22.7 | MARSHL-REQ-193 |
| 22.8 | MARSHL-REQ-193 |
| 22.9 | MARSHL-REQ-193 |
| 22.10 | MARSHL-REQ-193 |
| 22.11 | MARSHL-CAP-168, MARSHL-REQ-193 |
| 22.12 | MARSHL-REQ-193 |
| 22.20 | MARSHL-REQ-233 |
| 22.21 | MARSHL-REQ-221 |
| 23.1 | MARSHL-REQ-194 |
| 23.2 | MARSHL-CAP-85, MARSHL-REQ-194 |
| 23.3 | MARSHL-CAP-86, MARSHL-REQ-194 |
| 24.1 | MARSHL-CAP-64, MARSHL-REQ-195 |
| 24.2 | MARSHL-CAP-65, MARSHL-REQ-195 |
| 24.3 | MARSHL-CAP-66, MARSHL-REQ-195 |
| 25.1 | MARSHL-CAP-33 |
| 25.2 | MARSHL-CAP-34 |
| 25.3 | MARSHL-CAP-35 |
| 25.4 | MARSHL-CAP-36 |
| 25.6 | MARSHL-CAP-38 |
| 26.1 | MARSHL-REQ-74 |
| 27.1 | MARSHL-REQ-64, MARSHL-REQ-65 |
| 27.2 | MARSHL-REQ-10 |
| 28.2 | MARSHL-CAP-175 |
| 28.3 | MARSHL-CAP-176, MARSHL-CAP-177 |
| 28.4 | MARSHL-CAP-180 |
| 28.5 | MARSHL-CAP-182 |
| 28.6 | MARSHL-CAP-181 |
| 28.7 | MARSHL-CAP-183 |
| 28.9 | MARSHL-CAP-186 |
| 28.10 | MARSHL-CAP-184 |
| 28.11 | MARSHL-CAP-185 |
| 28.13 | MARSHL-CAP-188 |
| 28.17 | MARSHL-CAP-198, MARSHL-CAP-199, MARSHL-CAP-200 |
| 28.16 | MARSHL-CAP-148, MARSHL-CAP-149, MARSHL-CAP-150, MARSHL-CAP-151 |
| 28.18 | MARSHL-CAP-135 |
| 28.19 | MARSHL-CAP-136 |
| 28.21 | MARSHL-CAP-138 |
| 28.22 | MARSHL-CAP-139 |
| 28.23 | MARSHL-CAP-140 |
| 28.26 | MARSHL-CAP-138 |
| 28.27 | MARSHL-CAP-186 |
| 28.29 | MARSHL-CAP-175 |
| 28.30 | MARSHL-CAP-176 |
| 28.31 | MARSHL-CAP-176 |
| 28.32 | MARSHL-CAP-176 |
| 28.33 | MARSHL-CAP-176 |
| 29.1 | MARSHL-REQ-193 |
| 29.2 | MARSHL-REQ-193 |
| 30.1 | MARSHL-CAP-40 |
| 30.4 | MARSHL-CAP-43 |
| 30.5 | MARSHL-CAP-44 |
| 31.1 | MARSHL-CAP-45 |
| 32.1 | MARSHL-CAP-107 |
| 32.2 | MARSHL-CAP-111 |
| 32.3 | MARSHL-CAP-110 |
| 32.4 | MARSHL-CAP-109 |
| 32.5 | MARSHL-CAP-108 |
| 32.7 | TEST-CAP-4 |
| 32.8 | MARSHL-CAP-108, MARSHL-CAP-111, TEST-CAP-4 |
| 33.1 | MARSHL-CAP-180, MARSHL-CAP-182 |
| 33.2 | MARSHL-CAP-175 |
| 33.4 | MARSHL-CAP-176 |
| 33.5 | MARSHL-CAP-220, MARSHL-CAP-221, MARSHL-CAP-222, MARSHL-CAP-223, MARSHL-REQ-35 |
| 33.6 | MARSHL-CAP-19, MARSHL-REQ-80 |
| 33.7 | MARSHL-CAP-50, MARSHL-CAP-51, MARSHL-CAP-52, MARSHL-CAP-61, MARSHL-CAP-62 |
| 33.9 | MARSHL-CAP-75, MARSHL-CAP-76 |
| 33.12 | MARSHL-CAP-224, MARSHL-CAP-225, MARSHL-CAP-227, MARSHL-CAP-228 |
| 33.13 | MARSHL-CAP-226 |
| 33.14 | MARSHL-CAP-228 |
| 33.15 | MARSHL-CAP-78 |
| 37.1 | MARSHL-CAP-25 |
| 37.2 | MARSHL-CAP-26, MARSHL-CAP-28, MARSHL-CAP-29 |
| 37.3 | MARSHL-CAP-27 |
| 37.4 | MARSHL-CAP-32 |
| 37.5 | MARSHL-CAP-30 |
| 37.6 | MARSHL-CAP-31 |
| 38.1 | MARSHL-CAP-53 |
| 38.2 | MARSHL-CAP-54 |
| 38.3 | MARSHL-CAP-55 |
| 38.4 | MARSHL-CAP-56 |
| 39.1 | MARSHL-CAP-171 |
| 39.2 | MARSHL-CAP-172 |
| 40.1 | MARSHL-CAP-115, MARSHL-CAP-122 |
| 40.2 | MARSHL-CAP-116, MARSHL-CAP-117 |
| 40.3 | MARSHL-CAP-118, MARSHL-CAP-119 |
| 40.4 | MARSHL-CAP-120 |
| 40.5 | MARSHL-CAP-121 |
| 41.1 | MARSHL-CAP-67, MARSHL-CAP-68, MARSHL-CAP-71 |
| 41.2 | MARSHL-CAP-69, MARSHL-CAP-70, MARSHL-CAP-72 |
| 41.3 | MARSHL-CAP-73, MARSHL-CAP-74 |
| 42.1 | MARSHL-CAP-242 |
| 42.2 | MARSHL-CAP-243 |
| 44.2 | MARSHL-CAP-156 |
| 44.4 | MARSHL-CAP-158 |
| 45.1 | MARSHL-CAP-47 |
| 45.2 | MARSHL-CAP-47 |
| 45.3 | MARSHL-CAP-47, MARSHL-CAP-48 |
| 46.7 | MARSHL-CAP-194 |
| 46.8 | MARSHL-CAP-195 |
| 46.9 | MARSHL-CAP-196 |
| 46.10 | MARSHL-CAP-197 |
| 50.2 | MARSHL-REQ-197 |
| 50.3 | MARSHL-CAP-78, MARSHL-REQ-198 |
| 50.4 | MARSHL-CAP-173, MARSHL-REQ-199 |
| 50.5 | MARSHL-REQ-200 |
| 51.1 | MARSHL-REQ-201 |
| 51.2 | MARSHL-REQ-202 |
| 51.5 | MARSHL-REQ-205 |
| 51.7 | MARSHL-REQ-207 |
| 51.8 | MARSHL-REQ-208 |
| 52.1 | CORE-CAP-6, CORE-CAP-9, MARSHL-REQ-209 |
| 52.2 | CORE-CAP-8 |
| 54.1 | MARSHL-REQ-211 |
| 55.1 | MARSHL-CAP-176 |
| 56.1 | MARSHL-REQ-212 |
| 57.1 | MARSHL-REQ-213 |
| 58.1 | MARSHL-REQ-214 |
| 59.1 | MARSHL-REQ-215 |
| 60.1 | MARSHL-REQ-216 |
| 61.1 | MARSHL-REQ-217 |
| 62.1 | MARSHL-REQ-218 |
| 63.1 | CORE-CAP-10 |
| 64.1 | MARSHL-REQ-219, MARSHL-REQ-40 |
| 65.1 | MARSHL-REQ-220 |
| 65.2 | MARSHL-REQ-220 |
| 66.1 | MARSHL-REQ-221 |
| 66.2 | MARSHL-REQ-221 |
| 67.1 | MARSHL-REQ-222 |
| 68.1 | MARSHL-REQ-223 |
| 69.1 | MARSHL-CAP-76, MARSHL-CAP-77, MARSHL-REQ-224 |
| 70.1 | MARSHL-REQ-225 |
| 70.2 | MARSHL-REQ-225 |
| 71.1 | CORE-CAP-11, MARSHL-REQ-226 |
| 72.1 | MARSHL-REQ-227 |
| 73.1 | MARSHL-REQ-228 |
| 73.2 | MARSHL-REQ-228 |
| 74.1 | MARSHL-REQ-152 |
| 77.1 | MARSHL-REQ-229 |
| 78.1 | MARSHL-REQ-230 |
| 79.1 | MARSHL-CAP-229, MARSHL-CAP-277, MARSHL-CAP-261 |
| 79.2 | MARSHL-CAP-261 |
| 80.1 | MARSHL-REQ-231 |
| 81.3 | MARSHL-REQ-193 |
| 82.1 | MARSHL-REQ-42, MARSHL-REQ-43, MARSHL-REQ-44 |
| 82.2 | MARSHL-REQ-22, MARSHL-REQ-23, MARSHL-REQ-31 |
| 82.3 | MARSHL-REQ-36, MARSHL-REQ-37 |
| 82.4 | MARSHL-REQ-11 |
| 82.5 | MARSHL-REQ-12, MARSHL-REQ-13, MARSHL-REQ-14 |
| 82.6 | MARSHL-REQ-33 |
| 82.7 | MARSHL-REQ-10, MARSHL-REQ-81, MARSHL-REQ-9 |
| 82.8 | MARSHL-REQ-26, MARSHL-REQ-6, MARSHL-REQ-65 |
| 82.9 | MARSHL-REQ-48 |
| 82.11 | MARSHL-REQ-105, MARSHL-REQ-107, MARSHL-REQ-108, MARSHL-REQ-109, MARSHL-REQ-122, MARSHL-REQ-140, MARSHL-REQ-88, MARSHL-REQ-93 |
| 82.12 | MARSHL-REQ-105, MARSHL-REQ-107, MARSHL-REQ-108, MARSHL-REQ-109 |
| 82.13 | MARSHL-REQ-134 |
| 83.3 | MARSHL-REQ-230 |
| 84.1 | MARSHL-REQ-232 |
| 85.1 | MARSHL-REQ-233 |
| 85.2 | MARSHL-REQ-233 |
| 85.3 | MARSHL-REQ-233 |
| 85.4 | MARSHL-REQ-233 |
| 85.5 | MARSHL-REQ-233 |
| 85.6 | MARSHL-REQ-233 |
| 85.7 | MARSHL-REQ-233 |
| 87.2 | MARSHL-REQ-234, MARSHL-REQ-68 |
| 87.3 | MARSHL-REQ-234 |
| 87.4 | MARSHL-REQ-234, MARSHL-REQ-39 |
| 87.5 | MARSHL-REQ-193, MARSHL-REQ-234 |
| 87.6 | MARSHL-REQ-60, MARSHL-REQ-62 |
| 87.7 | MARSHL-REQ-234, MARSHL-REQ-8 |
| 87.8 | MARSHL-REQ-234 |
| 87.9 | MARSHL-REQ-234, MARSHL-REQ-26, MARSHL-REQ-39, MARSHL-REQ-68 |
| 87.11 | MARSHL-REQ-234 |
| 87.12 | MARSHL-REQ-234 |
| 87.15 | MARSHL-REQ-234 |
| 87.16 | MARSHL-REQ-234 |
| 87.17 | MARSHL-REQ-234 |
| 87.18 | MARSHL-REQ-234 |
| 87.19 | MARSHL-REQ-234 |
| 87.20 | MARSHL-REQ-234 |
| 87.21 | MARSHL-REQ-234 |
| 87.22 | MARSHL-REQ-234 |
| 87.23 | MARSHL-REQ-234 |
| 87.24 | MARSHL-REQ-234 |
| 88.1 | MARSHL-REQ-54 |
| 93.1 | MARSHL-CAP-288 |
| 97.1 | MARSHL-REQ-108, MARSHL-REQ-123, MARSHL-REQ-124, MARSHL-REQ-126 |
| 97.2 | MARSHL-REQ-116, MARSHL-REQ-120, MARSHL-REQ-121, MARSHL-REQ-123 |
| 99.1 | MARSHL-REQ-117 |
| 100.1 | MARSHL-REQ-239 |
| 101.1 | MARSHL-REQ-239 |
| 102.1 | MARSHL-REQ-193 |
| 103.1 | MARSHL-CAP-21, MARSHL-CAP-22, MARSHL-REQ-175, MARSHL-REQ-176, MARSHL-REQ-5 |
| 104.1 | MARSHL-REQ-156, MARSHL-REQ-5 |
| 106.2 | MARSHL-REQ-166, MARSHL-REQ-167, MARSHL-REQ-168, MARSHL-REQ-169 |
| 107.1 | MARSHL-CAP-132, MARSHL-REQ-155, MARSHL-REQ-156, MARSHL-REQ-157 |
| 108.1 | MARSHL-REQ-123, MARSHL-REQ-142, MARSHL-REQ-143, MARSHL-REQ-147, MARSHL-REQ-148, MARSHL-REQ-118, MARSHL-REQ-119, MARSHL-REQ-125, MARSHL-REQ-127, MARSHL-REQ-128, MARSHL-REQ-129 |
| 110.1 | CORE-CAP-11 |
| 110.7 | MARSHL-REQ-89, MARSHL-REQ-90, MARSHL-REQ-92 |
| 110.8 | MARSHL-REQ-131, MARSHL-REQ-135 |
| 110.34 | MARSHL-REQ-235 |
| 110.35 | MARSHL-REQ-236 |
| 110.36 | MARSHL-REQ-237 |
| 110.37 | MARSHL-REQ-238 |
| 113.1 | MARSHL-REQ-240 |
| 113.2 | MARSHL-REQ-241 |
| 113.3 | MARSHL-REQ-242 |
| 113.4 | MARSHL-REQ-243 |
| 113.5 | MARSHL-REQ-244 |
| 113.6 | MARSHL-REQ-245 |
| 113.7 | MARSHL-REQ-244 |
| 113.8 | MARSHL-REQ-240, MARSHL-REQ-242, MARSHL-REQ-244 |
| 113.9 | MARSHL-REQ-241 |
| 113.10 | MARSHL-REQ-241 |
| 113.11 | MARSHL-REQ-240, MARSHL-REQ-241 |
| 113.12 | MARSHL-REQ-241 |
| 113.13 | MARSHL-REQ-245 |
| 113.14 | MARSHL-REQ-240, MARSHL-REQ-241, MARSHL-REQ-244 |
| 113.15 | MARSHL-REQ-241 |
| 113.16 | MARSHL-REQ-241 |
| 113.17 | MARSHL-REQ-241, MARSHL-REQ-243 |
| 113.18 | MARSHL-REQ-244, MARSHL-REQ-245 |
| 113.19 | MARSHL-REQ-244 |
| 115.1 | MARSHL-REQ-158, MARSHL-REQ-249 |
| 115.2 | MARSHL-REQ-248 |
| 115.3 | MARSHL-REQ-148, MARSHL-REQ-177 |
| 115.4 | CORE-CAP-13, MARSHL-REQ-60 |
| 118.1 | MARSHL-REQ-253, MARSHL-REQ-254, TEST-CAP-3, TEST-CAP-6, TEST-CAP-7 |
| 118.2 | MARSHL-REQ-253, MARSHL-REQ-254, TEST-CAP-1, TEST-CAP-3, TEST-CAP-4, TEST-CAP-6, TEST-CAP-7, MARSHL-REQ-150 |
| 117.1 | CORE-CAP-14, CORE-CAP-8, MARSHL-REQ-252, MARSHL-REQ-210 |
| 117.2 | CORE-CAP-13, MARSHL-REQ-251 |
| 117.3 | MARSHL-REQ-234 |
| 117.4 | CORE-CAP-12, MARSHL-REQ-250 |
| 117.5 | CORE-CAP-1, CORE-CAP-10, CORE-CAP-12, CORE-CAP-13, CORE-CAP-14, CORE-CAP-5, MARSHL-REQ-250, MARSHL-REQ-251, MARSHL-REQ-252 |
| 117.6 | CORE-CAP-7, MARSHL-REQ-185 |
| 117.7 | CORE-CAP-14, MARSHL-REQ-252 |
| 117.8 | CORE-CAP-12, CORE-CAP-13, CORE-CAP-14, CORE-CAP-7, CORE-CAP-8, TEST-CAP-3, TEST-CAP-6, TEST-CAP-7 |
| 114.1 | MARSHL-CAP-208, MARSHL-CAP-227, MARSHL-CAP-23, MARSHL-REQ-148, MARSHL-REQ-158, MARSHL-REQ-177, MARSHL-REQ-246, MARSHL-REQ-247, MARSHL-REQ-248, MARSHL-REQ-249, MARSHL-REQ-250, MARSHL-REQ-251, MARSHL-REQ-252, MARSHL-REQ-253, MARSHL-REQ-254, MARSHL-REQ-60, MARSHL-CAP-206 |
| 114.3 | MARSHL-REQ-246 |
| 116.1 | MARSHL-REQ-247 |
| 116.2 | MARSHL-REQ-247 |
| 116.3 | MARSHL-REQ-247 |
| 116.4 | MARSHL-REQ-247 |
| 116.5 | MARSHL-CAP-208, MARSHL-CAP-227, MARSHL-CAP-23 |
| 119.1 | MARSHL-REQ-240 |
| 126.1 | MARSHL-CAP-305 |
| 127.1 | TEST-CAP-2 |
| 128.1 | MARSHL-CAP-283 |
| 133.1 | MARSHL-REQ-78 |
| 136.1 | CORE-CAP-1, CORE-CAP-12, CORE-CAP-15, MARSHL-REQ-256 |
| 136.2 | CORE-CAP-15, MARSHL-REQ-255 |
| 136.3 | MARSHL-REQ-255 |
| 136.4 | MARSHL-REQ-156, MARSHL-REQ-5, MARSHL-REQ-70, MARSHL-REQ-71 |
| 136.5 | MARSHL-REQ-156, MARSHL-REQ-5 |
| 136.6 | MARSHL-REQ-255 |
| 136.7 | MARSHL-REQ-57 |
| 139.1 | CORE-CAP-1, CORE-CAP-12, CORE-CAP-16, CORE-CAP-17, CORE-CAP-6, CORE-CAP-7, MARSHL-REQ-263, MARSHL-REQ-264 |
| 139.2 | MARSHL-REQ-193 |
| 139.3 | MARSHL-REQ-265, TEST-CAP-3, TEST-CAP-6, TEST-CAP-7, TEST-CAP-8 |
| 139.4 | MARSHL-REQ-257 |
| 139.5 | MARSHL-REQ-258 |
| 139.6 | MARSHL-REQ-158, MARSHL-REQ-159, MARSHL-REQ-203 |
| 139.7 | MARSHL-REQ-259, MARSHL-REQ-85 |
| 139.8 | MARSHL-REQ-78 |
| 139.9 | MARSHL-CAP-177, MARSHL-CAP-220, MARSHL-REQ-260 |
| 139.10 | MARSHL-REQ-261 |
| 139.11 | MARSHL-REQ-262, MARSHL-REQ-204 |
| 139.12 | MARSHL-REQ-240, MARSHL-REQ-245 |
| 139.14 | TEST-CAP-1 |
| 139.16 | MARSHL-REQ-151, TEST-CAP-2, TEST-CAP-5 |
| 139.17 | MARSHL-REQ-224 |
| 139.18 | MARSHL-REQ-206 |
| 139.21 | MARSHL-REQ-70, MARSHL-REQ-71 |
| 139.22 | MARSHL-REQ-170, MARSHL-REQ-171, MARSHL-REQ-172, MARSHL-REQ-173, MARSHL-REQ-174, MARSHL-REQ-192 |
| 139.23 | CORE-CAP-17, MARSHL-REQ-265, TEST-CAP-8 |

Epics (initiative `tickets/tickets.toml`): the ids added to `covers`, and the `after` declared:

| Epic | Ids added to its `covers` | `after` declared |
| --- | --- | --- |
| 1 | MARSHL-REQ-84, MARSHL-REQ-86, MARSHL-REQ-56, MARSHL-REQ-78, MARSHL-REQ-79, MARSHL-REQ-82, MARSHL-REQ-83, MARSHL-REQ-80, MARSHL-REQ-1, MARSHL-REQ-2, MARSHL-REQ-3, MARSHL-REQ-4, MARSHL-REQ-8, MARSHL-REQ-5, MARSHL-REQ-7, MARSHL-REQ-76, MARSHL-REQ-6, MARSHL-REQ-85, MARSHL-REQ-30, MARSHL-REQ-28, MARSHL-REQ-81 |  |
| 6 | MARSHL-REQ-77, MARSHL-REQ-80, MARSHL-REQ-70, MARSHL-REQ-71, MARSHL-REQ-72, MARSHL-REQ-73, MARSHL-REQ-74, MARSHL-REQ-75, MARSHL-REQ-87, MARSHL-REQ-5, MARSHL-REQ-78 | Epic 1: 1.3, 1.7, 1.1 |
| 3 | MARSHL-REQ-18, MARSHL-REQ-10, MARSHL-REQ-81, MARSHL-REQ-9, MARSHL-REQ-11, MARSHL-REQ-12, MARSHL-REQ-13, MARSHL-REQ-14, MARSHL-REQ-15, MARSHL-REQ-16, MARSHL-REQ-17, MARSHL-REQ-19, MARSHL-REQ-20, MARSHL-REQ-21, MARSHL-REQ-32, MARSHL-REQ-33, MARSHL-REQ-34, MARSHL-CAP-20, MARSHL-CAP-89, MARSHL-CAP-90, MARSHL-CAP-123, MARSHL-CAP-124, MARSHL-CAP-125 | Epic 1: 1.1, 1.5, 1.7, 1.3; Epic 6: 6.1, 6.8 |
| 2 | MARSHL-REQ-42, MARSHL-REQ-43, MARSHL-REQ-44, MARSHL-REQ-49, MARSHL-REQ-45, MARSHL-REQ-46, MARSHL-REQ-47, MARSHL-REQ-48, MARSHL-REQ-51, MARSHL-REQ-35, MARSHL-CAP-99 | Epic 1: 1.1, 1.3, 1.2; Epic 3: 3.2 |
| 4 | MARSHL-REQ-54, MARSHL-REQ-55, MARSHL-REQ-6, MARSHL-REQ-50, MARSHL-REQ-56, MARSHL-REQ-52, MARSHL-REQ-53, MARSHL-REQ-59, MARSHL-REQ-57, MARSHL-REQ-58, MARSHL-REQ-60, MARSHL-REQ-61, MARSHL-REQ-62, MARSHL-REQ-22, MARSHL-REQ-23, MARSHL-REQ-25, MARSHL-REQ-26, MARSHL-REQ-27, MARSHL-CAP-9, MARSHL-CAP-91, MARSHL-CAP-92, MARSHL-CAP-209, MARSHL-CAP-211 | Epic 1: 1.8, 1.2, 1.3; Epic 2: 2.3; Epic 3: 3.2, 3.8 |
| 5 | MARSHL-REQ-63, MARSHL-REQ-64, MARSHL-REQ-65, MARSHL-REQ-66, MARSHL-REQ-67, MARSHL-REQ-68, MARSHL-REQ-69, MARSHL-REQ-29, MARSHL-REQ-31, MARSHL-REQ-36, MARSHL-REQ-37, MARSHL-REQ-196, MARSHL-CAP-96, MARSHL-CAP-113, MARSHL-CAP-114, MARSHL-CAP-143, MARSHL-CAP-205, MARSHL-CAP-207, MARSHL-CAP-212, MARSHL-CAP-214, MARSHL-CAP-215 | Epic 1: 1.6, 1.3; Epic 3: 3.2, 3.8; Epic 4: 4.5, 4.1 |
| 14 | MARSHL-REQ-179, MARSHL-REQ-180, MARSHL-REQ-181, MARSHL-REQ-182, MARSHL-REQ-183, MARSHL-REQ-184, MARSHL-REQ-185, CORE-CAP-2, CORE-CAP-3, CORE-CAP-4 |  |
| 7 | MARSHL-REQ-148, MARSHL-REQ-140, MARSHL-REQ-88, MARSHL-REQ-93, MARSHL-REQ-142, MARSHL-CAP-18, MARSHL-REQ-141 | Epic 14: 14.3, 14.2 |
| 8 | MARSHL-REQ-130, MARSHL-REQ-132, MARSHL-REQ-133, MARSHL-REQ-134 | Epic 7: 7.4, 7.3 |
| 9 | MARSHL-REQ-103, MARSHL-REQ-91 | Epic 7: 7.2, 7.4, 7.5; Epic 8: 8.2 |
| 10 | MARSHL-REQ-107, MARSHL-REQ-108, MARSHL-REQ-109, MARSHL-REQ-110, MARSHL-REQ-111, MARSHL-REQ-112, MARSHL-REQ-113, MARSHL-REQ-114, MARSHL-REQ-115, MARSHL-REQ-101, MARSHL-REQ-102, MARSHL-REQ-103, MARSHL-REQ-104, MARSHL-REQ-105, MARSHL-REQ-106, MARSHL-REQ-100, MARSHL-REQ-94, MARSHL-REQ-95, MARSHL-REQ-96, MARSHL-REQ-97, MARSHL-REQ-98, MARSHL-REQ-99 | Epic 7: 7.6, 7.3; Epic 8: 8.3, 8.4; Epic 9: 9.6, 9.3, 9.1 |
| 11 | MARSHL-REQ-136, MARSHL-REQ-137, MARSHL-REQ-138, MARSHL-REQ-139, MARSHL-REQ-116, MARSHL-REQ-120, MARSHL-REQ-121, MARSHL-REQ-122, MARSHL-REQ-123, MARSHL-REQ-117, MARSHL-REQ-147, MARSHL-REQ-149 | Epic 7: 7.5, 7.4; Epic 8: 8.4, 8.3; Epic 10: 10.3, 10.2, 10.5 |
| 12 | MARSHL-REQ-144, MARSHL-REQ-145, MARSHL-REQ-146, MARSHL-REQ-148 | Epic 7: 7.1; Epic 10: 10.6, 10.7, 10.5, 10.3; Epic 11: 11.6, 11.1, 11.2, 11.4 |
| 13 | MARSHL-REQ-186, MARSHL-REQ-189, MARSHL-REQ-187, MARSHL-REQ-188, MARSHL-REQ-190, MARSHL-REQ-191, MARSHL-REQ-24, MARSHL-CAP-235, MARSHL-CAP-238, MARSHL-CAP-236, MARSHL-CAP-237, MARSHL-CAP-239, MARSHL-CAP-240, MARSHL-CAP-241 |  |
| 15 | MARSHL-CAP-132, MARSHL-REQ-155, MARSHL-REQ-156, MARSHL-REQ-157, MARSHL-CAP-231, MARSHL-CAP-232, MARSHL-REQ-158, MARSHL-REQ-159, MARSHL-REQ-160, MARSHL-REQ-161 |  |
| 16 | MARSHL-CAP-82, MARSHL-REQ-162, MARSHL-REQ-163, MARSHL-REQ-164, MARSHL-REQ-165 |  |
| 17 | MARSHL-REQ-166, MARSHL-REQ-167, MARSHL-REQ-168, MARSHL-REQ-169, MARSHL-REQ-172, MARSHL-REQ-174, MARSHL-REQ-170, MARSHL-REQ-171, MARSHL-REQ-173 |  |
| 18 | MARSHL-CAP-21, MARSHL-CAP-22, MARSHL-REQ-175, MARSHL-REQ-176, MARSHL-CAP-23, MARSHL-CAP-24, MARSHL-REQ-177, MARSHL-REQ-178 |  |
| 19 | MARSHL-REQ-151, MARSHL-REQ-154, MARSHL-REQ-152, MARSHL-REQ-153, MARSHL-REQ-193, TEST-CAP-5, TEST-CAP-3, TEST-CAP-4 | Epic 14: 14.1 |
| 20 | MARSHL-CAP-50, MARSHL-REQ-38, MARSHL-CAP-51, MARSHL-CAP-52, MARSHL-REQ-39, MARSHL-CAP-61, MARSHL-CAP-62, MARSHL-CAP-63, MARSHL-CAP-75, MARSHL-REQ-40, MARSHL-CAP-76, MARSHL-CAP-77, MARSHL-CAP-126, MARSHL-REQ-41, MARSHL-CAP-127, MARSHL-CAP-128, MARSHL-CAP-129 |  |
| 21 | MARSHL-REQ-192 | Epic 17: 17.3 |
| 22 | MARSHL-REQ-193, MARSHL-CAP-164, MARSHL-CAP-168, MARSHL-REQ-233, MARSHL-REQ-221 |  |
| 23 | MARSHL-REQ-194, MARSHL-CAP-85, MARSHL-CAP-86 |  |
| 24 | MARSHL-CAP-64, MARSHL-REQ-195, MARSHL-CAP-65, MARSHL-CAP-66 |  |
| 25 | MARSHL-CAP-33, MARSHL-CAP-34, MARSHL-CAP-35, MARSHL-CAP-36, MARSHL-CAP-38 |  |
| 26 | MARSHL-REQ-74 |  |
| 27 | MARSHL-REQ-64, MARSHL-REQ-65, MARSHL-REQ-10 | Epic 26: 26.1 |
| 28 | MARSHL-CAP-175, MARSHL-CAP-176, MARSHL-CAP-177, MARSHL-CAP-180, MARSHL-CAP-182, MARSHL-CAP-181, MARSHL-CAP-183, MARSHL-CAP-186, MARSHL-CAP-184, MARSHL-CAP-185, MARSHL-CAP-188, MARSHL-CAP-198, MARSHL-CAP-199, MARSHL-CAP-200, MARSHL-CAP-148, MARSHL-CAP-149, MARSHL-CAP-150, MARSHL-CAP-151, MARSHL-CAP-135, MARSHL-CAP-136, MARSHL-CAP-138, MARSHL-CAP-139, MARSHL-CAP-140 |  |
| 29 | MARSHL-REQ-193 |  |
| 30 | MARSHL-CAP-40, MARSHL-CAP-43, MARSHL-CAP-44 |  |
| 31 | MARSHL-CAP-45 |  |
| 32 | MARSHL-CAP-107, MARSHL-CAP-111, MARSHL-CAP-110, MARSHL-CAP-109, MARSHL-CAP-108, TEST-CAP-4 |  |
| 33 | MARSHL-CAP-180, MARSHL-CAP-182, MARSHL-CAP-175, MARSHL-CAP-176, MARSHL-CAP-220, MARSHL-CAP-221, MARSHL-CAP-222, MARSHL-CAP-223, MARSHL-REQ-35, MARSHL-CAP-19, MARSHL-REQ-80, MARSHL-CAP-50, MARSHL-CAP-51, MARSHL-CAP-52, MARSHL-CAP-61, MARSHL-CAP-62, MARSHL-CAP-75, MARSHL-CAP-76, MARSHL-CAP-224, MARSHL-CAP-225, MARSHL-CAP-227, MARSHL-CAP-228, MARSHL-CAP-226, MARSHL-CAP-78 |  |
| 37 | MARSHL-CAP-25, MARSHL-CAP-26, MARSHL-CAP-28, MARSHL-CAP-29, MARSHL-CAP-27, MARSHL-CAP-32, MARSHL-CAP-30, MARSHL-CAP-31 |  |
| 38 | MARSHL-CAP-53, MARSHL-CAP-54, MARSHL-CAP-55, MARSHL-CAP-56 |  |
| 39 | MARSHL-CAP-171, MARSHL-CAP-172 |  |
| 40 | MARSHL-CAP-115, MARSHL-CAP-122, MARSHL-CAP-116, MARSHL-CAP-117, MARSHL-CAP-118, MARSHL-CAP-119, MARSHL-CAP-120, MARSHL-CAP-121 |  |
| 41 | MARSHL-CAP-67, MARSHL-CAP-68, MARSHL-CAP-71, MARSHL-CAP-69, MARSHL-CAP-70, MARSHL-CAP-72, MARSHL-CAP-73, MARSHL-CAP-74 |  |
| 42 | MARSHL-CAP-242, MARSHL-CAP-243 |  |
| 43 |  | Epic 32: 32.6 |
| 44 | MARSHL-CAP-156, MARSHL-CAP-158 |  |
| 45 | MARSHL-CAP-47, MARSHL-CAP-48 |  |
| 46 | MARSHL-CAP-194, MARSHL-CAP-195, MARSHL-CAP-196, MARSHL-CAP-197 |  |
| 50 | MARSHL-CAP-78, MARSHL-CAP-173, MARSHL-REQ-197, MARSHL-REQ-198, MARSHL-REQ-199, MARSHL-REQ-200 |  |
| 51 | MARSHL-REQ-201, MARSHL-REQ-202, MARSHL-REQ-205, MARSHL-REQ-207, MARSHL-REQ-208 |  |
| 52 | CORE-CAP-6, CORE-CAP-9, CORE-CAP-8, MARSHL-REQ-209 |  |
| 54 | MARSHL-REQ-211 |  |
| 55 | MARSHL-CAP-176 | Epic 28: 28.31, 28.33 |
| 56 | MARSHL-REQ-212 |  |
| 57 | MARSHL-REQ-213 |  |
| 58 | MARSHL-REQ-214 |  |
| 59 | MARSHL-REQ-215 | Epic 58: 58.1 |
| 60 | MARSHL-REQ-216 |  |
| 61 | MARSHL-REQ-217 |  |
| 62 | MARSHL-REQ-218 |  |
| 63 | CORE-CAP-10 |  |
| 64 | MARSHL-REQ-219, MARSHL-REQ-40 |  |
| 65 | MARSHL-REQ-220 |  |
| 66 | MARSHL-REQ-221 |  |
| 67 | MARSHL-REQ-222 |  |
| 68 | MARSHL-REQ-223 |  |
| 69 | MARSHL-CAP-76, MARSHL-CAP-77, MARSHL-REQ-224 |  |
| 70 | MARSHL-REQ-225 |  |
| 71 | CORE-CAP-11, MARSHL-REQ-226 |  |
| 72 | MARSHL-REQ-227 | Epic 67: 67.1 |
| 73 | MARSHL-REQ-228 | Epic 66: 66.1; Epic 72: 72.1 |
| 74 | MARSHL-REQ-152 |  |
| 77 | MARSHL-REQ-229 |  |
| 78 | MARSHL-REQ-230 |  |
| 80 | MARSHL-REQ-231 |  |
| 81 | MARSHL-REQ-193 |  |
| 82 | MARSHL-REQ-42, MARSHL-REQ-43, MARSHL-REQ-44, MARSHL-REQ-22, MARSHL-REQ-23, MARSHL-REQ-31, MARSHL-REQ-36, MARSHL-REQ-37, MARSHL-REQ-11, MARSHL-REQ-12, MARSHL-REQ-13, MARSHL-REQ-14, MARSHL-REQ-33, MARSHL-REQ-10, MARSHL-REQ-81, MARSHL-REQ-9, MARSHL-REQ-26, MARSHL-REQ-6, MARSHL-REQ-65, MARSHL-REQ-48, MARSHL-REQ-105, MARSHL-REQ-107, MARSHL-REQ-108, MARSHL-REQ-109, MARSHL-REQ-122, MARSHL-REQ-140, MARSHL-REQ-88, MARSHL-REQ-93, MARSHL-REQ-134 |  |
| 83 | MARSHL-REQ-230 |  |
| 84 | MARSHL-REQ-232 |  |
| 85 | MARSHL-REQ-233 |  |
| 86 |  | Epic 70: 70.1 |
| 87 | MARSHL-REQ-234, MARSHL-REQ-68, MARSHL-REQ-39, MARSHL-REQ-193, MARSHL-REQ-60, MARSHL-REQ-62, MARSHL-REQ-8, MARSHL-REQ-26 |  |
| 88 | MARSHL-REQ-54 |  |
| 94 |  | Epic 93: 93.1 |
| 97 | MARSHL-REQ-108, MARSHL-REQ-123, MARSHL-REQ-124, MARSHL-REQ-126, MARSHL-REQ-116, MARSHL-REQ-120, MARSHL-REQ-121 |  |
| 99 | MARSHL-REQ-117 |  |
| 100 | MARSHL-REQ-239 |  |
| 101 | MARSHL-REQ-239 |  |
| 102 | MARSHL-REQ-193 |  |
| 103 | MARSHL-CAP-21, MARSHL-CAP-22, MARSHL-REQ-175, MARSHL-REQ-176, MARSHL-REQ-5 |  |
| 104 | MARSHL-REQ-156, MARSHL-REQ-5 |  |
| 106 | MARSHL-REQ-166, MARSHL-REQ-167, MARSHL-REQ-168, MARSHL-REQ-169 |  |
| 107 | MARSHL-CAP-132, MARSHL-REQ-155, MARSHL-REQ-156, MARSHL-REQ-157 |  |
| 108 | MARSHL-REQ-123, MARSHL-REQ-142, MARSHL-REQ-143, MARSHL-REQ-147, MARSHL-REQ-148, MARSHL-REQ-118, MARSHL-REQ-119, MARSHL-REQ-125, MARSHL-REQ-127, MARSHL-REQ-128, MARSHL-REQ-129 |  |
| 110 | CORE-CAP-11, MARSHL-REQ-89, MARSHL-REQ-90, MARSHL-REQ-92, MARSHL-REQ-131, MARSHL-REQ-135, MARSHL-REQ-235, MARSHL-REQ-236, MARSHL-REQ-237, MARSHL-REQ-238 |  |
| 113 | MARSHL-REQ-240, MARSHL-REQ-241, MARSHL-REQ-242, MARSHL-REQ-243, MARSHL-REQ-244, MARSHL-REQ-245 |  |
| 115 | MARSHL-REQ-158, MARSHL-REQ-249, MARSHL-REQ-248, MARSHL-REQ-148, MARSHL-REQ-177, CORE-CAP-13, MARSHL-REQ-60 |  |
| 118 | MARSHL-REQ-253, MARSHL-REQ-254, TEST-CAP-3, TEST-CAP-6, TEST-CAP-7, TEST-CAP-1, TEST-CAP-4, MARSHL-REQ-150 |  |
| 117 | CORE-CAP-14, CORE-CAP-8, MARSHL-REQ-252, CORE-CAP-13, MARSHL-REQ-251, MARSHL-REQ-234, CORE-CAP-12, MARSHL-REQ-250, CORE-CAP-1, CORE-CAP-10, CORE-CAP-5, CORE-CAP-7, MARSHL-REQ-185, TEST-CAP-3, TEST-CAP-6, TEST-CAP-7, MARSHL-REQ-210 | Epic 115: 115.1, 115.2, 115.3, 115.4; Epic 118: 118.1, 118.2 |
| 114 | MARSHL-CAP-208, MARSHL-CAP-227, MARSHL-CAP-23, MARSHL-REQ-148, MARSHL-REQ-158, MARSHL-REQ-177, MARSHL-REQ-246, MARSHL-REQ-247, MARSHL-REQ-248, MARSHL-REQ-249, MARSHL-REQ-250, MARSHL-REQ-251, MARSHL-REQ-252, MARSHL-REQ-253, MARSHL-REQ-254, MARSHL-REQ-60, MARSHL-CAP-206 | Epic 115: 115.3, 115.4; Epic 117: 117.5; Epic 118: 118.2 |
| 116 | MARSHL-REQ-247, MARSHL-CAP-208, MARSHL-CAP-227, MARSHL-CAP-23 | Epic 114: 114.2, 114.3, 114.1; Epic 115: 115.1, 115.2, 115.3, 115.4; Epic 117: 117.1, 117.2, 117.3, 117.4, 117.6, 117.7, 117.8 |
| 119 | MARSHL-REQ-240 |  |
| 127 | TEST-CAP-2 | Epic 19: 19.1 |
| 133 | MARSHL-REQ-78 |  |
| 136 | CORE-CAP-1, CORE-CAP-12, CORE-CAP-15, MARSHL-REQ-256, MARSHL-REQ-255, MARSHL-REQ-156, MARSHL-REQ-5, MARSHL-REQ-70, MARSHL-REQ-71, MARSHL-REQ-57 |  |
| 139 | CORE-CAP-1, CORE-CAP-12, CORE-CAP-16, CORE-CAP-17, CORE-CAP-6, CORE-CAP-7, MARSHL-REQ-263, MARSHL-REQ-264, MARSHL-REQ-193, MARSHL-REQ-265, TEST-CAP-3, TEST-CAP-6, TEST-CAP-7, TEST-CAP-8, MARSHL-REQ-257, MARSHL-REQ-258, MARSHL-REQ-158, MARSHL-REQ-159, MARSHL-REQ-259, MARSHL-REQ-85, MARSHL-REQ-78, MARSHL-CAP-177, MARSHL-CAP-220, MARSHL-REQ-260, MARSHL-REQ-261, MARSHL-REQ-262, MARSHL-REQ-240, MARSHL-REQ-245, TEST-CAP-1, MARSHL-REQ-151, TEST-CAP-2, TEST-CAP-5, MARSHL-REQ-224, MARSHL-REQ-70, MARSHL-REQ-71, MARSHL-REQ-170, MARSHL-REQ-171, MARSHL-REQ-172, MARSHL-REQ-173, MARSHL-REQ-174, MARSHL-REQ-192, MARSHL-REQ-203, MARSHL-REQ-204, MARSHL-REQ-206 |  |
| 140 |  | Epic 139: 139.2, 139.6, 139.19 |

Entry waits kept as notes by ruling (dr), Story 6.5's by ruling (ec) (entry, `after` before, `after` after, the note):

| Entry | Before | After | Note |
| --- | --- | --- | --- |
| 6.5 | ['6.2', '6.4', '2.1'] | ['6.2', '6.4'] | waited on 2.1 (archived Deps, _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md:1757); kept as a note by ruling (ec) |
| 2.7 | ['2.1', '4.1'] | ['2.1'] | waited on 4.1 (archived Deps, _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md:607); kept as a note by ruling (dr) |
| 8.5 | ['8.4', '10.2'] | ['8.4'] | waited on 10.2 (archived Deps, _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md:2157); kept as a note by ruling (dr) |
| 115.4 | ['115.1', '115.2', '117.2'] | ['115.1', '115.2'] | waited on 117.2 (archived Deps, _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md:11639); kept as a note by ruling (dr) |
| 114.2 | ['114.1', '116.1'] | ['114.1'] | waited on 116.1 (archived Deps, _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md:11545); kept as a note by ruling (dr) |
| 114.3 | ['115.3', '115.4', '116.1'] | ['115.3', '115.4'] | waited on 116.1 (archived Deps, _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md:11561); kept as a note by ruling (dr) |

### Plans touched with no `baseline_revision` (none of them changed)

168 of the 415 plans this lane changed carry none (the plans changed by Story 140.1, which is this plan's sibling, included): the two plans of Stories 140.1 and 140.2 and 166 of the 413 other plans. The list has 169 entries: those 168 and `epic-detect-plan/epic-detect-plan.md`, which the name filter matches but which is the epic ticket "Detect & Plan", no plan. The count read at the commit before the rulings (dz) and (ea) were written (162 of 403) is restated here after the review of 2026-12-19 found seven plans missing from it (the last seven entries); no `baseline_revision` was written, changed or inferred (a read of the 416 changed `*-plan.md` files at `e05a1a8692` and at the lane head finds the same 169 without one):

- `story-a-challenge-run-past-its-ceiling-is-checked-with-plan.md`
- `story-the-dispatch-worktree-carries-its-own-scope-neve-plan.md`
- `story-a-done-spec-halts-unless-follow-up-is-true-plan.md`
- `story-harness-done-is-cap-4-only-never-another-session-plan.md`
- `story-a-refused-landing-whose-story-has-since-landed-r-plan.md`
- `story-the-landing-line-lists-every-surface-the-ci-mast-plan.md`
- `story-the-landing-heal-unions-appended-team-memory-hub-plan.md`
- `story-a-refresh-pushes-its-own-fast-forward-to-main-wi-plan.md`
- `story-a-landing-reuses-its-verified-verdict-when-only-plan.md`
- `story-the-fix-turn-s-redaction-never-hangs-the-supervi-plan.md`
- `story-bmad-loop-s-repo-skills-match-the-installed-pack-plan.md`
- `story-every-spec-folder-accepts-a-6-11-bmad-spec-updat-plan.md`
- `story-a-forward-dependent-story-is-structurally-non-ac-plan.md`
- `story-a-permanent-detector-prevents-recurrence-plan.md`
- `story-an-unparseable-epics-format-is-reported-honestly-plan.md`
- `story-every-station-s-epics-doc-is-swept-for-forward-e-plan.md`
- `epic-detect-plan/epic-detect-plan.md`
- `story-every-marshal-requirement-cites-a-capability-the-plan.md`
- `story-dead-scaffolding-is-archived-never-deleted-plan.md`
- `story-stale-pointers-and-off-convention-layouts-are-co-plan.md`
- `story-templated-fiction-is-replaced-with-real-content-plan.md`
- `story-the-front-door-names-the-environment-a-roster-st-plan.md`
- `story-the-board-answers-how-much-is-left-added-2026-08-plan.md`
- `story-a-codex-dispatch-profile-launches-codex-once-its-plan.md`
- `story-an-antigravity-dispatch-profile-launches-agy-onc-plan.md`
- `story-marshal-completes-the-tracked-skill-links-in-a-l-plan.md`
- `story-marshal-merges-its-mcp-entry-into-the-tracked-mc-plan.md`
- `story-the-advisory-lock-holds-against-every-contender-plan.md`
- `story-the-devin-dispatch-profile-launches-the-installe-plan.md`
- `story-the-loop-home-root-resolves-in-one-leaf-function-plan.md`
- `story-every-local-branch-read-names-the-full-ref-plan.md`
- `story-every-remote-tracking-read-names-the-full-ref-plan.md`
- `story-a-dependency-on-another-station-s-story-holds-a-plan.md`
- `story-a-dispatch-worktree-is-its-own-project-root-plan.md`
- `story-a-landing-marks-the-plan-done-and-reads-no-feed-plan.md`
- `story-deploy-s-spec-promotion-recover-spec-refresh-fee-plan.md`
- `story-factory-dispatch-and-drain-run-one-ticket-on-the-plan.md`
- `story-factory-spin-refuses-by-name-and-the-loop-homes-plan.md`
- `story-marshal-planning-chain-regenerate-retires-with-i-plan.md`
- `story-marshal-s-build-session-rules-are-overrides-and-plan.md`
- `story-marshal-s-skill-projection-takes-agents-skills-a-plan.md`
- `story-one-resolver-and-one-reader-for-the-planning-sto-plan.md`
- `story-one-table-maps-every-ticket-status-built-among-t-plan.md`
- `story-the-challenge-stages-read-the-ticket-tree-plan.md`
- `story-the-drain-drops-its-v6-sprint-ledger-fallback-an-plan.md`
- `story-the-fleet-scan-reads-the-ticket-tree-and-dates-t-plan.md`
- `story-the-kit-s-ticket-tree-builder-writes-what-a-read-plan.md`
- `story-the-overlap-guard-and-the-cross-station-advisory-plan.md`
- `story-the-seed-model-follows-the-v7-store-and-the-mark-plan.md`
- `story-the-station-policy-lives-in-the-initiative-folde-plan.md`
- `story-the-story-feed-and-the-story-key-come-from-the-t-plan.md`
- `story-the-test-matrix-reads-the-initiative-and-runs-fr-plan.md`
- `story-the-testing-kit-builds-a-ticket-tree-a-test-can-plan.md`
- `story-the-plans-and-entries-of-marshal-s-initiative-pa-plan.md`
- `story-the-requirement-lines-of-marshal-s-initiative-pa-plan.md`
- `story-a-landing-reaches-the-spec-surface-verdict-throu-plan.md`
- `story-marshal-finds-the-checkout-and-the-loop-home-thr-plan.md`
- `story-marshal-mcp-registers-every-tool-it-lists-and-a-plan.md`
- `story-marshal-s-forge-repository-is-the-root-of-record-plan.md`
- `story-a-marshal-test-fails-never-skips-when-the-tree-i-plan.md`
- `story-a-package-half-test-that-opens-a-repository-file-plan.md`
- `story-marshal-s-suite-runs-as-a-package-local-half-and-plan.md`
- `story-the-change-closes-on-a-reconciled-marshal-spec-s-plan.md`
- `story-the-four-largest-landing-and-challenge-test-modu-plan.md`
- `story-a-genuinely-unrecoverable-run-still-degrades-hon-plan.md`
- `story-a-null-harness-run-id-recovers-by-filesystem-dis-plan.md`
- `story-adapter-probe-with-a-machine-scoped-record-plan.md`
- `story-conformance-smoke-in-an-ephemeral-home-plan.md`
- `story-entry-file-family-drift-check-detect-only-plan.md`
- `story-projection-drift-detection-that-can-actually-fai-plan.md`
- `story-skill-tree-projection-plan.md`
- `story-the-conformance-matrix-plan.md`
- `story-tool-surface-rendering-and-preflight-probe-added-plan.md`
- `story-upstream-contribution-register-plan.md`
- `story-every-sweep-refusal-names-its-next-step-and-the-plan.md`
- `story-the-delete-refusing-test-hook-ignores-the-machin-plan.md`
- `story-the-sweep-s-delete-is-tested-against-a-real-orig-plan.md`
- `story-the-sweeper-keeps-a-branch-whose-archive-twin-is-plan.md`
- `story-the-sweeper-names-a-way-out-of-each-refusal-and-plan.md`
- `story-a-loop-agent-cannot-mutate-repo-wide-git-state-a-plan.md`
- `story-a-stale-loop-home-cannot-be-spun-added-2026-08-0-plan.md`
- `story-marshal-admits-bmad-loop-0-13-and-caps-the-harne-plan.md`
- `story-seed-check-judges-the-paths-the-manifest-means-n-plan.md`
- `story-seed-check-probes-its-tools-at-once-and-says-whe-plan.md`
- `story-a-retired-story-branch-is-not-a-push-failure-plan.md`
- `story-unpushed-work-is-measured-by-tip-never-by-name-plan.md`
- `story-a-baseline-can-be-stamped-for-one-spec-plan.md`
- `story-a-moved-contract-reconciles-only-the-paths-it-na-plan.md`
- `story-a-spec-cannot-declare-a-surface-it-has-no-contra-plan.md`
- `story-the-34-drift-findings-are-reconciled-or-recorded-plan.md`
- `story-the-no-baseline-ungoverned-and-stale-allowlist-f-plan.md`
- `story-the-presumed-set-is-worked-down-by-measurement-plan.md`
- `story-the-producer-reconciles-the-surface-it-drifts-ad-plan.md`
- `story-phase-0-mechanical-debt-to-zero-before-any-seman-plan.md`
- `story-phase-1-every-remaining-story-gets-a-cited-verdi-plan.md`
- `story-phase-2-the-five-completed-stations-audited-at-e-plan.md`
- `story-phase-2b-all-61-dreams-dispositioned-plan.md`
- `story-phase-3-decomposition-only-behind-a-landed-gate-plan.md`
- `story-phase-4-the-operator-resumes-on-measured-artifac-plan.md`
- `story-a-challenge-run-has-a-ceiling-and-audit-a-sectio-plan.md`
- `story-a-challenge-that-did-not-fully-run-never-reads-a-plan.md`
- `story-an-accepted-finding-travels-the-chain-s-only-wri-plan.md`
- `story-dispatch-runs-the-readiness-stage-before-the-dev-plan.md`
- `story-each-stage-names-its-standard-and-decompose-read-plan.md`
- `story-marshal-factory-challenge-runs-a-fresh-context-r-plan.md`
- `story-one-audit-sweep-reports-where-the-fleet-stands-plan.md`
- `story-resolve-writes-only-marshal-s-spec-and-prints-th-plan.md`
- `story-the-challenge-policy-block-configures-the-challe-plan.md`
- `story-the-challenge-session-carries-no-house-context-c-plan.md`
- `story-the-challenger-checks-its-preconditions-before-i-plan.md`
- `story-the-challenger-model-is-a-claude-entry-of-marsha-plan.md`
- `story-the-drift-stage-reads-an-epic-s-code-against-its-plan.md`
- `story-the-first-fleet-audit-runs-and-lands-its-residue-plan.md`
- `story-both-cli-contradictions-are-decided-not-flagged-plan.md`
- `story-no-document-still-frames-it-as-a-separate-thing-plan.md`
- `story-one-canonical-epics-md-with-landed-story-identit-plan.md`
- `story-one-contiguous-fr-space-and-every-installer-only-plan.md`
- `story-one-dashboard-row-and-no-code-reference-to-the-r-plan.md`
- `story-merge-tree-conflict-paths-reads-git-s-own-confli-plan.md`
- `story-a-ledger-only-conflict-is-healed-by-a-merge-of-o-plan.md`
- `story-fleet-picture-names-a-stale-primary-checkout-not-plan.md`
- `story-fr-144-fr-147-trace-to-the-capabilities-the-fold-plan.md`
- `story-every-marshal-capability-carries-a-marker-that-m-plan.md`
- `story-marshal-s-public-contract-is-one-companion-and-a-plan.md`
- `story-coverage-is-measured-on-all-eight-stations-befor-plan.md`
- `story-dated-planning-artifacts-are-machine-classifiabl-plan.md`
- `story-declared-python-floor-equals-the-tested-floor-plan.md`
- `story-every-caller-and-ci-lane-follows-the-convergence-plan.md`
- `story-no-artifact-survives-that-the-toolchain-no-longe-plan.md`
- `story-one-test-suite-vocabulary-across-the-fleet-plan.md`
- `story-the-operating-model-standard-is-6-12-accurate-an-plan.md`
- `story-the-policy-rule-names-the-four-layers-the-code-f-plan.md`
- `story-a-missing-purge-list-keeps-a-preserve-tag-local-plan.md`
- `story-a-station-left-out-of-a-kernel-guard-is-left-out-plan.md`
- `story-every-core-test-module-that-reads-the-repository-plan.md`
- `story-one-function-answers-the-root-of-record-and-the-plan.md`
- `story-the-core-spec-says-what-the-leaf-is-and-carries-plan.md`
- `story-the-flag-reader-s-tests-run-from-the-package-alo-plan.md`
- `story-the-kernel-specs-are-reconciled-and-stamped-once-plan.md`
- `story-the-leaf-s-public-surface-is-written-down-and-th-plan.md`
- `story-the-kit-s-branch-guards-default-to-the-remote-tr-plan.md`
- `story-the-station-tests-lane-picks-suites-from-the-rem-plan.md`
- `story-the-tea-generator-links-a-story-to-a-test-file-b-plan.md`
- `story-the-testing-kit-s-own-suite-runs-in-ci-plan.md`
- `story-the-testing-charter-says-what-was-built-and-carr-plan.md`
- `story-the-testing-kit-s-suite-runs-without-the-host-an-plan.md`
- `story-three-open-rows-close-classify-is-total-the-live-plan.md`
- `story-the-tier-map-names-cursor-models-before-any-unat-plan.md`
- `story-cap-4-s-own-feed-sync-guards-missing-keys-too-no-plan.md`
- `story-derived-context-and-output-roll-out-fleet-wide-plan.md`
- `story-difficulty-tiers-route-across-providers-and-pool-plan.md`
- `story-output-caveman-compresses-dispatch-sessions-too-plan.md`
- `story-parallel-dispatch-fan-out-when-deps-and-surfaces-plan.md`
- `story-planning-graph-is-proven-live-for-dispatch-exten-plan.md`
- `story-planning-graph-retrieval-behind-the-scribe-seam-plan.md`
- `story-savings-telemetry-in-journals-and-status-plan.md`
- `story-the-model-cost-catalog-makes-spend-legible-in-do-plan.md`
- `story-the-pinned-wrapped-vs-unwrapped-benchmark-plan.md`
- `story-the-structure-graph-reference-is-wired-for-spin-plan.md`
- `story-verify-fail-terminalization-and-transient-auto-r-plan.md`
- `story-wire-is-dead-for-cursor-specifically-copilot-is-plan.md`
- `story-the-7-non-marshal-stations-stop-overriding-conte-plan.md`
- `story-a-dev-pass-receives-relevant-team-memory-feedbac-plan.md`
- `story-a-recall-miss-or-failure-injects-nothing-sits-be-plan.md`
- `story-a-review-pass-sees-the-same-feedback-the-dev-pas-plan.md`
- `story-fleet-picture-watch-and-status-read-the-ticket-t-plan.md`
- `story-managed-region-upgrades-sits-behind-a-kill-switc-plan.md`
- `story-operating-model-as-data-sits-behind-a-kill-switc-plan.md`
- `story-the-recall-injection-is-its-own-context-layer-si-plan.md`
