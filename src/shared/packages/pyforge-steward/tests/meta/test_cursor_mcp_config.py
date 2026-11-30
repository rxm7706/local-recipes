"""steward Story 156.6 (spec-pyforge-steward CAP-165, amended 2026-11-29; rulings D10 and D29): the tracked Cursor MCP
config holds to D10.

A tracked MCP config stays off a harness until that harness's MCP deny hook is live-verified. Cursor's ``mcp.json`` has
no per-tool filter and ``conda_forge_server`` has no switch that drops its submission tools, so D29 meets D10 by
verification: ``.cursor/mcp.json`` may be tracked only while marshal's packaged Cursor profile carries
``hook_live_verified`` with evidence naming a denied ``conda_forge_server`` submission call (steward Story 156.5). The
file names no submission tool, carries no absolute or home-directory path, and uses Cursor's documented fields only.
"""

from __future__ import annotations

import json
import subprocess
import tomllib
from pathlib import Path
from typing import Any

import pytest

# This module reads the live tree outside its package, so it runs in the station's live-tree half.
pytestmark = pytest.mark.live_tree

_REL = ".cursor/mcp.json"
_CURSOR_PROFILE = "src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml"
_SUBMISSION_TOOLS = ("submit_pr", "prepare_submission_branch", "migrate_to_v1")
#: Cursor's documented mcp.json server fields (https://cursor.com/docs, the MCP page).
_SERVER_FIELDS = frozenset({"type", "command", "args", "env", "envFile", "url", "headers", "auth"})


def _root() -> Path:
    return Path(__file__).resolve().parents[6]


def _tracked(root: Path) -> bool:
    done = subprocess.run(
        ["git", "ls-files", "--error-unmatch", _REL], cwd=root, capture_output=True, text=True, check=False
    )
    return done.returncode == 0


def _strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for item in value.values() for s in _strings(item)]
    if isinstance(value, list):
        return [s for item in value for s in _strings(item)]
    return []


def config_findings(text: str) -> list[str]:
    """What breaks D10 in an ``mcp.json`` text: a submission tool named, a path that is not repo-relative, a field
    Cursor does not document."""
    findings = [f"names the submission tool {tool}" for tool in _SUBMISSION_TOOLS if tool in text]
    doc = json.loads(text)
    servers = doc.get("mcpServers")
    if not isinstance(servers, dict) or not servers:
        return [*findings, "has no mcpServers table"]
    for name, server in servers.items():
        unknown = sorted(set(server) - _SERVER_FIELDS)
        if unknown:
            findings.append(f"{name}: fields Cursor does not document: {unknown}")
        for value in _strings(server):
            if value.startswith(("/", "~")) or "/home/" in value or "$HOME" in value or "${HOME}" in value:
                findings.append(f"{name}: {value!r} is not repo-relative")
    return findings


def record_findings(profile_text: str) -> list[str]:
    """What is missing from the Cursor profile's live-verified record for the config to be tracked."""
    profile = tomllib.loads(profile_text)
    evidence = str(profile.get("hook_live_verified_evidence") or "")
    findings = []
    if not profile.get("hook_live_verified"):
        findings.append("marshal's packaged Cursor profile has no hook_live_verified")
    if "conda_forge_server" not in evidence or "outward-mcp-submission" not in evidence:
        findings.append("its hook_live_verified_evidence names no denied conda_forge_server submission call")
    return findings


def test_cursor_mcp_config_is_tracked_and_holds_to_d10() -> None:
    root = _root()

    assert _tracked(root), f"{_REL} is not tracked (git add -f; .cursor/ is ignored)"
    assert config_findings((root / _REL).read_text(encoding="utf-8")) == []


def test_cursor_mcp_config_is_tracked_only_with_a_live_verified_cursor_mcp_denial() -> None:
    root = _root()
    if not _tracked(root):
        pytest.fail(f"{_REL} is not tracked")

    assert record_findings((root / _CURSOR_PROFILE).read_text(encoding="utf-8")) == []


def test_cursor_mcp_config_launches_conda_forge_server_from_the_repository_root() -> None:
    root = _root()
    server = json.loads((root / _REL).read_text(encoding="utf-8"))["mcpServers"]["conda_forge_server"]

    assert server["command"] == "pixi"
    assert server["args"] == [
        "run", "--frozen", "-e", "local-recipes", "python", ".claude/tools/conda_forge_server.py"
    ]  # fmt: skip
    assert (root / server["args"][-1]).is_file(), "the config launches a script the checkout does not have"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ('{"mcpServers": {"s": {"command": "/home/u/.pixi/envs/x/bin/python3", "args": []}}}', "not repo-relative"),
        ('{"mcpServers": {"s": {"command": "pixi", "args": ["~/x.py"]}}}', "not repo-relative"),
        ('{"mcpServers": {"s": {"command": "pixi", "args": [], "tools": ["submit_pr"]}}}', "submit_pr"),
        ('{"mcpServers": {"s": {"command": "pixi", "allowedTools": []}}}', "does not document"),
        ('{"servers": {}}', "no mcpServers"),
    ],
    ids=["absolute", "home", "submission-tool", "unknown-field", "no-servers"],
)
def test_cursor_mcp_config_findings_red_a_config_that_breaks_d10(text: str, expected: str) -> None:
    assert any(expected in finding for finding in config_findings(text)), config_findings(text)


@pytest.mark.parametrize(
    ("profile", "expected"),
    [
        ('name = "cursor"\n', "no hook_live_verified"),
        ('hook_live_verified = 2026-11-30\nhook_live_verified_evidence = "a write and a shell command"\n', "names no"),
    ],
    ids=["no-record", "no-mcp-denial"],
)
def test_cursor_mcp_config_record_findings_red_a_record_without_the_mcp_denial(profile: str, expected: str) -> None:
    assert any(expected in finding for finding in record_findings(profile))
