---
type: initiative
title: "guild: the governance every station shares"
parent: program-pyforge
sources: [docs/dreams/pyforge-charter.md, archive/docs/dreams/pyforge-genesis.md, docs/dreams/coverage-gate-independence.md, docs/dreams/feature-flag-governance.md, archive/docs/intake/bmad_feature_flag_governance_prompt.md, docs/dreams/one-chain-per-station.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/capabilities-pyforge-guild/capabilities-pyforge-guild.md]
after: []
status: in-progress
risk: low
surface:
  pyforge-charter: [docs/dreams/pyforge-charter.md, docs/dreams/README.md]
  coverage-gate-independence: [scripts/coverage_gate.py, docs/governance/coverage-thresholds.toml, scripts/coverage_gates_ci.py, scripts/run_station_coverage_gate.py]
  feature-flag-governance: []
  one-chain-per-station: []
owner-dream:
  pyforge-charter: docs/dreams/pyforge-charter.md
  coverage-gate-independence: docs/dreams/coverage-gate-independence.md
  feature-flag-governance: docs/dreams/feature-flag-governance.md
  one-chain-per-station: docs/dreams/one-chain-per-station.md
covers-dreams:
  pyforge-charter: [archive/docs/dreams/pyforge-genesis.md]
fold-exemption:
  feature-flag-governance: governance
---

# guild

## Description

The governance every PyForge station follows: the four Specs under `docs/governance/` (`spec-one-chain-per-station`,
`spec-feature-flag-governance`, `spec-coverage-gate-independence`, `spec-pyforge-charter`). Steward Story 164.10 folds
them into this initiative; its four epics, one for each Spec, record the station Stories that built each rule's mechanism.

## Outcome

Each station reads its shared rules from one initiative of the program.

## Requirements

- GLDCHR-CAP-1: The Charter shall keep every constitutional change auditable through a dated Realization-log entry that names what it superseded and why.
- GLDCHR-CAP-2: The Charter shall assert enforcement only where a named detector exists and fails when the claim is violated.
- GLDCHR-CAP-3: Every reader of a value the Charter fixes (stations, `guild` Dreams, Dream statuses, types) shall take it from `docs/governance/guild-roster.json`.
- GLDCHR-CAP-4: The Charter's Lexicon shall give every noun one job and every job one noun.
- GLDCHR-CAP-5: The Charter shall let a reader name the Smiths and what each one owns without reading code.
- GLDCHR-CAP-6: `docs/dreams/README.md` shall state the Dream frontmatter contract (`type`, `owner`, `status`) and the Dream lifecycle.
- GLDCHR-CAP-7: Each enforcement claim the Charter makes shall have a working detector or refusal that acts on a violation of the claim.
- GLDCHR-CAP-8: The Charter shall record the operating model as installable elsewhere and leave the installer itself to the Marshal.
- GATCOV-CAP-1: `coverage_gate.py` shall live outside every `pyforge.<station>` package, so no station governs the gate that judges it.
- GATCOV-CAP-2: A station shall not lower the thresholds `coverage_thresholds.toml` sets for it without the judging station's verdict.
- GATCOV-CAP-3: An import-linter contract shall forbid any `pyforge.<station>` module from evaluating that station's own CI gate.
- GATCOV-CAP-4: The base normalizer of `scripts/coverage_gates_ci.py` shall name `refs/remotes/origin/<name>` for a bare branch name and for `origin/<name>`, never a local branch or tag.
- FTFLAG-CAP-1: Every `type: feature` story spec, and every v7 Story of `type: story` minted from 2026-12-24, shall carry a `flag:` block or a `flag-exempt:` value the roster lists.
- FTFLAG-CAP-2: A check in `scripts/` shall red each flag-rule violation: no block or exemption, an unlisted exemption, a stray or unread key, a stale flag.
- FTFLAG-CAP-3: Marshal shall consult the FTFLAG-CAP-2 gate in dispatch preflight and refuse a story the gate would red before any session starts.
- FTFLAG-CAP-4: `pyforge-testing-kit` shall ship a flag fixture and an ON/OFF parametrize helper for unit, integration and Playwright tests.
- FTFLAG-CAP-5: The one flag tree shall hold per-environment overlays and, in flagd `metadata`, each flag's owner, story key and lifecycle dates.
- FTFLAG-CAP-6: The `_bmad/custom/` overrides `bmad-agent-po.toml`, `bmad-agent-dev.toml` and `bmad-tea.toml` shall carry the author's, the builder's and TEA's flag mandates.
- FTFLAG-CAP-7: Doctor shall inventory each station's runtime-reachable capabilities against the flag tree, so each Smith can retrofit one flag per capability.
- CHNSTN-CAP-1: Each station chain shall take new work as a dated Dream section, memlog append, `CAP-n` and Story, and a new folder only with `fold-exemption:`.
- CHNSTN-CAP-2: A doctor source shall fail, in `detectors-ci`, any new Dream or Spec folder that lacks a valid `fold-exemption:`, judged against a dated baseline.
- CHNSTN-CAP-3: Each station fold shall rebase its chain to one current state across the four BMAD phases, numbered from 1 with no gaps.
- CHNSTN-CAP-4: The station Spec's memlog shall be a per-CAP-range shard set that `memlog.py append` routes by CAP. Retired 2026-12-27: v7's `memlog.py` has `init`, `append` and `set` only.
- CHNSTN-CAP-5: Every PRD requirement shall cite one or more defined capabilities, never a Constraint, a Charter clause, an AD or a decision id.
- CHNSTN-CAP-6: Each of the eight station initiatives shall stay `in-progress`, `done` belonging to its epics, its Stories and its capabilities.
- CHNSTN-CAP-7: The memlog of `spec-foundry-regenerate-not-fold` shall name the eight folded station Specs and this standard as B's starting five-fields and discipline.
- CHNSTN-CAP-8: The marshal fold shall execute CHNSTN-CAP-3 on `pyforge-marshal`: 58 Spec folders to 1, 55 Dreams to 1, PRD re-derived.
- CHNSTN-CAP-9: `CHAIN-STANDARD.md` shall hold the fleet's terms, each defined once, with their hierarchy, relations, sequence and the fold-PR checklist.
- CHNSTN-CAP-10: Any agent shall keep one chain per station by three verbs: lock, exemption and mop.
- CHNSTN-CAP-11: Each fold shall move what the fleet retires to `archive/<original path>`, preserving structure and deleting nothing.

## Constraints

- **Tier 0 outranks everything.** No Spec, PRD, architecture or detector may contradict the Charter. Where one does, the Charter is right *or* it is amended — never quietly diverged from. §5 was contradicted by `pyforge-genesis.md` frontmatter and by `GUILD_DREAMS` for weeks, and nothing flagged it because the two drifted *compatibly*.
- **The amendment must move the artifacts with it.** An amendment that changes a constant and leaves a mirror stale is half-applied. The §5 amendment required edits in the Dream, two detectors and the board.
- **~~Duplicated constitutional constants are a standing hazard. `GUILD_DREAMS` lives in two files by necessity (one runs in bare CI). Any change touches both, in the same commit.~~ — RETIRED 2026-09-09.** The necessity it rested on is gone: `guild-roster.json` is stdlib-JSON and repo-relative for exactly the bare-CI reason, so the constants have one home and no second file is required. What replaces it is stricter, not looser — see GLDCHR-CAP-3: a hardcoded copy is now a finding on sight, not a maintenance obligation.
- **An external vocabulary is cross-walked, never merged.** The Intelligence Hub's terms land as a cross-walk subsection in the Charter's § The Lexicon (after § *Outcome and mechanism*, before § *The chain, read both ways*), in two blocks: Hub noun → Lexicon noun(s) with a closed `Relation` enum (`identity` · `subset` · `collision (n→1)` · `rule, not noun` · `none`), and — the point of the exercise — a reverse block of Lexicon nouns with no Hub counterpart (Charter §1, Guild §3, Stations §5), showing the seven doing work the paper's seven cannot express. Two hazards the first block must not blur: **Cogs is a collision (2→1)** over Smiths §4 and Skills §6, and adopting it would undo §6's argument ("the unit of execution, *wielded, never worn*"); **Gates maps to a rule, not a noun**, since "the hand that builds is never the gate that judges" already makes Gate load-bearing at the doctrine level, so importing the paper's Gate gives one word two jobs. The gap analysis, tool inventories and file-path cells stay in steward's `spec-pyforge-steward/vocabulary-map.md`; the Charter gets the correspondence and the rule, which keeps it free of anything that goes stale when the paper revs.
- **The Charter does not prescribe craft.** It names who is accountable, never how a craft works — that is each station's Spec.
- **Constitutive ≠ homeless, and ≠ buildable.** *(Absorbed 2026-08-08.)* This chain lives in `docs/governance/`, not under `_bmad-output/projects/` — no Smith may own the document that constitutes the Smiths. Nothing here ships as code.
- **This chain holds no station's work.** *(Absorbed 2026-08-08.)* If a chain lands in `docs/governance/` that is owned by a Smith, that is a filing error, not an exception.
- Charter §6 is ruled **broad** (2026-09-14): any check that can red a Marshal PR judges the Marshal.
- Doctor cannot host a blocking gate — it is constitutionally advisory.
- No station's floor drops as a side effect. The 80/70 defaults are `spec-pyforge-testing-charter` TEST-CAP-4's, not this effort's to renegotiate.
- The AD-3/AD-4 import-linter contract is amended deliberately, with reasoning, or not at all.
- Marshal's verdict lattice is out of scope — the investigation cleared it.
- **One tree, one provider, no egress** (canopy:AD-11). No flagd daemon, no hosted service, no second format. A product that stands alone is outside the one tree: it is switched by flags of its own, and each Story that builds it says so with the exemption `standalone-product` (operator ruling 58 of `docs/dreams/pyforge-pipeline-workbench.md`, 2026-12-25).
- **The hand that builds is never the gate that judges** (Charter §6). The evaluator ships outside every `pyforge.<station>` package, and the exemption list sits beside `guild-roster.json`.
- **Frozen exit-code domains hold in both flag states.** Examples: atlas's `{0,1,2,130}` and each station's `verdict.py`. An OFF verb refuses with the station's existing usage code; it mints no new code.
- **A flag-OFF check is never a silent green** (fidelity-enforcement). A gated detector reports `skipped (flag off)`, and gates themselves are exempt (`detector-or-gate`). *(Amended 2026-12-29:)* once doctor Epic 96 lands, each gate sits behind its own permanent timing flag, a gate that is off is a recorded skip, and `detector-or-gate`, `no-new-user-surface`, `docs-only` and `standalone-product` retire for new Stories while exemptions already carried stay. *(Amended 2026-12-30:)* each gate sits behind a binary on/off switch read from `origin/main`, and GitHub workflow triggers decide when work runs.
- **The exemption list is closed.** Changing it is a governance act, not a code change.
- **Isolation holds.** `src/platform/` never imports `pyforge.*`, and station code reads flags only through `pyforge.core` or `django_pyforge.flags`.
- **"Off in production" waits for FTFLAG-CAP-5.** It cannot be required until per-environment overlays exist, so FTFLAG-CAP-5 is a prerequisite of FTFLAG-CAP-2's `default per environment` check, not a waiver of it.
- **Precedence (operator, 2026-09-16): the evergreen standard > historical accuracy > current implementation.** CAPs, epics **and stories** renumber freely into one sequential station namespace — provenance is a memlog line and the fold PR's re-key map, not preserved numbering. An absorbed folder is reduced to a pointer header plus its memlog; derived bodies are disposable, git is the historical record. The PRD is re-derived *to* the standard, never reconciled to past FR numbering. Where a detector, doc, or README convention encodes the old shape, the standard wins and the artifact moves — never the reverse.
- **Eventual consistency.** The fleet converges one station PR at a time; a folded station and an unfolded one both pass every detector throughout. `chain-sprawl-check` baselines from a dated snapshot — only *new* unexempted folders are findings. No flag day.
- **Evergreen and portable.** Written once, applied to both roots — `rxm7706/local-recipes` (A) now, `rxm7706/python-foundry` (B) on cutover; A writes the chain until the flip. B inherits Dream-append- first, the exemption vocabulary, the seam rule, and FR ← CAP as its starting discipline (CHNSTN-CAP-7 records the standard, not just the eight Specs).
- **Sequence (operator, 2026-09-16; mason correction 2026-09-17).** Marshal (CHNSTN-CAP-8, the pilot) → steward (second; the eventual-consistency proof) → herald (third) → scribe · doctor · atlas · warden · mason **in parallel** (one worktree each, physical paths, no `bmad-switch`). The earlier claim that mason was already one Spec is stale (lesson 30): mason had twelve Spec folders and took a full CHNSTN-CAP-3 rebase (`spec-pyforge-mason` MASON-CAP-1..27; PR #1411). CHNSTN-CAP-1/2 landed before marshal's fold so it did not refill while underway. The six-station wave landed as PRs #1409–#1414.
- **Re-key, never regress.** `ledger-regression-check` and `story-status-check` must stay green through a renumbering; the re-key map is what makes that true. Merged-story proof stays `git merge-base`, never the key.
- No new machinery beyond CHNSTN-CAP-2 and CHNSTN-CAP-5's check; every fold mechanism already exists with precedent (archive-in-place ×14, `covers-dreams:`, `absorbed` ×5, `superseded` ×2, `bmad-spec` ID preservation, INV-A ranges, surface-overlap tolerance).
- Never hand-edit a `SPEC.md`; a fold is memlog appends plus re-derive.
- The decision **record** is never deleted — memlogs and git history survive every fold. Folders archive and point; their bodies need not.
- The PRD stays a BMAD artifact — derived, not retired (operator, 2026-09-16).
- Eight station chains plus the Guild's; never one fleet chain.
- Known costs accepted and named: surface drift degrades from "which Spec" to "which station"; a station fold is multi-day real-story work.
- **Portable rerun (operator, 2026-09-17).** Do not mint a new `docs/dreams/*.md` for this ritual (that breaks 1:1). Do not reset or un-archive. Do not treat another fleet-wide fold as the standing practice — 1:1 is the lock. CHAIN-STANDARD §7 is the mop checklist; §3 is the lock sequence. `pixi run -e pyforge-guild`; `local-recipes` only when the change needs the recipe factory. Never `scripts/bmad-switch` from a parallel agent. Parallel folds: one worktree per station; serialize shared memlogs, `fr-baseline.json`, and `capability-ledger.yaml`; `gh pr merge --merge` one at a time.

## Done when

- Steward Story 164.10 has folded the four governance Specs into this initiative.

## Boundaries

- Non-goal: **Rewriting the Charter into a Spec.** The two are different nouns; this governs the document's integrity, not its content.
- Non-goal: **Gating amendments on tooling.** A constitutional change may precede its enforcement — but the gap is recorded, not left implicit.
- Non-goal: **Extending `guild` beyond what §5 admits.** *(Until 2026-11-25 this read "Extending `guild` beyond this one Dream".)* Closed at one Dream by §5 as amended 2026-08-08, and re-opened on 2026-09-14 for one further shape only: a gate that judges all eight Smiths (`guild_dreams` names four Dreams on 2026-11-25). Any other `guild` is an unassigned Dream hiding behind a collective noun. **And not retiring it either (2026-09-09):** `guild` names the *absence of a station* — the one legal way for a Dream to have no accountable Smith — which is a job no other value does. §5 states the reason on the next amendment.
- Non-goal: **The installer.** *(Absorbed 2026-08-08.)* Standing up a greenfield or brownfield repo is buildable work owned by the Marshal. This Spec records the seed; it never specifies the machine that plants it.
- Non-goal: **A ninth station.** *(Absorbed 2026-08-08.)* `guild` marks a Dream above the roster, never beside it.
- Non-goal: Re-thresholding anything. This is about *who may change a floor*, never what the floor is.
- Non-goal: Making Doctor's detectors blocking fleet-wide — that reverses the 2026-07-31 operator decision. `DW-VOCAB-2026-09-14-16` was ruled separately the same day for exactly one row (`ledger-regression` is a scoped blocking step in `detectors.yml`); anything wider is its own ruling.
- Non-goal: Rewriting the eight `pyforge-<station>-coverage-gate` pixi tasks as an end in itself; they are callers and follow whatever home is chosen.
- Non-goal: A flag service, a flagd daemon, or any SaaS flag provider (LaunchDarkly, Waffle, environment variables as a provider).
- Non-goal: Targeting rules (user, tenant) in v1 (Q5), and experimentation analytics or percentage-rollout statistics.
- Non-goal: Flags for `fix`, `chore` or `docs` stories (Q1).
- Non-goal: A second PR verdict. The gate is one detector inside the one merge gate (`detectors-ci`), and `warden scan` stays the sole dependency verdict.
- Non-goal: Editing installer-owned BMAD `SKILL.md` files. The mandate travels through `_bmad/custom/` overrides.
- Non-goal: Rewriting what a shipped story delivered. A fold renumbers epics and stories (CHNSTN-CAP-3 (g)); done work keeps its status, not its number. *(Until 2026-11-25 this read "Rewriting shipped stories or renumbering existing epics", the wording from before the 2026-09-16 rebase ruling.)*
- Non-goal: Touching `implementation-artifacts/` (Tier 3).
- Non-goal: Any change on B (`python-foundry`) — this Spec prepares A's contract; B re-derives (`spec-foundry-regenerate-not-fold`).
- Non-goal: Consolidating across stations (a marshal CAP never moves to steward).
- Non-goal: Reopening CHNSTN-CAP-3 rebase rules, un-archiving folded Dreams, inventing a fifth `fold-exemption`, or binding the rerun to one agent harness (CHNSTN-CAP-10).

## References

- parent — _bmad-output/program-pyforge/program-pyforge.md, section Capabilities
- companion — one-chain-per-station/CHAIN-STANDARD.md
- companion — capabilities-pyforge-guild/capabilities-pyforge-guild.md, each capability's former line text, intent and Success

## Notes

- Written by hand (steward Story 164.3, spec-pyforge-steward STEWRD-CAP-194).
- Decision: 2026-12-19 — operator ruling (dx), 'Guild epics per Spec (Recommended)': the guild holds one epic for each Spec; each entry names the station Story that built a mechanism and its plan cites that Story's plan as evidence, so `tickets.py trace` shows each covered id resting on the work that enforces it (steward Story 166.4).
- Parked: GLDCHR-CAP-1, GLDCHR-CAP-2, GLDCHR-CAP-4, GLDCHR-CAP-5, GLDCHR-CAP-6, GLDCHR-CAP-7, GLDCHR-CAP-8 — operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)': no station Story enforces these document-integrity properties of the Charter, doctor Story 21.1 ruled "do not mint a Charter epic", and the Guildhall half of GLDCHR-CAP-7 waits on the Section 7 referent.
- Dropped: CHNSTN-CAP-4 — operator ruling 2026-12-19 (dy), 'Dropped (Recommended)': its mechanism, a per-CAP-range shard set that `memlog.py append` routes, belonged to the v6 Spec memlog and retired with it; v7's `memlog.py` has `init`, `append` and `set` only.
- Decision: 2026-12-26 — canonical alignment: the ticket's lines take the ruled names; the memlog holds the decision.
- Decision: 2026-12-27 — CHNSTN-CAP-4 retires; the Dropped line of 2026-12-19 stands, and the id-map marker and ledger row now say retired.
- Decision: 2026-12-29 — FTFLAG-CAP-1, FTFLAG-CAP-2, FTFLAG-CAP-5 and FTFLAG-CAP-7 are amended for permanent flags and gate flags, built by doctor Epics 96 and 97. The memlog holds the decision.
