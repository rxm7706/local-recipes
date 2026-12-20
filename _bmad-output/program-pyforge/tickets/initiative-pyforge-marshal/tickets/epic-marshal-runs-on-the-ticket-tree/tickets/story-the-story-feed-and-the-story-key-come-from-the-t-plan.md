---
title: '139.4: the story feed and the story key come from the ticket tree'
type: chore
ticket: 4
created: '2026-12-12'
status: done
story: 139-4-the-story-feed-and-the-story-key-come-from-the-ticket-tree
spec: spec-pyforge-marshal
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/identity.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_deps.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/tests/unit/", "src/shared/packages/pyforge-marshal/tests/meta/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/fleet-drain-queue.yaml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_prelaunch.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-one-resolver-and-one-reader-for-the-planning-sto.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-the-testing-kit-builds-a-ticket-tree-a-test-can.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md
  - _bmad/method/scripts/tickets.py
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred:
  - "Story 139.2: drain --plan still refuses each queued ticket with MRS-DISP-005 (no tracked story spec), and a single marshal factory dispatch still reads the v6 story spec; the launch precondition, the prompt and the result read are Story 139.2's."
  - "Story 139.2: gather_fleet_missing_spec_escalations (cli/dispatch.py, read by marshal status) still reads the v6 ledger; on the converted tree its ledger read fails and it skips the station, until the tracked story spec it looks for is replaced by the ticket's story file."
  - "Story 139.6 (owner named by the lead session when Story 139.4 closed; low severity; `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5719` and `:6813`): the v6 ledger read in plan_station_cycle stays for a checkout without the station's initiative (the ~400 drain tests' fixtures); it retires with the Story that retires the ledger, and those fixtures move to kit-built stores. The separate review found no owning Story for it in Epic 139; the lead session named Story 139.6, which retires the fallback or names the Story that does. All eight stations hold an initiative folder, so on the converted tree the fallback never fires."
  - summary: >-
      The ticket feed reads only the canonical checkout's working tree. The v6 feed read `origin/main`'s copy of the
      ledger when the primary checkout was not a clean, unmoved main, so a sibling station's promotion showed in a
      campaign whose primary checkout sat stale, dirty or on another branch; the ticket feed has no such read.
    evidence: |-
      2026-12-12, the separate review of Story 139.4. The feed starts at `station_initiative(repo_root, slug)` in
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` at line 5696 and reads the working tree of `repo_root`. The v6 read is in the same file at
      lines 4796 to 4808 (Story 51.9): it trusts the local read only when the primary checkout is a clean main and
      reads `origin/main`'s ledger otherwise. Owner: Story 139.6.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5696
    severity: medium
  - summary: >-
      `TicketFeed.total` is `len(reader)`, and no test pins that number.
    evidence: |-
      2026-12-12, the separate review of Story 139.4. `build_ticket_feed` returns `total=len(reader)` at line 1370 of
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py`. The review names no owner Story.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py:1370
    severity: low
  - summary: >-
      In the drain plan, the wiring of the entry text, the source of the binding and the rows of the reader have no
      test.
    evidence: |-
      2026-12-12, the separate review of Story 139.4. The prose-park read in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py` starts at line 834
      (`find_ticket_prose_park`). The binding is also Story 139.2's.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py:834
    severity: low
  - summary: >-
      The finding `MRS-DRAINPLAN-005` says "tracked ledger" for a failure of the ticket tree.
    evidence: |-
      2026-12-12, the separate review of Story 139.4. The message at line 993 of `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py` reads
      "cannot read the tracked ledger at ..." for `cycle.ledger_error`, which on the ticket tree is a failure of the
      ticket tree. The review names no owner Story.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py:993
    severity: low
  - summary: >-
      `--stories` refuses a key of the form `<station>:<ref>`, which the Story's When describes.
    evidence: |-
      2026-12-12, the separate review of Story 139.4. The explicit `--stories` backlog is built at line 5714 of
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` (`explicit_story_backlog`). The review names no owner Story.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5714
    severity: low
---

<intent-contract>

## Intent

**Problem:** a drain reads which stories exist, their order and their status from the tracked v6 ledger
(`sprint-status-ledger.yaml`, through the harness seam's `bmad_loop.sprintstatus.load`) and orders them by the
`**Deps:**` fields of `epics.md`. After the conversion neither file is where marshal reads it: each station's stories
are tickets of its initiative, each keeping its old ledger key as `v6_key`, and a reference such as `1.1` exists in
every station's initiative, so a reference read without its station is ambiguous.

**Approach:** when a station's initiative folder exists, the drain's feed is `pyforge.core.ticket_tree`: `status`
gives every ticket's status and `after`, `next_tickets` gives the script's build order and its groups, and
`read_statuses` with `v6_keys` gives the reader's rows and the old keys without a process. A story is its station and
its reference (`<station>:<epic>.<entry>` where one string carries both). The set a drain may start is the script's
`ready_to_start`, narrowed to tickets whose every prerequisite is `done`; each startable ticket's `surface` and
`difficulty` are read from its story file's frontmatter, and one that declares no `surface` is named and not started.
Skip policies and order overrides resolve their keys through `v6_key` or take the new form. The pre-launch
predicates take their keys and text from the same feed. Tests first, red.

Ledger key: `139-4-the-story-feed-and-the-story-key-come-from-the-ticket-tree`. Type / Effort / Deps: chore / L /
S-139.1, S-139.3 (both built and under review; on this lane's provisional base `b04c01cc82`). Flag: none (a chore).

### Readings this Story makes

1. **Which feed a checkout reads.** The ticket tree is the feed of a station whose initiative folder
   (`pyforge.core.planning_store.initiative_dir` of the canonical checkout) exists; that is every station on the
   converted tree. A checkout with no such folder keeps the v6 ledger read unchanged: it is the shape of the
   ~400 drain tests that build a v6 fixture, and of no live checkout after the move. This is no feature flag (no
   switch an operator sets; the tree decides), and the v6 read retires with the Stories that retire the ledger
   (*For the lead*, below).
2. **The feed's rows.** `status` (script) gives `ref`, `status`, `state` and `after` for every ticket; the statuses
   the drain carries are `(ref, status or state)`. `next_tickets` gives `ready_to_start` in the script's build order;
   a prerequisite is met only when it is `done` (the script also counts `in-review` and `built`, ruling (aw) and the
   Epic's HARD boundary), so a ready ticket with any prerequisite not `done` is held and named with what it waits on.
   An `after` value is a sibling's id (relative to the row's own epic id), `<epic id>.<entry id>`, or an epic's slug
   (met when that epic's status is `done`). `ready_to_refine` is named, never started.
3. **Completeness (AD-38).** `M` is the number of tickets in the reader's rows (`read_statuses`, the raw records,
   counted before any key parsing); every ticket the script's rows and the reader's rows do not both carry, and
   every reference that does not normalize to a story key, is a registered `MRS-IDENT-001` finding ("unresolved
   story reference") naming it, so `N < M` is never silent. No new code: AD-38's own finding is AD-23's
   `MRS-IDENT-001`.
4. **A key without its station refuses.** `identity.parse_ticket_key` takes only `<station>:<epic>.<entry>`; a bare
   reference raises `MalformedStoryKeyError` carrying `MRS-IDENT-001`. Every feed function takes the station. Inside
   one station's drain the queue still carries the bare reference beside its slug, as it carried the bare ledger key.
5. **v6 keys and the new form in the queue file.** A `skip_policies` entry's `story` and an `order_overrides` key is
   resolved through the station's `v6_keys`; a key in the new form names its station, which must be the entry's. Any
   other key is an `MRS-IDENT-001` finding and resolves to nothing (never a guess by normalizing a v6 key's prefix).
6. **The queue file follows the store.** `queue_config_path` answers the marshal initiative's
   `fleet-drain-queue.yaml` when that initiative exists (the converted twin the Surface names), else the v6 path.
   The file itself does not change: its skip policies are written with v6 keys and still skip their tickets.
7. **The story file's path.** The script's row names the ticket's epic folder and its story file; the drain composes
   `initiative_dir(...)/tickets/<epic>/tickets/<file>`, the layout `tickets.py` reads, and reads `surface` and
   `difficulty` from its frontmatter with the parsers the story spec read them with (`spec_surface`,
   `spec_difficulty`). A ticket with no story file (`planned`) declares no surface. One process per ticket (`find`)
   would cost ~10 s per ticket on the live tree (measured: `status` 11.7 s, `next` 10.3 s wall on this machine).
8. **The pre-launch predicates.** `unmet_deps` and `inert_override_keys` already take whatever keys the feed hands
   them (they compare normalized keys and raw strings); on the ticket feed they receive references, a graph built
   from `after`, and the resolved override list. The prose-park scan gains `find_ticket_prose_park`: the ticket's
   story file (its `<intent-contract>` skipped as before) and its entry's `description` and `notes`. The binding
   check reads a ticket's plan when one exists (what Story 139.2's verification binds to), else nothing, which is
   `MRS-GATE-010` as it is today for a story with no tracked spec.
9. **What stays for Story 139.2.** The launch precondition (`find` in place of a tracked story spec), the prompt and
   the result read are Story 139.2's: a single `marshal factory dispatch` and each queued ticket's
   `MRS-DISP-005` refusal in `drain --plan` (no tracked story spec) are unchanged here.
10. **AD-23 and AD-38.** Their text lives in the architecture file under the initiative, which this lane may not
    commit (the provisional base's rule); the amended text is in *Result* for the lead to render.

### Living CAP citations

- spec-pyforge-marshal:MARSHL-CAP-307 (ready 2026-12-06, re-derived 2026-12-07): the feed, the key, `v6_key`, the narrowed
  start set, the declared surface, skip policies and order overrides.
- spec-pyforge-marshal:MARSHL-CAP-187 and MARSHL-CAP-274 (realized): the drain's queue and `drain --plan`. AD-23 and AD-38 amended
  by this change (text handed back); no other AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red; read every verdict from its exit code.
- Reach the store only through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`; build fixture stores
  with `pyforge.testing_kit.ticket_store`.

**Never:**
- Never commit under `_bmad-output/` except this plan; never edit a `tickets.toml`, `SPEC.md`, memlog, ledger or Dream.
- Never run the script's `mark`, `marshal factory spin`, `dispatch`, `drain`, `attach` or `resume` for real.
- Never touch the other marshal lane's files (`cli/spin.py`, `cli/init.py` beyond Story 139.10's preflight hunk,
  `cli/refresh.py`, `core/refresh.py`, `cli/status.py`, `core/status.py`, `cli/main.py`, `cli/config.py`,
  `core/policy.py`, `cli/gate.py`, `core/gate.py`, `adapters/vcs_git.py`).

## Acceptance Criteria

**Given** the feed is read from the v6 ledger and ordered by `epics.md`'s Deps; a story key is `<epic>.<seq>` beside
its station; after the conversion `1.1` exists in each initiative and each entry keeps its old key as `v6_key`
**When** the feed is `pyforge.core.ticket_tree` for the station's initiative; a story is `<station>:<epic>.<entry>`;
`v6_keys` resolves an old key; the start set is `ready_to_start` narrowed to `done` prerequisites; `surface` and
`difficulty` come from the story file; skip policies and order overrides resolve through `v6_key` or the new form;
the pre-launch predicates take their keys and text from the feed
**Then** unit tests on kit-built stores: two initiatives holding `1.1` resolve to two stories and no call resolves a
reference without its station; a `v6_key` resolves and an unknown one is a registered finding; `drain --plan` lists
the startable tickets in the script's build order, leaves out one whose prerequisite is `built`, names one under
`ready_to_refine`; an entry the reader's rows lack is a completeness finding; a skip policy with a v6 key still skips;
a startable ticket with no declared `surface` is named and not started
**And** a live-tree test: in each of the nine initiatives every `v6_key` maps to exactly one reference; no marshal
module outside the harness seam imports `bmad_loop.sprintstatus`; AD-23's and AD-38's amended text (handed back);
both marshal suites hold no failing id the start lacked, and `lint-types` exits 0

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-307; FR-257; MARSHL-CAP-187 and MARSHL-CAP-274 realized; AD-23 and AD-38 amended.
- Dream: `docs/dreams/pyforge-marshal.md`, "Marshal runs on the ticket tree" (2026-12-06) and "The operator's
  answers reach marshal's part of the move" (2026-12-07); `docs/dreams/pyforge-steward.md`, rulings (ag), (ah),
  (ai), (aw), (cb) and (ce).
- Epic: Epic 139, wave 2 of the execution branch; lane `v7-w2-marshal-b`, cut from the provisional base
  `b04c01cc82`, building Stories 139.4 and 139.10 in turn.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.

## Verification

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/unit/test_ticket_feed.py src/shared/packages/pyforge-marshal/tests/meta/test_sprintstatus_stays_in_the_harness_seam.py -q`
- `pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/unit/test_drain_reads_the_ticket_tree.py -q -m live_tree` (with `PYTHONPATH=src/shared/packages/pyforge-marshal/src:scripts`)
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` and `pyforge-marshal-live-test`: no failing id the start commit lacked.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q`
- `pixi run --frozen -e pyforge-guild lint-types`

</intent-contract>

## Result

**Built** (commits `c6b62cebed`, `c9a27d7015`; the plan `84751fb5f6`):

- `core/identity.py`: `TicketKey`, `station_name`, `ticket_key`, `parse_ticket_key`, `render_ticket_key`,
  `sibling_key` and `unresolved_reference_finding` (`MRS-IDENT-001`). A reference without its station never resolves.
- `core/dispatch_fleet.py`: `TicketDeclaration`, `TicketFeed`, `build_ticket_feed`, `ticket_backlog`,
  `resolve_queue_key`, `resolve_queue_keys`, `resolve_station_skips`, `TICKET_CLOSED_STATUSES`; `queue_config_path`
  answers marshal's initiative when it exists.
- `core/dispatch_prelaunch.py`: `find_ticket_prose_park` (the story file, its `<intent-contract>` skipped, then the
  entry's `description` and `notes`).
- `cli/dispatch.py`: `station_initiative` and `read_station_ticket_feed`; `plan_station_cycle` reads the ticket feed
  when the station's initiative exists (skips and overrides resolved, the script's build order, the graph from
  `after`, surfaces from the story files' declarations); the cycle emits the feed's findings; `--stories` reads the
  feed.
- `cli/drain_plan.py`: the station payload carries `feed: ticket-tree` and `tickets` (`total`, `startable`, `held`
  with `waiting_on`, `ready_to_refine`, `no_surface`); the inert-override check takes the resolved list; the serial
  graph is the feed's; prose parks read the story file and the entry through `find`; the binding reads the plan.
- Tests: `tests/unit/test_ticket_feed.py` (20, package half), `tests/meta/test_sprintstatus_stays_in_the_harness_seam.py`
  (2, package half), `tests/unit/test_drain_reads_the_ticket_tree.py` (13, `live_tree`: a kit-built store run through
  `run_fleet_drain --plan` with the real script, and the tracked store's nine initiatives).
- Outside the Surface: `c9a27d7015` moves 84 line anchors of the pyforge-marshal skill
  (`.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` and `provenance-map.json`) to their defs' new lines,
  found by name; without it `tests/meta/test_skf_domain_skill.py` gains two failing ids (the precedent: `073df077b2`).

**Red first** (logs in the lane's scratch, `logs/`): `red-139-4-collect.log`, the package tests fail at collection
(`ImportError: cannot import name 'TicketKey'`); `red-139-4-live.log`, the live tests on the base's source, 4 failed
(the drain payload, the no-surface ticket, the v6-key skip, the reader's statuses) and 9 passed (the tracked store's
per-initiative checks, which test data the base already holds); `red-139-4-meta-planted.log`, the seam meta-test on a
scratch copy with a planted `bmad_loop.sprintstatus` import reds `core/status.py:2292`, exit 1.

**Bar:** start `b04c01cc82`: package half 12 failing ids, live half 117. Final `c9a27d7015`: package 12, live 117;
new none, repaired none. 22 package ids and 13 live ids added, all passing; none removed. An intermediate run on
`c6b62cebed` had live 119 (the two `test_skf_domain_skill` anchor ids), fixed by `c9a27d7015`. The store guard
(`tests/scripts/test_planning_store_has_one_resolver.py`) exit 0; `lint-types` exit 0.

**For the lead:**

1. AD-23 (architecture file, `### AD-23`, end of its *Rule* bullet), proposed: "*(Amended 2026-12-12, marshal Story
   139.4, MARSHL-CAP-307:)* after the move a story is a ticket of its station's initiative and its key is the pair
   `<station>:<epic>.<entry>` (`identity.TicketKey`); `identity.parse_ticket_key` takes only that form, and a reference
   is never resolved without its station. An old ledger key resolves only through the initiative's `v6_key`, never by
   normalizing its numeric prefix. `<epic>.<entry>` keeps this rule's grammar, its suffix included."
2. AD-38 (`### AD-38`, end of its *Rule* bullet), proposed: "*(Amended 2026-12-12, marshal Story 139.4:)* on the
   ticket tree `M` is the number of rows the reader (`pyforge.core.ticket_tree.read_statuses`) gives for the
   initiative, counted before any key is parsed; each record the script's rows and the reader's rows do not both
   carry, each reference that is no story key and each queue-file key that resolves to nothing is an `MRS-IDENT-001`
   finding naming it."
3. Should the v6 ledger read retire now? Recommendation: no; it retires with the Story that retires the ledger, and
   the drain fixtures move to kit-built stores then (deferred above).
4. Is the off-Surface anchor commit `c9a27d7015` accepted? Recommendation: yes; any change to `cli/dispatch.py` moves
   those anchors, and the other marshal lane's changes to anchored files will need the same move at merge.

### Reviews and `done`, 2026-12-12 (the lead session)

**One review round.** The separate review of the lane `v7-w2-marshal-b` (head `9adcd130a1`) passed Stories 139.4 and
139.10 with no send-back.

**What the review measured (the reviewer's figures).** Package suite A: exit 1, 14143 tests, 7 failed, all
`test_dispatch_cfe_commit` and all in the base's list (the base's other 5 ids depend on `PATH` and pass under
`pixi run`). Package suite B: exit 0, 32 passed, 4 skipped. The live tree: exit 1 with 117 ids (86 failed and 31
errors), the same set as the base, no new id. `ruff`, `ruff format` and `mypy` on pyforge-marshal: exit 0 (the reviewer
did not run the full `lint-types` task). The store guard: exit 0. Mutations of Story 139.4: 14 killed and 5 survive
(M5c, M5d, M14, M18 and M19). Also noted, not deferred: the seam meta-test misses
`importlib.import_module("bmad_loop.sprintstatus")`, and the prose-park entry-text path was not proven end to end.

**The lead session's decisions on this Story**, made under the operator's standing word of 2026-12-11, 'Pre-approve,
keep final gate (Recommended)' (they are not the operator's words):
- This Story keeps the v6 ledger read where a checkout holds no initiative folder for the station. All eight
  stations have one, so it never fires on the converted tree. MARSHL-CAP-307 gains the builder's sentence. The owner of
  retiring the read is Story 139.6, which retires it or names the Story that does.
- `MRS-IDENT-001` serves as the completeness finding, since the Then names no code and `contract.md` classes the code
  unevaluable.
- The two lines of `core/verdict.py` that Story 139.10 added are required, and the commits that move the
  pyforge-marshal skill's line anchors are accepted (the review found `SKILL.md` byte-identical after masking the
  line numbers, and 171 anchors that resolve); the anchors need one rebuild after both marshal lanes have landed.
- The lead session applies the two rows of `contract.md` (see Story 139.10's plan) and the amendments of AD-23 and
  AD-38 in the architecture file, from this Result's earlier "For the lead" items 1 and 2.

**Commits on the wave's branch.** First `6bf6f542f5` (the plan), then `f6bd12c2d2` (the feed, the key and their
tests) and `ad68fb70bd` (the skill's line anchors); last `3b9aca4991` (the plan in review).

**What stays open.** Eight deferrals in the front matter: the plan's own three and five added by the review. Of the
review's, one is medium (the ticket feed reads only the canonical checkout's working tree; owner Story 139.6) and four
are low (`total=len(reader)` not pinned; the drain plan's untested wiring; the `MRS-DRAINPLAN-005` wording;
`--stories` refusing `<station>:<ref>`). The plan's own: two are Story 139.2's, and the third, the v6 ledger fallback
(low), has Story 139.6 as owner. There is no operator-run proof.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-b` from the Story's text in the archived `epics.md`, released by
  ruling (cb), built with Story 139.10 in one session under ruling (ce). `draft`, then `ready-for-dev`, then
  `in-progress` as the tests were written red.
- 2026-12-12: built (`c6b62cebed`, `c9a27d7015`); `in-review` for the separate review.
- 2026-12-12: the separate review passed (one review round, no send-back); the third deferral names Story 139.6 as owner and five deferrals are added from the review; closed `done` by the lead session's bookkeeping.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-257` (FR-257). Restored: `MARSHL-REQ-257` from `archive-v6/epics.md` line 12856 (Story 139.4's `**FR/AD:**` line: `FR-257`).
