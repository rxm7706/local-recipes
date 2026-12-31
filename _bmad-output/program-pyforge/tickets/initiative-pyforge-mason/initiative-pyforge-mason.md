---
type: initiative
title: "pyforge-mason"
parent: program-pyforge
sources: [_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/prd-pyforge-mason-2026-07-25/prd-pyforge-mason-2026-07-25.md, ../../../../../../archive/docs/dreams/packaging-factory.md, ../../briefs/brief-pyforge-mason-2026-07-25/brief.md, ../../briefs/brief-pyforge-mason-2026-07-25/addendum.md, ../../prds/prd-pyforge-mason-2026-07-25/review-adversarial.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/architecture-pyforge-mason-2026-07-25/architecture-pyforge-mason-2026-07-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/glossary.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/contract.md, ../../prds/prd-pyforge-mason-2026-07-25/prd.md, ../../architecture/architecture-pyforge-mason-2026-07-25/ARCHITECTURE-SPINE.md, ../../epics.md, ../../../../../../archive/_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-packaging-factory/SPEC.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/campaign-state.yaml, _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/capabilities-pyforge-mason/capabilities-pyforge-mason.md]
after: []
status: in-progress
risk: low
surface:
  pyforge-mason: [src/shared/packages/pyforge-mason/**, scripts/failure_catalog_check.py, .agents/skills/conda-forge-expert/**, .agents/scripts/conda-forge-expert/**, .agents/mcp/conda_forge_server.py, .agents/skills/mason-*/**, scripts/cfe_rebuild_guard_check.py]
owner-dream:
  pyforge-mason: docs/dreams/pyforge-mason.md
covers-dreams:
  pyforge-mason: [docs/dreams/pyforge-mason.md, archive/docs/dreams/packaging-factory.md, archive/docs/dreams/conda-forge-expert-rebuild.md, archive/docs/dreams/copilot-cli-packaging.md, archive/docs/dreams/db-gpt-packaging.md, archive/docs/dreams/django-accelerator-framework.md, archive/docs/dreams/fleet-stewardship.md, archive/docs/dreams/machine-checked-recipe-knowledge.md, archive/docs/dreams/miniforge-installer.md, archive/docs/dreams/pixi-container-image.md, archive/docs/dreams/presenton-pixi-image.md, archive/docs/dreams/pyforge-mason-recipe-validator.md, archive/docs/dreams/reusable-cicd-workflows.md]
---

# pyforge-mason

## Description

It's 11pm in a SCIF. The board deck is due at 8am. Microsoft Copilot is on the other side of the air gap. Today she builds it by hand. Tomorrow Presenton builds it for her.

## Outcome

It's 11pm in a SCIF.

## Requirements

- MASON-REQ-1 (FR-1): Mason shall invoke CFE only through `pyforge.mason.cfe`. ← MASON-CAP-1
- MASON-REQ-2 (FR-2): Mason shall resolve the CFE root through an ordered chain of flag, environment variable and upward walk, the first match winning. ← MASON-CAP-1
- MASON-REQ-3 (FR-3): Mason shall select the interpreter that runs CFE scripts in the order flag, environment variable, `sys.executable`. ← MASON-CAP-1
- MASON-REQ-4 (FR-4): Mason shall return every CFE invocation as a structured result carrying the return code, stdout, stderr and any parsed JSON body. ← MASON-CAP-1
- MASON-REQ-5 (FR-5): WHEN the CFE root is unresolvable, `mason recipe` shall exit non-zero naming the four resolution steps while `mason package` and `mason environment` run unaffected. ← MASON-CAP-1
- MASON-REQ-6 (FR-6): Mason shall neither read, hold nor forward CFE's credential environment, leaving credentials to the inherited process environment. ← MASON-CAP-1
- MASON-REQ-7 (FR-7): `mason recipe new` shall generate a v1 `recipe.yaml` at a user-specified path from a PyPI, GitHub, CRAN or npm upstream source. ← MASON-CAP-2
- MASON-REQ-8 (FR-8): `mason recipe validate` shall exit non-zero on any CFE validation failure and render CFE's finding identifiers verbatim. ← MASON-CAP-2
- MASON-REQ-9 (FR-9): `mason recipe build` shall build a recipe on the host platform natively by default, with a Docker build only behind an explicit flag. ← MASON-CAP-2
- MASON-REQ-10 (FR-10): `mason recipe diagnose` shall give a failed build's cause and proposed fix from CFE's analyzer, and say so when CFE finds none. ← MASON-CAP-2
- MASON-REQ-11 (FR-11): `mason recipe optimize` shall give recipe-quality findings with CFE's check codes preserved verbatim. ← MASON-CAP-2
- MASON-REQ-12 (FR-12): `mason recipe scan` shall scan a recipe's dependency set for vulnerabilities through CFE, applying no severity policy of its own. ← MASON-CAP-2
- MASON-REQ-13 (FR-13): `mason recipe submit` shall open a staged-recipes pull request only on an explicit confirming flag, planning a dry run by default, and return a ship receipt. ← MASON-CAP-2
- MASON-REQ-14 (FR-14): `mason recipe update` shall update an existing recipe to a newer upstream version, showing the computed plan instead of writing under `--dry-run`. ← MASON-CAP-2
- MASON-REQ-15 (FR-15): `mason package build` shall build a wheel, an sdist and a `.conda` artifact from a project, report their paths and upload nothing. ← MASON-CAP-3
- MASON-REQ-16 (FR-16): `mason package ship` shall ship built artifacts to the `pypi`, `pypi-test`, `conda-forge` and `channel:<name>` targets, rejecting any other target and listing the valid set. ← MASON-CAP-3
- MASON-REQ-17 (FR-17): Mason shall report each ship target as `terminal` or `pending`, never reporting a queued conda-forge pull request as success. ← MASON-CAP-3
- MASON-REQ-18 (FR-18): Mason shall attempt each ship target independently, so one target's failure never blocks the others, and skip an already-terminal target on retry. ← MASON-CAP-3
- MASON-REQ-19 (FR-19): `mason package ship` shall plan and print without uploading unless a confirming flag is given, naming every target, artifact and destination. ← MASON-CAP-3
- MASON-REQ-20 (FR-20): Mason shall read upload credentials from the environment, detect a missing one before any build, and never write one to disk or a receipt. ← MASON-CAP-3
- MASON-REQ-21 (FR-21): `--target` shall accept `library`, the v1 default, and reject any other value with a message naming `library` as the v1 set. ← MASON-CAP-3
- MASON-REQ-22 (FR-22): Mason shall abort a ship before any upload, showing both values, when the wheel version and the conda package version disagree. ← MASON-CAP-3
- MASON-REQ-23 (FR-23): Mason shall ship to `conda-forge` only from a recipe in a CFE-co-located repository, failing that target alone when either precondition is unmet. ← MASON-CAP-3
- MASON-REQ-24 (FR-24): Mason shall ship Mason itself, publishing to `pypi-test` first and to `pypi` only after that rehearsal passes. ← MASON-CAP-3
- MASON-REQ-25 (FR-25): `mason environment lock` shall produce a lockfile from a project's dependency manifests by delegating solving to an engine, implementing no resolution itself. ← MASON-CAP-4
- MASON-REQ-26 (FR-26): Mason shall discover a project's `pyproject.toml`, `environment.yml`, `requirements*.txt` and `pixi.toml` manifests, list them before solving, and let explicit paths override discovery. ← MASON-CAP-4
- MASON-REQ-27 (FR-27): `mason environment lock` shall accept a repeatable `--platform` flag and report the engine's default platforms when none is given. ← MASON-CAP-4
- MASON-REQ-28 (FR-28): `mason environment check` shall exit non-zero when a lockfile is stale relative to its manifests, and emit JSON under `--format json`. ← MASON-CAP-4
- MASON-REQ-29 (FR-29): Mason shall name the engine that produced a lock and its version in output, and in the lockfile's provenance where the format allows. ← MASON-CAP-4
- MASON-REQ-30 (FR-30): Mason shall print a noun's verbs and exit non-zero when `mason <noun>` has no verb, except for `mason package --ship`. ← MASON-CAP-5
- MASON-REQ-31 (FR-31): Mason shall accept `--format text` and `--format json` on every command, writing exactly one JSON document or nothing to stdout under `json`. ← MASON-CAP-5
- MASON-REQ-32 (FR-32): Mason shall exit `0` on success, `1` on failure, `2` on a usage error, `3` when CFE is unavailable and `130` when interrupted. ← MASON-CAP-5
- MASON-REQ-33 (FR-33): Mason shall report every anticipated failure as a typed error with a stable identifier and an actionable message, never as a raw traceback. ← MASON-CAP-5
- MASON-REQ-34 (FR-34): `mason self-check` shall report Mason's version, the CFE root and its resolution step, the interpreter and each engine, exiting `0` when non-CFE verbs work. ← MASON-CAP-5
- MASON-REQ-35 (FR-35): Mason shall accept `--cfe-root`, `--cfe-python`, `--cfe-timeout`, `--format`, `--verbose` and `--quiet` on every command, requiring none. ← MASON-CAP-5
- MASON-REQ-36 (FR-36): The Mason package shall live at `src/shared/packages/pyforge-mason/` with a `[package]` table, no `[workspace]` table and a PEP-420 namespace package. ← MASON-CAP-6
- MASON-REQ-37 (FR-37): One `pyproject.toml` shall drive both a `.conda` build through `pixi-build-python` and a wheel plus sdist build through `python -m build`. ← MASON-CAP-6
- MASON-REQ-38 (FR-38): The `mason` console entry point shall run `pyforge.mason.cli:main` and report the installed distribution version under `--version`. ← MASON-CAP-6
- MASON-REQ-39 (FR-39): The root workspace shall carry a path dependency to the member in `[feature.pyforge-mason.dependencies]` and a `pyforge-mason` environment with `no-default-feature`. ← MASON-CAP-6
- MASON-REQ-40 (FR-40): Mason shall provision its engines as conda run-dependencies with version ranges that in-code constants mirror under a meta-test, fetching nothing at runtime. ← MASON-CAP-6
- MASON-REQ-41 (FR-41): The Mason wheel shall list only the dependencies that `pyforge.mason` imports, with no CLI framework and any sibling-package dependency an optional extra. ← MASON-CAP-6
- MASON-REQ-42 (FR-42): A meta-test, proven by planted violations, shall assert that `pyforge/mason/` holds no CFE gotcha identifier, policy constant, pin table or recipe-format field default. ← MASON-CAP-7
- MASON-REQ-43 (FR-43): A meta-test shall assert that no module outside `pyforge/mason/cfe.py` references a CFE path or script name. ← MASON-CAP-7
- MASON-REQ-44 (FR-44): A meta-test shall run every `mason package` and `mason environment` verb with the CFE root unresolvable, allowing exactly one named exception, the `conda-forge` ship target. ← MASON-CAP-7
- MASON-REQ-45 (FR-45): Mason's implementation commits shall leave CFE's skill, scripts and server file unchanged, except the closing Rule-2 retrospective's one commit. *(retired)* ← MASON-CAP-7
- MASON-REQ-46 (FR-46): A delegation-fidelity test shall match Mason's result for a representative recipe operation against the direct CFE result, skipping when no CFE root resolves. ← MASON-CAP-7
- MASON-REQ-47 (FR-47): The effort shall close with a Rule-2 retrospective that lands edits to the conda-forge-expert skill and a dated `CHANGELOG.md` entry with a semver bump. ← MASON-CAP-7
- MASON-REQ-48 (FR-48): Mason shall expose each runtime knob as a flag and an environment variable, resolved flag, environment, default, with no configuration file. ← MASON-CAP-5, MASON-CAP-1, MASON-CAP-36
- MASON-REQ-49 (FR-49): Mason shall log through `logging` to stderr only and stream long operations' child stderr to the user's stderr, leaving stdout to the result. ← MASON-CAP-5, MASON-CAP-2
- MASON-REQ-50 (FR-50): The `pypi-test` target shall upload to TestPyPI through the code path of `pypi`, so a user can rehearse the irreversible `pypi` publish. ← MASON-CAP-3
- MASON-REQ-51 (FR-51): Mason shall give an agent six skills: the station skill `pyforge-mason`, two craft skills, two campaign skills and `conda-forge-expert`, the recipe skill. ← MASON-CAP-29
- MASON-REQ-52 (FR-52): Every pixi dependency spec in the workspace shall be a floor, holding no environment below the pixi the rest of the workspace resolves. ← MASON-CAP-30
- MASON-REQ-53 (FR-53): Mason shall package `git-pkgs`, `forge`, `gitgres`, `opengrep` and `pptxgenjs-plus-jsx` as local conda recipes that each build green on linux-64. ← MASON-CAP-31
- MASON-REQ-54 (FR-54): CFE's validation shall refuse a `recipe.yaml` carrying a converter's leaked Python object, keeping the recipe corpus free of one. ← MASON-CAP-32
- MASON-REQ-55 (FR-55): CFE shall ask instead of guessing at six generator guess points, refuse a mismatched copyleft licence and keep a negative corpus proving each check. ← MASON-CAP-33
- MASON-REQ-56 (FR-56): The CFE host-gate tests shall give the same verdict whichever mirror or tool environment variables a developer's shell exports. ← MASON-CAP-34
- MASON-REQ-57 (FR-57): Every feedstock `rxm7706` can modify shall have a local recipe at its published version, refreshed by one story per track against a live-counted scope. ← MASON-CAP-35
- MASON-REQ-58 (FR-58): `mason recipe build factory/recipes/<r>` shall build a factory-island recipe with the native build. ← MASON-CAP-36
- MASON-REQ-59 (FR-59): Mason's build-engine hook, air-gap distribution registry and boot re-index shall each hold their contract. ← MASON-CAP-37
- MASON-REQ-60 (FR-60): Mason's suite shall fail when the CLI paths, environment variables, exit codes, error identifiers or MCP names differ between the code and `contract.md`. ← MASON-CAP-5
- MASON-REQ-61 (FR-61): Mason's suite shall split into a package half that reads only the package and a live-tree half that holds every repository-reading module. ← MASON-CAP-7, spec-pyforge-steward:STEWRD-CAP-175
- MASON-REQ-62 (FR-62): Mason's adapters shall pass a wrapped script only options it declares, and name only scripts that exist at the resolved CFE root. ← MASON-CAP-7
- MASON-REQ-63 (FR-63): Every git-tracked Containerfile shall follow the estate's one pixi base-layer convention, with pinned `FROM` tags and no credential-shaped `ENV` key. ← MASON-CAP-27
- MASON-REQ-64 (FR-64): The four recipe build workflows shall diff the changed-recipe set from the full remote-tracking ref `refs/remotes/origin/<base>`. ← MASON-CAP-28
- MASON-REQ-65 (FR-65): Mason shall keep the conda-forge-expert skill's body within the size the skill standard advises, with every rule in a file the body names. ← MASON-CAP-38
- MASON-CAP-1: A single module shall be the entire boundary between Mason and the packaging machinery it wraps, so the wrap decision is enforceable rather than aspirational.
- MASON-CAP-2: A user shall carry a package through the whole conda-forge recipe lifecycle, from generate to update, through Mason's verbs, with all packaging judgement delegated.
- MASON-CAP-3: Mason shall build a library's artifacts and ship them to PyPI, a conda channel and conda-forge, with a receipt telling done from queued.
- MASON-CAP-4: Mason shall let a user resolve a project's mixed conda and pip dependency sets into one lockfile and check in CI whether it is stale.
- MASON-CAP-5: Mason shall present one coherent public surface: a noun-verb command tree, human and machine output, a stable exit-code contract, structured errors and truthful self-diagnosis.
- MASON-CAP-6: Mason shall ship the way its siblings ship, so the capability leaves the repository it was invented in.
- MASON-CAP-7: Tests shall verify, not documentation assert, that Mason wraps the packaging capability and never forks it, and the effort closes by improving the wrapped skill.
- MASON-CAP-8: The image shall render decks using a bundled, air-gap-buildable Chromium, with zero reachable public CDN at build or runtime (retired, never built).
- MASON-CAP-9: The image shall render AI-generated slide content into an editable `.pptx` with a real `docProps/thumbnail.jpeg`, using clean-room components (retired, never built).
- MASON-CAP-10: The deployed app shall select among three OpenAI-compatible LLM tiers purely via one env-var contract (retired, never built).
- MASON-CAP-11: The five confirmed recipes shall assemble into one pixi-locked, reproducibly-buildable OCI image with SBOM generation and signed attestation (retired, never built).
- MASON-CAP-12: The image shall deploy via a standard Helm chart on OpenShift with Restricted-SCC-compatible defaults and a versioned `/metrics` schema artifact (retired, never built).
- MASON-CAP-13: Recipe-maintainers shall get a weekly, non-build-blocking drift-detection harness comparing current upstream Presenton against the Fixture Set 1 baseline (retired, never built).
- MASON-CAP-14: `skf-analyze-source` shall run against the live skill before any brief, to confirm the Dream's hypothesized seams and produce the authoritative slice map (retired, campaign closed).
- MASON-CAP-15: The recipe-generation slice shall be compiled as a Skill-Forge-authored replacement and parallel-validated while the live original stays authoritative (retired, campaign closed).
- MASON-CAP-16: A repo detector, `scripts/cfe_rebuild_guard_check.py`, shall make parallel-run's silent divergence and a never-arriving cutover structurally impossible (retired, campaign closed).
- MASON-CAP-17: `skf-campaign`'s file-based state shall track the multi-slice sequence with resume, so the effort is interruptible, resumable and auditable (retired, campaign closed).
- MASON-CAP-18: Every `recipes/<name>/` shall be a faithful, buildable mirror, edited first, built locally, then pushed.
- MASON-CAP-19: Every local recipe shall carry the `cfe-*` block, stripped on push.
- MASON-CAP-20: Refresh, platform expansion and failure remediation shall run as parameterized waves.
- MASON-CAP-21: `failure-catalog.yaml` shall derive from SKILL.md gotchas with greppable signatures and `enforced_by:` pointers.
- MASON-CAP-22: Every non-null pointer shall resolve against the live check surface, so catalog-to-SKILL.md drift fails CI.
- MASON-CAP-23: conda-forge-expert shall run the autonomous recipe lifecycle loop that its SKILL.md specifies.
- MASON-CAP-24: `conda_forge_atlas.db` shall answer what to work on, whether it is safe, and what depends on it.
- MASON-CAP-25: `conda_forge_server.py` shall expose recipe-authoring, atlas and scanning tools to agent sessions.
- MASON-CAP-26: Every conda-forge effort shall end with a Rule-2 retro that lands skill edits plus a CHANGELOG semver entry.
- MASON-CAP-27: Every estate Containerfile shall follow one pixi base-layer convention.
- MASON-CAP-28: The four recipe build workflows shall diff from `refs/remotes/origin/${{ github.base_ref }}`, never the short `origin/<base>` that a pushed tag shadows.
- MASON-CAP-29: Mason's skill tier shall be six skills: the station skill `pyforge-mason`, two craft skills, two campaign skills and `conda-forge-expert`, still the recipe skill.
- MASON-CAP-30: Every pixi dependency spec in the workspace shall be a floor with no upper bound, so pixi is never capped.
- MASON-CAP-31: Mason shall package the five tools of the 2026-09-28 intake triage as local v1 `recipe.yaml` recipes, each ending at a green local linux-64 build.
- MASON-CAP-32: Twelve recipes shall lose conda-recipe-manager's leaked sentinel key, and CFE's validation refuses the next one.
- MASON-CAP-33: Mason shall take the three things `OT-FT-CDO/auto-recipe` had that Mason and CFE lacked, and auto-recipe retires.
- MASON-CAP-34: The tests of the credential host gate shall stop depending on the shell that runs them.
- MASON-CAP-35: Two tracks shall bring every recipe in scope to its feedstock's published version through `conda-forge-expert`, each ending in a recorded local end state.
- MASON-CAP-36: `mason recipe build` shall build a factory-island recipe, named `factory/recipes/<r>` or `./factory/recipes/<r>`, natively from either root.
- MASON-CAP-37: Three modules of the package shall extend Mason without adding a verb: the build-engine hook, the air-gap contract and the boot re-index.
- MASON-CAP-38: Mason shall keep the conda-forge-expert skill's body within the size the skill standard advises, with every rule in a file the body names.
- MASON-CAP-39: Mason shall drop the finished checks of its commit history against the conda-forge-expert surface and keep its seam tests.

## Constraints

- **The central decision — wrap by capability, not by product.** Mason **wraps** the packaging machinery by subprocess for all recipe operations and **builds** natively for `package` and `environment`. The boundary is drawn by *capability*. Pure porcelain was rejected because two of the three charter verb families have **nothing to wrap** — no wheel build, no upload path and no lock orchestration exists anywhere in the wrapped machinery's 41,410 lines, so a pure wrapper is not a smaller Mason but a Mason missing its reason to exist. Extraction/reimplementation was rejected on three independently sufficient grounds: **governance makes a fork structurally adversarial** (Rule 1 makes the skill authoritative over any conflicting story, and Rule 2 mandates that every conda-forge effort *edits the skill* — so a fork is continuously invalidated by the loop that governs the domain); **the in-repo precedent failed** (a sibling project rebuilt ~29,000 lines across 32 merged stories and the 8,902-line original is still the live runtime — nothing routes to the rebuild); and **it forks the moat**, converting 106 gotchas and 10 constraints from an appreciating asset into a depreciating one. The accepted cost, paid deliberately: **Mason is not standalone** — `mason recipe` requires a discoverable installation and is inert without one.
- **Knowledge-free core.** No module in Mason may contain a conda-forge gotcha identifier, policy constant, pin table, recipe-format field default, or selector/platform rule. Recipe semantics enter Mason only as opaque data through the port. Enforced by a meta-test with an explicit deny-list — because this repository has already proven that intent alone does not prevent the failure.
- **The port is the sole caller.** One module may name a wrapped script, hold its path, or spawn its process; every script used is declared once in a module-level table there, and a use-case calls a named adapter function rather than passing a script name. *(Amended 2026-08-10: AD-3 carries a two-entry carve-out — `resolve.py`'s root-marker constant and `errors.py`'s guidance echo, each allowlisted with a rationale comment; script names and process-spawning have no exception.)*
- **Subprocess only — never import, importlib, or exec.** Five of the wrapped modules are physically unimportable (hyphenated filenames, including the 2,653-line recipe generator, in a tree governed by a changelog sentinel so renaming is unavailable); import would inherit `__file__`-relative data resolution that is meaningless from an installed location, a repo-root anchor that varies across scripts, 55+ credential environment reads, and a documented hang history with no in-import timeout. Every invocation is a timed subprocess returning a typed result in which a non-zero return code is **data, not an exception**. The driving adapter then projects it: `recipe validate`, `build`, `diagnose`, `optimize`, `scan` and `update`, `package build` and `environment lock` exit 1 when the wrapped tool's return code is non-zero, with the result rendered under an `ok` envelope, and `recipe submit` exits 1 on a `failed` ship state; `recipe new` alone raises (`recipe:generation-failed`) when its generator exits non-zero. *(Second sentence added 2026-11-25, operator ruling of that date, Story 42.1. Until then the driving adapter exited 0 for `recipe build`, `diagnose`, `optimize`, `scan`, `update` and `submit` and for `package build`, whatever the wrapped tool returned.)*
- **Capability tiers are structural, not conventional.** CFE-dependent: the recipe use-cases and **only** the `conda-forge` ship target. CFE-independent: everything else. The port resolves **per target, not per command** — a PyPI ship must succeed with the machinery absent. The exception is a named one-entry allow-list; a blanket "except where CFE is needed" formulation is explicitly forbidden, because that phrasing is the erosion the rule exists to stop.
- **The wrapped surface is read-only for the mason-CLI effort; the sanctioned rebuild replaces it under its own Spec's gates** *(amended 2026-08-10, correct-course — operator directive: the current skill is unsustainable, we rebuild and shift to the mason rebuilt version; parallel-run shape with equivalence-harness / dual-landing / end-cutover mitigations; see `spec-conda-forge-expert-rebuild` and amended AD-15)*. No *implementation* commit of THIS effort writes to the governed tree. Behaviour Mason needs and the machinery lacks is an open question routed to that machinery's own retrospective — never a local patch, never a vendored copy. Exactly one sanctioned exception: the closing retrospective, identified by a `retro:` subject plus a changelog entry in the same commit, with the check asserting it is used **once** so it cannot be borrowed to sneak an implementation change through.
- **Degradation is designed behaviour, never a crash.** An unresolvable root makes recipe commands exit non-zero naming the three discoverable resolution steps (flag, environment, upward walk), how to satisfy each, and the not-found terminal state they leave, while the other two verb families run unaffected. No command emits a Python traceback for this condition.
- **Resolution is a pure decision over inputs.** The resolution chains are pure functions over (explicit argument, environment mapping, start directory) performing filesystem *reads* only — never writes, network, or process spawns — and the outcome always records which step matched, so self-diagnosis reports without re-resolving.
- **Dependencies point inward only, and no use-case imports `subprocess`.** That single rule is what stops recipe logic leaking inward one helper at a time.
- **Mason never solves and never builds from scratch.** Every external tool is an adapter behind one protocol, discovered on `PATH`, provisioned as a conda run-dependency, and **never downloaded at runtime**; a missing engine is a typed error naming the engine and how to provision it.
- **One shared shape for all shipping, and `pending` is never collapsed into success.** Every target yields a state of `not_attempted`, `failed`, `pending`, or `terminal` plus a reference; the aggregate exit code is failure only if a target failed to *initiate*. PyPI completes in seconds and conda-forge completes in days behind a human review queue — reporting a uniform success for a queued pull request is a correctness bug, not a presentation choice. Adding a target means adding an adapter that produces this shape, never a new shape.
- **Idempotence by interrogating the target, never by local state.** Mason persists no state directory, no receipt cache, no lock file of its own — a local cache is a second source of truth that goes stale and silently skips a real upload. An uninterrogable target yields `pending` with the reason stated, never an assumption in either direction.
- **One owner per operation.** Staged-recipes submission has exactly one implementation, reached through the port; the `conda-forge` ship target *calls* it and wraps the result, and `mason recipe submit` is the same call rendered directly. Neither may reimplement the other.
- **One error taxonomy, one exit-code owner.** All anticipated failures are typed errors carrying a stable identifier that **is API** — changing one is a major version bump. A single module is the sole producer of every exit code; no other module computes or hardcodes one.
- **Core returns data; only the driving adapter formats.** Use-cases return frozen dataclasses; one renderer turns them into text or JSON. Under machine output, stdout carries exactly one JSON document or nothing and every diagnostic, progress line and log record goes to stderr. No use-case writes to stdout.
- **Credential blindness.** Mason reads no enterprise credential variable and makes no authenticated request on the wrapped machinery's behalf — credentials reach it only through the inherited process environment, confining that machinery's known-unconditional credential-header injection to its own process. Upload credentials are read at the point of use, never stored on a rendered or logged object, and validated **before** any artifact is built. No code path logs an environment-variable *value* at any verbosity.
- **No configuration file in v1.** Configuration is flags and environment variables only, precedence uniformly flag → environment → default, with the knob set enumerated: six global knobs, each a flag with its variable (`--cfe-root`/`MASON_CFE_ROOT`, `--cfe-python`/`MASON_CFE_PYTHON`, `--cfe-timeout`/`MASON_CFE_TIMEOUT`, `--format`/`MASON_FORMAT`, `--verbose`/`MASON_VERBOSE`, `--quiet`/`MASON_QUIET`; AD-13's closed set), and the two factory-island variables of MASON-CAP-36, `MASON_FOUNDRY_ROOT` and `MASON_FACTORY_ROOT`, which have no flag form (`MASON_FOUNDRY_ROOT` is read; both are set for the build child only; `contract.md` lists every variable). Two configuration systems with undefined precedence is the classic source of "it works on my machine."
- **Safety by default.** Every mutating verb accepts a dry-run flag and defaults to it where the operation is irreversible. A PyPI upload is recognized as irreversible and the dry-run plan says so explicitly.
- **Every test runs against a fake root, or reads the live tree by name.** The suite ships a fixture root of stub scripts with canned output, and its package half (`-m "not slow and not live_tree"`) requires no real installation, network, or recipe directory and runs from a copy of the package outside any repository — otherwise Mason's own CI would depend on the very co-location the design admits is a constraint. A module that reads the repository outside the package carries the `live_tree` marker and runs in the live-tree half (MASON-CAP-7). Exactly one declared slow exception, the delegation-fidelity test, needs a real installation; it is excluded from the default task and skips cleanly rather than failing when no root resolves.
- **Workspace conventions are adopted wholesale, not reconsidered.** Member layout under the shared packages tree, a member manifest with no workspace table, a namespace package with no package initializer, one build manifest driving both artifacts, `argparse` (no CLI framework dependency for ergonomics alone), lean dependencies, Python floor `>= 3.14` (decision D6 of the cutover readiness plan; the package's `requires-python`).
- **Offline-safe and enterprise-neutral.** Every command not inherently requiring the network runs offline and network use is never implicit; Mason imposes no direct-internet assumption, inheriting proxy and mirror routing through the process environment; Mason's own logic works on linux-64, osx-arm64 and win-64 with platform limits belonging to the engines and reported as such; and Mason never renders templates or executes recipe content itself.

## Boundaries

- Non-goal: **Mason will never hold recipe knowledge.** Not a v1 deferral — a permanent property.
- Non-goal: **Mason is not a fork.** No extracted, vendored, or re-implemented copy of the canonical scripts, in any version.
- Non-goal: **Mason does not modify the wrapped surface** — conda-forge-expert's `SKILL.md` governs it and is authoritative over recipe work (AGENTS.md § Where things are); it has no Spec of its own until mason Story 39.2.
- Non-goal: **Mason does not solve dependencies.** It orchestrates solvers.
- Non-goal: **Mason does not replace the existing pixi task surface in v1.** Additive; nothing is removed or deprecated. The sibling project's failure was not the rebuild alone — it was a rebuild with no migration. Mason earns the surface first; migration is its own effort.
- Non-goal: **Mason does not ship a second MCP server** duplicating the existing 46 tools — that is the sibling's failure mode in miniature.
- Non-goal: **Mason is not a build system**, and **not a general-purpose release manager**: changelogs, tags, releases and version bumping are out.
- Non-goal: **No operation in a repository with no discoverable installation** — it would require changing a surface Mason may not edit, which is reimplementation by the back door.
- Non-goal: **No shipping to conda-forge from a project with no co-located recipe source directory.** The submission flow reads from that path and writes into a fork clone, and Mason may not change either. This is the honest v1 boundary, stated up front and reported by self-diagnosis before a release is attempted — **not** a hidden failure. The PyPI half has no such limit.
- Non-goal: **No trusted-publishing credential flow in v1** — token-based only.
- Non-goal: **No multi-ecosystem autotick** (CRAN/npm/cargo updaters), **no smart test extractor**, **no static dependency-version checker** — the origin Dream's frontier, not v1.
- Non-goal: **No application or binary project shapes** — v1 is `library` only.
- Non-goal: **No persistent state and no concurrency** — every operation is sequential in v1, and the per-target result shape already permits parallelism later without a redesign.

## References

- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/prd-pyforge-mason-2026-07-25/
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/architecture-pyforge-mason-2026-07-25/
- companion — glossary.md
- companion — contract.md
- companion — ../../prds/prd-pyforge-mason-2026-07-25/prd.md
- companion — ../../architecture/architecture-pyforge-mason-2026-07-25/ARCHITECTURE-SPINE.md
- companion — ../../epics.md
- companion — ../../../../../../archive/_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-packaging-factory/SPEC.md
- companion — feedstock-refresh.md
- companion — campaign-state.yaml
- companion — capabilities-pyforge-mason/capabilities-pyforge-mason.md, each capability's former line text, intent and Success

## Notes

- Converted from `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/` by `scripts/bmad_v7_convert.py` (steward Story 164.3); the v6 tracking sources are in `archive-v6/`.
- Assumption: The Charter's verb cadence (`recipe build`, `package --ship`, `environment lock`) is binding product scope, taken verbatim and never confirmed with a stakeholder.
- Assumption: "Dual-ecosystem" means conda-forge + PyPI. npm, CRAN, CPAN and LuaRocks are *source* ecosystems for recipe generation, not ship targets.
- Assumption: The target operator is the individual maintainer or small team already using pixi — not conda-forge core infrastructure, where the autotick-bot is the incumbent and Mason would be redundant.
- Assumption: The conventions demonstrated by the two sibling packages are normative for a new workspace member. Inferred from two instances and their in-file comments; no written standard exists.
- Assumption: The wrapped machinery's stdout is stable enough to parse — a **de-facto** contract evidenced by 46 MCP tools over an extended period with one known tolerance shim, not a formal one. Mason inherits the risk and bounds it with tolerant parsing plus the fidelity test.
- Assumption: Local measurements (41,410 lines, 106 gotchas, 10 constraints, 46 MCP tools, 1,186 tests, 769 feedstocks, 17 scripts hardcoding the recipe directory) are point-in-time and **will drift** — used for shape arguments, never as commitments.
- Assumption: PyPI and the forge can be interrogated cheaply enough to make interrogation-based idempotence practical. If not, the revisit must reopen the no-persistent-state rule explicitly rather than adding a cache quietly.
- Assumption: `packaging` is the only non-stdlib runtime import Mason needs; any addition must be justified at the story that introduces it.
- Assumption: The conda build backend's preview member-package semantics remain stable for the duration — both existing members already carry this exposure.
- Assumption: Mason's own package is representative enough to prove shipping. It is **pure Python**; a compiled package would exercise paths this self-hosting test does not.
- Assumption: `pixi publish`'s documented silence on PyPI reflects an absent feature — not verified against its source.
- Decision: 2026-12-26 — canonical alignment: the ticket's lines take the ruled names; the memlog holds the decision.
- Decision: 2026-12-29 — MASON-CAP-39 minted with Epic 54 for the 12 decisions on gate flags, post-merge work and deferred reviews. The memlog holds the decisions.
- Decision: 2026-12-30 — MASON-REQ-45 retired with mason_cfe_surface_check (mason Story 54.1). The memlog holds the decision.
