"""Steward Story 168.1: the shell client ``mcp_call.py`` gets an answer from the server it sits beside.

The client moved with the server from ``.claude/tools/`` to ``.agents/mcp/``; it finds the server by its own folder.
With the SDK the server now runs on (``mcp.server.mcpserver``) a server answers a ``tools/call`` only after the client
sends ``notifications/initialized``, and stops at end of input, so a client that sends both requests and closes its
output returned ``{"error": "no response"}`` for every tool. These tests run the real server over stdio.
"""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("mcp")

# The repo root is the fifth resolved parent: the skill's real folder is .agents/skills/ (steward Story 164.12); the
# server and its client live in .agents/mcp/.
REPO_ROOT = Path(__file__).resolve().parents[5]
CLIENT = REPO_ROOT / ".agents" / "mcp" / "mcp_call.py"


def _a_recipe() -> str:
    """A tracked recipe the read-only ``validate_recipe`` tool can read, relative to the repository root."""
    first = next(iter(sorted((REPO_ROOT / "recipes").glob("*/recipe.yaml"))), None)
    if first is None:
        pytest.skip("no recipes/<name>/recipe.yaml in this checkout")
    return first.relative_to(REPO_ROOT).as_posix()


@pytest.fixture(scope="module")
def client():
    spec = importlib.util.spec_from_file_location("cfe_mcp_call_under_test", CLIENT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["cfe_mcp_call_under_test"] = module
    spec.loader.exec_module(module)
    return module


def test_the_client_names_the_server_beside_it(client):
    assert client.SERVER == CLIENT.parent / "conda_forge_server.py"
    assert client.SERVER.is_file()


def test_a_read_only_tool_call_returns_the_tools_answer(client):
    answer = client.call("validate_recipe", recipe_path=_a_recipe())

    assert "error" not in answer, answer
    assert "passed" in answer, answer


def test_the_command_line_exits_0_on_an_answer_and_1_on_a_tool_error():
    recipe = _a_recipe()

    ok = subprocess.run(
        [sys.executable, str(CLIENT), "validate_recipe", json.dumps({"recipe_path": recipe})],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
        timeout=300,
        check=False,
    )
    unknown = subprocess.run(
        [sys.executable, str(CLIENT), "no_such_tool", "{}"],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
        timeout=300,
        check=False,
    )

    assert ok.returncode == 0, ok.stdout + ok.stderr
    assert json.loads(ok.stdout).get("passed") is not None, ok.stdout
    assert unknown.returncode == 1, unknown.stdout + unknown.stderr


# --- the outward-submission set (review of Story 168.1, H1) ------------------------------------------------------
#
# The session hook denies a ``conda_forge_server`` submission tool as an MCP call (``.agents/hooks/pre-shell.py``:
# ``submit_pr`` and ``prepare_submission_branch`` unless ``dry_run`` is JSON true, ``migrate_to_v1`` always), and a Bash
# command running this client reaches the same server without that hook seeing a tool call. Rulings D10 and D29 hold a
# harness's access to the server only behind a live-verified MCP denial, so the client holds the same line.

SUBMISSION_TOOLS = ("submit_pr", "prepare_submission_branch", "migrate_to_v1")


class _ServerStarted(Exception):
    """The client reached the point of starting a server, which a refused call must never do."""


@pytest.fixture
def server_start(monkeypatch, client):
    """Replace the client's ``Popen``: a call that gets past its guard raises ``_ServerStarted``."""

    def popen(*_args, **_kwargs):
        raise _ServerStarted

    monkeypatch.setattr(client.subprocess, "Popen", popen)


@pytest.mark.parametrize("tool", ["submit_pr", "prepare_submission_branch"])
@pytest.mark.parametrize(
    "arguments",
    [{}, {"dry_run": False}, {"dry_run": None}, {"dry_run": "true"}, {"dry_run": 1}, {"dry_run": [True]}],
    ids=["absent", "false", "null", "string-true", "one", "list"],
)
def test_a_submission_tool_without_json_true_dry_run_is_refused_before_a_server_starts(
    client, server_start, tool, arguments
):
    with pytest.raises(client.SubmissionRefused) as refused:
        client.call(tool, recipe_name="x", **arguments)

    assert "dry_run" in str(refused.value) and tool in str(refused.value)


@pytest.mark.parametrize("tool", SUBMISSION_TOOLS)
@pytest.mark.parametrize("spell", [str, str.upper, lambda t: t.replace("_", "-")], ids=["bare", "upper", "hyphen"])
def test_the_refusal_reads_the_tool_name_as_the_hook_does(client, server_start, tool, spell):
    with pytest.raises(client.SubmissionRefused):
        client.call(spell(tool))


@pytest.mark.parametrize("tool", ["submit_pr", "prepare_submission_branch"])
def test_a_submission_tool_with_json_true_dry_run_reaches_the_server(client, server_start, tool):
    with pytest.raises(_ServerStarted):
        client.call(tool, recipe_name="x", dry_run=True)


def test_migrate_to_v1_is_refused_even_as_a_dry_run(client, server_start):
    with pytest.raises(client.SubmissionRefused) as refused:
        client.call("migrate_to_v1", recipe_path="recipes/x/meta.yaml", dry_run=True)

    assert "operator" in str(refused.value)


def test_a_read_only_tool_is_never_refused(client, server_start):
    with pytest.raises(_ServerStarted):
        client.call("validate_recipe", recipe_path="recipes/x/recipe.yaml")


@pytest.mark.parametrize(
    "argv",
    [
        ["submit_pr", json.dumps({"recipe_name": "x"})],
        ["submit_pr", json.dumps({"recipe_name": "x", "dry_run": False})],
        ["prepare_submission_branch", "{}"],
        ["migrate_to_v1", json.dumps({"recipe_path": "recipes/x/meta.yaml", "dry_run": True})],
    ],
    ids=["submit-no-dry-run", "submit-false", "prepare-no-dry-run", "migrate-always"],
)
def test_the_command_line_refuses_a_submission_with_exit_2_and_names_the_sanctioned_form(argv):
    done = subprocess.run(
        [sys.executable, str(CLIENT), *argv], capture_output=True, text=True, cwd=REPO_ROOT, timeout=60, check=False
    )

    assert done.returncode == 2, done.stdout + done.stderr
    assert done.stdout == "", "a refused call prints no tool answer"
    assert "refused" in done.stderr and "operator" in done.stderr, done.stderr
    if argv[0] != "migrate_to_v1":
        assert '"dry_run": true' in done.stderr, done.stderr


# --- the server's standard error (review of Story 168.1, L8) -----------------------------------------------------------
#
# A server that writes more than a pipe buffer to standard error blocks until something reads it. The client reads standard
# output for the answer, so it drains standard error beside it, or the call waits out the watchdog.

_NOISY_SERVER = '''\
import json, sys
sys.stderr.write("x" * 2_000_000)
sys.stderr.flush()
for line in sys.stdin:
    message = json.loads(line)
    if message.get("id") == 1:
        print(json.dumps({"jsonrpc": "2.0", "id": 1, "result": {}}), flush=True)
    if message.get("id") == 2:
        text = json.dumps({"ok": True})
        print(json.dumps({"jsonrpc": "2.0", "id": 2, "result": {"content": [{"type": "text", "text": text}]}}), flush=True)
        break
'''

_FAILING_SERVER = 'import sys\nsys.stderr.write("boom: the server could not start\\n")\nsys.exit(3)\n'


def test_a_server_that_fills_its_error_pipe_still_answers(client, monkeypatch, tmp_path):
    server = tmp_path / "noisy_server.py"
    server.write_text(_NOISY_SERVER, encoding="utf-8")
    monkeypatch.setattr(client, "SERVER", server)
    monkeypatch.setattr(client, "TIMEOUT", 20)

    answer = client.call("validate_recipe", recipe_path="recipes/x/recipe.yaml")

    assert answer == {"ok": True}, answer


def test_a_server_that_exits_without_an_answer_reports_the_start_of_its_standard_error(client, monkeypatch, tmp_path):
    server = tmp_path / "failing_server.py"
    server.write_text(_FAILING_SERVER, encoding="utf-8")
    monkeypatch.setattr(client, "SERVER", server)

    answer = client.call("validate_recipe", recipe_path="recipes/x/recipe.yaml")

    assert answer["error"] == "no response" and answer["stderr"].startswith("boom: the server could not start"), answer
