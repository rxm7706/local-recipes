# Dreams — Tier 0

> **Everything starts with a Dream.**

A **Dream** is the raw, unconstrained human aspiration that seeds a deliverable —
the BMAD mission itself: **B**uild **M**ore **A**rchitect **D**reams. It is
**Tier 0** of the framework-neutral layout (see
[`AGENTS.md` → the tiers](https://github.com/rxm7706/local-recipes/tree/main)), upstream of the Spec, the
station's initiative ticket in the planning store, `_bmad-output/program-pyforge/`.

`docs/dreams/` is the home for the **starting point of each deliverable**. A deliverable **begins as a
Dream here** — a vision, unconstrained by syntax or technical debt — and is only then solidified by BMAD:
`bmad-agent-po` writes it on the station's initiative ticket as the "what to build" contract. The Dream
holds the *why*, the Spec holds the *what*.

## How a Dream flows through the crew

```
Dream            Deck        Spec                  build · audit · ship        proclaim
docs/dreams/  →  (visual) →  bmad-agent-po →       Atlas · Warden · Mason  →   (release)
   the vision     Herald      initiative ticket                                Herald
```

- **Herald** reads the Dream and renders the **decks & infographics** — the visual
  alignment assets (`presentations/<slug>/`).
- **Marshal** solidifies the same Dream into the **spec** (the station's initiative ticket under
  `_bmad-output/program-pyforge/`, written through `bmad-agent-po`), then drives the code with the **BMAD Method**:
  one Story at a time through `marshal factory dispatch`, which launches `bmad-agent-dev` in auto mode.
- **Atlas / Warden / Mason** map dependencies, guard the perimeter, and ship.
- **Doctor** runs pre-flight diagnostics before the build and monitors fleet &
  feedstock health after it ships.
- **Live status** — a Story's status is the `status` of its plan, or of its result file, in the station's
  initiative, read with `pixi run -e pyforge-guild fleet-picture`; **GitHub Pages** (`docs-site/`) carries the
  docs shelf and Herald's dossier.

A Dream **motivates** a spec; it never replaces it. The spec remains the build
contract; the Dream is the "why" behind it.

## Convention

- One Dream per station: `docs/dreams/pyforge-<station>.md`, plain markdown, tracked in git, with the
  station's initiative beside it in the planning store
  (`_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`). New work is a dated
  entry on that file, never a new file — see **`fold-exemption:`** below for the exceptions.
- Light frontmatter identifies it:

  ```yaml
  ---
  title: <Dream title>
  type: dream | practice
  owner: herald | marshal | atlas | warden | mason | doctor | scribe | steward | guild
  status: dreamt | pitched | specified | realized | archived
  fold-exemption: different-owner | different-lifecycle | cross-station-seam | governance   # a new standalone (non-station) Dream only
  blocked-on: <gate>          # optional; backlog qualifier only
  ---
  ```

- **`status:`** — each state names the **act that completed**, never the
  artifact that proves it: `dreamt` (a human captured it) → `pitched` (the case
  was made; a deck exists) → `specified` (the contract exists; a Spec exists) →
  `realized` (it runs) → `archived` (it ended). `bmad-drift-check` emits `dream-vocab` on any other value.

  **`specified` requires a Spec at `ready` or beyond, not merely a Spec that
  exists.** Every Dream carries a Spec from birth, so "a Spec exists" cannot by itself
  separate `dreamt` from `specified`. A Spec still at `draft` establishes the
  *chain*, not the *contract*: its open questions are unanswered, so nothing
  downstream can bind to it. `dreamt` therefore means
  "captured, chain started, contract not settled".

  **`extension-point` is a recognised parked-Spec state, and it does NOT satisfy
  `specified`.** A Spec may carry `status: extension-point` to mean "the chain
  exists and the contract is deliberately open — this is a seam a later effort
  extends, not a thing being built". It is the Spec-side sibling of `dreamt`:
  nothing downstream can bind to it either, so a Dream whose only Spec is
  `extension-point` reads `dreamt`, never `specified`.

  **Status is NOT a proxy for work remaining, in either direction — the ticket
  tree is.** A Dream can read `dreamt` while Stories under it are done, and
  `realized` while it still has Stories to build. Neither is wrong under
  the definitions above; both are useless for "what is left". For that, run
  `pixi run -e pyforge-guild fleet-picture`.

  **There is deliberately no `building` state.** Status declares what *exists*;
  `pixi run -e pyforge-guild fleet-picture` *derives* what is happening from each
  station's ticket tree and the runs `marshal status` reports live. Hand-maintained
  activity-tracking rots.

- **`owner:`** names the **station** accountable for carrying the Dream all the
  way to code — the through-line every downstream view of the Dream reads.
  Owning **is** becoming — at the planning tier — but **the planning home is not the
  package name**: a Dream that atlas owns need not ship inside `pyforge-atlas`. `guild` is legal only where no
  Smith *can* be accountable, because the artifact precedes the stations
  ([`pyforge-charter.md`](pyforge-charter.md)) or judges every one of them
  ([`coverage-gate-independence.md`](coverage-gate-independence.md),
  [`one-chain-per-station.md`](one-chain-per-station.md) and
  [`feature-flag-governance.md`](feature-flag-governance.md)); cross-cutting or unowned does not
  qualify (Charter §5). `docs/governance/guild-roster.json` `guild_dreams` is the authority, and
  `bmad-drift-check` emits `dream-unowned` for anything else claiming it.

- **`type: practice`** marks a perpetual concern — tended, never finished. It
  sits **outside** the lifecycle: excluded from Backlog (nobody can close it)
  and from Realized (it is never done).

- **`blocked-on:`** is a **backlog qualifier**, naming the external gate that
  makes an otherwise-available Dream un-pickup-able. It applies only to
  non-realized Dreams.

- **`fold-exemption:`** — one chain per station: a station-owned capability is a dated
  entry on the station Dream, then a `<PREFIX>-CAP-<n>` line on the station's initiative ticket, then a Story —
  never a new Dream (`AGENTS.md` § Pre-PR checklist item 6;
  `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md` § 1).
  A new standalone `docs/dreams/<slug>.md`, with its Spec, needs `fold-exemption:` with one value
  from the **closed** list — `different-owner` · `different-lifecycle` ·
  `cross-station-seam` · `governance` (`docs/governance/guild-roster.json`
  `fold_exemptions` is the authority) — and `chain-sprawl-check` reds an unexempted one.

- Keep it aspirational and readable — a Dream is a narrative, not a task list.
- **`realized` is not exempt from the chain.** A Dream that ships has its Spec and its requirement
  lines, so a change flows idea → spec → BMAD and drift checks can bind
  the code to its contract. The Realization log records the evidence either way.

## Dreams

Every Dream file in this folder has a row below, and a new Dream's row lands with the Dream. The **frontmatter
is the source of truth**; this table is a map, and its Status column repeats each file's `status:`.

`dreams-hygiene-check` walks `docs/dreams/` itself, so a Dream cannot escape the checks by being left out of this
table. Three of its warnings read this page: `dream-readme-missing` (a Dream file with no row), `readme-table-orphan`
(a row whose file is gone) and `specified-spec-not-ready` (the `status:` rule stated above). None of them gates.

**Foundations**

| Dream | Status | What it is |
|---|---|---|
| [`pyforge-charter.md`](pyforge-charter.md) | specified | **The founding Dream** — the PyForge Guild: eight Smiths, one "Dream to Code" pipeline. Master vision deck: `presentations/pyforge-genesis/`. |

**Persona products**

| Dream | Status | What it is |
|---|---|---|
| [`pyforge-atlas.md`](pyforge-atlas.md) | specified | The intelligence layer as Kedro/Dagster/DuckDB dataflow an agent workforce maintains. |
| [`pyforge-warden.md`](pyforge-warden.md) | realized | The compliance gate that never false-greens — six axes of dependency trust. |
| [`pyforge-marshal.md`](pyforge-marshal.md) | specified | Graduated autonomy a human can trust — dispatch, the bmad-loop engine, gates and escalation. |
| [`pyforge-mason.md`](pyforge-mason.md) | specified | **Mason** — the Artisan Builder's station: the `mason` CLI (recipe / package / environment), seam-by-capability over the conda-forge-expert craft. |
| [`pyforge-doctor.md`](pyforge-doctor.md) | realized | One bedside manner over the fleet's vitals — pre-flight diagnostics, continuous monitoring and prescriptions. |
| [`pyforge-herald.md`](pyforge-herald.md) | realized | The outward voice and design surface — decks, telemetry imagery, proclamations. |
| [`pyforge-scribe.md`](pyforge-scribe.md) | specified | The inward voice — team knowledge captured, curated, compiled into the graph, answerable. |
| [`pyforge-steward.md`](pyforge-steward.md) | specified | The estate the factory stands on — provisioning, deployment, credential lifecycle, budgets, incident response. |

**Capabilities**

| Dream | Status | What it is |
|---|---|---|
| [`pyforge-unifying-strategy.md`](pyforge-unifying-strategy.md) | specified | Evergreen Foundry Dream (hub-and-spoke, eight stations). Read **Grounding** and **How to read** first. The living file holds the build-target diagram, and the live build target is § *Cutover to `python-foundry`*, whose capabilities read `CUTOVR-CAP-<n>` on steward's initiative ticket. |

**Applications**

| Dream | Status | What it is |
|---|---|---|
| [`pyforge-pipeline-workbench.md`](pyforge-pipeline-workbench.md) | specified | **Every Kedro run can be watched, repeated and proved, by a person or by an agent.** PyForge Pipeline Workbench, package `pyforge-pipeline-workbench`: an open-source control room for Kedro projects and the first foundry product. Console, isolated run engine, dataset-version ledger (JSONB first), evidence export, agent door, project factory. Steward owns it; its Spec unit `pyforge-pipeline-workbench` sits in steward's initiative. |
| [`pyforge-knowledge-packs.md`](pyforge-knowledge-packs.md) | dreamt | **Any repository gives its agents current knowledge of the tools it uses, from one product it installs.** PyForge Knowledge Packs, package `pyforge-knowledge-packs`: the estate's second product. It makes knowledge packs (one tool's knowledge in the form every harness loads as a skill), checks them against the versions a repository holds and keeps them current. Built in this repository and installed by any other. Its Spec unit `pyforge-knowledge-packs` sits in scribe's initiative. |
| [`foundry-regenerate-not-fold.md`](foundry-regenerate-not-fold.md) | specified | Launch the foundry by regenerating core, steward and marshal from Frames and a thin test oracle, not by folding `src/shared/packages/`. CLI and MCP only; invent in this repository. |
| [`foundry-capability-ledger.md`](foundry-capability-ledger.md) | specified | Strangler routing table: rebuild / retire / dated A-only / B-only, one row per capability in `docs/foundry/capability-ledger.yaml`. |
| [`coverage-gate-independence.md`](coverage-gate-independence.md) | specified | **A check that can red a station's PR must not ship inside that station's package.** The policy that binds all eight stations is the Guild's; the mechanism stories are doctor's. |
| [`one-chain-per-station.md`](one-chain-per-station.md) | specified | **One Dream, one Spec, one PRD, one architecture, one epic chain — per station.** Dream-append-first with a closed `fold-exemption:` list and the `chain-sprawl-check` detector; the PRD derives from the Spec (`FR-n ← <PREFIX>-CAP-m`); one companion page, `CHAIN-STANDARD.md`, holds the hierarchy, the statuses, the id families and the fold checklist. |
| [`feature-flag-governance.md`](feature-flag-governance.md) | specified | **Every capability ships behind a flag, and a gate that no station owns checks that it does.** One OpenFeature FILE tree; the gate counts `feature` stories and exempts fixes; a verb whose flag is off stays listed and refuses; a flag is removed 90 days after it is on everywhere. Doctor owns the mechanism stories. |
