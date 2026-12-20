---
title: "39.2: conda-forge-expert gets its own Spec after the root of record flips"
type: chore
ticket: 2
created: '2026-11-10'
status: blocked
blocking_condition: 'the root of record has not flipped: the operator flips this key after pyforge.cutover_root reads foundry (operator ruling 2026-11-10; minted blocked, never dispatched before)'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - docs/dreams/pyforge-mason.md
  - docs/dreams/pyforge-unifying-strategy.md
  - docs/foundry/capability-ledger.yaml
  - .claude/skills/conda-forge-expert/SKILL.md
surface:
  - _bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-39-2-conda-forge-expert-gets-its-own-spec-after-the-root-of-record-flips.md
deferred: []
---

<intent-contract>

## Intent

**Problem:** Ruling 3 of 2026-11-10 ("Accept all"): conda-forge-expert takes explicit `A-only` ledger rows whose expiry is its own Spec Story, after the flip. That Story has to exist with a stable key before the ledger can name it. This is the placeholder: minted now, `blocked`, not built in this PR. It does not spec CFE.

**Approach:**
- **Mint only.** The mint writes the heading, the Tier-3 feed value `blocked` and this story spec; no agent builds it, and Story 37.4 does not depend on it. Blocked, not backlog: a backlog key would be offered to every drain, and a cross-station gate is a ledger `blocked` row the operator flips.
- **The one anchor** (operator ruling 2026-11-10, "Accept all, run mint"): steward Story 121.6 does not mint a conda-forge-expert placeholder; this Story is the expiry `mason:39.2` (modes.md § Schema v1: the short station key, quoted) of the four `cells:` rows `cell:conda-forge-expert/{skill,scripts,mcp-server,data}` and of `pyforge-mason:MASON-CAP-19`, `MASON-CAP-21` to `MASON-CAP-26` and `MASON-CAP-32` to `MASON-CAP-34`.
- **What it decides when unblocked:** the form of CFE's Spec (CAPs on the station Spec, or a Spec folder with a `fold-exemption`); its surface (76 scripts, 63 wrappers, 46 MCP tools, the test suites); the argv contract Mason's adapters rely on (Story 38.3 holds the static part); the requirements MASON-CAP-19 and MASON-CAP-21..MASON-CAP-26 owe once rebuilt; and the portability of the 44 scripts that name this repository. It closes with a CFE retro.

Ledger key: `39-2-conda-forge-expert-gets-its-own-spec-after-the-root-of-record-flips`.
Ledger status: `blocked` (minted blocked; the operator flips it).
Type / Effort / Deps: chore / S / —.

### Living CAP citations

- **MASON-CAP-19**, **MASON-CAP-21..MASON-CAP-26** and **MASON-CAP-32..MASON-CAP-34**: their routing sentences (Story 37.1) name this Story as the expiry of their A-only mode.
- Operator rulings 2026-11-10: ruling 3 of "Accept all"; "Accept all, run mint" (MASON-CAP-32 A-only on this Story).

## Boundaries & Constraints

**Always:**
- Stay `blocked` until the operator flips the key.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never flip this key out of `blocked`; the operator does.
- Never spec or edit conda-forge-expert in this PR.
- Never hand-edit a `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**AC1 — The ledger key exists and is blocked.**

```bash
grep -n '^  39-2-' _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/sprint-status-ledger.yaml
```

Expect: one line, ending `: blocked`.

**AC2 — The story spec says what it waits for.**

```bash
grep -nE '^(status|blocking_condition):' _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/specs/spec-39-2-*.md
```

Expect: `status: 'blocked'` and a `blocking_condition` that names `pyforge.cutover_root` reading `foundry`.

**AC3 — The heading, the key and the story spec agree.**

```bash
pixi run -e pyforge-guild story-status-check; echo $?; pixi run -e pyforge-guild chain-completeness-check; echo $?
```

Expect: 0 and 0.

**AC4 — The ledger's conda-forge-expert rows name this Story as their expiry (control-plane request).**

```bash
python3 -c "import yaml,sys; d=yaml.safe_load(open('docs/foundry/capability-ledger.yaml',encoding='utf-8')); E='mason:39.2'; cells=[r for r in (d.get('cells') or []) if str(r.get('id','')).startswith('cell:conda-forge-expert/')]; rows={r.get('id'):r for r in d['capabilities'] if isinstance(r,dict)}; caps=[rows.get('pyforge-mason:CAP-%d'%n) or {} for n in (19,21,22,23,24,25,26,32,33,34)]; ok=sorted(r['id'] for r in cells)==['cell:conda-forge-expert/data','cell:conda-forge-expert/mcp-server','cell:conda-forge-expert/scripts','cell:conda-forge-expert/skill'] and all(r.get('mode')=='A-only' and str(r.get('expiry'))==E for r in cells+caps); sys.exit(0 if ok else 1)"
```

Expect: exit 0 after control-plane 121.7 (exit 1 today): the four `cells:` rows cell:conda-forge-expert/{skill,scripts,mcp-server,data} and the ten pyforge-mason rows MASON-CAP-19, MASON-CAP-21..MASON-CAP-26, MASON-CAP-32..MASON-CAP-34 read mode A-only with expiry `mason:39.2` (modes.md § Schema v1).

</intent-contract>

## Binding

- Parent: `spec-pyforge-mason`.
- Requirements: none.
- Dream: `docs/dreams/pyforge-mason.md`, Realization log, *2026-11-10 (the cutover readiness audit)*.
- Epic 39, `### Story 39.2: conda-forge-expert gets its own Spec after the root of record flips` in `planning-artifacts/epics.md`.
- Wave: MINT (cutover readiness plan).
- Findings closed: MUST 1.

## Notes

- Cross-station: control-plane writes the `mason:39.2` expiries in `docs/foundry/capability-ledger.yaml` (steward:S-121.7).

## Criteria from v6 epics.md (Story 39.2)

As the operator who flips `pyforge.cutover_root`,
I want conda-forge-expert's own Spec Story to exist with a stable key before the flip,
So that the ledger's conda-forge-expert rows can name it as their expiry.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-mason MASON-CAP-19, MASON-CAP-21..MASON-CAP-26 and MASON-CAP-32..MASON-CAP-34 (their routing sentences, Story 37.1); operator rulings 2026-11-10 (ruling 3 of "Accept all"; "Accept all, run mint")
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-39-2-conda-forge-expert-gets-its-own-spec-after-the-root-of-record-flips.md`
**Spec:** `planning-artifacts/specs/spec-39-2-conda-forge-expert-gets-its-own-spec-after-the-root-of-record-flips.md`
**Given** conda-forge-expert has no Spec of its own and stays `A-only` until the flip
**When** the operator flips `pyforge.cutover_root` to `foundry` and then flips this story's ledger key
**Then** the story decides the form of CFE's Spec, its surface, the argv contract Mason's adapters rely on, the requirements MASON-CAP-19 and MASON-CAP-21..MASON-CAP-26 owe once rebuilt, and the portability of the scripts that name this repository
**And** it closes with a CFE retro; until then it stays `blocked`, as minted, and no drain offers it
**Status:** blocked

## Covers (v7 ids)

Added 2026-12-18 by mason Story 52.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MASON-CAP-25`. `MASON-CAP-25` is restored from `archive-v6/epics.md` line 4173 (Story 39.2's `FR/AD` line).
