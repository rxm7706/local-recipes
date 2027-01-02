# Public contract — pyforge-core

Companion to `SPEC.md` (spec-pyforge-core:CORE-CAP-12; decision D1 of the 2026-11-10 cutover readiness design pass). It
names what the leaf `pyforge.core` offers a caller: every module and the capability that governs it, every public name
a station may import, the environment variables the leaf reads or sets, the feature-flag keys it reads, the exit codes
it defines, its entry points and its Python floor, so a second root can rebuild the leaf from Dream, memlog and Spec.
The leaf itself is spec-pyforge-core:CORE-CAP-1: pure stdlib at import, no third-party runtime dependency, and no import of
any `pyforge.<station>`.

The guard is `src/shared/packages/pyforge-core/tests/meta/test_public_contract.py`, a `live_tree` module of the core
suite. It derives each inventory from the source (an AST scan of `src/pyforge/core/*.py` and the package's
`pyproject.toml`) and compares it with this file both ways: an item the source has and this file lacks fails as
unlisted, and an item this file names and the source lacks fails as missing from the source. Each message names the
item. A change that adds, removes or renames a module, a public name, an environment variable, a flag key, an exit
code or an entry point changes this file in the same change.

How the test reads this file: the module headings under *Modules*, and in each module section the backticked tokens
of the paragraph that opens `Public names:` and of the one that opens `Estate-bound constants:`; the backticked cells
of the table rows under *Environment variables* (variable, role, modules), *Feature-flag keys* (key, modules), *Exit
codes* (name, value, modules) and *Entry points* (group, name, target); the backticked floor under *Python floor*.
Every module section opens a `Governed by:` paragraph, every capability this file cites in the qualified form must be
one its Spec defines, and an estate-bound constant must be a public name of its module. Other prose is not read.

A public name is a name a module binds at top level (a `def`, a `class`, an assignment or a `type` alias, also inside a
top-level `if`, `try` or `with`) with no leading underscore. A name a module imports is not one of its public names,
and no module declares `__all__`.

## Modules

One section per module of `pyforge.core`, `__init__` excepted. The primitives this Spec extracts come first
(spec-pyforge-core:CORE-CAP-2 to spec-pyforge-core:CORE-CAP-6), then the front door, then the modules the leaf hosts for another
Spec, each admitted by that Spec's own story as a shared grammar, reader or seam (the Constraint *No new primitive
earns a place on one caller*). A second implementation of an extracted primitive is spec-pyforge-core:CORE-CAP-7's to
refuse.

### `pyforge.core.atomic_write`

Governed by: spec-pyforge-core:CORE-CAP-2.

The one tmp-in-dir plus `os.replace` write every station calls, text or bytes, with the durability each retired copy
relied on.

Public names: `atomic_write`, `atomic_write_bytes`, `atomic_write_text`.

### `pyforge.core.verdict`

Governed by: spec-pyforge-core:CORE-CAP-3.

The verdict-lattice bookkeeping: `Lattice` holds one station's rank order and exit-code domain and states a narrowing
as a subset of another lattice's domain; `dispatch_exit_code` projects an exception to an exit code through a
station's own most-specific-first table. The values belong to each station (see *Exit codes*).

Public names: `Lattice`, `dispatch_exit_code`.

### `pyforge.core.report`

Governed by: spec-pyforge-core:CORE-CAP-4.

The base report envelope schema every station's report schema extends, and the pure dict merge that composes them.

Public names: `BASE_ENVELOPE_SCHEMA`, `compose`.

Estate-bound constants: `BASE_ENVELOPE_SCHEMA`, whose `$id` is `urn:local-recipes:pyforge-core:base-envelope-schema`,
in this estate's urn:local-recipes: namespace.

### `pyforge.core.errors`

Governed by: spec-pyforge-core:CORE-CAP-5.

The shared exception root: `except PyforgeError` catches every station error that re-parents to it.

Public names: `PyforgeError`.

### `pyforge.core.process`

Governed by: spec-pyforge-core:CORE-CAP-6.

The one sanctioned subprocess seam, marshal's `ProcessPort` design: `run` never raises on a non-zero exit, and
`PosixProcess` is the stdlib implementation every routed station uses.

Public names: `BytesProcessResult`, `PosixProcess`, `ProcessError`, `ProcessPort`, `ProcessResult`.

### `pyforge.core.dispatch`

Governed by: spec-pyforge-unifying-strategy:UNIFY-CAP-5, spec-pyforge-core:CORE-CAP-11 and CORE-CAP-18; the bare-noun aliases are
spec-pyforge-marshal:MARSHL-CAP-192's, and the front-door kill switch is spec-feature-flag-governance:FTFLAG-CAP-7's.

The `pyforge <station> <noun> <verb>` front door: it maps a station token to that distribution's primary console script
and forwards the rest of argv through `PosixProcess`; a roster station that is not installed is run in its own environment
when that environment is installed in the same pixi workspace, and is otherwise refused naming the environment it runs
in. No station duty logic lives here.

Public names: `DispatchError`, `EXIT_NOT_FOUND`, `EXIT_USAGE`, `FRONT_DOOR_ENVIRONMENT_FLAG_KEY`,
`FRONT_DOOR_RERUN_FLAG_KEY`, `NOUN_ALIASES`, `NotInstalledError`, `RERUN_GUARD_ENV`,
`SKIP_DISTRIBUTIONS`, `dispatch_argv`, `main`, `primary_console_script`, `rerun_argv`, `resolve_script_map`,
`script_map_from_installed`, `script_map_from_packages_root`, `scripts_from_pyproject`,
`station_token_from_dist_name`.

Estate-bound constants: `resolve_script_map`, whose packages-root arithmetic holds this estate's layout: with no script
map, no packages root and no installed station distribution, it takes `Path(__file__).resolve().parents[4]` as the
packages root, and only when that directory is named packages (the `src/shared/packages/` tree). From that tree it keeps
only a station whose console script is a file beside the running interpreter (marshal bug 71.3).

### `pyforge.core.cli_tree`

Governed by: spec-pyforge-unifying-strategy:UNIFY-CAP-5.

The command tree walker (steward Story 22.3): it walks one console script, or a `module:function`, in a fresh child
process (`python -m pyforge.core.cli_tree <target>`), intercepting the help action at each level for argparse and for
click alike, so no command runs, and returns the tree of commands with each one's help line and long options. A front
that prints a fixed listing names its commands in a mapping bound to `PYFORGE_CLI_VERBS` on its entry point's module.
The parity matrix and the grammar and output checks of the station command trees read it in `pyforge-guild`.

Public names: `CliTreeError`, `Command`, `MAX_DEPTH`, `VERB_TABLE_HOOK`, `main`, `walk_entry`, `walk_script`.

### `pyforge.core.roster`

Governed by: spec-pyforge-steward:STEWRD-CAP-137.

The one Guild station roster, short form, and the mechanical long form used for paths, packages and pixi
environments.

Public names: `STATIONS`, `long_form`.

### `pyforge.core.exit_domains`

Governed by: spec-pyforge-steward:STEWRD-CAP-184.

The in-process copy of the one exit-code declaration (`docs/governance/guild-roster.json` `exit_code_domains` and
`exit_code_domains_narrowing`): each domain's member names and the codes they exit with, read-only, and which domain
narrows which. It reads no file; a live-tree test holds it equal to the governance file.

Public names: `EXIT_CODE_DOMAINS`, `EXIT_CODE_DOMAINS_NARROWING`, `domain_codes`, `exit_code`.

### `pyforge.core.cli_output`

Governed by: spec-pyforge-steward:STEWRD-CAP-185.

One way to ask any station for JSON. `align_json_options` walks a built `argparse` tree once and gives every parser
that accepts one spelling the other, writing to the same destination: a parser with a `--json` flag gains
`--format {text,json}`, and a parser whose `--format` takes exactly `text` and `json` gains `--json`. A `--format` with
any other choices, and a parser that already holds both, are left alone. Nothing is renamed or removed, and an added
spelling is matched only when written in full, so no abbreviation that resolved before turns ambiguous. `json_twins`
names what was added to one parser.

Public names: `FORMAT_CHOICES`, `FORMAT_FLAG`, `JSON`, `JSON_FLAG`, `TEXT`, `align_json_options`, `iter_parsers`,
`json_spellings`, `json_twins`.

### `pyforge.core.hooks`

Governed by: spec-pyforge-unifying-strategy:UNIFY-CAP-18.

The one hook-spec and plugin-registration shape: the entry-point group `pyforge.core.hooks`, the registry that loads
it, the in-tree dummy plugin for the example spec `pyforge.core.example`, and the owner-matched verdict publish that
refuses a second verdict.

Public names: `DummyPlugin`, `ENTRY_POINT_GROUP`, `EXAMPLE_HOOK_OWNER`, `EXAMPLE_HOOK_SPEC`, `EXAMPLE_HOOK_SPEC_NAME`,
`HOOK_POINTS`, `HookPlugin`, `HookSpec`, `NOT_PLUGIN_SURFACES`, `PluginError`, `PluginRegistry`, `SecondVerdictError`,
`publish_verdict`.

### `pyforge.core.client`

Governed by: spec-pyforge-unifying-strategy:UNIFY-CAP-6.

The host-relative station API client (stdlib only) a portal or CLI reaches a station service through, carrying the
caller's identity.

Public names: `API_VERSION_HEADER`, `PyForgeStationClient`, `StationClientError`, `Transport`, `form_urlencode`,
`parse_request_path`, `urllib_request`.

### `pyforge.core.assertion`

Governed by: spec-pyforge-unifying-strategy:UNIFY-CAP-6.

The host-mint assertion client: the CLI never signs; it posts the caller's IdP bearer to the host mint, which signs the
audience-bound assertion.

Public names: `ALG`, `AUDIENCE_PREFIX`, `CLAIM_AUD`, `CLAIM_DELEGATED_BY`, `CLAIM_EXP`, `CLAIM_IAT`, `CLAIM_ROLES`,
`CLAIM_SUB`, `DELEGATED_BY`, `HostMintClient`, `HostMintError`, `MAX_TTL_SECONDS`, `Transport`.

### `pyforge.core.station_port`

Governed by: spec-pyforge-unifying-strategy:UNIFY-CAP-6.

The in-process station API port: co-located portals reach a station through a registered invoker instead of HTTP
loopback, unless `STATION_REMOTE` selects the HTTP path.

Public names: `InProcessInvoker`, `STATION_REMOTE_ENV`, `StationPortError`, `invoke_in_process`, `is_station_remote`,
`register_in_process_invoker`, `replace_in_process_invoker`, `reset_in_process_invoker`.

### `pyforge.core.flags`

Governed by: spec-feature-flag-governance:FTFLAG-CAP-5 and spec-feature-flag-governance:FTFLAG-CAP-7, with
spec-pyforge-unifying-strategy:UNIFY-CAP-13.

The fleet-wide CLI flag contract: the flag tree's per-environment overlays and metadata checks, `read_boolean` (the one
optional dynamic OpenFeature load of spec-pyforge-core:CORE-CAP-1, falling back to the leaf's own structural read), the
`require` / `disabled_help` gate a station's CLI wraps, and `kill_switch_on`, the reader of a retrofit kill switch. It
resolves the tree through `pyforge.core.cutover_root.resolve_flags_path` and defines no exit code.

Public names: `CLEANUP_DAYS`, `DEFAULT_ENVIRONMENT`, `ENVIRONMENTS`, `ENV_ENVIRONMENT`, `FlagCleanupDateError`,
`FlagClockMismatchError`, `FlagConfigError`, `FlagMetadataDateError`, `FlagMetadataError`, `FlagMetadataMissingError`,
`FlagMetadataNotAStringError`, `FlagOff`, `FlagTreeError`, `METADATA_FIELDS`, `OVERLAYS_FILE_NAME`,
`OverlayDocumentError`, `OverlayNotAVariantError`, `OverlayUnknownKeyError`, `OverlayUnknownVariantError`,
`UnknownEnvironmentError`, `check_environment`, `check_metadata`, `compose`, `current_environment`, `disabled_help`,
`kill_switch_on`, `load_overlays`, `overlays_path_for`, `read_boolean`, `render`, `require`.

### `pyforge.core.cutover_root`

Governed by: fnd:CUTOVR-CAP-8 and spec-pyforge-core:CORE-CAP-13.

The reader of `pyforge.cutover_root`, the writer lock and root of record, and the one function that answers the root
of record and its forge slug: `root_of_record` reads the tree as the current environment renders it, or answers the
default root with source `default` when no tree is in reach; `forge_slug_for` maps a root to its slug with no I/O.
`resolve_flags_path` is the one tree resolution `pyforge.core.flags` uses too.

Public names: `CUTOVER_FLAG`, `CUTOVER_VARIANTS`, `CutoverRootError`, `DEFAULT_CUTOVER_ROOT`, `ENV_FLAGS_PATH`,
`FORGE_SLUGS`, `LOCAL_DEV_RELATIVE`, `RootOfRecord`, `forge_slug_for`, `read_cutover_root`, `resolve_flags_path`,
`root_of_record`.

Estate-bound constants: `LOCAL_DEV_RELATIVE` (`src/platform/config/flags.json`, looked for in the working directory and
each parent), and `FORGE_SLUGS`, the one home of the slug table (`rxm7706/local-recipes` for local-recipes,
`rxm7706/python-foundry` for foundry).

### `pyforge.core.landing_evidence`

Governed by: spec-pyforge-marshal:MARSHL-CAP-126, amended by spec-pyforge-marshal:MARSHL-CAP-247 and spec-pyforge-marshal:MARSHL-CAP-255.

The one shared grammar of landing-evidence shapes (merge-subject templates, branch-name grammars, the recovery-landing
convention) that doctor and marshal both classify landings with, so neither imports the other.

Public names: `BranchDerivedShape`, `DISPATCH_BRANCH_PREFIX`, `LandingEvidenceMatch`, `LandingEvidenceShape`,
`PRE_CONVENTION_RECOVERY_COMMITS`, `RECOVERY_LANDING_CONVENTION`, `StoryKeyRef`, `classify_branch_name`,
`classify_commit`, `classify_merge_subject`, `conformance_fixtures`, `merged_story_keys`,
`parse_bmadloop_branch_name`, `parse_bmadloop_merge_subject`, `parse_github_pr_merge_subject`,
`parse_land_branch_name`, `parse_recovery_commit_sha`, `parse_recovery_commit_subject`, `parse_station_branch_name`,
`parse_story_direct_commit_subject`, `parse_templated_merge_subject`.

Estate-bound constants: `PRE_CONVENTION_RECOVERY_COMMITS`, the recovery commits of this repository's history that
predate the convention, recognized by abbreviated sha.

### `pyforge.core.preserve_refs`

Governed by: spec-pyforge-marshal:MARSHL-CAP-287, with spec-pyforge-steward:STEWRD-CAP-165.

The one grammar for preserved-work refs: render and parse of the `refs/tags/preserve/` and `refs/tags/archive/` names,
the snapshot commit, the annotated tag writer, the content gate, the one-refspec push, and the readers every preserve
reader shares.

Public names: `ARCHIVE_REF_PREFIX`, `ATTEMPT_PRESERVE_BRANCH_PREFIX`, `ATTEMPT_PRESERVE_DIRTY_PREFIX`,
`ContentGateFinding`, `ContentGateReason`, `DEFAULT_PER_FILE_MAX_BYTES`, `DEFAULT_PUSH_CAP_PER_RUN`,
`DEFAULT_PUSH_CAP_PER_STORY`, `LocalPreserveTag`, `ORIGIN_MAIN`, `ORIGIN_REMOTE`, `PREFLIGHT_PRESERVE_TAGS_PROOF_ENV`,
`PRESERVE_PRODUCERS`, `PRESERVE_PURGE_LIST_REL`, `PRESERVE_REF_PREFIX`, `PRESERVE_TRAILERS`, `PROVENANCE_VALUES`,
`ParsedArchiveRef`, `ParsedPreserveRef`, `PreserveGitError`, `PreserveObservation`, `PreserveRecord`,
`PreserveRefConflictError`, `PreserveRefError`, `PreserveRefNameError`, `PreserveState`, `PreserveTrailers`,
`PurgeList`, `PushPreserveResult`, `REMOTE_PROBE_TIMEOUT_S`, `TagPreserveResult`, `default_purge_list_path`,
`is_preserve_tag_ref`, `list_local_preserve_tags`, `list_pending_preserve_refs`, `list_preserves`, `load_purge_list`,
`normalize_ref`, `observe_preserve_debt`, `parse_archive_ref`, `parse_preserve_ref`, `preserve_artifact_reachable`,
`push_preserve_ref`, `recovery_refs_for_run`, `ref_exists_local`, `ref_on_origin`, `remote_ref_names`,
`render_archive_heads_ref`, `render_archive_tags_ref`, `render_preserve_ref`, `run_content_gate`, `short_ref_name`,
`snapshot_worktree_commit`, `tag_preserve`.

Estate-bound constants: `PRESERVE_PURGE_LIST_REL` (`docs/governance/preserve-purge-list.json`, relative to the
repository root).

### `pyforge.core.published_loop`

Governed by: spec-pyforge-unifying-strategy:UNIFY-CAP-17, with spec-pyforge-marshal:MARSHL-CAP-227 (the published-plane read that
replaces a loop-home read).

The read side of the run-state publisher: `fetch_story_tasks` calls the host's `list_loop_story_tasks` MCP tool on
`/stations/marshal/mcp` through `PyForgeStationClient` and `HostMintClient`, and answers nothing (so the caller falls
back) when the plane is unreachable or the reply does not parse.

Public names: `fetch_story_tasks`.

### `pyforge.core.league_measure`

Governed by: spec-pyforge-steward:STEWRD-CAP-46.

The published-measure cite gate: only a measure whose state is `on` in steward's measure catalog may be cited as
steering work. It has no importer outside its own unit tests.

Public names: `LeagueMeasureError`, `MEASURE_CATALOG_RELATIVE`, `MeasureCiteVerdict`, `load_measure_states`,
`parse_measure_catalog`, `resolve_repo_root`, `validate_measure_cite`.

Estate-bound constants: `MEASURE_CATALOG_RELATIVE`
(`_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/measure-catalog.md`, relative to
the repository root).

### `pyforge.core.loop_home`

Governed by: spec-pyforge-core:CORE-CAP-15.

The one answer to where bmad-loop homes live (marshal Story 136.1): `loop_home_root_override` reads
`BMAD_LOOP_HOME_ROOT` from the environment it is given (the process environment by default), stripped, with `~`
expanded and a relative value anchored at the working directory, or answers `None`; `loop_home_root` answers that
override, else the home directory's loop-home directory, and lets `Path.home()`'s `RuntimeError` through when neither
resolves. Every station, portal package and runtime script asks it; `tests/scripts/test_loop_home_has_one_resolver.py`
reds any other file that holds the name, outside its reasoned pins.

Public names: `ENV_LOOP_HOME_ROOT`, `LOOP_HOME_DIRNAME`, `loop_home_root`, `loop_home_root_override`.

Estate-bound constants: `LOOP_HOME_DIRNAME` (`.bmad-loops`, under the home directory).

### `pyforge.core.planning_store`

Governed by: spec-pyforge-core:CORE-CAP-16.

The one answer to where the BMAD v7 planning store is (marshal Story 139.1), for a checkout root the caller passes:
`store_root` answers the program folder under `_bmad-output/`; `initiative_dir` answers a station's initiative folder,
for a station of `pyforge.core.roster.STATIONS` in its short or its `pyforge-` form, and for `guild`, the ninth
initiative, which holds the four governance Specs and is no station, and raises `PlanningStoreError` (a
`PyforgeError`) for any other name; `initiatives` answers the nine names, the eight stations in roster order and then
`guild`; `active_station` answers the station `BMAD_ACTIVE_PROJECT` names (short form; `None` when unset or empty) and
raises for a value that names no station, the guild among them; `tickets_script` answers the ticket tree's own script
under `_bmad/`; `execution_dir` answers a station's Tier-3 folder, which stays where it is, may be absent and is never
created, and raises for `guild`. The module opens no file and never reads `core.active_initiative`. It holds the
program's folder name, the initiative prefix and the script's relative path; no station, portal package or runtime
script holds them, and `tests/scripts/test_planning_store_has_one_resolver.py` reds any other file that does, outside
its reasoned pins and its named exemptions. It has no function for the path of a Spec's companions: a reader composes
`initiative_dir` with the folder its own read of steward Story 164.4's rule gives.

Public names: `PlanningStoreError`, `active_station`, `execution_dir`, `initiative_dir`, `initiatives`, `store_root`,
`tickets_script`.

### `pyforge.core.ticket_tree`

Governed by: spec-pyforge-core:CORE-CAP-17.

The one place the estate reads the ticket tree (marshal Story 139.1), in two ways. Without a process,
`read_statuses` reads an initiative's `tickets.toml` files with the standard library and a few top-level lines of
each story file's and plan's frontmatter, and returns one `TicketRow` per ticket in build order (its reference as
`find` resolves it, its title, its type, its `v6_key` and its status: the plan's `status`, else the story file's, else
`backlog` when a story file exists and `planned` when none does; the paths of its `story` file and of the `plan`
joined to it; and its entry's `notes`, `after` and `description`, as the script reads them, each `after` item as
written, and each empty for a ticket no entry lists, marshal Story 139.27); `v6_keys` maps each entry's `v6_key` to its
reference the same way and raises on a key two entries share. A caller with neither `uv` nor an installed
`pyforge-core` loads both modules from the tree and reads statuses this way. Through the script v7 ships, `status`,
`next_tickets`, `find`, `trace` and `mark` run `_bmad/method/scripts/tickets.py` once on a station's initiative, and
`program_status` runs `status` on the program folder, and each returns the one JSON object the script prints. How the
script runs depends on the command and on `pyforge.marshal.parallel_dispatch` (marshal Story 146.1). `mark` always runs
as `<runner> <script> --project-root <repo_root> <command> <folder> ...` through the leaf's process seam (a `runner`
keyword takes another `ProcessPort`), and so does every command while the flag is off; the script then takes its
exclusive lock on the store, for a read too. While the flag is on, the read-only commands (`status`, `next_tickets`,
`find`, `trace`, `program_status`) run the script's own `main` in the calling process, without that lock: no process
starts, the `runner` keyword is not used, and the object and the errors are those of the process. The flag is read from
the tree `PYFORGE_FLAGS_PATH` names, else from `repo_root`'s own; a root with no flag tree reads as off. A script that
has lost a name the read in process replaces raises `TicketTreeError`. A read without the lock can fall between two
files of one `tickets.py move`. `runner_argv` gives the head of the process's argv: the running interpreter
(`sys.executable`, the pixi environment's Python, which carries PyYAML from conda-forge) by default, and `uv run` when
`PYFORGE_TICKETS_RUNNER` (`RUNNER_ENV`) is `uv`, the way BMAD ships the script; any other value raises
`TicketTreeError` before the script runs, in both states of the flag (steward Story 164.17). Exit 2 raises
`TicketStoreRefused`, any other non-zero exit, a script that cannot
start and output that is not one JSON object raise `TicketTreeError`, each a `PyforgeError` carrying the script's
`error` text. What the script judges stays the script's, and the one write, `mark`, always goes through it.

Public names: `RUNNER_ENV`, `TicketRow`, `TicketStoreRefused`, `TicketTreeError`, `find`, `mark`, `next_tickets`,
`program_status`, `read_statuses`, `runner_argv`, `status`, `trace`, `v6_keys`.

### `pyforge.core.gate_flags`

Governed by: spec-feature-flag-governance:FTFLAG-CAP-5.

The origin/main gate-switch reader every station may call. `read_gate` and `apply_gate` take a gate's switch from
`refs/remotes/origin/main`, or from the pull request's base in CI. A missing or unreadable switch reads on. A
present value other than `on` or `off` raises `GateSwitchError`. While `pyforge.steward.gate_flags` is off, every
gate runs as it did before this reader. Git runs through `pyforge.core.process`.

Public names: `GATE_FLAGS_FLAG`, `GateApply`, `GateSwitchError`, `ORIGIN_MAIN`, `apply_gate`, `force_gate_on`,
`gate_flags_enabled`, `gate_on`, `list_skipped`, `read_gate`, `recorded_skips`, `reset_skips`, `skip_script_if_off`,
`source_ref`, `validate_switch`.

### `pyforge.core.gate_switch`

Governed by: spec-feature-flag-governance:FTFLAG-CAP-5.

The stdlib-only origin/main gate-switch reader for pre-commit, the session hook, and coverage-gate jobs that cannot
import `pyforge.core.gate_flags`. `read_gate` takes a gate's switch from `refs/remotes/origin/main`, or from the
pull request's base in CI, including `HEAD^1` when a depth-2 checkout has no `origin/main`. A missing or unreadable
switch reads on. While `pyforge.steward.gate_flags` is off, every gate runs as it did before this reader. Git runs
through the standard library.

Public names: `GATE_FLAGS_FLAG`, `ORIGIN_MAIN`, `read_gate`, `skip_script_if_off`, `source_ref`.

## Environment variables

A role is `read` (the leaf reads it) or `set` (the leaf sets it in its own environment, or hands it to a child).

| Variable | Role | Modules | Meaning |
|---|---|---|---|
| `PYFORGE_FLAGS_PATH` | `read` | `pyforge.core.cutover_root` | The flag tree's path. `resolve_flags_path` reads it before walking up from the working directory for `LOCAL_DEV_RELATIVE`; `pyforge.core.flags` reaches the tree only through that function. `pyforge.core.gate_flags` treats a set value as a fixture tree and keeps that tree's switch, reaching the tree only through `ENV_FLAGS_PATH` and `resolve_flags_path`. |
| `PYFORGE_ENVIRONMENT` | `read` | `pyforge.core.flags`, `pyforge.core.gate_switch` | The environment the tree is rendered for: `dev` (the default when unset), `staging` or `production`; any other value raises `UnknownEnvironmentError`. `pyforge.core.gate_flags` reaches it only through `current_environment`. `pyforge.core.gate_switch` reads the same overlay key. |
| `GITHUB_EVENT_NAME` | `read` | `pyforge.core.gate_flags`, `pyforge.core.gate_switch` | `pull_request` makes a gate switch read the pull request's base; otherwise the reader takes `origin/main`. |
| `GITHUB_BASE_SHA` | `read` | `pyforge.core.gate_flags`, `pyforge.core.gate_switch` | On a CI pull request, the base commit whose flags tree the gate switch is read from. |
| `GITHUB_BASE_REF` | `read` | `pyforge.core.gate_flags`, `pyforge.core.gate_switch` | On a CI pull request, the base branch whose `origin/<ref>` flags tree the gate switch is read from when `GITHUB_BASE_SHA` is absent. When `origin/<base>` is also absent, the reader takes `HEAD^1`. |
| `PYTEST_CURRENT_TEST` | `read` | `pyforge.core.gate_flags`, `pyforge.core.gate_switch` | Set by pytest. A parked-loop check's fixture test keeps that check running while its switch is off. |
| `STATION_REMOTE` | `read` | `pyforge.core.station_port` | `1` (also `true`, `yes`) selects the HTTP path over the in-process station port. |
| `PYFORGE_HOST` | `read` | `pyforge.core.published_loop` | The host the published plane is read from (default `http://127.0.0.1:8000`). |
| `PYFORGE_IDP_BEARER_FILE` | `read` | `pyforge.core.published_loop` | The file holding the operator's IdP bearer, presented to the host mint. |
| `PYFORGE_TICKETS_RUNNER` | `read` | `pyforge.core.ticket_tree` | How the ticket tree's script runs as a process: `python` (the default when unset or empty) runs it with the running interpreter, `uv` runs it as `uv run <script>`; any other value raises `TicketTreeError`. |
| `PYFORGE_PREFLIGHT_PRESERVE_TAGS_PROOF` | `set` | `pyforge.core.preserve_refs` | Set to `1` around the one-refspec push of a preserve tag, so the repository's pre-push hook knows the push carries preserve tags only. |
| `GIT_INDEX_FILE` | `set` | `pyforge.core.preserve_refs` | A private index while the snapshot commit is built, so the working tree's index is untouched. |
| `GIT_AUTHOR_NAME` | `set` | `pyforge.core.preserve_refs` | The snapshot commit's author, `pyforge-preserve`. |
| `GIT_AUTHOR_EMAIL` | `set` | `pyforge.core.preserve_refs` | The snapshot commit's author email. |
| `GIT_AUTHOR_DATE` | `set` | `pyforge.core.preserve_refs` | The snapshot commit's author date, fixed at `946684800 +0000`. |
| `GIT_COMMITTER_NAME` | `set` | `pyforge.core.preserve_refs` | The snapshot commit's committer, as the author. |
| `GIT_COMMITTER_EMAIL` | `set` | `pyforge.core.preserve_refs` | The snapshot commit's committer email, as the author's. |
| `GIT_COMMITTER_DATE` | `set` | `pyforge.core.preserve_refs` | The snapshot commit's committer date, as the author's. |
| `PYTHONUNBUFFERED` | `set` | `pyforge.core.process` | `1` in a detached child's environment, so its output reaches its log as written. |
| `PYTHONSAFEPATH` | `set` | `pyforge.core.process` | `1` in a detached child's environment, so the interpreter's installed packages run, never a module in the working directory. |
| `PYTHONPATH` | `read` | `pyforge.core.process` | Inherited by a detached child with its empty entries dropped, since a trailing empty entry is the child's working directory. |
| `PYFORGE_FRONT_DOOR_RERUN` | `set` | `pyforge.core.dispatch` | `1` in the environment of the front door's re-run of a station in its own environment (CORE-CAP-18). |
| `PYFORGE_FRONT_DOOR_RERUN` | `read` | `pyforge.core.dispatch` | `rerun_argv` never re-runs when it is set, so a re-run cannot loop. |
| `PIXI_WORKSPACE_ROOT` | `read` | `pyforge.core.dispatch` | The pixi workspace the front door runs in; `rerun_argv` looks for the station's environment under its `.pixi/envs/`. |
| `PIXI_PROJECT_ROOT` | `read` | `pyforge.core.dispatch` | The older pixi's name for `PIXI_WORKSPACE_ROOT`, read when that is unset. |
| `PIXI_WORKSPACE_MANIFEST` | `read` | `pyforge.core.dispatch` | That workspace's manifest, handed to `pixi run --manifest-path`. |
| `PIXI_PROJECT_MANIFEST` | `read` | `pyforge.core.dispatch` | The older pixi's name for `PIXI_WORKSPACE_MANIFEST`, read when that is unset. |
| `PIXI_EXE` | `read` | `pyforge.core.dispatch` | The `pixi` that started the running environment; `rerun_argv` falls back to a `pixi` on the path. |
| `PATH` | `read` | `pyforge.core.dispatch` | The path `rerun_argv` searches for `pixi` when `PIXI_EXE` is unset. |
| `BMAD_LOOP_HOME_ROOT` | `read` | `pyforge.core.loop_home` | Where loop homes live. `loop_home_root_override` answers it (stripped, `~` expanded, a relative value anchored at the working directory); `loop_home_root` falls back to the home directory's `.bmad-loops` when it is unset or empty. |
| `BMAD_ACTIVE_PROJECT` | `read` | `pyforge.core.planning_store` | The station a checkout's automation runs as (`pyforge-<station>`, or the short name). `active_station` answers it, stripped; unset or empty answers `None`, and a value that names no station, the guild initiative among them, raises `PlanningStoreError`. |

## Feature-flag keys

| Key | Modules | Meaning |
|---|---|---|
| `pyforge.cutover_root` | `pyforge.core.cutover_root` | The writer lock and root of record (fnd:CUTOVR-CAP-8): `local-recipes` or `foundry`. The operator flips it by hand; nothing flips it automatically. |
| `pyforge.marshal.front_door_environment` | `pyforge.core.dispatch` | The kill switch of the front door's environment-naming refusal (spec-pyforge-core:CORE-CAP-11): off reads an uninstalled roster station as an unknown station, and so turns off the re-run of CORE-CAP-18 too, which starts from that refusal. |
| `pyforge.marshal.front_door_rerun` | `pyforge.core.dispatch` | The kill switch of the front door's re-run of an uninstalled roster station in its own installed environment (spec-pyforge-core:CORE-CAP-18): off refuses it as CORE-CAP-11 says. |
| `pyforge.marshal.parallel_dispatch` | `pyforge.core.ticket_tree` | Where a read-only ticket-tree command runs (spec-pyforge-core:CORE-CAP-17): on runs it in the calling process without the store's exclusive lock, off runs the script as a process, which takes the lock. `mark` is the same in both states. |
| `pyforge.steward.gate_flags` | `pyforge.core.gate_flags`, `pyforge.core.gate_switch` | Turns the origin/main gate-switch reader on (permanent). While it is off, each gate runs as it did before the reader. |

A string in the leaf's own `pyforge.core` namespace is not a flag key: `pyforge.core.hooks` is the entry-point group,
and `pyforge.core.example` the example hook spec's name.

## Exit codes

| Name | Value | Modules | Means |
|---|---|---|---|
| `EXIT_USAGE` | `2` | `pyforge.core.dispatch` | An unknown station, an option where a station belongs, a bare `pyforge` or `--help`, or a roster station not installed here. |
| `EXIT_NOT_FOUND` | `127` | `pyforge.core.dispatch` | The station's console script could not be started. |

Otherwise `pyforge.core.dispatch.main` returns the child's own exit code unchanged. The verdict lattice in
`pyforge.core.verdict` defines no value: a station builds its `Lattice` from its own members and the exit values
`pyforge.core.exit_domains` declares for its domain (spec-pyforge-steward:STEWRD-CAP-184), and
`Lattice.exit_codes` is that station's frozen exit-code domain; a narrowing (doctor's domain inside warden's) is
`Lattice.narrows`. `pyforge.core.flags` defines none either: a station's `main()` catches `FlagOff` and returns its own
usage code.

## Entry points

| Group | Name | Target |
|---|---|---|
| `console_scripts` | `pyforge` | `pyforge.core.dispatch:main` |
| `pyforge.core.hooks` | `core-dummy` | `pyforge.core.hooks:DummyPlugin` |

A station registers a plugin on `pyforge.core.hooks` and never declares a group of its own
(spec-pyforge-unifying-strategy:UNIFY-CAP-18). Every name registered on that group starts with the registering package's
token and a hyphen (`core-`, `mason-`, `testing-kit-`), and no name is registered twice across the packages; the
registry never selects by this name, so a station selects its plugin by an attribute of its own.

## Python floor

`>=3.14` (`requires-python` in the package's `pyproject.toml`; decision D6 of the 2026-11-10 design pass).
`pyforge.core.process` uses the unparenthesised multi-type `except` clause Python 3.14 admits, so the leaf does not
import on an older interpreter.

## Not part of the contract

- A name with a leading underscore: module-private helpers and constants, whatever their reach.
- `__version__`, the one name `pyforge.core` (the package's `__init__`) binds; a caller imports from a module, never
  from the package.
- A name a module imports from another module: it is part of the module that defines it.
- The test suites under `src/shared/packages/pyforge-core/tests/`, the build files, and `py.typed`.
