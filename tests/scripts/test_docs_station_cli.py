"""Unit tests for ``scripts/docs_station_cli.py`` (Story 30.3,
DOCTOR-CAP-84): docs/reference/station-cheat-sheet.md
generated from each station's own pyproject.toml [project.scripts], live
--help text (via an injectable seam -- never a real subprocess/pixi call
here), and whether pixi.toml's feature.pyforge-guild composes it.
"""

from __future__ import annotations

import os
import stat
import sys
from pathlib import Path

import pytest
from pyforge.core.cli_tree import CliTreeError, Command

pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import _docs_gen_common as common
import docs_station_cli as m

_STAMP = {"derived_at": "2026-01-01T00:00:00", "tree": "deadbeef"}


def _write_station(root: Path, name: str, *, scripts: dict[str, str]) -> None:
    package_dir = root / "src" / "shared" / "packages" / f"pyforge-{name}"
    package_dir.mkdir(parents=True)
    script_lines = "\n".join(f'{key} = "{value}"' for key, value in scripts.items())
    (package_dir / "pyproject.toml").write_text(
        f'[project]\nname = "pyforge-{name}"\n\n[project.scripts]\n{script_lines}\n',
        encoding="utf-8",
    )


def _write_pixi_toml(root: Path, *, guild_hosted: list[str]) -> None:
    deps = "\n".join(
        f'pyforge-{name} = {{ path = "src/shared/packages/pyforge-{name}" }}'
        for name in guild_hosted
    )
    (root / "pixi.toml").write_text(
        f"[feature.pyforge-guild.dependencies]\n{deps}\n", encoding="utf-8"
    )


def test_render_marks_guild_hosted_vs_own_environment(tmp_path: Path):
    _write_station(
        tmp_path, "doctor", scripts={"doctor": "pyforge.doctor.__main__:main"}
    )
    _write_station(
        tmp_path, "atlas", scripts={"pyforge-atlas": "pyforge.atlas.__main__:main"}
    )
    _write_pixi_toml(tmp_path, guild_hosted=["doctor"])

    content = m.render(tmp_path, _STAMP, help_capture=lambda script: None)

    assert "## Doctor" in content
    assert "Environment: `pyforge-guild`" in content
    assert "## Atlas" in content
    assert "Environment: `pyforge-atlas`" in content


def test_render_excludes_core_and_testing_kit_packages(tmp_path: Path):
    _write_station(tmp_path, "core", scripts={"pyforge": "pyforge.core.dispatch:main"})
    _write_station(tmp_path, "testing-kit", scripts={})
    _write_station(
        tmp_path, "doctor", scripts={"doctor": "pyforge.doctor.__main__:main"}
    )
    _write_pixi_toml(tmp_path, guild_hosted=["doctor"])

    content = m.render(tmp_path, _STAMP, help_capture=lambda script: None)

    assert "## Core" not in content
    assert "## Testing Kit" not in content
    assert "## Doctor" in content


def test_render_embeds_captured_help_text_verbatim(tmp_path: Path):
    _write_station(
        tmp_path, "doctor", scripts={"doctor": "pyforge.doctor.__main__:main"}
    )
    _write_pixi_toml(tmp_path, guild_hosted=["doctor"])

    content = m.render(
        tmp_path, _STAMP, help_capture=lambda script: "usage: doctor [-h] ..."
    )

    assert "```text" in content
    assert "usage: doctor [-h] ..." in content


# --- capture_help itself: the REAL subprocess path, not the injected seam --


def test_capture_help_returns_none_when_the_script_exits_nonzero(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    # Reproduces the live bug: marshal-mcp --help crashes (ModuleNotFoundError:
    # No module named 'fastmcp') and exited non-zero, but the old code returned
    # stderr's traceback anyway -- embedding it, absolute filesystem paths and
    # all, straight into the committed page.
    script = tmp_path / "broken-cli"
    script.write_text(
        "#!/bin/sh\n"
        "echo 'Traceback (most recent call last):' >&2\n"
        "echo \"ModuleNotFoundError: No module named 'fastmcp'\" >&2\n"
        "exit 1\n",
        encoding="utf-8",
    )
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    monkeypatch.setenv("PATH", f"{tmp_path}{os.pathsep}{os.environ.get('PATH', '')}")

    assert m.capture_help("broken-cli") is None


def test_render_notes_when_help_is_not_capturable(tmp_path: Path):
    _write_station(tmp_path, "mason", scripts={"mason": "pyforge.mason.cli:main"})
    _write_pixi_toml(tmp_path, guild_hosted=[])

    content = m.render(tmp_path, _STAMP, help_capture=lambda script: None)

    assert "not resolvable on PATH" in content
    assert "pixi run -e pyforge-mason mason --help" in content


def test_render_notes_a_station_with_no_console_script(tmp_path: Path):
    _write_station(tmp_path, "empty", scripts={})
    _write_pixi_toml(tmp_path, guild_hosted=[])

    content = m.render(tmp_path, _STAMP, help_capture=lambda script: None)

    assert "*(no console script declared)*" in content


def test_render_is_deterministic(tmp_path: Path):
    _write_station(
        tmp_path, "doctor", scripts={"doctor": "pyforge.doctor.__main__:main"}
    )
    _write_pixi_toml(tmp_path, guild_hosted=["doctor"])

    render_a = m.render(tmp_path, _STAMP, help_capture=lambda script: "fixed help text")
    render_b = m.render(
        tmp_path, dict(_STAMP), help_capture=lambda script: "fixed help text"
    )
    assert render_a == render_b


def test_main_write_then_check_roundtrip(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    _write_station(
        tmp_path, "doctor", scripts={"doctor": "pyforge.doctor.__main__:main"}
    )
    _write_pixi_toml(tmp_path, guild_hosted=["doctor"])
    monkeypatch.setattr(common, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(common, "head_stamp", lambda root, *scope: dict(_STAMP))
    monkeypatch.setattr(m, "capture_help", lambda script: "fixed help text")

    monkeypatch.setattr(sys, "argv", ["docs_station_cli.py"])
    assert m.main() == 0

    monkeypatch.setattr(sys, "argv", ["docs_station_cli.py", "--check"])
    assert m.main() == 0

    # A station CLI gains a verb (its captured help text changes), not yet
    # regenerated -> --check reds it.
    monkeypatch.setattr(
        m, "capture_help", lambda script: "fixed help text plus a new verb"
    )
    assert m.main() == 1


def test_capture_help_scrubs_terminal_forcing_variables_and_pins_columns(
    monkeypatch: pytest.MonkeyPatch,
):
    """Marshal Story 103.1 (AC9): with the caller's environment forcing a terminal
    (FORCE_COLOR, PY_COLORS, GITHUB_ACTIONS, ...), rich wraps at 80 under a dumb
    TERM or pollutes the capture with escape codes otherwise, and PYTHON_COLORS=1
    colours argparse's own --help past NO_COLOR, and TYPER_USE_RICH=0 swaps typer
    to click's formatter, so a harness rendered this page stale. The child's
    environment carries none of those eight variables, whatever the caller had, and
    pins COLUMNS=100 and NO_COLOR=1. The eight are named literally here so dropping
    one from the tuple reds this test."""
    import subprocess

    forcing = {
        "FORCE_COLOR",
        "PY_COLORS",
        "PYTHON_COLORS",
        "CLICOLOR_FORCE",
        "GITHUB_ACTIONS",
        "TTY_COMPATIBLE",
        "TERMINAL_WIDTH",
        "TYPER_USE_RICH",
    }
    assert set(m._TERMINAL_FORCING_VARS) >= forcing

    seen: dict[str, dict[str, str]] = {}

    def fake_run(argv, **kwargs):
        seen["env"] = kwargs["env"]
        return subprocess.CompletedProcess(argv, 0, stdout="usage: x [-h]\n", stderr="")

    monkeypatch.setattr(m.subprocess, "run", fake_run)
    monkeypatch.setattr(m.shutil, "which", lambda name: f"/opt/bin/{name}")
    monkeypatch.setenv("FORCE_COLOR", "1")
    monkeypatch.setenv("PY_COLORS", "1")
    monkeypatch.setenv("PYTHON_COLORS", "1")
    monkeypatch.setenv("CLICOLOR_FORCE", "1")
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    monkeypatch.setenv("TTY_COMPATIBLE", "1")
    monkeypatch.setenv("TERMINAL_WIDTH", "80")
    monkeypatch.setenv("TYPER_USE_RICH", "0")
    monkeypatch.setenv("TERM", "dumb")
    monkeypatch.setenv("COLUMNS", "80")
    monkeypatch.setenv("PATH", "/opt/bin")

    assert m.capture_help("x") == "usage: x [-h]\n"

    env = seen["env"]
    assert "FORCE_COLOR" not in env
    assert "PY_COLORS" not in env
    assert "PYTHON_COLORS" not in env
    assert "CLICOLOR_FORCE" not in env
    assert "GITHUB_ACTIONS" not in env
    assert "TTY_COMPATIBLE" not in env
    assert "TERMINAL_WIDTH" not in env
    assert "TYPER_USE_RICH" not in env
    assert env["COLUMNS"] == "100"
    assert env["NO_COLOR"] == "1"
    # The rest of the caller's environment still reaches the child (PATH above all).
    assert env["PATH"] == "/opt/bin"
    assert env["TERM"] == "dumb"


def test_main_leaves_docs_map_yaml_byte_identical(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, docs_map_row
):
    """Doctor Story 30.6: a regeneration writes the page and its own header stamp, and nothing into the registry."""
    _write_station(
        tmp_path, "doctor", scripts={"doctor": "pyforge.doctor.__main__:main"}
    )
    _write_pixi_toml(tmp_path, guild_hosted=["doctor"])
    monkeypatch.setattr(m, "capture_help", lambda script: "fixed help text")
    map_yaml, before = docs_map_row(m.PAGE_REL)
    monkeypatch.setattr(common, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(common, "head_stamp", lambda root, *scope: dict(_STAMP))
    monkeypatch.setattr(sys, "argv", ["docs_station_cli.py"])

    assert m.main() == 0
    page = (tmp_path / "docs" / m.PAGE_REL).read_text(encoding="utf-8")
    assert f"derived_at: {_STAMP['derived_at']}\n" in page
    assert f"tree: {_STAMP['tree']} -->" in page
    assert map_yaml.read_bytes() == before


# --- Doctor Story 30.7 (DOCTOR-CAP-84): every command, every MCP tool -------------------------------------------


def _tree(*paths: tuple[str, ...]) -> Command:
    def node(path: tuple[str, ...]) -> Command:
        kids = tuple(
            node(p) for p in paths if len(p) == len(path) + 1 and p[: len(path)] == path
        )
        return Command(
            path,
            f"help for {' '.join(path) or 'root'} | piped",
            ("--json",) if not kids else (),
            kids,
        )

    return node(())


def test_render_lists_every_walked_command_with_its_help_and_options(tmp_path: Path):
    _write_station(
        tmp_path, "doctor", scripts={"doctor": "pyforge.doctor.__main__:main"}
    )
    _write_pixi_toml(tmp_path, guild_hosted=["doctor"])
    tree = _tree(("check",), ("flags",), ("flags", "kill-switch"))

    content = m.render(
        tmp_path,
        _STAMP,
        help_capture=lambda script: "usage: doctor",
        tree_capture=lambda script: tree,
    )

    assert "| Command | What it does | Options |" in content
    assert "| `doctor check` | help for check \\| piped | `--json` |" in content
    assert "| `doctor flags` | help for flags \\| piped |  |" in content
    assert (
        "| `doctor flags kill-switch` | help for flags kill-switch \\| piped | `--json` |"
        in content
    )
    assert content.index("`doctor flags kill-switch`") < content.index(
        "`doctor --help`:"
    )


def test_render_lists_a_script_with_no_subcommand_as_one_row(tmp_path: Path):
    _write_station(
        tmp_path, "warden", scripts={"warden-solo": "pyforge.warden.cli:main"}
    )
    _write_pixi_toml(tmp_path, guild_hosted=["warden"])

    content = m.render(
        tmp_path,
        _STAMP,
        help_capture=lambda script: None,
        tree_capture=lambda script: _tree(),
    )

    assert "| `warden-solo` | help for root \\| piped | `--json` |" in content


def test_render_notes_a_script_whose_commands_cannot_be_walked(tmp_path: Path):
    _write_station(tmp_path, "mason", scripts={"mason": "pyforge.mason.cli:main"})
    _write_pixi_toml(tmp_path, guild_hosted=[])

    content = m.render(
        tmp_path,
        _STAMP,
        help_capture=lambda script: None,
        tree_capture=lambda script: None,
    )

    assert (
        "_could not walk `mason`'s commands in this generator's own environment"
        in content
    )


def test_walk_tree_is_none_when_the_walker_refuses(monkeypatch: pytest.MonkeyPatch):
    def refuse(target, **kwargs):
        raise CliTreeError(f"{target}: no console script")

    monkeypatch.setattr(m.cli_tree, "walk_script", refuse)
    assert m.walk_tree("nowhere") is None


def test_walk_tree_walks_in_a_child_with_the_help_environment(
    monkeypatch: pytest.MonkeyPatch,
):
    seen: dict[str, object] = {}

    def walk(target, **kwargs):
        seen.update(kwargs, target=target)
        return _tree(("scan",))

    monkeypatch.setattr(m.cli_tree, "walk_script", walk)
    assert m.walk_tree("warden") == _tree(("scan",))
    assert seen["target"] == "warden"
    assert seen["env"]["COLUMNS"] == "100"


def _write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


_DP = "src/shared/packages/django-pyforge/src/django_pyforge"


def _write_mcp_fixture(root: Path) -> None:
    _write(
        root,
        "src/platform/mcp_host/app.py",
        'DEFAULT_STATIONS = (\n    "alpha",\n    "beta",\n    "flags",\n)\n',
    )
    _write(
        root,
        "src/platform/mcp_host/settings.py",
        'INSTALLED_APPS = [\n    "django_pyforge",\n    "django_alpha_portal",\n]\n',
    )
    _write(
        root,
        "src/shared/packages/django-alpha/src/django_alpha_portal/apps.py",
        "class AlphaConfig:\n"
        '    station_name = "alpha"\n\n'
        "    def mcp_asgi_app(self):\n"
        "        from django_alpha_portal.mcp_asgi import build_alpha_mcp_asgi\n\n"
        "        return build_alpha_mcp_asgi()\n",
    )
    _write(
        root,
        "src/shared/packages/django-alpha/src/django_alpha_portal/mcp_asgi.py",
        "from django_pyforge.supervisor import HELD_TOOL\n\n"
        'START_X_TOOL = "start_x"\nGET_X_TOOL = "get_x"\n\n\n'
        "def build_alpha_mcp_asgi():\n"
        "    from django_pyforge.mcp_start_get import build_station_mcp_asgi\n\n"
        '    server = build_station_mcp_asgi(station="alpha", start_tool=START_X_TOOL, get_tool=GET_X_TOOL)\n'
        "    return _extra(server)\n\n\n"
        "def _extra(server):\n"
        "    @server.tool(name=HELD_TOOL)\n"
        "    def held():\n"
        '        """Hold a run\n        until it ends."""\n\n'
        "    @server.tool()\n"
        "    def plain():\n"
        '        """Plain tool.\n\n        More words."""\n\n'
        "    @server.tool(name=make_name())\n"
        "    def dynamic():\n"
        '        """Named at run time."""\n\n'
        "    server.add_tool(plain)\n"
        "    return server\n",
    )
    _write(root, f"{_DP}/supervisor.py", 'HELD_TOOL = "held_run"\n')
    _write(
        root,
        f"{_DP}/mcp_start_get.py",
        "def attach_supervised_start_get(server, *, station, start_tool, get_tool):\n"
        "    @server.tool(name=start_tool)\n"
        "    def _start():\n"
        '        """Return a handle."""\n\n'
        "    @server.tool(name=get_tool)\n"
        "    def _get():\n"
        '        """Fetch a run."""\n\n'
        "    return server\n\n\n"
        "def build_station_mcp_asgi(*, station, start_tool, get_tool):\n"
        "    return attach_supervised_start_get(None, station=station, start_tool=start_tool, get_tool=get_tool)\n",
    )
    _write(
        root,
        f"{_DP}/mcp_http.py",
        "_mcp_apps = {}\n\n\ndef _install_flags_mcp():\n"
        "    from django_pyforge.flags import flags_asgi_app\n\n"
        '    _mcp_apps["flags"] = flags_asgi_app()\n',
    )
    _write(
        root,
        f"{_DP}/flags.py",
        "def flags_asgi_app():\n    @server.tool()\n    def get_flag(key):\n        return key\n",
    )
    _write(
        root,
        f"{_DP}/station_cli.py",
        'GUILD_ENVIRONMENT = "pyforge-guild"\n\n'
        'DUTIES: dict[str, tuple[str, ...]] = {"one": ("ci", "status", "--json"), "two": ("estate", "plan")}\n\n\n'
        "def _alpha_scan(target, _root):\n"
        '    return ("scan", "--target", _token(target), "--json")\n\n\n'
        "def _duty(target, _root):\n"
        "    try:\n"
        "        return DUTIES[target]\n"
        "    except KeyError:\n"
        "        raise ValueError(target) from None\n\n\n"
        "def _recipe(slug, root):\n"
        '    recipe = f"recipes/{slug}"\n'
        "    return recipe\n\n\n"
        "def _build(target, root):\n"
        '    return ("recipe", "build", _recipe(target, root), "--format", "json")\n\n\n'
        "STATION_VERBS = {\n"
        "    (verb.station, verb.run_tool): verb\n"
        "    for verb in (\n"
        '        StationVerb("alpha", "run_x", "start_x", GUILD_ENVIRONMENT, _alpha_scan),\n'
        '        StationVerb("delta", "run_d", "start_d", GUILD_ENVIRONMENT, _duty),\n'
        '        StationVerb("epsilon", "run_e", "start_e", "pyforge-epsilon", _build),\n'
        "    )\n"
        "}\n",
    )
    _write_station(
        root,
        "alpha",
        scripts={
            "alpha": "pyforge.alpha.cli:main",
            "alpha-mcp": "pyforge.alpha.mcp:main",
        },
    )
    _write(
        root,
        "src/shared/packages/pyforge-alpha/src/pyforge/alpha/mcp.py",
        'def build_server():\n    @mcp.tool()\n    def alpha_status():\n        """Say how alpha is."""\n',
    )
    _write(
        root,
        "src/shared/packages/pyforge-alpha/src/pyforge/alpha/cli.py",
        "def main():\n    return 0\n",
    )
    _write(
        root,
        ".agents/mcp/servers.toml",
        '[servers.kb]\ncommand = "pixi"\nargs = ["run", "python", ".agents/mcp/kb_server.py"]\n',
    )
    _write(
        root,
        ".agents/mcp/kb_server.py",
        '@mcp.tool()\ndef lookup():\n    """Look one up."""\n',
    )


def test_mcp_inventory_reads_each_tool_form_from_source(tmp_path: Path):
    _write_mcp_fixture(tmp_path)

    servers = {s.name: s for s in m.mcp_inventory(tmp_path)}

    assert list(servers) == ["alpha", "beta", "flags", "alpha-mcp", "kb"]
    alpha = servers["alpha"]
    assert (alpha.kind, alpha.where, alpha.sidecar) == (
        "face",
        "POST /stations/alpha/mcp",
        True,
    )
    assert alpha.unread == (
        "`dynamic`, named at run time",
        "an `add_tool` call in `_extra`",
    )
    assert [(t.name, t.description, t.runs) for t in alpha.tools] == [
        ("get_x", "Fetch a run.", ""),
        ("held_run", "Hold a run until it ends.", ""),
        ("plain", "Plain tool.", ""),
        (
            "start_x",
            "Return a handle.",
            "`alpha scan --target <target> --json` in `pyforge-guild`",
        ),
    ]
    beta = servers["beta"]
    assert (beta.kind, beta.tools, beta.resolved) == ("face", (), False)
    flags = servers["flags"]
    assert (
        flags.kind,
        flags.sidecar,
        flags.unread,
        [(t.name, t.description) for t in flags.tools],
    ) == (
        "face",
        False,
        (),
        [("get_flag", "")],
    )
    stdio = servers["alpha-mcp"]
    assert (stdio.kind, [t.name for t in stdio.tools]) == ("stdio", ["alpha_status"])
    assert "`alpha-mcp`" in stdio.where and "`pyforge-alpha`" in stdio.where
    kb = servers["kb"]
    assert (kb.kind, kb.where, [t.name for t in kb.tools]) == (
        "stdio",
        "`pixi run python .agents/mcp/kb_server.py` (`.agents/mcp/servers.toml`)",
        ["lookup"],
    )


def test_render_writes_the_mcp_section_from_the_inventory(tmp_path: Path):
    _write_mcp_fixture(tmp_path)
    _write_pixi_toml(tmp_path, guild_hosted=["alpha"])

    content = m.render(
        tmp_path,
        _STAMP,
        help_capture=lambda script: None,
        tree_capture=lambda script: None,
    )

    assert "## MCP servers" in content
    assert "### `alpha` -- `POST /stations/alpha/mcp`" in content
    assert (
        "| `start_x` | Return a handle. Runs `alpha scan --target <target> --json` in `pyforge-guild`. |"
        in content
    )
    assert "| `get_flag` | -- |" in content
    assert "the mcp-host sidecar serves `alpha` for real" in content
    assert (
        "_Not listed, as this page does not read their form: `dynamic`, named at run time; "
        "an `add_tool` call in `_extra`._" in content
    )
    assert (
        "### `beta` -- `POST /stations/beta/mcp`\n\n_Its builder could not be read from source: no tool is listed._"
        in content
    )
    assert (
        "### `kb` -- `pixi run python .agents/mcp/kb_server.py` (`.agents/mcp/servers.toml`)"
        in content
    )
    assert content.index("## MCP servers") < content.index(
        "## Universal Station Invariants"
    )


def test_station_verb_runs_expands_a_table_lookup_and_follows_a_path_helper(
    tmp_path: Path,
):
    _write_mcp_fixture(tmp_path)

    runs = m._station_verb_runs(m._Sources(tmp_path))

    assert runs[("delta", "start_d")] == (
        "one of `delta ci status --json` or `delta estate plan` in `pyforge-guild`"
    )
    assert runs[("epsilon", "start_e")] == (
        "`epsilon recipe build recipes/<target> --format json` in `pyforge-epsilon`"
    )


def test_mcp_inventory_of_the_live_tree_names_the_eleven_servers_and_their_tools():
    """Every server, and every tool but the manifest server's 46, which are counted; a face or a marshal-mcp tool that
    comes, goes or is renamed reds this test, and so does a face tool registered in a form the reader does not read."""
    inventory = m.mcp_inventory(REPO_ROOT)
    servers = {s.name: sorted(t.name for t in s.tools) for s in inventory}
    assert list(servers) == [
        "atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden", "flags",
        "marshal-mcp", "conda_forge_server",
    ]  # fmt: skip
    assert [(s.name, s.unread) for s in inventory if s.unread or not s.resolved] == []
    assert [s.name for s in inventory if s.sidecar] == ["marshal"]
    assert servers["atlas"] == [
        "get_run", "list_atlas_datasets", "list_atlas_pipelines", "query_trending_candidates", "query_vizro_ai",
        "read_atlas_dataset", "run_core_pipeline", "run_derived_artifacts_pipeline", "run_pypi_intelligence_pipeline",
        "run_seed_gaps_pipeline", "run_universal_sbom_pipeline", "run_upstream_discovery_pipeline",
        "run_vcs_health_pipeline", "run_vulnerability_pipeline", "start_run_pipeline",
    ]  # fmt: skip
    pairs = {
        "doctor": "scan", "herald": "notice", "mason": "build", "scribe": "recall", "steward": "duty",
        "warden": "audit",
    }  # fmt: skip
    for station, noun in pairs.items():
        assert servers[station] == [f"get_{noun}", f"start_{noun}"]
    assert servers["marshal"] == [
        "complete_loop_run", "get_loop", "heartbeat_loop_run", "list_loop_story_tasks", "marshal_watch",
        "publish_loop_run", "start_loop",
    ]  # fmt: skip
    assert servers["flags"] == ["get_flag"]
    assert servers["marshal-mcp"] == [
        "list_marshal_tools", "marshal_check", "marshal_homes", "marshal_preflight", "marshal_preserve_list",
        "marshal_preserve_push", "marshal_preserve_retire", "marshal_refresh", "marshal_status", "marshal_upstream",
        "marshal_watch",
    ]  # fmt: skip
    assert len(servers["conda_forge_server"]) == 46
    assert sum(len(tools) for tools in servers.values()) == 92
    runs = {t.name: t.runs for s in inventory for t in s.tools if t.runs}
    assert runs == {
        "start_scan": "`doctor diagnose --target <target> --json` in `pyforge-guild`",
        "start_notice": "`herald notice get <target>` in `pyforge-guild`",
        "start_loop": "`marshal factory dispatch <slug> <story> --format json` in `pyforge-guild`",
        "start_build": "`mason recipe build recipes/<target> --format json` in `pyforge-mason`",
        "start_recall": "`scribe recall -- <query>` in `pyforge-guild`",
        "start_duty": "one of `steward ci status --json`, `steward estate plan --json` or "
        "`steward estate status --json` in `pyforge-guild`",
        "start_audit": "`warden scan <path> --format json` in `pyforge-warden`",
    }
