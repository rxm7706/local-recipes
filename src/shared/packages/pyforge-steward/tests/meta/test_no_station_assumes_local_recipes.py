"""Steward Story 63.6 (STEWRD-CAP-152): no station code assumes
the `local-recipes` environment at runtime.

Operator ruling 2026-09-20: `local-recipes` is the recipe factory -- 10 GB,
"much larger and too big to be used as the default runtime environment" --
and only `pyforge-guild`, the bare-minimum default, exists where station
code runs. A shell-out to `pixi run -e local-recipes ...` or a path under
`.pixi/envs/local-recipes/...` therefore works only on a machine that
happens to carry the factory env beside the checkout (the primary checkout
did; every fresh worktree and every dispatch clone did not -- the
2026-09-20 audit found marshal `cli/watch.py`, `core/gate.py`,
`adapters/scribe_cli.py`, herald `deck_pipeline.py`, `sync_all.py` and
steward `provision.py`, `upgrade.py`, `suite.py` all doing it).

The guard reads every station package's `src/` with `ast` and inspects
STRING CONSTANTS only: an argv element, a path literal or a message that
names the factory env is a finding; a docstring is prose about the past and
is exempt (`ast.get_docstring` on module / class / function bodies). Comments
never reach the AST. `urn:local-recipes:...` schema ids and the GitHub
`rxm7706/local-recipes` repo slug are the repository's NAME, not the env,
and are excluded by pattern.
"""

from __future__ import annotations

import ast
import re
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

_HERE = Path(__file__).resolve()
ROOT = next(p for p in _HERE.parents if (p / "pixi.toml").is_file() and (p / "AGENTS.md").is_file())
PACKAGES = ROOT / "src" / "shared" / "packages"
FIXTURE_PACKAGES = Path(__file__).resolve().parent.parent / "fixtures" / "cross_station" / "packages"

#: A string constant that reaches the factory env at runtime.
_RUNTIME_REF = re.compile(
    r"(\.pixi/envs/local-recipes|(^|\s|\")-e[\s\",]+local-recipes\b|pixi\s+install\s+-e\s+local-recipes\b)"
)
#: The repository's own name in a schema id or a GitHub slug -- not the env.
_NAME_NOT_ENV = re.compile(r"(urn:local-recipes:|rxm7706/local-recipes|github\.com/[^/]+/local-recipes)")


def _docstring_nodes(tree: ast.AST) -> set[int]:
    """Line numbers of every docstring constant in ``tree``."""
    lines: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = getattr(node, "body", None)
            if (
                body
                and isinstance(body[0], ast.Expr)
                and isinstance(body[0].value, ast.Constant)
                and isinstance(body[0].value.value, str)
            ):
                lines.add(body[0].value.lineno)
    return lines


def _runtime_offenders(py_file: Path) -> list[tuple[int, str]]:
    text = py_file.read_text(encoding="utf-8")
    try:
        tree = ast.parse(text)
    except SyntaxError:  # pragma: no cover - a broken file is another test's finding
        return []
    exempt = _docstring_nodes(tree)
    found: list[tuple[int, str]] = []
    for node in ast.walk(tree):
        # An argv list holds `"-e"` and `"local-recipes"` as two constants: flag the
        # pair. A bare `"local-recipes"` elsewhere is usually the REPO or cutover-root
        # NAME (`CUTOVER_VARIANTS = ("local-recipes", "foundry")`), not the env.
        if isinstance(node, (ast.List, ast.Tuple)):
            elts = node.elts
            for a, b in zip(elts, elts[1:]):
                if (
                    isinstance(a, ast.Constant)
                    and a.value == "-e"
                    and isinstance(b, ast.Constant)
                    and b.value == "local-recipes"
                    and b.lineno not in exempt
                ):
                    found.append((b.lineno, "-e local-recipes (argv)"))
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.lineno not in exempt:
            value = node.value
            if "local-recipes" in value and _RUNTIME_REF.search(value) and not _NAME_NOT_ENV.search(value):
                found.append((node.lineno, value.strip()[:100]))
    return sorted(set(found))


def _station_src_dirs() -> list[Path]:
    from pyforge.steward.narrowed_gates import remaining_checks_narrowed

    dirs = sorted(p / "src" for p in PACKAGES.glob("pyforge-*") if (p / "src").is_dir())
    # Flag on: foreign fixture inputs join the scan; real station src/ stays in scope
    # so a runtime `local-recipes` reference in a live package is still a finding.
    if remaining_checks_narrowed() and FIXTURE_PACKAGES.is_dir():
        dirs.extend(sorted(p / "src" for p in FIXTURE_PACKAGES.glob("pyforge-*") if (p / "src").is_dir()))
    return dirs


def test_every_station_has_a_src_tree_to_scan() -> None:
    assert len(_station_src_dirs()) >= 10, _station_src_dirs()


@pytest.mark.parametrize("src_dir", _station_src_dirs(), ids=lambda p: p.as_posix())
def test_no_station_src_reaches_the_local_recipes_env_at_runtime(src_dir: Path) -> None:
    offenders: list[str] = []
    for py_file in sorted(src_dir.rglob("*.py")):
        for lineno, value in _runtime_offenders(py_file):
            offenders.append(f"{py_file}:{lineno}: {value!r}")
    assert not offenders, (
        "station code reaches the `local-recipes` env, which does not exist at runtime "
        "(only `pyforge-guild` does -- operator ruling 2026-09-20, spec-pyforge-steward CAP-152); "
        "shell to `-e pyforge-guild` (register the task in `guild-tasks` with its deps in the Guild feature) "
        "or read `.pixi/envs/pyforge-guild/...`:\n  " + "\n  ".join(offenders)
    )


def test_guard_sees_an_argv_and_a_path_but_not_a_docstring(tmp_path: Path) -> None:
    sample = tmp_path / "sample.py"
    sample.write_text(
        '"""Run: pixi run -e local-recipes publish -- prose about the past."""\n'
        'ARGV = ["pixi", "run", "-e", "local-recipes", "bmad-loop", "list"]\n'
        'BIN = ".pixi/envs/local-recipes/bin"\n'
        'SCHEMA_ID = "urn:local-recipes:pyforge-doctor:report-schema"\n'
        'REPO = "rxm7706/local-recipes"\n'
        'def f():\n    """pixi install -e local-recipes -- also prose."""\n    return "-e local-recipes"\n',
        encoding="utf-8",
    )
    hits = sorted(line for line, _ in _runtime_offenders(sample))
    assert hits == [2, 3, 8], hits


# --- steward Story 159.1 (STEWRD-CAP-187): the repository-scope guard -------------------------------
#
# The station guard above reads station `src/` only. Nothing the estate runs may invoke `local-recipes` (operator
# ruling 1 of 2026-12-03; the environment stays defined as the operator's personal lab), so this guard reads the
# whole tracked tree's executable and configuration text: Python string constants (docstrings exempt, comments never
# reach the AST), shell, YAML, TOML and JSON lines with their comments stripped. Prose (`.md`), archives, Tier-2
# planning artifacts, harness-owned operator records and generated locks are not read; Story 159.4's sweep keeps the
# prose accurate.

#: An active reference: an `-e`/`--environment` argument, a path under the environment's prefix, a workflow or task
#: that names it as the environment to run in.
_ACTIVE_REF = re.compile(
    r"(\.pixi/envs/local-recipes\b"
    r"|(?:^|[\s\"'\[,(=`])-e[\s\"',=]*local-recipes\b"
    r"|--environment[\s\"',=]+local-recipes\b"
    r"|\benvironments?\s*[:=]\s*\[?[^\n#]*\blocal-recipes\b"
    r"|\benvironment\s*=\s*[\"']local-recipes[\"'])"
)
#: An `environments:` key whose value is a block below it: a folded or literal scalar (`>-`, `|`) or a YAML list.
_BLOCK_KEY = re.compile(r"\benvironments?\s*:\s*(?:[>|][-+]?)?\s*$")
#: The environment's name as one word of such a block (`local-recipes`, `- local-recipes`).
_BLOCK_ENV = re.compile(r"^\s*(?:-\s*)?[\"']?local-recipes[\"']?\s*$")
_SCANNED_SUFFIXES = frozenset({".py", ".sh", ".bash", ".yml", ".yaml", ".toml", ".json", ".cfg", ".ini"})
#: Not executable or configuration text the estate runs: archives, Tier-2 planning artifacts, harness-owned operator
#: records, frozen skill snapshots, decks, and generated locks.
_NOT_SCANNED_PREFIXES = (
    "archive/",
    "_bmad-output/",
    ".bmad-loop/",
    "presentations/",
)
_NOT_SCANNED_FILES = frozenset({"pixi.lock", "environment.yaml"})
#: Files that name the environment on purpose, each with its reason. Nothing else may.
_EXEMPT: dict[str, str] = {
    "src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py": (
        "this guard, its pattern and its planted fixtures"
    ),
    "docs/governance/machine-readiness.yaml": (
        "the `tool-entry-in-factory-env` row names the environment's prefix to find an operator's tool entry under it"
    ),
    "src/shared/packages/pyforge-steward/tests/unit/test_machine.py": (
        "the `tool-entries` probe's planted tool configs, whose commands sit under the prefix on purpose"
    ),
    "tests/scripts/test_pre_shell_hook.py": (
        "the hook's planted commands: an outward submission run through any environment, `local-recipes` included"
    ),
    "tests/scripts/test_deck_facts.py": (
        "a planted pixi.lock whose `local-recipes` environment holds a second bmad-loop version, as the real lock does, "
        "so the test shows deck_facts takes the Guild environment's"
    ),
    "src/shared/packages/pyforge-steward/tests/meta/test_marp_in_guild_env_story_63_8.py": (
        "the pattern that keeps a Guild task's usage line from naming the lab environment"
    ),
    "src/shared/packages/pyforge-marshal/tests/meta/test_spec_names_live_paths.py": (
        "a Spec citation (spec-pyforge-marshal CAP-263) quoted as the path it names"
    ),
    "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification_live_tree.py": (
        "a recorded Story 27.3 verification replay's stderr"
    ),
    "tests/scripts/fixtures/cursor_hooks/live-payloads-158-7-2026.12.02-8b70b6c-probe.json": (
        "a captured Story 158.7 live Cursor hook payload, whose MCP launch command is `.cursor/mcp.json` as it stood "
        "before Epic 159"
    ),
}


def _strip_comment(line: str) -> str:
    """``line`` up to a `#` that is outside quotes (shell, YAML, TOML, INI)."""
    quote = ""
    for index, char in enumerate(line):
        if quote:
            if char == quote:
                quote = ""
        elif char in ("'", '"'):
            quote = char
        elif char == "#" and (index == 0 or line[index - 1].isspace()):
            return line[:index]
    return line


def _active_refs(path: Path, rel: str) -> list[tuple[int, str]]:
    """Every active reference to the environment in one tracked file, as ``(line, text)``."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError, UnicodeDecodeError:
        return []
    if "local-recipes" not in text:
        return []
    if rel.endswith(".py"):
        try:
            tree = ast.parse(text)
        except SyntaxError:  # pragma: no cover - a broken file is another test's finding
            return []
        exempt = _docstring_nodes(tree)
        found: list[tuple[int, str]] = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.List, ast.Tuple)):
                for a, b in zip(node.elts, node.elts[1:]):
                    if (
                        isinstance(a, ast.Constant)
                        and a.value in ("-e", "--environment")
                        and isinstance(b, ast.Constant)
                        and b.value == "local-recipes"
                        and b.lineno not in exempt
                    ):
                        found.append((b.lineno, f"{a.value} local-recipes (argv)"))
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.lineno not in exempt:
                value = node.value
                if "local-recipes" in value and _ACTIVE_REF.search(value) and not _NAME_NOT_ENV.search(value):
                    found.append((node.lineno, value.strip()[:100]))
        return sorted(set(found))
    found = []
    strip = not rel.endswith(".json")
    block: int | None = None  # the indent of an `environments:` key whose value continues on the lines below
    for number, line in enumerate(text.splitlines(), 1):
        code = _strip_comment(line) if strip else line
        indent = len(code) - len(code.lstrip())
        if block is not None and code.strip():
            if indent > block:
                if _BLOCK_ENV.search(code):
                    found.append((number, code.strip()[:100]))
                continue
            block = None
        if _BLOCK_KEY.search(code):
            block = indent
            continue
        if "local-recipes" in code and _ACTIVE_REF.search(code) and not _NAME_NOT_ENV.search(code):
            found.append((number, code.strip()[:100]))
    return found


def _scanned(rel: str, path: Path) -> bool:
    if rel in _NOT_SCANNED_FILES or rel.startswith(_NOT_SCANNED_PREFIXES):
        return False
    if path.suffix in _SCANNED_SUFFIXES:
        return True
    if path.suffix == "" and path.is_file():
        try:
            with path.open("rb") as handle:
                return handle.read(2) == b"#!"
        except OSError:
            return False
    return False


def _tracked_files() -> list[str]:
    result = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"], capture_output=True, check=True, timeout=120)
    return sorted(name for name in result.stdout.decode("utf-8").split("\0") if name)


def test_no_tracked_file_invokes_the_local_recipes_env() -> None:
    offenders: list[str] = []
    for rel in _tracked_files():
        if rel in _EXEMPT:
            continue
        path = ROOT / rel
        if not _scanned(rel, path):
            continue
        for number, text in _active_refs(path, rel):
            offenders.append(f"{rel}:{number}: {text!r}")
    assert not offenders, (
        f"{len(offenders)} active reference(s) to the `local-recipes` environment, which nothing the estate runs may "
        "invoke (spec-pyforge-steward CAP-187; it stays defined as the operator's personal lab): run the recipe "
        "factory's tasks in `-e cfe` and Guild tasks in `-e pyforge-guild`:\n  " + "\n  ".join(offenders)
    )


def test_every_exemption_names_a_tracked_file_that_still_names_the_env() -> None:
    tracked = set(_tracked_files())
    stale = [rel for rel in _EXEMPT if rel not in tracked]
    assert not stale, f"exemptions for files that are gone: {stale}"
    # An exemption outlives its reason once the file no longer cites the environment (the review of steward Epic 159).
    idle = [rel for rel in _EXEMPT if not _active_refs(ROOT / rel, rel)]
    assert not idle, f"exemptions for files that no longer name the environment: {idle}"


def test_repo_guard_reads_code_and_config_but_not_prose(tmp_path: Path) -> None:
    planted = {
        "argv.py": (
            '"""pixi run -e local-recipes test -- a docstring is prose."""\n'
            'ARGV = ["pixi", "run", "-e", "local-recipes", "test-ci"]\n'
            "# pixi run -e local-recipes test -- a comment never reaches the AST\n"
            'REPO = "rxm7706/local-recipes"\n',
            [2],
        ),
        "workflow.yml": (
            "jobs:\n"
            "  net:\n"
            "    steps:\n"
            "      # environments: local-recipes -- a comment\n"
            "      - uses: prefix-dev/setup-pixi@v0\n"
            "        with:\n"
            "          environments: local-recipes\n"
            "      - run: pixi run --frozen -e local-recipes test-ci  # trailing comment\n"
            "      - uses: prefix-dev/setup-pixi@v0\n"
            "        with:\n"
            "          environments: >-\n"
            "            pyforge-guild\n"
            "            local-recipes\n"
            "          cache: true\n"
            "      - run: pixi run -elocal-recipes test-ci\n"
            "      - run: echo local-recipes is the lab\n",
            [7, 8, 13, 15],
        ),
        "list.yaml": (
            "environments:\n  - cfe\n  - local-recipes\nname: rxm7706/local-recipes\n",
            [3],
        ),
        "mcp.json": (
            '{"mcpServers": {"cf": {"command": "pixi", "args": ["run", "-e", "local-recipes", "python", "x.py"]}}}\n',
            [1],
        ),
        "tasks.toml": (
            '# depends-on = [{ task = "t", environment = "local-recipes" }]\n'
            'pr = { depends-on = [{ task = "test-ci", environment = "local-recipes" }] }\n'
            'python = ".pixi/envs/local-recipes/bin/python"\n',
            [2, 3],
        ),
        "build.sh": (
            "#!/usr/bin/env bash\n"
            "# reads .pixi/envs/local-recipes/conda_build_config.yaml -- a comment\n"
            'CBC=".pixi/envs/local-recipes/conda_build_config.yaml"\n',
            [3],
        ),
    }
    for name, (body, expected) in planted.items():
        path = tmp_path / name
        path.write_text(body, encoding="utf-8")
        assert _scanned(name, path), name
        hits = [number for number, _ in _active_refs(path, name)]
        assert hits == expected, (name, hits)
