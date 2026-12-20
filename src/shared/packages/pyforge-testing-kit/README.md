# pyforge-testing-kit

General documentation (architecture, operations, how-tos): docs/MAP.md at the repository root.

Shared test-support kit for PyForge stations (FR-130 / Story 19.2). Four
mock families, seeded from Marshal's already-real mocks rather than rewritten,
a fifth, the feature-flag family (FTFLAG-CAP-4), a sixth,
the ticket-store family (TEST-CAP-8), and two shared
guard helpers:

| Family | Module | Seed |
|--------|--------|------|
| CLI-runner (`MockRunner`; `invoke_cli` / `CliResult`, which run a station's `main(argv)` in-process and return its exit code and output) | `pyforge.testing_kit.cli_runner` | `mock_runner.py` |
| page-object | `pyforge.testing_kit.page_object` | `mock_worktree.py` |
| DB-factory | `pyforge.testing_kit.db_factory` | `mock_supervisor.py` + conftest store factories |
| auth/HTTP/time | `pyforge.testing_kit.auth_http_time` | `mock_github_api.py` + supervisor timing |
| feature-flag | `pyforge.testing_kit.flags` | `src/platform/tests/test_openfeature_file_flags.py`'s hand-written flagd tree |
| ticket-store (a small BMAD v7 planning store under a directory the test gives; marshal Story 139.3) | `pyforge.testing_kit.ticket_store` | the layout `_bmad/method/scripts/tickets.py` reads, paths from `pyforge.core.planning_store` |
| branch diff guard (the git mechanics of the fleet's whole-branch diff-guard meta-tests: files and commits changed since `origin/main`, skipping loudly when the base ref is absent) | `pyforge.testing_kit.branch_diff_guard` | the stations' own copies (retro-pyforge-steward-2026-09-04 action item 11) |
| CFE surface (this repository's conda-forge-expert paths, for `unsanctioned_commits`; estate-bound, so it stays A-only) | `pyforge.testing_kit.cfe_surface` | `scripts/mason_cfe_surface_check.py`'s surface (Story 83.19) |

The public surface (every module and public name, the fixtures and markers, the
run-dependencies, the estate-bound members and the Python floor) is written down in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-testing-charter/contract.md`
(TEST-CAP-6); `tests/meta/test_public_contract.py` fails
when the kit and that file differ, so a change to the surface edits both.

**Q-26 decision:** own package (not `pyforge.core.testing`) — keeps
test-only fixtures out of every station's runtime `pyforge-core` install. The
kit itself depends on `pyforge-core` (its git calls run through
`pyforge.core.process`) and on `openfeature-sdk` (the flag family); `pyforge-core`
does not depend on the kit.

## Feature-flag family

Run a flagged story in both flag states through OpenFeature's `InMemoryProvider`
(FTFLAG-CAP-4). Bind the fixture once in the station's
`conftest.py`, or a test using it fails with `fixture 'flag_provider' not found`:

```python
# conftest.py
from pyforge.testing_kit import make_flag_provider_fixture

flag_provider = make_flag_provider_fixture()

# a test module
from pyforge.testing_kit import assert_flag_off_verb, flag_states


@flag_states("pyforge.example.thing")  # runs twice: ids `on` and `off`
def test_the_capability(): ...


def test_the_verb_when_its_flag_is_off():
    assert_flag_off_verb(main, "thing", usage_code)  # listed in --help as disabled; exits with usage_code
```

For integration tests, and for Playwright against a server started on it,
`flagd_tree(tmp_path, {"pyforge.example.thing": "off"})` writes a temporary flagd
FILE tree in the shape of `src/platform/config/flags.json` and returns its path.

## Ticket-store family

A test that needs a planning store describes it and the kit writes it, so no
station's test hand-writes a `tickets.toml` (`spec-pyforge-testing-charter`
CAP-8). Import the names from the module; the package does not re-export them.

```python
from pyforge.core import ticket_tree
from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store, install_tickets_script

store = build_store(tmp_path, [
    Initiative("marshal", epics=(
        Epic(1, "The resolver", entries=(
            Entry(1, "Build the resolver", v6_key="1-1-build-the-resolver",
                  story={"surface": ["src/a.py"], "difficulty": "high"}, plan=Plan("done")),
            Entry(2, "Build the reader", after=(1,), notes=("needs: doctor:1.1",)),
        )),
    )),
    Initiative("guild"),
])
ticket_tree.read_statuses(tmp_path, "marshal")  # rows "1.1" done, "1.2" planned; no process

install_tickets_script(tmp_path, repo_root)  # copy the script in to run it (a live-tree test)
ticket_tree.status(tmp_path, "marshal")
```

`store.story_files` and `store.plans` map `marshal:1.1` to the file written, so a
test can change one after the build. The script runs through `uv`, which reads
its `pyyaml` dependency from the network or `uv`'s cache.

A reader's fixture (marshal Story 139.23) names what else it needs, each a
keyword field whose default writes nothing more:

```python
build_store(tmp_path, [
    Initiative("doctor",
        frontmatter={"status": "in-progress", "surface": {"spec-pyforge-doctor": ["src/a.py"]}},
        body="## Requirements\n\n- DOCTOR-CAP-1: one\n  verified: 2026-12-12 `src/a.py:1`\n",
        memlog="- (decision) one adapter.\n", deferred_work="# Deferred Work\n",
        files={"archive-v6/epics.md": "# v6\n", "spec-pyforge-doctor/contract.md": "# Contract\n"},
        epics=(
            Epic(1, "Readers", slug="epic-readers", covers=("DOCTOR-CAP-1",),
                 frontmatter={"status": "in-progress"}, body="## Description\n\nThe readers.\n",
                 files={"epic-readers-retrospective.md": "# Retro\n", "tickets/story-read-plan.patch": "diff\n"},
                 entries=(
                     Entry(1, "Read", covers=("DOCTOR-CAP-1",), description="d", verify="v",
                           plan=Plan("done", {"deferred": [{"summary": "s", "location": "src/a.py:1"}]},
                                     body="## Intent\n\nDOCTOR-CAP-1 is read.\n")),
                     Entry(9, "Gone", plan=Plan("done"), listed=False),  # a plan no entry names
                 )),
        )),
], files={"migration-v6-v7/migration-v6-v7.md": "# Migration\n"})
```

An epic's `covers` lands in its `[[epic]]` table and its file; an entry's
`description` and `verify` follow its `title` in the epic's `tickets.toml`; `table`
adds any other key of the entry table; a list that holds
a mapping is written as a block list; `files` paths are relative to the program's
folder, the initiative or the epic, and one that leaves its folder raises
`ValueError` naming it. `store.epics` maps `doctor:1` to the epic's folder.

## Develop

Run from the repository root:

```bash
pixi run -e pyforge-testing-kit pyforge-testing-kit-test
```

That task runs the whole suite. It has two halves (`spec-pyforge-testing-charter`
CAP-7): a module that reads the repository outside the kit (the portal-and-CLI
header contract, the lane wiring, the platform flag tree, the contract check)
carries `pytestmark = pytest.mark.live_tree`. The package half runs with no host
package on the path; the live-tree half needs django-pyforge on `PYTHONPATH`:

```bash
pixi run -e pyforge-testing-kit pyforge-testing-kit-package-test
pixi run -e pyforge-testing-kit pyforge-testing-kit-live-test
```
