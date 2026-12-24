---
title: Warden — the gate that never lies
type: dream
owner: warden
status: realized
---

# Warden — the compliance gate that never false-greens

## The Dream

The Guardian's dream: **one gate for both Python worlds** — PyPI applications
and the conda/conda-forge data stacks — interrogating every dependency across
six axes of trust (hygiene · security · license · currency · provenance ·
maintenance) and returning one honest verdict. The soul of the dream is a
negative promise: **Warden refuses to fake a pass.** An honest "not verified"
beats a false "all clear," at fleet scale (20k+ repos), without ever mutating
the host or the source.

## What it looks like when real

- One CLI, pluggable engines (deptry, osv-scanner + KEV/EPSS, license-expression,
  EOL ladders), one schema-validated ComplianceReport + CycloneDX SBOM, a frozen
  exit-code contract `{0,1,2,130}` and the verdict lattice.
- Waivers as code (expiring, committed); baselines that gate only *new* debt;
  an opt-in fix-PR actuator; the three-ring vision (consumption edge → registry
  perimeter → public upstream).

## What is real

- **Shipped and merged, epic by epic.** The ledger is the story and epic count of record
  (`_bmad-output/projects/pyforge-warden/planning-artifacts/sprint-status-ledger.yaml`);
  this Dream states none. FR1–FR40 frozen, schema 1.1.0, honest dashboard live. Built loop-driven by
  [[pyforge-marshal]]. Epics 7–11 post-date the original v1 scope: the eligibility
  union (7), the web face (8), the PR-gate hook book + scanner plugins (9), the
  skill/persona/portal slice (10), and the two advisory lenses (11). Epic 12 was
  minted 2026-09-09 for [[golden-path-conda-blind-spot]].
- **In effect, not merely merged:** `warden scan` is the estate's sole PR verdict, and
  `scripts/platform-deploy-verify-promotion.py:31` refuses any digest whose recorded
  verdict is not `clean`.
- Spec: `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/`
  (Tier 2, `ready` — living station contract after the 2026-09-17 one-chain fold; its public
  contract `contract.md` and its proof map `proof-map.md` sit beside `SPEC.md`); the absorbed
  legacy Tier-1 intake is archived at `archive/docs/specs/pyforge-warden.md`. Package at
  `src/shared/packages/pyforge-warden/`.

## Realization log

- **2026-07-15/16** — spec-first; v1 re-baselined (D12).
- **2026-07 (through 07-18)** — bmad-loop implementation to 23/31; PAUSED,
  resume at 6.3.
- **2026-07-23** — Dream retro-seeded; chapter deck `presentations/pyforge-warden/`
  (the deck-family exemplar). Registry-perimeter ring links to [[enterprise-airgap]].
- **2026-07-23 (gist audit)** — grounding: the Phase-0 deep review (47 KB), the Python Dependency Policy sketch, and the Enterprise Python Manifest (Assured-OSS lists → the vetted-base row) all pre-figure v1 (`docs/intake/gists/`).
- **2026-09-09** — Fleet readiness pass (operator-approved decision batch,
  `_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`).
  § What is real re-grounded against the live ledger (23/31 → 43/43; epics 7–11 named).
  Realization re-confirmed under the *exercised-in-the-estate* gate rather than the merge
  gate: warden is the sole PR verdict and `platform-deploy` reads it. Two ledger-vs-in-effect
  gaps found on OTHER warden Dreams — the web face's engine import and the eligibility CLI
  — recorded on their own Dreams and Specs, not here.
- **2026-09-27 (night) — Proposed: the TEA advisory reviews the diff from the remote-tracking ref.**
  `tea_advisory` runs TEA's `tea-test-review --base origin/main`, and the CLI diffs `<base>...HEAD`
  (`cli/lib/changed-tests.js`, `cli/lib/diff-evidence.js`), so a local branch or tag named
  `origin/main` at HEAD empties the changed-test set and the advisory reviews nothing — found by
  doctor Story 31.1's review (`DW-warden-tea-advisory-short-base-2026-09-27`). **What it looks like
  when real:** warden passes `--base refs/remotes/origin/main`; a stray ref changes nothing TEA
  reviews. **Constraints:** advisory only — never a finding, a rung or the exit code; TEA's own
  default (`origin/main`) is upstream's and not changed here. Kinships: `spec-pyforge-steward`
  CAP-158 (steward's `tea-test-review` task passes the same base). Owner: warden.
- **2026-09-28 (night) — Proposed: the fix-PR actuator finishes the fix, SAST joins as a plugin,
  and Warden scans the enterprise fleet.** Source: the intake
  `archive/docs/intake/system_architecture_specification.md` ("Automated Security Scanning & PR
  Generation Engine"), triaged 2026-09-28 under operator rulings. The intake designs a new engine:
  git objects stored inside PostgreSQL by the `gitgres` extension, `git-pkgs` Go binaries for
  manifests and PRs, CodeQL, a FastAPI/Celery orchestrator with SQLAlchemy, and a push webhook.
  **Most of it already exists here:**
  - `warden scan` covers four of six axes.
  - The CycloneDX SBOM (CAP-7) and the offline OSV database (CAP-20).
  - The scanner-plugin slots in `scanner_plugins.py`, where `ghas` is a stub.
  - The fix-PR actuator (CAP-12).
  - django-warden's Celery-driven `ComplianceJob`.
  - CFE's `scan_project.py`, which clones a repo and parses many manifest kinds.

  The real gap is the intake's Phase 4. The actuator "does NOT compute a target version" and says
  "precise target resolution + manifest editing are deferred" (`actuator.py:21-23`).
  **Operator rulings 2026-09-28** (the scope is all three):
  1. Finish Phase 4 on the estate's own repos, `local-recipes` and `python-foundry`, as draft PRs.
  2. Scan the enterprise fleet on GitHub Enterprise. This lifts two Non-goals, "Fleet
     aggregation" and "Non-Python osv-scanner ecosystems". Every fleet fix is **queued as a
     proposal**, and it opens as a PR only after the operator approves it.
  3. Mason packages the tools ([[pyforge-mason]], same day).

  **Rejected, with reasons:**
  - CodeQL: its CLI licence covers private code only with a GitHub Code Security licence. Opengrep
    (LGPL-2.1) takes the SAST slot instead, with rules the estate owns.
  - `gitgres` as the engine's git store: it has no releases and its author calls it "a neat hack
    right now". It has no delta compression, and a C extension needs a DBA grant on the
    enterprise-managed PostgreSQL. Ephemeral clones stand in. Mason packages gitgres, but the
    engine does not adopt it.
  - A second verdict: a `scan_jobs.status` of CLEAN or VULNERABLE would compete with
    `warden scan`'s exit code.
  - Webhooks: Atlas rejected them as the default trigger (`orchestration/event_source.py:17-18`).
  - A standalone FastAPI/SQLAlchemy service: the platform is one ASGI process, the Django ORM and
    Liquibase (canopy:AD-10's process topology).

  **What it looks like when real:**
  - For a `vuln:` finding, the actuator picks the lowest OSV-fixed release the estate's solver
    accepts. It edits the manifest (`pixi.toml`, `pyproject.toml` or a recipe), re-solves the
    lock, and opens a draft PR on an estate repo.
  - An opengrep plugin reports SAST findings that inform the verdict but never publish one.
  - A fleet run inventories the GHE organisation's repos and scans each one, one verdict per repo
    as today. It persists the run in a `ComplianceJob`-shaped row and queues each fix as a
    proposal, which the operator opens one at a time.

  **Constraints:**
  - No silent egress: the actuator stays the sole carve-out, and a fleet PR opens only through
    it.
  - Engines are consumed, not authored: git-pkgs, forge and opengrep arrive as conda packages with
    tested version ranges.
  - `warden scan` stays the sole PR verdict.
  - Credentials come from Steward ([[pyforge-steward]], same day).
  - Every new capability carries a flag block ([[feature-flag-governance]], same day).

  **Kinships:** [[pyforge-atlas]] (dependency history, same day), [[pyforge-mason]] (packaging,
  same day), [[pyforge-steward]] (GHE credentials, same day), CAP-7, CAP-12 and CAP-20.
  Owner: warden. → `spec-pyforge-warden` CAP-24 / Epic 14 / Stories 14.1–14.3 (FR-41), CAP-25 /
  Epic 15 / Story 15.1 (FR-42; `blocked` on mason Story 21.4), CAP-26 / Epic 16 / Stories 16.1–16.4
  (FR-43; 16.1 `blocked` on steward Story 75.1), specced 2026-09-28; the Spec's Non-goals are
  re-rendered for the two lifted by ruling 2.
  **Amended 2026-09-28 (spec pass):** finishing the fix needs the estate's solver at runtime, so the
  Spec's "never invokes pixi at runtime" now reads "except the actuator's real `--open-fix-prs` path",
  in a throwaway copy (dry-run still opens no socket); and the lifted non-Python Non-goal became its
  own story (16.4), because it is core-scan work rather than `django-warden` work.
- **2026-10-03 (Phase 4+5) — Ruled: warden's open medium and low deferrals close in one fix story.** The
  operator ruled on 2026-10-03 that the deferral burn-down's Phase 4 (open medium rows) and Phase 5 (open
  low rows) run together on the idle station lanes, then, the same day, that each station takes exactly
  one story. Warden carries 3 open medium and 8 open low rows (measured with a parser over its
  `deferred-work-ledger.md`). **What it looks like when fixed:** each eligibility result records the
  effective required authority set, so the answer is reproducible from the result alone (CAP-2); one
  package identity yields one result whose provenance keeps every observation; an unsupported CycloneDX
  `specVersion` is refused; the TEA roster refusal that landed on 2026-09-07 is pinned and its row closed;
  seven recommended follow-up reviews have run and their findings are fixed. **Constraints:** a `fix`
  story, no CAP, no flag; a row closes only with a `resolution:` and a cited `verified:` line; `warden
  scan` stays the sole PR verdict and the report schema changes additively only.
  Owner `spec-pyforge-warden`. → Epic 17 / Story 17.1, specced 2026-10-03.
- **2026-10-07 (subprocess seam) — Found: the TEA advisory spawns its own subprocess, outside `engines.py`.**
  The spine's security boundary names `engines.py` the only module that spawns subprocesses, always through
  `_engine_env()` (§ Boundary contracts; the ownership decision at `engines.py:3-12`). Since Story 11.2
  (2026-09-07, `9f2bfd9057`), `tea_advisory.py` imports `subprocess` (`:62`) and its `_default_runner` calls
  `subprocess.run` itself (`:150-:174`), so the one process warden starts for TEA skips the seam's normalized
  environment (`NO_COLOR=1`, `stdin=DEVNULL`, the typed `ErrorRecord` for a missing binary, a timeout or an OS
  failure). Measured on `8ef4a6aa79`: across `src/pyforge/warden/` only `engines.py` (`:91`) and `tea_advisory.py`
  import `subprocess`, and no module calls `os.system`, `os.popen` or `asyncio.create_subprocess_*`. The argv is a
  list and there is no shell, so it is not an injection risk. It is a breach of the rule that no test catches:
  `tests/meta/test_extract_no_execution.py` scans `extract/` only, and nothing scans the rest of the package for a
  second spawn site. The chain-currency cascade of 2026-10-07 recorded it in the spine and left it (§ Currency
  reconciliation — 2026-10-07, "One older divergence, recorded and not repaired"). **What it looks like when
  fixed:** the TEA runner spawns through an `engines.py` entry point over `_engine_env()`, as `run_pixi_lock` does
  for pixi; `tea_advisory.py` imports no `subprocess`; a meta test reds any `pyforge.warden` module other than
  `engines.py` that imports `subprocess` or calls `os.system`, `os.popen` or `asyncio.create_subprocess_*`.
  **Constraints:** a `fix` story, no new CAP, no flag. The advisory behaves as today: a note, never a finding, a
  rung or the exit code (suite:AD-4); fail-open on an environmental problem and fail-closed when the roster lacks
  `tea` (suite:AD-10); the base `refs/remotes/origin/main` (CAP-23); the injected-runner seam stays. No TEA version
  range is added (`pixi.toml` pins TEA `>=1.27.2`, open-ended, so there is no tested range to mirror). Owner:
  warden; the shipped behaviour is Story 11.2's (`spec-bmad-suite-lifecycle` CAP-4, folded on 2026-09-17 into
  `pyforge-steward:CAP-33`). → Epic 11 / Story 11.3, specced 2026-10-07; Epic 11 reopens.
- **2026-10-11 — Ruled: the fleet is an operator-designated github.com organisation, read through the operator's
  `gh` login, and never named in a tracked file.** Story 16.1 was minted for a GitHub Enterprise host, with steward
  Story 75.1's credentials. On 2026-10-11 the operator designated the fleet instead: an organisation on github.com,
  its repos, and the items of two of its GitHub Projects (v2). **Rulings** (the Spec memlog records them verbatim,
  with the names redacted):
  1. Inventory the whole organisation plus the items of the two designated projects: the widest scope. The project
     items are a second story.
  2. This repository is public, so no tracked file names the organisation, its repositories or its projects. The
     names live only in a gitignored local config, the exports are gitignored and never committed, and tests use
     fictional fixtures.
  3. The live run reads through the operator's existing `gh` login at run time. No token is copied into
     `steward keys` or any file.

  github.com is now the designated host, not a stand-in. That supersedes the 2026-10-10 "no github.com stand-in"
  condition for this work; its other conditions stand. **What it looks like when real:** the inventory lists every
  repo of the designated organisation, and every item of its designated projects, into gitignored JSON exports. It
  reads only, through REST `GET` and GraphQL `query`, and takes the token from `gh` at run time, holding it in memory
  only. **Constraints:**
  - The client enforces read-only, because the login's `repo` scope is not read-only on its own.
  - Fixtures name `example-org`.
  - A leak-guard test keeps the target's names out of the fleet's tracked paths.
  - Steward 75.1 stays on main as the path for a future GitHub Enterprise target.
  - A live fleet run (16.2) or an approved proposal (16.3) on this organisation needs a credential ruling of its
    own.

  Owner: warden; `spec-pyforge-warden` CAP-26 (FR-43). → Story 16.1 re-scoped (key kept) and Story 16.5 minted,
  specced 2026-10-11.
- **2026-10-11 (leak guard terms) — Ruled: the leak guard forbids the listed repository and project names
  everywhere, and the organisation's name only in warden's own files.** Story 16.1's leak guard (its AC9, in
  `src/platform/tests/test_warden_fleet_inventory.py`: `_leak_guard_terms()` and
  `test_leak_guard_no_operator_terms_in_tracked_tree`) always adds the configured organisation's name to its forbidden
  terms, beside the `leak_guard_terms` listed in the gitignored `.warden/fleet-target.toml`. Story 16.5, landing as
  PR #2146, widens the scan to every file the branch changes. On 2026-10-11 the orchestrator checked, against the
  operator's real configuration kept outside the repository, that the organisation's name appears in 31
  operator-authored tracked files that predate warden: Dreams, research notes, links to public repositories under that
  organisation, and a `gh` inventory note. The organisation is public. What must stay private is that warden
  inventories it, and which of its repositories and projects. With the real configuration present, the guard fails on
  each of those files it scans, so it cannot widen to the whole tree, and any story that edits one of them goes red.
  **Operator ruling 2026-10-11** (AskUserQuestion; the chosen option's label and text, verbatim): "Drop org from terms
  (Recommended)", "The org is already public in your own docs; what must stay private is that warden inventories it,
  and which repos and projects. The guard forbids only the leak_guard_terms you list (repo and project names) plus the
  org name in warden's own files (pyforge-warden, django-warden, warden specs and memlogs). A small warden fix story."
  **What it looks like when fixed:**
  - Each listed term is forbidden in every tracked file and in every file the branch changes.
  - The organisation's name is forbidden in warden's own files, and in any entry of a shared log (team memory, or
    another Spec's memlog) that names warden.
  - The organisation's name anywhere else passes.
  - A configuration with no listed terms is refused unless the operator opts in, so the guard never passes on nothing.

  **Constraints:**
  - A `fix`: no CAP, no flag. The guard's test and the config reader change; the inventory does not.
  - Fixtures stay fictional (`example-org`), and no tracked file, commit message or PR body names the target.
  - The live guard runs only where the operator's configuration is. The orchestrator runs it against the real
    configuration before landing.

  Kinships: Story 16.1 (AC9) and Story 16.5 (the changed-files scan); the guard's file is also on steward's
  `spec-pyforge-unifying-strategy` surface. Owner: warden; a defect against `spec-pyforge-warden` CAP-26 (FR-43).
  → Epic 18 / Story 18.1, specced 2026-10-11.
- **2026-10-25 (the PRD's FR arrows were mapped by subsection, not traced) — Found: four of the warden PRD's FR
  arrows are wrong or missing.** A fleet audit of every station PRD's `FR-n ← CAP-m` arrows, run after marshal Story
  105.1 found marshal's counted rather than traced, read all 41 warden arrows. The 2026-09-17 fold (`548e907247`) gave
  each requirement bullet the capability of its subsection. FR-11 (an offline vulnerability database with its snapshot
  time) and FR-12 (a stale database routes to `indeterminate`) read CAP-4, although CAP-11, air-gapped operation, states
  both almost word for word. FR33 and FR35, the license and currency gate flags, are spelled without the hyphen, so the
  fold skipped them and doctor's `fr-without-cap` cannot see them. **What it looks like when fixed:** FR-11 and FR-12
  read CAP-11, CAP-4; FR33 and FR35 read CAP-5, tunable policy, and keep their spelling. **Constraints:** a chore under
  `spec-one-chain-per-station` CAP-5 (FRs derive from CAPs) and CAP-3 (the station fold procedure); no CAP, no flag, no
  `SPEC.md` change; no detector rule changes; renaming FR33 and FR35 needs its own ruling. Operator ruling, 2026-10-25:
  "Do rows 1-5 in one PR". Owner `spec-pyforge-warden`. → Epic 19 / Story 19.1, specced 2026-10-25. **Amended the same
  day (the independent review; operator ruling "Apply all (Recommended)"):** FR-34 and FR-36 read CAP-4, CAP-11 (their
  cached feeds and snapshot provenance are CAP-11's), and FR35 reads CAP-5, CAP-11 (its freshness precondition).

## Folded Dreams (2026-09-17)

One-chain fold: satellite Dreams archived in place with `Consolidated into [[pyforge-warden]]` banners. The station Spec `spec-pyforge-warden` is `ready` and covers every owner:`warden` Dream.

- **package-inventory-eligibility** — one provenance trail and one eligibility answer (Epic 7 / reminted CAP-13..15).
- **compliance-factory-web-face** — upload a manifest, watch the engines analyze it (Epic 8 / reminted CAP-16..17). Residuals (image import, SBOM stub) stay on the absorbed memlog.
- **golden-path-conda-blind-spot** — promotion must scan the shipped closure (Epic 12 / reminted CAP-18..22).
- **pyforge-warden-compliance-gates** — already archived as a duplicate (2026-08-02); remains a retirement record.

- **2026-10-26 (every requirement derives from a capability) — Found:** the 2026-09-17 fold cut 10 of the Spec's intent and success bullets at their first line and dropped the bullets of CAP-13..CAP-17 (shipped 2026-08-22) entirely; none of the 23 lettered NFR lines cites a capability, and the detector could not read a lettered id at all (five of them, `NFR-R3a`, `NFR-R3b`, `NFR-P-warm`, `NFR-P-cold`, `NFR-P-concurrency`, are spelled outside the grammar and now surface as `fr-id-malformed`). **Ruled** (2026-10-26, operator, fleet-wide: "yes forbid it" — a requirement cites one or more defined capabilities and nothing else; `spec-one-chain-per-station` CAP-5 as amended, CHAIN-STANDARD § 12). **For warden:** the text is restored by script from `548e907247^` with every id stable; the NFR backfill is minted `backlog` as Story 20.2 (ruling (c)) so the detector baseline has an owner for every warden row it carries. Epic 20 / Story 20.1, built in the one-PR effort with the other seven stations; no warden CAP minted, no requirement changes.
- **2026-10-26 (planning artifacts outside the one-chain shape) — Found:** the `status: archived` Spec folder `spec-pyforge-warden-compliance-gates` (retired 2026-08-02 as a duplicate; a retirement record) still sat under the station `specs/` directory, the one warden path the 2026-10-26 re-audit of the one-chain rule on main `97c8211773` listed. **What it looks like when fixed:** the folder sits at `archive/_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden-compliance-gates/` with its memlog (`spec-one-chain-per-station` CAP-11; CHAIN-STANDARD § 11), moved by `git mv`, nothing deleted; the chain-sprawl baseline shrinks by one; the station `specs/` directory holds the station Spec, the absorbed folders and `spec-<E>-<S>-<slug>.md` story specs only. **Constraints:** a chore under `spec-one-chain-per-station` CAP-11; no CAP, no FR, no AD, no `SPEC.md` change; the moved files' text is untouched; the Dream `docs/dreams/pyforge-warden-compliance-gates.md` stays where it is (the archived-Dreams move is its own task). Owner `spec-pyforge-warden`. → Epic 21 / Story 21.1, specced 2026-10-26; built in the same PR with steward 113.1 and marshal 109.1.
- **2026-11-01 (the EGM fleet audit) — Found:** the one-time fresh-context audit (marshal Story 113.7,
  spec-pyforge-marshal:CAP-302) read CAP-23..CAP-26 and Epics 13-16: 30 findings, 28 accepted, 2 rejected;
  residue `_bmad-output/projects/pyforge-warden/planning-artifacts/research/egm-audit-2026-11-01.md`. The one
  Blocker that survived the triage is warden's: fleet approve (Story 16.3, done) never delivers the fix it
  queued. Fixed in the same PR: Stories 13.2 (a TEA skip reaches the report, CAP-23), 14.4 (the default solver
  shares the manifest edit path, CAP-24), 15.2 (Opengrep runs estate-authored rules, CAP-25) and 16.6-16.10
  (fleet approve delivers, runs are time-bounded, non-Python lockfiles and rows report what ran, the export
  carries head_sha, CAP-26).
- **2026-11-05 (the first automated EGM audit) — Found:** `marshal factory challenge --audit` (marshal Story 113.18,
  spec-pyforge-marshal:CAP-302) read the compiled skill, CAP-26 and Epics 16 and 18: 21 high findings, 6 accepted, 14 rejected,
  1 deferred, with 86 medium and 16 low not triaged; residue
  `_bmad-output/projects/pyforge-warden/planning-artifacts/research/egm-audit-2026-11-05.md`. CAP-26 is re-derived with the leak guard's real scope and without a portal action that does not exist.
- **2026-11-10 (the cutover readiness audit) — Found:** the read-only audit at main `82a2b18828` (one of nine, the
  fleet's 2026-11-10 entry on [[pyforge-unifying-strategy]]) found that `spec-pyforge-warden` resolves against the tree
  but is not ready for a rebuild from Frame + Spec. It names none of the nine feature flags that gate CAP-24..CAP-26
  (each off in production, on in dev and staging). Four capabilities still read `ready` after their stories landed on
  2026-11-01. It states things the code lacks: `review_required`, a snapshot age on the conda-to-pypi map, and
  `--deterministic` pinning. It omits things the code does: the default KEV gate, six scan flags, and the forge and
  feed environment variables. No capability carries the PR-gate hook book, CAP-1..CAP-22 name no proving test, and
  other packages import `pyforge.warden` symbols that no contract names. **What it looks like when fixed:** the Spec,
  PRD and spine say what the shipped code does (Epic 25; CAP-27 minted for the hook book). The public contract is one
  companion, `contract.md`, held to the code by tests, with a per-capability `proof-map.md` beside it (Epic 26;
  CAP-28). The suite runs its live-tree readers apart from its package tests, so the package half can serve a second
  root as an oracle (Epic 27; a relay of `spec-pyforge-steward:CAP-175`). **Ruled** (operator, 2026-11-10, "Accept
  all, run mint"; the second addendum on `docs/dreams/pyforge-unifying-strategy.md`, items 4 and 6): CAP-26 splits.
  It keeps the kernel half (mode `rebuild`), and the portal half in `django-warden` becomes CAP-29 (`A-only`, expiry
  steward Story 121.5). The report schema stays 1.1.0. The bundled-data age Constraint narrows to the LTS registry; no
  age gate is built for the conda-to-pypi map. `--deterministic` stays reserved: the report is byte-identical by
  default, and the SBOM's serial number and timestamp stay volatile. CAP-13..CAP-15 are `A-only`, expiry steward
  Story 44.8. `spec-pyforge-warden` does not co-govern `django-warden`; `contract.md`'s table of where each capability
  lives is enough. **Constraints:** no product behaviour changes and no flag is added; each piece left unbuilt is a
  deferred-work row. Owner `spec-pyforge-warden`. → CAP-27, CAP-28, CAP-29 / Epics 25, 26, 27, specced 2026-11-10.
- **2026-11-24 (the upload answers only to the warden role) — Found:** a code review of main `7da08791f3` found three
  views of the compliance web face with no role check: `upload_manifest`, `job_status` and `job_report` in
  `django-warden`. Every other view in the module carries `require_station_role("warden")`, the platform has no
  login-required middleware in front of `/stations/`, and the upload was also exempt from the CSRF check and took a
  file of any size. A caller with no token could store a file, create a job row and enqueue a scan, and anyone
  holding a job id could read its report. **Ruled** (operator rulings of 2026-11-24: "documentation update and verification - we want to ensure all documents are up to date accurate and verfied to be current", "do a deep code, .md, github pages content review across the entire repo", and, on the review's findings, "Docs and high code"). **For warden:** this entry binds `spec-pyforge-warden`
  (the service skeleton, CAP-16; no text change) and decomposes as Epic 28, one story: the three views refuse a
  caller without the warden role, the upload passes the CSRF check like the module's other POST views, and a file
  over a configured size is refused before it reaches the blob root. **Constraints:** no flag is added (an access check
  behind a switch is a silent open door) and no model or migration moves. What the same review found below high
  severity in this face (a job that reads succeeded on an unscannable manifest, the empty SBOM, blob cleanup, a
  proposal stuck at approved) is not in this change.
- **2026-11-25 (the web face and the actuator fail honestly and leave nothing behind) — Found:** the code review of
  main `7da08791f3` reported five defects below high severity in the compliance web face and the fix-PR actuator, and
  doctor Story 61.1 wrote them as one open row, `DW-warden-review-2026-11-24-1`. (1) The upload's suffix allowlist is
  wider than the manifest names warden's discovery reads and the job discards the scan's exit code, so a file the scan
  cannot read ends `SUCCEEDED`; the stored SBOM is always `{}` and `?kind=sbom` returns it with 200. (2) An uploaded
  blob is never deleted. (3) A fix-PR open that fails after its branch is created leaves the branch, and later runs
  skip the finding; a missing base sha yields a commit with no parent; the bearer token follows a redirect to another
  host. (4) An approved fleet proposal stays `APPROVED` forever if the worker dies before it opens. (5) A whole-run
  actuator failure loses its cause. **Ruled** (operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route. * The lower-severity code defects from the review, as open deferred-work rows on eight stations' ledgers."). **For warden:** this entry
  binds `spec-pyforge-warden` CAP-12 (realized, no text change), CAP-16 (realized, no text change), CAP-17 (realized,
  no text change), CAP-24 (realized, no text change) and CAP-29 (realized, no text change), and decomposes as Epic 29,
  one story: an upload with no manifest the scan reads fails as a job, the SBOM is the engine's own or the view
  answers 404, the blob is gone when the job ends, an open whose pull-request POST failed leaves no branch, no open
  posts a parentless commit or sends the token to another host, a stale approved proposal can be dismissed (never
  approved again), and a whole-run failure keeps its cause. Every defect is reproduced by a failing test before it is fixed, and one the tree does not show is
  closed as not a defect, with what was run recorded in the story spec. **Constraints:** no flag is added (a fix), no
  model or migration moves, and a job status never becomes a verdict.
- **2026-11-25 (the verdict takes its exit codes from the declaration) — Ruled:** steward's Dream entry of the same
  date mints `spec-pyforge-steward:CAP-184` on the operator's ruling "Unify for real": the estate's exit-code domains are
  declared once in `docs/governance/guild-roster.json` and mirrored for in-process code in `pyforge.core.exit_domains`.
  Warden's `verdict.py` spells its seven rungs' codes, the warn-as-error `1`, the allow-empty `0` and `130`; it takes them from the `warden` domain, and a meta-test holds its lattice to the declared domain. This entry binds `spec-pyforge-steward:CAP-184` and mints no capability; it decomposes as Epic 30, one story.
  **Constraints:** no exit code the station returns changes, the projection stays in its sole-owner module, no flag.
- **2026-11-26 (a tag of another spine is written qualified) — Found and ruled:** warden's spine defines no `AD-n` at all, and its source cites `AD-4`, `AD-9` and `AD-10` bare in five modules. All three are decisions of the suite spine (advisory lenses never gate; one module roster; cross-station prerequisites are checks), which the TEA advisory realizes. **Ruled** (operator ruling of 2026-11-26 on the four open convention items: "go with your recommendations, start in the suggested order").
  Marshal's Dream entry of the same date extends `ad-citation-check` to station source. **For warden:** this entry
  binds the chain standard of `docs/governance/spec-one-chain-per-station` (its capability 9, the one page that holds the id grammar; realized with no text change)
  and decomposes as Epic 31, one story: each such tag is written with the prefix of the spine it means (`suite:AD-4`, `suite:AD-9`, `suite:AD-10`).
  **Constraints:** comments, docstrings and message text only; no behaviour, exit code or flag moves; a bare tag that
  does mean this station's own spine stays bare. Owner `spec-pyforge-warden`.
- **2026-11-26 (warden's verbs take both spellings for JSON) — Ruled:** steward's Dream entry of the same date mints
  one capability for the fleet: every station verb that prints JSON accepts both `--json` and `--format json`
  (operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: one way to ask for JSON, by accepting both spellings on every station)). **For warden:** this entry binds that capability (spec-pyforge-steward:CAP-185, realized here) and decomposes as Epic
  32, one story: warden's verbs take `--format {text,json}` today; its parser builder calls
  `pyforge.core.cli_output.align_json_options`, so each also takes `--json`, writing to the same destination, and
  `contract.md` lists the added spelling. **Constraints:** nothing is renamed or removed; no flag; the compiled
  station skill is not edited. Owner `spec-pyforge-warden`.
- **2026-11-26 (warden's self-check is not called doctor) — Ruled:** warden's environment self-check is the flag
  `scan --doctor`, the name of the fleet's doctor station, which runs its own diagnostics; a reader of a command line
  or a dashboard has to know that `--doctor` is not that station (operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: the two self-diagnosis spellings that reuse the doctor station's name are renamed, warden's `scan --doctor` to `--self-check` and `mason doctor` to `mason self-check`, and the old spelling is accepted for one release with a notice)). **For warden:** this entry decomposes as
  Epic 33, one story: the flag is `--self-check`; `--doctor` stays as its old spelling for one release, runs the same
  self-check and says on stderr that it is renamed; the contract, the how-to, the dossier and the persona prompt use
  the new spelling. **Constraints:** the exit codes, the JSON document (its `doctor` key included) and the MCP face
  do not move; no capability text of `spec-pyforge-warden` names the flag, so none moves; the compiled station skill
  is regenerated by `skf-update-skill`, not hand-edited, and is a deferred row; no flag. Owner `spec-pyforge-warden`.
- **2026-11-26 (the old spelling goes now) — Ruled:** operator ruling of 2026-11-26: "lets fix these - and leave no broken windows" (spec-pyforge-steward:CAP-183 and spec-pyforge-steward:CAP-185 still read ready though their stories landed; mason's hidden mypy errors in cli.py; three marshal deferred rows and DW-mason-37-2), then "should close these too" (remove `--doctor` and `mason doctor` now rather than after a release; regenerate the two compiled station skills). **For warden:** Epic 33 gains two stories. Story 33.2
  removes `--doctor`: `scan --self-check` is the one flag, and `--doctor` is an unrecognized argument (exit 2); the
  contract, the how-to, the marketplace skill and the Frame drop the old spelling. Story 33.3 regenerates the compiled
  station skill `pyforge-warden` with `skf-update-skill`, and its meta-test pins `scan --self-check`. This closes
  DW-warden-33-1-1 and DW-warden-33-1-2. **Constraints:** the JSON self-check document keeps its `doctor` key; exit codes
  and the MCP face do not move; no capability text moves; no flag. Owner `spec-pyforge-warden`.
- **2026-11-26 (the skill's two citations are checked) — Ruled:** operator ruling of 2026-11-26: "close DW-warden-33-3-1 too". **For warden:** Story 33.4 under Epic 33.
  DW-warden-33-3-1 said two citations in the compiled skill pointed a line off; read against main they do not:
  `report.py:192` is `REPORT_SCHEMA_VERSION` and `report.py:193` is `TOOL_NAME`, so both cite what they claim. What
  the skill lacked was a citation for two facts it states, the schema's urn (`data/report-schema.json:3`) and
  `prog=TOOL_NAME` (`cli.py:446`); the story adds both and closes the row with the corrected evidence. The provenance map
  holds the API exports only, not prose citations, so the edit does not touch it. No behaviour moves; no flag. Owner
  `spec-pyforge-warden`.
- **2026-11-27 (the fix-PR solver's pixi range follows the estate to 0.85) — Ruled:** operator ruling of 2026-11-27:
  "update pixi to the latest too everywhere used pixi 0.85.0" (steward's Dream entry of the same date, Epic 148).
  **For warden:** the fix-PR solver's `PIXI_VERSION_RANGE` is `>=0.80.0,<0.82`, its floor held to `pixi.toml`'s
  `requires-pixi` by `test_pixi_range_floor_matches_workspace.py`; with the floor at 0.85.0 the range moves to
  `>=0.85.0,<0.86` (Story 34.1), still closing before the next untested minor. This entry binds `spec-pyforge-warden`
  CAP-12 (realized, no text change). No flag. Owner `spec-pyforge-warden`.
- **2026-11-28 (the sample's accepted warden findings are fixed) — Found:** the 2026-11-28 sample accepted six warden
  findings: the fleet path clones other repositories and runs a solver on their manifests with no stated trust
  boundary, git gets the whole environment and no hook, submodule or LFS limit, and the solver inherits every
  credential (S56, medium); one expiry setting is measured as two clocks (S58); a repository that vanishes or is
  renamed lingers in the inventory and is scanned every run (S54); Epic 16's preamble says it closes when Story 16.5
  lands (S55); the skill test checks only that a provenance line is in range (S59); the skill's description reads as
  telling the persona not to use it (S60). **Ruled** (operator, 2026-11-28: "accept all 18 and fix them in a single
  pr", on the EGM sample of the same day,
  `_bmad-output/projects/pyforge-marshal/planning-artifacts/research/egm-audit-2026-11-05.md` § Sample). **For
  warden:** this entry binds `spec-pyforge-warden` CAP-29 (amended: the trust boundary and the two clocks) and CAP-26
  (realized, no text change), and decomposes as Epic 35: 35.1 the fleet clone and solver run inside a stated trust
  boundary (S56, S58); 35.2 a vanished or renamed repository goes inactive (S54); 35.3 the epics, skill test and skill
  description say what is true (S55, S59, S60). **Constraints:** no flag (fixes and chores). Owner
  `spec-pyforge-warden`.
- **2026-11-29 (warden discovers requirements.txt and the PyPI lockfiles) — Found:** CAP-2's success says "Six formats
  plus lockfiles are supported; PyPI inputs delegate to the engines' native parsers", but discovery's fixed kinds are
  `pyproject.toml`, `pixi.toml`, `environment.yml`/`.yaml`, `meta.yaml`, `recipe.yaml`, `pixi.lock` and `conda-lock.yml`:
  osv-scanner only ever reads a requirements projection Warden synthesizes from the inventory, and a folder holding only
  `requirements.txt` and `app.py` exits 2 (`unparsable-manifest`, "no recognized manifest found"). Found by herald Epic
  67's review on 2026-11-28 and written as `DW-warden-cap2-2026-11-28-1`. **Ruled** (operator ruling of 2026-11-29:
  "Build the discovery"). **For warden:** behind a new kill switch, `pyforge.warden.pypi_manifests` (on in dev, staging
  and production from mint day; its cleanup clock is due 2027-02-27), discovery reads `requirements.txt` and the five
  PyPI lockfiles osv-scanner 2.4.0 parses natively (`poetry.lock`, `pdm.lock`, `uv.lock`, `Pipfile.lock`, `pylock.toml`)
  and hands each to osv-scanner's own parser; the components it lists reach every axis through the engines that already
  run. osv-scanner reads `requirements.txt` loosely (a single `>=`, `~=` or `<=` bound comes back as the version; a
  dotted name, a `>` bound and a URL requirement are dropped), so a `requirements.txt` version is kept only where a line
  pins it exactly, and a line it dropped stays visible and withheld: never a guessed version, never a silent drop. This
  entry binds `spec-pyforge-warden` CAP-2 (realized, no text change) and decomposes as Epic 36: 36.1 warden discovers
  requirements.txt and the PyPI lockfiles. **Constraints:** flag off keeps today's report byte-identical; a
  `pyproject.toml` project keeps its path; `extract/` gains no parser; no capability text, FR or AD moves. Owner
  `spec-pyforge-warden`.

- **2026-11-29 (the deferral burn-down closes what is done and fixes what is small) — Ruled:** the
  triage of 2026-11-29 (ten read-only agents against main `29ed526669`, recorded in
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/`) found
  no warden row to close and 7 quick fixes, of 23 open. The 13 Story-sized rows and the 3 ruling rows
  stay out of this run. Operator ruling of 2026-11-29 ("closures + all 327"): close every confirmed
  row and make every quick fix. **For warden:** this entry binds no new capability — every closure and
  every quick fix stays under the CAP its row names, realized with no text change — and decomposes as
  Epic 37. **Constraints:** confirm each closure in the file, line or commit its evidence names before
  the row moves; a quick fix that grows past about 30 lines, or that needs a ruling, a governance
  file, a Spec text change or an outward act, stays open; no hand edit of `SPEC.md` or
  `sprint-status-ledger.yaml`; no flag. Owner `spec-pyforge-warden`.
- **2026-11-30 (a Cursor pilot burns down four small warden rows under the new gates) — Ruled:** operator
  ruling D22 of 2026-11-29 (the harness-parity and burn-down-gates gap analysis, recorded in
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`
  § 1): once PR #2461's gates are on `main`, Cursor carries out one small, real deferral burn-down of warden or doctor,
  the gates judge it, and an audit in a fresh session reads it against that file's § 2 failure table. Ruling D24 makes
  this Cursor's only task in that effort. The gates are doctor's `deferred-work` resolution citations and its
  `hunk-survival` source (both blocking in the Detectors workflow), steward's `preflight prove-row`, the
  `pyforge/preflight-full` receipt, and the required-checks ruleset on `main`. Warden is the station: it has small,
  open rows whose fixes take a test that fails first, while doctor owns the two gate sources, so a doctor pilot would
  edit its own judge. Four rows, each re-read against main `44cf4ac1f8`: DW-6-8-5 (`load_waivers` keeps the last of
  two duplicate YAML keys, `waiver.py:469`), DW-6-5-2 (a `warn-as-error` exit 1 leaves no trace in the text report,
  `report.py:481` and `report.py:831`), DW-6-3-4 (the all-WARN currency table is written twice, `currency.py:209` and
  `config.py:512`) and DW-5-1-5 (the `--version` argv of deptry and osv-scanner is written at four sites,
  `engines.py:1047`, `:1054`, `:1262` and `:1777`). **For warden:** this entry binds `spec-pyforge-warden` CAP-5,
  CAP-6 and CAP-8 (realized, no text change) and decomposes as Epic 38: 38.1 the Cursor pilot's four warden fixes.
  **Constraints:** the run follows `docs/how-to/run-a-deferral-burn-down.md` (ruling D14): one writer in the worktree,
  both warden suites before each commit, each `fixed` row proved by `steward preflight prove-row`, each resolution line
  carrying its evidence, and no `PYFORGE_PREFLIGHT_SKIP=1` push; the JSON report schema does not move, so DW-6-5-2 is a
  text-render line only; no hand edit of `SPEC.md` or `sprint-status-ledger.yaml`; no flag. Owner
  `spec-pyforge-warden`.

## 2026-10-26 — A web face for the compliance factory — upload a manifest, watch warden and atlas analyze it (folded from compliance-factory-web-face)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 23.1). The body below is `docs/dreams/compliance-factory-web-face.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/compliance-factory-web-face.md`.*

## A web face for the compliance factory

### The Dream

The fleet's compliance engines are CLI-only: warden's six-axis gate, the
CycloneDX universe machinery, atlas intelligence. The dream: a service face
— upload any supported manifest (requirements/pyproject/pixi/conda), get
SBOMs + vulnerability/license/currency reports rendered from the SAME
engines, async via Celery, blobs kept out of brokers (keys-not-blobs).

### Grounding

FABRIC (millsks/django-python-generate-sbom, Apache-2.0, 2026-08-22
analysis) proves the shape in production: 8-phase Celery pipeline, derived
progress (`_phase_guard` — "no phase chooses its own number"), multi-tenant
orgs + API keys, 13-archetype × 6-format manifest corpus (folding into
warden fixtures regardless of this dream). Lower priority by design: the
engines exist; only the face is missing.

### Constraints / Non-goals

The engines stay canonical — the face calls warden/atlas, never reimplements
them (FABRIC's analyzers are NOT imported). Herald adjacency for UI. Not
multi-tenant SaaS on day one. Kin: `spec-pyforge-warden-compliance-gates`,
`package-inventory-eligibility`, cyclonedx-universe-inventory (shipped).

### Realization log

- **2026-08-22** — Seeded from the seven-repo external analysis (`f0c695758c`);
  `spec-compliance-factory-web-face` derived under pyforge-warden and decomposed into the station
  backlog the same day (`a20192dd84`). Spec status `ready`.
- **2026-09-09** — Fleet readiness pass (operator-approved batch, `fleet-readiness-decision-batch-2026-09-09.md`
  row warden-B7). Stories 8.1/8.2 read `done` and the app IS mounted —
  `django_warden_fabric` is registered through `_STATION_PORTAL_PACKAGES`
  (`src/platform/config/settings/base.py:28`), having relocated from
  `src/platform/compliance_face/` to `src/shared/packages/django-warden/` in `2394d850db`,
  with `/compliance/` a permanent redirect to `/stations/warden/`. **The host question this
  Dream left open was answered by delivery: a platform-mounted Django app, as predicted.**
  Two realization gaps found against live code, both recorded on the Spec as a residual:
  the platform env carries no `pyforge-warden` path dep (`pixi.toml`
  `[feature.python-agent-platform.dependencies]` has only `pyforge-steward`) while
  `tasks.py:97-102` lazy-imports `pyforge.warden.cli`, so the deployed image cannot reach
  the engines the face calls and every job lands `FAILED`; and `sbom_json` is hardcoded
  `"{}"` (`tasks.py:111`), half-stubbing CAP-2. The dependency fix is **steward Story 48.11**
  (steward's surface, warden's capability; it also regenerates `environment.yaml`). Spec
  moved `ready` → `in-progress`; this Dream stays `specified` — the contract exists and is
  sound, the estate has not caught up to it.

## 2026-10-26 — A promotion gate that has never seen what it ships (folded from golden-path-conda-blind-spot)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 23.1). The body below is `docs/dreams/golden-path-conda-blind-spot.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/golden-path-conda-blind-spot.md`.*

## A promotion gate that has never seen what it ships

### The Dream

`golden-path-promotion` (Story 43.4) ran for the first time on 2026-09-04. It
recorded a Warden verdict of **`indeterminate`** over 329 components, zero of
them assessed for vulnerabilities. That is not a fluke result waiting on a
rerun — the verdict is structurally incapable of ever saying `clean`, because
of what it is actually scanning.

Read `scripts/platform-golden-path-promotion.sh`'s own comment: *"Warden has
no per-environment selector and its lock reader does not accept this
workspace's pixi.lock yet, so the honest target is the workspace manifest
alone, staged in a scratch dir."* The gate does not scan the resolved,
pinned closure that ships inside the platform image. It scans a bare
`pixi.toml` — no locked versions, no per-environment scoping — because
Warden's `PixiLockExtractor` was built (Story 2.2) to flatten *every*
environment and platform the lockfile ever resolved into one undifferentiated
set. That is a reasonable default for a manifest with one environment; it is
the wrong answer for this repo's `pixi.lock`, which resolves dozens of
environments — recipe tooling, docs, dev, five station test envs, and the one
that actually matters here, `python-agent-platform` — and unioning them all
would misrepresent what the deployed image contains far worse than scanning
nothing does.

Even where Warden *can* name a conda package's PyPI identity — Epic 2's
`spec-2-1-conda-pypi-map` already shipped a verified-confidence conda→pypi
map — a bare `pixi.toml` carries no locked version for anything but an exact
pin, so `classify_conda_specifier` degrades most of the inventory to
`NO_VERSION` before OSV ever gets a chance to match it. And even a perfectly
identified, perfectly versioned inventory would still come back
`indeterminate`: no CI job anywhere in this repo provisions the offline OSV
database. `OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY` is unset everywhere, and
Story 1.4's own decision record says a missing DB must route to
`indeterminate` rather than a false `clean` — which is correct, and exactly
what's happening, just for a reason nobody has gone back to fix.

One more piece completes the picture, and it isn't Warden's: `platform-deploy`
gates on the promotion *record existing*, not on `warden_status == "clean"`.
So today, a genuinely compromised image would promote exactly as freely as a
clean one, provided the script ran and wrote something. The record was meant
to be read, and nothing reads it yet.

Three structural gaps, one gate that has never been able to tell anyone
anything: it has never seen the image it's promoting, never had a database to
check against, and its one consumer never asked what it said.

### What it looks like when real

- `golden-path-promotion` scans the *actual* resolved `python-agent-platform`
  environment out of the root `pixi.lock` — real pinned versions, the thing
  that is actually built into the image — not a bare, unresolved `pixi.toml`.
- Warden's lockfile reader can be told which environment (and platform) to
  extract, instead of flattening every environment in the file into one set.
  A deploy gate needs to answer "what is IN this image", not "what exists
  anywhere in this monorepo's dev tooling."
- CI provisions the offline OSV database through the mechanism Story 1.4
  already designed and accepted — a conda-packaged DB, an explicit
  `--download-offline-databases` run on a connected machine, or a mirror — so
  `OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY` points at something real instead of
  nothing.
- `platform-deploy`'s verifier refuses any digest whose recorded verdict is
  not `clean` — not merely one whose record is missing.
- The verdict finally says something true: `clean` when the shipped
  environment's conda+pypi closure is actually scanned end to end,
  `indeterminate`/`warn` only for a real, specific, nameable gap — never a
  permanent architectural `indeterminate` that no amount of correct behavior
  could ever clear.

### What is real (measured 2026-09-04, `retro-pyforge-steward-2026-09-04.md`)

- `golden-path-promotion`'s first-ever run: `warden_status: indeterminate`,
  329 components, vulnerability axis 0 assessed.
- `scripts/platform-golden-path-promotion.sh` stages a bare `pixi.toml` (no
  lock) in a scratch dir as its scan target, by explicit, commented design —
  not an oversight, a documented workaround for the two gaps above.
- `pyforge-warden/extract/lockfiles.py::PixiLockExtractor`'s own docstring:
  "every package the file ever resolved, across all environments/platforms —
  no per-environment/per-platform selection" (Story 2.2-era decision).
- `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-2-1-conda-pypi-map-the-ecosystem-identity-predicate.md`
  — verified-confidence conda→pypi identity mapping, already shipped (Epic 2).
- `_bmad-output/projects/pyforge-warden/planning-artifacts/osv-db-offline-provisioning-decision.md`
  — Story 1.4 spike, **accepted** 2026-07-14: the offline-DB mechanism,
  staleness rule, cold-start disposition, and trust model are all already
  specified in detail. Nobody has wired the CI-side provisioning step it
  describes.
- `scripts/platform-deploy-verify-promotion.py` refuses a digest only when the
  promotion record is absent; it does not inspect `warden_status`.

### Constraints

- **Never promote to `clean` by loosening what counts as scanned.** An
  environment selector that still can't resolve a component's identity must
  keep withholding it (`UNMAPPED_ECOSYSTEM`), never quietly drop it from the
  denominator to make the percentage look better.
- **Reuse the two already-accepted designs.** `spec-2-1`'s conda→pypi map and
  the Story 1.4 OSV-DB decision record are correct and already gate other
  stories (1.5, 2.4) — this Dream wires them into the golden-path, it does not
  re-derive matching or staleness semantics from scratch.
- **Stay offline-first (NFR-S2).** Provisioning the database is an explicit,
  non-default CI step; the scan itself never egresses silently.
- **The two halves of the gate land together.** Warden producing a real
  verdict and `platform-deploy` actually reading it (steward's flip, record-
  exists → status-is-clean) are one effort, not two — a real verdict nobody
  gates on is exactly as useless as no verdict at all.

### Non-goals

- **Not** a general-purpose multi-environment/multi-platform selector for
  every future Warden caller. Build only what the golden-path use case needs
  — one named environment, the current platform — and widen it later if a
  second caller actually needs more.
- **Not** a new conda-native vulnerability data source. OSV via the verified
  conda→pypi identity is the v1 answer the accepted decision record already
  chose; revisit only if that proves insufficient in practice.
- **Not** touching the CFE atlas's own separate `pixi.lock` parser
  (`scan_project`) — a different, already-working subsystem. This Dream is
  scoped to `pyforge-warden/extract/lockfiles.py` and the golden-path script.

### Realization log

- **2026-09-04** — Captured, from `retro-pyforge-steward-2026-09-04.md` action
  item 8. Root cause traced to two comments already sitting in the code
  rather than assumed: `scripts/platform-golden-path-promotion.sh`'s own note
  on why it scans a bare `pixi.toml`, and `PixiLockExtractor`'s docstring
  naming the flattening as a deliberate Story-2.2 scope decision that has
  since become the actual blocker. The two designs this Dream leans on
  (`spec-2-1-conda-pypi-map`, the Story 1.4 OSV-DB decision record) were both
  already accepted before this Dream existed — verified by reading them, not
  assumed from their titles.
- **2026-09-05** — Spec distilled (`bmad-spec`, express mode) at
  `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-golden-path-conda-blind-spot/`
  — five capabilities, four constraints, five open questions for the operator;
  status `draft`. **Correction to § What is real:**
  `scripts/platform-deploy-verify-promotion.py` has refused any verdict that is
  not `clean` since `1016f4e763` (2026-09-04, after this Dream's measurement),
  so the third gap is closed and the gate is fail-closed today — nothing
  promotes until the verdict is real. Preserved in the Spec as CAP-5.
- **2026-09-09** — Fleet readiness pass, re-verified against live code rather than the
  Spec's own summary; all five open questions then answered by the operator
  (`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`
  § 2.3 C9), so the Spec moved `draft` → `ready` and this Dream's `specified` became
  earned. **Still open, re-confirmed unbuilt:** CAP-1 — `PixiLockExtractor` reads the flat
  top-level `packages:` list with no selection at all (`extract/lockfiles.py:180-206`);
  CAP-2 — the script still stages a bare `pixi.toml` in a scratch dir; CAP-3 —
  `OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY` appears in warden package code and tests only, with
  zero hits in any workflow. **CAP-5's behaviour re-confirmed true** (`scripts/platform-deploy-verify-promotion.py:31`)
  **but its guard is absent:** no test anywhere references that script — only the two
  workflows and `scripts/platform-ci-local.sh` — so the estate's only fail-closed deploy
  gate is three unprotected lines. That guard is minted first, as warden Story 12.1, ahead
  of the four CAPs it protects; CAP-1..5 follow as Stories 12.2–12.6.
  The answers, one line each: both `--pixi-environment` / `--pixi-platform` flags, explicit
  in CI, host default only interactively · osv-native `--download-offline-databases` on the
  connected runner, `actions/cache` keyed by the snapshot date · no coverage floor, `clean`
  alone gates · `clean` only, never promote on `warn`, waiver or not · the unscoped union
  stays the default with a structured WARNING, never an error.

## 2026-10-26 — Every package has one provenance trail and one eligibility answer, from any source (folded from package-inventory-eligibility)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 23.1). The body below is `docs/dreams/package-inventory-eligibility.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/package-inventory-eligibility.md`.*

## Every package has one provenance trail and one eligibility answer, from any source

### The Dream

"Can I use this package" has no single, auditable answer today when the evidence for it is
scattered across several disconnected sources — a curated allow-list, an existing SBOM, a
manifest, download telemetry — each with its own identity format for the same package. Warden
already computes an authoritative answer to a NARROWER, related question — "does the package set
in THIS project pass THIS project's compliance gate" — via its own hygiene/security/license/currency
axes. This Dream is the wider question: given several INDEPENDENT evidence sources, not just one
project's own manifest, is a given package eligible for use at all, with full provenance back to
whichever source(s) said so — expressed as one CycloneDX artifact, the same output shape Warden
already produces for its narrower question.

### What it looks like when real

- A pluggable `SourceContract` (`fetch`/`parse`/`validate`/`ingest`) that new evidence sources
  implement without touching the union-computation core — mirroring `feeds.py`'s already-proven
  fetch/cache/provenance shape (KEV, endoflife.date, EPSS), generalized from "one feed, one
  reader" to "N heterogeneous sources, one adapter interface each."
- A normalization layer resolving `scikit-learn`/`scikit_learn`/`sklearn` to one canonical
  identity — largely already exists as `inventory.py`'s `Component` identity
  (`(ecosystem, canonical_name, concrete_version)`, PEP-503-canonical, purl-derived); the gap is
  exposing it as a standalone, adapter-facing API rather than something baked into
  `ResolvedInventory`'s own internals.
- Eligibility computed as the union of required-authority sources, each result carrying
  `ProvenanceEntry`s back to every source and timestamp that contributed — a genuinely new
  vocabulary (`eligible-union`/`observed-in-use`/`flagged-for-review`), distinct from `models.py`'s
  existing `Status` verdict rungs (`error`/`policy-violation`/`indeterminate`/`warn`/`bypassed`/
  `clean`/`not-applicable`), which answer "did this project's OWN scan pass," not "is this
  package allowed to exist in the estate at all."
- Output through `sbom.py`'s existing CycloneDX renderer and purl discipline (`packageurl.PackageURL`,
  never PEP-503 dot-collapsing) — this Dream needs a new INPUT pipeline, not a new output format.

### What is real

Substantial infrastructure already exists in `pyforge-warden` and this Dream extends it rather
than starting fresh:

- **`sbom.py`** already renders CycloneDX (1.6) with correct purl discipline and self-validation
  — but as a projection over one project's own `ResolvedInventory`, not a multi-source union.
- **`feeds.py`** already has the generic cache-dir/staleness/provenance substrate three feeds
  share (KEV, endoflife.date, EPSS) — structurally the closest existing analog to the Dream's
  `SourceContract`, but built for one feed shape at a time, not a registry of heterogeneous
  adapters.
- **`inventory.py`**'s `Component` identity is already close to the Dream's `PackageIdentity` —
  canonical, purl-derived, ecosystem-aware — though scoped internally rather than exposed as a
  standalone normalization API.
- **`mapping.py`** already ships a static, packaged conda↔PyPI identity map (sourced from atlas's
  `export-purls`) — narrower than the Dream's alias-resolution engine (no `[-_.]+` collapsing, no
  general name-alias table) but the same "bundled asset, no network" discipline.
- **`discovery.py`** scans a LOCAL filesystem target for manifests — nothing like the Dream's
  external adapters (gist, existing-SBOM, Artifactory), which is the genuinely new surface here.

The `SourceContract` ABC + adapter registry + union-eligibility computation
(`sources.py`'s ~1100 LOC of prior art) and the standalone normalization engine remain the real
gap — new modules, not a port of existing code, though every one of them has a structurally
similar sibling already proven inside `pyforge-warden`.

### Full feature audit against `package-inventory-eligibility`

Every capability the source dream names, and this Dream's disposition on each:

| Source feature | Disposition | Why |
|---|---|---|
| `SourceContract` ABC (`fetch`/`parse`/`validate`/`ingest`) | **Included, new** | The genuine gap — `feeds.py` is the closest existing shape but is single-feed, not a registry. |
| `GistSourceAdapter` (canonical gist, free/premium/default tiers) | **Omitted, WF-specific** | The "canonical gist" concept is a WF-org artifact (Google Assured OSS package lists); no PyForge equivalent source identified. The adapter *interface* is included; this specific adapter is not. |
| `CycloneDXSourceAdapter` (existing SBOM documents) | **Included** | Directly reusable — Warden already reads/writes CycloneDX elsewhere (`sbom.py`); parsing an EXTERNAL CycloneDX doc as one evidence source is a natural adapter. |
| `ManifestSourceAdapter` (requirements.txt, environment.yaml) | **Included** | Directly reusable — `discovery.py` already parses `environment.yaml`/`pyproject.toml`/lockfiles for the narrower per-project scan; the parsing logic is adjacent, adapting it as one evidence SOURCE among several is new wiring, not new parsing. |
| `ArtifactorySourceAdapter` (JSON package evidence) | **Omitted, no target confirmed** | No Artifactory instance is currently wired into this repo's `_http.py` enterprise-routing layer for this purpose; the adapter interface supports adding one later without presupposing it exists now. |
| Normalization / `PackageIdentity` / alias resolution | **Included, partially exists** | `inventory.py`'s `Component` identity already does most of this; the alias-resolution table (`scikit-learn`/`sklearn`) is the incremental piece. |
| Eligibility computation (union-based, 3 statuses) | **Included, new** | Genuinely new vocabulary, deliberately kept separate from `models.py`'s `Status` enum — see Constraints. |
| Conflict flag detection (10 string markers) | **Included** | Small, self-contained, ports directly — no PyForge-specific blocker. |
| `ProvenanceEntry` (source, locator, timestamp, metadata) | **Included, new** | No direct analog in Warden today; every existing axis reports a verdict, not a source-attributed provenance chain. |
| CycloneDX output | **Included, reused** | Via `sbom.py`'s existing renderer — see Constraints. Source targets 1.5; Warden's existing renderer already targets 1.6, so this Dream inherits 1.6 rather than regressing to match the source exactly. |
| Multi-environment SBOM generation (EDL/SAS/GCP/ODP parsers) | **Omitted, WF-specific** | Four named enterprise data-environment formats with no PyForge analog — this repo has no equivalent set of deployment environments to enumerate. |
| Cross-environment summary reports (markdown, discrepancy detection) | **Omitted** | Depends entirely on the multi-environment mode above; nothing to summarize without it. |
| Pre-generation count validation | **Included** | General-purpose sanity check (does an adapter's own result meet an expected minimum), ports independent of any WF-specific source. |

### Constraints

- **Reuse `sbom.py`'s CycloneDX renderer and purl discipline** — no second, divergent CycloneDX
  serializer.
- **Reuse `feeds.py`'s cache/staleness/provenance substrate** where an adapter's own fetch
  behavior fits that shape (a gist or Artifactory-JSON adapter plausibly does; an ad-hoc manifest
  parse does not need caching at all).
- **This eligibility vocabulary and `models.py`'s `Status` enum stay separate.** They answer
  different questions (estate-wide "may this exist" vs. project-scoped "did the scan pass") and
  must not be collapsed into one enum just because both live in Warden.

### Non-goals

- **Not real-time approval** — batch inventory, not a gating API (source dream's own framing,
  carried over unchanged).
- **Not vulnerability/CVE correlation** — Warden's existing `vuln.py`/CISA-KEV axis is the
  separate, already-shipped mechanism for that; this Dream's eligibility question is orthogonal.
- **Not license compliance analysis** — Warden's existing `license.py` axis already owns this for
  the narrower per-project question; this Dream's CycloneDX output can carry license fields if a
  source provides them, but computing compliance from them is out of scope here.
- **Not deciding which specific evidence sources this deployment needs** (a WF-equivalent gist,
  an internal SBOM registry, Artifactory telemetry) — that's a Spec-time question once a real
  target environment is named, not something this Dream should presuppose.

### Kinships

[[pyforge-warden]] (the estate this extends — `sbom.py`/`feeds.py`/`mapping.py`/`inventory.py` are
all direct prior art) · [[pyforge-doctor]] (per the source dream's own Kinships, Doctor would
validate this pipeline's output health, mirroring its existing role validating other stations'
verdict artifacts)

### Realization log

- **2026-08-14** — Dream captured while porting a sibling org's dream catalog for PyForge fit.
  Grounded directly against `pyforge-warden`'s existing modules (`sbom.py`, `feeds.py`,
  `mapping.py`, `inventory.py`, `discovery.py`) rather than assumed from the source dream's own
  framing — found closer structural overlap than expected (`inventory.py`'s `Component` identity
  is nearly the Dream's `PackageIdentity` already) but confirmed the union-eligibility computation
  and external-source adapter registry are genuinely new. No specific already-bitten incident
  motivates this one (unlike [[bmad-switch-scope-enforcement]]); captured because the gap is real
  and the existing infrastructure fit is unusually clean, not because of a documented pain point.
- **2026-09-09** — Fleet readiness pass (operator-approved batch, `fleet-readiness-decision-batch-2026-09-09.md`
  row warden-B8). Stories 7.1–7.3 `done`; the three genuinely-new pieces this Dream named
  all exist as real modules — `SourceContract` + registry (`sources.py`), the union with
  `ProvenanceEntry` trails and the separate `eligible-union`/`observed-in-use`/
  `flagged-for-review` vocabulary (`eligibility.py`), and CycloneDX output through the
  existing renderer (`eligibility_sbom.py`). **The Constraint that this vocabulary stay
  separate from `models.py`'s `Status` rungs HELD** — verified by reading, not assumed.
  Gap: no CLI verb reaches any of it (`cli.py` contains no `eligib*` string), so the Spec's
  Success signal — "one CLI question, one CycloneDX answer" — cannot be exercised; Spec
  moved `ready` → `in-progress`. The Spec's one open question (required-authority policy)
  is **answered in code** — `eligibility.py:113-121` defaults to unanimous consensus over
  every source present in the evidence — with the config surface deliberately deferred
  (`eligibility.py:128-131`); the deferral is accepted and recorded as a named residual,
  and the config story is minted only together with the missing CLI front door, since a
  settable policy no CLI can set is unreachable. This Dream stays `specified`.

## 2026-10-26 — Dream — PyForge Warden: Compliance Gates (folded from pyforge-warden-compliance-gates)

*Folded 2026-10-26 under spec-one-chain-per-station CAP-11 (Story 23.1). The body below is `docs/dreams/pyforge-warden-compliance-gates.md`, verbatim, with its headings demoted one level and its 2026-09-17 fold banner left out; the file moved to `archive/docs/dreams/pyforge-warden-compliance-gates.md`.*

> **Superseded.** This Dream's six-item "Realization" list maps 1:1 onto capabilities
> [`docs/dreams/pyforge-warden.md`](pyforge-warden.md) (status: realized) already fully
> governs via `spec-pyforge-warden` (`status: shipped`, 31/31 stories merged via PR #110) —
> and Warden's entire shipped product already **is** "a pluggable multi-axis Python
> dependency compliance gate," verbatim from that Spec's own opening line. Multi-axis
> scanning (hygiene/security/license/currency), the never-false-green verdict lattice,
> fine-grained policy, baseline & grandfathering, the versioned `ComplianceReport` contract,
> and the fix-PR actuator are all shipped capabilities (CAP-1, CAP-4, CAP-5, CAP-6/9, CAP-7,
> CAP-12) with named stories (1.1, 1.3, 1.5, 3.1, 6.1, 6.2, 6.3, 6.4, 6.7, 6.8, 6.9). Created
> 2026-08-02 in a bulk commit later found to contain fabricated content elsewhere in the
> same commit; retired same day rather than spec'd as new work. See
> `spec-pyforge-warden-compliance-gates` for the retirement record.

## PyForge Warden — Compliance Gates

### Vision

**Warden** is a pluggable multi-axis Python dependency compliance gate — scanning manifests for security, license compliance, hygiene, and currency issues; aggregating findings; and enforcing policy with fine-grained controls (baseline, grandfathering, flag-activated gates).

**The ask**: Build a compliance engine that makes every decision verifiable, auditable, and configurable — giving operators both security confidence and operational flexibility.

### Problem

- **Compliance is multi-axis.** Security CVEs, license violations, hygiene issues (unmaintained deps, duplicates), currency (outdated versions). One tool only catches security; the operator misses license risks.
- **Violations are discovered late.** Package lands in the factory; downstream discovers the license violation. Rollback required; time lost.
- **Scanning tools conflict.** osv-scanner says "safe"; deptry flags hygiene issues; license checker complains about GPL. Operator doesn't know which to trust.
- **Policy is rigid.** Either blocks all CVEs or allows all. No nuance: "block critical; warn on medium; accept old-but-known".
- **Enforcement is scattered.** One team manually reviews security; another checks licenses. No unified gate.

### Realization

**Warden** delivers:

1. **Multi-axis Scanning** — Hygiene (deptry), Security (osv-scanner + CISA-KEV + EPSS), License, Currency (version age). One verdict aggregates all axes.

2. **Verdict Never False-Greens** — If any axis fails, verdict fails. Aggregation is pessimistic: FAIL + PASS + WARN = FAIL. No hiding behind "mostly safe."

3. **Fine-grained Policy** — Operators define: "block all CRITICAL", "warn on HIGH published ≤30 days ago", "accept numpy<=2.0 (v0 compat)". No binary on/off.

4. **Baseline & Grandfathering** — First scan establishes baseline (current state). New violations must be fixed. Old violations can be waived with expiry date.

5. **ComplianceReport Contract** — Versioned schema with all findings, verdict, policy applied, timestamp, approver. Machines can parse; humans can audit.

6. **Fix-PR Actuator** — For violations with known fixes (bump version, add license, remove duplicate), Warden auto-creates a PR. Operator reviews; bot merges if tests pass.

### Success Criteria

- ✅ **Completeness**: 4+ axes (security, license, hygiene, currency) with no false-greens
- ✅ **Accuracy**: 95%+ match with upstream tools (osv-scanner, deptry); auditable divergences documented
- ✅ **Policy**: Operators define 30+ rules; policy changes apply to in-flight scans
- ✅ **Auditability**: Every verdict includes: findings, policy applied, baseline comparison, approver
- ✅ **Speed**: Scan 1000-dep manifest <10 sec; 100-manifest fleet <5 min
- ✅ **Safety**: Zero false-greens over 1000+ audits; finding codes stable and registered

### Acceptance

Warden is done when:
1. All 4 axes (security, license, hygiene, currency) implemented and passing tests
2. Verdict never false-greens: 100+ test cases verifying aggregation logic
3. Policy system deployed: operators define 30+ rules; policy changes auto-apply
4. Baseline & grandfathering proven: baseline-set tests that old violations are waived, new ones flagged
5. Fix-PR actuator tested: auto-PRs created for 80%+ of fixable violations; 90%+ merge cleanly
6. Audit trail complete: every verdict loggable, queryable, and auditable by security team

## 2026-12-07 — Warden's converted history passes v7's rules

- **2026-12-07 (warden's converted history passes v7's rules) — Ruled for the estate; planned for warden; held:**
  steward's entry of this date, "The operator answers what the plan of the move to BMAD v7 left open"
  (`docs/dreams/pyforge-steward.md`), records the operator's rulings (s) to (bf) on the plan of the move from BMAD
  6.12.4 to v7.2.0. Warden had no lane in that plan: steward's Stories 165.6 and 165.11 carry warden's readers,
  and no capability of `spec-pyforge-warden` moves. This entry is warden's own chain entry for the one part of
  those rulings that is new work in warden's store, the rewrite of its converted history. It plans. It changes no
  code, no capability text, no story spec and no ledger status.
  **Ruled**, by the labels the operator picked, as steward's entry records them:
  operator ruling 2026-12-07 (am): 'Judge everything by v7 rules', on how converted `done` plans are judged;
  operator ruling 2026-12-07 (an): 'Rewrite until clean', on how findings on converted history clear;
  operator ruling 2026-12-07 (au): 'After the merge; gates flip when clean (Recommended)', on when the rewrite
  runs and when `ticket-trace` and `spec-lint` start failing a pull request;
  operator ruling 2026-12-07 (bf): 'Confirm all seven (Recommended)', which confirms seven texts as written, this
  one among them: "The history rewrite runs station by station through the v7 dispatch, as its own Epics on main."
  (am) and (an) went against the session's recommendation. They stand as ruled.
  **What the rulings change for warden (this plan's reading, not the operator's words):** after the move warden's
  capability lines are the requirement lines of its initiative ticket, and its story specs are plans (steward's
  Stories 164.3 and 164.4). By (am) and (an) no converted line or plan is exempt and none is baselined: each is
  rewritten until v7's two checkers, `spec_lint.py` and `tickets.py trace`, report nothing on warden's
  initiative. By (au) and (bf) the rewrite is no part of the execution pull request. It runs after that merge, on
  `main`, through the v7 dispatch, as an Epic of warden's own. The move merges with doctor's sources `spec-lint`
  and `ticket-trace` advisory and their findings counted (doctor's Story 83.11), and each source starts failing a
  pull request in a Story of doctor's Epic 84, which waits on every station's rewrite Stories.
  **Found** (read in this tree at `0c3827120e` on 2026-12-07; each count is taken again when its Story is built):
  - `spec-pyforge-warden` holds 29 capability lines under `## Capabilities`, `CAP-1` to `CAP-29`. Each names a
    Spec after `←`: 19 name `spec-pyforge-warden` itself and 10 name one of three absorbed Specs, each with that
    Spec's own number.
  - `epics.md` holds 37 Epics and 101 Stories before this entry's Epic, and 101 story-spec files stand under
    `planning-artifacts/specs/`. The ledger reads every one of the 101 Stories `done`. Eight Epic headings name a
    capability of another Spec.
  - Warden is the station the rehearsals converted (2026-12-06 and 2026-12-07, on disposable clones; the reports
    are on the operator's machine, not in this repository). The conversion made 37 epics, 101 entries and 101
    plans, every one `done`; 55 of the plans have no `baseline_revision`. After the fold and the repair the
    ticket declares 69 ids: the 29 capability ids and `R1` to `R40`, which the conversion derived from the PRD.
  - The linter there: 208 findings in 10 files (115 `ears-missing-pattern`, 79 `ste-sentence-length`, 14
    `ste-vague-qualifier`). 121 sit on the ticket's own file and touch every one of its 69 requirement lines: 58
    on the 29 capability lines and 63 on the 40 derived from the PRD. 74 sit in the PRD beside the ticket, and 13
    in eight other documents, 6 of them in archive copies. The linter reads a requirement line as one clause: it
    asks for one `shall`, at most 25 words, no vague qualifier and no actorless passive. It skips a file whose
    status is `done` or `dropped`, a plan and a memlog, so it read none of the 37 epic files.
  - The trace there: 52 of the 69 ids covered and 17 not (`CAP-1`, `CAP-3` to `CAP-7`, `CAP-9` to `CAP-11`,
    `CAP-13` to `CAP-15` and `CAP-18` to `CAP-22`), no cover that names an undeclared id, no cover that differs
    between an epic's two places, 30 of 37 epics clean, and 25 of 101 plans that do not name an id their entry
    covers (52 ids). The prefixed form gives the same result once every place that carries an id agrees.
  - A bare number in an old plan is not always warden's own: 45 bare tokens are an absorbed Spec's old numbers,
    36 of them in the six plans of Epic 12. `trace` reports the same whether they are rewritten or left.
  **For warden:** this entry binds `spec-pyforge-steward:CAP-200` (converted history is rewritten until it passes
  v7's rules; minted in steward's lane of the same change; realized here, with no capability minted or amended on
  `spec-pyforge-warden` and no decision line on its memlog) and decomposes as Epic 39, two Stories, each minted
  `blocked` with no story spec: 39.1, warden's requirement lines pass spec lint, each changed through
  `bmad-agent-po`; and 39.2, warden's plans and entries pass the ticket trace.
  **Constraints:** each Story is held until the execution pull request has merged and the operator releases it,
  and an agent never flips the key. A requirement line changes only through `bmad-agent-po`, which records the
  decision in the ticket's `.memlog.md` first (operator ruling 2026-12-06 (n): 'Through bmad-agent-po
  (Recommended)'). A rewritten line keeps its id. By operator ruling 2026-12-07 (be): 'Prefix every Spec'
  warden's ids carry a prefix; `WARDEN` is this plan's proposal until the operator reviews the prefixes, and
  their one home is steward's Story 164.4. A rewrite Story edits no dated Dream entry and no archive copy. Each
  Story takes its counts again when it is built, and `bmad-agent-po` splits it into batches after the move when
  one build cannot hold it. No flag (chores). Nothing is written to B.
  **Not this entry's:** the other rulings of that day that reach warden's files are planned in steward's lane,
  since warden has none: warden's tests, skill and persona (steward's Stories 165.6 and 165.11), the move of every
  skill to a real folder under `.agents/skills/` (steward's Story 164.9, by (x), (aa) and (bd)), and each live
  citation of a capability taking its prefixed id (steward's Story 165.13, by (aj) and (be)).
  **Stays open:**
  - Which lint findings count. 87 of the 208 findings sit outside the ticket's own file. Which files doctor's
    `spec-lint` source reads is doctor's to state. Story 39.1 rewrites a line of a live document, edits no
    archive copy, and stops if the count cannot reach zero that way.
  - The 55 plans with no `baseline_revision`. Neither checker reads the field, so no Story of Epic 39 judges it.
    Which check judges it under (am) is not placed.
  - How an Epic that realizes another initiative's capability is covered. `trace` reports another initiative's
    prefixed id in a cover as dangling (the prefix rehearsal of 2026-12-07). Story 39.2 keeps such an id in the
    Epic's text and stops and asks if steward's Story 164.4 rules another form.
  - Whether a dispatched session can drive `bmad-agent-po`. No rehearsal ran an LLM-driven skill.
  Owner `spec-pyforge-warden`.

## 2026-12-24 — Warden's TEA advisory runs the skill, by the operator's ruling

Warden's optional scanner `tea-test-review` (WARDEN-CAP-23) runs a command of that name from TEA's command-line package. On 2026-12-24 the operator ruled that package out of the estate's lock, with every other bmad package that only the channel SelfExplainML holds (the steward Dream's entry of that date); the command had failed since 2026-12-11, when TEA's skills moved to `v4.10.3` and the conda package stayed at 1.27.2. The scanner is off by default. Enabled with the command absent, it runs nothing and adds no note to the scan's report (only `warden scan --self-check` names the missing command), and a project with no `[modules.tea]` table exits 2, as it did before. So nothing fails, but with no command the advisory cannot run at all.

Asked on 2026-12-24 what should happen to the advisory, with three options (retire it; run it through the skill; leave the gap recorded), the operator chose: "Run it through the skill".

So the scanner, when the operator enables it, runs the skill `bmad-tea-test-review`, as the `tea-test-review` review lens now does, and never the removed command. A skill is run by a harness session, and no harness session starts without the operator's explicit ask: the scanner stays off by default, starts nothing unless the operator has both enabled it and named the runner, and fails open as it does today. It never runs in the default bundle or in the estate's own tests.

Owner `spec-pyforge-warden` (Epic 40; WARDEN-REQ-51; WARDEN-CAP-23 stands as written).

## 2026-12-24 — The TEA advisory gets its flag

Warden Story 40.1 gave an operator something new to reach at run time: a setting, `WARDEN_TEA_REVIEW_RUNNER`, that names a command which starts a coding-agent session. The flag rule (FTFLAG-CAP-1) asks such a Story for a `flag:` block, and Story 40.1 has none. The lead first read it as a check, which the rule exempts. The independent review of doctor Story 89.2 refused that reading on this date, for two reasons: the advisory never moves the verdict, so it is no check that judges, and opengrep, warden's other scanner that only informs, sits behind `pyforge.warden.sast_opengrep`.

So the advisory goes behind a flag of the one tree, `pyforge.warden.tea_test_review`, off by default. While it is off, an operator who has enabled the scanner and named a runner gets no session, and the report says that the flag is off. This is the lead's reading of the standing rule, not a new ruling of the operator; "Run it through the skill" stands.

Owner `spec-pyforge-warden` (Epic 40; WARDEN-REQ-52; WARDEN-CAP-23, whose line now names the flag).
