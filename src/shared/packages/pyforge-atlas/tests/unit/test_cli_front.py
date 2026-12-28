"""atlas Story 33.3 (ATLAS-CAP-74): the CLI's front answers without the pipeline engine.

A plain ``pyforge-atlas`` install carries pyforge-core alone; Kedro and the libraries atlas's pipelines import are the
``kedro`` extra. Without them, ``--version``, ``--help`` and the bare listing still answer, from the front's verb table,
and a verb runs in ``-e pyforge-atlas`` when that environment is installed (CORE-CAP-18's ``rerun_argv``), or is refused
naming it. Each case runs in a child interpreter whose engine imports fail, as in the session default.
"""

from __future__ import annotations

import ast
import os
import subprocess
import sys
from pathlib import Path

from kedro.framework.cli.project import project_group

from pyforge.atlas import cli_front

# The import names of the `kedro` extra's distributions: none may load for the front to answer.
ENGINE_IMPORTS = (
    "kedro", "kedro_datasets", "kedro_dagster", "pandas", "pyarrow", "numpy", "yaml", "pydantic", "attr", "duckdb",
    "ibis", "pandera", "filelock", "vizro", "dagster", "openlineage", "opentelemetry", "a2a", "bs4", "brotli",
)  # fmt: skip

_CHILD = """
import sys

class _NoEngine:
    def find_spec(self, name, path=None, target=None):
        if name.split(".")[0] in {blocked!r}:
            raise ModuleNotFoundError(f"No module named {{name!r}}", name=name)
        return None

sys.meta_path.insert(0, _NoEngine())
from pyforge.atlas.__main__ import main
code = main(sys.argv[1:])
loaded = sorted(n for n in sys.modules if n.split(".")[0] in {blocked!r})
assert not loaded, loaded
raise SystemExit(code)
"""


def _front(
    args: list[str], *, env: dict[str, str] | None = None, cwd: Path | None = None
) -> subprocess.CompletedProcess:
    child_env = {k: v for k, v in os.environ.items() if not k.startswith(("PIXI_", "PYFORGE_FRONT_DOOR"))}
    child_env.update(env or {})
    return subprocess.run(
        [sys.executable, "-c", _CHILD.format(blocked=set(ENGINE_IMPORTS)), *args],
        capture_output=True,
        text=True,
        check=False,
        env=child_env,
        cwd=cwd,
        timeout=60,
    )


def test_the_front_verb_table_is_kedros() -> None:
    """One source per fact: the table the front prints is held to Kedro's live project commands."""
    assert cli_front.VERBS == {
        name: command.get_short_help_str(limit=1000) for name, command in project_group.commands.items()
    }


def test_version_answers_without_the_engine(tmp_path: Path) -> None:
    done = _front(["--version"], cwd=tmp_path)
    assert done.returncode == 0, done.stderr
    assert done.stdout.startswith("pyforge-atlas ")


def test_help_lists_every_verb_without_the_engine(tmp_path: Path) -> None:
    done = _front(["--help"], cwd=tmp_path)
    assert done.returncode == 0, done.stderr
    for verb, summary in cli_front.VERBS.items():
        assert verb in done.stdout and summary in done.stdout
    assert "kedro" in done.stdout


def test_a_bare_call_lists_the_verbs_and_exits_with_usage(tmp_path: Path) -> None:
    """As Click's group does with the engine: help, never a run, exit 2."""
    done = _front([], cwd=tmp_path)
    assert done.returncode == 2
    for verb in cli_front.VERBS:
        assert verb in done.stdout


def test_a_verb_is_refused_naming_the_atlas_environment(tmp_path: Path) -> None:
    """Outside a pixi workspace nothing can run it: the refusal names the command and the extra."""
    done = _front(["run", "--pipelines", "core"], cwd=tmp_path)
    assert done.returncode == 2
    assert "pixi run -e pyforge-atlas pyforge atlas run --pipelines core" in done.stderr
    assert "pyforge-atlas[kedro]" in done.stderr


def test_an_unknown_verb_is_a_usage_error(tmp_path: Path) -> None:
    done = _front(["nosuch"], cwd=tmp_path)
    assert done.returncode == 2
    assert "no such command 'nosuch'" in done.stderr


def test_a_verb_runs_in_the_atlas_environment_when_it_is_installed(tmp_path: Path) -> None:
    """CORE-CAP-18's re-run: the child is `pixi run --as-is -x … -e pyforge-atlas pyforge atlas <verb> …`, carries the
    loop guard, and its exit code is the front's."""
    (tmp_path / "pixi.toml").write_text("[workspace]\n", encoding="utf-8")
    (tmp_path / ".pixi" / "envs" / "pyforge-atlas" / "conda-meta").mkdir(parents=True)
    fake_pixi = tmp_path / "pixi"
    fake_pixi.write_text(
        f"#!{sys.executable}\nimport os, sys\nprint(os.environ.get('PYFORGE_FRONT_DOOR_RERUN'), *sys.argv[1:])\n"
        "raise SystemExit(7)\n",
        encoding="utf-8",
    )
    fake_pixi.chmod(0o755)
    environ = {
        "PIXI_WORKSPACE_ROOT": str(tmp_path),
        "PIXI_WORKSPACE_MANIFEST": str(tmp_path / "pixi.toml"),
        "PIXI_EXE": str(fake_pixi),
    }
    done = _front(["run", "--pipelines", "core"], env=environ, cwd=tmp_path)
    assert done.returncode == 7, done.stderr
    assert done.stdout.startswith("1 run --as-is -x --manifest-path ")
    assert done.stdout.rstrip().endswith("-e pyforge-atlas pyforge atlas run --pipelines core")
    assert "running it in -e pyforge-atlas" in done.stderr


def test_a_re_run_that_cannot_launch_fails_in_one_line(tmp_path: Path) -> None:
    """pyforge-core's process port starts the child: a pixi that cannot launch is one line and exit 1, never a
    traceback."""
    (tmp_path / "pixi.toml").write_text("[workspace]\n", encoding="utf-8")
    (tmp_path / ".pixi" / "envs" / "pyforge-atlas" / "conda-meta").mkdir(parents=True)
    broken_pixi = tmp_path / "pixi"
    broken_pixi.write_text(f"#!{tmp_path / 'no-such-interpreter'}\n", encoding="utf-8")
    broken_pixi.chmod(0o755)
    environ = {
        "PIXI_WORKSPACE_ROOT": str(tmp_path),
        "PIXI_WORKSPACE_MANIFEST": str(tmp_path / "pixi.toml"),
        "PIXI_EXE": str(broken_pixi),
    }
    done = _front(["run"], env=environ, cwd=tmp_path)
    assert done.returncode == 1, done.stderr
    assert "Traceback" not in done.stderr
    assert done.stderr.strip().splitlines()[-1].startswith("pyforge-atlas: ")


def _imports_the_engine(module: Path) -> bool:
    """Whether ``module`` imports Kedro anywhere, inside a function included."""
    for node in ast.walk(ast.parse(module.read_text(encoding="utf-8"))):
        names = [a.name for a in node.names] if isinstance(node, ast.Import) else []
        if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            names = [node.module]
        if any(name.split(".")[0] == cli_front.ENGINE_MODULE for name in names):
            return True
    return False


def test_one_adapter_is_the_cli_module_that_imports_the_engine() -> None:
    """The entry point and the front name no engine; the Kedro launch is one adapter, so a second engine is a second
    adapter and a second extra, with no front change."""
    package = Path(cli_front.__file__).parent
    assert not _imports_the_engine(package / "__main__.py")
    assert not _imports_the_engine(package / "cli_front.py")
    assert _imports_the_engine(package / "engine_kedro.py")
