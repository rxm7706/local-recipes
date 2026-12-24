"""`recipe-generator.py` installs only the recipes its own rattler-build run produced.

The CRAN, CPAN and LuaRocks subcommands hand the work to
`rattler-build generate-recipe`. The helper behind them used to run the tool inside
the output folder and then take the newest `*/recipe.yaml` there as the result. A
run that wrote nothing (LuaRocks prints its recipe by default) therefore picked a
recipe that was already in the folder, rewrote its first line and replaced its
`conda-forge.yml`.

The stub below stands in for rattler-build and follows what the real 0.81.0 binary
did on 2026-12-23: `cran -w` and `cpan -w` write `<name>/recipe.yaml` under the
working directory, and `luarocks` prints the recipe unless `--write-to` names
something other than `.`. With `--tree` it skips a dependency whose folder exists
under its working directory (`cran.rs`, read at v0.82.0).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

_STUB = r'''
import os
import sys
from pathlib import Path

RECIPE = """schema_version: 1

context:
  version: "1.0.0"

package:
  name: {name}
  version: ${{{{ version }}}}

build:
  number: 0
"""


def main() -> int:
    args = sys.argv[1:]
    assert args[0] == "generate-recipe", args
    ecosystem, rest = args[1], args[2:]
    mode = os.environ.get("STUB_RATTLER_MODE", "real")
    cwd_log = os.environ.get("STUB_RATTLER_CWD_LOG")
    if cwd_log:
        Path(cwd_log).write_text(os.getcwd(), encoding="utf-8")
    if mode == "fail":
        print("stub: upstream lookup failed", file=sys.stderr)
        return 3
    if mode == "nothing":
        return 0

    write_to = "."
    if "--write-to" in rest:
        write_to = rest[rest.index("--write-to") + 1]
    package = rest[-1]
    if ecosystem == "luarocks":
        names = [package]
        writes = write_to != "."
    else:
        prefix = "r-" if ecosystem == "cran" else "perl-"
        names = [prefix + package.lower().replace("::", "-")]
        if "--tree" in rest or "-t" in rest:
            names.append(prefix + "dependency")
        writes = "-w" in rest
    override = os.environ.get("STUB_RATTLER_NAME")
    if override:
        names = [override]

    for position, name in enumerate(names):
        text = RECIPE.format(name=name)
        if writes and position > 0 and Path(name).exists():
            continue  # rattler-build skips a dependency whose folder exists in its working directory
        if writes:
            target = Path(name) / "recipe.yaml"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
        else:
            sys.stdout.write(text)
    return 0


sys.exit(main())
'''

_OTHER_RECIPE = b"schema_version: 1\n\npackage:\n  name: other\n  version: 1.0.0\n"
_OTHER_CFY = b"# tuned by hand\nbot:\n  automerge: false\n"
_HEADER = "# yaml-language-server: $schema="


@pytest.fixture
def stub_rattler(tmp_path, monkeypatch):
    """Put a stand-in `rattler-build` first on PATH; return the env setter."""
    bin_dir = tmp_path / "stub-bin"
    bin_dir.mkdir()
    stub_py = bin_dir / "stub_rattler.py"
    stub_py.write_text(_STUB, encoding="utf-8")
    launcher = bin_dir / "rattler-build"
    launcher.write_text(
        f'#!/bin/sh\nexec "{sys.executable}" "{stub_py}" "$@"\n', encoding="utf-8"
    )
    launcher.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}")
    for var in ("STUB_RATTLER_MODE", "STUB_RATTLER_NAME", "STUB_RATTLER_CWD_LOG"):
        monkeypatch.delenv(var, raising=False)
    return monkeypatch.setenv


@pytest.fixture
def output_dir(tmp_path) -> Path:
    """An output folder that already holds another, hand-kept recipe."""
    out = tmp_path / "recipes"
    (out / "other").mkdir(parents=True)
    (out / "other" / "recipe.yaml").write_bytes(_OTHER_RECIPE)
    (out / "other" / "conda-forge.yml").write_bytes(_OTHER_CFY)
    return out


@pytest.fixture
def generator(load_module):
    return load_module("recipe-generator.py")


def _tree(root: Path) -> dict[str, bytes]:
    return {
        str(path.relative_to(root)): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


_OTHER_TREE = {"other/conda-forge.yml": _OTHER_CFY, "other/recipe.yaml": _OTHER_RECIPE}

_RUNS = [
    pytest.param("cran", ["-w", "glue"], "r-glue", id="cran"),
    pytest.param("cpan", ["-w", "Try::Tiny"], "perl-try-tiny", id="cpan"),
    pytest.param("luarocks", ["lua-cjson"], "lua-cjson", id="luarocks"),
]


@pytest.mark.parametrize(("ecosystem", "args", "_name"), _RUNS)
def test_a_run_that_produces_nothing_fails_and_changes_no_recipe(
    generator, stub_rattler, output_dir, ecosystem, args, _name
):
    stub_rattler("STUB_RATTLER_MODE", "nothing")

    with pytest.raises(RuntimeError, match="did not produce a recipe"):
        generator._run_rattler_generate(ecosystem, args, output_dir)

    assert _tree(output_dir) == _OTHER_TREE


@pytest.mark.parametrize(("ecosystem", "args", "name"), _RUNS)
def test_the_recipe_of_the_run_lands_under_its_own_name(
    generator, stub_rattler, output_dir, ecosystem, args, name
):
    produced = generator._run_rattler_generate(ecosystem, args, output_dir)

    recipe = output_dir / name / "recipe.yaml"
    assert produced == [recipe]
    assert recipe.read_text(encoding="utf-8").startswith(_HEADER)
    assert f"name: {name}\n" in recipe.read_text(encoding="utf-8")
    assert (output_dir / name / "conda-forge.yml").is_file()
    after = _tree(output_dir)
    assert {key: after[key] for key in _OTHER_TREE} == _OTHER_TREE
    assert set(after) == set(_OTHER_TREE) | {
        f"{name}/recipe.yaml", f"{name}/conda-forge.yml"
    }


def test_every_recipe_of_a_tree_run_gets_its_header_and_conda_forge_yml(
    generator, stub_rattler, output_dir
):
    produced = generator._run_rattler_generate(
        "cran", ["-w", "--tree", "glue"], output_dir
    )

    assert produced == [
        output_dir / "r-dependency" / "recipe.yaml",
        output_dir / "r-glue" / "recipe.yaml",
    ]
    for recipe in produced:
        assert recipe.read_text(encoding="utf-8").startswith(_HEADER)
        assert (recipe.parent / "conda-forge.yml").is_file()
    after = _tree(output_dir)
    assert {key: after[key] for key in _OTHER_TREE} == _OTHER_TREE


def test_the_tool_never_runs_inside_the_output_folder(
    generator, stub_rattler, output_dir, tmp_path
):
    cwd_log = tmp_path / "cwd.txt"
    stub_rattler("STUB_RATTLER_CWD_LOG", str(cwd_log))

    generator._run_rattler_generate("cran", ["-w", "glue"], output_dir)

    ran_in = Path(cwd_log.read_text(encoding="utf-8"))
    assert ran_in.resolve() != output_dir.resolve()
    assert not ran_in.resolve().is_relative_to(output_dir.resolve())
    assert not ran_in.exists(), "the staging folder outlived the run"


@pytest.mark.parametrize("name", ["../escape", "a/b", "..", "${{ name }}", "with space"])
def test_a_printed_recipe_with_an_unsafe_name_is_refused(
    generator, stub_rattler, output_dir, tmp_path, name
):
    stub_rattler("STUB_RATTLER_NAME", name)
    before = _tree(tmp_path)

    with pytest.raises(ValueError):
        generator._run_rattler_generate("luarocks", ["lua-cjson"], output_dir)

    assert _tree(tmp_path) == before


def test_a_printed_recipe_may_take_its_name_from_the_context(generator):
    text = (
        "context:\n  name: lua-cjson\n  version: '2.1'\n"
        "package:\n  name: ${{ name }}\n  version: ${{ version }}\n"
    )

    assert generator._printed_recipe_name(text) == "lua-cjson"
    assert generator._printed_recipe_name("") is None
    assert generator._printed_recipe_name("not: [a recipe") is None
    assert generator._printed_recipe_name("just a line of log text\n") is None


def test_an_earlier_recipe_of_the_same_name_is_kept_as_a_backup(
    generator, stub_rattler, output_dir
):
    earlier = output_dir / "r-glue" / "recipe.yaml"
    earlier.parent.mkdir()
    earlier.write_bytes(b"# edited by hand\n")

    generator._run_rattler_generate("cran", ["-w", "glue"], output_dir)

    assert (output_dir / "r-glue" / "recipe.yaml.bak").read_bytes() == b"# edited by hand\n"
    assert "name: r-glue\n" in earlier.read_text(encoding="utf-8")


def test_a_failed_run_raises_with_the_tool_message_and_changes_no_recipe(
    generator, stub_rattler, output_dir
):
    stub_rattler("STUB_RATTLER_MODE", "fail")

    with pytest.raises(RuntimeError, match="upstream lookup failed"):
        generator._run_rattler_generate("luarocks", ["lua-cjson"], output_dir)

    assert _tree(output_dir) == _OTHER_TREE


def test_the_luarocks_command_writes_its_own_recipe_and_no_other(
    script_runner, stub_rattler, output_dir
):
    rc, out, err = script_runner(
        "recipe-generator.py", "luarocks", "lua-cjson", "--output", str(output_dir)
    )

    assert rc == 0, err
    recipe = output_dir / "lua-cjson" / "recipe.yaml"
    assert f"Generated: {recipe}" in out
    assert "other" not in out
    assert recipe.read_text(encoding="utf-8").startswith(_HEADER)
    after = _tree(output_dir)
    assert {key: after[key] for key in _OTHER_TREE} == _OTHER_TREE


def test_the_cran_tree_command_reports_every_recipe_it_wrote(
    script_runner, stub_rattler, output_dir
):
    rc, out, err = script_runner(
        "recipe-generator.py", "cran", "glue", "--tree", "--output", str(output_dir)
    )

    assert rc == 0, err
    for name in ("r-glue", "r-dependency"):
        assert f"Generated: {output_dir / name / 'recipe.yaml'}" in out
    after = _tree(output_dir)
    assert {key: after[key] for key in _OTHER_TREE} == _OTHER_TREE


def test_a_tree_run_leaves_a_dependency_that_already_has_a_folder_alone(
    generator, stub_rattler, output_dir
):
    """rattler-build skips a dependency whose folder exists where it runs.

    The tool runs in a folder of its own, so that folder has to show it which
    names the output folder already holds; otherwise every dependency is generated
    again and replaces a recipe somebody wrote.
    """
    kept = output_dir / "r-dependency"
    kept.mkdir()
    (kept / "recipe.yaml").write_bytes(b"# written by hand\n")
    (kept / "conda-forge.yml").write_bytes(b"# tuned by hand\n")

    produced = generator._run_rattler_generate("cran", ["-w", "--tree", "glue"], output_dir)

    assert produced == [output_dir / "r-glue" / "recipe.yaml"]
    assert (kept / "recipe.yaml").read_bytes() == b"# written by hand\n"
    assert (kept / "conda-forge.yml").read_bytes() == b"# tuned by hand\n"
    assert not (kept / "recipe.yaml.bak").exists()
    after = _tree(output_dir)
    assert {key: after[key] for key in _OTHER_TREE} == _OTHER_TREE


def test_a_regenerated_recipe_keeps_the_conda_forge_yml_it_already_had(
    generator, stub_rattler, output_dir
):
    earlier = output_dir / "r-glue"
    earlier.mkdir()
    (earlier / "recipe.yaml").write_bytes(b"# edited by hand\n")
    (earlier / "conda-forge.yml").write_bytes(b"# tuned by hand\n")

    generator._run_rattler_generate("cran", ["-w", "glue"], output_dir)

    assert "name: r-glue\n" in (earlier / "recipe.yaml").read_text(encoding="utf-8")
    assert (earlier / "recipe.yaml.bak").read_bytes() == b"# edited by hand\n"
    assert (earlier / "conda-forge.yml").read_bytes() == b"# tuned by hand\n"
