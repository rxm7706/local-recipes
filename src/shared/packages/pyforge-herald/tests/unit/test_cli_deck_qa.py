"""``herald deck qa <slug>`` CLI wiring (Story 14.1): argument parsing and
composing ``deck_qa.run`` through ``dispatch`` (AD-6) -- entirely local.
"""

from __future__ import annotations

import json
from pathlib import Path

from pyforge.herald import cli, deck_qa


def test_deck_qa_help_exits_zero():
    assert cli.main(["deck", "qa", "--help"]) == 0


def test_deck_qa_returns_0_and_prints_a_parseable_report(tmp_path: Path, capsys):
    # Story 14.2 registers "render", Story 14.3 registers "image-slot", into
    # DEFAULT_GATES; with no presentations/pyforge-warden/ under tmp_path at
    # all, both gates raise (missing dist/, missing manifest.json) and
    # run()'s own per-gate isolation (Story 14.1) turns each into its own
    # GateResult(status="error", ...) -- the report is still well-formed and
    # this command still exits 0.
    exit_code = cli.main(["deck", "qa", "pyforge-warden", "--repo-root", str(tmp_path)])

    assert exit_code == 0
    out = capsys.readouterr().out
    parsed = deck_qa.parse_report(json.loads(out))
    assert parsed.slug == "pyforge-warden"
    assert set(parsed.gates) == {"render", "image-slot"}
    assert parsed.gates["render"].status == "error"
    assert parsed.gates["image-slot"].status == "error"


def test_deck_qa_defaults_repo_root_to_cwd(monkeypatch, tmp_path: Path, capsys):
    seen = {}
    real_run = deck_qa.run

    def _fake(slug, repo_root, gates=deck_qa.DEFAULT_GATES):
        seen["repo_root"] = repo_root
        return real_run(slug, repo_root, gates=gates)

    monkeypatch.setattr(deck_qa, "run", _fake)
    monkeypatch.chdir(tmp_path)

    exit_code = cli.main(["deck", "qa", "pyforge-warden"])

    assert exit_code == 0
    assert seen["repo_root"] == tmp_path


_IMPORTABLE_SUFFIXES = frozenset({".py", ".pyc", ".so", ".pyd"})


def _transport_sources(search_path: list[str]) -> list[Path]:
    """The importable files of a ``transport`` module or package on ``search_path``.

    ``importlib.util.find_spec`` is not that question: a directory holding nothing but a
    stale ``__pycache__`` -- what an untracked ``transport/`` leaves behind once git has
    removed its sources -- reads as a namespace package and returns a spec, though it
    ships no module.
    """
    from importlib.machinery import PathFinder

    spec = PathFinder.find_spec("transport", search_path)
    if spec is None:
        return []
    roots = list(spec.submodule_search_locations or [])
    if not roots:
        return [Path(spec.origin)] if spec.origin else []
    return sorted(
        found
        for root in roots
        for found in Path(root).rglob("*")
        if found.suffix in _IMPORTABLE_SUFFIXES and "__pycache__" not in found.parts
    )


def test_herald_has_no_design_transport_left_to_construct():
    """spec-pyforge-herald CAP-4/CAP-25 retired 2026-11-28: ``deck qa`` (and
    every other verb) runs locally, and there is no Claude Design transport
    in the package for any of them to reach."""
    import pyforge.herald as herald_package

    assert not hasattr(cli, "McpTransport")
    assert _transport_sources(list(herald_package.__path__)) == []


def test_a_stale_bytecode_directory_is_not_a_transport(tmp_path: Path):
    """An untracked ``transport/`` holding only ``__pycache__`` ships nothing to construct."""
    (tmp_path / "transport" / "__pycache__").mkdir(parents=True)
    (tmp_path / "transport" / "__pycache__" / "mcp_transport.cpython-314.pyc").write_bytes(b"\0")

    assert _transport_sources([str(tmp_path)]) == []


def test_a_transport_package_or_module_that_can_import_is_found(tmp_path: Path):
    """The same check still fails when a transport is really there, with source or without."""
    package = tmp_path / "package" / "transport"
    package.mkdir(parents=True)
    (package / "__init__.py").write_text("")
    module = tmp_path / "module"
    module.mkdir()
    (module / "transport.py").write_text("")
    sourceless = tmp_path / "sourceless" / "transport"
    sourceless.mkdir(parents=True)
    (sourceless / "__init__.pyc").write_bytes(b"\0")

    assert _transport_sources([str(tmp_path / "package")]) == [package / "__init__.py"]
    assert _transport_sources([str(module)]) == [module / "transport.py"]
    assert _transport_sources([str(tmp_path / "sourceless")]) == [sourceless / "__init__.pyc"]
