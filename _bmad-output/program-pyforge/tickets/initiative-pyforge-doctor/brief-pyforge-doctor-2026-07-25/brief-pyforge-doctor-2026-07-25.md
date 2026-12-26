---
title: 'Product Brief: Doctor (pyforge-doctor)'
status: complete
created: 2026-07-25
updated: '2026-12-07'   # RE-STAMPED 2026-12-07 (the operator's answers reach doctor's part of the move to BMAD v7): chain-currency cascade; vision, problem, scope and success criteria unchanged. See § Currency reconciliation — 2026-12-07 (the operator's answers reach doctor's part of the move to BMAD v7). Prior '2026-12-06'   # RE-STAMPED 2026-12-06 (doctor's detectors read the v7 ticket tree): chain-currency cascade; vision, problem, scope and success criteria unchanged. See § Currency reconciliation — 2026-12-06 (doctor's detectors read the v7 ticket tree). Prior '2026-11-26'   # RE-STAMPED 2026-11-26 (the tag rule reaches station source): chain-currency cascade; vision, problem, scope and success criteria unchanged. Prior 2026-11-12: RE-STAMPED 2026-11-12 (cutover readiness, landed; doctor Story 57.3): chain-currency cascade (research -> brief) for _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/cutover-readiness-audit-2026-11-10.md; the product scope does not change. See § Currency reconciliation — 2026-11-12 (cutover readiness, landed). Prior '2026-11-05'   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (research -> brief); no CAP, FR or AD is minted. Prior '2026-11-01'
inputs:
  - 'docs/dreams/pyforge-doctor.md'
  - 'docs/dreams/ecosystem-crew.md § 6 Doctor'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/domain-preflight-health-diagnostics-tooling-research-2026-07-25/domain-preflight-health-diagnostics-tooling-research-2026-07-25.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/technical-pyforge-doctor-cli-architecture-research-2026-07-25/technical-pyforge-doctor-cli-architecture-research-2026-07-25.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/domain-preflight-health-diagnostics-tooling-research-2026-08-08/domain-preflight-health-diagnostics-tooling-research-2026-08-08.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/technical-pyforge-doctor-cli-architecture-research-2026-08-08/technical-pyforge-doctor-cli-architecture-research-2026-08-08.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/documentation-currency-and-repeatable-refresh-2026-09-19.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/market-doctor-health-diagnostics-2026-08-08.md'
  - '_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/egm-audit-2026-11-01.md'
  - 'src/shared/packages/pyforge-warden/src/pyforge/warden/{cli,engines}.py (--doctor exit-code + subprocess-seam precedent)'
type: brief
---

# Product Brief: Doctor (pyforge-doctor)

## Executive Summary

Doctor is the pyforge Ecosystem Crew's health and diagnostics station: a single CLI
(`doctor`, package `pyforge-doctor`, module `pyforge.doctor`) that gives the factory one
bedside manner over instruments that already exist. Today, verifying the factory is
sound before a run means separately remembering to check pyforge-warden's engine
self-check; watching fleet health means separately remembering `feedstock-health`,
`staleness-report`, `behind-upstream`, `cve-watcher`, and `release-cadence` each have
their own invocation, their own output shape, and no shared vocabulary for severity.
Doctor does not replace any of these — it wraps them behind three verbs (`check`,
`monitor`, `diagnose`) so a missing engine fails fast before a build starts, fleet
drift surfaces as one pulse instead of five separate reports, and every finding ends
in an ordered, explainable prescription rather than a pile of unranked warnings.
**[ASSUMPTION]** "Why now": Doctor is the next crew station to formalize (per
`docs/dreams/ecosystem-crew.md`, alongside Scribe/Steward/Marshal/Mason), and its
consolidation targets (warden's self-check, atlas's health/watch CLIs) are already
shipped and stable — the cost of building Doctor now is almost entirely integration,
not new instrumentation.

## The Problem

The factory already produces excellent health signal — pyforge-warden's engine
self-check, conda_forge_atlas's staleness/behind-upstream/CVE/cadence CLIs — but that signal is
scattered across tools an operator (or an agent like Marshal orchestrating a bmad-loop
run) has to know about, invoke individually, and manually reconcile. Three concrete
pains follow directly from the Dream and the domain research:

- **No pre-flight gate.** Nothing today stops a factory run from starting with a
  missing `osv-scanner` binary or a misconfigured environment — the failure surfaces
  mid-build instead of in the first five seconds, wasting the run and obscuring the
  real cause behind a downstream error. (Domain research: every comparable tool —
  `brew doctor`, `flutter doctor`, `npm doctor` — treats this exact failure mode as
  the reason the pattern exists.)
  **[ASSUMPTION]** Marshal (the bmad-loop orchestrator) is the primary machine
  consumer of this gate; the repo maintainer is the primary human consumer when
  running things by hand.
- **No fleet pulse.** An operator who wants to know "which of my feedstocks got worse
  this week" has to run `staleness-report`, `cve-watcher --since-days 7`, and an
  abandonment-signal query separately, in three different output shapes, with no
  single "here's what changed" view. (Domain research: this is exactly the gap
  Renovate's Dependency Dashboard exists to close for its own ecosystem, and exactly
  the gap conda_forge_atlas is architecturally positioned to close natively — no third-party
  aggregator needed, unlike Renovate's own users.)
- **No prescription.** Findings across warden (KEV/EPSS-gated CVEs) and atlas
  (staleness lag, abandonment, CWE category) exist but nothing ranks them into "do
  this first, this second, this can wait" — an operator has to build that judgment
  call from scratch every time, and there's no shared, explainable ordering logic
  (technical research: Dependabot's own documented failure mode is exactly this —
  signal buried, no default ranking, operators re-deriving priority by hand).

## The Solution

Doctor wraps three existing signal sources behind one CLI and three verbs, doing
ranking and normalization work, not new scanning:

- **`doctor check --env --engines`** — pre-flight. Wraps pyforge-warden's existing
  `--doctor` self-check (engine availability/version) as a library call, and adds one
  genuinely new check category: environment/credential hygiene (first target: the
  known `JFROG_API_KEY` unconditional-injection pattern in `_http.py`, where the
  header attaches to every outbound request once the env var is set, regardless of
  host — exactly the shape of finding this check category exists to catch). Read-only,
  non-mutating, tri-state (ok/warn/fail) result per check — never a binary pass/fail,
  matching the domain convention every surveyed pre-flight tool converged on
  independently.
- **`doctor monitor --fleet --watch staleness,cve,abandonment`** — continuous pulse.
  Queries conda_forge_atlas's existing `feedstock-health`/`staleness-report`/`behind-upstream`/
  `cve-watcher`/`release-cadence`/`adoption-stage` surfaces (CLI or MCP tool, decided at
  architecture stage) and normalizes their output into one envelope tagged by which
  instrument produced each finding — SARIF's aggregation discipline (multi-run,
  tool-tagged, schema-validated) without adopting SARIF's static-analysis-specific
  spec surface.
- **`doctor diagnose --target … --prescribe`** — root cause + ordered worklist.
  Partitions findings into actionable-now / blocked-on-upstream-fix / accepted-risk
  (never silently dropping a blocked finding), then ranks the actionable set by
  severity × exploitability (reusing warden's KEV/EPSS gates and atlas's CWE/EPSS
  overlays) with blast-radius/lag-magnitude as a tiebreaker (reusing `behind-upstream`'s
  existing major/minor/patch lag classification) — a ranking layer over data the fleet
  already has, not a new resolver.

**Exit-code framing (carried from warden's own precedent):** `doctor check` and
`doctor monitor` report *operability*, not policy — their exit code answers "is the
machine/fleet sound," mirroring warden's `--doctor` flag, which deliberately returns
only `{0, ERROR}` and never the policy-gate `1` ("doctor reports operability, not
policy"). `doctor diagnose` is a read-only report; whether its output becomes a policy
gate anywhere is a decision left to whatever consumes it (e.g., a future CI step),
not baked into Doctor's own exit code. **[ASSUMPTION]** — flagged for the PRD/
architecture stage to confirm or refine.

## What Makes This Different

Doctor's only real "moat" is that it doesn't need one: conda_forge_atlas already has the
fleet-scale data model that comparable open-source tools (Renovate) have to hand-roll
a workaround for (a custom JSON aggregator or a third-party operator layer), and
pyforge-warden already has the exact typed subprocess-safety and exit-code discipline
Doctor needs for its own `check` verb. Building Doctor is consolidation-and-ranking
work on top of two already-shipped, already-trusted subsystems — the honest
differentiator is *integration completeness and ranking quality*, not a new detection
capability. If Doctor's prescription ranking turns out to be no better than an
operator eyeballing warden's and atlas's outputs side by side, it has not earned its
keep; the bar is genuinely higher-quality triage, not just fewer keystrokes.

## Who This Serves

- **Factory operators (human)** — the repo maintainer running the factory day to day.
  Needs: a five-second pre-flight before kicking off a recipe/feedstock run, a weekly
  "what changed" fleet glance, and a punch list when triaging a specific
  feedstock/target instead of re-deriving priority from raw CVE/staleness data by hand.
- **Agents (machine)** — Marshal (bmad-loop orchestrator) and other BMAD skills that
  currently have no formalized pre-flight gate before spinning the factory, and no
  shared vocabulary for "is this environment healthy enough to proceed." Needs: a
  stable, scriptable exit-code contract and machine-parseable (JSON) output for
  `check`/`monitor`/`diagnose`, not a human-only text report.
  **[ASSUMPTION]** Agent-consumers are read-only callers (they invoke `doctor check`
  and act on its exit code / JSON output); Doctor does not need an agent-specific API
  surface beyond a well-behaved CLI + `--json` flag family, consistent with warden's
  own CLI-first design.

## Success Criteria

- `doctor check --env --engines` becomes the pre-flight step Marshal/bmad-loop runs
  before every factory loop-up, and a missing engine or bad credential-scope config is
  caught there — not surfaced later as a confusing mid-build failure.
  **[ASSUMPTION — measurable target for PRD]**: zero mid-build failures attributable to
  an environment/engine condition `doctor check` could have caught, measured over the
  first N factory runs after adoption.
- `doctor monitor --fleet` replaces the operator's manual multi-CLI weekly-glance
  habit — i.e., it gets used in practice, not just built. **[ASSUMPTION]** self-reported/
  observed adoption is the only feasible v1 success signal for an internal single-operator
  tool; no analytics infrastructure is in scope.
  **[ASSUMPTION]** the JFROG_API_KEY-style credential-hygiene check (or its category)
  is live in `doctor check --env` by v1, since it's the one genuinely new detection
  capability and the Dream names it as a concrete worked example, not an aspiration.
- `doctor diagnose --prescribe`'s ordering is judged by the operator as *at least as
  good as* manually cross-referencing warden + atlas output for the same target —
  the ranking has to earn trust, not just exist.

## Scope

**In (v1):**
- `doctor check --env --engines`: wraps warden's `--doctor` self-check (library call,
  not a second subprocess reimplementation) + a new credential/env-hygiene check
  category (JFROG_API_KEY-shaped findings as the worked example).
- `doctor monitor --fleet --watch staleness,cve,abandonment`: normalizes conda_forge_atlas's
  existing health/watch CLI or MCP-tool output into one tagged, schema-validated
  envelope.
- `doctor diagnose --target … --prescribe`: partition (actionable/blocked/
  accepted-risk) + rank (severity × exploitability × blast-radius) over existing
  warden + atlas signals.
- In-repo pixi build-workspace member at `src/shared/packages/pyforge-doctor/`,
  mirroring `pyforge-warden`'s `pixi.toml` `[feature.pyforge-warden.*]` pattern
  (conda + wheel/sdist build, dedicated pixi env, test task).
- JSON output mode on every verb (agent-consumer requirement).

**Out (v1 — explicitly deferred, not rejected):**
- Any auto-remediation / actuator (`doctor --fix`, opening PRs, mutating files) — v1
  is strictly read-only across all three verbs, matching every surveyed domain
  precedent (`brew doctor`, `flutter doctor`, warden's own `--doctor`).
- A persistent fleet-health surface (dashboard, committed status file, tracked issue)
  — v1 is CLI-output-only; whether `monitor --fleet` needs a Renovate-Dashboard-style
  persistent view is deferred to the PRD.
- A real dependency-graph resolver for `--prescribe` ordering (topological sort over
  actual version-pin edges) — v1 uses ranking + lag-magnitude tiebreakers only; true
  graph-ordering is flagged as a possible v1.x addition if a real multi-hop
  remediation case shows up.
- New scanning engines of any kind — Doctor never adds a new source of truth, only
  consolidates existing ones (warden, atlas). Any future new check category (beyond
  credential/env hygiene) is out of v1 scope.

## Vision

If Doctor succeeds, "run `doctor check` first" becomes as automatic a habit for this
factory as `brew doctor` is for a broken Homebrew install — the default first move
when anything looks wrong, and a silent, trusted gate the rest of the crew (Marshal
especially) runs without being asked. `doctor monitor --fleet` becomes the weekly
pulse-check that replaces manually running five separate atlas CLIs, and
`doctor diagnose --prescribe` becomes trusted enough that its ordering is followed
by default rather than second-guessed. Longer-term, as the Ecosystem Crew's other
stations (Steward for credentials/ops, Scribe for knowledge) come online, Doctor is
the natural home for cross-crew health signal — but v1 stays deliberately narrow:
prove the consolidation-and-ranking thesis on warden + atlas before widening scope.

## Open Questions (carried to PRD)

- Does `doctor check --engines` call warden's self-check as a library import or as a
  subprocess? (Technical research flags this as needing an explicit ADR given
  warden's "sole subprocess site" ownership rule.)
- Does `monitor --fleet` go through conda_forge_atlas's MCP tool surface or its CLI layer?
- Is a persistent fleet-health surface (vs. CLI-output-only) needed for v1, or is that
  legitimately v1.x?
- Exact scope of the credential/env-hygiene check category beyond the JFROG_API_KEY
  worked example — is this a narrow one-off check or a general pattern (any
  unconditional-injection-shaped credential leak)?
- Does Doctor need its own typed finding taxonomy, or does it import warden's
  `ErrorKind`/`models.py` directly?

## Assumptions

- No market-facing sections (TAM/pricing/GTM/competitive-share) — Doctor is an
  internal developer tool with a single operator and a small set of agent-consumers,
  per the task's explicit audience framing.
- Headless/express drafting: this brief was produced without an interactive
  discovery conversation. Every `[ASSUMPTION]`-tagged claim above is an inferred
  reasonable default from the Dream, the Ecosystem Crew charter, and the two research
  reports (`domain-preflight-health-diagnostics-tooling-research-2026-07-25.md`,
  `technical-pyforge-doctor-cli-architecture-research-2026-07-25.md`) — the PRD stage
  should treat them as a starting point to confirm or revise, not as settled fact.

## Currency reconciliation — 2026-08-26

*Chain-currency sweep (CHAIN-CURRENCY-RUNBOOK.md): the 2026-08-08 research refresh wave
(`domain-…-2026-08-08.md`, `technical-…-2026-08-08.md`, `market-doctor-health-diagnostics-2026-08-08.md`,
now listed in `inputs:`) post-dated this brief. This section folds those reports' findings
in and marks which of the brief's framings they settled. The body above is preserved as
the 2026-07-25 problem statement; where it conflicts with this section, this section wins.*

**The bet paid off — the brief's thesis is post-ship fact, not framing.** Doctor's v1
(the three verbs, 16 stories, Epics 1–4) shipped in full via PRs #156/#162/#167/#290/#299/#303,
and the 2026-08-08 domain refresh verified that every load-bearing convention this brief
imported from the domain survey **held under implementation pressure**: read-only enforced
by an AST meta-test (not discipline), tri-state `DoctorStatus` load-bearing in real
normalizer semantics, the "operability, not policy" exit-code split adopted wholesale from
warden, and the brief's strongest prediction — that conda_forge_atlas already *is* the fleet-scale
data model Renovate users hand-roll — confirmed: `monitor --fleet` shipped four axes with
zero new data pipeline.

**All five Open Questions carried to the PRD are answered** (domain refresh §2; technical
refresh §1):

1. *Library import or subprocess for warden's self-check?* — **Library import**, at one
   sanctioned lazy import site (`sources/warden.py`, AD-1), meta-test-enforced.
2. *MCP tool surface or CLI for `monitor --fleet`?* — **Both, MCP-first with CLI fallback**
   (AD-6), attempt-and-fall-through rather than detection; the pattern was designed once and
   reused three times (staleness → cve/abandonment → adoption) without divergence.
3. *Persistent fleet-health surface: v1 or v1.x?* — **v1.x, then shipped**: graduated to
   FR-11 in the 2026-08-02 dream-consolidation pass and delivered as `fleet_surface.py`
   (Story 4.2).
4. *Credential-hygiene scope beyond JFROG_API_KEY?* — resolved by shipping the general
   env-hygiene AST scanner (`checks/env_hygiene.py`) with per-finding tri-state semantics
   rather than a category-wide severity answer; the JFROG_API_KEY worked example is caught,
   host-scoped attaches are not.
5. *Own taxonomy or import warden's `ErrorKind`?* — **Own closed taxonomy** (AD-3),
   deliberately; zero cross-package vocabulary drift in four epics vindicated the call.

**Success criteria, as measured at the refresh:** the consolidation half is structurally
delivered (one CLI, one schema-versioned `DoctorReport`, `--json` everywhere, the 5-second
budget guarded by a benchmark that also asserts a minimum findings count). The *adoption*
half — Marshal running `doctor check` unprompted before every factory loop-up — was the
open item as of 2026-08-08; its wiring lives outside Doctor's own stories.

**Scope statement is now historical.** This brief bounded v1 to consolidation over
warden + atlas. The station has since grown far past that boundary under later planning
artifacts (not this brief): the Charter §6 verdict re-homing (PRD FR-14/FR-15 — Doctor
is now the home for every detector judging another station's artifact), deferred-work
visibility and re-verification, the fleet hygiene sweep, BMAD core/suite drift watch,
the chain-layers currency audit, gather/prescribe hook plugins, and the Canopy tiers
(portal slice at `/stations/doctor/`, MCP face `POST /stations/doctor/mcp`, SKF skill +
persona) — see `tickets.toml` Epics 5–18 and the successor Specs under `specs/`. Per the
Unifying Strategy (`spec-pyforge-unifying-strategy`), Doctor's estate role is fleet
vitals and prescriptions whose findings stay **advisory or Warden inputs — never a
second PR gate** — a constraint this brief's "operability, not policy" framing
anticipated and that now binds fleet-wide.

## Currency reconciliation — 2026-09-19

*Chain-currency sweep: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/documentation-currency-and-repeatable-refresh-2026-09-19.md`
(now in `inputs:`) post-dated this brief. It was written while reviewing PR #1529 — a parallel
agent's "estate overview" documentation pass — and asks a question this brief never framed:
who owns the repository's human documentation, and what makes refreshing it repeatable.*

**What the research settled, and how it lands on Doctor.** The repo's Diátaxis shelf
(`docs/{tutorials,how-to,reference,explanation}`, mapped by `docs/MAP.md`) had drifted in
four ways the research ranks: stale facts in authored pages (pixi-env defaults, task names,
detector counts), a MAP that named pages it did not have, one-off "overview" pages with no
source of truth to refresh from, and — the PR's own contribution — 130 per-skill `README.md`
stubs under `.claude/skills/`, a tree the BMAD installer regenerates and deletes on upgrade
(71 deletions in 6.10→6.11), so anything authored there is lost silently. Four operator
rulings followed (research §4): the stubs go; a machine-readable registry (`docs/map.yaml`)
becomes the twin of `docs/MAP.md`; **Doctor owns the docs-currency chain end-to-end**
(detector, registry render, generated reference pages); the fourteen authored pages stay,
corrected now and registered with their `sources:`.

**Why this is Doctor's and not a new station's.** The brief's framing — Doctor judges another
station's artifact and stays advisory (FR-15, Charter §6) — already covers documentation:
the shelf is an artifact every station produces into and none owns, and a docs-currency
finding is a prescription, never a PR gate on prose. `docs-map-hygiene` (Story 30.1) is the
first source of that family; the registry and the generated pages follow as Stories 30.2 and
30.3 (`spec-pyforge-doctor` DOCTOR-CAP-83, DOCTOR-CAP-84; PRD FR-17).

**What this brief's scope statement now reads as.** "Fleet vitals and prescriptions" gains
one more vital sign — whether the documentation matches the code it describes — measured the
same way as the others: from the code and manifests (`pixi.toml`, the station CLIs, the
detector registry), never from the prose's own claims.

## Currency reconciliation — 2026-11-01

*Chain-currency sweep (`research→brief`): `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/egm-audit-2026-11-01.md` (now in `inputs:`) post-dated this
brief. It is the station's record of the one-time Elephant-Goldfish (EGM) fleet audit, landed by marshal Story 113.7
(`spec-pyforge-marshal:MARSHL-CAP-302`): fresh-context reviewers read Doctor's newest capability slice (DOCTOR-CAP-89..DOCTOR-CAP-93, the
2026-10-13, 2026-10-14 and 2026-10-26 Dream entries) and the epics that decompose it (Epics 45, 48 and 50).*

**What the research settled.** 30 findings: 18 at the mint stage (all 18 accepted) and 12 at the decompose stage
(6 accepted, 6 rejected because the tracked story specs already carried the clauses the reviewers missed in
`tickets.toml`); 24 accepted, 6 rejected, 0 deferred, every one re-checked against `main` at `03a7aff5d9` and accepted by
the operator on 2026-11-01. Of the 24, 14 were fixed by re-deriving the Spec (DOCTOR-CAP-89..DOCTOR-CAP-93 amended in place, ids
unchanged; a pointer-only `glossary.md` companion added), 7 by three fix stories (45.4, 48.3 and 50.2, all `done`),
and 3 by append-only notes on Stories 48.1 and 50.1.

**How it lands on this brief.** The audit found no defect in Doctor's scope or framing; it found Spec text that had
drifted from the code (a retired `docsite/` tree, a partial report read from stderr, a published-inputs list copied by
hand) and success clauses that named no test. Two results bear on the brief's terms:

- **"Doctor holds the verdict" means Doctor's own registry.** DOCTOR-CAP-93's promise that every detector resolves to one
  owning station was narrowed by operator ruling to what the code enforces: a Doctor `REGISTRY` entry with no owning
  station is refused when it is built. A `scripts/*_check.py` detector declares a scope, not an owner. The brief's
  framing (Doctor judges another station's artifact and stays advisory) is unchanged.
- **Advisory stays advisory.** The CI-pause and Pages-liveness relays (DOCTOR-CAP-89, DOCTOR-CAP-91) remain WARN-only and outside
  `detectors-ci`. The one new FAIL, `fr-baseline-grown` (Story 50.2), sits inside the existing `fr-without-cap`
  detector, which already reds a PR on a new finding (DOCTOR-CAP-92); it adds no second gate.

**Content changed:** this section, the research file added to `inputs:`, and `updated:`. No scope, criterion or
assumption in the body above changes.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (research -> brief), EGM audit, marshal Story 113.18.*

The station's audit record joins this brief's inputs: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/egm-audit-2026-11-05.md` (marshal Story 113.18, `spec-pyforge-marshal:MARSHL-CAP-302`): 12 high findings, 1 accepted, 9 rejected, 2 deferred; the medium and low findings are not triaged. The product scope does not change.

## Currency reconciliation — 2026-11-12 (cutover readiness, landed)

*Chain-currency cascade (research -> brief), doctor Story 57.3.* 2026-11-12: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/cutover-readiness-audit-2026-11-10.md`
(the read-only audit of doctor's chain at main `82a2b18828`) is newer than this brief, and its findings are now built:
Stories 56.1 to 58.2 are built and reviewed on branch `cutover-readiness-2026-11-10`, and spec-pyforge-doctor:DOCTOR-CAP-94 to
spec-pyforge-doctor:DOCTOR-CAP-100 read shipped. The audit changed what Doctor's sources read and how the Spec says it (the
capability ledger, the writer lock, a source that measured nothing read as `unmeasured`, the public contract, the
package-local half as the rebuild oracle), not this brief's vision, problem, scope or success criteria; Doctor stays
advisory and adds no second PR gate. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-11-26 (the tag rule reaches station source)

*Chain-currency cascade.* 2026-11-26: the station Spec's memlog gained a surface-reconcile entry for Epic 64 / Story 64.1 (the citation detector reads station source; a tag of another spine is written qualified), under the chain standard of `spec-one-chain-per-station` (its capability 9, realized with no text change). No capability, requirement or decision of this station moves. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-12-06 (doctor's detectors read the v7 ticket tree)

*Chain-currency cascade.* 2026-12-06: the operator ruled the shape of the estate's move to BMAD v7 (recorded on
`docs/dreams/pyforge-steward.md`), and the station Dream gained its entry for doctor's part the same day. The move
changes where Doctor reads the other stations' planning artifacts: the v7 ticket tree replaces `tickets.toml`, the sprint
ledger, the initiative ticket and the story spec files. It changes nothing this brief states: Doctor still consolidates the
factory's health signal, judges artifacts it does not own, ranks what it finds and stays advisory, with no second PR
gate. Two upstream tools, a coverage trace and a specification linter, join as advisory sources, which is the brief's
own posture (wrap an instrument that exists; add no engine). The work is planned and held: every Story waits for the
operator's release. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-12-07 (the operator's answers reach doctor's part of the move to BMAD v7)

*Chain-currency cascade.* 2026-12-07: the operator answered what the plan of the estate's move to BMAD v7 had left
open (recorded on `docs/dreams/pyforge-steward.md`), and the station Dream gained its entry for doctor's part the same
day. Three things change in what the plan says of Doctor, and none in what this brief states. The program holds nine
initiatives, not eight: the guild's holds the four governance Specs and has no station, so Doctor reads those Specs
there. Every skill becomes a real folder under `.agents/skills/`, so Doctor's readers of the skill tree move with it.
And the two upstream tools that join as advisory sources, the coverage trace and the specification linter, each start
failing a pull request after the merge, once converted history is rewritten and the source's count is zero. That last
change is the one to square with this brief's posture (advisory, no second PR gate), and it squares: each check
becomes a blocking step of the Detectors workflow, the shape the burn-down audit already has, while `doctor check` and
the fleet report gain neither, Doctor's exit codes do not move, and Doctor's own report stays advisory. The rewrite of
converted history is each station's own work; doctor's share is its own initiative. One defect found on the way is
planned for repair: a question on a Spec's memlog closes only on a decision that names it. The work is planned and
held: every Story waits for the operator's release. **Content changed:** this section and `updated:`.
