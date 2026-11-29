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


def test_herald_has_no_design_transport_left_to_construct():
    """spec-pyforge-herald CAP-4/CAP-25 retired 2026-11-28: ``deck qa`` (and
    every other verb) runs locally, and there is no Claude Design transport
    in the package for any of them to reach."""
    import importlib.util

    assert not hasattr(cli, "McpTransport")
    assert importlib.util.find_spec("pyforge.herald.transport") is None
