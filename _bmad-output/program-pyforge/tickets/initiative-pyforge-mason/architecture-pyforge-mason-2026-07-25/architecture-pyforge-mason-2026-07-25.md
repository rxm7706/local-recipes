---
name: 'pyforge-mason'
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: 'ports-and-adapters (hexagonal) with a knowledge-free core'
scope: 'The mason CLI: dist pyforge-mason / module pyforge.mason / CLI mason. Governs FR-1 – FR-64, NFR-1 – NFR-16, D-1 – D-13.'
status: final
created: '2026-07-25'
updated: "2026-12-30"   # AMENDED 2026-12-30 (see § Currency reconciliation — 2026-12-30 (parallel-work amendments)). Prior "2026-12-29"   # AMENDED 2026-12-29 (MASON-CAP-39; prd->arch cascade for the PRD's gate-flags section of this date; no AD added, amended or removed). Prior "2026-12-25"   # AMENDED 2026-12-25 (MASON-CAP-38; prd->arch cascade for the PRD's section of this date; no AD added, amended or removed). Prior "2026-12-18"   # RE-STAMPED 2026-12-18 (chain-currency cascade (PRD -> arch) after mason Story 52.1: the PRD's section of that date records the rewrite of the requirement lines as EARS clauses; no AD added, amended or removed in meaning; see § Currency reconciliation — 2026-12-18). Prior "2026-12-17"   # RE-STAMPED 2026-12-17 (the chain-currency sweep on the BMAD v7 tree: prd->arch cascade for the PRD's section of that date; AD-15's rule and one map row restated to the real skill path; no AD added, amended or removed in meaning; see § Currency reconciliation — 2026-12-17). Prior 2026-11-26: RE-STAMPED 2026-11-26 (chain-currency prd->arch after FR-34 was renamed for mason Story 46.1; no AD moves). Prior "2026-11-26"   # RE-STAMPED 2026-11-26 (chain-currency prd->arch after FR-59 was amended for mason Story 45.1; no AD moves). Prior: AMENDED 2026-11-25 (mason Story 42.1, the exit-code contract change; operator ruling 2026-11-25 "Exit 1 on failure"): AD-4 amended by a dated note: a non-zero return code stays data on the typed result and the driving adapter projects it to exit 1; no AD is added, removed or renumbered; a Currency reconciliation section for the spec -> arch edge of spec-pyforge-mason CAP-2 and CAP-5 as amended the same day. Prior "2026-11-11": REVIEWED 2026-11-11 (mason Story 37.2, the cutover readiness review in feed order): prd -> arch edge for the PRD's § Currency reconciliation — 2026-11-11 (Story 37.2); binds: FR-1..FR-64 and D-1..D-13; the stack row reads 3.14 (decision D6); AD-13 notes the two environment-only factory-island variables; AD-16 amended for the package and live-tree halves (relay of spec-pyforge-steward:CAP-175); AD-27 (the factory-island resolution) and AD-28 (the contract companion and its meta-test) added; capability map rows for FR-51..FR-64. See § Currency reconciliation — 2026-11-11 (Story 37.2). Prior "2026-11-05"   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (PRD -> arch); no CAP, FR or AD is minted. Prior "2026-11-01"   # RE-STAMPED 2026-11-01 (EGM fleet audit, marshal Story 113.7): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-01 (CAP-29 and CAP-35 re-derived, FR-51 and FR-57 amended in place; Story 4.5's cli.py flag registration and Story 19.6's skill meta-tests landed); no AD moves. See § Currency reconciliation — 2026-11-01. Prior "2026-10-31"   # RE-STAMPED 2026-10-31: prd->arch cascade for the PRD's § Currency reconciliation — 2026-10-31 (the CFE v8.102.2 retro of the nebari-infrastructure-core recipe refresh; no mason code change); no AD moves. See § Currency reconciliation — 2026-10-31. Prior "2026-10-26"   # RE-STAMPED 2026-10-26 (Story 33.1): prd->arch cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 33.1) (the Spec's capability text restored; no requirement moves); no AD moves. See § Currency reconciliation — 2026-10-26 (Story 33.1). Prior "2026-10-25"   # RE-STAMPED 2026-10-25 (Story 32.1): prd->arch cascade for the PRD's § Currency reconciliation — 2026-10-25 (Story 32.1) (three FR arrows re-pointed at the capabilities that realize them); no AD moves. See § Currency reconciliation — 2026-10-25 (Story 32.1). Prior "2026-10-22"   # RE-STAMPED 2026-10-22: chain-currency cascade (spec -> PRD -> arch) for the spec memlog's 2026-10-13..22 entries (Story 26.2, CFE's tests answer conda-smithy's remote lint reads locally; no AD moves). See § Currency reconciliation — 2026-10-22. Prior "2026-10-12"   # RE-STAMPED 2026-10-12: chain-currency cascade (spec -> PRD -> arch) for the spec memlog's 2026-10-10..12 entries (Story 29.1, a local pwntools mirror with the #2721 backport and the pwndbg python-unicorn fix, under CAP-18 and CAP-23); no AD change. See § Currency reconciliation — 2026-10-12. Prior "2026-10-09"   # RE-STAMPED 2026-10-09: chain-currency cascade (spec -> PRD -> arch) for Story 25.3 (CFE bulk refresh driver and its repair mode, under CAP-35 / FR-57, CAP-20, CAP-23; no new CAP) and Story 25.2's Wave 0; lands on AD-1 and AD-15 as written, no AD amended. See § Currency reconciliation — 2026-10-09 (later). Prior "2026-10-09"   # RE-STAMPED 2026-10-09: chain-currency cascade (spec -> PRD -> arch) for the two Story 22.1 splits and Stories 22.3 and 22.4 (fixes under FR-54 / CAP-32); lands on AD-1 and AD-15 as written, no AD amended. See § Currency reconciliation — 2026-10-09. Prior 2026-10-05   # RE-STAMPED 2026-10-05: chain-currency cascade (spec -> PRD -> arch) for Epic 27 (Story 27.1) and Story 19.1; lands on AD-1, AD-7, AD-8, AD-12 and canopy:AD-17 as written, no AD amended. See § Currency reconciliation — 2026-10-05. Prior 2026-10-02   # RE-STAMPED 2026-10-02: chain-currency cascade (spec -> PRD -> arch) for Story 26.1 (Epic 26), a fix under FR-56 / CAP-34; lands on AD-1 and AD-15 as written, no AD amended. Prior 2026-09-29 (evening)   # RE-STAMPED 2026-09-29 (evening): chain-currency cascade (spec -> PRD -> arch) for FR-57 / CAP-35 (Epic 25); lands on AD-1 and AD-15 as written, no AD amended. Prior 2026-09-29 (later)   # RE-STAMPED 2026-09-29 (later): chain-currency cascade (spec -> PRD -> arch) for FR-56 / CAP-34 (Epic 24); lands on AD-1 and AD-15 as written, no AD amended. Prior 2026-09-29   # RE-STAMPED 2026-09-29: chain-currency cascade (spec -> PRD -> arch) for FR-55 / CAP-33 (Epic 23); lands on AD-1 and AD-15 as written, no AD amended. Prior 2026-09-28 (night, later)   # RE-STAMPED 2026-09-28 (night, later): chain-currency cascade (spec -> PRD -> arch) for FR-54 / CAP-32 (Epic 22); lands on AD-1 and AD-15 as written, no AD amended. Prior 2026-09-28 (night)   # RE-STAMPED 2026-09-28 (night): chain-currency cascade (spec -> PRD -> arch) for FR-53 / CAP-31 (Epic 21); lands on AD-1 and AD-15 as written, no AD amended. Prior 2026-09-28 (later)   # RE-STAMPED 2026-09-28 (later): chain-currency cascade (spec -> PRD -> arch) for FR-52 / CAP-30 (Epic 20); lands on AD-12 as written, no AD amended. Prior 2026-09-28   # RE-STAMPED 2026-09-28: chain-currency cascade (spec -> PRD -> arch) for FR-51 / CAP-29 (Epic 19); lands on AD-1, AD-15 and canopy:AD-17, no AD amended. Prior 2026-09-27   # RE-STAMPED 2026-09-27: chain-currency cascade for CAP-28 (prd -> arch), no AD delta. Prior 2026-09-20   # RE-STAMPED 2026-09-20: fleet consistency pass (story-spec status ↔ ledger, reconstructed run results, epic roll-ups); § Currency reconciliation — 2026-09-20 (fleet consistency pass) appended. Prior 2026-09-20   # chain-currency cascade 2026-09-20 (engine version ranges become floors by operator ruling; pixi.toml run-dependency caps removed; surface reconcile for the pyforge-foundry-full union solve); no requirement/AD/story delta. Prior 2026-09-17   # RE-STAMPED 2026-09-17: chain-currency cascade (spec/PRD -> spine) after the one-chain fold. No AD added, changed or removed; § Currency reconciliation — 2026-09-17 already present.
currency_review: "Reviewed 2026-11-11 — mason Story 37.2, against the PRD as reviewed the same day and spec-pyforge-mason as Story 37.1 re-derived it. Every AD was read against the capabilities and requirements it binds. Four had fallen behind the code: AD-13 named three of six knob variables and not the two factory-island variables; AD-16 said every test runs against a fake CFE root while the suite now runs as a package half and a live_tree half; the stack row said 3.12; and no AD decided the factory-island resolution (steward Story 44.7, 2026-09-13) or the contract companion (Story 38.1). AD-13 and AD-16 are amended with dated notes, and AD-27 and AD-28 record the two decisions, numbered from the next free id. Reconciled in § Currency reconciliation — 2026-11-11 (Story 37.2). Prior review 2026-09-17 — one-chain mason fold cascade (Spec and PRD re-dated 2026-09-17). No AD added, changed or removed. Prior review 2026-09-14 — chain-currency sweep cascade (the PRD re-dated 2026-09-14 after recording FR-14's as-built diff-before-apply divergence and folding the realization-gate closure). Appended § Currency reconciliation — 2026-09-14: AD-1's knowledge-free core and AD-14's credential blindness both re-confirmed against the Story 44.7 foundry-island wiring and PR #1354's AD-14 guard fix; the FR-14 divergence is a VERB-LEVEL default, not a structural one, and no port or adapter boundary moves with it. Prior review 2026-08-26 — as-built truth-up against src/shared/packages/pyforge-mason/ after station completion (fleet ledger 2026-08-21): every AD verified holding in code; OQ-A1/OQ-A3/OQ-A4 stamped resolved in place; engine/stack drift and post-completion scope growth named in § Currency reconciliation. Prior review 2026-08-02 (AD-25/AD-26 added for FR-49/FR-50)."
binds:
  - 'FR-1..FR-64'
  - 'NFR-1..NFR-16'
  - 'D-1..D-13'
sources:
  - '../prd-pyforge-mason-2026-07-25/prd-pyforge-mason-2026-07-25.md'
  - '../brief-pyforge-mason-2026-07-25/brief-pyforge-mason-2026-07-25.md'
  - '../technical-mason-cli-seam-research-2026-07-25/technical-mason-cli-seam-research-2026-07-25.md'
companions:
  - '../../../../../archive/_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-packaging-factory/SPEC.md'
title: "Architecture Spine — pyforge-mason"
---

# Architecture Spine — pyforge-mason

## Design Paradigm

**Ports and adapters (hexagonal), with a knowledge-free core.**

The paradigm is chosen because it names D-1 exactly. Mason's value is orchestration; every piece of
domain knowledge it needs lives *outside* it, behind a port. There are two driven ports —
**CFE** (recipe semantics) and **Engine** (build/upload/solve) — and one driving port, the CLI.
The hexagon holds use-cases and data shapes and **nothing that could be called packaging judgement**.

| Layer | Namespace | Holds |
|---|---|---|
| Driving adapter | `pyforge.mason.cli`, `render` | argparse wiring, output formatting |
| Use-cases (core) | `pyforge.mason.recipe`, `package`, `environment`, `doctor` | orchestration only |
| Shared shapes | `pyforge.mason.models`, `errors`, `exit_codes` | data + taxonomy, no behaviour |
| Driven port — CFE | `pyforge.mason.cfe`, `resolve` | the sole route to conda-forge-expert |
| Driven port — Engines | `pyforge.mason.engines.*` | one adapter per external tool |

The conda-forge-expert skill is a **third-party system Mason does not own**, sitting outside the
hexagon on the same footing as `twine` or `conda-lock`. That framing is the architecture's whole
point: it makes forking recipe knowledge a layering violation rather than a judgement call.

## Invariants & Rules

### AD-1 — Knowledge-free core [ADOPTED: PRD D-1]

- **Binds:** all
- **Prevents:** Mason accumulating a second, drifting copy of recipe knowledge — the failure this
  product exists to avoid (`pyforge-atlas`: ~29,000 LOC rebuilt, the 8,902-LOC original still live).
- **Rule:** No module under `pyforge/mason/` may contain a conda-forge gotcha identifier, policy
  constant, pin table, recipe-format field default, or selector/platform rule. Recipe semantics
  enter Mason only as opaque data returned through the CFE port. Enforced by a meta-test carrying an
  explicit deny-list (FR-42).

### AD-2 — Dependency direction

- **Binds:** all
- **Prevents:** a use-case reaching an external tool directly, or a port importing a use-case —
  either of which would let recipe logic leak inward one helper at a time.
- **Rule:** Dependencies point inward only, per the diagram. `cli` may import anything; use-cases
  may import ports, models, errors; ports may import models and errors; `models`/`errors`/
  `exit_codes` import nothing from Mason. No use-case imports `subprocess`.

```mermaid
graph TD
    CLI[cli / render] --> UC
    UC[recipe · package · environment · doctor] --> CFE[cfe port]
    UC --> ENG[engines.*]
    CFE --> RES[resolve]
    CFE --> M
    ENG --> M
    UC --> M[models · errors · exit_codes]
    CFE -.subprocess.-> EXT1[[conda-forge-expert scripts]]
    ENG -.subprocess.-> EXT2[[build · twine · pixi · conda-lock]]
```

### AD-3 — The CFE port is the sole CFE caller [ADOPTED: PRD FR-1, FR-43]

- **Binds:** FR-1, FR-7..FR-14, FR-23, FR-43
- **Prevents:** N modules each growing their own CFE invocation, each with different parsing,
  timeout, and error behaviour — and the seam becoming unenforceable.
- **Rule:** `pyforge/mason/cfe.py` is the only module that may name a CFE script, hold a CFE path,
  or spawn a CFE process. Every CFE script Mason uses is declared once in a module-level table in
  that file. A use-case calls a named adapter function; it never passes a script name.
- **Carve-out (amended 2026-08-10, correct-course; operator-approved):** AD-5 deliberately homes
  root *resolution* in `resolve.py`, so exactly two non-`cfe.py` references are sanctioned:
  `resolve.py`'s root-marker constant (`_CFE_MARKER`, the `.agents/scripts/conda-forge-expert`
  path used to *recognize* a CFE root) and `errors.py`'s user-guidance echo of that path. Nothing
  else — S-2.2's `test_adapter_sole_caller` enforces precisely this two-entry allowlist, each
  entry carrying a rationale comment. Script names and process-spawning remain `cfe.py`-only with
  no exception.

### AD-4 — Subprocess-only, typed, timed invocation [ADOPTED: PRD D-1, NFR-1]

- **Binds:** FR-4, NFR-1, NFR-16
- **Prevents:** in-process import of CFE — blocked outright for 5 hyphenated modules, and for the
  rest it inherits CFE's `Path(__file__)`-relative data resolution, its 55+ credential env reads,
  and its hang history with no timeout available.
- **Rule:** CFE is invoked as `[interpreter, script, *args]` via subprocess with a mandatory
  timeout. No `import`, no `importlib`, no `exec` of CFE code, ever. Every invocation returns
  `CfeResult`; a non-zero return code is data, not an exception. Timeout expiry raises a distinct
  typed error and leaves no orphaned process.
- **Amended 2026-11-25 (Story 42.1; operator ruling of 2026-11-25, "Exit 1 on failure"):** the rule above decides the
  port and stands: a non-zero return code is data on `CfeResult`, never raised. It does not decide the process exit.
  The driving adapter projects it: `recipe build`, `diagnose`, `optimize`, `scan` and `update`, and `package build`,
  exit `1` when the delegated tool's return code is non-zero, and `recipe submit` exits `1` when its ship state is
  `failed` (AD-9's projection, which `package ship` already had). The result is still rendered under an `ok`
  envelope (AD-8), and `exit_codes.py` stays the one owner with no new code (AD-7). Until this date `cli.py` read
  this AD as meaning a failed wrapped tool never changes Mason's exit, and exited `0` for those verbs; `contract.md`
  § Exit codes said so, and Story 41.1 pinned it with a test the same day.

### AD-5 — Resolution is a pure decision over inputs

- **Binds:** FR-2, FR-3, D-2, D-7
- **Prevents:** discovery logic scattered across commands, and untestable behaviour that requires a
  real CFE installation to exercise.
- **Rule:** `resolve.py` exposes pure functions from `(explicit_arg, environment_mapping,
  start_directory)` to a resolution outcome. They perform filesystem *reads* only — never writes,
  network, or process spawns. Every step is independently testable against a synthetic tree. The
  outcome always records **which step matched**, so `doctor` can report it without re-resolving.

### AD-6 — Capability tiers are structural, not conventional

- **Binds:** FR-5, FR-15..FR-29, FR-44, D-2
- **Prevents:** the CFE dependency creeping into `package`/`environment`, which would make the whole
  product inert without CFE and destroy the only part of Mason that is genuinely standalone.
- **Rule:** Two tiers. **CFE-dependent:** `recipe.py`, and *only* the `conda-forge` ship target
  inside `package.py`. **CFE-independent:** everything else in `package.py`, all of
  `environment.py`, and `doctor.py` — these must import `cfe` lazily or not at all, and must never
  fail because CFE is unresolvable. `package.py` resolves the CFE port **per target**, not per
  command: a `pypi` ship must succeed with the CFE root absent.

### AD-7 — One error taxonomy, one exit-code owner

- **Binds:** FR-32, FR-33, NFR-14
- **Prevents:** commands inventing their own codes and drifting, and the CLI's `SystemExit`
  colliding with a real failure code.
- **Rule:** All anticipated failures are `MasonError` subclasses carrying a stable string
  identifier. `exit_codes.py` is the sole producer of every exit code (`0` ok, `1` failed, `2` usage,
  `3` CFE unavailable, `130` interrupt); no other module computes or hardcodes one. An unanticipated
  exception exits `1` with the traceback on stderr — never the interpreter's default.

### AD-8 — Core returns data; only the driving adapter formats

- **Binds:** FR-31, NFR-3, NFR-4
- **Prevents:** two renderings of the same result drifting, and human text leaking into the JSON
  stream.
- **Rule:** Use-cases return `models` dataclasses. Only `render.py` turns them into text or JSON.
  Under `--format json`, stdout carries exactly one JSON document or nothing; every diagnostic,
  progress line, and log record goes to stderr. No use-case writes to stdout.

### AD-9 — `ShipReceipt` is the single shared shape for all shipping

- **Binds:** FR-16..FR-20, FR-24, D-3
- **Prevents:** the highest-risk divergence in the product — `pypi` and `conda-forge` being built by
  different units with incompatible notions of "done", so a queued pull request reports as success.
- **Rule:** Every ship target produces a `ShipTargetResult` with an explicit
  `state ∈ {not_attempted, failed, pending, terminal}` and a `reference` (URL, PR number, or channel
  path). A `ShipReceipt` is an ordered collection of them plus an aggregate. **`pending` is never
  collapsed into success** in any rendering. The aggregate exit code is failure if any target failed
  to *initiate*, success if every target reached `pending` or `terminal`. Adding a ship target means
  adding a `ShipTarget` adapter that produces this shape — never a new shape.

### AD-10 — Idempotence by target interrogation, not local state

- **Binds:** FR-18, NFR-8
- **Prevents:** two owners of one truth — a local receipt cache that disagrees with the actual state
  of PyPI or an open pull request, producing a skipped upload that never happened.
- **Rule:** Mason persists **no** state directory, no receipt cache, no lock file of its own. "Has
  this already shipped?" is answered by asking the target: `pypi`/`pypi-test` by index query,
  `channel:<name>` by channel query, `conda-forge` by searching the fork for an open pull request on
  the deterministic `add-recipe-<name>` branch CFE's submission flow produces. If a target cannot be
  interrogated, the result is `pending` with the reason, never an assumption.

### AD-11 — One owner per operation; `package` ships conda-forge *through* the recipe port

- **Binds:** FR-13, FR-23, FR-16
- **Prevents:** `mason recipe submit` and `mason package --ship conda-forge` becoming two
  implementations of staged-recipes submission that diverge in flags, dry-run semantics, and receipt
  shape.
- **Rule:** Staged-recipes submission has exactly one implementation, in `recipe.py`, reached via
  the CFE port. `package.py`'s `conda-forge` target **calls it** and wraps its result in a
  `ShipTargetResult`. `mason recipe submit` is the same call rendered directly. Neither may
  reimplement the other.

### AD-12 — Engines are adapters behind one protocol

- **Binds:** FR-15, FR-25..FR-29, FR-40, NFR-7
- **Prevents:** each engine being invoked with bespoke discovery, version handling, and failure
  semantics — and an engine's absence surfacing as a raw `FileNotFoundError`.
- **Rule:** Every external tool is an adapter in `engines/` implementing one protocol: `name`,
  `probe() -> version | None`, and its operation. Engines are discovered on `PATH` and **never
  downloaded at runtime**. Declared version ranges live in the member `pixi.toml` and are mirrored
  by in-code constants kept in sync by a meta-test. A missing engine is a typed error naming the
  engine and how to provision it.

### AD-13 — No configuration file in v1

- **Binds:** FR-35, FR-48, FR-58, NFR-9
- **Prevents:** two configuration systems (flags/env plus a file) with undefined precedence — the
  classic source of "it works on my machine" in CLI tools.
- **Rule:** Configuration is flags and environment variables only. Precedence is always
  flag → environment → default, uniformly, for every setting. Mason reads no `mason.toml`, and reads
  no key from `pyproject.toml` other than the packaging metadata it is asked to build. The v1 knob
  set (FR-48) is closed and fully enumerated: `--cfe-root`/`MASON_CFE_ROOT`,
  `--cfe-python`/`MASON_CFE_PYTHON`, `--cfe-timeout`/`MASON_CFE_TIMEOUT`, `--format`, `--verbose`,
  `--quiet` — each with both a flag and an environment-variable form; a meta-test asserts no code
  path reads a Mason-specific key from a file.
- **Amended 2026-11-11 (Story 37.2):** the three output knobs' variables are `MASON_FORMAT`, `MASON_VERBOSE` and
  `MASON_QUIET`, so the closed set is six flag-and-variable pairs (FR-48 as amended). Two further variables are
  environment-only and are not knobs: `MASON_FOUNDRY_ROOT`, which the factory-island build reads, and
  `MASON_FACTORY_ROOT`, which Mason sets; the resolved values of both go to the CFE build child's environment and
  nowhere else, and the native adapter reads `MASON_FACTORY_ROOT` back from that child environment only to report the
  artifact directory (AD-27, MASON-CAP-36). Neither has a flag form, so the six-knob set stays closed and this rule's precedence
  holds unchanged for every knob. `contract.md` lists every variable Mason reads or sets (AD-28).

### AD-14 — Credential blindness

- **Binds:** FR-6, FR-20, NFR-2, R-8
- **Prevents:** a credential reaching a log, a receipt, or an error message — and Mason inheriting
  CFE's unconditional JFrog header injection into its own HTTP surface.
- **Rule:** Mason never reads a `JFROG_*` variable and never makes an authenticated HTTP request on
  CFE's behalf; credentials reach CFE only through the inherited process environment. Upload
  credentials are read at the point of use, never stored on an object that is rendered or logged. No
  code path logs an environment-variable *value* at any verbosity. Credential presence is validated
  **before** any artifact is built (FR-20).

### AD-15 — The CFE surface is read-only for the wrap effort; the rebuild replaces it slice-by-slice (amended 2026-08-10)

- **Binds:** FR-45, FR-47, NFR-16, CLAUDE.md Rules 1 & 2
- **Prevents:** a Mason story "fixing" CFE — which would break the `spec-packaging-factory`
  CHANGELOG sentinel, bypass the Rule-2 retro that owns that surface, and make Mason a fork by
  increments.
- **Rule:** No **implementation** commit writes to `.agents/skills/conda-forge-expert/**`,
  `.agents/scripts/conda-forge-expert/**`, or `.agents/mcp/conda_forge_server.py`. Behaviour
  needed from CFE that CFE does not have is an **open question routed to a CFE retrospective**,
  never a local patch or a vendored copy. `spec_surface_check` stays green throughout.
- **Amendment (2026-08-10, correct-course; operator directive: "the current conda-forge-expert
  skill is unsustainable — we rebuild and shift to the mason rebuilt version"):** the wrap-phase
  rule above binds **the mason-CLI effort** (Epics 1–5): none of ITS implementation commits write
  the CFE surface, and S-5.2's governance check scopes to commits touching
  `src/shared/packages/pyforge-mason/**` (code paths only — deliberately NOT mason
  planning-artifacts, where the rebuild effort's own slice map and campaign state live per its
  CAP-1), resolving OQ-E5. The **sanctioned writer** of
  the CFE surface is the `spec-conda-forge-expert-rebuild` effort, under its own Spec's gates:
  slices built and validated IN PARALLEL with the live original (operator's cutover-shape
  decision, same date, concern raised and overridden): the live skill stays authoritative at
  every commit; the equivalence harness, the dual-landing rule for Rule-2 knowledge, and a
  detector-enforced END cutover (every caller flips, legacy retires, campaign-terminal) are
  the disciplines that prevent the atlas outcome under parallel-run. Behaviour needed from CFE during the
  wrap effort still routes to a CFE retrospective, never a local patch.
- **Sanctioned exception (exactly one, within the mason-CLI effort):** the closing Rule-2 retrospective edits those files, because
  CLAUDE.md Rule 2 mandates it. It is identified by a `retro:` commit subject plus a CFE
  `CHANGELOG.md` entry in the same commit, and the governance check asserts it is used once. Rule 1
  says Mason may not edit CFE *while implementing*; Rule 2 says Mason must edit CFE *when
  retrospecting*. Both hold.

### AD-16 — Every test runs against a fake CFE root

- **Binds:** NFR-13, FR-44, FR-46, FR-61, FR-62
- **Prevents:** a test suite that only passes inside this repository — which would make Mason's
  own CI dependent on the very co-location D-2 admits is a constraint.
- **Rule:** The test suite ships a fixture CFE root (stub scripts emitting canned stdout). No test
  requires a real CFE installation, network, or `recipes/` directory. The delegation-fidelity test
  (FR-46) is the single exception and is marked `slow`, mirroring `pyforge-warden`'s marker
  convention.
- **Amended 2026-11-11 (Story 37.2; relay of spec-pyforge-steward:STEWRD-CAP-175, steward's ruling D4 of 2026-10-27;
  decision D2 of the cutover readiness plan):** the suite runs as two halves, split by the `live_tree` pytest marker
  with steward's text. The **package half** (`-m "not slow and not live_tree"`) is the rule above: it runs against the
  fixture CFE root, needs no real installation, network or `recipes/` directory, and passes from a copy of the package
  outside any repository. The **live-tree half** (`-m "live_tree and not slow"`) holds every module that reads the
  repository outside `src/shared/packages/pyforge-mason/` (planning artifacts, the real CFE root, `pixi.toml`, the
  workflows, other stations); each such module carries `pytestmark = pytest.mark.live_tree`. The two halves together
  collect what the `not slow` suite collects, and `tests/meta/test_live_tree_split.py` fails on an unmarked module
  that derives the repository root. The live-tree half is where the checks against real files live:
  `tests/meta/test_cfe_adapter_argv_live.py` (FR-62) reads the real CFE scripts' source and runs nothing, and
  `tests/meta/test_public_contract.py` (AD-28) reads the Spec folder. The `slow` exception is unchanged.

### AD-25 — Delegated child output streams or is captured, never both, and never breaks the JSON envelope

*(Numbered 25, continuing the primary spine's own sequence after the satellite's AD-17–AD-24, to
avoid renumbering either.)*

- **Binds:** FR-49
- **Prevents:** a long-running delegated build appearing silently hung with no output, and a
  streamed child writing to stdout mid-operation and breaking AD-8's single-JSON-document
  guarantee under `--format json`.
- **Rule:** Two invocation modes. **STREAM** — operations expected to exceed a few seconds
  (`recipe build`, `package build`) forward child stderr through to the user's stderr as it is
  produced, never buffered to completion. **CAPTURE** — short JSON-returning operations buffer
  stdout for parsing (AD-4's existing `CfeResult` shape). Streamed child output always targets
  stderr, even under `--format json`, so stdout's single-JSON-document guarantee (AD-8) holds
  unbroken during a streaming operation. No log record at any level or mode contains an
  environment-variable value (AD-14).

### AD-26 — A rehearsal target gates the one irreversible publish

- **Binds:** FR-50
- **Prevents:** a first `pypi` upload doubling as an untested production one-way door.
- **Rule:** The `pypi-test` ship target (AD-9's `ShipTarget` enum) runs the identical code path as
  `pypi`, differing only in repository configuration (TestPyPI vs. PyPI) — never a separate
  implementation. The self-hosting/release sequence (FR-24) runs `pypi-test` and requires it to
  reach `terminal` success before `pypi` runs. The dry-run plan (AD-9's rendering, PRD FR-19)
  states explicitly that the `pypi` target is irreversible.

### AD-27 — The factory-island build resolves through a second pure chain, environment-only and native-only

*(Added 2026-11-11, Story 37.2: numbered from the spine's next free id, after AD-25 and AD-26. Records the decision
steward Story 44.7 built on 2026-09-13 as Mason's half of spec-python-foundry-cutover:CUTOVR-CAP-4, which no AD held until
MASON-CAP-36.)*

- **Binds:** FR-58, FR-48 (MASON-CAP-36)
- **Prevents:** a second root-resolution system that widens AD-13's closed knob set with a flag, a recipe path that
  only looks like an island path being built from the wrong root, and Mason's caller seeing an environment the build
  child was given.
- **Rule:** Only `factory/recipes/<r>` and `./factory/recipes/<r>` name a recipe in python-foundry's factory island
  (one leading `./` is stripped, never a run of dots and slashes). Such a path selects a second resolution chain beside
  AD-5's CFE chain, pure in the same sense: a function over (the value `recipe build` read from `MASON_FOUNDRY_ROOT`,
  the environment mapping, the start directory) that only reads the filesystem, trying the variable and then an
  upward walk for a directory holding both `factory/pixi.toml` and `factory/pixi.lock`. It has no flag form, and
  unlike AD-5's chains its outcome does not record which step matched (`mason self-check` does not report it). The CFE
  root resolves first, so an unresolved CFE root is still exit 3; a factory-shaped path whose root, island lock or
  recipe is missing, or whose slug is empty, is `factory:missing-island` (exit 1), and the message names
  `MASON_FOUNDRY_ROOT` and the walk marker, never a flag. The build is the **native** build only: the CFE native
  adapter gets the absolute island recipe path and a copy of the caller's environment carrying `MASON_FOUNDRY_ROOT`
  and `MASON_FACTORY_ROOT` (AD-3's single adapter, AD-14's rule that no value is logged); the caller's mapping is never
  mutated, and the reported artifact directory is `<factory root>/build_artifacts/<config>`, where the native script
  writes. The Docker build is outside this decision: its wrapped script reads neither variable, and the island
  artifact directory Mason reports for it is not where that script writes (a recorded deferral, A-only on
  conda-forge-expert's side). Mason reads no `pyforge.cutover_root`; until steward Story 44.8 moves the ship and submit
  root, a conda-forge ship resolves `<cfe-root>/recipes/<name>` only (D-10).
- **Where it lives:** `resolve.py` (`is_factory_recipe_path`, `resolve_foundry_root`, `resolve_factory_island`),
  `recipe.py` (`build` selects the chain and builds the child environment), `cfe.py` (the native adapter reports the
  artifact directory), `errors.py` (`FactoryIslandMissingError`); held by `tests/unit/test_factory_island.py`.

### AD-28 — The public contract is one Spec companion, held to the code by a meta-test

*(Added 2026-11-11, Story 37.2: numbered after AD-27. Records decision D1 of the cutover readiness plan as Story 38.1
built it.)*

- **Binds:** FR-60, FR-35, FR-48 (CAP-5)
- **Prevents:** a public surface that is known only by reading the code, so that a rebuild on B from the Spec cannot
  tell what it must keep, and a written contract that drifts from the code without a failing test.
- **Rule:** Mason's public contract is one companion of the Spec, `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/contract.md`. As tables it
  lists every parser path with its positionals and options, each global knob's environment variable, every other
  environment variable Mason reads or sets, the exit codes, the error identifiers, the MCP tool and portal-job names,
  and the feature-flag keys Mason reads (none). As prose the test does not judge, it states the JSON envelope's five
  keys and status values, the four ship-target states with `exit 0 does not mean shipped`, the doctor report fields
  and the directory layout Mason assumes at the CFE root and the factory island. `tests/meta/test_public_contract.py`
  extracts the judged families from the code by AST and fails when either side has an item the other lacks. It reads
  the Spec folder, so it carries the `live_tree` marker and runs in the live-tree half (AD-16 as amended). A change to
  the public surface edits `contract.md` in the same change; an error identifier stays API (AD-7). The portal and MCP
  names are `django-mason` code under `spec-pyforge-unifying-strategy`; the contract names them and decides nothing
  about them (D-8 holds for the package).
- **Where it lives:** `planning-artifacts/specs/spec-pyforge-mason/contract.md` and
  `src/shared/packages/pyforge-mason/tests/meta/test_public_contract.py`.

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| Module naming | One module per use-case noun (`recipe`, `package`, `environment`); ports named for what they adapt (`cfe`, `engines/twine`). No `utils`, no `helpers`, no `common`. |
| Command naming | `mason <noun> <verb>`; nouns are singular; verbs are imperative. Nested argparse subparsers, one builder function per noun. |
| Error identifiers | Lowercase, colon-delimited, stable: `cfe:unresolved`, `ship:credential-missing`, `engine:absent`. Identifiers are API — changing one is a MAJOR bump. |
| Data shapes | `@dataclass(frozen=True)` in `models.py` (re-affirmed 2026-08-10 after an operator re-decision: `models.py` is a LEAF the presentation layer imports safely — the dependency-direction guard is the reason. Story 2.1 creates it; the one landed divergence, `DoctorReport` in `doctor.py`, moves in with a `doctor.py` re-export so no import or test churns). Enums for closed sets (`ShipState`, `ShipTarget`). No dicts as return types across a layer boundary. |
| JSON envelope | Every JSON document carries `schema_version`, `command`, `status`, `data`, `errors`. One document per invocation. |
| Dates & versions | UTC ISO-8601 with `Z`. Versions are strings, compared via `packaging.version`, never string-compared. |
| Logging | `logging` to stderr only. `--verbose` raises level; `--quiet` lowers. Never a value from the environment. |
| Config precedence | flag → environment → default, uniformly (AD-13). |
| Subprocess | Only in `cfe.py` and `engines/*`. Always a list argv, never `shell=True`, always a timeout. |
| Tests | `tests/unit/` mirrors module names; `tests/meta/` holds the enforcement tests; `slow` marker for anything driving a real engine. |
| Dry-run | Every mutating verb accepts `--dry-run` and defaults to it where the operation is irreversible (FR-19, NFR-9). |

## Stack

Seed — verified against the repository's live manifests at authoring; the code owns this once it exists.

| Name | Version |
| --- | --- |
| Python | `>=3.14` (D-6 as amended 2026-11-11; decision D6 of the cutover readiness plan; was `>=3.12`, matching `pyforge-warden`) |
| Build backend | `hatchling` (both siblings) |
| Conda build backend | `pixi-build-python` `0.*` |
| CLI framework | `argparse` (stdlib — D-9) |
| Version comparison | `packaging` |
| Wheel/sdist builder | `build` (`python -m build --no-isolation`) |
| PyPI uploader | `twine` |
| Conda builder/publisher | `pixi` (`>=0.72.2`, `preview = ["pixi-build"]`) |
| Lock engine | `conda-lock` |
| Recipe engine | conda-forge-expert v8.79.x (external, unversioned dependency — PRD §11) |
| Test runner | `pytest` |

Mason's own wheel dependencies stay lean (NFR-10): `packaging` is the only certain runtime import
beyond stdlib. `build`, `twine`, `pixi`, and `conda-lock` are **engines** — conda run-dependencies
invoked as subprocesses (AD-12), never imported.

## Structural Seed

```text
src/shared/packages/pyforge-mason/
  pyproject.toml            # hatchling; [project.scripts] mason = "pyforge.mason.cli:main"
  pixi.toml                 # [package] + pixi-build-python; NO [workspace] table
  README.md
  src/pyforge/mason/        # PEP-420 namespace: NO src/pyforge/__init__.py
    __init__.py
    __main__.py
    cli.py                  # driving adapter — argparse noun/verb tree
    render.py               # the only formatter (AD-8)
    models.py               # ShipReceipt, ShipTargetResult, CfeResult, LockResult, DoctorReport (created by S-2.1; DoctorReport migrates in with a doctor.py re-export)
    errors.py               # MasonError taxonomy (AD-7)
    exit_codes.py           # sole exit-code owner (AD-7)
    resolve.py              # pure resolution chains (AD-5)
    cfe.py                  # the CFE port — sole CFE caller (AD-3, AD-4)
    recipe.py               # CFE-dependent use-cases
    package.py              # build + ship; CFE-independent except the conda-forge target (AD-6)
    environment.py          # lock + check
    doctor.py               # self-diagnosis
    engines/
      __init__.py           # Engine protocol + registry (AD-12)
      pep517.py  twine.py  pixi.py  condalock.py
  tests/
    unit/                   # mirrors module names
    meta/                   # FR-42..FR-46 enforcement
    fixtures/fake_cfe_root/ # stub scripts with canned stdout (AD-16)
```

Root `pixi.toml` gains `[feature.pyforge-mason.dependencies]` with a path dependency to the member,
a lean `pyforge-mason = { features = ["pyforge-mason"], no-default-feature = true }` environment,
and the three build tasks — mirroring the two existing members exactly.

**Ship flow — the shape AD-9 and AD-11 exist to protect:**

```mermaid
sequenceDiagram
    participant U as cli
    participant P as package
    participant E as engines
    participant R as recipe
    participant C as cfe port
    U->>P: ship(targets, dry_run)
    P->>E: build wheel + sdist + .conda
    E-->>P: artifact paths
    P->>P: version consistency check (FR-22)
    par synchronous
        P->>E: twine upload
        E-->>P: terminal + URL
    and asynchronous
        P->>R: submit_to_staged_recipes()
        R->>C: subprocess(submit_pr)
        C-->>R: CfeResult
        R-->>P: pending + PR reference
    end
    P-->>U: ShipReceipt (terminal + pending, never merged)
```

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
|---|---|---|
| CFE seam (FR-1 – FR-6) | `cfe.py`, `resolve.py` | AD-3, AD-4, AD-5, AD-14 |
| `mason recipe` (FR-7 – FR-14) | `recipe.py` | AD-1, AD-3, AD-6, AD-11 |
| `mason package` build (FR-15, FR-21, FR-22) | `package.py`, `engines/pep517`, `engines/pixi` | AD-6, AD-12 |
| Ship targets + receipts (FR-16 – FR-20, FR-23, FR-24) | `package.py`, `engines/twine`, `models.py` | AD-9, AD-10, AD-11, AD-14 |
| `mason environment` (FR-25 – FR-29) | `environment.py`, `engines/condalock` | AD-6, AD-12 |
| CLI shell + output (FR-30 – FR-35) | `cli.py`, `render.py`, `errors.py`, `exit_codes.py` | AD-7, AD-8, AD-13 |
| `mason self-check` (FR-34) | `doctor.py` | AD-5, AD-12 |
| Distribution (FR-36 – FR-41) | `pyproject.toml`, `pixi.toml`, root `pixi.toml` | Stack, AD-12 |
| Seam enforcement (FR-42 – FR-46) | `tests/meta/` | AD-1, AD-2, AD-3, AD-6, AD-15, AD-16 |
| Closing retrospective (FR-47) | closeout process, not a module | AD-15 |
| Configuration surface (FR-48) | `cli.py` flag parsing + env-var reads | AD-13 |
| Logging + child-output handling (FR-49) | `cfe.py`, `engines/*` | AD-25 |
| Publish rehearsal (FR-50) | `package.py` (`pypi-test` target) | AD-9, AD-26 |
| Skills, pixi floor, recipe campaigns (FR-51 – FR-57) | `.agents/skills/`, `pixi.toml`, `recipes/`, the CFE surface | AD-1, AD-12, AD-15 (the dated reconciliations of 2026-09-28 and 2026-09-29) |
| Factory-island build (FR-58) | `resolve.py`, `recipe.py`, `cfe.py`, `errors.py` | AD-3, AD-13, AD-27 |
| Three sockets (FR-59) | `engines/build_hooks.py`, `airgap_contract.py`, `boot.py` | AD-12 |
| Public contract (FR-60) | `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/contract.md`, `tests/meta/test_public_contract.py` | AD-7, AD-13, AD-28 |
| Suite halves and adapter argv check (FR-61, FR-62) | `tests/` (the `live_tree` marker), `pyproject.toml` | AD-3, AD-16 |
| Containerfile convention, recipe workflow diff base (FR-63, FR-64) | `tests/packaging/`, `.github/workflows/`, outside the package | none: outside Mason's code (§ Currency reconciliation — 2026-09-27) |

## Deferred

- **MCP surface** — no server in v1 (D-8). AD-8's data-returning core means adding one later is an
  adapter, not a refactor. Deferred because duplicating the existing 46 tools is the failure mode
  being avoided, not because the design is unclear.
- **Channel upload engine** — whether `channel:<name>` uses `pixi publish` or `anaconda upload` is
  an engine choice behind AD-12; both satisfy the protocol. Deferred to the story that builds it
  (PRD OQ-2).
- **Lock engine selection** — `conda-lock` vs `pixi.lock` preference when both apply (PRD OQ-4).
  AD-12 makes either satisfiable; the policy is a use-case decision, deferred to implementation.
  *Settled at implementation (Epic 4): `conda-lock` only (`engines/condalock.py`); the 2026-08-08
  market research's pixi-first recommendation was not adopted, and a pixi adapter remains
  possible behind AD-12.*
- **CFE version compatibility** — Mason declares no minimum CFE version (PRD §11). Deferred until a
  real adapter break makes the constraint concrete.
- **Concurrency** — every operation is sequential in v1. Parallel multi-target shipping and parallel
  platform locking are deferred; AD-9's per-target result shape already permits them without a
  redesign.
- **Persistent state** — deliberately never, in v1 (AD-10). If target interrogation proves too slow,
  the revisit must reopen AD-10 explicitly rather than adding a cache quietly.
- **Non-library `--target` shapes** — application/binary packaging (PRD §6.2) would add engine
  adapters (e.g. PyInstaller) behind AD-12; no invariant changes.
- **Operational envelope** — Mason is a locally-invoked CLI with no service, no daemon, no
  deployment topology, and no persistent state (AD-10, AD-13). Its "deployment" is the two artifacts
  of FR-37 installed into a user environment. There is nothing further to decide at this altitude,
  and this line records that the dimension was considered rather than skipped.

## assumptions[]

- **A-1** — The conventions demonstrated by `pyforge-warden` and `pyforge-atlas` (hatchling +
  `pixi-build-python`, PEP-420 layout, argparse, lean deps, build triad, `slow` marker) are normative
  for a new workspace member. Inferred from two instances and their in-file comments; no written
  standard exists.
- **A-2** — CFE script stdout is stable enough to parse under AD-4. Evidenced by 46 MCP tools over an
  extended period with one known tolerance shim; it is a de-facto contract, not a formal one.
- **A-3** — PyPI and GitHub can be interrogated cheaply enough for AD-10's idempotence check to be
  practical. If not, the Deferred entry governs the revisit.
- **A-4** — `packaging` is the only non-stdlib runtime import Mason needs. Any addition must be
  justified against NFR-10 at the story that introduces it.
- **A-5** — `pixi build`'s preview member-package semantics remain stable for the duration. Both
  existing members already carry this exposure.

## open_questions[]

- **OQ-A1** — RESOLVED by implementation (S-2.1 and the verb stories): the AD-3 declaration
  table lives in `cfe.py`, one wrapped script per recipe verb, exactly as anticipated — a
  mechanical mapping, no invariant touched.
- **OQ-A2** — RESOLVED 2026-08-13 (S-3.5's spec): `engines/pixi` covers both -- `build()` (Story
  3.2) and the new `upload()` (Story 3.5) stay one adapter, one protocol per AD-12, wrapping `pixi
  upload prefix` rather than `pixi publish` (which rebuilds from a workspace manifest, duplicating
  `build()`'s own job).
- **OQ-A3** — RESOLVED by implementation (S-2.2): the FR-42 deny-list landed as
  `tests/meta/test_no_recipe_knowledge.py` with planted-violation fixtures per category, so a
  deny-list matching nothing is a failing test; weakening an entry requires an asserted rationale.
- **OQ-A4** — RESOLVED as built: `doctor` is a top-level leaf with no verb level (PRD FR-30,
  `cli.py`); cosmetic, no invariant affected.

---

## Currency reconciliation — 2026-08-26 (as-built truth-up)

The spine's structure survived contact with implementation intact: the station shipped complete
(fleet ledger 2026-08-21; 11 epics / 50 stories `done`, post-completion stories 10.1/11.1/11.2
landed 2026-08-25/26), and every invariant above is enforced in code by the meta-test suite it
prescribed (`tests/meta/`: dependency direction, exit-code ownership, render ownership,
capability tiers, adapter sole-caller, no-recipe-knowledge with planted fixtures, credential
isolation, no-config-file, namespace-is-implicit, engine version-range sync, CFE independence,
persona-consults-CFE, portal-last-diagnose). Reconciled against
`src/shared/packages/pyforge-mason/`:

- **Structural seed vs as-built tree.** As seeded: `cli.py`, `render.py`, `resolve.py`,
  `cfe.py`, `recipe.py`, `package.py`, `environment.py`, `doctor.py`, `errors.py`,
  `exit_codes.py`, `models.py`, `engines/` (pep517/pixi/twine/condalock). Grown since, outside
  the seed: `engines/gh.py` (open-PR interrogation, AD-10/FR-18), `pypi_index.py` (PyPI JSON
  interrogation, AD-10), `engines/build_hooks.py` (Story 10.1 — the replaceable
  `pyforge.mason.build_engine` hook on `pyforge.core.hooks`; default `around` keeps the
  CFE-native path the backend, conda-build registered but never spawned), `airgap_contract.py`
  (Story 9.2 — contract socket with a deliberately empty backend registry), and `boot.py`
  (steward S-25.4 boot re-index — a steward-owned contract hosted in this package, not part of
  this spine's own capability map).
- **Stack drift, expected and synced:** pixi is now pinned at the 0.77.x range (was seeded
  `>=0.72.2`), twine 7.x, conda-lock 4.x — the in-code constants byte-mirror `pixi.toml` and are
  held in sync by `tests/meta/test_engine_version_range_sync.py`, exactly the "the code owns
  this once it exists" handoff the Stack section declared. The recipe engine has moved past the
  seeded "conda-forge-expert v8.79.x" (still external and unversioned, per PRD §11 — no minimum
  declared, no adapter break observed).
- **`_KNOWN_ENGINES` is five, not four:** `pixi`, `twine`, `conda-lock`, `build`
  (`pyproject-build`), `gh`.
- **Deferred § "MCP surface" holds as written:** `pyforge.mason` ships no MCP server (D-8). The
  station's MCP face (`POST /stations/mason/mcp`) and the `/stations/mason/` last-diagnose
  portal slice (Story 11.2, via PortalClient) are served by the Canopy platform host under
  canopy FR-10/AD-7 — an addition beside this spine, not a reversal of its deferral.
- **AD-15 as amended ran its course:** Epic 6 executed the rebuild pilot slice and the re-scope
  gate under `spec-conda-forge-expert-rebuild`; the divergence-and-endgame guard (S-6.2) landed
  red-first as prescribed.
- **Behind-code suppression is now by design:** the owner Dream flipped to `realized`
  2026-08-26 with the station complete; this spine is maintained as the as-built record.

---

## Satellite: Presenton (air-gapped conda-native repackaging)

**Status: BLOCKED.** This satellite architecture spine was finalized 2026-07-25 (`status: final`) and
governs a genuinely different product from the `mason` CLI above: an air-gapped, conda-forge-native
repackaging of the third-party Presenton AI deck-generation app for Red Hat OpenShift. Its owning
Dream (`docs/dreams/presenton-pixi-image.md`) carries `status: archived`, `archived-reason: blocked`,
`blocked-on: Phase-0 decision gate (Epic 1)` — no story has entered implementation, and the PRD's
Phase-0 exit criteria (see the Satellite section of the merged PRD) remain unresolved.

**Contradiction flagged.** This satellite's own governing Spec (`spec-presenton-pixi-image`, prior to
this consolidation) was rewritten 2026-08-02 into an archived retirement record that names, as an
explicit non-goal, "Folding this Dream's intent into `pyforge-mason`'s own narrative" — reasoning that
"the two are genuinely different subject matter... archiving this separately (rather than absorbing
it) reflects that difference honestly." Folding this architecture spine into Mason's own spine, as
done below, directly overrides that prior decision. It is done here at the user's explicit direction,
after being shown that separation language — recorded rather than silently resolved. The Dream-level
narrative and the epics/blocked-status stay separate; only the planning-chain documents are
consolidated into one per-station document. See
`archive/_bmad-output/projects/pyforge-mason/planning-artifacts/architecture/architecture-presenton-pixi-image-2026-07-25/`
for the original standalone document.

**Own paradigm, own scope.** Presenton's concern — OpenShift/air-gap deployment topology and a
conda-forge recipe supply chain for a repackaged third-party app — is structurally unrelated to
Mason's own packaging-factory CLI paradigm above (ports-and-adapters around a knowledge-free core).
Its invariants are kept as their own self-contained sub-section below, unchanged in substance from
the original, with the **`AD-n` IDs renumbered to continue sequentially after this spine's own
highest existing ID** (the primary's `AD-16`), in original order:

| Original ID (this spine's satellite source) | Renumbered ID (below) |
|---|---|
| AD-1 — Build pipeline composition and channel routing | **AD-17** |
| AD-2 — The LLM provider is the only swappable seam | **AD-18** |
| AD-3 — Recipe/image boundary | **AD-19** |
| AD-4 — Chromium sandbox default (resolves Risk R9) | **AD-20** |
| AD-5 — Provenance pipeline | **AD-21** |
| AD-6 — Fixture-set phase boundary is a CI-topology split, not a convention | **AD-22** |
| AD-7 — Memory-subsystem fork is pre-wired, not blocking | **AD-23** |
| AD-8 — OCP SCC target | **AD-24** |

### Presenton Design Paradigm

Two independent planes, each with its own consistency discipline:

- **Build-time plane — pipes-and-filters.** Five confirmed conda-forge recipes flow into one pixi-locked environment, which pixitainer assembles into an OCI image, which syft+cosign turn into a signed, SBOM-attested artifact. Each stage consumes only the previous stage's published output — no stage reaches back into an earlier one's internals.
- **Run-time plane — hexagonal, with exactly one true port.** The deployed app (Presenton + its sidecars) has a single swappable seam: the LLM provider, already defined by upstream's `llmai` library via the `CUSTOM_LLM_URL`/`CUSTOM_LLM_API_KEY` contract. Three tier adapters (internal proxy, in-cluster `llama.cpp`, init-container-fetched `llama.cpp`) sit behind that one port. Nothing else in the running system branches on deployment topology.

```mermaid
graph TB
  subgraph "Build-time plane (pipes-and-filters)"
    R1[presenton-export-node] --> PX[pixi.toml locked env]
    R2[pptx-assembler] --> PX
    R3[pptx-thumbnail-inject] --> PX
    R4[playwright-with-chromium] --> PX
    R5[llmai] --> PX
    R6["mem0ai + fastembed-vectorstore\n(AD-23 feature flag, default OFF)"] -.-> PX
    PX --> PT[pixitainer OCI assembly]
    PT --> SB[syft: CycloneDX + SPDX]
    SB --> CS[cosign: sign + attest]
    CS --> IMG[(Signed OCI image)]
  end
  subgraph "Run-time plane (hexagon, one port)"
    IMG --> APP[Presenton app + sidecars\non OCP]
    APP --> PORT[[LLM provider port\nCUSTOM_LLM_URL / CUSTOM_LLM_API_KEY]]
    PORT --> T1[Tier1: external endpoint\nno in-cluster resource]
    PORT --> T2[Tier2: llama.cpp Service\nsidecar/Deployment]
    PORT --> T3[Tier3: llama.cpp Service\n+ init-container GGUF fetch]
  end
```

### Presenton Invariants & Rules

#### AD-17 — Build pipeline composition and channel routing

- **Binds:** all five confirmed recipes; the PRD's "zero external CDN access at build" hard constraint
- **Prevents:** one recipe's build reaching a public CDN while another routes through JFrog — an air-gap violation that's invisible until the build runs inside the actual perimeter
- **Rule:** a single `pixi.toml` environment assembles `presenton-export-node`, `pptx-assembler`, `pptx-thumbnail-inject`, `playwright-with-chromium`, and `llmai` as pinned conda dependencies. Every channel and package resolution in this build routes through the `*_BASE_URL` env-var family (`docs/reference/enterprise-deployment.md` § 6) — no recipe, no build step, no CI job hardcodes a public URL. `pixitainer` consumes the locked environment to produce the OCI image; it never fetches anything itself outside that lock.

#### AD-18 — The LLM provider is the only swappable seam

- **Binds:** the entire run-time plane; PRD's three-tier LLM model
- **Prevents:** a tier-specific code path (e.g. an in-process `llama-cpp-python` binding for Tier-2) creeping into the app instead of staying at arm's length over HTTP like every other tier
- **Rule:** Presenton and the Helm chart set only `CUSTOM_LLM_URL` / `CUSTOM_LLM_API_KEY` (plus optional `OPENAI_BASE_URL`/`ANTHROPIC_BASE_URL` passthrough) to select a tier. Tier 1 points at an operator-supplied external endpoint (no in-cluster resource). Tier 2 points at a `llama.cpp` Service in the same namespace, OpenAI-compatible HTTP. Tier 3 points at the same `llama.cpp` Service, whose Pod carries an init-container that fetches the GGUF from an internal registry before the main container starts. All three are the same env-var contract pointed at different URLs — never a different code path.

#### AD-19 — Recipe/image boundary

- **Binds:** everything this architecture owns vs. everything conda-forge-expert owns
- **Prevents:** image-build-layer forks of recipe logic that silently diverge from the upstream-merged recipe
- **Rule:** the image-assembly layer (`pixi.toml`, Helm chart) consumes published, versioned conda artifacts by name and pin only. It never vendors or patches recipe internals. Recipe content is out of this spine's scope entirely — governed later by `conda-forge-expert` per CLAUDE.md Rules 1 & 2.

#### AD-20 — Chromium sandbox default (resolves Risk R9)

- **Binds:** `playwright-with-chromium` invocation inside the OCP pod
- **Prevents:** two deployers independently guessing a sandbox posture and shipping inconsistent security postures across customer clusters
- **Rule:** default to `--no-sandbox`, as an explicit, Helm-values-documented security decision, not a silent default — standard practice for containerized Chromium, compatible with `restricted-v2`/`restricted-v3`'s `allowPrivilegeEscalation: false`. A Helm values flag (`chromiumSandboxMode: none|namespace`) is the escape hatch for a future unprivileged-namespace-sandbox mode, but that mode ships **undocumented-to-unbuilt** until a Phase-0/architecture spike empirically validates it against a real `restricted-v3` cluster (open question, § Deferred).

#### AD-21 — Provenance pipeline

- **Binds:** the PRD's supply-chain provenance MVP gates (SBOM, signed-image attestation)
- **Prevents:** two different SBOMs existing for the same image tag (e.g. one lockfile-derived, one image-introspected, silently disagreeing)
- **Rule:** `syft` (1.49.0, conda-forge-verified) scans the assembled OCI image — post-`pixitainer`, pre-registry-push — producing CycloneDX (primary) and SPDX (secondary export) in one deterministic step. `cosign` (3.0.4) signs the resulting image digest and attaches the SBOM as an in-toto attestation. This runs exactly once per image build, as the last build-time-plane stage before the image is considered shippable.

#### AD-22 — Fixture-set phase boundary is a CI-topology split, not a convention

- **Binds:** the PRD's four fixture sets and their online-capture/air-gap-consumption boundary
- **Prevents:** Fixture Set 6 (R6) — someone tries to refresh Set 1 from inside the air-gapped pipeline and either fails confusingly or, worse, the pipeline silently gained network egress somewhere
- **Rule:** `tests/fixtures/upstream-baseline` capture (Set 1) and `tests/drift` (Set 2) run **only** in a separate, explicitly-online CI workflow (network egress allowed) that never shares a runner or environment with the air-gapped build pipeline. The air-gapped pipeline workflow has **no network egress at all**, enforced at the CI-runner/network-policy level — not by convention — so an accidental Set-1/Set-2 invocation inside it fails loudly. `tests/operational` (Set 3) and `tests/install` (Set 4) ship inside the OCI image and run air-gapped by construction; they need no separate enforcement.

#### AD-23 — Memory-subsystem fork is pre-wired, not blocking

- **Binds:** PRD Phase-0 exit criterion 6(b) (`mem0ai` + `fastembed-vectorstore`)
- **Prevents:** image-build work blocking on the Phase-0 decision, and the eventual answer forcing an architectural rework
- **Rule:** `pixi.toml` carries a `presenton-memory` feature (default **off**) toggling whether `mem0ai` + `fastembed-vectorstore` are in the locked environment. The Helm chart carries a matching `values.memory.enabled` (default `false`) that sets the env var Presenton needs to no-op the subsystem — contingent on that no-op path being clean (open question, § Deferred). If the no-op instead needs a Presenton source patch, this AD's default-OFF shape is unchanged; the patch simply joins the `presenton-export-node`/`pptx-assembler` patch set already in scope (PRD deliverables).

#### AD-24 — OCP SCC target

- **Binds:** the Helm chart's Pod/container `SecurityContext` defaults
- **Prevents:** a chart that only works on a subset of OCP clusters because it assumes a specific SCC generation
- **Rule:** defaults are `restricted-v2`-compatible on every cluster this chart targets: all capabilities dropped, `seccompProfile: runtime/default`, `allowPrivilegeEscalation: false`, non-root arbitrary UID via the GID-0/`chmod g=u` convention on writable paths, no hardcoded UID/GID anywhere in the image or chart. `restricted-v3` (`hostUsers: false`) compatibility is asserted but not separately branch-tested until the AD-20 spike runs.

### Presenton Consistency Conventions

| Concern | Convention |
| --- | --- |
| LLM tier selection | one top-level `values.llmProvider.tier` enum (`tier1`\|`tier2`\|`tier3`) selecting a values sub-block — no separate chart-per-tier, no separate values-file-per-tier fork that could drift |
| Writable paths | only `/app_data` and `/tmp` are writable (`emptyDir` or PVC); everything else is read-only-root-filesystem-compatible as an opt-in hardening flag (`readOnlyRootFilesystem: false` by default — Restricted SCC does not mandate it; `true` available for hardened clusters) |
| Env-var routing (build-time) | every outbound URL in the build pipeline resolves through the `*_BASE_URL` family (AD-17); never a hardcoded public host |
| Env-var routing (run-time) | every outbound LLM call resolves through `CUSTOM_LLM_URL`/`CUSTOM_LLM_API_KEY` (AD-18); never a tier-specific code branch |
| Recipe pins | image-layer `pixi.toml` pins recipes by exact version; a version bump is a `pixi.toml` diff, never a live "latest" resolution at image-build time |

### Presenton Stack

| Name | Version |
| --- | --- |
| pixi | current (pixi-locked build substrate, per repo convention) |
| pixitainer | 0.8.2 (BSD-3-Clause, `RaphaelRibes/pixitainer`, `prefix.dev/raphaelribes` channel — active, verified 2026-07-25) |
| rattler-build | current (per repo's existing v1 recipe convention) |
| Helm | 4.2.3 (Apache-2.0, conda-forge, verified 2026-07-25) |
| syft | 1.49.0 (Apache-2.0, conda-forge, verified 2026-07-25) — SBOM generation |
| cosign | 3.0.4 (Apache-2.0, conda-forge, verified 2026-07-25) — image signing/attestation |
| llmai | 0.2.8 (Apache-2.0, PyPI-only — net-new conda-forge recipe; PRD Revision Log) |

### Presenton Structural Seed

```text
presenton-pixi-image/                    # (or wherever this lands in the repo — TBD, see Deferred)
  pixi.toml                              # AD-17: locked build env; presenton-memory feature (AD-23)
  helm/
    Chart.yaml
    values.yaml                          # top-level llmProvider.tier, memory.enabled (AD-18, AD-23)
    values-tier1.yaml                    # example override, not a fork (Consistency Conventions)
    templates/
      deployment.yaml                    # Presenton app; SecurityContext per AD-24
      llama-cpp-service.yaml             # Tier2/Tier3 sidecar/Deployment
      init-container-gguf-fetch.yaml     # Tier3 only
      metrics-schema-configmap.yaml      # versioned /metrics schema artifact (PRD gate)
  ci/
    build-airgapped.yml                  # no network egress (AD-22); pixitainer + syft + cosign
    online-capture.yml                   # Set 1/2 only (AD-22); separate runner, network allowed
  tests/
    fixtures/upstream-baseline/v{N}/     # Set 1 (PRD Test Strategy)
    drift/                               # Set 2
    operational/                         # Set 3, ships in image
    install/                             # Set 4, ships in image
```

### Presenton Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| Air-gapped build (zero external CDN) | `pixi.toml`, `ci/build-airgapped.yml` | AD-17, AD-22 |
| LLM provider tiering | `helm/values.yaml`, `helm/templates/llama-cpp-service.yaml` | AD-18 |
| Recipe composition (5 confirmed) | `pixi.toml` | AD-17, AD-19 |
| Memory-subsystem fork (Phase-0 exit 6b) | `pixi.toml` (`presenton-memory` feature), `helm/values.yaml` (`memory.enabled`) | AD-23 |
| Chromium sandbox posture (Risk R9) | `helm/templates/deployment.yaml` (`chromiumSandboxMode`) | AD-20 |
| SBOM + signing | `ci/build-airgapped.yml` (syft + cosign step) | AD-21 |
| OCP SCC compatibility | `helm/templates/deployment.yaml` (SecurityContext) | AD-24 |
| Fixture-set phase boundary | `ci/online-capture.yml` vs `ci/build-airgapped.yml` | AD-22 |

### Presenton Deferred

- **Recipe authoring itself** (the actual `recipe.yaml` content for all five-to-seven recipes) — out of this spine entirely, conda-forge-expert-governed (CLAUDE.md Rules 1 & 2). This spine only fixes how already-published recipes compose.
- **Chromium-sandbox-vs-`restricted-v3` empirical spike** (AD-20's escape hatch) — needs a real OCP cluster, not a docs read; not run as part of this architecture pass. Until it runs, `--no-sandbox` is the shipped default and `chromiumSandboxMode: namespace` stays an undocumented-to-unbuilt code path.
- **Memory-subsystem no-op path verification** (AD-23) — whether `mem0ai`/`fastembed-vectorstore` disable cleanly via env var or need a Presenton-side patch. Both branches are pre-wired; only the patch content (if needed) is undetermined.
- **Microsoft disconnected-stack verification** (PRD exit 6a, Risk R3) — a business-case question, not an architecture one. This spine's shape is defensible regardless of the answer.
- **GGUF model pick** (Qwen 2.5 7B vs Llama 3.2 3B, PRD Phase-0 exit 1) — the Helm chart's Tier-2 `values.yaml` just needs a `modelRef` string; the specific model doesn't change this spine's shape.
- **Exact repo landing path** for this project's build/Helm artifacts (`presenton-pixi-image/` at repo root vs. a `src/` subtree vs. a separate deployment repo) — not fixed by the PRD or Dream; assumed a self-contained top-level directory in the Structural Seed above pending an explicit placement decision, consistent with how `recipes/` and `src/shared/packages/` are already organized in this monorepo.
- **Brand-compliance enforcement UX (three-lane), observability/`\/metrics` instrumentation detail, chargeback ledger** — these are application-layer / Presenton-patch-layer concerns the PRD scopes explicitly (auto-fix/batched-review/ignore bands; scrape-only metrics; emit-only chargeback); this spine names where the `/metrics` schema artifact ships (Structural Seed) but does not design the instrumentation itself — that's epic/story-level work downstream of this spine.
- **Fixture-set 1/2 capture-script implementation detail** (`tests/capture_upstream.py`, `tests/drift/recapture.py`) — this spine fixes *where* they run and the network-topology enforcement (AD-22); their internal logic is downstream, epic/story-level work.


## Runtime floor — reconciled 2026-09-07

**Python 3.14 is the only supported runtime.** `pyproject.toml` now declares
`requires-python = ">=3.14"` (marshal Story 32.2, `spec-fleet-consistency-standard` CAP-5),
matching `pixi.toml`'s `python = ">=3.14.7,3.14.*"` and every env-scoped `3.14.*` pin.

Consequence for this spine: no deployment target, container image or CI lane may assume a
3.12/3.13 interpreter for `pyforge-mason`, and none does today — this records the constraint
rather than changing it. The previous `>=3.12` declaration was never exercised by any
environment in the workspace.


## Currency reconciliation — 2026-09-14

*Chain-currency sweep cascade: the PRD re-dated 2026-09-14, firing the `prd→arch` edge.
This section is the as-built check: does the spine above still describe the package.*

**The PRD's new FR-14 divergence is deliberately NOT an architecture finding.** Whether
`mason recipe update` writes by default or previews by default is a **verb-level
argument default** inside `recipe.py`/`cli.py`. It crosses no port, moves no adapter
boundary, and is invisible to AD-1 (knowledge-free core), AD-2 (the single CFE adapter
seam) and the exit-code ownership rule. The spine is silent on it by design, and this
note records that the silence is correct rather than an omission — a reader arriving
from the PRD's divergence box should not go looking for a missing AD here.

**AD-1 re-confirmed against steward Story 44.7's foundry-island wiring** (the story
lives on steward's epics, not mason's; it touches mason's package). It added an
`env` parameter to `build_native`/`build_docker` and factory-island root resolution
across `cfe.py`, `errors.py`, `recipe.py` and `resolve.py`. All four are the adapter
layer AD-2 already draws; the core gained no recipe knowledge, and the Spec's own
2026-09-11 CAP-1 verification re-ran `tests/meta/test_adapter_sole_caller.py` green
(425 passed) — every recipe verb still reaches the machinery through exactly one
adapter function.

**AD-14 (credential blindness) held, and was then tightened.** PR #1354 closed a gap
Story 44.7 left open: `build_native`/`build_docker` were forwarding their own `env`
into `run_streamed`'s `env=` keyword, a shape `test_credential_isolation.py`'s Guard 3a
only allowlisted at `run_streamed`'s and `_invoke_captured`'s own internal call sites.
The fix kept the guard and changed the callers — the invariant moved the code, not the
other way round. This is the second time in three weeks that pattern has held here
(the first being the IO-denylist shaping Story 25.4's placement over in atlas), and it
is worth naming as the working property of this spine's meta-tests.

**One recorded cross-spec override, restated so it is not re-discovered a third time.**
`pyforge-core` is a hard run-dependency of this package, not the optional extra CAP-6's
original text describes. The authority is `pyforge-marshal/spec-pyforge-core`'s "one
lattice, one envelope, one exception root" (2026-08-13), which re-parents `MasonError`
to a shared `PyforgeError`. It is now reflected in the Spec's Divergences list (item 6)
and in the PRD's 2026-09-14 reconciliation; recorded here because the dependency edge
is an architectural fact, even though the decision was not this spine's to make.

**No AD added, changed or removed.** `updated:` bumped to record that the cascade ran.

## Currency reconciliation — 2026-09-17

one-chain mason fold 2026-09-17: Spec reminted CAP-1..29; ADs unchanged. No new architecture decision.

## Currency reconciliation — 2026-09-20

*Chain-currency sweep: `spec-pyforge-mason`'s `.memlog.md` moved 2026-09-20 (engine version ranges become floors by operator ruling; pixi.toml run-dependency caps removed; surface reconcile for the pyforge-foundry-full union solve) while this document sat at 2026-09-17. `prd→arch` cascade — no AD added, changed or removed. `updated:` bumped to record that the check ran.*

## Currency reconciliation — 2026-09-20 (fleet consistency pass)

*Operator ruling 2026-09-20: every station's PRD, spine and epics are re-stamped in the same pass,
grace period or not, so the whole chain reads current for the foundry cutover. Trigger: the
station Spec's `.memlog.md` gained a 2026-09-20 event — the fleet consistency pass reconciled every
tracked story spec's frontmatter against the sprint ledger, matched each "Ledger status" line,
reconstructed missing Auto Run Results from `main`'s landing commits, fixed invalid frontmatter,
and let `sprint-ledger-sync` roll the epic keys up (`spec→prd→arch` cascade). Bookkeeping only:
no requirement, decision, story or AD changes in this spine. `updated:` bumped to record that the
check ran.*

## Currency reconciliation — 2026-09-27

*Trigger: the PRD's re-stamp for MASON-CAP-28 (`prd→arch`).* The change is one diff base in each of the four recipe build
workflows, outside the CFE surface (`.claude/skills/conda-forge-expert/**`, `.agents/scripts/conda-forge-expert/**`,
`conda_forge_server.py`). No AD is added, changed or removed; the recipe-factory decisions hold as written.

## Currency reconciliation — 2026-09-28

*Trigger: the PRD's re-stamp for FR-51 / MASON-CAP-29 (`prd→arch`) — Mason has its own skills, and `conda-forge-expert` is one of
them (Epic 19).* Checked against every AD; FR-51 lands on three as written:

- **AD-1 (knowledge-free core).** The rule that keeps recipe knowledge out of `pyforge/mason/` carries to Mason's skills:
  none restates a CFE gotcha or recipe workflow, and a meta-test with a planted gotcha heading proves the guard is not
  vacuous (Stories 19.2–19.4). The station skill documents grammar and routes every recipe question to CFE.
- **AD-15 (the CFE surface is read-only for implementation).** No Epic 19 implementation commit writes
  `.claude/skills/conda-forge-expert/**`; the one CFE edit is Story 19.5's `retro(cfe):` commit, the sanctioned
  retrospective this AD and FR-47 already name.
- **canopy:AD-17 (station skills are SKF content skills; CFE is the hand-authored exception).** `pyforge-mason` follows the
  rule (SKF-compiled from the station package, provenance-backed, exported only by `skf-export-skill`); the four other
  Mason skills are operating-procedure skills of the kind the AD's exception names, hand-authored like CFE.

No port, adapter or package boundary moves: the skills live under `.claude/skills/` (the SKF output folder and the skill
root every harness reads), outside `src/shared/packages/pyforge-mason/`, under `AGENTS.md` § Policy's dated `A-only`
exception until the cutover flip.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-28 (later)

*Trigger: the PRD's re-stamp for FR-52 / MASON-CAP-30 (`prd→arch`) — no station or environment caps pixi (Epic 20).* Checked
against every AD; FR-52 lands on one as written:

- **AD-12 (engines are adapters behind one protocol).** Declared version ranges still live in the member `pixi.toml`
  and are mirrored by in-code constants kept in sync by a meta-test. Only the shape of pixi's range changes: it becomes a
  floor (`>=0.80.0`) like the other four engines' since 2026-09-20, and the member pin is a registered floor site of
  `scripts/pixi_version_registry.py`, so it tracks the root `requires-pixi` instead of lagging it. The "pixi 0.77.x"
  stack line in § Currency reconciliation — 2026-08-26 (as-built truth-up) is dated history and stays as written.

The guard that keeps every pixi spec uncapped lives in the repo-root `pixi-version-check` detector, outside
`src/shared/packages/pyforge-mason/`; no port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-28 (night)

*Trigger: the PRD's re-stamp for FR-53 / MASON-CAP-31 (`prd→arch`): Mason packages the intake toolchain (Epic 21).*
Checked against every AD. FR-53 lands on two, as written:

- **AD-1 (knowledge-free core).** The five recipes live under `recipes/`, outside `src/shared/packages/pyforge-mason/`.
  No Epic 21 story touches Mason's code, so no recipe knowledge enters the CLI. Recipe knowledge that the work
  surfaces goes to CFE through each story's retro, never into `pyforge/mason/`.
- **AD-15 (the CFE surface is read-only for implementation).** No Epic 21 implementation commit writes
  `.claude/skills/conda-forge-expert/**`. Each story's one CFE edit is its `retro(cfe):` commit, carrying the
  `CHANGELOG.md` entry (FR-47). These are recipe stories, not the mason-CLI effort, so the "exactly one" count in
  AD-15's sanctioned exception does not apply to them. The same held for Epics 13 and 14.

No port, adapter or package boundary moves. The recipes are CFE's to build (`recipe-build`), and `spec-fleet-stewardship`
governs `recipes/**` coverage-only.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-28 (night, later)

*Trigger: the PRD's re-stamp for FR-54 / MASON-CAP-32 (`prd→arch`): twelve recipes lose conda-recipe-manager's leaked
sentinel key, and CFE's validation refuses the next one (Epic 22).* Checked against every AD. FR-54 lands on two, as
written:

- **AD-1 (knowledge-free core).** The twelve recipes live under `recipes/`, and the new check lives in CFE's
  `validate_recipe.py`, outside `src/shared/packages/pyforge-mason/`. No Epic 22 story touches Mason's code. `mason
  recipe validate` wraps CFE's validation by subprocess, so it gains the check with no Mason change.
- **AD-15 (the CFE surface is read-only for implementation).** Story 22.1's recipe commits do not write the CFE
  surface; its one CFE edit is its `retro(cfe):` commit, which carries the gotcha and the corpus meta-test. Story 22.2
  is a CFE behaviour change. Its code, test and `CHANGELOG.md` entry land together in its own `retro(cfe):` commit,
  which is the path Story 16.3 took (`c1cb0db042`). These are not the mason-CLI effort, so the "exactly one" count in
  AD-15's sanctioned exception does not apply to them, as it did not for Epics 13, 16 and 21.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-29

*Trigger: the PRD's re-stamp for FR-55 / MASON-CAP-33 (`prd→arch`): CFE's generator asks instead of guessing, a mismatched
copyleft licence is refused, and a negative corpus keeps each check honest (Epic 23).* Checked against every AD. FR-55
lands on two, as written:

- **AD-1 (knowledge-free core).** All three changes live in CFE: `recipe-generator.py`, `license-checker.py` and the CFE
  tests. `mason recipe new` and `mason recipe validate` call CFE by subprocess, so Mason gains the behaviour with no
  change. The generator's default run keeps exit 0, so `cfe.generate_recipe`'s return-code handling does not move;
  `--strict` is an opt-in flag Mason does not pass.
- **AD-15 (the CFE surface is read-only for implementation).** Each Epic 23 story is a CFE behaviour change, so its code,
  tests and `CHANGELOG.md` entry land together in its own `retro(cfe):` commit, the path Stories 16.3 and 22.2 set. These
  are not the mason-CLI effort, so the "exactly one" count in AD-15's sanctioned exception does not apply to them.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-29 (later)

*Trigger: the PRD's re-stamp for FR-56 / MASON-CAP-34 (`prd→arch`): the CFE host-gate tests give the same verdict in any
developer shell (Epic 24).* Checked against every AD. FR-56 lands on two, as written:

- **AD-1 (knowledge-free core).** The change is in CFE's tests: a shared fixture in `tests/conftest.py` and the six test
  modules that opt into it. Mason reaches CFE by subprocess and runs none of these tests, so nothing in Mason changes.
- **AD-15 (the CFE surface is read-only for implementation).** The fixture, the tests, the `CHANGELOG.md` entry and the
  version carriers land together in one `retro(cfe):` commit, the path Stories 16.3 and 22.2 set. It is not the
  mason-CLI effort, so the "exactly one" count in AD-15's sanctioned exception does not apply.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-29 (evening)

*Trigger: the PRD's re-stamp for FR-57 / MASON-CAP-35 (`prd→arch`): the feedstock refresh campaign joins Mason's chain
(Epic 25).* Checked against every AD. FR-57 lands on two, as written:

- **AD-1 (knowledge-free core).** The campaign's work is recipe work under `recipes/`, done through
  `conda-forge-expert`. No Epic 25 story touches `src/shared/packages/pyforge-mason/`.
- **AD-15 (the CFE surface is read-only for implementation).** Each story's recipe commits do not write the CFE surface;
  its one CFE edit is its `retro(cfe):` commit, as Epics 21 and 22 set.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-02

*Trigger: the PRD's re-stamp for Story 26.1 (`prd→arch`): CFE's tests stop asking GitHub whether a recipe maintainer
exists (Epic 26).* Checked against every AD. Story 26.1 lands on two, as written:

- **AD-1 (knowledge-free core).** The story changes CFE's tests only. No file under `src/shared/packages/pyforge-mason/`
  changes.
- **AD-15 (the CFE surface is read-only for implementation).** Its one CFE edit is its `retro(cfe):` commit, as Epic 24
  set.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-05

*Trigger: the PRD's re-stamp for the Spec memlog's 2026-10-03..05 entries (`prd→arch`): Epic 27's deferral fixes
(Story 27.1 landed) and Story 19.1, Mason's SKF-compiled station skill.* Checked against every AD. They land as written:

- **AD-7 (one error taxonomy, one exit-code owner) and AD-8 (only the driving adapter formats).** Story 27.1's JSON error
  envelope is `_report_mason_error` in `cli.py`, the driving adapter, and takes a `MasonError`; `CfeUnresolvedError`
  stays a `MasonError` subclass in `errors.py`. No second error root and no formatting in core.
- **AD-12 (engines are adapters behind one protocol).** Story 27.1's condalock change (the temp-copy mapping, now logged)
  stays inside `engines/condalock.py`.
- **AD-1 (knowledge-free core) and canopy:AD-17 (station skills are SKF content skills).** Story 19.1 exported
  `.claude/skills/pyforge-mason/0.1.0/pyforge-mason/` (`SKILL.md`, `metadata.json`, `provenance-map.json`,
  `context-snippet.md`) through `skf-export-skill`; the skill routes recipe questions to `conda-forge-expert` rather than
  restating them. Stories 19.2–19.5 are still `backlog`.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-09

*Trigger: the PRD's re-stamp for the Spec memlog's 2026-10-08..09 entries (`prd→arch`): Stories 19.2–19.4, 21.1,
21.3–21.5 and 22.2 landed, and the operator split Story 22.1 twice, minting Stories 22.3 and 22.4.* Checked against every AD. They land
as written:

- **AD-1 (knowledge-free core).** Stories 21.x and 22.1–22.4 are recipe work under `recipes/`. Mason's code does not
  change; recipe knowledge stays in `conda-forge-expert`.
- **AD-15 (the CFE surface moves only in `retro(cfe):` commits).** Story 22.1's gotcha (G121) and corpus check land in
  their own `retro(cfe):` commits. Stories 22.3 and 22.4 each remove one of the check's two allowlist entries in their
  own.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-09 (later)

*Trigger: the PRD's re-stamp for the Spec memlog's later 2026-10-09 entries (`prd→arch`): Story 25.3, a tracked
conda-forge-expert bulk refresh driver with a repair mode, and Story 25.2's Wave 0, which runs that repair.* Checked
against every AD. They land as written:

- **AD-1 (knowledge-free core).** The driver and its repair mode are a CFE script under
  `.claude/skills/conda-forge-expert/`, not Mason code. Wave 0's repairs are recipe work under `recipes/`. No module
  under `src/shared/packages/pyforge-mason/` changes or gains recipe knowledge.
- **AD-15 (the CFE surface moves only in a `retro(cfe):` commit).** The script, its wrapper, its tests,
  `recipe_updater.py`'s name fallback and the version carriers land in one `retro(cfe):` commit with a CFE
  `CHANGELOG.md` entry. The `pixi.toml` task table, outside the CFE surface, lands in its own commit.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-12

*Trigger: the PRD's re-stamp for the Spec memlog's 2026-10-10..12 entries (`prd→arch`): the Track B and CFE-retro
surface reconciles, marshal Story 96.1's frontmatter collapse, and Story 29.1 (a local pwntools mirror carrying
Gallopsled/pwntools#2721, and `recipes/pwndbg` moved to `python-unicorn` with `pip check` back on).* Checked against
every AD. They land as written:

- **AD-1 (knowledge-free core).** Story 29.1 is recipe work under `recipes/pwntools/` and `recipes/pwndbg/`. No module
  under `src/shared/packages/pyforge-mason/` changes or gains recipe knowledge.
- **AD-15 (the CFE surface moves only in a `retro(cfe):` commit).** Story 29.1's Rule-2 retro lands alone as a
  `retro(cfe):` commit with a CFE `CHANGELOG.md` entry.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-22

*Trigger: the PRD's re-stamp for the Spec memlog's 2026-10-13..22 entries (`prd→arch`): the Stories 30.1 and 31.1
reconciles, and Story 26.2 (CFE's tests answer conda-smithy's `hints.toml` and `bot`-schema reads locally).* Checked
against every AD. They land as written:

- **AD-1 (knowledge-free core).** Story 26.2 changes only CFE tests and a vendored test fixture under
  `.claude/skills/conda-forge-expert/tests/`. No module under `src/shared/packages/pyforge-mason/` changes.
- **AD-15 (the CFE surface moves only in a `retro(cfe):` commit).** Story 26.2's code, tests and Rule-2 retro land
  together as one `retro(cfe):` commit with a CFE `CHANGELOG.md` entry.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-25 (Story 32.1)

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-10-25 (Story 32.1).* Three of the PRD's FR arrows
(FR-48, FR-49, FR-50) now name the capabilities that realize them instead of MASON-CAP-7. No requirement's text moved, so no
AD binding changes (AD-13, AD-25 and AD-26 still bind them). **Content changed:** this section. `updated:` bumped. No
AD added, amended or removed.

## Currency reconciliation — 2026-10-26 (Story 33.1)

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 33.1).* The Spec's capability intents and successes are the pre-fold text again; no requirement or decision moves. **Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-31

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-10-31 (the CFE v8.102.2 retro of the `nebari-infrastructure-core` recipe refresh).* Checked against every AD. It lands as written: AD-1 (knowledge-free core) holds, since no module under `src/shared/packages/pyforge-mason/` changes; AD-15 holds, since the four CFE files land in one `retro(cfe):` commit with the `CHANGELOG.md` entry and the recipe lands in its own commit. **Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-11-01

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-11-01 (EGM fleet audit, marshal Story 113.7; `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/egm-audit-2026-11-01.md`: 30 findings, 23 accepted, 7 rejected, 0 deferred). MASON-CAP-29 and MASON-CAP-35 were re-derived and FR-51 and FR-57 amended in place; fix Stories 4.5 and 19.6 landed `done`, and 25.17 and 25.18 are at `backlog`.* Checked against every AD. They land as written:

- **AD-1 (knowledge-free core) and canopy:AD-17.** Story 19.6 changes only mason meta-tests. They now scan every `*.md` in Mason's skill tier for a CFE gotcha heading, a copied CFE fix sentence or a G-id CFE does not define, so the guard against recipe knowledge in Mason's skills is stricter. No recipe knowledge enters `pyforge/mason/`, and the station skill stays SKF-compiled.
- **AD-6, AD-7 and AD-8.** Story 4.5 changes flag registration and help text in `cli.py` only. `environment lock|check --platform` appends and joins its values into the one comma-separated string `environment.py` already splits, so the environment tier stays CFE-independent. A repeated `package ship --to` (or `--ship`) is an argparse usage error with exit code 2, the usage code AD-7 names. No use-case or renderer changes.
- **AD-15 (the CFE surface moves only in a `retro(cfe):` commit).** No file under `.claude/skills/conda-forge-expert/` changes in this audit. MASON-CAP-35's narrowed intent (no diff-apply regeneration, no platform expansion) asks nothing new of CFE. Epic 25's recipe work, Stories 25.17 and 25.18 included, stays under `recipes/` with its own `retro(cfe):` commit.

No port, adapter or package boundary moves. **Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (PRD -> arch), EGM audit, marshal Story 113.18.*

The audit record `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/egm-audit-2026-11-05.md` and the Spec memlog moved on 2026-11-05. No AD moves.

## Currency reconciliation — 2026-11-11 (Story 37.2)

*Trigger: the chain-currency `prd→arch` edge for the PRD's § Currency reconciliation — 2026-11-11 (Story 37.2), which
reviewed FR-58..FR-64 against `spec-pyforge-mason` as Story 37.1 re-derived it on 2026-11-11 (MASON-CAP-36 and MASON-CAP-37
minted, CAP-5 and CAP-7 amended, the Presenton set retired, never built). This is a review, not a re-stamp: every AD
was read against the capabilities and requirements it binds and against the package as built.* What moved:

- **`binds:` and `scope:`** read FR-1..FR-64 and D-1..D-13. FR-51..FR-64 had no binding, and D-10..D-13 (PRD revision 2)
  were never added to the range.
- **The stack row** reads `>=3.14`, decision D6 of the cutover readiness plan, as § Runtime floor — reconciled
  2026-09-07 already recorded for the package; PRD D-6 and NFR-11 are amended the same day.
- **AD-13 (no configuration file)** is amended by a dated note: six flag-and-variable knobs, and the two
  environment-only factory-island variables, which are not knobs and leave the set closed.
- **AD-16 (fake CFE root)** is amended by a dated note for the two halves split by `live_tree` (relay of
  spec-pyforge-steward:STEWRD-CAP-175, steward's ruling D4 of 2026-10-27, Story 38.2): the package half keeps the rule as
  written and passes from a copy outside any repository; the live-tree half holds every module that reads the
  repository, including FR-62's argv check and AD-28's contract test.
- **AD-27** (new) records the factory-island resolution: a second pure chain with no flag form, native build only.
  Steward Story 44.7 built it on 2026-09-13; § Currency reconciliation — 2026-09-14 checked it against AD-1 and AD-14
  and added no AD, and MASON-CAP-36 now carries it.
- **AD-28** (new) records the contract companion, `contract.md`, and `tests/meta/test_public_contract.py`, decision D1
  of the cutover readiness plan as Story 38.1 built it.
- **The Capability → Architecture Map** gains rows for FR-51..FR-64.

They land on the other ADs as written:

- **AD-1 (knowledge-free core).** Neither the factory-island chain, nor `contract.md`, nor the argv check carries a
  gotcha, pin or recipe-format default; the argv check reads option names from the wrapped scripts' source and runs
  nothing, and MASON-CAP-7's deny-list still scans every module.
- **AD-3 (the CFE port is the sole caller).** The factory-island build reaches CFE through the one native adapter, and
  FR-62's check reads the script table from `cfe.py`, where AD-3 puts it.
- **AD-5 (resolution is pure).** The CFE chains are unchanged; AD-27's chain is pure in the same sense and records no
  step, which AD-27 states.
- **AD-7 (one error taxonomy).** `factory:missing-island` is a typed error with exit 1; the CFE root's exit 3 is
  unchanged. Both are in `contract.md`.
- **AD-12 (engines are adapters).** MASON-CAP-37's build-engine hook selects one plugin by name and spawns nothing of its
  own; `conda-build` is registered and never spawned.
- **AD-15 (the CFE surface is read-only).** No mason story of this change edits a CFE file; a mismatch FR-62 finds on
  CFE's side is a recorded deferral, and conda-forge-expert's own Spec is mason Story 39.2, after the flip.
- **The Presenton satellite (AD-17..AD-24)** binds nothing: MASON-CAP-8..MASON-CAP-13 are retired, never built (operator ruling
  "Retire both", 2026-11-10), and its text stays as history.

No port, adapter or package boundary moves. **The next free id is AD-29.** **Content changed:** this section; the
frontmatter (`scope:`, `updated:`, `currency_review:`, `binds:`); the stack row; the dated notes on AD-13 and AD-16 and
their `Binds:` lines; AD-27 and AD-28; six map rows.

## Currency reconciliation — 2026-11-25 (Story 42.1)

*Trigger: the chain-currency `spec→arch` edge for `spec-pyforge-mason` MASON-CAP-2 and MASON-CAP-5 as amended 2026-11-25 on the
operator ruling of that date, "Exit 1 on failure" (`DW-mason-41-1-1`).* What moved:

- **AD-4 (subprocess-only, typed, timed invocation)** is amended by a dated note: the return code stays data on the
  typed result, and the driving adapter projects a non-zero one to exit `1` for `recipe build`, `diagnose`, `optimize`, `scan`
  and `update` and `package build`, and a `failed` ship state to exit `1` for `recipe submit`, as contract.md's
  `EXIT_FAILED` row names them.
- **AD-7, AD-8 and AD-9** were read and do not move: no exit code is added, the envelope and its `ok` status are
  unchanged, and `recipe submit` now follows the aggregate rule AD-9 already states.

No port, adapter or package boundary moves. **The next free id is AD-29.** **Content changed:** this section; the
frontmatter `updated:`; the dated note on AD-4.

## Currency reconciliation — 2026-11-26 (MASON-CAP-37)

*Chain-currency cascade (PRD -> arch), FR-59 amended for mason Story 45.1.*

The build-engine plugins register as `mason-engine-rattler-build` and `mason-engine-conda-build`. AD-12 holds as written: the hook still selects one plugin, by its engine name, and spawns nothing of its own; the entry-point name is a registration key the shared registry never selects by. No port, adapter or package boundary moves. **The next free id is AD-29.** **Content changed:** this section; the frontmatter `updated:`.

## Currency reconciliation — 2026-11-26 (the self-check rename)

*Chain-currency cascade (PRD -> arch), FR-34 renamed for mason Story 46.1.* The command table and one line name `mason self-check`; the module stays `doctor.py`. No port, adapter or package boundary moves. **The next free id is AD-29.** **Content changed:** two lines, this section and `updated:`.

## Currency reconciliation — 2026-12-17 (the chain-currency sweep on the BMAD v7 tree)

*Chain-currency cascade (PRD -> arch), run for `chain-currency-sweep-check`.* The PRD's section of this date records the one
contract move since 2026-11-26: MASON-CAP-14, MASON-CAP-21, MASON-CAP-24, MASON-CAP-25, MASON-CAP-26 and MASON-CAP-29 name
`.agents/skills/` where they named `.claude/skills/`. AD-15's rule and the Capability -> Architecture Map's row for the
skills, the pixi floor and the recipe campaigns named the old path in live text; both now read `.agents/skills/`
(`.claude/skills/conda-forge-expert/` is a link to the CFE skill's real folder, and the wrapper tier and server stay under
`.claude/`). The dated sections above keep the paths of their days. No port, adapter or package boundary moves.
**Content changed:** this section, the two cites and `updated:`. No AD is added, amended or removed in meaning; AD-15 states the
same surface through its real path.

## Currency reconciliation — 2026-12-18 (mason Story 52.1, the history rewrite)

*Chain-currency cascade (PRD -> arch), run for `chain-currency-sweep-check`.* The PRD's section of this date records that the initiative's 64
requirement lines and 37 capability lines were each rewritten as one EARS clause, the capabilities' former text moving to
`capabilities-pyforge-mason/capabilities-pyforge-mason.md`. Read against this spine: the Capability → Architecture Map keys each row by FR and AD
ids and by modules, not by a line's wording, and no AD names a requirement line's text. No row, port, adapter or package boundary moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed in meaning.

## Currency reconciliation — 2026-12-25 (MASON-CAP-38, knowledge packs)

*Chain-currency cascade (prd -> arch).* The PRD's section of this date registers FR-65 for MASON-CAP-38. The change moves text between files of one skill and adds one meta-test. No verb, engine, port or package boundary of Mason moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-29 (gate flags)

*Chain-currency cascade (prd -> arch).* The PRD's gate-flags section of this date records MASON-CAP-39. Gate flags live in the one flag tree. Any AD that a later phase would move is settled when that epic is refined. No port, adapter, package boundary or AD moves at this mint.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-30 (parallel-work amendments)

*Chain-currency cascade (prd -> arch).* The PRD's parallel-work amendments section of this date records the 2026-12-30 decisions. No port, adapter, package boundary or AD moves at this mint.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.
