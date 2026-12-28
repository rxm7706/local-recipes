---
name: pyforge-doctor
description: >
  Pre-flight and fleet-watch diagnostics via the doctor CLI (check,
  monitor, diagnose, backlog-intake). Use when running pyforge doctor
  grammar, POST /stations/doctor/mcp, or working in
  src/shared/packages/pyforge-doctor/. Findings stay advisory or Warden
  inputs — not a second PR gate. Do not import pyforge.doctor internals.
  Do not use for conda-forge recipe authoring (conda-forge-expert). Do not
  use to author station personas; the persona (bmad-agent-doctor) consults
  this skill.
---

# pyforge-doctor

## Overview

Compiles `src/shared/packages/pyforge-doctor/` (PyPI `pyforge-doctor` 0.1.0) as an
agentskills.io content skill for the **doctor** station. Source: local path
`src/shared/packages/pyforge-doctor` @ commit `066438394d` (`source_ref: local`).
Forge tier: **Forge** (SKF `skf-extract-public-api` over ast-grep 0.45.3; T1).
First compiled from `865b95dc951c` (Story 29.1); recompiled in place at 0.1.0 on
2026-11-12 (steward Story 29.5, with the EGM audit of 2026-11-05's DOC-R-F2 carried)
from the scope widened with `sources/__main__.py` (the sources dispatcher), the
station contract `contract.md` as a doc source, and the real `doctor --help`, the way
Story 29.1 and atlas Stories 33.1 and 33.2 did.
Rebuilt as 0.1.1 on 2026-11-18 with `skf-update-skill` at Forge tier over ast-grep
0.45.3, a full re-extraction at `424ce69fc2` (steward Story 126.5).
Rebuilt as 0.1.2 on 2026-11-25 with `skf-update-skill` at Forge tier over ast-grep
0.45.3, at `21087f55c9` (steward Story 134.3): the kill switch's result line and
its refusals, after doctor Story 62.1.
Updated to 0.1.3 on 2026-11-25 (steward Story 136.10) by `skf-update-skill` at the same
tier, from the source at `5f22584869`: no export and no in-scope file changed; the
requirement id is cited in qualified form.
Updated to 0.1.4 on 2026-11-28 (doctor Story 73.1, EGM sample S59) by `skf-update-skill`
at the same tier, from the source at `c41c199d2b`: 3 exports moved in `__main__.py`,
`sources/__main__.py` and `verdict.py`, none added or removed, and every citation into
those files follows them; each verb that takes `--json` takes `--format json` too.
Updated to 0.1.5 on 2026-11-28 (after doctor Story 74.1) by `skf-update-skill` at the same
tier, from the source at `7f7282a814`: 6 exports moved in `models.py` and
`sources/__main__.py`, none added or removed, and every citation into those files follows
them; the `deck-currency` Source (spec-pyforge-doctor:CAP-101) joins `Source` and the
sources dispatcher.
Updated to 0.1.6 on 2026-11-29 (after doctor Story 75.1, spec-pyforge-doctor:CAP-101 as
amended that day) by `skf-update-skill` at the same tier, from the source at `6591bea0c0`
and the tree as it stands: no export moved, none added or removed; the `deck-currency`
Source raises one WARN per drifted deck, and the citations into `pyproject.toml` follow
its two removed comment lines.
Updated to 0.1.7 on 2026-11-30 (after doctor Stories 77.1 and 77.2, spec-pyforge-doctor:CAP-29
as amended 2026-11-29 and CAP-102) at the same tier, from the source at `0f5b30e041` and the
tree as it stands: 6 exports moved in `models.py` and `sources/__main__.py`, none added or
removed, and every citation into those files follows them (re-anchored line by line against
the moved source, `skf-update-skill`'s moved-export path); the `hunk-survival` Source joins
`Source` and the sources dispatcher, and takes `--base` and `--head`.
Updated to 0.1.8 on 2026-12-02 (after doctor Story 78.2, spec-pyforge-doctor:CAP-102 as
amended 2026-11-30) at the same tier, from the source at `0215d609c7` and the tree as it
stands: 1 export moved in `sources/__main__.py`, none added or removed, and every citation
into that file follows it (re-anchored line by line against the moved source,
`skf-update-skill`'s moved-export path); the sources dispatcher gains `--fail-unevaluable`,
valid only for `hunk-survival`: its cannot-evaluate WARN, and a raised gather's WARN, become
one FAIL `hunk-survival-unevaluable` with `unevaluable: true`; the blocking Detectors step
passes it, the advisory sweep and `hunk-survival-check` never do. `hunk-survival`'s undone
rule now also counts each telling line against the fix commit's own post-image, so a revert
of one site of a repeated line reads as undone; a pure addition also needs its pre-image
back, so a refactor folding two added copies into one helper stands.
Re-anchored in place at 0.1.8 on 2026-12-02 after doctor Story 78.3
(spec-pyforge-doctor:CAP-103), from the source at `b792fb6ebe` and the tree as it stands:
6 exports moved in `models.py` and `sources/__main__.py`, none added or removed, and every
citation into those files follows them (`skf-update-skill`'s moved-export path); the
sources dispatcher gains the `burn-down-audit` Source. A tracked story spec whose
frontmatter `context:` lists `docs/how-to/run-a-deferral-burn-down.md` is a burn-down
story; one that reads `done` without an `## Audit` table holding a complete row is a FAIL
`burn-down-audit`, as is a spec whose frontmatter cannot be read but whose text names the
page; no tracked story spec is one `burn-down-audit-unevaluable` WARN. It is a
`detectors-ci` row, `burn-down-audit-check`, and its own blocking Detectors step re-runs it.
Re-anchored in place at 0.1.8 on 2026-12-06 after doctor Story 21.17
(spec-pyforge-doctor:CAP-69 retired), from the source at `84e6a1d438` and the tree as it stands:
6 exports moved in `models.py` (by 4 lines) and `sources/__main__.py` (by 5), none added or
removed, and every citation into those files follows them; the sources dispatcher loses the
`pixi-currency-ledger` Source, its `pixi-currency-staleness-check` task and its `detectors-ci` row.
Re-anchored in place at 0.1.8 on 2026-12-16 after doctor Story 83.11
(spec-pyforge-doctor DOCTOR-CAP-105 and DOCTOR-CAP-106), from the source at `3a68528aed` and the tree
as it stands: 6 exports moved in `models.py` (by 9 lines) and `sources/__main__.py` (by 7), none added
or removed, and every citation into those files follows them; the sources dispatcher gains the
`ticket-trace` and `spec-lint` Sources, each advisory (a WARN per gap or per initiative, never a FAIL)
and in no `detectors-ci` row or blocking step until Epic 84.
Re-anchored in place at 0.1.8 on 2026-12-19 after doctor Story 86.2
(spec-pyforge-doctor DOCTOR-CAP-111), from the source at `f7add4519f` and the tree as it stands: 6 exports
moved in `models.py` (by 6 lines) and `sources/__main__.py` (by 4), none added or removed, and every
citation into those files follows them; the sources dispatcher gains the `home-path-citations` Source.
A tracked skill, ticket, document or team record that cites a file in a home directory or in an agent's
private memory is a FAIL `home-path-citation`; it is a `detectors-ci` row, `home-path-citations-check`.
Re-anchored in place at 0.1.8 on 2026-12-19 after doctor Story 86.1 (spec-pyforge-doctor DOCTOR-CAP-110),
merged after Story 86.2, from the source at `61de21bf40` and the tree as it stands: 6 exports moved in
`models.py` (by 6 lines) and `sources/__main__.py` (by 22), none added or removed, and every citation into
those files follows them; the sources dispatcher gains the `id-mint-collision` Source (a FAIL when an id this
branch adds is held with other text by another branch; a `detectors-ci` row, `id-mint-collision-check`, and a
blocking Detectors step run with `--fail-unevaluable`) and the `--window-days` flag.
Re-anchored in place at 0.1.8 on 2026-12-19 after doctor Story 86.3 (spec-pyforge-doctor DOCTOR-CAP-112),
from the source at `0644330fe2` and the tree as it stands: 6 exports moved in `models.py` (by 6 lines)
and `sources/__main__.py` (by 4), none added or removed, and every citation into those files follows them; the
sources dispatcher gains the `policy-enforcers` Source. Each bullet of AGENTS.md's Policy section has a row in
`docs/governance/policy-enforcers.toml` naming its hook, detector or test, or saying why none exists; a bullet
with no row, a row whose bullet is gone and an enforcer that does not exist are each a FAIL; it is a
`detectors-ci` row, `policy-enforcers-check`.
Public extract: 10 exports (4 functions, 6 classes). Console script: `doctor = pyforge.doctor.__main__:main`
[SRC:pyproject.toml:L44-L45]. Package `__init__.py` is empty — other components
integrate via the CLI, never by importing internal modules
[SRC:src/pyforge/doctor/__init__.py].

Doctor reports **operability, not policy**. Findings stay **advisory** or
Warden *inputs* — they are **not a second PR gate** and never a competing PR
verdict [SRC:src/pyforge/doctor/verdict.py:L1-L9].
On 2026-12-24 `source_commit` moved to `4947877b81`, the last commit that changed this package's source: this
repository's history was restarted on 2026-12-20, and the commit it named before is not in it. No export and
no citation moved.
On 2026-12-25 it moved to `831d4b80e8`, the commit of a later correction; again no export and no citation moved.
Updated to 0.1.9 on 2026-12-27 by `skf-update-skill` at the same tier, from the source at
`272b6e8a87`: `__main__.py` moved, no export was added, moved or removed, every citation still
lands, and the public contract is cited at its v7 ticket-tree path,
`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`.
Re-anchored in place at 0.1.9 on 2026-12-28 after doctor Story 30.7 (spec-pyforge-doctor DOCTOR-CAP-84),
from the source at `066438394d` and the tree as it stands: `main` moved in `__main__.py` by 5 lines, no
export was added or removed, and every citation into that file follows it; `flags kill-switch` takes
`--json` and `--format`.

## Description

Pre-flight + fleet-watch diagnostics CLI consolidating pyforge-warden +
conda_forge_atlas signals into one schema-validated `DoctorReport`
[SRC:pyproject.toml:L8].

**The public contract** is
`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`
(spec-pyforge-doctor:CAP-97): every verb path and option of `doctor` and of the
sources dispatcher, the MCP tools django-doctor serves, the feature-flag keys (none),
the environment variables, the exit codes and every Source with its check codes. The
MCP tool names and exit codes in this skill are rows of that file; where they differ,
the contract and the code win.

## Quick Start

Run from the repository root via canopy:FR-13 grammar (never a hardcoded absolute
path):

```bash
pixi run -e pyforge-guild doctor --version
pixi run -e pyforge-guild pyforge doctor check
pixi run -e pyforge-guild pyforge doctor monitor --fleet
pixi run -e pyforge-guild pyforge doctor diagnose --target <feedstock>
pixi run -e pyforge-guild pyforge doctor backlog-intake 13.1
pixi run -e pyforge-guild python -m pyforge.doctor.sources chain-completeness
```

**Check** (`doctor check [path]`) [SRC:src/pyforge/doctor/__main__.py:L111-L208]:
pre-flight engines / env hygiene / durability by default; `--bmad-core` and
`--sibling-dreams` are opt-in (a named category flag narrows the run to the named
ones); `--scope repo|runtime|all`, `--list` prints the check catalog and
runs nothing. `--json` emits one schema-valid `DoctorReport`.

**Monitor** (`doctor monitor --fleet`) [SRC:src/pyforge/doctor/__main__.py:L214-L263]:
`--fleet` is required. Default `--watch` axes: `staleness,cve` (also `abandonment`,
`adoption`, `behind-upstream`); `--target MAINTAINER` scopes them; `--surface PATH`
also writes the fleet-health surface file.

**Diagnose** (`doctor diagnose --target … [--prescribe]`)
[SRC:src/pyforge/doctor/__main__.py:L265-L293]: gather one feedstock or maintainer
(an existing directory also gets the engines and env checks); `--prescribe`
partitions, ranks and names a root cause; without it, findings are reported but not
partitioned.

**Backlog intake** (`doctor backlog-intake <identifier> [path]`)
[SRC:src/pyforge/doctor/__main__.py:L295-L313] [SRC:src/pyforge/doctor/__main__.py:L952-L966]:
scans every station's tracked `deferred-work-ledger.md`, fleet wide, for entries
naming one epic (`13`) or story (`13.1` or `13-1`, optionally prefixed `Epic ` or
`Story `); the identifier is validated before any scan, and `path` defaults to `.`.

**Flags kill-switch** (`doctor flags kill-switch --flag KEY --reason TEXT
[--flags-path PATH] [--json]`) [SRC:src/pyforge/doctor/__main__.py:L315-L343]
[SRC:src/pyforge/doctor/__main__.py:L896-L949]: Doctor's one actuator. It edits the
flag tree itself (`flags.json`, resolved through `django_pyforge.flags` unless
`--flags-path` names it), disables one flag and records the kill-switch metric with
the reason. The tree is replaced whole in one step, its own mode kept, never
rewritten in place [SRC:src/pyforge/doctor/actuators/flag_kill_switch.py:L25-L51].
On success it prints one result line that carries the reason, exit 0:
`disabled <flag> in <path> (<previous> -> DISABLED); reason: <reason>` (whitespace
runs in the reason fold to one space, so the result stays one line). Under `--json`
(or `--format json`) it prints one JSON object of that line's data instead, with the keys
`flag`, `path`, `previous`, `new` and `reason`.
The kill-switch refuses by name on stderr at exit 2, the tree untouched, when
`--flags-path` is absent and `django_pyforge` cannot be imported, when the tree
cannot be resolved or is not a file, when the key is not in the tree, and when the
tree's directory cannot take the replacement (or the tree cannot be read):
`doctor flags kill-switch: cannot replace <path>: <error>`. Under `--json` each refusal
is one JSON line on stderr instead, `{"tool": "doctor", "error": "KillSwitchRefused",
"message": <the text line>}`, still at exit 2. It writes: run it only on
the operator's ask. It is never part of `check` or `monitor`.

**Sources dispatcher** (`python -m pyforge.doctor.sources <source> [--json]`)
[SRC:src/pyforge/doctor/sources/__main__.py:L242-L254]: runs one ported Source against
the current working directory (no target argument), the way the `*-check` pixi tasks
and `scripts/detectors.py` run it. The sources are the keys of `DISPATCH`
[SRC:src/pyforge/doctor/sources/__main__.py:L99] — `chain-completeness`,
`dream-chain`, `story-status`, `ledger-regression`, `spec-surface`,
`deferred-work`, `bmad-drift`, `writer-lock`, `deck-currency`, `hunk-survival`, `burn-down-audit`, `id-mint-collision` and the rest; `--help` lists them all.
Mode flags apply to one source each: `--groundtruth` (`bmad-drift`), `--dreams`
(`dream-chain`), `--layers --project SLUG` (`chain-completeness`), `--base`
(`ledger-regression`, `ledger-direction`, `hunk-survival`), `--head` (`ledger-regression`, `hunk-survival`),
`--fail-unevaluable` (`hunk-survival`, `ticket-trace`, `spec-lint`, `id-mint-collision`), `--window-days N` (`id-mint-collision`), `--inv` (`dream-chain`, `chain-completeness`). A source that measured nothing reports WARNs (a gather
failure, which `scripts/detectors.py` reads as `unmeasured`) and exits 0.

**`deck-currency`** (doctor Stories 74.1 and 75.1, spec-pyforge-doctor:CAP-101) judges
herald's outputs: it runs herald's `scripts/deck_currency.py` from Doctor's own checkout
(never the judged tree's copy) with `--json --root <target>` and relays its verdict
[SRC:src/pyforge/doctor/sources/deck_currency.py:L1-L9].

- `current` is one `deck-currency` OK row naming the script and the root.
- `drifted` is one `deck-currency-drift` WARN **per drifted deck**, never one WARN for
  the run: the report's findings grouped by their `deck`, decks in the order the report
  lists them. Each message leads with the deck,
  `<deck>: <n> currency finding(s), first <surface>:<line> (<rule>)`, since
  `fleet-picture` prints only its first 110 characters; each WARN's evidence carries the
  script, the root, the deck, its count and its first 20 findings. A finding with no
  readable `deck` is grouped under `?`
  [SRC:src/pyforge/doctor/sources/deck_currency.py:L11-L18]
  [SRC:src/pyforge/doctor/sources/deck_currency.py:L116-L150].
- Anything else is one `deck-currency-unavailable` WARN marked unevaluable, with no OK
  row: the script missing, a launch failure or timeout, exit 2 or any other non-zero
  exit, a traceback, or an exit 0 whose output is not a report with verdict `current`
  or `drifted` — a `drifted` report whose findings list is empty or holds a non-object
  included [SRC:src/pyforge/doctor/sources/deck_currency.py:L19-L24]
  [SRC:src/pyforge/doctor/sources/deck_currency.py:L207-L210].

It is never a FAIL, its subject station is herald, and it is in neither `doctor check`
nor `detectors-ci` [SRC:src/pyforge/doctor/sources/deck_currency.py:L26-L30]
[SRC:src/pyforge/doctor/models.py:L399]. `fleet-picture`'s ATTENTION band probes it by
name [SRC:src/pyforge/doctor/sources/__main__.py:L128-L131].

<!-- [MANUAL:additional-notes] -->
Findings stay advisory. Do not treat a Doctor exit code as a second PR
verdict. Do not replace conda-forge-expert.
<!-- [/MANUAL:additional-notes] -->

## Station MCP runner

What `POST /stations/doctor/mcp` runs, as the code stands (`contract.md` § *MCP
tools*; django-doctor hosts it, and its runner is doctor's row of django-pyforge's
closed verb table; this package serves no MCP itself):

| Tool | Role |
|---|---|
| `start_scan` | Starts a scan job on the supervisor and returns a handle. |
| `get_scan` | Reads a scan job's state and result. |
| `run_scan` | The runner the supervisor calls; not called directly. |

The runner runs one verb: `doctor diagnose --target <target> --json` in
`pyforge-guild`, where the target is one name, and counts exits 0 and 2 as a result
(a `fail` finding is a result, not a crash). It runs nothing else: no `check`,
`monitor`, `backlog-intake`, no `flags kill-switch` and no sources dispatcher.

## Common Workflows

**Pre-flight:** `pyforge doctor check [path] [--json]` → `main` dispatches
`_run_check` [AST:src/pyforge/doctor/__main__.py:L517] [SRC:src/pyforge/doctor/__main__.py:L715].

**Fleet pulse:** `pyforge doctor monitor --fleet [--watch AXIS[,AXIS…]]`
[SRC:src/pyforge/doctor/__main__.py:L214-L227].

**One target:** `pyforge doctor diagnose --target TARGET [--prescribe]`
[SRC:src/pyforge/doctor/__main__.py:L265-L287].

**Planning detector, one source:** `python -m pyforge.doctor.sources <source> --json`.

**Exit projection:** any `fail` finding → exit `2`; `warn` never changes
the exit code; empty findings → `0` [SRC:src/pyforge/doctor/verdict.py:L4-L10].
That process exit is operability, not a GitHub PR gate.

## Key API Summary

| Function | Purpose | Key params |
|---|---|---|
| `main` | CLI entry (`doctor` console script) [AST:src/pyforge/doctor/__main__.py:L517] | `argv` |
| `exit_code_for` | Project findings to exit `0` or `2` (the domain is `{0, 2, 130}`; `130` is set at the CLI boundary, never here) [AST:src/pyforge/doctor/verdict.py:L51] | `findings` / `DoctorReport` |
| `main` | Sources dispatcher entry (`python -m pyforge.doctor.sources`) [AST:src/pyforge/doctor/sources/__main__.py:L342] | `argv` |
| `is_gather_failure` | True when a finding says its source's own gather did not complete [AST:src/pyforge/doctor/models.py:L502] | `finding` |

## Key Exports

Public SKF extract (Forge, ast-grep), 10 exports:

- `main` [AST:src/pyforge/doctor/__main__.py:L517]
- `main` [AST:src/pyforge/doctor/sources/__main__.py:L342]
- `exit_code_for` [AST:src/pyforge/doctor/verdict.py:L51]
- `is_gather_failure` [AST:src/pyforge/doctor/models.py:L502]
- `DoctorStatus` [AST:src/pyforge/doctor/models.py:L39]
- `Source` [AST:src/pyforge/doctor/models.py:L47]
- `Partition` [AST:src/pyforge/doctor/models.py:L439]
- `Finding` [AST:src/pyforge/doctor/models.py:L464]
- `Prescription` [AST:src/pyforge/doctor/models.py:L533]
- `DoctorReport` [AST:src/pyforge/doctor/models.py:L580]

Console script:
`doctor = pyforge.doctor.__main__:main` [SRC:pyproject.toml:L44-L45].
Unified grammar is `pyforge doctor …` (canopy:FR-13), not a second public
`doctor` binary contract for personas.

## Usage

Always invoke via `pyforge doctor` from repo root. Do not
`from pyforge.doctor import …` in other stations. Personas emit grammar
and `POST /stations/doctor/mcp` only.

Exit codes (`contract.md` § *Exit codes*; `verdict.exit_code_for` is the one
projection, a closed domain `{0, 2, 130}`) [SRC:src/pyforge/doctor/verdict.py:L4-L10]:
`0` no `fail` finding (a `warn` never changes the exit) · `2` at least one `fail`
finding, a usage error or a refused actuator · `130` interrupted. Doctor never exits
`1`: that is warden's policy rung. The aggregate `{0, 1, 2}` of
`scripts/detectors.py` is not Doctor's.

## Key Types

**`Finding`** [AST:src/pyforge/doctor/models.py:L464] — `source`,
`check`, `status`, `message`, `evidence`. Advisory signal, not a PR
verdict.

**`DoctorReport`** [AST:src/pyforge/doctor/models.py:L580] — schema-validated envelope of findings (+ optional
prescriptions).

**`DoctorStatus`** [AST:src/pyforge/doctor/models.py:L39] — `class DoctorStatus(StrEnum)`:
`ok`, `warn`, `fail`; the per-Finding health tri-state.

**`Source`** [AST:src/pyforge/doctor/models.py:L47] — `class Source(StrEnum)`: the closed set
of wrapped instruments, one member per gather filter.

**`Partition`** [AST:src/pyforge/doctor/models.py:L439] — `class Partition(StrEnum)`:
`actionable`, `blocked`, `accepted-risk`; where a `Prescription` lands.

**`Prescription`** [AST:src/pyforge/doctor/models.py:L533] — one ranked remediation for a
`Finding` (`diagnose` only): `finding_ref`, `partition`, `rank`, `rank_factors`,
`action`, `root_cause`, `safe_upgrade_target`, `safe_upgrade_reason`.

## Architecture at a Glance

- **CLI** — sole public contract [SRC:src/pyforge/doctor/__main__.py:L1-L33].
- **Verdict** — sole owner of exit-code projection; operability not policy
  [SRC:src/pyforge/doctor/verdict.py:L1-L16].
- **Sources** — one `gather(target)` per Source; the dispatcher runs one at a time
  [SRC:src/pyforge/doctor/sources/__main__.py:L1-L20].
- **Gather plugins** — `doctor-gather` / `doctor-prescribe` entry points
  [SRC:pyproject.toml:L47-L49].

## CLI

```text
doctor --version
doctor check [path] [--engines [NAME]] [--env [NAME]] [--durability]
             [--bmad-core] [--sibling-dreams] [--scope repo|runtime|all]
             [--list] [--json]
doctor monitor --fleet [--watch AXIS[,AXIS...]] [--target MAINTAINER]
               [--source SOURCE] [--json] [--surface PATH]
doctor diagnose --target TARGET [--prescribe] [--json]
doctor backlog-intake <identifier> [path] [--json]
doctor flags kill-switch --flag KEY --reason TEXT [--flags-path PATH] [--json]
python -m pyforge.doctor.sources <source> [--json] [--groundtruth] [--dreams]
             [--layers --project SLUG] [--base REV] [--head REV] [--fail-unevaluable]
             [--inv [INV ...]]
```

`--version` is top-level only [SRC:src/pyforge/doctor/__main__.py:L209-L212].

Every verb that takes `--json` also takes `--format {text,json}`, and `--format json`
is `--json`: the parser gains the twin spelling once it is built (pyforge-core's
`align_json_options`, Story 144.1) [SRC:src/pyforge/doctor/__main__.py:L345], and the
sources dispatcher's parser does the same (doctor Story 65.1)
[SRC:src/pyforge/doctor/sources/__main__.py:L338].

<!-- [MANUAL:api-notes] -->
Do not implement the Wave B portal pulse in this skill. Do not add
`pyforge.*` under `src/platform/`.
<!-- [/MANUAL:api-notes] -->
