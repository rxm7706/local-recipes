# Public contract — pyforge-testing-kit

Companion to `SPEC.md` (TEST-CAP-6; FR-253). It records the public surface of `pyforge.testing_kit`, the shared
test-support kit that eight stations' tests import: every module and its public names, the pytest fixtures and
markers, the run-dependencies, the members bound to this estate and the Python floor. The kit is routed `rebuild`
(ruling 3 of 2026-11-10): a second root that rebuilds it from this Spec rebuilds this surface.

The guard is `src/shared/packages/pyforge-testing-kit/tests/meta/test_public_contract.py`, a live-tree module (it
reads this file). It reads the kit's source with `ast` (nothing is imported) and its `pyproject.toml`, and fails
naming the item when the kit has a module, public name, fixture, marker, run-dependency or floor this file lacks, or
this file names one the kit lacks. A change to the kit's surface edits this file in the same change.

How the test reads this file: the `##` headings below; under `## Modules`, one `###` heading per module, written
`` ### `pyforge.testing_kit` `` or `` ### `pyforge.testing_kit.<module>` ``; under `## Fixtures and markers`, the
`### Fixtures` and `### Markers` headings; in each of those sections and under `## Run-dependencies` and
`## Estate-bound members`, the first backticked token of each line that starts with `- `; under `## Python floor`, the
first backticked version. Prose is not read. A public name is a module-level function, class or assignment whose name
does not start with `_`; for the package itself it is `__all__`.

## Modules

### `pyforge.testing_kit`

The package re-exports these names (`__all__`) from its submodules; `__version__` is `0.1.0`. `pyforge` is a PEP 420
namespace shared across stations, so the kit ships no `src/pyforge/__init__.py`.

- `BasePage` — from `page_object`.
- `CliResult` — from `cli_runner`.
- `CliRunner` — from `cli_runner`.
- `FrozenClock` — from `auth_http_time`.
- `LoopHome` — from `db_factory`.
- `MockGitHubAPI` — from `auth_http_time`.
- `MockRunner` — from `cli_runner`.
- `MockSupervisor` — from `db_factory`.
- `MockWorktree` — from `page_object`.
- `ORIGIN_MAIN` — from `branch_diff_guard`.
- `PLATFORM_PYFORGE_IMPORTERS` — from `branch_diff_guard`.
- `RunJournal` — from `db_factory`.
- `RunStateFactory` — from `db_factory`.
- `WorktreePage` — from `page_object`.
- `assert_flag_off_verb` — from `flags`.
- `changed_paths_since` — from `branch_diff_guard`.
- `commit_files` — from `branch_diff_guard`.
- `commit_subject` — from `branch_diff_guard`.
- `commits_since` — from `branch_diff_guard`.
- `diff_text_since` — from `branch_diff_guard`.
- `existed_at_ref` — from `branch_diff_guard`.
- `flag_states` — from `flags`.
- `flagd_tree` — from `flags`.
- `installed_flags` — from `flags`.
- `invoke_cli` — from `cli_runner`.
- `make_flag_provider_fixture` — from `flags`.
- `pyforge_import_offenders` — from `branch_diff_guard`.
- `record_factory` — from `db_factory`.
- `unsanctioned_commits` — from `branch_diff_guard`.

The `cfe_surface` names are not re-exported: import them from `pyforge.testing_kit.cfe_surface`. Nor are the
`ticket_store` names: import them from `pyforge.testing_kit.ticket_store`.

### `pyforge.testing_kit.auth_http_time`

The auth/HTTP/time mock family, seeded from Marshal's `mock_github_api.py` and the timing surface of
`mock_supervisor.py`.

- `MockGitHubAPI` — an in-memory GitHub API: create, get, merge, list and update pull requests; get and delete
  branches.
- `FrozenClock` — a deterministic clock (`start`, `heartbeat_interval=5`, `idle_threshold=60`): `now`, `advance`,
  `advance_heartbeat`, `is_idle`. Tests advance time explicitly instead of sleeping.

### `pyforge.testing_kit.branch_diff_guard`

The git mechanics of the fleet's whole-branch diff-guard meta-tests; each guard's policy stays in the test that owns
it. Every `git` call runs through `pyforge.core.process.PosixProcess`. A base ref that does not resolve skips the
calling test (`pytest.skip`) instead of raising; an `origin/<branch>` base is read by its full refname.

- `ORIGIN_MAIN` — `"refs/remotes/origin/main"`, every guard's default base.
- `PLATFORM_PYFORGE_IMPORTERS` — `frozenset[str]`: the four `src/platform/ingest/github_projects/` files of the dated
  pap:AD-2 carve-out (DW-steward-74-1), the one shared policy here; it only shrinks.
- `diff_text_since` — `(root, *, base=ORIGIN_MAIN, pathspec=None, require=None) -> str`: raw `git diff` text.
- `changed_paths_since` — `(root, *, base=ORIGIN_MAIN, pathspec=None, require=None, include_untracked=False,
  always_include=()) -> list[str]`: paths changed since `base`, sorted.
- `existed_at_ref` — `(root, path, *, ref=ORIGIN_MAIN) -> bool`: the path was already in `ref`'s tree.
- `pyforge_import_offenders` — `(paths, root) -> list[str]`: `"rel:lineno"` for each `import pyforge` / `from
  pyforge...` in the given Python files; a path in `PLATFORM_PYFORGE_IMPORTERS` is admitted.
- `commits_since` — `(root, *, base=ORIGIN_MAIN, pathspec=None, no_merges=True) -> list[str]`: full SHAs on
  `base..HEAD` touching `pathspec`.
- `commit_subject` — `(root, sha) -> str`.
- `commit_files` — `(root, sha) -> list[str]`.
- `unsanctioned_commits` — `(root, *, pathspec, changelog_path, base=ORIGIN_MAIN) -> list[str]`: commits touching
  `pathspec` that are not a sanctioned retro (subject `retro:` or `retro(<scope>):` and `changelog_path` moved in
  the same commit), plus uncommitted dirty paths under `pathspec`.

### `pyforge.testing_kit.cfe_surface`

The conda-forge-expert surface, defined once (Story 83.19); marshal's dispatch keeps a runtime mirror that its unit
suite holds to these definitions. Estate-bound: see `## Estate-bound members`.

- `SKILL_ROOT` — `".agents/skills/"`: where every skill's real folder is since steward Story 164.9.
- `PRE_MOVE_SKILL_ROOT` — `".claude/skills/"`: where a skill's folder was before that move (a harness link since).
- `CFE_CHANGELOG_PATH` — `".agents/skills/conda-forge-expert/CHANGELOG.md"`.
- `CFE_PRE_MOVE_PREFIX` — `".claude/skills/conda-forge-expert/"`: the skill's folder before the move, where a commit
  made before it names the skill's files.
- `CFE_CHANGELOG_PATHS` — the changelog today and before the move, `(CFE_CHANGELOG_PATH, CFE_PRE_MOVE_PREFIX +
  "CHANGELOG.md")`: a sanctioned `retro(cfe):` commit moved one of them.
- `CFE_SURFACE_PREFIXES` — the skill's real folder and the scripts tree, as path prefixes.
- `CFE_SURFACE_FILES` — the CFE MCP server, `.agents/mcp/conda_forge_server.py`, and the two harness links to the
  skill, each one tracked file.
- `CFE_PRE_MOVE_FILES` — the CFE MCP server's path before steward Story 168.1 moved it, `.claude/tools/conda_forge_server.py`, so a history reader still counts a commit there as on the surface.
- `CFE_GIT_PATHSPECS` — the whole surface as git pathspecs, for `unsanctioned_commits(pathspec=...)`.
- `is_cfe_surface_path` — `(path) -> bool`: the repository-relative path is on the surface.
- `is_cfe_commit_path` — `(path) -> bool`: a path a commit names is on the surface, in a commit made after the move
  or before it (the pre-move prefix counts).
- `changelog_paths` — `(changelog_path) -> frozenset[str]`: the path, and for a skill's changelog its path before the
  move (steward Story 164.11).

### `pyforge.testing_kit.cli_runner`

The CLI-runner family, seeded from Marshal's `mock_runner.py`, and the real-CLI invoker.

- `MockRunner` — a story or CLI runner with deterministic verdicts: `run`, `get_result`, `set_verdict`,
  `add_finding`, `reset`.
- `CliRunner` — an alias of `MockRunner`.
- `CliResult` — frozen dataclass `(exit_code: int, output: str)`; `output` is stdout then stderr.
- `invoke_cli` — `(main, argv) -> CliResult`: runs a station's `main(argv)` in-process; the exit code is the return
  value or `SystemExit.code` read the way `sys.exit` reads it (`None` is 0, an int is itself, anything else is
  printed to stderr and is 1); ANSI colour codes are stripped from the output; any other exception propagates.

### `pyforge.testing_kit.db_factory`

The DB-factory family, seeded from Marshal's `mock_supervisor.py` and the store factories of its archived
`tests/conftest.py`.

- `MockSupervisor` — a stateful supervised-run factory: `attach`, `detach`, `send_heartbeat`, `detect_idle`,
  `escalate`, `get_escalations`, `set_heartbeat_callback`.
- `RunStateFactory` — an alias of `MockSupervisor`.
- `LoopHome` — `(path)`: a loop home on disk. `LoopHome.provision(path)` creates `.bmad-loop/tier3` and
  `.bmad-loop/state.json` under `path`; `teardown` removes the tree and refuses while work is in progress.
- `RunJournal` — an append-only journal with deterministic serialization: `append`, `read_all`.
- `record_factory` — `(**fields) -> dict`: a plain progress, claim or notice shaped record.

### `pyforge.testing_kit.flags`

The feature-flag family (spec-feature-flag-governance FTFLAG-CAP-4, marshal Story 74.1): a flagged story runs with its flag
ON and again OFF through OpenFeature's client API and its `InMemoryProvider`.

- `F` — the `TypeVar` `flag_states` is typed with (bound to a callable).
- `ON` — `"on"`, the variant and pytest id of the ON state.
- `OFF` — `"off"`, the variant and pytest id of the OFF state.
- `FLAG_PROVIDER_FIXTURE` — `"flag_provider"`, the fixture's name.
- `installed_flags` — context manager `(values: Mapping[str, bool])`: installs an `InMemoryProvider` holding
  `values` as the default provider and puts the prior provider back on exit, even when the body raises; a value
  that is not a `bool` is refused with `ValueError`.
- `make_flag_provider_fixture` — `() -> fixture`: builds the `flag_provider` fixture (see `## Fixtures and markers`).
- `flag_states` — decorator `(key)`: runs the test twice, `key` ON then OFF (ids `on`, `off`).
- `flagd_tree` — `(tmp_path, flags: dict[str, str], *, name="flags.json") -> Path`: writes a flagd FILE tree in the
  shape of `src/platform/config/flags.json` (`flags` → key → `state`, `variants`, `defaultVariant`; no
  `metadata`); a non-dict mapping or a variant other than `on`/`off` is refused with `ValueError`.
- `assert_flag_off_verb` — `(main, verb, usage_code, *, args=()) -> CliResult`: asserts the OFF case of a flagged
  CLI verb: listed in `--help`, marked disabled on its own entry, and refusing with the station's usage code.

### `pyforge.testing_kit.page_object`

The page-object family, seeded from Marshal's `mock_worktree.py`.

- `BasePage` — a minimal page-object base: `is_valid`.
- `MockWorktree` — a navigable workspace without real git: `create`, `delete`, `is_valid`, `get_branch`.
- `WorktreePage` — a `BasePage` over a `MockWorktree`: `open`, `close`, `is_valid`.

### `pyforge.testing_kit.ticket_store`

The ticket-store family (spec-pyforge-testing-charter:TEST-CAP-8, marshal Story 139.3): a test describes the BMAD v7
planning store it needs and the kit writes it under a directory the test gives, so no station's test hand-writes a
`tickets.toml` and a change of the layout is one change of this module. Every path comes from
`pyforge.core.planning_store`; the module imports nothing but the standard library and `pyforge-core`, starts no
process, and never imports the ticket tree's script. This builder is the estate's one ticket-tree fixture: doctor's
Story 83.1 and scribe's Story 44.1 build their stores with it, so a change to these names is a change to theirs.
Marshal Story 139.23 added the fields a reader's fixture names (doctor's Epic 83, scribe's Story 44.1, herald's Epic
74, steward's Epic 165), each after Story 139.3's fields, keyword-usable, with a default that writes what Story 139.3
wrote.

- `Plan` — frozen dataclass `(status="ready-for-dev", frontmatter={}, body="")`: a ticket's plan, `<story file
  stem>-plan.md`, written with `title`, `ticket` and `status` and then the chosen keys; a chosen key that is one of
  those replaces it. A frontmatter value that is a list holding a mapping (a `deferred:` list) is written as a block
  list; `body` follows the frontmatter after one blank line.
- `Entry` — frozen dataclass `(id, title, type="story", after=(), risk=None, notes=(), v6_key=None, story=None,
  body="", plan=None, covers=(), table={}, listed=True, description=None, verify=None)`: one `[[entry]]` of an
  epic's `tickets.toml` (`description` and `verify` written as strings right after `title` when not `None`;
  `after`, `risk`, `notes`, `v6_key` and `covers` written when given; then the keys of `table`, such as `hitl`, a
  key of `table` that is one of those replacing it). `story=None` writes no story file (the script reads
  the ticket as `planned`); a mapping writes `<type>-<slug of the title>.md` with the keys the script's `pull` writes
  (`id`, `type`, `title`, `parent`, `after`, `hitl`) and then the mapping's own (`surface`, `difficulty` and a flag
  block among them), a nested mapping as a block; `body` follows the title heading. `listed=False` writes the story
  file and plan and no `[[entry]]` table: a plan no entry names, which the script lists under `problems` and skips.
- `Epic` — frozen dataclass `(id, title, entries=(), slug=None, description="", covers=(), frontmatter={}, body="",
  files={})`: one `[[epic]]` of an initiative's `tickets.toml` and its folder, `epic-<slug of the title>` unless `slug`
  is given. `covers` is written in both of the epic's places, its `[[epic]]` table and its file's frontmatter; the
  file's frontmatter then holds `frontmatter` (a key that is `type`, `title` or `covers` replaces it), and `body`
  follows its heading. `files` maps a path relative to the epic's folder to its text (a retrospective, a plan's
  `.patch`, a run folder's main file).
- `Initiative` — frozen dataclass `(name, epics=(), title=None, frontmatter={}, body="", memlog=None,
  deferred_work=None, files={})`: one initiative of the program, named as
  `pyforge.core.planning_store.initiative_dir` takes it (a station, short or `pyforge-`, or `guild`). Its ticket
  holds `frontmatter` after `type` and `title` (a mapping by Spec slug, such as `surface`, as a block) and `body`
  after its heading (the requirement lines and the `verified:` lines under them, as the test writes them); `memlog`
  and `deferred_work` are the text of `.memlog.md` and `deferred-work-ledger.md` beside the ticket; `files` maps a
  path relative to the initiative's folder to its text (`archive-v6/`, a Spec's companion folder, a run folder).
- `BuiltStore` — frozen dataclass `(root, store, initiatives, story_files, plans, epics={})`: what `build_store`
  wrote; `initiatives` maps each short name to its folder, `story_files` and `plans` map `<name>:<epic id>.<entry
  id>` to the file written, `epics` maps `<name>:<epic id>` to the epic's folder.
- `build_store` — `(root, initiatives, *, title="PyForge (kit)", files=None) -> BuiltStore`: writes the program file
  and its `tickets.toml` (the initiatives in the order given), each initiative's file and `tickets.toml`, each epic's
  file and `tickets.toml`, the story files and plans asked for, and, last, the files of each level's `files`
  (`files` here is relative to the program's folder, such as `migration-v6-v7/`); a file path that names a file the
  builder wrote replaces it. A name that is no initiative raises `pyforge.core.planning_store.PlanningStoreError`;
  two initiatives, epic ids, epic slugs, entry ids or story file names that are one, a frontmatter or table key that
  is not a plain name, a value that is not a string, an integer, a boolean, a list or a mapping, a file path that
  leaves its folder or names it (the message names the path) and a file text that is not a string raise
  `ValueError` before the store is used. A call that names no field of Story 139.23 writes byte for byte what Story
  139.3's builder wrote.
- `install_tickets_script` — `(root, source_root) -> Path`: copies the ticket tree's script, with the folder it sits
  in, from the checkout at `source_root` to `pyforge.core.planning_store.tickets_script(root)` and returns that
  path, so `pyforge.core.ticket_tree` can run it on the built store; `FileNotFoundError` when the checkout has none.

## Fixtures and markers

The kit registers no pytest plugin (no `pytest11` entry point): nothing reaches a station's tests until the station
imports the kit.

### Fixtures

- `flag_provider` — built by `make_flag_provider_fixture()`. A station binds it once in its `conftest.py`
  (`flag_provider = make_flag_provider_fixture()`), or a test using it fails with `fixture 'flag_provider' not
  found`. It installs the `InMemoryProvider` for the test and yields the `{key: bool}` mapping it was given
  (`request.param` when parametrized, empty otherwise).

### Markers

- `parametrize` — pytest's own, applied by `flag_states(key)`: `flag_provider` parametrized indirectly with
  `{key: True}` then `{key: False}`, ids `on` and `off`.
- `usefixtures` — pytest's own, applied by `flag_states(key)` with `flag_provider`, so a decorated test needs no
  argument.
- `unit` — declared by the kit's own suite (`pyproject.toml`, `[tool.pytest.ini_options]`): a fast unit test.
- `live_tree` — declared by the kit's own suite: a module that reads the repository outside the kit. `-m "not
  live_tree"` is the package half, which runs with no host package on the path (TEST-CAP-7); `-m live_tree` is the
  live-tree half; `pyforge-testing-kit-test` runs both.

## Run-dependencies

Declared in `pyproject.toml` (`[project] dependencies`) and `pixi.toml` (`[package.run-dependencies]`). The
stdlib-leaf premise of Q-26 was retired on 2026-09-30 (marshal Story 74.1).

- `pyforge-core` — `branch_diff_guard` runs every `git` call through `pyforge.core.process.PosixProcess`;
  `ticket_store` finds every path of the store it writes through `pyforge.core.planning_store`.
  `pyforge-core` does not depend on the kit.
- `openfeature-sdk` — `>=0.10.0`; `flags` installs its `InMemoryProvider`, imported inside the functions that need it.

`pytest` is imported inside the functions that need it (`make_flag_provider_fixture`, `flag_states` and
`branch_diff_guard`'s skip on a missing base ref) and is not declared: every consumer is itself a pytest test
module, and a bare `import pyforge.testing_kit` imports neither `pytest` nor `openfeature`.

## Estate-bound members

- `pyforge.testing_kit.cfe_surface` — names this repository's conda-forge-expert surface (the skill tree, its
  scripts tree, the CFE MCP server and the CFE `CHANGELOG.md`). It stays A-only with that surface: a root without
  conda-forge-expert does not rebuild it (DW-marshal-118-1-1; its expiry is mason:S-39.2).

## Python floor

`3.14` — `requires-python = ">=3.14"` in `pyproject.toml`; the kit's code and suite run on the estate's Python 3.14.
