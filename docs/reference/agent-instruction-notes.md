---
sources:
  - scripts/bmad_resolve_config.py
  - _bmad-output/PROJECTS.md
  - .agents/skills/conda-forge-expert/tests/meta/test_all_scripts_runnable.py
  - archive/docs/specs
  - docs/reference/library-llms-full.md
  - docs/reference/bmad-v7-agent-card.md
  - docs/reference/bmad-v7-field-guides.md
  - scripts/llms_full_check.py
verified: 2026-12-30
---

# Agent instruction notes

Detail that `AGENTS.md` and `CLAUDE.md` stopped carrying on 2026-09-26 (scribe Story 21.1,
`spec-python-foundry-cutover` fnd:CAP-15): the incident behind a rule, and the reference
material that lived in `CLAUDE.md`. The rules themselves stay in `AGENTS.md`; read this file on
the triggers in `AGENTS.md` § *Read on trigger*. The text below is moved verbatim, headings
demoted one level, with two exceptions, both marked in square brackets where they stand: dated
notes on pointers and commands that no longer resolve, and two citations of one operator's
home-directory auto-memory, which were removed because repo documents never cite a
home-directory file. Where the text says "this file", it means the file it came from, as that
file stood before the move; its pointers into those files may name sections that have since
moved (§ *Moved from CLAUDE.md* opens with the map). Counts, versions and statuses in the moved
text are those of the day it was written, not of today; the 2026-11-17 verification checked that
the paths and pixi tasks the text presents as current still resolve, and left the wording alone.

[2026-12-16, the move to BMAD v7 (scribe Story 44.6): the v6 chain this text describes is retired — the
Spec is now the station's initiative ticket under `_bmad-output/program-pyforge/tickets/`, a Story an entry of its
ticket tree, the status a plan's own `status`. The v7 form of each rule is on `docs/reference/agents-md-on-trigger.md`.
In a section a pointer names, a live pointer names where the move left its target (a skill under `.agents/skills/`, a
capability as `<PREFIX>-CAP-<n>` by `docs/foundry/capability-id-map.yaml`), and a dated paragraph stays as written,
fenced by `governance-currency:ignore-start` and `-end`, with a note below it.]

[2026-12-24, BMAD v7.3.0: a Story's status sits in its plan, or in its result file where it has no plan.]

## Moved from AGENTS.md

### 2026-11-10: the writer lock, the seed and the mode table (operator ruling 1)

Ruling 1 of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the
2026-11-10 entry, accepted in full) says A writes every Dream, Frame, Spec and the capability
ledger until the flip, B reads A at a pinned SHA, the flip moves the writer lock, and the seed is
Dream plus memlog, with a Frame as a pointer and not a seed. The second addendum of the same day
(item 7) adds that the seed includes `archive/**/.memlog.md`, with no backfill, and gives scribe
Story 32.1 per-PR approval to refresh the `bmad:context` block from these rulings. That refresh
(2026-11-11, verified against `72f3e3158f`) replaced these sentences; they read:

<!-- governance-currency:ignore-start (B's paths, quoted as the superseded text) -->
- Orientation: "B (`rxm7706/python-foundry`, private) is the lasting root, its engines rebuilt
  from Frame + Spec; A stays the control plane and the oracle, and the root of record until
  `pyforge.cutover_root` flips to `foundry`; A is never archived."
- Policy, first line: "Write each artifact on the root that owns it (the writer lock):
  foundry-product Dreams, Frames, Spec five-fields and kernel package commits are B's — never
  mint a second one here; A pins B's SHA (B's `docs/foundry/PIN.md`) and invents the factory,
  CFE and recipes until a foundry CFE exists."
- Policy, second line, its last sentence: "The table is B's `docs/foundry/modes.md`." Neither
  file exists on A; the mode table is now `docs/foundry/capability-ledger.yaml`, its rules in
  `spec-foundry-capability-ledger`'s `modes.md`.
<!-- governance-currency:ignore-end -->
- Policy, the foundry-tree line (finding RUL-A-F3, accepted by the operator 2026-11-05 and
  parked on `DW-scribe-egm-2026-11-05-3` until a refresh): "never mint a lasting
  `src/shared/packages/` path." Read literally it forbade every new file in a station package;
  it now names a lasting package (a new package directory).
- Outside the block, § *Dates, tags and versions*: "Do not pad it: 1,926 recipes here build their
  source URL from `{{ version }}` (57 as `/v{{ version }}`), so a `v2026.07.30` tag against a
  `2026.7.30` version resolves to a URL that 404s." The count was stale: on 2026-11-11,
  `git grep -lE 'url:.*\{\{ *version *\}\}|url:.*\$\{\{ *version *\}\}' -- 'recipes/*/meta.yaml'
  'recipes/*/recipe.yaml'` listed 10,521 of the 11,000 tracked recipe files, 609 of them in the
  `/v` form. The rule stays; the count left, since it goes stale with every recipe added.

### Team memory: operator-only asks (the finding behind the bullet)

The bullet stays in `AGENTS.md` § *Team memory*; its evidence clause read:

- **Before a session ends,** anything only the operator can close (a credential-bound proof, a
  purge, a retire, a decision) is written with `scribe capture --type project` and, where a
  station owns it, as a `deferred-work-ledger.md` row — never left in chat or in one agent's
  auto-memory (2026-09-19: six such asks and four older leftovers were found there).

### Pre-PR checklist item 6: the live incident

<!-- governance-currency:ignore-start (a dated incident, kept as written) -->
   - Live incident (PR #1507, 2026-09-19): a steward-owned query module arrived as its own
     Dream + 35-line Spec sketch with `fold-exemption: cross-station-seam`, a Story citing
     `CAP-1..4` nothing defined, no tracked story spec and no station memlog entry; the review
     folded it into `spec-pyforge-steward` CAP-146..149 / Epic 65 and archived the extra Dream.
<!-- governance-currency:ignore-end -->

   [2026-12-16, the move to BMAD v7: steward's Spec is folded into its initiative, and those four capabilities
   read STEWRD-CAP-146 to STEWRD-CAP-149 (`docs/foundry/capability-id-map.yaml`).]

### Pre-PR checklist items 6 and 7: the FR-arrow incident (counted, not traced)

<!-- governance-currency:ignore-start (a dated incident and the v6 harness layers it names, kept as written) -->
   - Live incident (the 2026-09-16/17 one-chain folds, PRs #1389 marshal, #1391 steward, #1410–#1414 doctor, mason, atlas, herald, warden): the PRD
     `FR-n ← CAP-m` arrows were written by counting (`FR-n ← CAP-n` on atlas; one capability per
     feature section on herald, mason and warden; none on steward's FR-1..FR-31 or marshal's
     seed installer) instead of traced from each capability's intent and success. Found by the
     2026-10-25 fleet audit after marshal Story 105.1 (#2314); re-traced by atlas 39.1 (#2316)
     and the five-station PR #2319 (herald 46.1, mason 32.1, warden 19.1, steward 110.1,
     marshal 106.1/106.2, atlas 40.1). The re-audit of 2026-10-26 then found eight requirements
     citing a Spec Constraint or the Charter instead of a capability (allowed by the 2026-10-25
     "cite the constraint" rulings), the folds' own damage to the Spec text the arrows point at
     (167 placeholder titles, cut intent/success bullets), a detector that only checked that a
     number existed, 82 NFR lines citing nothing, and atlas's satellite FR ids colliding with the
     kernel's. Operator ruling 2026-10-26: "yes forbid it" — a requirement cites defined CAPs
     only; a Constraint reaches code through an AD. The rule is `spec-one-chain-per-station`
     CAP-5 as amended, CHAIN-STANDARD § 2, § 6 and § 12; the gate is doctor `fr-without-cap`
     (CAP-92, Story 50.1); the harness layers are `_bmad/custom/bmad-prd.toml`,
     `bmad-spec.toml`, `bmad-architecture.toml` (`persistent_facts`) and the `fr-arrow` review
     lens in `bmad-build.toml`. Item 7's multi-station-PR bullet records the shape #2240 and
     #2319 set: one PR, one story per station on its own chain, every key promoted inside the
     PR, one merge subject.
<!-- governance-currency:ignore-end -->

   [2026-12-17, the move to BMAD v7: the rule reads § 12 of the chain standard, now
   `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`, and a
   capability is `<PREFIX>-CAP-<n>` (`docs/foundry/capability-id-map.yaml`). The three `_bmad/custom/` layers for the
   retired v6 planning skills no longer exist; the `fr-arrow` review lens stays in `_bmad/custom/bmad-build.toml`.]

   [2026-12-23, BMAD v7.3.0: the `fr-arrow` lens is one entry of `workflow.extra_review_lenses` in
   `_bmad/custom/bmad-agent-dev.toml` (steward Story 170.3). The estate carries neither Build skill nor its override
   file (steward Story 170.5).]

### Dream-first workflow item 5: the incident

<!-- governance-currency:ignore-start (a dated incident, kept as written) -->
   the dev/review loop and retro triggers this repo relies on actually fire. Incident:
   `spec-library-catalog-manifest-sync` CAP-1/CAP-2 were hand-implemented straight from the Spec
   with no Story minted in `pyforge-marshal/epics.md` and no ledger entry — caught mid-turn by
   the operator, reconciled after the fact (2026-09-12).
<!-- governance-currency:ignore-end -->

   [2026-12-16, the move to BMAD v7: that Spec is absorbed into marshal's, and its two capabilities read
   MARSHL-CAP-130 and MARSHL-CAP-131; a Story is now an entry of marshal's ticket tree.]

### Dream-driven: where work starts

**Every deliverable starts as a Dream in `docs/dreams/*.md`** — the raw, pre-technical aspiration
(the BMAD mission: *Build More Architect Dreams*). Plain markdown, version-controlled, neutral.
<!-- governance-currency:ignore-start (the v6 planning chain and its skills, quoted as it stood before the move to BMAD v7) -->
From a Dream, **BMAD-method produces the spec**:

- **Always** → **`bmad-spec`** distils the Dream into **the Spec** (five fields + companions)
  — the unit of contract; everything downstream binds to it.
- **Product / platform scope** → the planning chain then **decomposes** that Spec:
  `bmad-product-brief` → `bmad-prd` → `bmad-architecture` → `bmad-create-epics-and-stories`.
  The chain is the Spec's decomposition, **not a substitute for it** (Charter § The Lexicon §2):
  without a Spec there is a plan, but nothing holds the five fields still while the plan moves.

The resulting spec + planning artifacts live in **BMAD's own folder** —
`_bmad-output/projects/<slug>/planning-artifacts/` — not in a hand-maintained specs directory.

> **Legacy — `docs/specs/*.md`.** This was the former hand-authored intake-spec tier. It is
> **kept for existing efforts** (folder retained; files still valid and still carry the `status:`
> frontmatter, the source of truth for its status) but is **superseded** — author no new specs
> there. New work is Dream → `bmad-spec` → the BMAD planning folder.
<!-- governance-currency:ignore-end -->

[2026-12-17, the move to BMAD v7: the v6 chain above is retired and its skills are gone. A Dream is carried by the
station's initiative ticket, `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/initiative-pyforge-<station>.md`,
whose requirement lines (`<PREFIX>-CAP-<n>`) are the unit of contract, written through `bmad-agent-po`; the epics and
Stories are entries of the ticket tree beside it, and a station's PRD and architecture sit beside the ticket and
decompose it. The v7 form: `docs/reference/agents-md-on-trigger.md` § *Dream-first workflow*.]

### Claude Design ↔ repo bridge (decks, prototypes)

When the session has the **`claude-design` MCP server** connected (`/design-login` in Claude
Code), visual artifacts round-trip by **tools, not downloads** — never ask the user to manually
export/copy a Design file. Dream: `docs/dreams/pyforge-herald.md` (absorbed `design-code-bridge` 2026-08-08); full procedure:
`docs/how-to/presentation-deck.md` § *The MCP bridge*. In short:

- **Seed:** prove the prototype locally (`extract` + `build`), then `create_project` (bind the
  **Modernist** design system for PyForge persona decks), `finalize_plan`, `create_support_js`,
  `copy_files` a `deck-stage.js`, `write_files` the `.dc.html`.
- **Pull:** `read_file` with `if_none_match` (unchanged → repo already current); decode the
  entity-escaped body; land it in `presentations/<slug>/project/`; re-extract, rebuild,
  `deck-export`, commit.
- **Discipline:** etags on every read/write; only the prototype crosses (never a mirrored app
  tree); `get_claude_design_prompt` before any write; share only `claude.ai/design/...` links.

[the Claude Design bridge and `docs/how-to/presentation-deck.md` § *The MCP bridge* are no longer in the tree as of 2026-11-28: decks are authored in the repository and refreshed with `herald deck sync-all` (`docs/how-to/presentation-deck.md` § *The refresh run*)]

### Library catalog (what's available to import/run)

**`docs/reference/library-llms-full.md`** is the llms-full-style catalog of every library, CLI, and
framework available in this repo's pixi environments — per-library capabilities, version pins,
import-name gotchas, environment membership, and what is deliberately NOT installed. It is
derived from `pixi.toml` (the source of truth; regeneration prompt in its header [the header carries no regeneration prompt as of 2026-11-24: floors re-sync with `python scripts/llms_full_check.py --fix-floors`, the rest is reconciled by hand]). Consult it
before importing a library or proposing a new dependency, and run all work through pixi:
`pixi run -e pyforge-guild …` for planning-chain work (the session default for every harness —
detectors, ledger sync, surface stamps, marshal dispatch/loop, the token-economy kit, and since
2026-09-19 `scribe capture` / `scribe recall` (scribe Story 19.2); ~860 MB), `-e cfe`
only for recipe-factory work [this text said `-e local-recipes` (Mason's environment, 10 GB, includes every Guild task) until 2026-12-03, when steward Epic 159 moved the factory to `cfe`, about 1.9 GB; `local-recipes` runs no task], `-e pyforge-scribe`
only for `scribe graph compile` with the graphify / cocoindex / postgres extras (steward Story 63.1,
STEWRD-CAP-5). Staleness check: `pixi run -e pyforge-guild llms-full-check`
exits non-zero when the catalog drifts from `pixi.toml`.

### How each tool discovers this

See § *How each harness loads this file* above for the per-harness pointer or setting. Agentic
frameworks (BMAD, Agno, CrewAI, LangGraph) start from the Dream in `docs/dreams/`; BMAD's
<!-- governance-currency:ignore-start (a v6 skill named as the text stood before the move to BMAD v7) -->
`bmad-spec` produces the spec the agent then consumes.
<!-- governance-currency:ignore-end -->
[2026-12-17: since the move to BMAD v7 the spec the agent consumes is the station's initiative ticket, written through `bmad-agent-po`.]

### Keeping the BMAD planning docs accurate

The documents in `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/` are kept in sync with the live repo by a
detector + reconciler loop — run `pixi run -e pyforge-guild bmad-drift-check` and follow
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/SYNC-RUNBOOK.md`. (Corrected 2026-09-07 by the CAP-6
`governance-currency` detector on its first real run: this pointed at
<!-- governance-currency:ignore-start (the dissolved path, quoted as the thing that was WRONG) -->
`_bmad-output/projects/local-recipes/`, a project INV-2 dissolved — the placeholder was retired
<!-- governance-currency:ignore-end -->
once its Specs moved to their owning stations, so an agent following this line looked in a
directory that does not exist. CLAUDE.md already named the right path.) The detector also enforces the tier rules
above (e.g. it HARD-fails if a spec is git-tracked under `implementation-artifacts/`).

### 2026-12-16: what the move to BMAD v7 took off the on-trigger page

Scribe Story 44.6 took off `docs/reference/agents-md-on-trigger.md` and its index three pitfalls and two lines of its
§ *Running and verifying* that named only a v6 artifact the move to BMAD v7 retired: the sprint ledger and its sync,
`epics.md`'s `Deps:` lines and Epic headings, and the 6.x installer. Their text, as it stood on 2026-12-16:

<!-- governance-currency:ignore-start (pitfalls and planning lines the move to BMAD v7 made moot, kept as they stood) -->
#### A merged story left at `backlog` respawns

- A merged story left at `backlog` in a ledger respawns on every drain; promote it with `sprint-ledger-sync` before landing.

#### Marshal's `Deps:` parser is station-local

- Marshal's `Deps:` parser is station-local; a cross-project gate is a ledger `blocked` row the operator flips.

#### `bmad-method install --action update -y` is not idempotent

- `bmad-method install --action update -y` is not idempotent here: pass `--directory <repo>` (else a closed stdin exits 0 having written nothing) and `--modules core,bmm,skf` (else the cached custom module skf is deleted); re-apply local skill edits from the cached package diff (failure-modes.md traps 12-16).

[2026-12-24, BMAD v7.3.0: this describes the 6.x installer. The estate no longer runs `bmad-method install` on this tree: `pyforge steward provision --module <row>` lays a row's missing skills, and `pyforge steward upgrade bmad-core --target <ref> --apply` moves BMAD's rows. `install-class-playbook.md` of steward's initiative gives the forms for another project.]

#### Running and verifying: the planning detectors and the ledger write

- Planning edits keep `chain-completeness-check`, `dream-chain-check`, `dreams-hygiene-check`, `deferred-work-check`, `ledger-regression-check` and `story-status-check` green; epic stories and their ledger keys land in the same commit — **and so do epic headings and their `epic-<n>` keys.** Since 2026-09-14 `chain-completeness` INV-B compares `## Epic <n>` headings against `epic-<n>` ledger keys in *both* directions, so a heading with no key, or a key with no heading, is now a FAIL rather than an invisible gap. Two live orphans existed for weeks under the old check (steward Epic 18 was an `###`, marshal Epic 29 had no heading at all).
- Before any ledger write: `sprint-ledger-sync -- --project <station>`, then `story-status-check`; a bare sync repairs feed-behind-twin drift and names each repaired key — use `--allow-regression` only when the twin is genuinely wrong.
<!-- governance-currency:ignore-end -->

In v7 a Story's dependency is its entry's `after` list, a status is its plan's own `status` and marshal marks `done`;
an install or an upgrade of BMAD goes through steward (`pixi run -e pyforge-guild bmad-setup`).

[2026-12-24, BMAD v7.3.0: a Story's status sits in its plan, or in its result file where it has no plan.]

### 2026-12-18: the planning freeze the move's merge ended

Steward Story 165.9 took the planning freeze off `AGENTS.md` § Policy and off the on-trigger page's
§ *Policy detail*: the move to BMAD v7 merges, and the line said the move's merge removes it (operator ruling
2026-12-07 (r)). The detail, as it stood on 2026-12-18:

<!-- governance-currency:ignore-start (the planning freeze the move's merge ended, kept as it stood) -->
- Planning is frozen on `main` from 2026-12-11 until the BMAD v7 move merges from `refs/heads/bmad-v7-execution-2026-12-11`. Frozen: a new Epic or Story, a Spec change or a ledger change for the eight stations, and a change to one of the four governance Specs under `docs/governance/`. Still landing on `main`: code fixes, in ruling (o)'s words "code fixes still land". Their `Surface reconcile` memlog lines land with them: that allowance is not in (o)'s text; it is the session's reading, from the re-review of 2026-12-07 that the entry cited below records. A Story's landing on `main` may move an existing ledger key's status, never into or out of `blocked` (operator ruling (br), 'Allow existing-key moves (Recommended)'). A code fix that adds a file no Spec's surface covers lists it in `scripts/spec_surface_allowlist.txt`, which the freeze does not reach, and the execution branch later moves it onto a Spec's surface (operator ruling (bs), 'Allowlist entry (Recommended)'). Rulings (br) and (bs) are in `docs/dreams/pyforge-steward.md` on the execution branch, the entry "Story 164.8's freeze rules take the operator's answers". A fix may add deferred-work rows, and change an existing row's `status:` and resolution lines when it closes the row: that allowance is the freeze check's design, decided by the session within rulings (o) to (r), and the operator kept it in the `AGENTS.md` line on 2026-12-11 ('Keep clause (Recommended)'). Planning work queues as deferrals and is minted on the branch. Why: the branch lives for the whole program and merges `main` in, and after its store conversion (steward Story 164.3) a Story, ledger edit or memlog line arriving from `main` lands in a moved or archived path and never becomes a ticket (operator ruling (o), `docs/dreams/pyforge-steward.md`, the entry of 2026-12-06). Main learns of the freeze from this line (ruling (r), same entry), which rode the planning change (ruling (t), the entry of 2026-12-07). The branch's procedure and the check that holds the freeze are steward Story 164.8's; the move's merge, Story 165.9, removes the line.
<!-- governance-currency:ignore-end -->

How the freeze was held while the branch was open was a section of the procedure page,
[Build a Story on the BMAD v7 execution branch](../how-to/build-a-story-on-the-bmad-v7-execution-branch.md); that
section and its check left with deferral row DW-steward-165-9 after the move merged (last present at `7816920b2b`), and
the page keeps the rulings. The order around the merge is
[Cut over to BMAD v7, and the way back](../how-to/cut-over-to-bmad-v7.md).

## Moved from CLAUDE.md

Where each former `CLAUDE.md` section went; the full former text follows the table.

| Former section | Now |
|---|---|
| Project Overview | `AGENTS.md` § *local-recipes (PyForge)* |
| Critical Rule — PR CI gates; Reading a detector's result | `AGENTS.md` § *Policy*, § *Running and verifying*, § *Pre-PR Pre-flight Checklist* items 2 and 7 |
| Repo surfaces; Common Commands (incl. Health / status) | this file, same headings; `AGENTS.md` § *Read on trigger* for `detectors` / `fleet-picture` |
| BMAD Method Documentation | this file, same heading |
| Multi-Project Pattern | `AGENTS.md` § *Policy* and § *Dream-first workflow* item 6; config layers in `_bmad-output/PROJECTS.md`; the marker-and-symlink mechanism in this file |
| Spec-driven, framework-neutral layout | `AGENTS.md` § *The tiers* (including the durable story-spec rule) |
| Dream-first | `AGENTS.md` § *Dream-first workflow* |
| Keeping BMAD artifacts in sync (the sync loop) | `AGENTS.md` § *Keeping the BMAD planning docs accurate*; the full procedure in this file |
| Skill Reference | this file, same heading |
| BMAD ↔ conda-forge-expert integration (Rules 1–3) | `AGENTS.md` § *Where things are* (Rules 1–2) and § *Read on trigger* (Rule 3); the full text in this file |
| Project Documentation Reference | `docs/MAP.md`; the legacy spec index, in full, in this file (§ *Intake specs*; `CLAUDE.md` no longer carries a copy, and `AGENTS.md` § *Read on trigger* points here) |
| conda-forge-expert v7.0.0 layout | this file; `AGENTS.md` § *Read on trigger* for the three-place rule |

### SKF skills block (the line only `CLAUDE.md`'s copy carried)

Story 23.1 (2026-09-26) points the SKF export at `AGENTS.md` only and removes the block from
`CLAUDE.md`. The `AGENTS.md` SKF block lists eight station skills after mason Story 19.1
(2026-09-28 operator ruling reversed the interim "no pyforge-mason skill" note; the dated
`A-only` exception for `.claude/skills/pyforge-mason/` lives in `AGENTS.md` § Policy until
cutover). Recipe semantics stay in hand-authored `conda-forge-expert`; `pyforge-mason` documents
grammar and MCP only.

### Project Overview

This repository is an **AI-assisted, semi-autonomous packaging factory** for conda-forge recipes. It mirrors the workflow of `conda-forge/staged-recipes` but is supercharged with a suite of custom tools that enable Claude to handle nearly the entire recipe lifecycle, from generation and security scanning to building, debugging, and maintenance.

This is a multi-skill repo: conda-forge recipe work uses the `conda-forge-expert` skill (loads on-demand), and BMAD-driven planning/dev for sibling projects lives under `_bmad-output/projects/`.

**Critical Rule**: Do not mix `meta.yaml` and `recipe.yaml` formats in the same build run. The tooling will reject mixed-mode runs.

**Critical Rule — PR CI gates (ALWAYS-ON, every PR to `rxm7706/local-recipes`):** follow [`docs/how-to/refresh-the-estate.md`](../how-to/refresh-the-estate.md) for a full pin refresh; the rules below still apply to every PR (do NOT wait for red CI):

<!-- governance-currency:ignore-start (the legacy intake tier, quoted as it stood; emptied 2026-10-10, its files now under archive/docs/specs/) -->
1. **Any change outside `recipes/`** (docs, `.github/`, `docs/specs/`, `src/`, `prototypes/`, `pixi.toml`, dashboards — anything but `recipes/**`) → **add the `maintenance` label**: `gh pr edit <n> --repo rxm7706/local-recipes --add-label maintenance`.
   <!-- governance-currency:ignore-end -->
2. **`pixi.toml` changed** → regenerate + commit `environment.yaml` through `pixi run -e pyforge-steward pyforge steward estate reconcile` (or run the exporter it wraps: `pixi project export conda-environment -e build > environment.yaml`). This sync check is UNGATED — the `maintenance` label does not suppress it. Also fix `main` directly whenever a `pixi.toml` dep change lands there.
3. **`pixi.toml`/`pixi.lock` changed** → also run `pixi run -e pyforge-guild pyforge-station-tests` locally first: that touches every PyForge station's "shared surface" per `.github/workflows/pyforge-station-tests.yml`, so `pyforge-core` + ALL 8 station suites fire together in CI, not just the one you meant to touch. Locally the `pyforge-core` leg runs first and fails fastest; in CI `core-test` is a concurrent peer of the station jobs that fires on any shared-surface OR any single-station change (its sole-ownership meta-tests scan every station's tree). Found live 2026-09-14: a 5-day GitHub Actions billing outage (see `.agents/memory/` project notes) let ~260 PRs merge with this workflow never actually running; the next `pixi.toml` push afterward surfaced 5 days of accumulated doctor/marshal/mason drift all at once, entirely unrelated to that PR's own diff.

4. **Before pushing ANY non-recipe branch → `pixi run -e pyforge-guild pr-preflight`.** One command covering the four lanes that actually red a PR: `detectors-ci`, `test-ci` (the CFE regression suite — this lane owns the spec-surface meta-test), `pyforge-station-tests` (`pyforge-core` + all 8 stations), and `pyforge-station-coverage-gates` (touched-module coverage floors). Added 2026-09-14 after PR #1355 went red on two lanes with **no local equivalent at all**: a stale spec-surface baseline (a scoped `--write-baseline` was taken, then a governed file was edited *again*, silently invalidating it — a stamp is only valid until the next edit of any file in that spec's surface), and a coverage floor that only measures modules a branch *touches*, so `board.py` sat at 70.1% for weeks and surfaced on an unrelated edit. Neither was reachable from `detectors` or `pyforge-station-tests`. Not covered by it: container/guild-container (needs Docker/podman), atlas's Chromium/DuckDB/WASM setup, herald's browser check, and scribe's Postgres (`scribe-pg-up` first).

**2026-10-13 (pre-estate refresh path, historical):** operators regenerated `environment.yaml` with `pixi project export conda-environment -e build > environment.yaml`, ran catalog/station checks by hand, and maintained exclude lists in `pixi.toml` comments. That sequence is retired; use the how-to above.

**Reading a detector's result: never through a pipe** — see `docs/reference/judgement-vocabulary.md` § *Severity and exit codes*. This produced a false green on 2026-09-14 that CI then caught.

Recipe-only PRs (touching only `recipes/**`) need neither.

**Repo surfaces beyond `recipes/`:** the PyForge Guild station code (atlas, doctor, herald, marshal, mason, scribe, steward, warden, plus `pyforge-core` / `pyforge-testing-kit` and the `django-*` UI packages) lives in `src/shared/packages/pyforge-*`, each with its own pixi environment and `pyforge-<station>-test` / `-build` tasks. The Vizro/BSL fleet dashboard is part of pyforge-atlas (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/`); the old GuildHall Pages console is retired and `retired-console-check` fails CI if it is reintroduced.

### Common Commands

[As of 2026-12-03, steward Epic 159 moved the recipe factory from `local-recipes` (10 GB) to `cfe` (about 1.9 GB) and retired the `conda-smithy` environment. The commands below name `cfe`; `local-recipes` runs no task and no longer carries the Guild tasks.]

Everything runs through pixi (`pixi.toml` is the task registry). **Laptop install:** `pixi install -e pyforge-foundry-full` (CUTOVR-CAP-12 SBOM — every station plus `build`/`grayskull`; steward Story 63.5 / 67.5). **`pyforge-guild` is the session default env name** for planning-chain work (detectors, ledger sync, surface stamps, `fleet-picture`, marshal dispatch/loop, the token-economy kit — ~860 MB resolve; steward Story 63.1, STEWRD-CAP-5); it is composed into `pyforge-foundry-full`. **`cfe` (about 1.9 GB)** is the recipe-factory environment — install it only for recipe/atlas factory work; it carries no Guild task, so run those with `-e pyforge-guild`. `scribe capture` / `scribe recall` run in `pyforge-guild` too (scribe Story 19.2, 2026-09-19); only `scribe graph compile` with the graphify / cocoindex / postgres extras needs `-e pyforge-scribe`. Full recipe-lifecycle reference: `.agents/skills/conda-forge-expert/quickref/commands-cheatsheet.md`.

**Recipes:**
- Build one recipe natively (recommended default): `pixi run -e cfe recipe-build recipes/<name>` — rattler-build, auto-detects platform, layers conda-forge-pinning so `${{ python_min }}` resolves like upstream CI. Variants: `recipe-build-docker`, `recipe-build-cross`.
- Lint all recipes: `pixi run -e cfe lint` — it runs `pixi exec --spec "$CFE_CONDA_SMITHY_SPEC" conda-smithy recipe-lint --conda-forge`, the pin set once in `pixi.toml` `[feature.cfe-tasks.activation.env]`.
- Generate a recipe: `pixi run -e grayskull pypi <pkg>` (v1 format), or `pixi run -e cfe generate-recipe`; `generate-npm` / `generate-cran` / `generate-cpan` / `generate-luarocks` for other ecosystems.
- Full staged-recipes-style build of changed recipes: `python build-locally.py`.

**Tests:**
- CFE skill suite: `pixi run -e cfe test-skill` — scope with `--unit` / `--integration` / `--meta`, single test via `--keyword <expr>`; network tests are opt-in (`-m network`).
- A PyForge station: `pixi run -e pyforge-<station> pyforge-<station>-test` (e.g. `pixi run -e pyforge-warden pyforge-warden-test`).
- **`pyforge-core` + all 8 PyForge stations** (mirrors `.github/workflows/pyforge-station-tests.yml`'s `core-test` + per-station jobs): `pixi run -e pyforge-guild pyforge-station-tests`. The `pyforge-core` leg runs first (Story 52.2: the sole-ownership meta-tests scan every station's tree, so CI fires it on any station change, not only shared surface). That workflow runs every station together whenever `pixi.toml`/`pixi.lock`/`pyforge-core`/`pyforge-testing-kit` changes ("shared surface") — easy to miss locally since most PRs touch only one station. Run this before pushing any change to those shared files; covers `pyforge-core-test` and each station's own `-test` task only, not atlas's Chromium/DuckDB/WASM setup, herald's browser check, or scribe's Postgres+pgvector service (`scribe-pg-up`).
- Dashboard structural gate: `pixi run -e pyforge-atlas dashboard-dryrun` — builds the Dashboard object offline, but also runs the Playwright e2e/ARIA suite, which launches a real local server (not fully offline despite the gate's name).

**Health / status:**
- All detectors: `pixi run -e pyforge-guild detectors` (CI subset: `detectors-ci`); exit 0 = pass, 1 = findings, 2 = could-not-run (never a false green).
  A single doctor-sourced task — `bmad-drift-check`, `story-status-check`, `spec-surface-check`, `capability-effect-check` and the rest of `python -m pyforge.doctor.sources <name>` — projects through `pyforge.doctor.verdict.exit_code_for`, a **different** exit-code domain than the aggregator above. See `docs/reference/judgement-vocabulary.md` § *Severity and exit codes* for the full domain table and the `2`-inversion trap.
- Fleet progress: `pixi run -e pyforge-guild fleet-picture` — read-only, never gating; paste its stdout verbatim, not reformatted.

### BMAD Method Documentation

The BMAD Method is an AI-driven software development framework used in this project.

- **Local snapshot of the 6.11-era docs**: retired on 2026-12-16 (operator ruling 2026-12-07 (ax), 'Retire both (Recommended)'); what it said that still holds for v7 is in `.claude/docs/bmad-v7-knowledge-base.md` section 15.3, the addendum of 2026-12-16. BMAD-METHOD 6.12.0 (2026-09-03) **discontinued** `llms.txt` / `llms-full.txt`.
- **Live docs**: https://docs.bmad-method.org/ describes BMAD v7, the installed line; the 6.12 docs are on the `V6.12` branch of the upstream repository. The installed skills under `.agents/skills/bmad-*/` are the authoritative behaviour of the installed line.
- **BMAD v7** (installed): `.claude/docs/bmad-v7-knowledge-base.md` is the snapshot of 2026-12-05 with its dated addenda; section 15, the addendum of 2026-12-16, says what is installed, by which route and at which refs; section 16, the addendum of 2026-12-22, points at the harness-neutral card; section 17, the addendum of 2026-12-23, records v7.3.0 and `bmad-agent-dev`.
- **Harness-neutral card**: `docs/reference/bmad-v7-agent-card.md`. Field-guide index: `docs/reference/bmad-v7-field-guides.md`.

Read `docs/reference/bmad-v7-agent-card.md` for how v7 is used; check the installed skill first.

#### Multi-Project Pattern (this repo hosts multiple BMAD projects)

[2026-12-16, the move to BMAD v7: this is the v6 mechanism, kept as it stood. The planning records now sit in one
store, `_bmad-output/program-pyforge/`, one initiative a station and the guild's; `BMAD_ACTIVE_PROJECT=pyforge-<station>`
names the station (`pyforge.core.planning_store.active_station`, marshal Story 139.1); the Tier-3 folder keeps its
path, `_bmad-output/projects/pyforge-<station>/implementation-artifacts/` (operator ruling 2026-12-07 (ae)); and the
switch, its marker and its two planning links are ruled out (operator ruling 2026-12-07 (ao), "Remove it
(Recommended)"). The v7 rule: `docs/reference/agents-md-on-trigger.md` § *Dream-first workflow* item 6.]

This repository uses a single BMAD installation to drive multiple projects. Each project has its own subdirectory under `_bmad-output/projects/<slug>/` containing planning artifacts, implementation artifacts, project context, and project-scoped config overrides. See **`_bmad-output/PROJECTS.md`** for the index and detailed documentation.

**At session start with the user**, ask which project they're working on (the v6 text also named a check of the project switch, which is retired) before invoking BMAD skills that write artifacts. Reading another project's artifacts is fine without switching — read directly from the file path.

**Active-project resolution priority** (used by `scripts/bmad_resolve_config.py`, the estate's copy of the 6.x `_bmad/scripts/resolve_config.py` overlay that v7 setup overwrites):
1. `--project <slug>` per-call CLI flag (highest priority).
2. `BMAD_ACTIVE_PROJECT` environment variable.
3. `_bmad/custom/.active-project` marker file (gitignored; the project-switch launcher that wrote it is retired, and the resolver still reads the file if one exists).
4. None — only global config layers resolve; skills fall back to repo-root `_bmad-output/`.

<!-- governance-currency:ignore-start (the v6 project switch, its marker-and-symlink mechanism and its parallel-agents rule, retired by the move to BMAD v7 and kept as they stood) -->
**The marker is only half the switch — two gitignored symlinks are the other half:**

```
_bmad-output/planning-artifacts       -> projects/<slug>/planning-artifacts
_bmad-output/implementation-artifacts -> projects/<slug>/implementation-artifacts
```

`_bmad/bmm/config.yaml` hard-codes `planning_artifacts: "{project-root}/_bmad-output/planning-artifacts"`, and that key does **NOT** compose with a project's `output_folder` override — so **every BMAD skill that writes planning artifacts resolves through these symlinks**, not through the marker. Marker and symlinks must always agree; when they disagree, a write-skill silently targets the *other* project. **Always switch with `scripts/bmad-switch <slug>`** (since 2026-07-14 it re-points the symlinks atomically and writes the marker last, so a failed re-point can't desync); never hand-edit the marker. `scripts/bmad-switch --current` / `--list` warn on a desync — heed it before running any BMAD write-skill. Live near-miss (2026-07-14): the symlinks sat on `pyforge-warden` while the marker said `local-recipes`, so a local-recipes doc re-sync would have overwritten pyforge-warden's PRD/epics/architecture.

**PARALLEL AGENTS: never touch the switch — address projects by physical path (HARD, since 2026-07-25).** The marker *and* the symlinks are **per-working-tree global state**, so `scripts/bmad-switch` is a mutex nobody holds: two concurrent BMAD write-agents will silently re-point each other's target mid-write. When fanning out more than one agent that writes planning artifacts:

- **Write to `_bmad-output/projects/<slug>/planning-artifacts/…` literally.** Never to `_bmad-output/planning-artifacts/…` (the symlink) and never via a skill that resolves through it without pinning.
- **Do not call `scripts/bmad-switch`** from a parallel agent. If a skill needs the active project, pass **`BMAD_ACTIVE_PROJECT=<slug>` per invocation** — it takes precedence over the marker in `scripts/bmad_resolve_config.py` and mutates nothing shared.
- **Verify placement after writing** (`readlink -f`, or just check the file landed under the intended slug) — the failure is silent, never an error.

Live incident (2026-07-25, the 11-Spec derivation fan-out): five concurrent agents each ran `bmad-switch`; the shared symlink was observed moving `pyforge-doctor → pyforge-marshal → pyforge-mason → deckcraft` mid-run, and one agent's 30-entry memlog landed under **pyforge-marshal's** tree instead of pyforge-doctor's. It was caught by `readlink -f` and recovered intact; the other four agents independently adopted physical paths after noticing the drift. Nothing was lost — but only because the agents checked.
<!-- governance-currency:ignore-end -->

**Six-layer config merge** (highest priority last):

| Layer | Path                                                         | Scope                                |
|-------|--------------------------------------------------------------|--------------------------------------|
| 1     | `_bmad/config.toml`                                          | Installer team (regenerated)         |
| 2     | `_bmad/config.user.toml`                                     | Installer user (regenerated)         |
| 3     | `_bmad/custom/config.toml`                                   | Global custom team, all projects     |
| 4     | `_bmad/custom/config.user.toml`                              | Global custom user, all projects     |
| 5     | `_bmad-output/projects/<slug>/.bmad-config.toml`             | Project team, active project only    |
| 6     | `_bmad-output/projects/<slug>/.bmad-config.user.toml`        | Project user, active project only    |

Layers 5 and 6 only load when an active project resolves. To set the active project for one call, pass `--project <slug>` or set `BMAD_ACTIVE_PROJECT=pyforge-<station>`; the switch and its `--list` are retired (operator ruling 2026-12-07 (ao)).

**Adding a new project:** see `_bmad-output/PROJECTS.md` § "Adding a new project."

#### Spec-driven, framework-neutral layout (the tiers)

This repo is spec-driven and tool-agnostic — **everything starts with a Dream; BMAD turns it into the spec; the spec drives the build** — the agent/framework is interchangeable. **`AGENTS.md`** (repo root) is the cross-tool entry point (thin per-tool pointers: `CLAUDE.md`, `.cursor/rules/specs.mdc`, `GEMINI.md`, `.github/copilot-instructions.md`). Tiers, never crossed:

<!-- governance-currency:ignore-start (the v6 tier table, quoted as it stood before the move to BMAD v7; its v7 form is in the note below the story-spec paragraph) -->
| Tier | Location | Purpose | Git |
|---|---|---|---|
| **0 — Dream** | `docs/dreams/*.md` | The raw human aspiration / starting point (BMAD — *Build More Architect Dreams*); Herald renders it into a deck, and BMAD turns it into the spec | tracked, permanent |
| **1 — Intake spec (LEGACY)** | `docs/specs/*.md` | Former hand-authored spec tier — kept for existing efforts, **superseded by Tier 2**; author no new files here | tracked, phasing out |
| **2 — Spec & planning (BMAD)** | `_bmad-output/projects/<slug>/planning-artifacts/` | `bmad-spec` output + PRD, architecture/API specs, epics+stories, gate reports — produced from the Dream. **The active spec lives here.** | tracked, permanent |
| **3 — Execution output** | `_bmad-output/projects/<slug>/implementation-artifacts/` | story files, sprint YAMLs, test outputs, retros, derived per-effort specs | **gitignored / local-only** |
<!-- governance-currency:ignore-end -->

<!-- governance-currency:ignore-start (the legacy intake tier, quoted as it stood; emptied 2026-10-10, its files now under archive/docs/specs/) -->
Rules: the **active spec is a BMAD artifact in Tier 2** (produced from a Tier-0 Dream) — don't hand-author new specs in the legacy `docs/specs/`, and never drop one into a Tier-3 output dir; `implementation-artifacts/` is gitignored, so **nothing there may be git-tracked** (HARD `tracked-impl-artifact` finding).
<!-- governance-currency:ignore-end -->

<!-- governance-currency:ignore-start (the v6 story-spec convention and its recovery incident, kept as written) -->
**Story specs are durable (tracked), NOT Tier-3 (convention since 2026-07-25).** Per-story intent-contract specs are load-bearing in a spec-driven build — the spec *is* the contract — so they must survive worktree teardown and live in every clone. bmad-loop drafts a story spec into the run's gitignored `implementation-artifacts/` (runtime scratch); **after the story merges, promote that spec into the tracked `planning-artifacts/specs/` subdir and commit it** (the source of record). Since the one-chain standard the tracked spec is minted with the Story (`CHAIN-STANDARD.md` § 3 step 5), so a run's draft is promoted only if no tracked spec exists. Motivating incident: pyforge-warden lost 13 of 31 story specs entirely (all of Epics 3 & 4) plus 8 husks to Tier-3 worktree teardown before this convention existed — **fully recovered 2026-07-25 to 31/31 real originals.** Recovery-source hierarchy (highest fidelity first): (1) **Claude Code session transcripts** `~/.claude/projects/**/*.jsonl` — the `Write`/`Edit` tool-calls that created each spec survive there, so originals (often incl. the dev/review triage log) come back verbatim (recovered warden's last 13 this way); (2) surviving bmad-loop **run-worktree snapshots**; (3) **`epics.md` regeneration** (Intent + ACs only — the contract, not the narrative). pyforge-atlas is the cautionary counter-case: its dev-session transcripts are NOT in the local store, so only 2 of 32 originals survived (30 are epics.md contract-specs). See each project's `planning-artifacts/specs/README.md`. This supersedes the "derived per-effort specs → Tier-3" row above for **story** specs.
<!-- governance-currency:ignore-end -->

[2026-12-17, the move to BMAD v7: Tier 2 is `_bmad-output/program-pyforge/` (one initiative a station, and the guild's),
holding each initiative's ticket (the Spec) with its memlog, the ticket tree of epics and Stories, and the PRD,
architecture and gate reports. A Story's spec is its plan, `story-<slug>-plan.md` beside its epic's `tickets.toml`,
tracked from the moment it is written; a harness run's Tier-3 draft is scratch. Tier 3 keeps its path,
`_bmad-output/projects/pyforge-<station>/implementation-artifacts/`. The v7 form: `docs/reference/agents-md-on-trigger.md`
§ *The tiers*.]

[2026-12-29, SCRIBE-CAP-51: name `story-<slug>-plan.md` and `story-<slug>-result.md` beside each other when you point builders at Story files — a Story's status and build record live in one of those files beside its ticket in its epic's `tickets/` folder, as `AGENTS.md` and `docs/reference/agents-md-on-trigger.md` § *The tiers* say.]

<!-- governance-currency:ignore-start (removed/renamed skills named BECAUSE they were removed) -->
**Dream-first (MANDATORY, always-on):** before implementing any non-trivial effort, a **Dream** must exist in `docs/dreams/<slug>.md`, and BMAD must have produced its **spec** from it — run **`bmad-spec`** to produce **the Spec** — the five-field contract, and the artifact everything downstream binds to. For product/platform scope the planning chain (`bmad-prd` / `bmad-architecture` / `bmad-create-epics-and-stories`) then **decomposes** that Spec; it is *not a substitute for it* (Charter § The Lexicon §2 — the Spec is the unit of contract, the chain is its decomposition). Output lands in `_bmad-output/…/planning-artifacts/`. Marshal (`bmad-loop` / `bmad-build-auto` — the 6.11 name for `bmad-dev-auto`; bmad-loop ≥0.9.1 resolves whichever is installed) can do this unattended from a new Dream. **Keep the spec's status current** (`draft → ready → in-progress → shipped`) regardless of who did the work. **Gap-closure and realization work are not exempt (operator ruling 2026-09-12):** when asked to close a realization gap, realize a capability, or fix an effort whose stories already exist, the first artifact is still a **Dream seed** (`status: dreamt`, an owning station, Kinships to every chain it binds — exemplar: `docs/dreams/run-state-one-publisher.md`, minted on the CAP-17 run-state gap), and `bmad-spec` derives the Spec from it before any story is drafted or dispatched. Legacy `docs/specs/*.md` still carry `status:` frontmatter (each file's own `status:` field is its status) during the transition. **Spec → Story before code (found live 2026-09-12, no exemption for a small fix):** a `ready` Spec is a contract, not a work order. Once `bmad-spec` produces it inside a BMAD project, decompose its capabilities into a numbered Story in that project's `epics.md` and reflect it in `sprint-status-ledger.yaml` — via `bmad-sprint-planning` / `bmad-create-epics-and-stories`, or by hand mirroring the project's own established numbering convention when those skills aren't invoked directly — **before** touching any file outside `docs/dreams/` or the Spec folder itself. A mechanically well-understood, single-CAP fix is not an exemption: skipping the Story skips the one place the dev/review loop and retro triggers this repo relies on actually fire. Incident: `spec-library-catalog-manifest-sync` CAP-1/CAP-2 were hand-implemented straight from the Spec with no Story minted in `pyforge-marshal/epics.md` and no ledger entry — caught mid-turn by the operator, reconciled after the fact. Full convention: **`AGENTS.md`** (repo root).
<!-- governance-currency:ignore-end -->

> **Historical (marked 2026-11-01, EGM audit RUL-D3 and RUL-C1).** The paragraph above is kept as it stood. Its Spec ladder (`draft → ready → in-progress → shipped`) and its new standalone Dream seed predate the chain standard: a Spec now moves `draft → ready → shipped`, a station Spec stays `ready`, and a seed is a dated entry on the station Dream. The live rules are `AGENTS.md` § *Dream-first workflow* and `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md` § 4. The exemplar seed the paragraph names has since been archived: `archive/docs/dreams/run-state-one-publisher.md`.

#### Keeping BMAD artifacts in sync with the live repo (always-on)

The documents in `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/` (PRD, architecture set, epics, overview, specs) hard-code volatile facts about the factory (skill version, conda_forge_atlas schema, MCP tool / atlas-phase / pixi-env counts, gotcha range) and drift behind the fast-moving `conda-forge-expert` skill. A **two-layer sync loop** keeps them accurate and able to catch up after *any* out-of-band change (BMAD or not):

- **Detector** (cheap, deterministic): `pixi run -e pyforge-guild bmad-drift-check` (and `bmad-groundtruth` for live facts as JSON). Reports pin drift, count/phase-list staleness, stale rules, archive-hygiene + stray files, coverage completeness (every project file must be classified), and baseline-vs-live surface change. The verdict lives in `pyforge.doctor.sources.factory::gather` (Story 6.9 ported it off the script); `pixi run -e pyforge-guild bmad-drift-check` now runs `python -m pyforge.doctor.sources bmad-drift`, the dispatcher entrypoint. Enforced in the test suite by `.agents/skills/conda-forge-expert/tests/meta/test_bmad_artifacts_in_sync.py` (integrity only).
<!-- governance-currency:ignore-start (removed/renamed skills named BECAUSE they were removed) -->
- **Reconciler** (correctness): the **BMAD skills themselves** — `bmad-correct-course` + `bmad-create-epics-and-stories` the PRD/epics; `bmad-prd` (validate) + `bmad-sprint-planning`'s readiness gate (6.11 absorbed `bmad-check-implementation-readiness`) the gate reports. **6.11 gaps:** `bmad-document-project`'s brownfield re-grounding (living architecture/overview/source-tree/parts docs) has NO direct 6.11 equivalent — `bmad-project-context` only maintains a verified block in `AGENTS.md`; re-ground those docs by hand or with a plain agent until upstream ships the promised "explain this system" capability. `bmad-index-docs` is removed with no replacement — maintain `index.md` by hand. Then re-stamp the baseline: `python scripts/bmad_drift_check.py --write-baseline` (the read-only pixi task can't do this — that mutation-only surface survives directly in the script, run with plain `python`, no pixi task).
<!-- governance-currency:ignore-end -->

**When to run:** after every CFE retro / skill MINOR bump, and whenever the detector reports `surface-changed` (an out-of-band edit to `recipes/`, `.claude/`, or `pixi.toml`). Full procedure + finding→remedy mapping: **`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/SYNC-RUNBOOK.md`**. The verdict is `pyforge.doctor.sources.factory::gather`; `scripts/bmad_drift_check.py` survives as a mutation-only residual (`--fix`, `--write-baseline`, `--json`/`--groundtruth`) invoked with plain `python`, not pixi.

[2026-12-16, the move to BMAD v7: marshal's planning documents are now in its initiative,
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/`; the detector and the runbook above stay marshal's.
2026-12-17: the runbook moved there with them (marshal Story 139.15), and the sync baseline stays in
`_bmad-output/projects/pyforge-marshal/`, beside the Tier-3 folder.]

### Skill Reference

| Skill | Purpose | When to invoke |
|---|---|---|
| `conda-forge-expert` | Full conda-forge recipe lifecycle (generate → validate → build → submit) | Creating/updating recipes, fixing build failures, any conda packaging |
| `mason-package` | Mason's native package craft (`pyforge mason package build` / `ship`, targets, dry-run, TestPyPI gate) | Building or shipping library artifacts via Mason; not recipe semantics |
| `mason-environment` | Mason's native environment craft (`pyforge mason environment lock` / `check`, manifest discovery, `--platform`, engine provenance) | Locking or verifying dependency sets via Mason; not recipe semantics |
| `mason-feedstock-platform-expansion` | Mason campaign: refresh feedstock + widen build matrix in one PR (parameterized spec; CFE guide owns timeless procedure) | Platform expansion on a named feedstock; invoke conda-forge-expert first |
| `mason-feedstock-failure-remediation` | Mason campaign: triage failing feedstock PRs (FLAKE / REAL_FIX / BLOCKED) to merge, push, or defer | Red autotick or maintainer PR remediation; invoke conda-forge-expert first |
<!-- governance-currency:ignore-start (removed/renamed skills named BECAUSE they were removed) -->
| `bmad-agent-dev` | Implement story / feature / fix from a spec. Default front door is `marshal factory dispatch` (one story): journaled, benchmarked, running the substrate/compression layers. `marshal factory loop` (many) is parked (`MRS-LOOP-019`). Invoking `bmad-agent-dev` bare is sanctioned but unmeasured — no journal entry, no per-harness savings rollup. | Direct implementation requests when the story spec exists |
| `bmad-agent-po` / `bmad-agent-pm` / `bmad-agent-architect` | BMAD planning chain on v7.3.0 | Starting a new product or feature in `_bmad-output/program-pyforge/` |
| `bmad-project-context` | Verified agent-instructions block in `AGENTS.md`, or a subtree-scoped "child" `AGENTS.md` (own Children rule, all five conditions: subtree-exclusive, substantial, materially reduces the parent block, loading verified for every harness in use, user-approved — e.g. `src/shared/packages/pyforge-atlas/AGENTS.md`) (6.11 replacement for `bmad-document-project` + `bmad-generate-project-context`; does NOT produce brownfield docs) | "Set up / refresh / audit agent instructions"; record observed agent mistakes |
<!-- governance-currency:ignore-end -->
| `bmad-agent-*` (analyst/architect/dev/pm/ux-designer; tech-writer retired in 6.11) | Persona-led workflows | "Talk to John/Mary/Winston/…" requests |

[A citation of one operator's home-directory auto-memory was removed here on 2026-09-26: repo documents never cite a home-directory file (`AGENTS.md` § *Team memory*).]

### BMAD ↔ conda-forge-expert integration

These three rules govern any BMAD-driven effort that touches conda-forge work in this repo. Rules 1–2 apply to every BMAD skill (`bmad-agent-dev`, persona agents, planning agents, code-review agents — everything); Rule 3 is narrower, applying only to the planning skills that scope conda-forge stories (`bmad-agent-po` and persona planning). All three are **always-on** within their stated scope; no opt-in.

#### Rule 1 — BMAD must invoke `conda-forge-expert` for any conda-forge work

When a BMAD agent's current story, task, or sub-task involves any of:

- creating, editing, validating, optimizing, building, or submitting a conda recipe (`recipe.yaml`, `meta.yaml`, multi-output, patches under `recipes/<name>/patches/`)
- responding to a conda-forge build failure or staged-recipes review comment
- packaging a PyPI / npm / CRAN / CPAN / LuaRocks / GitHub source as a conda artifact
- working with `pin_subpackage`, `compiler()`, `stdlib()`, `noarch: python`, conda-forge selectors, or rattler-build features
- interacting with `pixi run -e cfe …` recipe-build / autotick / submit-pr tasks [`-e local-recipes` until 2026-12-03, steward Epic 159]
- reading or modifying anything under `.agents/skills/conda-forge-expert/`, `.agents/scripts/conda-forge-expert/`, `.claude/data/conda-forge-expert/`

…the agent **must** invoke the `conda-forge-expert` skill (via the `Skill` tool with `skill: conda-forge-expert`) before producing recipe code or running recipe-related tooling. The skill's 9-step autonomous loop, Operating Principles, Critical Constraints, and Build Failure Protocol are authoritative — the BMAD story file does not override them.

If a BMAD story's instructions conflict with `conda-forge-expert`'s guidance (e.g., the story says "loosen this pin to `>=1.0`" but conda-forge-expert's pin-loosening convention applies a different rule), the skill wins and the agent updates the story comment to record the deviation.

#### Rule 2 — Every conda-forge BMAD effort ends with a retro that improves the skill

When a BMAD effort that did conda-forge work reaches its closeout (final story complete; PR merged or final review-comment resolved; or the user marks the effort done), the agent **must** run a retrospective focused on the `conda-forge-expert` skill itself. The retro:

1. Invokes the `bmad-retrospective` skill (or follows its protocol manually if BMAD is not loaded).
2. Reviews session logs, build failures encountered, recipe diffs, and reviewer comments to identify:
   - **Corrections** — guidance in the skill that turned out to be wrong, stale, or misleading.
   - **Refinements** — guidance that worked but was harder to apply than it should have been (missing examples, ambiguous wording, missing edge cases).
   - **Additions** — patterns, constraints, gotchas, or build-failure recipes encountered for the first time during this effort that future efforts should benefit from.
3. Lands the findings as edits to:
   - `.agents/skills/conda-forge-expert/SKILL.md` (Operating Principles, Critical Constraints, Recipe Authoring Gotchas, Build Failure Protocol)
   - `.agents/skills/conda-forge-expert/reference/*.md` (per-topic deep references)
   - `.agents/skills/conda-forge-expert/guides/*.md` (workflow / troubleshooting guides)
   - `.agents/skills/conda-forge-expert/CHANGELOG.md` (a new version entry summarizing the retro's deltas, dated, with a one-line summary per finding)
4. Bumps the skill version per semver (PATCH for fixes/clarifications, MINOR for new gotchas / new sections, MAJOR only if breaking workflow changes).
5. Saves a corresponding auto-memory feedback entry only if the finding crosses skill boundaries (e.g., affects how BMAD interacts with `conda-forge-expert`); skill-internal findings stay in the skill files, not in auto-memory.

The retro is not optional and not deferrable. An effort is not "done" until the retro lands.

If the effort produced no novel findings (rare — almost every effort surfaces at least one refinement), the retro still runs and produces a CHANGELOG entry stating "no skill changes; verified existing guidance held for: <summary of effort>".

#### Rule 3 — Planner constraints for conda-forge stories

These rules reshape **story scope** for `bmad-agent-po` and persona planning whenever the work being scoped is conda-forge recipe work (recovered 2026-09-06 from the retired `pyforge-marshal/project-context.md` rulebook, Story 30.2):

- **`noarch: python` recipes have no per-platform test matrix.** A story that splits test coverage by OS for a noarch package is invalid. Either commit to per-platform builds (drop `noarch:`) or write a single test matrix.
- **The submission-ready gate is non-negotiable.** A story that targets "submit PR" cannot complete until `validate_recipe` + `optimize_recipe` + `scan_for_vulnerabilities` + a green linux-64 build are all green. Plan the four checks as explicit acceptance criteria, not implicit "tests pass."
- **Step 8b is a story boundary.** `prepare_submission_branch` is the natural "done for now" point for a recipe-authoring story; `submit_pr` belongs to a separate, human-authorized "publish recipe" story. Don't bundle them.
- **`python_min` floor moves.** When planning a story that pins a Python floor, reference the **current** `conda-forge-pinning-feedstock` value at implementation time, not a snapshot recorded at planning time.
- **Cross-platform stories require a named build host.** A story authoring a recipe that ships on `win-64` must name the build host (Windows host, Windows VM, or "rely on conda-forge CI") in the acceptance criteria — a Linux host cannot validate win-64 binaries.

### Project Documentation Reference

For extended architectural context, please reference the centralized `docs/` folder (map at **`docs/MAP.md`**):
- **`docs/explanation/mcp-server-architecture.md`** — MCP server integration and PyPI name mapping subsystem.
- **`docs/explanation/enterprise-deployment.md`** — Air-gapped environments and JFrog Artifactory integration.
- **`docs/reference/developer-guide.md`** — Local testing and general recipe development guidelines.
- **`docs/dreams/pyforge-herald.md`** + **`docs/how-to/presentation-deck.md`** § *The MCP bridge* — decks/prototypes round-trip between Claude Design and the repo via the `claude-design` MCP tools (seed → design visually → pull → extract/build/`deck-export`); no manual downloads. Piloted 2026-07-23 (Marshal deck). Same spec, § *Artifact dependency tree & editing surfaces* — **read before editing any deck artifact**: per-deck branch heads (deck prototype / infographic trio head / exec summary / marp exports), what derives from what, and the two propagation paths.
  [the Claude Design bridge and `docs/how-to/presentation-deck.md` § *The MCP bridge* are no longer in the tree as of 2026-11-28: decks are authored in the repository and refreshed with `herald deck sync-all` (`docs/how-to/presentation-deck.md` § *The refresh run*)]
- **`docs/reference/library-llms-full.md`** — LLM/agent-facing catalog of every library and CLI in the pixi environments: capabilities, version pins, import-name gotchas, env membership, and what is deliberately NOT installed. Derived from `pixi.toml` (regeneration prompt in its header [the header carries no regeneration prompt as of 2026-11-24: floors re-sync with `python scripts/llms_full_check.py --fix-floors`, the rest is reconciled by hand]) — consult before importing a library or proposing a new dependency. Drift detector: `pixi run -e pyforge-guild llms-full-check` (exits non-zero when the catalog is stale; reconcile by regenerating).

<!-- governance-currency:ignore-start (the legacy intake tier, quoted as it stood; emptied 2026-10-10, its files now under archive/docs/specs/) -->
#### Intake specs (`docs/specs/` — LEGACY Tier 1, being phased out)

> **Legacy.** `docs/specs/` is the former hand-authored intake-spec tier — **superseded** by the
> Dream → `bmad-spec` → `_bmad-output/…/planning-artifacts/` flow (see § *Spec-driven,
> framework-neutral layout*). These files are **kept for existing efforts**; author no new specs
> here. The index below remains the map of in-flight legacy specs during the transition.
> `shipped`/`superseded` specs sunset to `archive/docs/specs/` by their own frontmatter
> `status:` (Story 23.3); `docs/specs/` itself keeps only `in-progress` specs and the three
> `workflow` stubs (bodies moved to `docs/how-to/`).
<!-- governance-currency:ignore-end -->

One table row per spec; the **spec file itself is the source of truth** (frontmatter contract + its
`## Current State` block where present) — long-form status detail is deliberately not duplicated here.
A spec's live status is its own frontmatter `status:` field. Unless a row says
<!-- governance-currency:ignore-start (removed/renamed skills named BECAUSE they were removed) -->
otherwise, run a spec via `bmad-agent-dev` with the spec path + parameters named in the prompt.
<!-- governance-currency:ignore-end -->

**Active (`in-progress`):**

| Spec | What it is |
|---|---|
| `archive/docs/specs/langflow-conda-forge.md` | langflow-suite — MERGED + graduated to `conda-forge/langflow-feedstock`, now v1.11.4 with 8 outputs (2026-08-20; the 4 `lfx-*` plugins absorbed). The spec file is the historical record of the submission era plus dated addenda; open residue tracked there (`DW-FU-10-4` cp314 onnxruntime gate). python_min 3.11 (G41). |
| `archive/docs/specs/db-gpt-conda-forge.md` | DB-GPT on conda-forge. **TERMINAL — delivered via external PR #33883 (consume-not-submit, G58); do NOT re-run BMAD on it.** Only § Current State + § Readiness are authoritative; the stories are historical. |
| `archive/docs/specs/flyte-conda-forge.md` | Flyte 2 SDK (PyPI `flyte` ≠ v1 `flytekit`) — 6-recipe closure built GREEN locally; submission blocked on the buf.validate namespace collision (G88). python_min 3.11 (G40/G41). |
| `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md` | Two-track bulk refresh of ALL 769 feedstocks rxm7706 can modify (regenerate, v0→v1, platform-expand). Track A (sole, 537): Waves B–F shipped, reopened for Wave H total-coverage (179 remaining). Track B (co, 232): ready; adds co-maintainer etiquette + a no-local-recipe bucket. Delegates per-feedstock work to `feedstock-platform-expansion.md`. |

**Ready (backlog, unimplemented): none.** The three specs formerly here
(`claude-team-memory.md`, `copilot-bridge-vscode-extension.md`,
`bmad-copilot-adapter-upstream.md`) turned out to already be `status: superseded`
in their own frontmatter, dated 2026-07-25 — this index just hadn't caught up
(found 2026-08-15, same pattern as trendshift/warden below). See "Shipped" for
their corrected entries.

**Timeless workflows (`workflow` — parameterized, re-runnable; per-case state appends to their Worked Examples):**

| Spec | What it is |
|---|---|
| `docs/how-to/feedstock-platform-expansion.md` | Dual-goal per-feedstock workflow: refresh `recipes/<feedstock>/` to the latest CFE shape at the latest upstream version AND widen the build matrix (osx-arm64 / linux-aarch64) in the same PR. The procedural core both refresh specs delegate to; deep detail in `.agents/skills/conda-forge-expert/guides/feedstock-platform-expansion.md`. **Body relocated to `docs/how-to/feedstock-platform-expansion.md`** (Story 23.3); invoke `bmad-agent-dev` with that path — this stub carries `status: workflow` for indexing. |
| `docs/how-to/feedstock-failure-remediation.md` | Red feedstock-PR remediation loop: triage FLAKE / REAL_FIX / BLOCKED (G32 signature catalog), execute-locally-first, maintainer-edit push to the bot fork, rerender-after-push. Worked example: the 2026-06-17/18 12-PR batch (G31–G34). **Body relocated to `docs/how-to/feedstock-failure-remediation.md`** (Story 23.3); invoke `bmad-agent-dev` with that path — this stub carries `status: workflow` for indexing. |
| `docs/how-to/presentation-deck.md` | Reusable React+Vite slide-deck workflow: turn a Claude Design 1920×1080 `.dc.html` prototype into a self-contained deck via mechanical slide extraction → a small deck engine (fit-to-viewport, keyboard nav, URL-hash routing, overview grid, presenter view w/ notes+timer), a static offline-safe Vite bundle, and Marp + PPTX exports. Parameterized by topic (non-conda-forge). Worked Example 1 = the 45-slide *Agentic AI across the SDLC* / BMAD deck (`presentations/agentic-sdlc/`, PR #50). **Body relocated to `docs/how-to/presentation-deck.md`** (Story 23.3); invoke `bmad-agent-dev` with that path — this stub carries `status: workflow` for indexing. |

<!-- governance-currency:ignore-start (a historical record, kept as written) -->
**Shipped (historical record — evidence in each spec's `shipped_ref`):**

| Spec | What it is |
|---|---|
| `archive/docs/specs/bmad-loop-adoption.md` | BMAD 6.6.0→6.10.0 upgrade + bmad-loop adoption — SHIPPED, closed out 2026-08-21 (Rule-2 CFE retro = skill v8.83.0). The fleet has since moved on: core 6.11.0 / bmad-loop 0.11.0, and repeatability is now owned by `spec-bmad-method-core-upgrade` (steward Epic 14) + `spec-bmad-method-version-drift` CAP-4 (doctor Epic 14). |
| `archive/docs/specs/cfe-atlas-datapipeline-kedro-migration.md` | conda_forge_atlas orchestrator migrated to a Kedro/Dagster/DuckDB stack — Waves 0 + A–H (22 FRs incl. FR-19 Basilisk / FR-20 release velocity / FR-21 readiness / FR-22 factory layer) executed via bmad-loop under BMAD project `pyforge-atlas`; **PRs #58–#105 MERGED; the original 32 stories all done, epics 0–9 done** — SHIPPED 2026-07-18 (CFE v8.79.0). Impl-artifact truncation incident reconciled 2026-07-23 (`_bmad-output/projects/pyforge-atlas/_root-fallback-fork-2026-07-19/README.md` [that directory is no longer in the tree as of 2026-11-24]); trust only canonical hyphenated files there. **`pyforge-atlas` has since grown well past this original migration** (epics 10–16: dashboard provenance, run-admission hardening, kedro-skills adoption, the real DAG publish, and — absorbing `archive/docs/specs/trendshift-conda-forge.md`, below — the trending-candidates discovery engine); track ongoing atlas work via `pixi run -e pyforge-guild fleet-picture`, not this spec. |
| `archive/docs/specs/trendshift-conda-forge.md` | Two-track upstream-sweep packaging. **Track A superseded 2026-07-25** by the spec's own `superseded_by` pointer to `spec-upstream-discovery` (archived 2026-10-27 to `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-upstream-discovery/`) — Phase T was reframed as Kedro-pipeline work and became atlas Epic 13 (`spec-13-1-trending-ingest` through `spec-13-5-downstream-handoff-to-mason`), **now fully shipped** as part of atlas's own story count. Track B (absorbed `microsoft-conda-forge.md`, the `github.com/microsoft/*` org audit) status not re-verified in this pass — check `archive/docs/specs/trendshift-conda-forge.md` § Track B directly before assuming it's also absorbed. Do not run BMAD against Track A via this file; it's a historical record now. |
| `archive/docs/specs/pyforge-warden.md` | **Warden** — pluggable multi-axis Python dependency compliance gate (hygiene `deptry`, security `osv-scanner`+CISA-KEV+EPSS gates, license + currency, baseline & grandfathering, opt-in fix-PR actuator) over Python/Conda/Pixi manifests. This legacy intake spec's own frontmatter still reads `status: in-progress` (stale — not corrected in this pass, since story specs are the source of truth per this file's own Tier convention) but the work it specced **shipped in full as the `pyforge-warden` BMAD project**: all 6 epics / 31 stories done (verified 2026-08-15, `pixi run -e pyforge-guild fleet-picture` reports it `complete`), including a dedicated fleet-wide code-verification campaign (PRs #145–147, 2026-07-30) re-confirming every tracked deferred-work finding against live code. Do not run BMAD against this legacy file; the BMAD project's own `planning-artifacts/` is authoritative. |
| `archive/docs/specs/lts-registry-gap.md` | `lts-registry-gap` CLI — read-only suggester diffing endoflife.date's product list against `v_actionable_packages` to propose lts-registry.yaml entries (exact/likely tiers; the registry stays hand-curated, git review decides) — SHIPPED 2026-07-06 (CFE v8.74.0). |
| `archive/docs/specs/seed-gap-suggesters.md` | `cwe-seed-gap` + `spdx-schema-gap` + `license-map-gap` — read-only suggesters proposing `cwe_categories_seed.json` / `spdx.schema.json` / in-code `_LICENSE_TO_SPDX` entries (keyword-classified `Other` CWEs; vendored-vs-upstream SPDX diff; unmapped-PyPI-license ranking); the curated maps stay hand-owned, git review decides — SHIPPED 2026-07-06 (CFE v8.75.0 + v8.76.0). |
| `archive/docs/specs/cyclonedx-universe-inventory.md` | CycloneDX inventory of the FULL PyPI + conda-forge universes — SHIPPED 2026-07-06 (Waves A–E + S-retro, CFE v8.73.0): `export-purls`/`mapping-gap` (+v29 view), `universe-sbom` (856,766-component BOM), `inventory-match` (S5a intake incl. pixi.lock; transitive resolver; decision-4 live channeldata; vulns policy gate), `add-handoff`, `library-futures`/`recommend-2027` (2027–2030 tiers, py314 + LTS/endoflife signals). All local live gates PASS — dated Dev Notes in the spec. Do not re-run BMAD on it. |
| `archive/docs/specs/cfe-shipped-releases.md` | Consolidated archive of the 10 shipped intakes (2026-07-02): v7.9.0 pypi-universe-split, v8.0.0 + v8.9.0 CFE bundles, v8.1.0 PyPI intelligence, v8.6.0 AppThreat, v8.14.0 PR-artifact downloader, v8.15.0 Phase P incremental, Phase F Waves 1–3 (v7.6.0→v8.19.0), v8.20.0 Phase K scheduler, + the closed graphifyy osx-arm64 fanout effort. Release notes: skill CHANGELOG. Do not re-run BMAD on any part. |
| `archive/docs/specs/conda-forge-tracker.md` | Sibling repo `~/UserLocal/Projects/Github/rxm7706/conda-forge-tracker/` — markdown-first personal feedstock tracker (13 stories) |
| `archive/docs/specs/claude-team-memory.md` | `.agents/memory/` team-shared memory layer + `team-memory` skill. **Superseded 2026-07-25** by its own frontmatter — folded into the `pyforge-scribe` planning chain (all 10 stories), now the complete BMAD project (9/9 stories). Found still mis-filed as "Ready/unimplemented" 2026-08-15. |
| `archive/docs/specs/copilot-bridge-vscode-extension.md` | Sideload-only VS Code extension wrapping the copilot-api bridge pattern. **Superseded 2026-07-25** by its own frontmatter — stories 13-15 absorbed into `pyforge-marshal` v1; the copilot-api HTTP-bridge premise (stories 1-12) is obsolete now that bmad-loop 0.9.0 ships a sanctioned `copilot` profile + `copilot --acp`. Found still mis-filed as "Ready/unimplemented" 2026-08-15. |
| `archive/docs/specs/bmad-copilot-adapter-upstream.md` | Contribution brief to upstream the `@bmad` Copilot-Chat adapter. **Superseded 2026-07-25** by its own frontmatter — a deferred item, re-owned to Herald for the chat-adapter comms face. Found still mis-filed as "Ready/unimplemented" 2026-08-15. |
<!-- governance-currency:ignore-end -->

[2026-12-16, the move to BMAD v7: the record above keeps its ids and Spec names as written; a capability it cites reads
its prefixed id in `docs/foundry/capability-id-map.yaml` (`spec-bmad-method-version-drift`'s CAP-4 is DOCTOR-CAP-16).]

Skill-internal documentation (loaded on-demand when the skill activates):
- **`.agents/skills/conda-forge-expert/SKILL.md`** — Recipe authoring agent operating principles, 10-step lifecycle loop (step 8b: prepare submission branch on fork, step 9: open PR), build-failure protocol.
- **`.agents/skills/conda-forge-expert/reference/`** — `recipe-yaml-reference.md`, `meta-yaml-reference.md`, `python-min-policy.md`, `mcp-tools.md`, `conda-forge-ecosystem.md`, `pinning-reference.md`, `selectors-reference.md`, `jinja-functions.md`, `atlas-phases-overview.md` (consolidated atlas intelligence reference — Part A: persona-mapped catalog of every actionable signal, shipped + open + gap; Part B: phase-indexed overview of each pipeline stage), `atlas-phase-engineering.md` (engineering patterns for writing or refactoring phases — rate limits, GraphQL batching, atomic writes, enterprise routing; § 13: Phase P cost model + operator playbook), `dependency-input-formats.md` (manifest / lock-file / SBOM / container-input support matrix — the canonical "what does scan_project accept?" reference), `conda-forge-yml-reference.md` (high-signal subset of conda-forge.yml keys — staged-recipes per-recipe override + feedstock-level — covers `azure.store_build_artifacts`, `os_version`, `provider`, `bot.version_updates.exclude`, deprecated keys, and common patterns).
- **`.agents/skills/conda-forge-expert/guides/`** — getting-started, migration, ci-troubleshooting, cross-compilation, feedstock-maintenance, testing-recipes.
- **`.agents/skills/conda-forge-expert/quickref/`** — `commands-cheatsheet.md` (incl. project pixi tasks), `bot-commands.md`.

#### conda-forge-expert v7.0.0 layout (3-tier + MCP layer)
- **`.agents/skills/conda-forge-expert/scripts/`** — canonical implementation (source of truth). Edit code here.
- **`.agents/scripts/conda-forge-expert/`** — public CLI entrypoint layer (~30 thin subprocess wrappers). What `pixi run` calls.
- **`.claude/data/conda-forge-expert/`** — mutable runtime state (conda_forge_atlas.db, vdb/, cve/, mappings, caches). Gitignored.
- **`.agents/mcp/conda_forge_server.py`** — MCP server (the SDK's `MCPServer`; 46 tools on 2026-11-18) exposing tools across recipe-authoring + atlas-intelligence + project-scanning surfaces, with its shell client `mcp_call.py` and the manifest `servers.toml` that every harness's MCP file is rendered from (steward Story 168.1; it was under the retired .claude/tools/ folder, which no tracked file holds now). Started by a harness from its rendered MCP file; tool schemas surface at call time.

**Three-place rule for a new CI script:** (1) canonical implementation at `.agents/skills/conda-forge-expert/scripts/<name>.py`; (2) thin CLI wrapper at `.agents/scripts/conda-forge-expert/<name>.py`; (3) a pixi task (`[feature.cfe-tasks.tasks.<name>]` in `pixi.toml` [`[feature.local-recipes.tasks.<name>]` until 2026-12-03, steward Epic 159]) plus an entry in the `SCRIPTS` list in `.agents/skills/conda-forge-expert/tests/meta/test_all_scripts_runnable.py`. Missing any one breaks that meta-test.

**Atlas intelligence (v7.0+)** — `conda_forge_atlas.db` ships 16 schema versions, 15 pipeline phases (B → N), and 17 CLIs. Daily-use entrypoints: `detail-conda-forge-atlas`, `staleness-report`, `feedstock-health`, `whodepends`, `behind-upstream`, `cve-watcher`, `version-downloads`, `release-cadence`, `find-alternative`, `adoption-stage`, `scan-project`. All read-side CLIs are offline-safe. See `.agents/skills/conda-forge-expert/SKILL.md` § "Atlas Intelligence Layer" for the persona-mapped guide.

Enterprise routing (JFrog Artifactory, internal mirrors) is **runtime-driven** via `_http.py` (truststore + JFrog/GitHub/.netrc auth chain) — environment variables and, since conda-forge-expert v8.105.2, the merged pixi config layers; never committed config. See `.agents/skills/conda-forge-expert/CHANGELOG.md` v6.0.0 / v7.0.0 entries for the full release notes.

Repo-wide pointers:
- **`_bmad-output/PROJECTS.md`** — BMAD multi-project index.
[A citation of one operator's home-directory auto-memory was removed here on 2026-09-26: repo documents never cite a home-directory file (`AGENTS.md` § *Team memory*).]
