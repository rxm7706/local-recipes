"""``steward setup`` renders this clone's untracked ``.mcp.json`` (Story 168.1, STEWRD-CAP-202; ruling 2026-12-19 (es)).

Claude Code reads a project's root ``.mcp.json``, and so do the Copilot CLI and Devin, whose MCP deny hooks are not yet
live-verified, so the repository never tracks it (steward Story 158.1, rulings D10, D29 and D40). Each clone gets its own
render from the one manifest, ``.agents/mcp/servers.toml``, through the generator's ``--write-local`` mode; this step
runs that script and never imports it. Every case fakes the pixi call, so none writes a file.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from pyforge.steward import bootstrap
from pyforge.steward.bootstrap import setup_steps

SCRIPT = bootstrap._MCP_MANIFEST_RELATIVE_PATH


def _checkout(tmp_path: Path, *, with_script: bool = True) -> Path:
    """A checkout the earlier steps pass: a pixi manifest, and the generator when ``with_script``."""
    (tmp_path / "pixi.toml").write_text("[workspace]\nname='x'\n", encoding="utf-8")
    if with_script:
        (tmp_path / SCRIPT).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / SCRIPT).write_text("# generator\n", encoding="utf-8")
    return tmp_path


def _fake_write_local(monkeypatch: pytest.MonkeyPatch, *, returncode: int, stdout: str = "", stderr: str = "") -> list:
    calls: list[tuple[Path, str]] = []

    def run(*, root: Path, env: str) -> subprocess.CompletedProcess[str]:
        calls.append((root, env))
        return subprocess.CompletedProcess(["pixi"], returncode, stdout=stdout, stderr=stderr)

    monkeypatch.setattr(bootstrap, "materialize_environment", lambda *_a, **_k: None)
    monkeypatch.setattr(bootstrap, "_run_mcp_manifest_write_local", run)
    return calls


def _step(steps: tuple[bootstrap.SetupStep, ...]) -> bootstrap.SetupStep:
    return next(s for s in steps if s.name == "mcp-config")


def test_setup_renders_the_clones_mcp_json_after_the_hooks(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _checkout(tmp_path)
    calls = _fake_write_local(monkeypatch, returncode=0, stdout="wrote: .mcp.json\nmcp-manifest: clean\n")

    steps = setup_steps(dest=root, url=None, env="pyforge-guild")

    assert [s.name for s in steps] == ["clone", "pixi-install", "hooks", "mcp-config"]
    assert calls == [(root, "pyforge-guild")]
    assert _step(steps).ok and ".mcp.json" in _step(steps).detail and "wrote" in _step(steps).detail


def test_setup_keeps_an_mcp_json_it_did_not_render(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _checkout(tmp_path)
    _fake_write_local(
        monkeypatch, returncode=0, stdout="kept: .mcp.json differs from the render\nmcp-manifest: clean\n"
    )

    step = _step(setup_steps(dest=root, url=None, env="pyforge-guild"))

    assert step.ok and "kept" in step.detail and "--force" in step.detail, step


def test_setup_with_a_current_mcp_json_says_so(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _checkout(tmp_path)
    _fake_write_local(monkeypatch, returncode=0, stdout="mcp-manifest: clean\n")

    step = _step(setup_steps(dest=root, url=None, env="pyforge-guild"))

    assert step.ok and "current" in step.detail, step


def test_setup_without_the_generator_skips_the_step(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _checkout(tmp_path, with_script=False)
    calls = _fake_write_local(monkeypatch, returncode=0)

    step = _step(setup_steps(dest=root, url=None, env="pyforge-guild"))

    assert step.ok and "skipped" in step.detail and str(SCRIPT) in step.detail, step
    assert calls == []


def test_setup_where_the_generator_cannot_run_names_the_remedy(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _checkout(tmp_path)
    _fake_write_local(monkeypatch, returncode=2, stderr="mcp-manifest: could not run: servers.toml is missing\n")

    steps = setup_steps(dest=root, url=None, env="pyforge-guild")

    step = _step(steps)
    assert not step.ok
    assert step.detail == "mcp-manifest: could not run: servers.toml is missing"
    assert step.remedy == f"mcp-config: from {root} run `pixi run -e pyforge-guild python {SCRIPT} --write-local`"
    assert next(s for s in steps if s.name == "pixi-install").ok, "a failed step does not truncate the sequence"


def test_setup_reports_drift_the_generator_found_without_failing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Exit 1 is the generator's check finding a tracked file out of step with the manifest, not a failure to write."""
    root = _checkout(tmp_path)
    _fake_write_local(
        monkeypatch, returncode=1, stdout="wrote: .mcp.json\nmcp-manifest: .cursor/mcp.json: differs from the render\n"
    )

    step = _step(setup_steps(dest=root, url=None, env="pyforge-guild"))

    assert step.ok and str(SCRIPT) in step.detail and "drift" in step.detail, step


def test_the_real_call_runs_the_generator_through_pixi(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[tuple[list[str], dict]] = []

    def run(argv: list[str], **kwargs: object) -> subprocess.CompletedProcess[str]:
        seen.append((argv, dict(kwargs)))
        return subprocess.CompletedProcess(argv, 0, stdout="", stderr="")

    monkeypatch.setattr(bootstrap.subprocess, "run", run)

    bootstrap._run_mcp_manifest_write_local(root=tmp_path, env="pyforge-guild")

    argv, kwargs = seen[0]
    assert argv == ["pixi", "run", "-e", "pyforge-guild", "python", str(SCRIPT), "--write-local"]
    assert kwargs["cwd"] == str(tmp_path) and kwargs["check"] is False


def test_the_setup_verb_is_described_with_the_step_it_runs() -> None:
    """Review of Story 168.1, L4: the verb's one-line help and the duty's docstring list what ``setup`` does, so each
    names the ``.mcp.json`` step a four-step ``setup`` runs."""
    from pyforge.steward import cli

    assert ".mcp.json" in cli._HELP["setup"], cli._HELP["setup"]
    assert ".mcp.json" in (bootstrap.SetupDuty.__doc__ or "")


def test_a_failure_that_is_not_the_generators_drift_report_fails_the_step(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Review of Story 168.1, L5: exit 1 is drift only when the generator printed one of its ``mcp-manifest:`` lines;
    ``pixi run`` in an unknown environment exits 1 too, and then nothing was rendered."""
    root = _checkout(tmp_path)
    _fake_write_local(monkeypatch, returncode=1, stdout="", stderr="Error: the environment 'nope' is not defined\n")

    step = _step(setup_steps(dest=root, url=None, env="nope"))

    assert not step.ok and step.detail == "Error: the environment 'nope' is not defined", step
    assert step.remedy is not None and "--write-local" in step.remedy
