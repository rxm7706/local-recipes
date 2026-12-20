#!/usr/bin/env python3
"""Thin MCP JSON-RPC client for calling conda_forge_server.py tools from the shell."""
import json, subprocess, sys, threading
from pathlib import Path

SERVER = Path(__file__).parent / "conda_forge_server.py"
PYTHON = sys.executable
TIMEOUT = 300

# The outward-submission set of the session hook (``.agents/hooks/pre-shell.py``, ``_MCP_SUBMISSION_SHORT`` and the
# ``outward-mcp-submission`` denial): the hook sees these tools as MCP calls and never as this client's Bash command, so
# the client holds the same line (steward Story 168.1, rulings D10 and D29): ``submit_pr`` and
# ``prepare_submission_branch`` only with ``dry_run`` the JSON value true, ``migrate_to_v1`` never.
SUBMISSION_TOOLS = frozenset({"submit_pr", "prepare_submission_branch", "migrate_to_v1"})
NEVER_FROM_HERE = frozenset({"migrate_to_v1"})


class SubmissionRefused(Exception):
    """A call to an outward-submission tool that this client does not make; the message names the sanctioned form."""


def _refusal(tool_name: str, arguments: dict) -> str | None:
    """Why ``tool_name`` may not be called with ``arguments`` from here, or ``None``. The name is read lower-cased with
    ``-`` as ``_``, as the hook reads one."""
    tool = tool_name.lower().replace("-", "_")
    if tool in NEVER_FROM_HERE:
        return (f"refused: {tool} is outward work and never runs from this client, not even as a dry run; "
                "hand the operator the tool call and wait for explicit confirmation")
    if tool in SUBMISSION_TOOLS and arguments.get("dry_run") is not True:
        return (f"refused: {tool} is outward work unless its arguments carry \"dry_run\": true (the JSON value true); "
                "preview with that, then hand the operator the real call and wait for explicit confirmation")
    return None


def _result(obj: dict) -> dict:
    if "error" in obj:
        return {"error": obj["error"]}
    result = obj.get("result", {})
    content = result.get("content", [])
    if content:
        text = "\n".join(c.get("text", "") for c in content if c.get("type") == "text")
        if result.get("isError"):
            return {"error": text}
        try:
            return json.loads(text)
        except Exception:
            return {"text": text}
    return result


def _drain(stream, kept: list[str], limit: int = 4000) -> None:
    """Read ``stream`` to its end, keeping its first ``limit`` characters."""
    size = 0
    try:
        for chunk in iter(lambda: stream.read(4096), ""):
            if size < limit:
                kept.append(chunk[: limit - size])
                size += len(kept[-1])
    except (OSError, ValueError):
        pass  # the stream was closed under the reader


def call(tool_name: str, **kwargs) -> dict:
    """Call one tool on the server over stdio.

    The server answers a ``tools/call`` only after the client's ``notifications/initialized`` and stops at end of
    input, so the client keeps the server's input open until the answer to its call has arrived.

    An outward-submission tool is refused before any server starts: ``SubmissionRefused``."""
    refusal = _refusal(tool_name, kwargs)
    if refusal is not None:
        raise SubmissionRefused(refusal)
    proc = subprocess.Popen([PYTHON, str(SERVER)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True)
    watchdog = threading.Timer(TIMEOUT, proc.kill)
    watchdog.start()
    # Standard error is read beside standard output: a server that writes more than a pipe buffer to it blocks until
    # something does, and the call would wait for the watchdog. Only the start of it is kept.
    errors: list[str] = []
    drain = threading.Thread(target=_drain, args=(proc.stderr, errors), daemon=True)
    drain.start()
    try:
        msgs = [
            {"jsonrpc": "2.0", "method": "initialize", "id": 1,
             "params": {"protocolVersion": "2024-11-05", "capabilities": {},
                        "clientInfo": {"name": "mcp_call", "version": "1"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "method": "tools/call", "id": 2,
             "params": {"name": tool_name, "arguments": kwargs}},
        ]
        try:
            for msg in msgs:
                proc.stdin.write(json.dumps(msg) + "\n")
            proc.stdin.flush()
        except OSError:
            pass  # the server exited before reading: the loop below finds no answer and reports its stderr
        for line in proc.stdout:
            try:
                obj = json.loads(line)
            except Exception:
                continue
            if isinstance(obj, dict) and obj.get("id") == 2:
                return _result(obj)
        drain.join(timeout=5)  # the server closed its output; its error output ends with it
        return {"error": "no response", "stderr": "".join(errors)[:500]}
    finally:
        watchdog.cancel()
        try:
            proc.stdin.close()
        except OSError:
            pass
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
        drain.join(timeout=5)
        for stream in (proc.stdout, proc.stderr):
            stream.close()


if __name__ == "__main__":
    # AUD-CFE-012 is a trusted-operator wrapper by design: it grants nothing the
    # operator could not do by running conda_forge_server.py directly, so it adds
    # no privilege boundary. What it DID do was crash with a bare IndexError when
    # called with no arguments, and pass malformed JSON straight to a traceback.
    # The tools it reaches are themselves confined now (AUD-CFE-001/002/006).
    if len(sys.argv) < 2:
        print(
            f"usage: {Path(sys.argv[0]).name} <tool_name> ['{{\"arg\": \"value\"}}']\n"
            "  Calls a tool on conda_forge_server.py over stdio JSON-RPC.",
            file=sys.stderr,
        )
        sys.exit(2)
    tool = sys.argv[1]
    try:
        args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    except json.JSONDecodeError as exc:
        print(f"arguments must be a JSON object: {exc}", file=sys.stderr)
        sys.exit(2)
    if not isinstance(args, dict):
        print(f"arguments must be a JSON object, got {type(args).__name__}",
              file=sys.stderr)
        sys.exit(2)
    try:
        result = call(tool, **args)
    except SubmissionRefused as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
    print(json.dumps(result, indent=2))
    sys.exit(1 if isinstance(result, dict) and "error" in result else 0)
