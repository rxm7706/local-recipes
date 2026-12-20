---
title: "the guild initiative passes v7's ticket trace"
type: chore
ticket: 4
status: done
created: '2026-12-19'
story: 166-4-the-guild-initiative-passes-v7-s-ticket-trace
spec: spec-pyforge-steward
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-steward-s-converted-history-and-the-guild-initia/epic-steward-s-converted-history-and-the-guild-initia.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - docs/dreams/pyforge-steward.md
---

# Plan: the guild initiative passes v7's ticket trace (Story 166.4, STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-200)

## Intent

**Problem:** after the fold of the four governance Specs (steward Story 164.10), `initiative-pyforge-guild` held 30
requirement ids (`GLDCHR` 8, `GATCOV` 4, `FTFLAG` 7, `CHNSTN` 11) and no epic and no entry, so `tickets.py trace` read all
30 as uncovered. The mechanisms that enforce the four Specs were built by Stories of the stations, in other initiatives,
and v7 writes no cover across initiatives. What covers a guild capability was the operator's question.

**Approach:** the session path of operator ruling 2026-12-18 (dg), on lane branch `v7c-guild`. The build first stopped at
the Story's first step, "Answer first", and handed the operator the evidence and a proposal for each id. The operator
answered on 2026-12-19: ruling (dx), 'Guild epics per Spec (Recommended)', and ruling (dy), 'Dropped (Recommended)'
(recorded on `docs/dreams/pyforge-steward.md` by the lead). The build then wrote what they say: four epics in the guild
initiative, one for each Spec; one entry for each station Story that built a mechanism, its plan citing that Story's plan
as evidence and moved to `done` through `tickets.py mark`; one `Parked:` Notes line; one `Dropped:` Notes line; and a steward
test that fails on a cover whose ticket names no enforcing work. No requirement line, id or station ticket changed, so no
decision entry went on the memlog (one `Surface reconcile` event did).

## Boundaries & Constraints

**Always:** the 30 ids declared the same before and after; a cover only where an archived Story line proves it and an entry
names the Story that built the work; every `Parked:` and `Dropped:` id named one by one, citing the ruling.

**Never:** a minted, split or renumbered requirement id; a change to a guild requirement line; a station ticket's status or
cover; another plan's `status` or any plan's `baseline_revision`; a Dream, an `archive/` or `archive-v6/` file; any other file
of steward's initiative (Epic 166's `undeclared_after` on Story 165.9 stays the steward lane's); a `done` written by hand.

## Acceptance Criteria

The story file's sixteen EARS clauses (`story-the-guild-initiative-passes-v7-s-ticket-trace.md`, section Requirements)
are the criteria; this plan does not restate them. Each is checked under Verification and its evidence is in Result.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-steward pyforge-steward-test` -- expected: exit 0

**Manual checks:**

- `uv run --no-cache _bmad/method/scripts/tickets.py trace _bmad-output/program-pyforge/tickets/initiative-pyforge-guild`
  exits 0 with `clean: true`, 30 declared ids, 8 parked, 0 uncovered.
- `pixi run --frozen -e pyforge-guild ticket-trace-check` reports `ticket-trace: ok` for the guild.
- `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` exits 0.
- `tickets.py status` on the program exits 0.
- `spec_lint.py --fail-on-findings` over the guild's five ticket files exits 0.

## Result

**Starting counts of `tickets.py trace` on the guild initiative, read 2026-12-19 at `1a4bfcfc60`:**

| Class | Count |
| --- | --- |
| declared ids | 30 |
| uncovered ids | 30 |
| dangling covers, covers drift, plans missing an id or a context path | 0 |
| `tickets.py status` on the initiative | `tickets: []` |

**End counts, at the commit that adds the epics:** declared 30, parked 8 (by the initiative's Notes lines), uncovered 0,
dangling 0, covers drift 0, `clean: true`; each of the four epics is clean (declared 1, 4, 7 and 10 ids; uncovered 0;
no plan missing an id or a context path). `tickets.py status` on the guild: 32 tickets, all `done`, no problem, no
`undeclared_after`, no `order_conflict`.

**What was written:**

- The guild initiative's `tickets/tickets.toml` lists four epics in build order: `epic-the-charter-s-constants-have-one-home`
  (1 id), `epic-the-coverage-gate-rule-is-enforced` (4), `epic-the-feature-flag-rule-is-enforced` (7) and
  `epic-the-one-chain-rule-is-enforced` (10). Each epic file declares its ids as copies of the initiative's current lines
  (no memlog entry for a copy) and carries `covers:` equal to its entry in the list.
- 32 entries, written through `tickets.py add`, each a ticket that names the station Story that built the work and the
  artifact that enforces it. Each entry's plan says the work was built by that Story, cites that Story's plan (every cited
  plan reads `done`) and names its covers under `## Covers (v7 ids)`. Each plan was created and moved to `done` by
  `tickets.py mark`, never by hand:

| Epic | Entry | Built by | Covers |
| --- | --- | --- | --- |
| 1 | 1 | doctor Story 21.4 | GLDCHR-CAP-3 |
| 2 | 1 | doctor Story 24.1 | GATCOV-CAP-1, GATCOV-CAP-2 |
| 2 | 2 | doctor Story 24.2 | GATCOV-CAP-3 |
| 2 | 3 | doctor Story 32.1 | GATCOV-CAP-4 |
| 2 | 4 | marshal Story 63.1 | GATCOV-CAP-4 |
| 3 | 1 | doctor Story 34.1 | FTFLAG-CAP-1 |
| 3 | 2 | doctor Story 34.2 | FTFLAG-CAP-2 |
| 3 | 3 | doctor Story 34.3 | FTFLAG-CAP-2 |
| 3 | 4 | doctor Story 34.6 | FTFLAG-CAP-2 |
| 3 | 5 | doctor Story 34.7 | FTFLAG-CAP-2 |
| 3 | 6 | doctor Story 34.4 | FTFLAG-CAP-7 |
| 3 | 7 | doctor Story 34.5 | FTFLAG-CAP-4 |
| 3 | 8 | marshal Story 74.1 | FTFLAG-CAP-4 |
| 3 | 9 | marshal Story 74.2 | FTFLAG-CAP-3 |
| 3 | 10 | marshal Story 74.3 | FTFLAG-CAP-6 |
| 3 | 11 | steward Story 76.1 | FTFLAG-CAP-5 |
| 3 | 12 | steward Story 76.2 | FTFLAG-CAP-5 |
| 3 | 13 | steward Story 76.3 | FTFLAG-CAP-5 |
| 4 | 1 | doctor Story 25.1 | CHNSTN-CAP-1, CHNSTN-CAP-2, CHNSTN-CAP-10 |
| 4 | 2 | doctor Story 25.2 | CHNSTN-CAP-5 |
| 4 | 3 | doctor Story 50.1 | CHNSTN-CAP-5 |
| 4 | 4 | doctor Story 25.3 | CHNSTN-CAP-3 |
| 4 | 5 | steward Story 111.1 | CHNSTN-CAP-3, CHNSTN-CAP-7 |
| 4 | 6 | marshal Story 105.1 | CHNSTN-CAP-8 |
| 4 | 7 | marshal Story 106.2 | CHNSTN-CAP-8 |
| 4 | 8 | marshal Story 114.1 | CHNSTN-CAP-6, CHNSTN-CAP-9 |
| 4 | 9 | marshal Story 114.2 | CHNSTN-CAP-6 |
| 4 | 10 | doctor Story 64.1 | CHNSTN-CAP-9 |
| 4 | 11 | steward Story 120.3 | CHNSTN-CAP-9 |
| 4 | 12 | doctor Story 36.1 | CHNSTN-CAP-11 |
| 4 | 13 | doctor Story 36.2 | CHNSTN-CAP-11 |
| 4 | 14 | doctor Story 37.1 | CHNSTN-CAP-11 |

- The initiative's Notes gain one `Decision:` line, one `Parked:` line and one `Dropped:` line, each id written out one by
  one, each citing its ruling: `Parked:` `GLDCHR-CAP-1`, `-2`, `-4`, `-5`, `-6`, `-7`, `-8` by (dx); `Dropped:` `CHNSTN-CAP-4`
  by (dy). The initiative's Description no longer says it holds no epic.
- The test `src/shared/packages/pyforge-steward/tests/meta/test_guild_covers_name_enforcing_work.py` (a `live_tree`
  module). `cover_problems` fails an entry that covers a guild id when its text names no `<station> Story N.M`, it has no
  plan, its plan names another Story, its plan cites no plan of that station, a cited plan is missing or not `done`, or a
  cited plan is the plan of another Story than the one named (the cited plan's own entry in its folder's `tickets.toml`
  must carry a `v6_key` that starts `<N>-<M>-`; the review's finding L3 found an entry naming doctor Story 24.1 whose plan
  cited doctor Story 24.2's plan passed). The module holds 10 tests: the live check, a clean planted tree, six planted
  cases and, from L3, two planted cases (the cited plan's entry is another Story's; it has no `v6_key`).
  **Shown red first:**
  - The first build stubbed both helpers (`cover_problems` finding nothing, `covered_guild_ids` returning an empty set):
    8 failed, the live check, the clean case and the six planted cases. The review stubbed `cover_problems` alone: 6
    failed (the six planted cases), 2 passed (the clean case and the live case).
  - For L3 the two new planted cases ran against the check as it stood: 2 failed, 8 passed. With the tie written: 10 passed.
- Steward's `oracle-map.md` (a companion of steward's initiative, in this Story's surface and demanded by
  `test_oracle_map.py`, which fails a steward test module that no row names) names the test on the `STEWRD-CAP-194` row,
  the capability this Story's "Test" requirement is labelled with, and on the `STEWRD-CAP-200` row, whose "no test exists
  yet" was no longer true (it now reads `live-tree`, names the test and says the rewrite Stories are in review).
- Entry 10 of the feature-flag epic (marshal Story 74.3, `FTFLAG-CAP-6`) names the Architect leg too:
  `_bmad/custom/bmad-agent-po.toml` (line 13) carries the Architect mandate that the retired `bmad-spec.toml` carried;
  `bmad-build.toml` and `bmad-tea.toml` carry the Builder and TEA mandates.
- Entries 6 and 7 of the one-chain epic (marshal Stories 105.1 and 106.2, `CHNSTN-CAP-8`) prove the marshal PRD re-derive
  and the FR arrows the fold restored. They do not prove the "sharding live" leg of `CHNSTN-CAP-8`'s line, which is the
  `CHNSTN-CAP-4` mechanism ruled Dropped by (dy); that leg rests on the dropped capability, not on these entries.
- Entries 3 and 4 of Epic 166 (`tickets.toml`) carry the `verify` clause that archive-v6's `**Then**` line of each Story
  holds, word for word; the conversion had cut each short.
- One `(event by claude) Surface reconcile 2026-12-19` entry on the guild's memlog records the epics and the two Notes
  lines; it is bookkeeping and no requirement line moved.

**Plans touched, with no `baseline_revision`:** the 32 new entry plans and this plan; none carries a `baseline_revision`,
none was written, read or inferred, and no other plan's frontmatter changed.

**Doctor's sources after the epics:** `ticket-trace-check` reads `ticket-trace: ok` for the guild (was one WARN, 30
uncovered). `spec-lint-check` reads ok for 5 guild ticket files. `capability-ledger-check`, `fr-without-cap-check`,
`fold-complete-check` and `memlog-fidelity-check` keep their lines. Two doctor findings are advisory and left: (1)
`chain-completeness-check` still reports `spec-not-decomposed` for the 8 ids on the `Parked:` and `Dropped:` lines (7
`GLDCHR`, 1 `CHNSTN`), since its INV-A reads covers and not those Notes lines (was 30 ids, in 4 lines); (2)
`capability-effect-check` warns `no-surface-line` for the 22 covered ids, since the done plans carry no `Surface:` line
(the same advisory a cover restored on a done Story raises elsewhere).

### The question and the answer

**What covers a guild capability under `tickets.py trace`?** The build stopped on it and proposed three forms: guild epics,
one for each Spec (proposed); entries straight under the initiative; or leaving the 30 ids uncovered. The operator chose
the first, (dx), and ruled `CHNSTN-CAP-4` dropped, (dy). The table below is the evidence the proposal rested on; its
`Proposal` column is what was proposed, and the entries above are what was written (the entries cite the primary
mechanism-building Stories, not every Story whose line names an id).

### The 30 ids

| id | Intent (the line now) | Proposal | Evidence |
| --- | --- | --- | --- |
| `GLDCHR-CAP-1` | The Charter shall keep every constitutional change auditable through a dated Realization-log entry that names what it superseded and why. | Parked | a document-integrity property of the Charter; doctor Story 21.1 recorded that no story can pick it up and ruled "do not mint a Charter epic" (archived Charter Spec, the realization-gap paragraph; `archive-v6/specs/spec-pyforge-charter/SPEC.md:196-209`) |
| `GLDCHR-CAP-2` | The Charter shall assert enforcement only where a named detector exists and fails when the claim is violated. | Parked | the same ruling: the Charter Spec records "eight capabilities, zero epics and zero ledger keys anywhere in the fleet, by that ruling"; no mechanism enforces "never asserts enforcement that does not exist" beyond review |
| `GLDCHR-CAP-3` | Every reader of a value the Charter fixes (stations, `guild` Dreams, Dream statuses, types) shall take it from `docs/governance/guild-roster.json`. | cover (new guild epic for the Charter) | doctor Story 21.4 (done) shipped the mechanism: `CONSTITUTIVE` derived from the roster; the Charter Spec names it (`SPEC.md:73`, `:202`); doctor Story 21.4 (`epic-realization-gate-hygiene`, entry 4): `CONSTITUTIVE` is derived from the roster, not hardcoded beside it |
| `GLDCHR-CAP-4` | The Charter's Lexicon shall give every noun one job and every job one noun. | Parked | a document-integrity property (doctor Story 21.1 list: CAP-1/4/5/6/8); no story can pick it up |
| `GLDCHR-CAP-5` | The Charter shall let a reader name the Smiths and what each one owns without reading code. | Parked | a document-integrity property (doctor Story 21.1 list: CAP-1/4/5/6/8); no story can pick it up |
| `GLDCHR-CAP-6` | `docs/dreams/README.md` shall state the Dream frontmatter contract (`type`, `owner`, `status`) and the Dream lifecycle. | Parked | a document-integrity property (doctor Story 21.1 list: CAP-1/4/5/6/8); no story can pick it up |
| `GLDCHR-CAP-7` | Each enforcement claim the Charter makes shall have a working detector or refusal that acts on a violation of the claim. | Parked | `dream-unowned` is live through the roster, but the Guildhall half is UNBACKED and waits on the Section 7 referent, an open question (Charter Spec `SPEC.md:200-203`; doctor Story 21.1: "CAP-7/AUT-3 wait on the Guildhall referent") |
| `GLDCHR-CAP-8` | The Charter shall record the operating model as installable elsewhere and leave the installer itself to the Marshal. | Parked | a document-integrity property (doctor Story 21.1 list: CAP-1/4/5/6/8); no story can pick it up |
| `GATCOV-CAP-1` | `coverage_gate.py` shall live outside every `pyforge.<station>` package, so no station governs the gate that judges it. | cover (new guild epic for coverage-gate independence) | doctor Story 24.1 (`epic-the-coverage-gate-ships-outside-every-station-it`, entry 1): The evaluator and the thresholds move out of marshal's package, together; doctor Story 24.3 (`epic-the-coverage-gate-ships-outside-every-station-it`, entry 3): The surfaces are reconciled so no file is governed twice or not at all; steward Story 71.4 (`epic-the-preflight-answers-in-under-a-minute`, entry 4): A station's coverage gate reuses its own suite's run |
| `GATCOV-CAP-2` | A station shall not lower the thresholds `coverage_thresholds.toml` sets for it without the judging station's verdict. | cover (new guild epic for coverage-gate independence) | doctor Story 24.1 (`epic-the-coverage-gate-ships-outside-every-station-it`, entry 1): The evaluator and the thresholds move out of marshal's package, together |
| `GATCOV-CAP-3` | An import-linter contract shall forbid any `pyforge.<station>` module from evaluating that station's own CI gate. | cover (new guild epic for coverage-gate independence) | doctor Story 24.2 (`epic-the-coverage-gate-ships-outside-every-station-it`, entry 2): An import-linter contract catches the class structurally |
| `GATCOV-CAP-4` | The base normalizer of `scripts/coverage_gates_ci.py` shall name `refs/remotes/origin/<name>` for a bare branch name and for `origin/<name>`, never a local branch or tag. | cover (new guild epic for coverage-gate independence) | doctor Story 32.1 (`epic-the-coverage-gate-diffs-against-the-remote-track`, entry 1): The gate's base normalizer names the remote-tracking ref; marshal Story 63.1 (`epic-the-station-tests-lane-picks-suites-from-the-rem`, entry 1): The station-tests lane picks suites from the remote-tracking ref |
| `FTFLAG-CAP-1` | Every story spec of `type: feature` minted on or after 2026-09-28 shall carry a `flag:` block or a `flag-exempt:` value from the roster's closed list. | cover (new guild epic for the feature-flag rule) | doctor Story 34.1 (`epic-every-capability-ships-behind-a-flag-the-rule-th`, entry 1): The flag rule has a closed exemption list, a rule-date baseline and one block shape |
| `FTFLAG-CAP-2` | A check in `scripts/` shall red each flag-rule violation: no block or exemption, an unlisted exemption, a stray or unread key, a stale flag. | cover (new guild epic for the feature-flag rule) | doctor Story 34.2 (`epic-every-capability-ships-behind-a-flag-the-rule-th`, entry 2): The flag gate ships in scripts, outside every station, and runs in detectors-ci; doctor Story 34.3 (`epic-every-capability-ships-behind-a-flag-the-rule-th`, entry 3): The flag gate reads the tree metadata — per-environment defaults and the 90-day clock; doctor Story 34.6 (`epic-every-capability-ships-behind-a-flag-the-rule-th`, entry 6): A flag key shared by several done stories is judged against the latest one; doctor Story 34.7 (`epic-every-capability-ships-behind-a-flag-the-rule-th`, entry 7): A retired flag leaves the tree only by its owner, and never while read; steward Story 114.9 (`epic-every-pre-rule-steward-runtime-capability-sits-b`, entry 9): the retrofit kill switches retire on their cleanup date |
| `FTFLAG-CAP-3` | Marshal shall consult the FTFLAG-CAP-2 gate in dispatch preflight and refuse a story the gate would red before any session starts. | cover (new guild epic for the feature-flag rule) | marshal Story 74.2 (`epic-every-capability-ships-behind-a-flag-the-fixture`, entry 2): Dispatch refuses a story the flag gate would red, before any session starts |
| `FTFLAG-CAP-4` | `pyforge-testing-kit` shall ship a flag fixture and an ON/OFF parametrize helper for unit, integration and Playwright tests. | cover (new guild epic for the feature-flag rule) | doctor Story 34.5 (`epic-every-capability-ships-behind-a-flag-the-rule-th`, entry 5): The flag gate reds a landed flagged story whose test does not run both states; marshal Story 74.1 (`epic-every-capability-ships-behind-a-flag-the-fixture`, entry 1): The testing kit runs a story in both flag states through one fixture |
| `FTFLAG-CAP-5` | The one flag tree shall hold per-environment overlays and, in flagd `metadata`, each flag's owner, story key and lifecycle dates. | cover (new guild epic for the feature-flag rule) | steward Story 76.1 (`epic-the-one-flag-tree-can-say-what-the-flag-rule-nee`, entry 1): The one flag tree carries per-environment values, so off in production is a value; steward Story 76.2 (`epic-the-one-flag-tree-can-say-what-the-flag-rule-nee`, entry 2): Every flag in the tree carries its owner, story and cleanup clock in flagd metadata; steward Story 76.3 (`epic-the-one-flag-tree-can-say-what-the-flag-rule-nee`, entry 3): The ledger query's flags fold into the one tree and evaluate through OpenFeature; steward Story 76.4 (`epic-the-one-flag-tree-can-say-what-the-flag-rule-nee`, entry 4): The pyforge.three_surfaces demo flag leaves the tree |
| `FTFLAG-CAP-6` | The `_bmad/custom/` overrides `bmad-spec.toml`, `bmad-build.toml` and `bmad-tea.toml` shall carry the Architect, Builder and TEA flag mandates. | cover (new guild epic for the feature-flag rule) | marshal Story 74.3 (`epic-every-capability-ships-behind-a-flag-the-fixture`, entry 3): bmad-spec, bmad-build and bmad-tea carry the flag mandate in their overrides; marshal Story 108.1 (`epic-every-marshal-requirement-derives-from-a-capabil`, entry 1): Every marshal requirement cites a capability, the Spec's cut text is restored, and the har |
| `FTFLAG-CAP-7` | Doctor shall inventory each station's runtime-reachable capabilities against the flag tree, so each Smith can retrofit one flag per capability. | cover (new guild epic for the feature-flag rule) | doctor Story 34.4 (`epic-every-capability-ships-behind-a-flag-the-rule-th`, entry 4): Each station has a checked-in flag inventory of its runtime capabilities |
| `CHNSTN-CAP-1` | Each station chain shall take new work as a dated Dream section, memlog append, `CAP-n` and Story, and a new folder only with `fold-exemption:`. | cover (new guild epic for one chain per station) | doctor Story 25.1 (`epic-one-chain-per-station-the-sprawl-gate-the-fr-che`, entry 1): A new Dream or Spec folder without a declared exemption is a finding |
| `CHNSTN-CAP-2` | A doctor source shall fail, in `detectors-ci`, any new Dream or Spec folder that lacks a valid `fold-exemption:`, judged against a dated baseline. | cover (new guild epic for one chain per station) | doctor Story 25.1 (`epic-one-chain-per-station-the-sprawl-gate-the-fr-che`, entry 1): A new Dream or Spec folder without a declared exemption is a finding |
| `CHNSTN-CAP-3` | Each station fold shall rebase its chain to one current state across the four BMAD phases, numbered from 1 with no gaps. | cover (new guild epic for one chain per station) | atlas Story 40.1 (`epic-fr-15-fr-61-and-fr-63-name-what-realizes-them`, entry 1): FR-15, FR-61 and FR-63 name what realizes them; doctor Story 25.3 (`epic-one-chain-per-station-the-sprawl-gate-the-fr-che`, entry 3): The ledger-regression verdict reads a re-key map, so a rebase moves done rows as done; steward Story 111.1 (`epic-the-steward-spec-s-capability-text-is-whole-agai`, entry 1): The steward Spec's fold-cut capability text is restored, and the foundry inherits the amen |
| `CHNSTN-CAP-4` | The station Spec's memlog shall be a per-CAP-range shard set that `memlog.py append` routes by CAP. | Dropped, or cover (operator to say) | no archived Story names this capability; its mechanism, a per-CAP-range shard set that `memlog.py append` routes, belonged to the v6 `SPEC.md` memlog, and v7's `memlog.py` (`init`, `append`, `set`) has no shard route; CHNSTN-CAP-8 records it "live" for the marshal pilot |
| `CHNSTN-CAP-5` | Every PRD requirement shall cite one or more defined capabilities, never a Constraint, a Charter clause, an AD or a decision id. | cover (new guild epic for one chain per station) | 24 archived Story lines name it (atlas 5, doctor 2, herald 2, marshal 5, mason 3, scribe 1, steward 2, warden 4); first: atlas 39.1, atlas 40.1, atlas 41.1, atlas 41.2 |
| `CHNSTN-CAP-6` | Each of the eight `spec-pyforge-<s>` Specs shall read `ready` and stay there, `shipped` belonging to capabilities and stories. | cover (new guild epic for one chain per station) | atlas Story 41.2 (`epic-every-atlas-requirement-derives-from-a-capabilit`, entry 2): The satellite PRDs' FR ids leave the kernel's id space; marshal Story 114.1 (`epic-the-marshal-spec-says-what-is-built-dated-marker`, entry 1): Every marshal capability carries a marker that matches the ledger, and the Spec records th; marshal Story 114.2 (`epic-the-marshal-spec-says-what-is-built-dated-marker`, entry 2): No marshal capability or Constraint names a file, flag, verb or skill that is gone; marshal Story 117.5 (`epic-the-shared-floor-says-what-it-is-the-leaf-s-surf`, entry 5): The core Spec says what the leaf is, and carries Epic 117's capabilities |
| `CHNSTN-CAP-7` | The memlog of `spec-foundry-regenerate-not-fold` shall name the eight folded station Specs and this standard as B's starting five-fields and discipline. | cover (new guild epic for one chain per station) | steward Story 111.1 (`epic-the-steward-spec-s-capability-text-is-whole-agai`, entry 1): The steward Spec's fold-cut capability text is restored, and the foundry inherits the amen; steward Story 138.1 (`epic-story-59-2-s-capability-is-re-homed-and-the-last`, entry 1): Story 59.2's capability is re-homed and two Story lines name what they build |
| `CHNSTN-CAP-8` | The marshal fold shall execute CHNSTN-CAP-3 on `pyforge-marshal`: 58 Spec folders to 1, 55 Dreams to 1, sharding live, PRD re-derived. | cover (new guild epic for one chain per station) | marshal Story 106.2 (`epic-the-marshal-prd-s-remaining-fr-arrows-name-what`, entry 2): FR-144..FR-147 trace to the capabilities the fold dropped |
| `CHNSTN-CAP-9` | `CHAIN-STANDARD.md` shall hold the fleet's terms, each defined once, with their hierarchy, relations, sequence and the fold-PR checklist. | cover (new guild epic for one chain per station) | doctor Story 64.1 (`epic-a-tag-of-another-spine-is-written-qualified`, entry 1): Doctor's source cites marshal's and the cutover's decisions qualified; marshal Story 114.1 (`epic-the-marshal-spec-says-what-is-built-dated-marker`, entry 1): Every marshal capability carries a marker that matches the ledger, and the Spec records th; marshal Story 123.1 (`epic-the-citation-detector-reads-station-source`, entry 1): The citation detector holds station source to the tag rule; steward Story 120.3 (`epic-the-cutover-contract-says-what-the-operator-rule`, entry 3): Epic 44, the epic bindings and the chain standard say what is true; steward Story 143.1 (`epic-a-tag-of-another-spine-is-written-qualified-and`, entry 1): Steward's source cites other spines' decisions qualified; warden Story 31.1 (`epic-a-tag-of-another-spine-is-written-qualified`, entry 1): Warden's source cites the suite spine's decisions qualified |
| `CHNSTN-CAP-10` | Any agent shall keep one chain per station by three verbs: lock, exemption and mop. | cover (new guild epic for one chain per station), with doctor Story 25.1 | no archived Story names this capability; its verbs are `lock` and `exemption`, which `chain-sprawl-check` (doctor Story 25.1) enforces, and `mop`, which is CHAIN-STANDARD section 7 (a checklist, no code) |
| `CHNSTN-CAP-11` | Each fold shall move what the fleet retires to `archive/<original path>`, preserving structure and deleting nothing. | cover (new guild epic for one chain per station) | 29 archived Story lines name it (atlas 3, doctor 5, herald 4, marshal 5, mason 2, scribe 2, steward 4, warden 4); first: atlas 26.1, atlas 44.1, atlas 45.1, doctor 36.1 |

### What the evidence is

Each station's archived `archive-v6/epics.md` names the Spec capability a Story realizes in its `**FR/AD:**` line
(`spec-one-chain-per-station CAP-5`, `spec-feature-flag-governance CAP-2`, `coverage-gate-independence:CAP-4`, and the
prefixed forms). The lane read every such line in all eight stations and mapped each Story to its v7 epic and entry id
through the entry's `v6_key`. Nothing is covered on the strength of a Story that merely mentions a Spec: the table lists a
Story against an id only where its `FR/AD:` line names that id.

