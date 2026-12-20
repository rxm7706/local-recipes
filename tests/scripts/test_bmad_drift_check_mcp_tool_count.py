"""scripts/bmad_drift_check.py counts the conda-forge MCP server's tools where the server lives (steward Story 168.1).

The count is the ground truth the sync baseline and the docs' stated tool count are compared with. The server moved from
``.claude/tools/`` to the neutral ``.agents/mcp/``; a script that read the old path counts 0 and reports every stated
count as drift. Harness style matches test_bmad_drift_check_env_count.py: importlib-load the script by path.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_PATH = REPO_ROOT / "scripts" / "bmad_drift_check.py"


@pytest.fixture
def drift_module():
    spec = importlib.util.spec_from_file_location("bmad_drift_check_mcp_tool_count_under_test", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_mcp_tool_count_reads_the_server_in_the_neutral_folder(drift_module, tmp_path, monkeypatch) -> None:
    server = tmp_path / ".agents" / "mcp" / "conda_forge_server.py"
    server.parent.mkdir(parents=True)
    server.write_text("@mcp.tool()\ndef a(): ...\n\n@mcp.tool()\ndef b(): ...\n", encoding="utf-8")
    monkeypatch.setattr(drift_module, "REPO_ROOT", tmp_path)

    assert drift_module.mcp_tool_count() == 2


def test_mcp_tool_count_of_the_live_tree_is_not_zero(drift_module) -> None:
    assert drift_module.mcp_tool_count() > 0
