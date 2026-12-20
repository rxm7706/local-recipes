# Chain-Currency Runbook — the planning-spine reconciler sweep

Dream: `archive/docs/dreams/chain-currency-sweep.md` (owner: doctor). Capabilities: DOCTOR-CAP-20 to DOCTOR-CAP-25
in `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md`. Detector side: the
sweep (`pixi run -e pyforge-guild chain-currency-sweep-check`) and, for one station, the chain-layers audit
(`pixi run -e pyforge-guild chain-layers-audit-check -- --project pyforge-<station>`). This runbook is the reconciler
side — the marshal `SYNC-RUNBOOK.md` two-layer pattern generalized to the fleet's planning spines. First validation
run: the 2026-08-26 26-finding clearance (Worked Example 1, complete — see § Worked Examples).

Rewritten 2026-12-12 for the BMAD v7 ticket tree (doctor Story 83.10): the stages, the skills and the paths below are
the ones that exist after the move. The Worked Examples are dated record and keep the names of their day.

## When to run

Event-driven, with the detector as backstop:

- after a fleet research wave (a `research/` refresh across stations),
- after a Spec re-stamp campaign (bulk motion on the initiative tickets' requirement lines or their memlogs),
- after an epic close that lands substantial code,
- whenever `chain-currency-sweep-check` (or a per-station `chain-layers-audit-check`) reds. Its failure output, text
  and `--json`, names this runbook.

## Where a station's stages live

Each station's planning is its initiative in the ticket store. Its folder is whatever
`pyforge.core.planning_store.initiative_dir(<root>, "<station>")` returns (today
`_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`); Doctor reaches it through its store adapter,
`pyforge.doctor.sources.store`, and never spells it. The stages the audit reads come from marshal's reader,
`scripts/fleet_scan.py`:

| Stage | What holds it |
|---|---|
| spec | the initiative ticket `initiative-pyforge-<station>.md` (its requirement lines) and the initiative's `.memlog.md` |
| research | the companion folders `domain-*/`, `market-*/`, `technical-*/` and `research/` |
| brief | the companion folder `brief-pyforge-<station>-<date>/` |
| prd | the companion folder `prd-pyforge-<station>-<date>/`; where there is none and the initiative ticket carries the PRD's requirement lines, the ticket itself |
| arch | the companion folder `architecture-pyforge-<station>-<date>/` (the spine) |
| epics | the initiative's `tickets/tickets.toml`, each epic's `tickets/tickets.toml` and each epic ticket `tickets/epic-<slug>/epic-<slug>.md` |
| sprint | the same breakdowns: a ticket's status is its plan's, so the stage is merged into `epics` |
| retro | `retros/*.md` and an epic's `tickets/epic-<slug>/*-retrospective.md` |
| code | `src/shared/packages/pyforge-<station>/pyproject.toml` |

The eight stations' initiatives are the eight cascades. The guild's initiative (`initiative-pyforge-guild`) holds the
four governance Specs and no brief, PRD or spine; it is not a ninth cascade, and the sweep does not audit it.

## The audit mechanics you must not fight

These are the detector's actual rules (source of truth: `scripts/fleet_scan.py`'s currency logic, which
`spec-pyforge-marshal` governs, read through `pyforge.doctor.sources.board`). Get them wrong and the sweep mints
findings instead of clearing them.

1. **Feeds graph** — upstream dated after downstream = finding:
   `research→brief`, `brief→prd`, `prd→arch`, `spec→prd`, `arch→epics`, `code→retro`. (`prd→gates` and
   `epics→sprint` are deliberately excluded: a readiness report is a point-in-time snapshot, and the sprint stage
   is the epics' own breakdowns.)
2. **Only where both ends are files** (operator ruling 2026-12-07 (al)) — after the move one file can hold two
   stages. A stage every file of which an earlier stage also holds is reported as merged into that stage (the fleet
   row's `merged` map), and an edge one of whose ends is merged is **retired**: it is not judged, and the sweep's
   output names it (`retired` in `--json`; the staleness checkpoint's `retiredEdges`). The edges judged are in the
   checkpoint's `judgedEdges`. On the converted tree of 2026-12-12 every station keeps all six edges (§ Worked
   Examples, run 2026-12-12); a station whose ticket carries its PRD retires `spec→prd`, `brief→prd` and `prd→arch`.
3. **2-day grace window** — a feeds pair only fires when the gap exceeds 2 days. This is what makes a per-station
   cascade safe *if it lands together*: touch a brief and the PRD, the spine and the epics must follow within the
   window, or the pass itself goes red.
4. **Strict date precedence** — frontmatter `updated:` beats path-date beats git last-touch, never `max()`. A
   re-commit moves nothing; the reconcile must bump `updated:`. Conversely: **a stamp without a genuine reconcile is
   lying to the board** — forbidden. A file with no date of its own is dated by the last commit that changed what it
   says, followed across a move: a commit that only moves it or only rewrites the capability ids and the `.md` paths
   it cites (the conversion's, the fold's and its repairs', and the citation rewrite's of steward Story 165.13, which
   also drops the Spec's name that stood before an id and writes the plain prefixed id) is bookkeeping, never a touch. That reading applies to the stages that feed another (research, brief, PRD, architecture and code, the
   code stage being each station's `pyproject.toml`), so a sweep of the tree is never a finding.
5. **Spec contract date for `spec→prd` only** — the edge compares the PRD to the Spec's own date. For a Spec folded
   into its initiative ticket (steward Story 164.4) that is the later of the archived `SPEC.md`'s `updated:`
   (`archive-v6/specs/spec-<station>/SPEC.md`, moved byte for byte, so the date survives the move) and the memlog's
   *contract* date; the ticket's own date is not read for it, because the fold and each repair of its citations write
   the ticket. Memlog bookkeeping is ignored: `(event…)` lines beginning `Surface reconcile` or `Story N.M landed`,
   the fold's own lines (`(note) <section>, from spec-<name>: …` and `(event) folded spec-<name>/ into <ticket>.md…`,
   read by their shape and never by their date) and each entry the fold's commit carried in from the Spec's memlog.
   An entry written after the fold, or a render of `SPEC.md` after it, is a contract change and counts. The spec
   stage's displayed date, `behind-code`, shelf life and every other feeds pair are unchanged.
6. **`behind-code`** (spec/PRD/arch older than last code motion) is **suppressed once the Dream is `realized`** —
   that flag is aimed at chains still being built.
7. **`overtaken`** = a Spec's `open_questions` list is non-empty while its PRD and arch already exist. Only emptying
   the list clears it.
8. **Shelf life** — 90 days default per stage (dream/spec/context/tea/retro exempt); the sweep's cadence above keeps
   this from ever firing alone.

## Finding → remedy map

| Finding | Remedy |
|---|---|
| `feeds` (research→brief, spec→prd, …) | Per-station cascade (below), top-down, one commit |
| `feeds` code→retro | A retrospective of the epic that landed the code (`bmad-retrospective`, `-H` supported), written into that epic's folder |
| `behind-code` | Truth-up the initiative ticket, the PRD and the spine against as-built code; if the station has genuinely shipped, close out (retro) and flip its Dream to `realized` — suppression is then by design, not evasion |
| `overtaken` | Resolve the Spec's residual `open_questions` with the operator; record dated answers; empty the list |
| layer gap (missing stage artifact) | Produce the artifact through its v7 skill (below), or declare the stage n/a for that chain class — a policy decision, not a per-chain patch. **Deck ruling (operator, 2026-08-27, from the pyforge-unifying-strategy pilot): deck-on-demand** — the deck stage is n/a for any non-flagship chain without one (derived in `scripts/fleet_scan.py`; a chain gaining `presentations/<slug>/` is measured again automatically); a satellite deck is produced only when the chain has a rich Spec pack and an audience |
| a retired edge | Nothing to clear: the edge is not judged. If a retired edge should be judged, the stage needs a file of its own (a PRD folder beside the ticket), which is planning work through `bmad-agent-pm`, not a sweep remedy |

## The grounding triple (every artifact touched, no exceptions)

1. **The upstream artifact that fired** — fold its content in, don't just cite it.
2. **The Unifying Strategy** — its requirement lines (`UNIFY-CAP-<n>`) in steward's initiative ticket and its
   companions in `initiative-pyforge-steward/pyforge-unifying-strategy/` (`stack.md`,
   `console-parity-inventory.md`, `architecture-diagrams.md`, `resilience-invariants.md`, `convergence.md`). Each
   station's contract states its hub-and-spoke role in the Canopy estate. If the strategy itself is `overtaken`,
   resolve that **first** — you cannot ground eight chains on an unsettled source.
3. **The as-built code** — `src/shared/packages/pyforge-<station>/` (+ `src/platform/` for steward/Canopy), its
   SKILL.md under `.agents/skills/` and its tests. Contract-vs-code divergence is written into the artifact or filed
   as a finding — never papered over.

## Per-station cascade (the unit of dispatch)

One station, one agent, one commit, inside one grace window:

1. **Brief** — `bmad-agent-analyst` (update the brief): fold the newer research; bump `updated:`.
2. **PRD** — `bmad-agent-pm` (update or review the PRD): re-derive from the refreshed brief and the initiative
   ticket's requirement lines; bump `updated:`. A change to a requirement line itself goes through `bmad-agent-po`,
   which records the decision in the initiative's `.memlog.md` first; never hand-edit a requirement line.
3. **Arch** — `bmad-agent-architect` (update the spine): required for **every** station whose PRD moved (the
   `prd→arch` edge fires the moment the PRD is re-cut). Bump `updated:`.
4. **Epics** — validate the ticket tree against the new spine (`arch→epics`) with `bmad-agent-po` (its tree
   validation runs `tickets.py status`); a genuine validation note in the epic ticket it touched, then bump that
   ticket's `updated:`. Statuses are each ticket's plan's: there is no ledger to sync.
5. **Retro** (if code→retro fired) — `bmad-retrospective` on the epic that landed the code, strategy-convergence note
   included.

After every file edit: **verify the frontmatter survived** (a stray unquoted `:` collapses it, and the stage date then
silently falls back to git).

## Dispatch discipline (8 stations in parallel)

- Single-story dispatch: one agent per station cascade. Never one orchestrator holding the whole backlog.
- **Physical paths only** — write into the station's own initiative folder, the one
  `pyforge.core.planning_store.initiative_dir` returns. A parallel agent never changes which station another agent's
  session points at; pass `BMAD_ACTIVE_PROJECT=pyforge-<station>` per invocation when a skill needs the active
  station.
- Verify placement after writing (check the file landed under the intended initiative) — the failure mode is silent.

## Verify

Per station, with the real detector — never a hand regex, never the board alone:

```
pixi run -e pyforge-guild chain-layers-audit-check -- --project pyforge-<station>
```

Until doctor Story 83.3 has landed, this per-station step reads red on every station for a reason no cascade causes (read
red on all eight stations on 2026-12-16): the audit's orphan checkpoint asks `dream_chain_orphan_index` in
`sources/chain.py`, which still collects Specs from the v6 folders. Story 83.3 moves that reader to the ticket tree; once
it has landed, this step is green on a current station. Until then the whole sweep below is the bar.

Then the whole sweep, which must exit 0:

```
pixi run -e pyforge-guild chain-currency-sweep-check
```

All eight green (plus dreams-hygiene if any Dream status moved) = the sweep is clear. Regenerating a board view is
optional confirmation, not the measure.

## Land

- One branch for the sweep; one commit per station cascade plus one for retros.
- PR to `rxm7706/local-recipes` with the **`maintenance` label** (all paths outside `recipes/`). Merge with
  `--merge`, never squash. No courtesy preambles, no AI attribution.
- If `pixi.toml` was touched (it normally is not): regenerate + commit `environment.yaml` — that sync gate is
  ungated by the label.
- Post-land: `pixi run -e pyforge-guild bmad-drift-check`; if it reports surface-changed for the marshal artifact
  set, reconcile per its own runbook.
- **Append the run to § Worked Examples before the Land step is done.** Run 1 is the validation narrative; every
  later run appends *at least a one-line entry* — date, findings cleared, deviations. **A run that appends nothing
  has not completed its Land step.** (DOCTOR-CAP-25, narrowed 2026-09-09: three sweeps — 2026-08-29 / 09-04 / 09-07 —
  skipped the append because the old wording asked each run for a Run-1-sized narrative, which is not proportionate
  to a 2-finding sweep.)

## Worked Examples

- **Run 2026-12-17, later — after the wave's close batches and its citation rewrite; 7 stations red, all cleared by reading one commit as bookkeeping, and one station's PRD and architecture restated.** Entry: `chain-currency-sweep-check` exit 1 under `-e pyforge-guild`: `chain-audit-checkpoint-staleness` on atlas, doctor, herald, mason, scribe, steward and warden, each `code→retro` (the code stage 2026-12-17 against the retro's 2026-11-11 to 2026-12-12), and `behind-code` on atlas's and warden's Spec stage and on steward's and warden's PRD and architecture (no `spec→prd`, `prd→arch` or `arch→epics` edge: g3's reconciles had set each PRD, spine and epic ticket to 2026-12-17). Cause: no fault in the contract and none in the code. The citation rewrite's output commit (`edef7ec09d`, steward Story 165.13) changed one comment line in each station's `pyproject.toml` (a Spec's name and a bare id became the plain prefixed id), and the code stage, which `fleet_scan.py` dated by git's last touch alone, took the rewrite's day; the bookkeeping reading of rule 4 reached the four upstream stages but neither the code stage nor an id with its Spec's name dropped. Remedy: the lead's decision of 2026-12-12 applied again, in `scripts/fleet_scan.py` and not in the planning documents: the code stage is dated by content (`_CONTENT_DATED` loses its exception for it), and a commit that rewrites an id with its Spec's name or short tag before it to the plain prefixed id is a citation rewrite (`_CITED_ID`); the plants are in `tests/scripts/test_fleet_scan_fold_dating.py`, each red before the fix. A retro written for unchanged code, or a bump of seven stations' `updated:`, would have been a stamp without a reconcile. The one genuine reconcile: herald's PRD and architecture, whose section of this date said Stories 74.2 and 74.5 were unbuilt, restated in place and extended for their closes (the two Stories landed after the first reconcile of the day). Every other station's memlog entries since the first reconcile are surface reconciles that move no capability text, and each PRD and architecture was read against them with nothing found false, so none was stamped. Exit: all eight stations current. Not done, the lead's: steward's PRD (2026-12-11) and architecture (2026-12-10) precede that Spec's decisions of 2026-12-12 (the amendments and retirements of Story 165.1 and the decisions of Stories 165.2 and 165.3), one day apart and inside the two-day grace, so no sweep names them; a reconcile of them is a cascade of its own.
- **Run 2026-12-17 — the wave branch's full pre-flight; 6 stations red, 5 cleared by reconciles, marshal's `code→retro` open.** Entry: `chain-currency-sweep-check` exit 1 under `-e pyforge-guild`: `chain-audit-checkpoint-staleness` on atlas, doctor, herald, marshal, mason and scribe, each `spec→prd` (the Spec stage 2026-12-16 or 2026-12-17 against the PRD's 2026-11-26 to 2026-12-10); marshal also `code→retro` (code 2026-12-12 against retro 2026-12-06) and `behind-code` on its PRD and architecture. Cause: no fault in the dating. The lead session's decisions of 2026-12-12 to 2026-12-16 are contract entries in the memlogs (the swap of `.claude/skills/` for `.agents/skills/` in atlas's and mason's capabilities, status tags rendered built, amended Epic and capability text), written after each PRD's stamp. Remedy, the per-station cascade, one commit per station: each PRD and architecture read against the memlog entries since its stamp; the live text those entries made false restated in place (paths, status tags, counts, one AD-11 and one AD-13 sentence in doctor's architecture); a `## Currency reconciliation — 2026-12-17` section in each, with `updated:` bumped; and a validation note in one epic ticket the entries touch (the `arch→epics` edge reads that commit's date). Exit: atlas, doctor, herald, mason and scribe current, and marshal with one finding, `code→retro`. Marshal's last retro is 2026-12-06 and the Epic 139 that landed the code has Story 139.20 not started, so `bmad-retrospective -H` on it would give the machine verdict `rejected`; whether to retro the open epic or to wait for its close is the lead session's to rule, and the finding stays until then. Deviations: the four larger cascades (doctor, herald, marshal, scribe) were drafted by delegated sessions and each one's cited lines and counts spot-checked before its commit; one of them applied the amendment texts of marshal:AD-23, marshal:AD-38 and marshal:AD-72 that marshal's plans only propose, and that was reverted, since those texts wait for the lead session's spec-text pass (as do AD-11, AD-12, marshal:AD-29, marshal:AD-36 and marshal:AD-42).
- **Run 2026-12-12 — first sweep on the v7 ticket tree (doctor Story 83.10); 4 findings, cleared the same day by reading the fold's dating as bookkeeping.** Entry: `chain-currency-sweep-check` exit 1 under `-e pyforge-guild`: `spec→prd` on atlas (the Spec stage 2026-12-12 against the PRD's 2026-12-03), mason (against 2026-11-26) and warden (against 2026-11-29), and `research→brief` on herald (2026-12-12 against 2026-12-07). Derived edge list (ruling (al)), as shown to the operator in chat on 2026-12-16: every station's initiative keeps all six edges (`research→brief`, `brief→prd`, `prd→arch`, `spec→prd`, `arch→epics`, `code→retro`) and none is retired, since each station's brief, PRD and spine are companion folders of their own; the guild's initiative is not a cascade. Cause: the fold of the station Specs into their initiatives (`1030de6cba`, 2026-12-12) appended its lines to each memlog, moving its `updated:`, and re-committed research files that carry no date of their own, so the Spec and research stages read the fold's day with no contract change. Deviation of the first pass, before the fix pass below: not cleared. Clearing means a genuine reconcile of three PRDs and herald's brief in other stations' initiatives, outside the building Story's surface, or reading the fold's memlog lines as bookkeeping in marshal's `scripts/fleet_scan.py`; both were handed to the lead session. Before this run the sweep, by its code, exited 0 on the converted tree: the audit still asked for the v6 folder, every station was unevaluable, and an unevaluable WARN is no currency finding. Fix pass, same day (the lead's decision, under the operator's standing word): marshal's `scripts/fleet_scan.py` now reads the fold's own memlog lines and the entries its commit carried in as bookkeeping, dates a folded Spec by its archived `SPEC.md`, and dates a research file with no date of its own by the last commit that changed what it says, across the conversion's move and the fold's id rewrite (rules 4 and 5 above). The same sweep then exited 0 with no finding and no retired edge, with no reconcile of any PRD or brief: no input had moved, the dates had read the fold's day.
- **Run 2026-12-10 — gates shelf, all eight stations.** Entry: marshal and steward `gates` dated 2026-09-09 (92 days, life 90); atlas, doctor, herald, mason, scribe and warden were inside the shelf (28–29 days) and were reconciled in the same pass so the stage is current everywhere. Exit: `chain_currency_sweep_check.py` exit 0, all 8 station spines current. Remedy: one implementation-readiness report per station, read from that station's tracked sprint ledger. Blocked v7-move stories stay blocked and keep no story spec until the operator releases the key. No ledger key flipped. Deviation: one agent, serial, on branch `gates-shelf-2026-12-10`, separate from the co-maintainer recipe branch. Not eight parallel station cascades.

- **Run 1 (2026-08-26) — COMPLETE, board cleared.** 26 staleness findings across the 8
  station flagships (research-wave→brief ×8, spec-re-stamp→prd ×8, code→retro ×6,
  marshal prd→arch, mason behind-code ×3) + 1 overtaken
  (`spec-pyforge-unifying-strategy`) → `chain-currency-sweep-check` **exit 0 fleet-wide**.
  Executed exactly per this runbook: Phase 0 operator session answered the strategy spec's
  three residual OQs (both-faces-one-boot-script / named-new-pipeline / dual-write); then
  eight parallel single-story station agents (physical paths, no bmad-switch, no agent
  commits), each cascade brief→PRD→arch(→epics note)→retro, one commit per station.
  Wall-clock ≈15 min for all eight in parallel (7–15 min each); every station green on its
  FIRST detector iteration. Mason ran the behind-code remedy's realized-flip path: as-built
  truth-up + close-out retro + Dream `specified`→`realized`, hygiene clean.
  **Deviations/lessons:** (1) the audit reads the working tree — verify on the branch that
  carries your edits, not main (a false "overtaken still red" cost one diagnosis cycle);
  (2) genuine reconciliation surfaces real defects beyond the findings — atlas's brief
  carried four shipped-reality overclaims, steward's arch spine had an unparseable
  frontmatter (unescaped apostrophe), herald found two `dashboard-check` remnants the
  30.2 retirement missed, mason's chain counts had drifted 5/38→11/50, marshal registered
  FR-192..195 with two numbering defects filed; (3) keep the shared files (dreams README)
  to exactly one writer — the mason agent owned it, the parent did the chain-currency row
  after. Landed via the sweep/run-1 branch (stacked on PR #877).

- **Run 2026-09-14 — 8 of 9 findings cleared; 1 documented residual, not stamped over.**
  Entry state: 8 × `staleness` (all eight stations) + 1 × `coherence` (warden), tracked as
  `DW-VOCAB-2026-09-14-15`. Exit state: `chain-currency-sweep-check` exit 1 with **one**
  finding — warden `coherence`. Executed by a single agent, serially, **not** the runbook's
  eight-parallel dispatch: the operator was working the same checkout concurrently with
  staged work on a PR branch, so the agent was barred from every git operation, and serial
  editing removed the shared-state risk the parallel pattern exists to manage. Per station:
  **atlas** (`code→retro`) → a real retro for 2026-08-26 → 09-14 (Epics 20–24 closed, Epic
  25 at 3-of-4, `views/` deleted, `DW-B2-3` closed); **doctor / herald / marshal / mason /
  scribe / steward / warden** (`spec→prd`) → PRD + spine cascades, plus epics validation
  notes where `arch→epics` would have fired next (doctor, mason, warden); **steward** also
  `research→brief` (the two 2026-09-14 vocabulary passes — chain-scoped to
  `vocabulary-one-name-one-job`, no charter change).

  **Deviations / lessons:**

  1. **Genuine reconciliation found six real defects the findings themselves did not name.**
     doctor's spine listed 12 `sources/` modules and "14 dispatcher entries" against a live
     20/22; mason's FR-14 (diff-before-apply) and NFR-9 (dry-run by default) are both false
     for `mason recipe update` (`cli.py:711-715`, `recipe.py:797-799`); scribe's UJ-1 writes
     `--type decision`, which `models.py:34` does not allow, and SM-4 still names a crontab
     that Story 8.1 replaced with a checked-in systemd-user timer; warden's
     `review_required` — promised by FR9 and the acceptance matrix — occurs **zero** times
     in shipped `src/`/`tests/`; and marshal's PRD still carried four questions (its
     Q-4..Q-7) that the Spec's 2026-09-09 operator pass had already answered. A sweep that
     only re-stamped would have found none of them.
  2. **Number translation between a Spec and its PRD is a real hazard.** marshal's Spec
     Q-11..Q-14 are the PRD's Q-4..Q-7. The mapping is now a table in that PRD's § 19;
     without it the next sweep re-derives it or misses the answers entirely.
  3. **`updated:` must be an explicit frontmatter key to verify pre-commit.** The audit reads
     the working tree, but a stage whose date falls through to git last-touch cannot move on
     an *uncommitted* edit. Every artifact touched here already carried `updated:`; one that
     does not must have the key added, not rely on the commit to move it.
  4. **Quote `currency_review:` values, and re-validate with a real YAML parser after every
     frontmatter edit.** `fleet_scan._frontmatter_scalars` is a deliberately naive line
     reader, so a frontmatter block can be invalid YAML and still feed the board correctly.
     steward's PRD was **already broken at HEAD** this way (unquoted scalar containing
     `: `) and was repaired in passing; one edit here broke mason's the same way and was
     caught only because a `yaml.safe_load` check ran immediately after. Check after each
     edit, not at the end of the pass.
  5. **A documented residual beats a stamp.** warden's `coherence` is `overtaken` on three
     **operator-owned** questions (is v1 released or story-complete; what becomes of the
     legacy Tier-1 spec; four-axis or six-axis until provenance/maintenance are promoted).
     The runbook's own remedy is "resolve with the operator," so the checkpoint was left red
     and the reason written into warden's PRD rather than answered unilaterally to reach
     exit 0.
  <!-- governance-currency:ignore-start (dated record of 2026-09-14: the skill it names was current that day) -->
  6. **Three findings were recorded as owing a Dream/Spec, not repaired.** mason's
     FR-14/NFR-9 default, scribe's SM-4 trigger wording, and warden's `review_required`
     field are all behaviour or schema changes. Under Dream-first they enter through
     `docs/dreams/<slug>.md` → `bmad-spec` → a Story; a currency sweep records them and
     stops.
  <!-- governance-currency:ignore-end -->

- **Run 2026-09-18 — 1 finding cleared, single station.** Entry state: pyforge-atlas
  `chain-audit-checkpoint-staleness` fail (two paired findings: `prd→arch` feeds, PRD
  re-cut 2026-09-17 by the atlas-fold rekey landing ahead of the arch spine's
  2026-09-07 stamp; and `behind-code`, the spine trailing the 2026-09-10 Story 24.4
  live-Artifactory-transport commit). Exit state: `chain-layers-audit-check --project
  pyforge-atlas` verdict `ok`, all four checkpoints pass. Remedy: the PRD's fold was
  citation-only (CAP provenance tags, no FR semantics changed) plus the Epic 12–25 →
  11–24 rekey, so the arch spine's AD-3 *(Amended 2026-08-26 …)* parenthetical — a
  live rule, not dated narrative — was corrected in place from old Epic 13/15 to
  post-rekey Epic 12/14; the 2026-08-26 dated section's own Epic citations were left
  as written per the historical-prose convention. A new `## Currency reconciliation —
  2026-09-18` section documents both the fold and Story 24.4's
  `tools/live_artifactory_transport.py` (as-built confirmation of the already-charted
  `artifactory_downloads` pipeline, no new AD). `updated:`/`currency_review:` bumped.

- **Run 2026-10-04 — 1 finding cleared, single station.** Entry: pyforge-doctor `staleness`, `feeds code→retro`
  (Story 41.4 edited the package `pyproject.toml` on 2026-10-04; the last retro was 2026-09-20). Exit:
  `chain_currency_sweep_check.py --project pyforge-doctor` exit 0. Remedy: a real Epic 41 retrospective
  (`planning-artifacts/retros/retro-pyforge-doctor-2026-10-04.md`); no other edge fired, because the PRD and spine
  were already dated 2026-10-04. Deviation: the retro found a live defect rather than only clearing the edge
  (Story 41.3's INV-A allowlist drops the fold-provenance window, six station Specs red), minted as Story 41.6 in
  the same PR.

- **Run 2026-10-05 — 1 finding cleared, single station.** Entry: pyforge-mason `staleness`, `feeds spec→prd` (the Spec's
  memlog moved to 2026-10-05T12:27 with the Story 19.1 landing; the PRD sat at 2026-10-02). Exit:
  `chain_currency_sweep_check.py --project pyforge-mason` current. Remedy: PRD and spine `## Currency reconciliation —
  2026-10-05` sections folding the six memlog entries (Epic 27 rulings and Story 27.1, the 83.24 guard, Story 19.1); no FR
  or AD change. Epics stayed at 2026-10-03, inside the 2-day window. Deviation: the Spec stage was dated by its memlog's
  git last-touch, not by `SPEC.md`'s `updated:` (2026-09-29), so a landing that only appends to the memlog moves it.

- **Run 2026-10-07 — 1 finding cleared, single station.** Entry: pyforge-marshal `staleness`, `feeds spec→prd` (the
  Spec's memlog moved to 2026-10-07 with the Story 22.15-22.17 mint event; the PRD and spine sat at 2026-10-04).
  Exit: `chain_currency_sweep_check.py --project pyforge-marshal` current. Remedy: PRD § 38 and the spine's
  `## Currency reconciliation — 2026-10-07` fold the 34 memlog entries since the 2026-10-04 re-stamp (four fix mints
  that day, the 2026-10-04..06 landings and surface reconciles, the 2026-10-06 and 2026-10-07 landing-gap mints); no
  FR or AD change. Epics re-stamped 2026-10-07 in the same commit so `arch→epics` stays inside the window. Deviation:
  the 2026-10-06 mint (22.13, 22.14, 53.4, 85.6) had not re-stamped epics, so this stamp names those stories too.

- **Run 2026-10-08 — 1 finding cleared, single station.** Entry: pyforge-herald `staleness`, `behind-code` on the PRD and
  the spine (dated 2026-10-07; Story 32.1, CAP-57, moved the package `pyproject.toml` to 2026-10-08 on
  `dispatch/pyforge-herald/32.1`). Exit: `chain_currency_sweep_check.py --project pyforge-herald` exit 0. Remedy: PRD and
  spine `## Currency reconciliation — 2026-10-08` fold the as-built native `.pptx` export; FR-10.6 and the AD-3 amendment
  line corrected in place (the operator's 2026-10-08 `4.2.1.*` channel pin, the flag gate, the hook's record-only
  plugins); a decision entry on the Spec memlog for CAP-57's stale `>=4.2.1`. Deviation: the truth-up found two gaps the
  finding did not name (multi-line speaker notes and paragraph text are not carried; the native driver is not
  token-driven), recorded for a fix story, not repaired. Epics already sat at 2026-10-08, so `arch→epics` did not fire.

- **Run 2026-10-08 (marshal) — 1 finding cleared, single station.** Entry: pyforge-marshal `staleness`, `behind-code` on
  the PRD and the spine (dated 2026-10-07; on `dispatch/pyforge-marshal/46.9`, `c111fb3799` removed the package
  `pyproject.toml`'s `attr-defined` mypy override for `cli.benchmark`, moving the code stage to 2026-10-08). Exit:
  `chain_currency_sweep_check.py --project pyforge-marshal` exit 0. Remedy: PRD § 39 and the spine's `## Currency
  reconciliation — 2026-10-08` fold Story 46.9 as built (MARSHL-CAP-196's per-layer legs and cache-hit rates, no FR), the
  refusal-path fix (`Severity.HARD` had made every `MRS-BENCH` ERROR path an `AttributeError`) and the spec memlog since
  the 2026-10-07 stamp (Stories 22.18–22.21); AD-4's enforcement sentence corrected in place. Deviation: the truth-up
  found what the finding did not name — three divergences in the benchmark code (a harness `state.json` read outside the
  AD-3 seam, clock reads in `core/`, an artifact that cannot show a leg's isolation) and a PRD defect (the FR-170..FR-195
  `← CAP-n` tags do not match the Spec's CAPs), recorded for fix stories, not repaired. Epics already sat at 2026-10-08.

- **Run 2026-10-12 (mason) — 1 finding cleared, single station.** Entry: pyforge-mason `staleness`, `feeds spec→prd`
  (the Spec's memlog moved to 2026-10-12 with Story 29.1's mint; the PRD sat at 2026-10-09). Exit:
  `chain_currency_sweep_check.py --project pyforge-mason` current. Remedy: PRD and spine `## Currency reconciliation —
  2026-10-12` fold the nine memlog entries since the 2026-10-09 (later) re-stamp (Track B and CFE-retro surface
  reconciles, marshal 96.1's frontmatter collapse, Story 29.1's ruling, design and mint); no FR or AD change. Landed with
  the story's chain on branch `mason-unicorn-pwntools-backport`.

- **Run 2026-10-13 — 1 finding cleared, single station.** Entry: pyforge-doctor `staleness`, `feeds spec→prd` (the
  Spec's memlog moved to 2026-10-13 with Story 46.1's landing; the PRD and spine sat at 2026-10-10). Exit:
  `chain_currency_sweep_check.py --project pyforge-doctor` current. Remedy: PRD and spine `## Currency reconciliation —
  2026-10-13` fold the entries since the 2026-10-10 re-stamp (Stories 42.1, 43.1, 44.1 and 46.1 minted and landed,
  33.1 and 37.1 landed, co-governor surface reconciles); no FR or AD change. Epics sat at 2026-10-12, inside the window.
  Deviation: a dispatched landing (46.1) appended to the memlog and left `main` red on this check; the landing did not
  run the reconciler.

- **Run 2026-10-15 (atlas) — 1 finding cleared, single station.** Entry: pyforge-atlas `staleness`, `feeds code→retro`
  (Story 31.1 moved the package `pyproject.toml` to 2026-10-14; the last retro was 2026-09-20). Exit:
  `chain_currency_sweep_check.py --project pyforge-atlas` exit 0, fleet-wide exit 0. Remedy: a station retro over Epics
  25–29 and 31 (`planning-artifacts/retros/retro-pyforge-atlas-2026-10-15.md`), seven deferred-work rows, and the six
  covered `epic-N-retrospective` keys moved to `done` through a worktree-local feed and `sprint-ledger-sync`; no other
  edge fired. Deviation: written by hand, not `bmad-retrospective -H`, because that skill reviews one epic and writes
  Tier 3. The truth-up found three gaps the finding did not name, recorded as rows and not repaired: `pyforge-deps-test`
  runs for no atlas change, `steward-test` misses the station `src/` its guild-env test reads, and the two `mypy` lanes
  share one cache.

- **Run 2026-10-25 (marshal) — 1 finding cleared, single station.** Entry: pyforge-marshal `staleness`, `feeds
  code→retro` (Story 103.1 moved the package `pyproject.toml` to 2026-10-25 with `mcp>=2.2.0`; the last retro was
  2026-10-11). Exit: `chain_currency_sweep_check.py --project pyforge-marshal` exit 0. Remedy: a station retro over
  Epics 103–105 (`planning-artifacts/retros/retro-pyforge-marshal-2026-10-25.md`), and the `epic-103-retrospective` and
  `epic-104-retrospective` keys moved to `done` through a worktree-local feed and `sprint-ledger-sync`; landed with
  Story 105.1's PR (#2314). Deviation: written by hand, not `bmad-retrospective -H`, for the reason the 2026-10-15 atlas
  run gives. The retro found two defects the finding did not name, recorded as candidate fix stories and not repaired:
  a `claude`-profile run's verify-fix turn launched `cursor-agent`, and a cached local pixi accepted a lock that every CI
  runner refused.

- **Run 2026-10-25 (atlas) — 1 finding cleared, single station.** Entry: pyforge-atlas `staleness` with three edges:
  `feeds code→retro` (marshal Story 103.1 declared `numpy>=2.5.3` in the package `pyproject.toml` on 2026-10-25; the
  last retro was 2026-10-15) and `behind-code` on the PRD and the spine (both 2026-10-22). Exit:
  `chain_currency_sweep_check.py --project pyforge-atlas` exit 0. Remedy: a station retro over Epics 30, 32–38 and Story
  27.6 (`planning-artifacts/retros/retro-pyforge-atlas-2026-10-25.md`); PRD and spine `## Currency reconciliation —
  2026-10-25` (no FR or AD change); the `epic-N-retrospective` keys for 30, 32–35, 37 and 38 moved to `done` through a
  worktree-local feed and `sprint-ledger-sync`. Deviation: drafted by a subagent and checked against the code before
  commit. The truth-up found what the finding did not name, recorded and not repaired: AD-3 counts ten pipelines where
  twelve are registered, the MCP `list_pipelines` text calls its eight-name trigger set the registry,
  `test_dependency_completeness.py` runs on no atlas change (the third recurrence of `DW-atlas-retro-2026-10-15-4`),
  and `brotli` is still undeclared (`DW-atlas-34-5-1`).
