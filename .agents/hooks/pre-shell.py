#!/usr/bin/env python3
"""One deny list, one hook -- the Guild session guardrails, enforced not asserted.

(steward Story 63.3, spec-pyforge-steward CAP-5)

WHAT THIS IS. A repo-level `PreToolUse` guard for the AGENTS.md/CLAUDE.md
session rules that were previously prose only (the writer lock's chain-write
denial among them, steward Story 121.4), plus the steward operator-consent
denials; `session_denials` (THE CLOSED LIST, below) is the one place they are
counted. Registered on `Bash`, on
`Edit`/`Write`/`NotebookEdit` and on every `mcp__` tool in `.claude/settings.json` (Claude Code; an MCP tool no rule
governs is allowed, steward Story 168.4) and on
`beforeShellExecution` and `preToolUse` (edits, deletes and MCP calls) in `.cursor/hooks.json` (Cursor) --
THE SAME FILE serves both harnesses; each hook config just points its own
harness's event(s) at this one script, and this script tells the two apart by
the shape of the JSON on stdin (see `detect()`). Cursor also runs the hooks it imports from
`.claude/settings.json`, with its own `preToolUse` payload (`Shell` for `Bash`, `MCP:<tool>` for an
`mcp__<server>__<tool>` matcher); `detect()` reads both (steward Story 156.5). Antigravity registers it on
`PreToolUse` in `.agents/hooks.json`, run from `.agents/` (hence `../.agents/hooks/pre-shell.py`), with a payload that
names the tool in `toolCall` and takes `{"decision": "deny", "reason": ...}` (steward Story 158.2, live-verified
with agy 1.5.22, for `run_command`, `write_file`, `edit_file` and `call_mcp_tool`). The matcher also names agy's
model-facing `sed_file`, `notebook_edit`, `send_command_input` and `notebook_execution`; a call that reaches the hook
under one of those names is read (its `Path` or `CommandLine`) or denied, but their hook-facing names are unverified:
agy renames tools between its `init` list and the hook payload (DW-steward-158-2-review-2026-12-02-1). The path rules
and the loop-home guard read a relative path against the payload's `cwd`, never the hook process's `.agents/`.

Gemini CLI, GitHub Copilot CLI and Devin have no verified deny surface for
this hook -- for them those rules and denials stay instruction-only, as written in
AGENTS.md (see AGENTS.md's own "Session guardrails" section; do not assume
this script runs there). Cursor's `preToolUse` denies an MCP submission call as Claude Code's
`PreToolUse` does (Story 156.5; Story 85.8 had found no before-MCP deny there).

THE CLOSED LIST. `docs/governance/guild-roster.json`'s `session_denials`
array is the ONE declared source of what this hook denies and the one-line
reason it gives for each -- naming the sanctioned form. Adding a denial is a
governance act on that file, never a bare code change here. `MATCHERS` below
must carry exactly one callable per declared rule id, in both directions --
`load_denial_rules()` asserts that at every run and raises (loud, not a
silent skip) on any drift between the two. The roster is read from the tree
the hook script lives in, so the matchers and the roster always come from one
revision whatever the tool call's cwd.

Cursor's `preToolUse` (captured live from cursor-agent 2026.10.22 on 2026-11-30; the scrubbed payloads are
`tests/scripts/fixtures/cursor_hooks/`) fires before `Write` (a create and an edit alike), `StrReplace`, `Delete`,
`Shell` and `MCP:<tool>`, and takes `permission: deny`, so the file rules deny an edit before it lands, as on Claude
Code. `afterFileEdit` is still read (a post-hoc WARN: stderr plus a non-zero exit, since that event cannot deny) for a
configuration that registers it; this repository's `.cursor/hooks.json` no longer does.

FAIL CLOSED ON A PAYLOAD IT DOES NOT KNOW (Story 156.5, ruling D8). A payload whose harness or event this script does
not recognise, on a gated tool (a shell, an edit or delete, or an MCP submission tool, in any harness's spelling), is
denied with a message naming this file: exit 2 and a `permission: deny` line, which Claude Code and Cursor both read as
a block. A non-gated tool on such a payload is allowed. This is the hook's failure posture, outside the closed list:
it adds no `session_denials` id, like the import failure below.

FAIL LOUD, NEVER SILENT SKIP. A governance-file integrity problem (a missing
`session_denials` list, a rule id with no matcher or a matcher with no rule
id) raises and is surfaced via the top-level handler; the tool call itself is
never silently allowed to slip through unexamined for reasons internal to
this script. An unmatched command is not a "skip" -- it is simply not on the
closed list, and prints nothing (the harness's own permission system decides
as it always did).

This file is intentionally stdlib-only (json/re/shlex/subprocess/tomllib) --
it has to run bare via `python3`, outside any pixi environment, on whatever
interpreter launched the agent. Its reuses are pyforge-core's stdlib-only
`pyforge.core.cutover_root` (the root of record and each root's forge slug)
and `pyforge.core.loop_home` (the loop-home roots), each installed or loaded
from this tree's core source (see `_core_module()`).
"""

from __future__ import annotations

import sys

# An import that fails here would end the hook before the guarded entry at the bottom of this file maps a crash to
# exit 2, and any other exit is non-blocking: an interpreter older than 3.11 (no tomllib) would stop every denial
# silently (steward Story 155.2, ruling D18). So the imports fail closed, with one line naming the hook and the module;
# `steward init`'s row hook-python reads the same interpreter.
try:
    import bisect
    import collections
    import glob
    import importlib.util
    import json
    import os
    import re
    import shlex
    import subprocess
    import tomllib
    import traceback
    from dataclasses import dataclass, field
    from pathlib import Path
    from typing import Any, Callable, Optional
except ImportError as _import_error:
    sys.stderr.write(
        f"[pre-shell guardrail] .agents/hooks/pre-shell.py cannot import {_import_error.name or _import_error} on "
        f"Python {sys.version.split()[0]}: every session denial is off until a python3 of 3.11 or newer is first on "
        "PATH (steward init: hook-python)\n"
    )
    sys.exit(2)

# --------------------------------------------------------------------------
# Context: the normalized view of "what is this tool call" both harnesses'
# hook payloads collapse into before any rule runs.
# --------------------------------------------------------------------------


@dataclass
class Context:
    harness: str  # "claude" | "cursor" | "antigravity"
    kind: str  # "bash" | "edit_write" | "mcp"
    command: Optional[str]
    subcommands: list[list[str]] = field(default_factory=list)
    file_path: Optional[str] = None
    cwd: str = "."
    repo_root: Path = field(default_factory=Path)
    #: The conda_forge_server submission tool the call names (`submit_pr`, ...), in any spelling, or None (Story 158.1).
    mcp_tool_name: Optional[str] = None
    mcp_tool_input: dict[str, Any] = field(default_factory=dict)
    #: An edit's own input (Claude Code's `content`, `old_string`/`new_string`, `edits`), or {} where the harness's
    #: shape is not read (steward Story 165.8: a container ticket's derived lines).
    edit_input: dict[str, Any] = field(default_factory=dict)
    #: An MCP call's tool name as the payload spells it, and its server where the payload names it apart (Cursor's
    #: `mcp_server_name`, Antigravity's `ServerName`) (steward Story 168.4).
    mcp_name: Optional[str] = None
    mcp_server: Optional[str] = None
    #: Claude Code's `agent_id`, present on a hook that fires inside a subagent, and the payload's `transcript_path`
    #: (steward Story 168.4: what tells a child session from its parent).
    agent_id: Optional[str] = None
    transcript_path: Optional[str] = None


#: The edit tools, in Claude Code's and Cursor's spellings (Cursor's `Write` is a create and an edit alike).
_EDIT_TOOLS = frozenset({"Edit", "Write", "NotebookEdit", "MultiEdit", "StrReplace", "Delete"})
_SHELL_TOOLS = frozenset({"Bash", "Shell"})
#: The conda_forge_server tools whose call is outward work (`outward-mcp-submission`).
_MCP_SUBMISSION_SERVER = "conda_forge_server"
_MCP_SUBMISSION_SHORT = frozenset({"submit_pr", "prepare_submission_branch", "migrate_to_v1"})


def _mcp_submission_server(server: str) -> bool:
    """`conda_forge_server` under any server-name prefix (`plugin_cfe_conda_forge_server`), `-` read as `_`."""
    server = server.replace("-", "_")
    return server == _MCP_SUBMISSION_SERVER or server.endswith("_" + _MCP_SUBMISSION_SERVER)


def _mcp_submission_tool(name: str, server: Optional[str] = None) -> Optional[str]:
    """The short name of the conda_forge_server submission tool a call names, in any harness's spelling, or None
    (steward Story 158.1). The whole name is read lower-cased: `mcp__<server>__<tool>` (Claude Code), `mcp_<server>_<tool>`
    (Gemini CLI), `<server>-<tool>`, `<server>/<tool>` and `<server>.<tool>`, Cursor's `MCP:<tool>`, and a bare `<tool>`
    beside `mcp_server_name` (Cursor's `beforeMCPExecution`). The server matches when it is conda_forge_server under
    any prefix; `MCP:<tool>` names none, so a same-named tool of another server is held to the rule there, which only
    ever over-denies."""
    lowered = name.lower()
    if lowered.startswith("mcp:"):
        tool = lowered[len("mcp:"):]
        return tool if tool in _MCP_SUBMISSION_SHORT else None
    for tool in _MCP_SUBMISSION_SHORT:
        if lowered == tool:
            return tool if server is not None and _mcp_submission_server(server.lower()) else None
        if lowered.startswith("mcp__") and lowered.endswith("__" + tool):
            named = lowered[len("mcp__") : -len(tool) - 2]
        elif lowered.startswith("mcp_") and lowered.endswith("_" + tool):
            named = lowered[len("mcp_") : -len(tool) - 1]
        elif len(lowered) > len(tool) + 1 and lowered.endswith(tool) and lowered[-len(tool) - 1] in "-/.":
            named = lowered[: -len(tool) - 1]
        else:
            continue
        return tool if _mcp_submission_server(named) else None
    return None


#: Antigravity's tools a session denial can apply to, as `agy` 1.5.22 names them in `toolCall.name` (steward Story 158.2,
#: captured into tests/scripts/fixtures/antigravity_hooks/): its shell, its file writes (it has no delete tool), and the
#: one tool through which it calls every MCP server, naming the server and the tool in its args.
_ANTIGRAVITY_SHELL_TOOLS = frozenset({"run_command"})
_ANTIGRAVITY_EDIT_TOOLS = frozenset({"write_file", "edit_file"})
_ANTIGRAVITY_MCP_TOOL = "call_mcp_tool"
#: agy 1.5.22's other shell, code-running and file-write tools, by the model-facing names its stream's `init` lists;
#: no capture has shown their hook payload, and agy renames tools between that list and the hook (`write_to_file`
#: arrives as `write_file`), so these names may never reach the hook (the review of steward Story 158.2, M1, and the
#: Phase 3b final review, M2). A call that does arrive under one is read by its `CommandLine` (the shell and
#: code-running ones) or its `Path` (the file ones), as `run_command`'s and `write_file`'s, and otherwise denied as not
#: yet verified (fail closed) until a live capture shows their names and args (DW-steward-158-2-review-2026-12-02-1).
_ANTIGRAVITY_UNVERIFIED_SHELL_TOOLS = frozenset({"send_command_input", "notebook_execution"})
_ANTIGRAVITY_UNVERIFIED_EDIT_TOOLS = frozenset({"sed_file", "notebook_edit"})
_ANTIGRAVITY_UNVERIFIED_TOOLS = _ANTIGRAVITY_UNVERIFIED_SHELL_TOOLS | _ANTIGRAVITY_UNVERIFIED_EDIT_TOOLS


def _antigravity_call(payload: dict[str, Any]) -> Optional[tuple[str, dict[str, Any]]]:
    """`(toolCall.name, toolCall.args)` of an Antigravity payload, the args `{}` when they are not an object; `None`
    for a payload with no `toolCall` object naming a tool (every other harness's)."""
    call = payload.get("toolCall")
    if not isinstance(call, dict) or not isinstance(call.get("name"), str):
        return None
    args = call.get("args")
    return call["name"], args if isinstance(args, dict) else {}


def _antigravity_kind(name: str, args: dict[str, Any]) -> Optional[str]:
    """The kind of an Antigravity call: `bash`, `edit_write` or `mcp` when its args carry the key the hook reads
    (`CommandLine`, `Path`, `ToolName`), `other` for a tool no denial covers, `None` for a gated tool whose args lack
    that key."""
    if name in _ANTIGRAVITY_SHELL_TOOLS or name in _ANTIGRAVITY_UNVERIFIED_SHELL_TOOLS:
        return "bash" if isinstance(args.get("CommandLine"), str) else None
    if name in _ANTIGRAVITY_EDIT_TOOLS or name in _ANTIGRAVITY_UNVERIFIED_EDIT_TOOLS:
        return "edit_write" if isinstance(args.get("Path"), str) else None
    if name == _ANTIGRAVITY_MCP_TOOL:
        return "mcp" if isinstance(args.get("ToolName"), str) else None
    return "other"


def _is_gated_tool(payload: dict[str, Any]) -> bool:
    """Whether a payload names a tool a session denial can apply to, in any harness's spelling."""
    antigravity = _antigravity_call(payload)
    if antigravity is not None:
        name = antigravity[0]
        return (
            name in _ANTIGRAVITY_SHELL_TOOLS
            or name in _ANTIGRAVITY_EDIT_TOOLS
            or name == _ANTIGRAVITY_MCP_TOOL
            or name in _ANTIGRAVITY_UNVERIFIED_TOOLS
        )
    tool_name = payload.get("tool_name")
    if not isinstance(tool_name, str):
        return False
    if tool_name in _SHELL_TOOLS or tool_name in _EDIT_TOOLS:
        return True
    server = payload.get("mcp_server_name")
    return _mcp_submission_tool(tool_name, server if isinstance(server, str) else None) is not None


def detect(payload: dict[str, Any]) -> tuple[str, str]:
    """Return (harness, kind) for the hook payload on stdin.

    Claude Code's `PreToolUse` wraps everything in `tool_name`/`tool_input`. Cursor's `preToolUse` does too (the
    same payload reaches a hook Cursor imports from `.claude/settings.json`), while its `beforeShellExecution`,
    `beforeMCPExecution` and `afterFileEdit` are flat, keyed off `hook_event_name`. `kind` is "other" for anything
    neither harness's session-guardrail surface covers (Claude's Read, Cursor's sessionStart) -- `main()` no-ops on
    "other" -- and "gated-unknown" for a payload this script does not recognise on a gated tool, which `main()`
    denies (fail closed, Story 156.5).
    """
    event = payload.get("hook_event_name")
    tool_name = payload.get("tool_name")
    if event == "PreToolUse":
        if tool_name == "Bash":
            return "claude", "bash"
        if tool_name in ("Edit", "Write", "NotebookEdit"):
            return "claude", "edit_write"
        if isinstance(tool_name, str) and (tool_name.startswith("mcp__") or _mcp_submission_tool(tool_name)):
            return "claude", "mcp"
        return "claude", "other"
    if event == "preToolUse":
        if tool_name in _SHELL_TOOLS:
            return "cursor", "bash"
        if tool_name in _EDIT_TOOLS:
            return "cursor", "edit_write"
        if isinstance(tool_name, str) and (tool_name.startswith("MCP:") or _mcp_submission_tool(tool_name)):
            return "cursor", "mcp"
        return "cursor", "other"
    if event == "beforeShellExecution":
        return "cursor", "bash"
    if event == "beforeMCPExecution":
        return "cursor", "mcp"
    if event == "afterFileEdit":
        return "cursor", "edit_write"
    # Story 158.2: Antigravity names the tool in `toolCall`, beside `hookEventName` (agy 1.5.4 and later; earlier
    # versions sent none, read as PreToolUse). A gated tool whose args lack the key the hook reads fails closed.
    antigravity = _antigravity_call(payload)
    if antigravity is not None and event is None and tool_name is None:
        if payload.get("hookEventName", "PreToolUse") != "PreToolUse":
            return "antigravity", "other"
        kind = _antigravity_kind(*antigravity)
        if kind is None:
            return "antigravity", "gated-unknown" if _is_gated_tool(payload) else "other"
        return "antigravity", kind
    if _is_gated_tool(payload):
        return "unknown", "gated-unknown"
    return "unknown", "other"


def build_context(harness: str, kind: str, payload: dict[str, Any]) -> Context:
    command: Optional[str] = None
    file_path: Optional[str] = None
    edit_input: dict[str, Any] = {}

    if harness == "claude":
        cwd = payload.get("cwd") or os.getcwd()
        tool_input = payload.get("tool_input") or {}
        if kind == "bash":
            command = tool_input.get("command")
        elif kind == "edit_write":
            # Edit/Write carry `file_path`; NotebookEdit carries `notebook_path`.
            file_path = tool_input.get("file_path") or tool_input.get("notebook_path")
            edit_input = tool_input if isinstance(tool_input, dict) else {}
    elif harness == "antigravity":
        # Story 158.2: the agent's working directory is `cwd` (agy 1.5.4+), else its first workspace path; the shell
        # command is `CommandLine` and a file tool's path `Path`, absolute (the captured fixtures).
        _name, agy_args = _antigravity_call(payload) or ("", {})
        workspaces = payload.get("workspacePaths") or []
        cwd = payload.get("cwd") or (workspaces[0] if workspaces else os.getcwd())
        if kind == "bash":
            command = agy_args.get("CommandLine")
        elif kind == "edit_write":
            file_path = agy_args.get("Path")
    else:  # cursor
        roots = payload.get("workspace_roots") or []
        tool_input = payload.get("tool_input")
        nested = tool_input if isinstance(tool_input, dict) else {}
        # Cursor sends `cwd: ""` on some events: fall back to the tool's own cwd, then the first workspace root.
        cwd = payload.get("cwd") or nested.get("cwd") or (roots[0] if roots else os.getcwd())
        if kind == "bash":
            command = payload.get("command") or nested.get("command")
        elif kind == "edit_write":
            file_path = payload.get("file_path") or nested.get("file_path")

    subcommands = normalised_subcommands(command) if command else []
    repo_root = find_repo_root(cwd)
    mcp_tool_name: Optional[str] = None
    mcp_tool_input: dict[str, Any] = {}
    mcp_name: Optional[str] = None
    mcp_server: Optional[str] = None
    if kind == "mcp":
        # Claude's PreToolUse and Cursor's preToolUse: the tool's name in any spelling, with an object input;
        # Cursor's beforeMCPExecution: the bare tool name, `mcp_server_name` and the input as a JSON string.
        # Antigravity's call_mcp_tool names the server and the tool in its args, the input as `Arguments` (Story 158.2).
        if harness == "antigravity":
            _name, agy_args = _antigravity_call(payload) or ("", {})
            name, server, raw_input = agy_args.get("ToolName"), agy_args.get("ServerName"), agy_args.get("Arguments")
        else:
            name, server, raw_input = payload.get("tool_name"), payload.get("mcp_server_name"), payload.get("tool_input")
        if isinstance(name, str):
            mcp_tool_name = _mcp_submission_tool(name, server if isinstance(server, str) else None)
            mcp_name = name
        if isinstance(server, str):
            mcp_server = server
        elif isinstance(payload.get("mcp_server"), dict) and isinstance(payload["mcp_server"].get("name"), str):
            # Claude Code's `mcp_server` object (`name`, `source`) on an MCP tool's payload (steward Story 168.4).
            mcp_server = payload["mcp_server"]["name"]
        if isinstance(raw_input, str):
            try:
                raw_input = json.loads(raw_input)
            except json.JSONDecodeError:
                raw_input = {}
        if isinstance(raw_input, dict):
            mcp_tool_input = raw_input
    agent_id = payload.get("agent_id")
    transcript = payload.get("transcript_path")
    return Context(
        harness=harness,
        kind=kind,
        command=command,
        subcommands=subcommands,
        file_path=file_path,
        cwd=cwd,
        repo_root=repo_root,
        mcp_tool_name=mcp_tool_name,
        mcp_tool_input=mcp_tool_input,
        edit_input=edit_input,
        mcp_name=mcp_name,
        mcp_server=mcp_server,
        agent_id=agent_id if isinstance(agent_id, str) and agent_id else None,
        transcript_path=transcript if isinstance(transcript, str) and transcript else None,
    )


# --------------------------------------------------------------------------
# Command tokenization -- heuristic, not a shell. Good enough to recognize
# the closed session-denial forms; not a sandbox and not trying to be one.
# --------------------------------------------------------------------------


def _tokenize(chunk: str) -> list[str]:
    try:
        return shlex.split(chunk)
    except ValueError:
        return chunk.split()


def _split_respecting_quotes(command: str) -> list[str]:
    """Split on `&&`, `||`, `;`, `|` and newlines -- but never inside a
    single- or double-quoted span. A regex-only split (matching on the raw
    characters) shatters a quoted multi-line argument -- e.g. a heredoc
    embedded in `-m "$(cat <<'EOF' ... EOF)"` -- into unrelated fragments,
    which drops the rest of the argument (including an attribution line)
    from the chunk `match_git_commit_guardrail` ever sees.
    """
    return [part for part, _op in _split_with_operators(command)]


def _split_with_operators(command: str) -> list[tuple[str, tuple[str, ...]]]:
    """`_split_respecting_quotes`, each part with the operators that end it (`&&`, `||`, `;`, `|` or a newline; none
    for the last), an empty part's operators joined onto the part before it, less a new line that follows an operator
    (steward Story 168.4: a landing finalize runs only after a merge that succeeded when every operator between them
    is `&&`, and `&&` then a new line is still `&&`)."""
    parts: list[tuple[str, tuple[str, ...]]] = []
    buf: list[str] = []
    in_single = False
    in_double = False
    i = 0
    n = len(command)
    while i < n:
        ch = command[i]
        if in_single:
            buf.append(ch)
            in_single = ch != "'"
            i += 1
            continue
        if in_double:
            if ch == "\\" and i + 1 < n:
                buf.append(ch)
                buf.append(command[i + 1])
                i += 2
                continue
            buf.append(ch)
            if ch == '"':
                in_double = False
            i += 1
            continue
        if ch == "'":
            in_single = True
            buf.append(ch)
            i += 1
            continue
        if ch == '"':
            in_double = True
            buf.append(ch)
            i += 1
            continue
        if ch == "\\" and i + 1 < n:
            buf.append(ch)
            buf.append(command[i + 1])
            i += 2
            continue
        two = command[i : i + 2]
        if two in ("&&", "||"):
            parts.append(("".join(buf), (two,)))
            buf = []
            i += 2
            continue
        if ch in (";", "\n", "|"):
            parts.append(("".join(buf), (ch,)))
            buf = []
            i += 1
            continue
        buf.append(ch)
        i += 1
    parts.append(("".join(buf), ()))
    kept: list[tuple[str, tuple[str, ...]]] = []
    for text, ops in parts:
        if text.strip():
            kept.append((text.strip(), ops))
        elif kept:
            follows = kept[-1][1]
            # A new line right after `&&`, `||`, `|`, `;` or another new line continues the line; it adds no operator.
            kept[-1] = (kept[-1][0], follows + (tuple(op for op in ops if op != "\n") if follows else ops))
    return kept


def split_subcommands(command: str) -> list[list[str]]:
    """Split a shell command into per-subcommand token lists.

    Splits on `&&`, `||`, `;`, `|` and newlines (quote-aware -- see
    `_split_respecting_quotes`), then also recurses into `bash -c "..."` /
    `sh -c "..."` / `zsh -c "..."` payloads so a wrapped inner command is
    still visible to the rule matchers.
    """
    chunks = _split_respecting_quotes(command)
    result: list[list[str]] = []
    for chunk in chunks:
        tokens = _tokenize(chunk)
        if not tokens:
            continue
        result.append(tokens)
        inner = _shell_c_payload(tokens)
        if inner is not None:
            result.extend(split_subcommands(inner))
    return result


_SHELLS = ("bash", "sh", "zsh")
# Prefix commands that run the rest of the line, each with the options that take an argument.
_WRAPPERS: dict[str, tuple[str, ...]] = {
    "env": ("-u", "--unset", "-C", "--chdir", "-S", "--split-string"),
    "timeout": ("-k", "--kill-after", "-s", "--signal"),
    "nice": ("-n", "--adjustment"),
    "nohup": (),
    "sudo": ("-u", "-g", "-C", "-D", "-h", "-p", "-U"),
    "command": (),
    "exec": ("-a",),
}
_SHELL_ARG_OPTS = ("-o", "+o", "-O", "+O", "--rcfile", "--init-file")


def _shell_c_payload(tokens: list[str]) -> Optional[str]:
    """The `-c` payload of `bash -c "..."`, also behind prefix commands (`env`, `timeout N`,
    `nohup`, `nice`, `sudo`, `command`, `exec`), with a bundled option such as `-lc`, and past
    long options and `-o <opt>` (Story 118.8 reviews)."""
    i = 0
    while i < len(tokens):
        name = os.path.basename(tokens[i])
        if name not in _WRAPPERS:
            break
        i += 1
        takes_arg = _WRAPPERS[name]
        while i < len(tokens):
            tok = tokens[i]
            if tok in takes_arg:
                i += 2
            elif tok.startswith("-") or (name == "env" and "=" in tok):
                i += 1
            elif name == "timeout" and tok[:1].isdigit():
                i += 1  # the DURATION operand
                break
            else:
                break
    if i >= len(tokens) or os.path.basename(tokens[i]) not in _SHELLS:
        return None
    j = i + 1
    while j < len(tokens) - 1:
        opt = tokens[j]
        if opt in _SHELL_ARG_OPTS:
            j += 2
            continue
        if opt.startswith("--"):
            j += 1
            continue
        if not opt.startswith(("-", "+")):
            break
        if opt.startswith("-") and "c" in opt[1:]:
            return tokens[j + 1]
        j += 1
    return None


# Steward Story 134.2 (DW-steward-review-2026-11-24-4): every subcommand is also read in
# its normal form, so a rule anchored on the executable is not skipped by what stands
# before it. The normal form is ADDED beside the tokens as written, never put in their
# place: a rule that matched the written form still matches it.
_ASSIGNMENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*\+?=")
_NORMAL_FORM_WRAPPERS: dict[str, tuple[str, ...]] = {
    **_WRAPPERS,
    "time": ("-f", "--format", "-o", "--output"),
    "builtin": (),
}
_SHELL_LEADERS = frozenset({"(", "{", "!", "if", "then", "elif", "else", "while", "until", "do"})


def _command_tokens(tokens: list[str]) -> list[str]:
    """`tokens` without the environment assignments that stand before the executable."""
    i = 0
    while i < len(tokens) and _ASSIGNMENT_RE.match(tokens[i]):
        i += 1
    return tokens[i:]


def _normal_form(tokens: list[str]) -> list[str]:
    """The assignments a command carries, then the command with its executable reduced to
    a basename: leading assignments, the prefix commands (`env`, `command`, `time`, `nice`,
    `nohup`, `exec`, `timeout`, `sudo`, `builtin`), a subshell or brace opener, `!` and the
    shell keywords that stand before a command are taken off. `[]` when no command is left
    (`env` alone) or the line only looks a command up (`command -v <name>`)."""
    toks = list(tokens)
    assignments: list[str] = []
    opened = False
    for _ in range(len(tokens) + 1):  # each pass takes at least one token off or stops
        if not toks:
            return []
        head = toks[0]
        if head in _SHELL_LEADERS:
            opened = opened or head == "("
            toks = toks[1:]
            continue
        if len(head) > 1 and head[0] in "({" and head.lstrip("({"):
            opened = opened or "(" in head[: len(head) - len(head.lstrip("({"))]
            toks = [head.lstrip("({"), *toks[1:]]
            continue
        if _ASSIGNMENT_RE.match(head):
            assignments.append(head)
            toks = toks[1:]
            continue
        name = os.path.basename(head)
        if name not in _NORMAL_FORM_WRAPPERS:
            break
        takes_arg = _NORMAL_FORM_WRAPPERS[name]
        i = 1
        while i < len(toks):
            tok = toks[i]
            if name == "env" and tok in ("-S", "--split-string") and i + 1 < len(toks):
                toks = [*toks[: i + 1], *_tokenize(toks[i + 1]), *toks[i + 2 :]]
                i += 1
            elif name == "env" and tok.startswith("--split-string="):
                toks = [*toks[:i], "-S", *_tokenize(tok.split("=", 1)[1]), *toks[i + 1 :]]
                i += 1
            elif name == "command" and tok in ("-v", "-V"):
                return []
            elif tok in takes_arg:
                i += 2
            elif tok.startswith("-"):
                i += 1
            elif name == "env" and _ASSIGNMENT_RE.match(tok):
                assignments.append(tok)
                i += 1
            elif name == "timeout" and tok[:1].isdigit():
                i += 1  # the DURATION operand
                break
            else:
                break
        toks = toks[i:]
    if not toks:
        return []
    if opened:
        while toks and toks[-1] in (")", "}"):
            toks = toks[:-1]
        if not toks:
            return []
        toks = [*toks[:-1], toks[-1].rstrip(")") or toks[-1]]
    return [*assignments, os.path.basename(toks[0]) or toks[0], *toks[1:]]


def _background_segments(tokens: list[str]) -> list[list[str]]:
    """`a & b` holds two commands; `_split_respecting_quotes` leaves a lone `&` in place."""
    if "&" not in tokens:
        return []
    segments: list[list[str]] = []
    current: list[str] = []
    for tok in tokens:
        if tok == "&":
            if current:
                segments.append(current)
            current = []
        else:
            current.append(tok)
    if current:
        segments.append(current)
    return segments


def normalised_subcommands(command: str, _depth: int = 0) -> list[list[str]]:
    """`split_subcommands(command)`, each list followed by its normal form where the two
    differ, and by the commands of a `bash -c` payload only the normal form shows."""
    result: list[list[str]] = []
    seen: set[tuple[str, ...]] = set()

    def add(tokens: list[str]) -> None:
        key = tuple(tokens)
        if tokens and key not in seen:
            seen.add(key)
            result.append(tokens)

    for written in split_subcommands(command):
        add(written)
        for tokens in (written, *_background_segments(written)):
            add(tokens)
            normal = _normal_form(tokens)
            if not normal:
                continue
            add(normal)
            if _depth >= 8:
                continue
            # A `bash -c` payload is read whole again, so its own substitutions and normal
            # forms are read too (Story 139.1); `split_subcommands` already added its plain
            # token lists, and `add` keeps each list once.
            inner = _shell_c_payload(tokens)
            if inner is None:
                inner = _shell_c_payload(_command_tokens(normal))
            if inner is not None:
                # `shlex` keeps `\$` and `` \` `` inside double quotes, where bash removes the
                # backslash, so `bash -c "echo \$(cmd)"` runs `cmd`: read that form as well.
                unescaped = inner.replace("\\$", "$").replace("\\`", "`")
                for payload in dict.fromkeys((inner, unescaped)):
                    for sub in normalised_subcommands(payload, _depth + 1):
                        add(sub)
    # Steward Story 139.1: the commands inside a `$(...)`, a backtick pair or a process
    # substitution run too, so every rule reads them beside the outer command. Added,
    # never in place of a token list: tightening only.
    if _depth < 8:
        for body in _substitution_bodies(command):
            for sub in normalised_subcommands(body, _depth + 1):
                add(sub)
    return result


def _contains(tokens: list[str], seq: list[str]) -> bool:
    n = len(seq)
    return any(tokens[i : i + n] == seq for i in range(len(tokens) - n + 1))


def _has_long_flag(tokens: list[str], flag: str) -> bool:
    """`flag`, `flag=...`, or an argparse abbreviation of it (`--ye` for `--yes`): steward's
    parsers keep argparse's allow_abbrev, so an exact-token check is bypassed (Story 118.8 review)."""
    for raw in tokens:
        # `--yes)` in a subshell, `--yes>log` with a redirect glued on (Story 118.8 review)
        tok = re.split(r"[)(;<>|&]", raw, maxsplit=1)[0]
        if tok == flag or tok.startswith(flag + "="):
            return True
        if len(tok) >= 3 and tok.startswith("--") and flag.startswith(tok):
            return True
    return False


def _is_steward_invocation(tokens: list[str]) -> bool:
    """`steward` as a token or a binary path, `pyforge steward ...`, or `python -m pyforge.steward`."""
    return any(
        tok == "steward" or os.path.basename(tok) == "steward" or tok.startswith("pyforge.steward")
        for tok in tokens
    )


# --------------------------------------------------------------------------
# Small git/pixi helpers, all defensive: a subprocess failure degrades a
# single check to "no evidence of a match", never a script crash.
# --------------------------------------------------------------------------


def _git(args: list[str], cwd: str) -> Optional[str]:
    try:
        out = subprocess.run(
            ["git", *args], cwd=cwd, capture_output=True, text=True, timeout=5
        )
    # ValueError: a NUL in a `git -C` path; it degrades as a missing directory does.
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    if out.returncode != 0:
        return None
    return out.stdout.strip()


def find_repo_root(cwd: str) -> Path:
    top = _git(["rev-parse", "--show-toplevel"], cwd)
    if top:
        return Path(top)
    # Fallback: this script lives at <repo_root>/.agents/hooks/pre-shell.py.
    return Path(__file__).resolve().parents[2]


def is_worktree(cwd: str) -> bool:
    common = _git(["rev-parse", "--git-common-dir"], cwd)
    gitdir = _git(["rev-parse", "--git-dir"], cwd)
    if common is None or gitdir is None:
        return False
    common_abs = os.path.normpath(os.path.join(cwd, common))
    gitdir_abs = os.path.normpath(os.path.join(cwd, gitdir))
    return common_abs != gitdir_abs


def get_branch(cwd: str) -> Optional[str]:
    return _git(["rev-parse", "--abbrev-ref", "HEAD"], cwd)


def git_checkout_state(cwd: str) -> Optional[tuple[str, bool]]:
    """Return (branch, is_worktree), or None when `cwd` is not a git repo at
    all -- callers must treat None as "unknown", never as "primary
    checkout"."""
    branch = get_branch(cwd)
    if branch is None:
        return None
    return branch, is_worktree(cwd)


def is_tracked(repo_root: Path, path: str) -> bool:
    try:
        out = subprocess.run(
            ["git", "ls-files", "--error-unmatch", path],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return out.returncode == 0


_COMMIT_MSG_HOOK_CACHE: dict[Path, Any] = {}


def _commit_msg_hook(repo_root: Path):
    """Dynamically load `scripts/commit_msg_hook.py` from the target repo.

    Reused rather than reimplemented so the two enforcement points (this
    hook, pre-emptive; the `commit-msg` git hook, authoritative) can never
    drift on what counts as an AI-attribution line.
    """
    cached = _COMMIT_MSG_HOOK_CACHE.get(repo_root)
    if cached is not None:
        return cached
    path = repo_root / "scripts" / "commit_msg_hook.py"
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("_pre_shell_commit_msg_hook", path)
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    _COMMIT_MSG_HOOK_CACHE[repo_root] = module
    return module


_BUNDLED_SHORT_M_RE = re.compile(r"^-[a-zA-Z]*m$")
_BUNDLED_SHORT_F_RE = re.compile(r"^-[a-zA-Z]*F$")
_STDIN_NAMES = ("-", "/dev/stdin", "/dev/fd/0", "/proc/self/fd/0")
_HEREDOC_OPEN_RE = re.compile(
    r"<<(?!<)-?[ \t]*(?P<quote>['\"]?)(?P<tag>[A-Za-z_][A-Za-z0-9_]*)(?P=quote)"
)
_STDIN_WRITERS = frozenset({"echo", "printf"})
_MESSAGE_FILE_LIMIT = 1_000_000  # bytes of a message file read for the attribution check


def _extract_commit_message(tokens: list[str], cwd: str) -> Optional[str]:
    parts: list[str] = []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        # `-m`/`--message`, and a bundled short-option cluster ending in `m`
        # (e.g. `-am`) -- git accepts either, and `-am` is the common form.
        if tok in ("-m", "--message") or _BUNDLED_SHORT_M_RE.fullmatch(tok):
            if i + 1 < len(tokens):
                parts.append(tokens[i + 1])
            i += 2
            continue
        if tok.startswith("--message="):
            parts.append(tok.split("=", 1)[1])
            i += 1
            continue
        # `-m<msg>` in one token (`-m"..."` once the shell has joined it); checked from
        # the `commit` verb on, so a global `-m...` before it is never read as a message.
        if tok.startswith("-m") and len(tok) > 2 and "commit" in tokens[:i]:
            parts.append(tok[2:])
            i += 1
            continue
        if tok in ("-F", "--file"):
            if i + 1 < len(tokens):
                parts.append(_read_message_file(tokens[i + 1], cwd))
            i += 2
            continue
        if tok.startswith("--file="):
            parts.append(_read_message_file(tok.split("=", 1)[1], cwd))
            i += 1
            continue
        i += 1
    parts = [p for p in parts if p]
    return "\n".join(parts) if parts else None


def _commit_reads_stdin(tokens: list[str]) -> bool:
    """`git commit -F -` in any spelling: the message is whatever stands on stdin."""
    for i, tok in enumerate(tokens):
        if (
            (tok in ("-F", "--file") or _BUNDLED_SHORT_F_RE.fullmatch(tok))
            and i + 1 < len(tokens)
            and tokens[i + 1] in _STDIN_NAMES
        ):
            return True
        if tok.startswith("--file=") and tok.split("=", 1)[1] in _STDIN_NAMES:
            return True
        if tok.startswith("-F") and tok[2:] in _STDIN_NAMES:
            return True
    return False


def _heredoc_body_spans(text: str) -> list[tuple[int, int, bool]]:
    """`(start, end, quoted)` of every here-document body in `text`, in one linear pass
    (Story 134.2; spans, Story 139.1). `quoted` is whether the opener's tag is quoted
    (`<<'EOF'`, `<<"EOF"`): bash expands nothing in such a body.

    A body runs from the line after its `<<TAG` opener to the first later line that is
    TAG alone (blanks and tabs aside). An opener with no terminator runs to the end of
    the text, as bash runs it, and ends the scan: every later body stands inside it. A
    backreferencing regex re-scanned to the end for each unterminated opener, which grew
    with the square of the command length."""
    lines = text.split("\n")
    line_starts: list[int] = []
    offset = 0
    terminators: dict[str, list[int]] = {}  # TAG -> indexes of the lines that are TAG alone
    for index, line in enumerate(lines):
        line_starts.append(offset)
        offset += len(line) + 1
        word = line.strip(" \t")
        if word:
            terminators.setdefault(word, []).append(index)
    spans: list[tuple[int, int, bool]] = []
    pos = 0
    while True:
        opener = _HEREDOC_OPEN_RE.search(text, pos)
        if opener is None:
            break
        line_index = bisect.bisect_right(line_starts, opener.end()) - 1
        if line_index + 1 >= len(lines):  # no newline after the opener: no body
            pos = opener.start() + 1
            continue
        body_line = line_index + 1
        candidates = terminators.get(opener.group("tag"), [])
        found = bisect.bisect_left(candidates, body_line)
        body_start = line_starts[body_line]
        quoted = bool(opener.group("quote"))
        if found == len(candidates):
            spans.append((body_start, len(text), quoted))
            break
        end_line = candidates[found]
        spans.append((body_start, line_starts[end_line], quoted))
        pos = line_starts[end_line] + len(lines[end_line])
    return spans


def _heredoc_bodies(text: str) -> list[str]:
    """The body of every here-document in `text` (Story 134.2)."""
    return [text[start:end] for start, end, _quoted in _heredoc_body_spans(text)]


def _without_heredoc_bodies(text: str) -> tuple[str, list[str]]:
    """`text` with every here-document body cut out at its own position, and the bodies
    bash expands (an unquoted tag). A body is text, not a command line: a commit message or
    PR body that only mentions a command is not read as one (Story 139.1)."""
    spans = _heredoc_body_spans(text)
    expanded = [text[start:end] for start, end, quoted in spans if not quoted]
    for start, end, _quoted in reversed(spans):
        text = text[:start] + text[end:]
    return text, expanded


_COMMENT_AFTER = frozenset(" \t\n;|&()")


def _scan_substitutions(text: str, *, shell_quotes: bool) -> list[str]:
    """The body of each outermost `$(...)`, backtick pair and (outside double quotes)
    `<(...)` / `>(...)` in `text` (Story 139.1). With `shell_quotes`, the text is a
    command line: single-quoted and `$'...'` text expands nothing, a `#` that starts a word
    comments out the rest of its line, and `<(`/`>(` inside double quotes are literal.
    Without it, the text is an unquoted here-document body, where quotes and `#` are
    literal and only `$(...)` and backticks expand."""
    bodies: list[str] = []
    n = len(text)
    i = 0
    in_double = False
    while i < n:
        ch = text[i]
        if ch == "\\":
            i += 2
            continue
        if shell_quotes and not in_double:
            if ch == "#" and (i == 0 or text[i - 1] in _COMMENT_AFTER):
                newline = text.find("\n", i)
                i = n if newline == -1 else newline + 1
                continue
            if text.startswith("$'", i):
                j = i + 2
                while j < n and text[j] != "'":
                    j += 2 if text[j] == "\\" else 1
                i = j + 1
                continue
            if ch == "'":
                close = text.find("'", i + 1)
                i = n if close == -1 else close + 1
                continue
        if shell_quotes and ch == '"':
            in_double = not in_double
            i += 1
            continue
        if ch == "`":
            j = i + 1
            while j < n and text[j] != "`":
                j += 2 if text[j] == "\\" else 1
            body = text[i + 1 : min(j, n)]
            bodies.append(body.replace("\\`", "`").replace("\\$", "$").replace("\\\\", "\\"))
            i = j + 1
            continue
        if text.startswith("$((", i):
            i += 3
            continue
        if text.startswith("$(", i) or (
            shell_quotes and not in_double and text.startswith(("<(", ">("), i)
        ):
            depth = 1
            j = i + 2
            quote = ""
            while j < n and depth:
                c = text[j]
                if quote:
                    if c == "\\" and quote == '"':
                        j += 1
                    elif c == quote:
                        quote = ""
                elif c == "\\":
                    j += 1
                elif c in ("'", '"'):
                    quote = c
                elif c == "(":
                    depth += 1
                elif c == ")":
                    depth -= 1
                j += 1
            end = j - 1 if depth == 0 else n
            bodies.append(text[i + 2 : end])
            i = j
            continue
        i += 1
    return [body for body in bodies if body.strip()]


def _substitution_bodies(command: str) -> list[str]:
    """The body of each outermost command substitution (`$(...)`, backticks) and process
    substitution (`<(...)`, `>(...)`) in `command`, in order (steward Story 139.1): those
    of the command line with every here-document body cut out, then those of each body
    bash expands (an unquoted tag). Parentheses nest and a quote inside a `$(...)` body is
    respected, so `$(echo ')')` closes where bash closes it; an opener with no close takes
    the rest of the text. A nested substitution is the caller's to find, by reading the
    body again. Not read: a `case` pattern's `)` inside a `$(...)` closes it early."""
    line, expanded = _without_heredoc_bodies(command)
    bodies = _scan_substitutions(line, shell_quotes=True)
    for body in expanded:
        bodies.extend(_scan_substitutions(body, shell_quotes=False))
    return bodies


def _stdin_text_in_command(command: str, tokens: list[str], cwd: str) -> str:
    """What the command text itself puts on a commit's stdin (Story 134.2): the body of a
    here-document, a here-string, the arguments of an `echo`/`printf` and a file named by
    `< file` or `cat file`. A message the text does not carry cannot be read before the
    command runs; the `commit-msg` git hook remains the guarantee for it."""
    parts: list[str] = _heredoc_bodies(command)
    for i, tok in enumerate(tokens):
        if tok == "<<<" and i + 1 < len(tokens):
            parts.append(tokens[i + 1])
        elif tok.startswith("<<<") and len(tok) > 3:
            parts.append(tok[3:])
        elif tok == "<" and i + 1 < len(tokens):
            parts.append(_read_message_file(tokens[i + 1], cwd))
        elif tok.startswith("<") and not tok.startswith("<<") and len(tok) > 1:
            parts.append(_read_message_file(tok[1:], cwd))
    for other in split_subcommands(command):
        cmd = _command_tokens(_normal_form(other) or other)
        if not cmd:
            continue
        if cmd[0] in _STDIN_WRITERS:
            for arg in cmd[1:]:
                parts.append(arg.replace("\\n", "\n"))
        elif cmd[0] == "cat":
            for arg in cmd[1:]:
                if not arg.startswith(("-", "<")):
                    parts.append(_read_message_file(arg, cwd))
    return "\n".join(p for p in parts if p)


def _read_message_file(name: str, cwd: str) -> str:
    if name in _STDIN_NAMES:
        return ""
    try:
        path = Path(os.path.expanduser(name))
        if not path.is_absolute():
            path = Path(cwd) / path
        if not path.is_file():  # never a device or a pipe: reading one would not return
            return ""
        with path.open("rb") as handle:
            return handle.read(_MESSAGE_FILE_LIMIT).decode("utf-8", errors="replace")
    except (OSError, ValueError):
        return ""


# --------------------------------------------------------------------------
# Rule matchers -- one per `session_denials` id, dispatched by id via
# MATCHERS below. Each returns a reason string (naming the sanctioned form)
# on a match, or None.
# --------------------------------------------------------------------------


_PY_INTERPRETER_RE = re.compile(r"python3?(\.\d+)?")


def _has_python_pip_install(tokens: list[str]) -> bool:
    """`python`/`python3`/`python3.14`/... `-m pip install` -- version-tolerant
    so a Python invoked by its exact pinned minor version is still caught."""
    for i in range(len(tokens) - 3):
        if (
            _PY_INTERPRETER_RE.fullmatch(tokens[i])
            and tokens[i + 1] == "-m"
            and tokens[i + 2] == "pip"
            and tokens[i + 3] == "install"
        ):
            return True
    return False


def match_adhoc_package_install(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    for tokens in ctx.subcommands:
        # Basename-lowered: `npx` invoked as `/usr/bin/npx` or
        # `./node_modules/.bin/npx` must be recognized the same as bare `npx`.
        low = [Path(t).name.lower() for t in tokens]
        if (
            _contains(low, ["pip", "install"])
            or _contains(low, ["pip3", "install"])
            or _contains(low, ["uv", "pip", "install"])
            or _contains(low, ["conda", "install"])
            or _contains(low, ["mamba", "install"])
            or _contains(low, ["micromamba", "install"])
            or _has_python_pip_install(low)
        ):
            return str(rule["reason"])
        if "npx" in low and not _allowed_skills_form(low[low.index("npx") + 1 :]):
            return str(rule["reason"])
    return None


def _allowed_skills_form(args: list[str]) -> bool:
    """The three Skills CLI forms the roster allows after `npx` (operator ruling 2026-12-07 (ab), steward Story
    165.8), read in the locked CLI (`skills` 1.9.1): `skills add`, `skills install` with `--frozen-lockfile` (a
    restore from skills-lock.json that may not change it) and `skills update`. A versioned package (`skills@1.9.1`)
    and the CLI's aliases (`i`, `experimental_install`, `upgrade`) are other forms. The lock check of steward Story
    164.1 judges the refs an update leaves; the hook judges no ref."""
    words = [t for t in args if not t.startswith("-")]
    if words[:1] != ["skills"] or len(words) < 2:
        return False
    if words[1] in ("add", "update"):
        return True
    return words[1] == "install" and "--frozen-lockfile" in args and "--no-frozen-lockfile" not in args


def match_pixi_add_or_update(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    for written in ctx.subcommands:
        tokens = _command_tokens(written)
        if len(tokens) >= 2 and tokens[0] == "pixi" and tokens[1] in ("add", "update"):
            return str(rule["reason"])
    return None


def match_steward_estate_transitive(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    for tokens in ctx.subcommands:
        if not _has_long_flag(tokens, "--transitive"):
            continue
        if not _contains(tokens, ["estate", "refresh"]):
            continue
        if not _is_steward_invocation(tokens):
            continue
        return str(rule["reason"])
    return None


def match_steward_estate_realize_yes(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    for tokens in ctx.subcommands:
        if not _has_long_flag(tokens, "--yes"):
            continue
        if not _contains(tokens, ["estate", "realize"]):
            continue
        if not _is_steward_invocation(tokens):
            continue
        return str(rule["reason"])
    return None


def match_steward_deploy_nic_up_yes(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """Story 118.8 (spec-pyforge-steward CAP-176): a `deploy nic up --yes` is the operator's
    consent to a non-local NKP bring-up. kind's local `up` never takes `--yes`."""
    for tokens in ctx.subcommands:
        if not _has_long_flag(tokens, "--yes"):
            continue
        if not _contains(tokens, ["deploy", "nic", "up"]):
            continue
        if not _is_steward_invocation(tokens):
            continue
        return str(rule["reason"])
    return None


def match_git_commit_guardrail(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    reasons = rule["reason"]
    for written in ctx.subcommands:
        tokens = _command_tokens(written)
        if not tokens or tokens[0] != "git":
            continue
        # `git -c k=v commit`, `git -C dir commit`: one form, read through the helper
        # every other git rule uses; the checkout judged is the one `-C` names.
        sub = _git_subcommand_tokens(tokens)
        if not sub or sub[0] != "commit":
            continue
        git_cwd = _git_commit_cwd(tokens, ctx.cwd)
        state = git_checkout_state(git_cwd)
        if state is not None:
            branch, in_worktree = state
            if branch == "main" or not in_worktree:
                return str(reasons["checkout"])
        message = _extract_commit_message(tokens, git_cwd)
        if _commit_reads_stdin(sub) and ctx.command:
            carried = _stdin_text_in_command(ctx.command, tokens, git_cwd)
            message = "\n".join(p for p in (message, carried) if p)
        if message:
            hook = _commit_msg_hook(ctx.repo_root)
            if hook is not None and hook.offending_lines(message):
                return str(reasons["attribution"])
    return None


def match_gh_pr_merge_squash(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    for tokens in ctx.subcommands:
        if _contains(tokens, ["gh", "pr", "merge"]) and (
            "--squash" in tokens or "-s" in tokens
        ):
            return str(rule["reason"])
    return None


def _is_gh_pr_merge(tokens: list[str]) -> bool:
    """`gh pr merge`, with gh's own `-R`/`--repo` (and `--repo=`) before `pr` allowed (`gh -R o/r pr merge 1`)."""
    if _contains(tokens, ["gh", "pr", "merge"]):
        return True
    for i, tok in enumerate(tokens):
        if tok != "gh":
            continue
        j = i + 1
        while j < len(tokens) and tokens[j].startswith("-"):
            j += 2 if tokens[j] in ("-R", "--repo") else 1
        if tokens[j : j + 2] == ["pr", "merge"]:
            return True
    return False


_FALSE_FLAG_VALUES = frozenset({"false", "0", "f", "no", "off"})


def _admin_flag_on(raw: str) -> bool:
    """`--admin`, `--admin=<true>`, or an abbreviation of it (`--adm`), a redirect or subshell glued on stripped."""
    tok = re.split(r"[)(;<>|&]", raw, maxsplit=1)[0]
    if tok.startswith("--admin="):
        return tok.split("=", 1)[1].strip("'\"").lower() not in _FALSE_FLAG_VALUES
    return tok == "--admin" or (len(tok) >= 4 and tok.startswith("--ad") and "--admin".startswith(tok))


def match_gh_pr_merge_admin(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """steward Story 155.5 (ruling D20 of 2026-11-29): an admin merge bypasses the checks the ruleset
    docs/governance/rulesets/required-checks.json requires on main, the blocking steps of ruling D1 among them.
    Story 157.4: so does the REST merge, `gh api -X PUT repos/<this repository>/pulls/<n>/merge`, which skips gh's
    wait for green checks as an admin token's merge does."""
    for tokens in _reread(ctx.subcommands):
        if _is_gh_pr_merge(tokens) and any(_admin_flag_on(tok) for tok in tokens):
            return str(rule["reason"])
        _env, body = _strip_env_prefix(tokens)
        body = _past_runners(body)
        parts = _gh_api_write_endpoint(body)
        if (
            len(parts) == 6
            and parts[0] == "repos"
            and parts[3:6:2] == ["pulls", "merge"]
            and _is_this_repository(parts[1], parts[2])
            and "PUT" in _gh_api_methods(body[2:])
        ):
            return str(rule["reason"])
    return None


def match_gh_pr_create_missing_repo(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    for tokens in ctx.subcommands:
        if not _contains(tokens, ["gh", "pr", "create"]):
            continue
        has_repo = False
        for i, tok in enumerate(tokens):
            if tok in ("-R", "--repo") and i + 1 < len(tokens):
                slug = _normalize_repo_slug(tokens[i + 1])
                if slug == _this_forge_slug() or _is_conda_forge_feedstock_slug(slug):
                    has_repo = True
            elif tok.startswith("--repo="):
                slug = _normalize_repo_slug(tok.split("=", 1)[1])
                if slug == _this_forge_slug() or _is_conda_forge_feedstock_slug(slug):
                    has_repo = True
        if not has_repo:
            return str(rule["reason"])
    return None


def match_uv_run_outside_repo_root(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    for written in ctx.subcommands:
        tokens = _command_tokens(written)
        if len(tokens) >= 2 and tokens[0] == "uv" and tokens[1] == "run":
            toplevel = _git(["rev-parse", "--show-toplevel"], ctx.cwd)
            if toplevel is None:
                continue
            # realpath (not abspath): two paths to the same directory reached
            # through different symlinks must compare equal.
            if os.path.realpath(ctx.cwd) != os.path.realpath(toplevel):
                return str(rule["reason"])
    return None


def match_spec_surface_bare_write_baseline(
    ctx: Context, rule: dict[str, Any]
) -> Optional[str]:
    for tokens in ctx.subcommands:
        if not any(
            tok.endswith("spec_surface_check.py")
            or tok in ("spec_surface_check", "scripts.spec_surface_check")
            for tok in tokens
        ):
            continue
        if "--write-baseline" not in tokens:
            continue
        if any(tok == "--spec" or tok.startswith("--spec=") for tok in tokens):
            continue
        return str(rule["reason"])
    return None


def _resolve_against_cwd(cwd: str, path_str: str) -> Path:
    p = Path(path_str)
    return p if p.is_absolute() else Path(cwd) / p


#: Steward Story 165.8: the capability id map the fold writes (steward Story 164.4).
_ID_MAP = "docs/foundry/capability-id-map.yaml"
#: A planning store folder holding the v6 records the conversion and the fold archived byte for byte.
_ARCHIVE_DIR = "archive-v6"
#: A container ticket is `<kind>-<slug>.md` in its own folder `<kind>-<slug>/` (BMAD v7's ticket tree).
_CONTAINER_KINDS = ("program-", "initiative-", "epic-")
#: The sections whose lines `bmad-agent-po`'s SPEC alone derives: Requirements, Capabilities and Invariants, and
#: Constraints, which a tree from before v7.2 keeps where Invariants stand.
_DERIVED_SECTIONS = frozenset({"requirements", "capabilities", "invariants", "constraints"})
#: A memlog entry recording a decision, as `memlog.py append --type decision [--by <who>]` writes it.
_DECISION_ENTRY_RE = re.compile(r"^- \(decision(?: by [^)]*)?\) \S")


def _checkout_rel(ctx: Context) -> Optional[str]:
    """The edited file's path relative to its checkout, both read through realpath, or None outside it."""
    try:
        # realpath raises ValueError on an embedded NUL: an unusable path, judged as one outside the checkout.
        target = os.path.realpath(_resolve_against_cwd(ctx.cwd, ctx.file_path or ""))
        return Path(target).relative_to(os.path.realpath(ctx.repo_root)).as_posix()
    except (OSError, ValueError):
        return None


def _in_planning_store(repo_root: Path, rel: str) -> Optional[str]:
    """``rel`` relative to the planning store `pyforge.core.planning_store.store_root` names, or None outside it."""
    store = Path(_core_module(_PLANNING_STORE_MODULE).store_root(repo_root))
    try:
        store_rel = Path(os.path.realpath(store)).relative_to(os.path.realpath(repo_root)).as_posix()
    except (OSError, ValueError):
        return None
    return rel[len(store_rel) + 1 :] if rel.startswith(store_rel + "/") else None


def _derived_lines(text: str) -> list[str]:
    lines: list[str] = []
    inside = False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line[3:].strip().lower() in _DERIVED_SECTIONS
        elif inside:
            lines.append(line)
    return lines


def _text_after_edit(edit: dict[str, Any], before: str) -> Optional[str]:
    """The file's text after a Claude Code Write, Edit or MultiEdit, or None where the hook cannot tell."""
    content = edit.get("content")
    if isinstance(content, str):
        return content
    steps = edit.get("edits") if isinstance(edit.get("edits"), list) else ([edit] if "old_string" in edit else None)
    if steps is None:
        return None
    text = before
    for step in steps:
        old = step.get("old_string") if isinstance(step, dict) else None
        new = step.get("new_string") if isinstance(step, dict) else None
        if not isinstance(old, str) or not isinstance(new, str) or not old or old not in text:
            return None
        text = text.replace(old, new) if step.get("replace_all") else text.replace(old, new, 1)
    return text


def _decision_appended(repo_root: Path, memlog_rel: str) -> bool:
    """A decision entry appended to the ticket's `.memlog.md` since `HEAD`: recorded first, not yet committed."""
    try:
        now = (repo_root / memlog_rel).read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return False
    before = collections.Counter((_git(["show", f"HEAD:{memlog_rel}"], str(repo_root)) or "").splitlines())
    return any(_DECISION_ENTRY_RE.match(line) for line in collections.Counter(now) - before)


def _container_ticket_hand_edit(ctx: Context, rel: str) -> bool:
    """Operator ruling 2026-12-06 (n): an edit of a committed container ticket that changes a line of a derived
    section, with no decision appended first to the ticket's `.memlog.md`. An edit whose text the hook cannot read
    (another harness's shape, an old text not in the file) is judged as one that changes them. A new ticket is not
    judged: `bmad-agent-po` writes it whole. A Bash write is not matched here, as for every edit_write rule."""
    target = ctx.repo_root / rel
    folder = target.parent.name
    if target.name != f"{folder}.md" or not folder.startswith(_CONTAINER_KINDS):
        return False
    if _git(["cat-file", "-e", f"HEAD:{rel}"], str(ctx.repo_root)) is None:
        return False
    try:
        before = target.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        before = None
    after = None if before is None else _text_after_edit(ctx.edit_input, before)
    if before is not None and after is not None and _derived_lines(before) == _derived_lines(after):
        return False
    return not _decision_appended(ctx.repo_root, (Path(rel).parent / ".memlog.md").as_posix())


def match_direct_write_governed_path(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """Steward Story 165.8: what the BMAD v7 store guards against a hand edit -- the capability id map, the
    archived v6 records, and a container ticket's requirement and invariant lines -- and a tracked Tier-3 path."""
    if ctx.file_path is None:
        return None
    reasons = rule["reason"]
    resolved = _resolve_against_cwd(ctx.cwd, ctx.file_path)
    rel = _checkout_rel(ctx)
    if rel == _ID_MAP:
        return str(reasons["id_map"])
    inner = None if rel is None else _in_planning_store(ctx.repo_root, rel)
    if inner is not None and _ARCHIVE_DIR in inner.split("/"):
        return str(reasons["archive"])
    if inner is not None and rel is not None and _container_ticket_hand_edit(ctx, rel):
        return str(reasons["container_ticket"])
    if "implementation-artifacts" in resolved.parts and is_tracked(ctx.repo_root, str(resolved)):
        return str(reasons["implementation_artifacts"])
    return None


_PROTECTED_BRANCH_FLOOR = frozenset({"refs/heads/main", "refs/heads/loop/"})
_PROTECTED_BRANCH_KINDS = frozenset({"operational-branch", "legacy"})
_ORIGIN_MAIN = "refs/remotes/origin/main"
_PRESERVE_ARCHIVE_TAG_PREFIXES = ("refs/tags/preserve/", "refs/tags/archive/")


def load_protected_branch_prefixes(repo_root: Path) -> set[str]:
    """Branch refname prefixes (Story 85.1); kept for tests and branch-only callers."""
    return {p for p in load_protected_deletion_prefixes(repo_root) if p.startswith("refs/heads/")}


def load_protected_deletion_prefixes(repo_root: Path) -> set[str]:
    """Full refname prefixes with a roster `deletion` rule, unioned with the branch floor."""
    prefixes = set(_PROTECTED_BRANCH_FLOOR)
    roster_path = repo_root / "docs" / "governance" / "guild-roster.json"
    try:
        data = json.loads(roster_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return prefixes
    entries = data.get("protected_refs")
    if not isinstance(entries, list):
        return prefixes
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        refname = entry.get("refname")
        rules = entry.get("rules")
        if not isinstance(refname, str) or not isinstance(rules, list):
            continue
        if "deletion" not in rules:
            continue
        prefixes.add(refname)
    return prefixes


def _branch_refname(branch: str) -> str:
    branch = branch.strip()
    if branch.startswith("refs/heads/"):
        return branch
    return f"refs/heads/{branch}"


def _tag_refname(tag: str) -> str:
    tag = tag.strip()
    if tag.startswith("refs/tags/"):
        return tag
    return f"refs/tags/{tag}"


def _ref_matches_prefix(refname: str, prefixes: set[str]) -> bool:
    for prefix in prefixes:
        if refname == prefix:
            return True
        if prefix.endswith("/") and refname.startswith(prefix):
            return True
        if not prefix.endswith("/") and refname.startswith(prefix + "/"):
            return True
    return False


def _is_protected_branch_ref(refname: str, prefixes: set[str]) -> bool:
    return _ref_matches_prefix(refname, prefixes)


def _is_protected_ref(refname: str, prefixes: set[str]) -> bool:
    return _ref_matches_prefix(refname, prefixes)


def _git_exit_code(args: list[str], cwd: str) -> Optional[int]:
    try:
        out = subprocess.run(
            ["git", *args], cwd=cwd, capture_output=True, text=True, timeout=5
        )
    # ValueError: a NUL in a `git -C` path; it degrades as a missing directory does.
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    return out.returncode


def _is_ancestor(ancestor: str, descendant: str, cwd: str) -> bool:
    code = _git_exit_code(["merge-base", "--is-ancestor", ancestor, descendant], cwd)
    return code == 0


def _tip_covered_by_preserve_or_archive_tag(tip: str, cwd: str) -> bool:
    for prefix in _PRESERVE_ARCHIVE_TAG_PREFIXES:
        listed = _git(["for-each-ref", "--contains", tip, "--format=%(refname)", prefix], cwd)
        if listed:
            return True
    return False


def _resolve_ref_tip(refname: str, cwd: str, *, remote: str = "origin") -> Optional[str]:
    tip = _git(["rev-parse", "--verify", refname], cwd)
    if tip:
        return tip
    if refname.startswith("refs/heads/"):
        short = refname.removeprefix("refs/heads/")
        rtr = f"refs/remotes/{remote}/{short}"
        return _git(["rev-parse", "--verify", rtr], cwd)
    return None


# git's global options that take their value as the next token. `-c <name>=<value>`,
# `--namespace <name>` and `--config-env <name>=<var>` were read as the subcommand
# before Story 134.2, so `git -c k=v push ...` reached no rule. `--attr-source <tree-ish>`
# too: without it `git --attr-source HEAD push ...` read `HEAD` as the subcommand (steward
# Story 157.3's review, M1).
_GIT_VALUE_OPTIONS = ("-C", "-c", "--git-dir", "--work-tree", "--namespace", "--config-env", "--attr-source")


def _git_subcommand_tokens(tokens: list[str]) -> Optional[list[str]]:
    i = 0
    while i < len(tokens):
        if tokens[i] != "git":
            i += 1
            continue
        j = i + 1
        while j < len(tokens):
            if tokens[j] in _GIT_VALUE_OPTIONS and j + 1 < len(tokens):
                j += 2
                continue
            if tokens[j].startswith("-C") and len(tokens[j]) > 2:
                j += 1
                continue
            if tokens[j].startswith("--git-dir=") or tokens[j].startswith("--work-tree="):
                j += 1
                continue
            if tokens[j].startswith("-"):
                j += 1
                continue
            return tokens[j:]
        return None
    return None


def _is_short_cluster_with(tok: str, letters: str) -> bool:
    """A short-option token (`-D`, `-Df`, `-fd`) that carries one of `letters`."""
    return bool(re.fullmatch(r"-[A-Za-z]+", tok)) and any(ch in tok[1:] for ch in letters)


def _git_commit_cwd(tokens: list[str], default_cwd: str) -> str:
    """The directory `git ... commit` runs in: the last `-C <dir>` among git's global
    options, each read against the one before it, as git does."""
    cwd = Path(default_cwd)
    try:
        j = tokens.index("git") + 1
    except ValueError:
        return default_cwd
    while j < len(tokens):
        tok = tokens[j]
        if tok == "-C" and j + 1 < len(tokens):
            cwd = cwd / os.path.expanduser(tokens[j + 1])
            j += 2
        elif tok.startswith("-C") and len(tok) > 2:
            cwd = cwd / os.path.expanduser(tok[2:])
            j += 1
        elif tok in _GIT_VALUE_OPTIONS and j + 1 < len(tokens):
            j += 2
        elif tok.startswith("-"):
            j += 1
        else:
            break
    return str(cwd)


def _push_delete_target_ref(tok: str) -> str:
    if tok.startswith("refs/"):
        return tok
    head = tok.split("/", 1)[0]
    if head in ("preserve", "archive", "rescue"):
        return _tag_refname(tok)
    return _branch_refname(tok)


def _ref_deletions_in_push(args: list[str]) -> list[str]:
    """Return full refnames (refs/heads/… or refs/tags/…) targeted for deletion."""
    refs: list[str] = []
    delete_mode = False
    i = 0
    while i < len(args):
        tok = args[i]
        if tok in ("--delete", "-d") or _is_short_cluster_with(tok, "d"):
            delete_mode = True
            i += 1
            continue
        if tok.startswith("--delete="):
            delete_mode = True
            i += 1
            continue
        if tok.startswith("-") and tok not in ("-d",):
            i += 1
            continue
        if delete_mode and not tok.startswith("-"):
            refs.append(_push_delete_target_ref(tok))
            i += 1
            continue
        if ":" in tok:
            left, right = tok.split(":", 1)
            # `:<ref>` deletes, and so does `+:<ref>` (the `+` only forces it)
            if left.lstrip("+") == "" and right:
                if right.startswith("refs/"):
                    refs.append(right)
                elif right.startswith("refs/heads/"):
                    refs.append(right)
                else:
                    refs.append(_branch_refname(right))
        i += 1
    return refs


def _branch_deletions_in_push(args: list[str]) -> list[str]:
    return [
        r.removeprefix("refs/heads/")
        for r in _ref_deletions_in_push(args)
        if r.startswith("refs/heads/")
    ]


def _loop_home_target(token: str, cwd: str) -> Path:
    """A path word as the session's shell reads it: `$HOME`, `${HOME}` and the hook's other environment variables
    expanded, then `~`, and a relative path joined to the payload's cwd, never the hook process's own (agy runs the
    hook from `.agents/`; the review of steward Stories 158.2 and 158.6, M2 and M3)."""
    return _resolve_against_cwd(cwd, os.path.expanduser(os.path.expandvars(token)))


def _worktree_remove_target(args: list[str], cwd: str) -> Optional[Path]:
    for tok in args:
        if tok.startswith("-"):
            continue
        return _loop_home_target(tok, cwd)
    return None


def _loop_home_roots(cwd: str) -> list[Path]:
    """Both roots `pyforge.core.loop_home` names (steward Story 158.6, CAP-165):
    the one this session's environment names (`BMAD_LOOP_HOME_ROOT` when it is
    set) and the default it names for an empty environment, so an override
    never unguards the default. Read through core's resolver, never named here,
    from the payload's cwd, where core anchors a relative override (review
    158-x, M2); a cwd that does not exist leaves the hook's own."""
    module = _core_module(_LOOP_HOME_MODULE)
    before = os.getcwd()
    try:
        os.chdir(cwd)
    except (OSError, ValueError):  # ValueError: an embedded NUL
        pass
    try:
        roots = (module.loop_home_root(), module.loop_home_root(environ={}))
    finally:
        os.chdir(before)
    return [Path(os.path.realpath(str(root))) for root in roots]


def _unexpanded_loop_home_words(words: list[str]) -> bool:
    """Operands the hook cannot expand (`${HOME:?}`, `$(echo ~)`, a backtick) that name a loop-home root's directory:
    the default's (core's `LOOP_HOME_DIRNAME`), the override's variable (core's `ENV_LOOP_HOME_ROOT`) or, with the
    override set, its basename. The session's shell may expand
    them to a loop home, so they are read as one (the Phase 3b final review, M1). The words are read together, since an
    unquoted `$(echo ~)/...` splits into two."""
    text = os.path.expandvars(" ".join(words))
    if "$" not in text and "`" not in text:
        return False
    module = _core_module(_LOOP_HOME_MODULE)
    # The override's own variable (`${...:?}`, `$(printenv ...)`) names its root too; unset, the shell's `:?` aborts
    # (the re-review of the Phase 3b final review's fix, M1).
    names = {module.LOOP_HOME_DIRNAME, module.ENV_LOOP_HOME_ROOT}
    override = module.loop_home_root_override()
    if override is not None and override.name:
        names.add(override.name)
    return any(name in text for name in names)


def _is_loop_home(path: Path, cwd: str) -> bool:
    try:
        resolved = Path(os.path.realpath(str(path)))
    except (OSError, ValueError):  # ValueError: an embedded NUL; unusable, as a missing path
        return False
    return any(resolved == root or root in resolved.parents for root in _loop_home_roots(cwd))


def _gh_api_delete_ref(tokens: list[str]) -> Optional[str]:
    if not _contains(tokens, ["gh", "api"]):
        return None
    method: Optional[str] = None
    endpoint: Optional[str] = None
    for i, tok in enumerate(tokens):
        if tok in ("-X", "--method") and i + 1 < len(tokens):
            method = tokens[i + 1].upper()
        elif tok.startswith("--method="):
            method = tok.split("=", 1)[1].upper()
        elif tok.startswith("-X") and len(tok) > 2:
            method = tok[2:].lstrip("=").upper()
        if "git/refs/heads/" in tok or "git/refs/tags/" in tok:
            endpoint = tok
    if endpoint is None or (method != "DELETE" and "DELETE" not in _gh_api_methods(tokens)):
        return None
    if "git/refs/heads/" in endpoint:
        branch = endpoint.split("git/refs/heads/", 1)[1].strip("/")
        return _branch_refname(branch) if branch else None
    if "git/refs/tags/" in endpoint:
        tag = endpoint.split("git/refs/tags/", 1)[1].strip("/")
        return _tag_refname(tag) if tag else None
    return None


def _push_mirror_origin(rest: list[str]) -> bool:
    if "--mirror" not in rest:
        return False
    remotes = [t for t in rest if not t.startswith("-") and t not in ("--mirror", "push")]
    return not remotes or "origin" in remotes


def _prune_refspec_covers_protected(refspec: str, prefixes: set[str]) -> bool:
    if ":" not in refspec:
        return False
    left, right = refspec.split(":", 1)
    for side in (left.strip(), right.strip()):
        if side.endswith("/*"):
            base = side[:-2]
        else:
            base = side.rstrip("/")
        for prefix in prefixes:
            if side.endswith("/*") and base in ("refs/tags", "refs/heads"):
                if prefix.startswith(base + "/"):
                    return True
            if _ref_matches_prefix(base + "/probe", {prefix}) or _ref_matches_prefix(
                prefix.rstrip("/") + "/probe", {base}
            ):
                return True
            if base == prefix.rstrip("/") or prefix.startswith(base + "/"):
                return True
    return False


def _git_prune_covers_protected(verb: str, rest: list[str], prefixes: set[str]) -> bool:
    if verb == "push" and "--prune" in rest:
        for tok in rest:
            if ":" in tok and _prune_refspec_covers_protected(tok, prefixes):
                return True
    if verb == "fetch" and ("--prune" in rest or any(_is_short_cluster_with(t, "p") for t in rest)):
        if "--prune-tags" not in rest and not any(_is_short_cluster_with(t, "P") for t in rest):
            return False
        for tok in rest:
            if tok.startswith("refs/") and _prune_refspec_covers_protected(tok, prefixes):
                return True
        return any(p.startswith("refs/tags/") for p in prefixes)
    return False


def _rm_removes_loop_home(tokens: list[str], cwd: str) -> bool:
    low = [Path(t).name.lower() for t in tokens]
    if "rm" not in low:
        return False
    idx = low.index("rm")
    # `--recursive`, or a short-option cluster holding `r` or `R` (`-r`, `-Rf`, `-fR`, `-vr`); `--force` is not one
    # (review 158-x, M3).
    recursive = any(
        t == "--recursive" or (t.startswith("-") and not t.startswith("--") and ("r" in t or "R" in t))
        for t in tokens[idx + 1 :]
    )
    if not recursive:
        return False
    operands = [tok for tok in tokens[idx + 1 :] if not tok.startswith("-")]
    if _unexpanded_loop_home_words(operands):
        return True
    return any(_is_loop_home(_loop_home_target(tok, cwd), cwd) for tok in operands)


def _gh_pr_merge_deletes_loop_head(tokens: list[str]) -> bool:
    if not _contains(tokens, ["gh", "pr", "merge"]):
        return False
    if "--delete-branch" not in tokens:
        return False
    for i, tok in enumerate(tokens):
        if tok in ("--head", "-H") and i + 1 < len(tokens):
            head = tokens[i + 1]
            if head.startswith("loop/") or head.startswith("refs/heads/loop/"):
                return True
    return False


def _branch_or_tag_deletions(verb: str, rest: list[str]) -> list[str]:
    """Full refnames `git branch`/`git tag`/`git update-ref` delete, with the delete flag
    wherever it stands and in a bundle (`-Df`, `-f -D`, `--no-deref -d`; Story 134.2)."""
    refs: list[str] = []
    if verb == "branch" and any(t == "--delete" or _is_short_cluster_with(t, "dD") for t in rest):
        refs.extend(_branch_refname(t) for t in rest if not t.startswith("-"))
    elif verb == "tag" and any(t == "--delete" or _is_short_cluster_with(t, "d") for t in rest):
        refs.extend(_tag_refname(t) for t in rest if not t.startswith("-"))
    elif verb == "update-ref" and "-d" in rest:
        skip = False
        for tok in rest:
            if skip:
                skip = False
            elif tok == "-m":
                skip = True
            elif not tok.startswith("-"):
                refs.append(tok)
                break
    return refs


def _collect_ref_deletions_from_tokens(tokens: list[str]) -> list[str]:
    refs: list[str] = []
    git_rest = _git_subcommand_tokens(tokens)
    if git_rest:
        verb = git_rest[0]
        rest = git_rest[1:]
        if verb == "push":
            refs.extend(_ref_deletions_in_push(rest))
        else:
            refs.extend(_branch_or_tag_deletions(verb, rest))
    deleted = _gh_api_delete_ref(tokens)
    if deleted:
        refs.append(deleted)
    return refs


def match_protected_ref_deletion(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    reason = str(rule["reason"])
    prefixes = load_protected_deletion_prefixes(_hook_install_repo_root())
    for tokens in ctx.subcommands:
        git_rest = _git_subcommand_tokens(tokens)
        if git_rest:
            verb = git_rest[0]
            rest = git_rest[1:]
            if verb == "push":
                if _push_mirror_origin(rest):
                    return reason
                if _git_prune_covers_protected("push", rest, prefixes):
                    return reason
                for ref in _ref_deletions_in_push(rest):
                    if _is_protected_ref(ref, prefixes):
                        return reason
            elif verb == "fetch" and _git_prune_covers_protected("fetch", rest, prefixes):
                return reason
            elif verb in ("branch", "tag", "update-ref"):
                for ref in _branch_or_tag_deletions(verb, rest):
                    if _is_protected_ref(ref, prefixes):
                        return reason
            elif verb == "worktree" and len(rest) >= 2 and rest[0] == "remove":
                if _unexpanded_loop_home_words([tok for tok in rest[1:] if not tok.startswith("-")]):
                    return reason
                target = _worktree_remove_target(rest[1:], ctx.cwd)
                if target is not None and _is_loop_home(target, ctx.cwd):
                    return reason
        deleted = _gh_api_delete_ref(tokens)
        if deleted and _is_protected_ref(deleted, prefixes):
            return reason
        if _rm_removes_loop_home(tokens, ctx.cwd):
            return reason
        if _gh_pr_merge_deletes_loop_head(tokens):
            return reason
    return None


def match_unreachable_ref_deletion(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    reasons = rule["reason"]
    unreachable = str(reasons["unreachable"])
    fetch_remedy = str(reasons["fetch_remedy"])
    protected = load_protected_deletion_prefixes(_hook_install_repo_root())
    origin_main = _git(["rev-parse", "--verify", _ORIGIN_MAIN], ctx.cwd)
    for tokens in ctx.subcommands:
        for ref in _collect_ref_deletions_from_tokens(tokens):
            if _is_protected_ref(ref, protected):
                continue
            tip = _resolve_ref_tip(ref, ctx.cwd)
            if tip is None and ref.startswith("refs/heads/"):
                return fetch_remedy
            if tip is None:
                continue
            if origin_main and _is_ancestor(tip, origin_main, ctx.cwd):
                continue
            if _tip_covered_by_preserve_or_archive_tag(tip, ctx.cwd):
                continue
            return unreachable
    return None


_MAIN_REF = "refs/heads/main"
_GH_API_FIELD_OPTIONS = ("-f", "-F", "--field", "--raw-field")
#: `git push`'s long options, so a unique prefix of one, or of its `--no-` form, reads as git's parse-options reads it
#: (`--al` is `--all`, `--no-dry` is `--no-dry-run`; Story 157.4's review, M2). `--help` is git's own, read whole.
_PUSH_LONG_OPTIONS = (
    "--all", "--branches", "--mirror", "--delete", "--tags", "--follow-tags", "--dry-run", "--porcelain", "--prune",
    "--force", "--force-with-lease", "--force-if-includes", "--repo", "--set-upstream", "--thin", "--quiet",
    "--verbose", "--progress", "--recurse-submodules", "--verify", "--atomic", "--push-option", "--signed",
    "--ipv4", "--ipv6", "--receive-pack", "--exec",
)  # fmt: skip
#: The long options that take the next word as their value when no `=` carries it (`-o` is read in the cluster).
_PUSH_VALUE_OPTIONS = ("--repo", "--push-option", "--receive-pack", "--exec")


def _push_long_option(word: str) -> str:
    """`word` (no `=value`) as the long option git reads: itself when whole, else the one option, or `--no-` form, it
    is a unique prefix of; unchanged when it is a prefix of none or of several."""
    names = [*_PUSH_LONG_OPTIONS, *("--no-" + name[2:] for name in _PUSH_LONG_OPTIONS)]
    if word in names:
        return word
    found = [name for name in names if name.startswith(word)]
    return found[0] if len(found) == 1 else word


def _push_words(args: list[str], literal: frozenset[str]) -> tuple[list[str], list[str], Optional[str]]:
    """`git push`'s options in order, each by its full name (a short one as `-<letter>`), its positionals and its
    `--repo` value, read as git reads them (Story 157.4's review, M1): a redirection is taken off and a word is read up
    to a redirect or `&` glued to it; an option that takes a value consumes it (under `--receive-pack -h` git runs
    `-h`, it prints no help), `-o` in a short cluster takes the rest of it or the next word, and `--` ends the
    options."""
    options: list[str] = []
    positionals: list[str] = []
    repo: Optional[str] = None
    ended = False
    k = 0
    while k < len(args):
        span = _redirection_span(args, k, literal)
        if span:
            k += span
            continue
        word = args[k] if args[k] in literal else _bare(args[k])
        k += 1
        if not word:
            continue
        if ended or not word.startswith("-") or word == "-":
            positionals.append(word)
        elif word == "--":
            ended = True
        elif word.startswith("--"):
            name, eq, value = word.partition("=")
            name = name if name == "--help" else _push_long_option(name)
            options.append(name)
            if name in _PUSH_VALUE_OPTIONS and not eq and k < len(args):
                value, k = args[k], k + 1
            if name == "--repo":
                repo = value
        else:
            for i, letter in enumerate(word[1:], start=1):
                options.append("-" + letter)
                if letter == "o":
                    k += 1 if i == len(word) - 1 and k < len(args) else 0
                    break
    return options, positionals, repo


def _push_flag(options: list[str], name: str, *short: str) -> bool:
    """Whether `name` (or one of its `short` forms) stands on, its `--no-` form read after it turning it off."""
    on = False
    for option in options:
        if option == name or option in short:
            on = True
        elif option == "--no-" + name[2:]:
            on = False
    return on


def _function_body(tokens: list[str]) -> list[str]:
    """The words of a function a line defines (`f() { ...`, `function f { ...`), whose calls run them; `[]` else."""
    words = list(tokens)
    if words[:1] == ["function"] and len(words) > 2:
        words = words[2:]
    elif words and words[0].endswith("()") and len(words[0]) > 2:
        words = words[1:]
    elif len(words) > 2 and words[1] == "()":
        words = words[2:]
    else:
        return []
    while words and words[0] in ("()", "{", "("):
        words = words[1:]
    return words


def _reread(subcommands: list[list[str]]) -> list[list[str]]:
    """`subcommands`, each followed by the commands the shell runs from its words again (Story 157.4's review, M3): an
    `eval`'s words, joined and read as a line, as a `bash -c` payload is, and the body of a function the line defines.
    Read by the receipt's, the merge's and main's denials."""
    result: list[list[str]] = []
    for tokens in subcommands:
        result.append(tokens)
        words = _command_tokens(_normal_form(tokens) or tokens)
        body = words[1:] if words[:1] == ["eval"] else _function_body(tokens)
        if body:
            result.extend(normalised_subcommands(" ".join(body)))
    return result


def _ref_writes_main(dst: str) -> bool:
    """A refspec's side names refs/heads/main: `main`, `heads/main` (git's `refs/%s` rule; the review's M2),
    `refs/heads/main`, or a glob that matches it."""
    full = dst if dst.startswith("refs/") else f"refs/{dst}" if dst.startswith("heads/") else f"refs/heads/{dst}"
    if "*" in full:
        prefix, _, suffix = full.partition("*")
        fits = len(_MAIN_REF) >= len(prefix) + len(suffix)
        return fits and _MAIN_REF.startswith(prefix) and _MAIN_REF.endswith(suffix)
    return full == _MAIN_REF


def _refspec_writes_main(spec: str, branch: Optional[str]) -> bool:
    """One refspec writes main: its destination does (`HEAD:main`, `+<sha>:refs/heads/main`), or, with no colon, its
    source does (`main`, or `HEAD`/`@` while main is checked out); `:` and `+:` push every matching branch. A
    deletion (`:main`) never matches: it is protected-ref-deletion's."""
    spec = spec.lstrip("+")
    if spec == ":":
        return True
    src, colon, dst = spec.partition(":")
    if colon and not src:
        return False
    target = dst or src
    if target in ("HEAD", "@"):
        target = branch or ""
    return bool(target) and _ref_writes_main(target)


def _line_config_items(
    globals_: list[str], env: dict[str, str], wanted: Callable[[str], bool]
) -> list[tuple[str, str]]:
    """The `(key, value)` pairs this command line sets for the config keys `wanted` accepts (each key read in lower
    case), in the order git applies them: its environment (`GIT_CONFIG_PARAMETERS`, then
    `GIT_CONFIG_KEY_<n>`/`GIT_CONFIG_VALUE_<n>`), then git's own `-c` options, the last one winning."""
    items: list[tuple[str, str]] = []
    for key, value in re.findall(r"'([^']*)'(?:='([^']*)')?", env.get("GIT_CONFIG_PARAMETERS", "")):
        if not value and "=" in key:
            key, _, value = key.partition("=")
        if wanted(key.strip().lower()):
            items.append((key.strip(), value))
    for name, key in sorted(env.items()):
        if re.fullmatch(r"GIT_CONFIG_KEY_[0-9]+", name) and wanted(key.strip().lower()):
            items.append((key.strip(), env.get("GIT_CONFIG_VALUE_" + name.rsplit("_", 1)[1], "")))
    for i, tok in enumerate(globals_):
        if tok == "-c" and i + 1 < len(globals_):
            key, _, value = globals_[i + 1].partition("=")
            if wanted(key.strip().lower()):
                items.append((key.strip(), value))
    return items


def _line_config(globals_: list[str], env: dict[str, str], wanted: Callable[[str], bool]) -> list[str]:
    """The values `_line_config_items` reads, in git's order."""
    return [value for _key, value in _line_config_items(globals_, env, wanted)]


def _push_default(globals_: list[str], env: dict[str, str], cwd: str) -> str:
    """`push.default` as this push reads it: its command line (`_line_config`), then the repository's config;
    `simple`."""
    values = _line_config(globals_, env, lambda key: key == "push.default")
    value = values[-1] if values else (_git(["config", "--get", "push.default"], cwd) or "simple")
    return value.strip().lower()


def _git_invocation(tokens: list[str], exported: dict[str, str]) -> tuple[dict[str, str], list[str], bool]:
    """The environment one subcommand runs with (what the line exported before it, then its own assignments), its
    words from the command on, the assignments, prefix commands (`env`, `nohup`, ...; `_normal_form`) and runners
    (`pixi run`, `setsid`, ...; `_past_runners`) taken off in turn, as Story 157.3's review read the push denials;
    and whether `xargs` was among them, which appends words the line does not show."""
    env = dict(exported)
    rest = tokens
    appends = False
    for _ in range(len(tokens) + 1):
        i = 0
        while i < len(rest) and _ASSIGNMENT_RE.match(rest[i]):
            key, _, value = rest[i].partition("=")
            env[key.rstrip("+")] = value
            i += 1
        command = _past_runners(rest[i:])
        appends = appends or any(os.path.basename(tok) == "xargs" for tok in rest[i : len(rest) - len(command)])
        normal = _normal_form(command)
        if normal == command:
            return env, command, appends
        rest = normal
    return env, rest, appends


def _git_push_moves_main(
    tokens: list[str], cwd: str, literal: frozenset[str], exported: dict[str, str]
) -> bool:
    """A `git push` to this repository that writes main (Story 157.4), read behind a runner or a prefix command and
    with a redirect or `&` glued to a word (`main>log`), as Story 157.3's review found the push denials must; its
    words read as git reads them (`_push_words`), a mirror push and a line's `url.<base>.insteadOf` included (the
    157.4 review's H1, M1, M2 and M4)."""
    env, rest, appends = _git_invocation(tokens, exported)
    if not rest or rest[0] != "git":
        return False
    j = 1
    while j < len(rest) and rest[j].startswith("-"):
        j += 2 if rest[j] in _GIT_VALUE_OPTIONS and j + 1 < len(rest) else 1
    if j >= len(rest) or _bare(rest[j]) != "push":
        return False
    globals_, args = rest[1:j], rest[j + 1 :]
    options, positionals, repo = _push_words(args, literal)
    if "-h" in options or "--help" in options:
        return False
    if _push_flag(options, "--dry-run", "-n") or "-d" in options or "--delete" in options:
        return False  # writes nothing, or a deletion (protected-ref-deletion's)
    # git reads the first positional as the repository and lets it win over `--repo` (the review's M1).
    repository = positionals[0] if positionals else repo
    refspecs = positionals[1:]
    every_branch = any(_push_flag(options, name) for name in ("--all", "--branches", "--mirror"))
    if appends and not refspecs and not every_branch:
        return False  # `xargs` supplies the remote or the refspec from its input: instruction-only, never guessed
    git_cwd = _git_effective_cwd(rest, cwd)
    slug, is_local = _resolve_push_destination(repository, git_cwd)
    if is_local or not _is_local_recipes_slug(slug):
        # A line's `url.<base>.insteadOf` or `pushInsteadOf` can turn a path or another URL into this repository.
        rewrites = _line_config_items(
            globals_, env, lambda key: key.startswith("url.") and key.endswith((".insteadof", ".pushinsteadof"))
        )
        bases = [key[len("url.") : key.rfind(".")] for key, _value in rewrites]
        if not any(_is_local_recipes_slug(_resolve_push_destination(base, git_cwd)[0]) for base in bases):
            return False
    if every_branch:
        return True  # `--mirror` force-writes main and deletes what the clone lacks (the review's H1)
    branch = get_branch(git_cwd)
    if refspecs:
        return any(_refspec_writes_main(spec, branch) for spec in refspecs)
    if _push_flag(options, "--tags"):
        return False  # `--tags` stands for the refspecs: only refs/tags/* is pushed (the review's M6)
    # No refspec: a `remote.<name>.mirror` or `remote.<name>.push` the command line sets is read (a persisted one stays
    # instruction-only), else `push.default` picks the target.
    mirrors = _line_config(globals_, env, lambda key: key.startswith("remote.") and key.endswith(".mirror"))
    if mirrors and mirrors[-1].strip().lower() in ("", "true", "yes", "on", "1"):
        return True
    line_refspecs = _line_config(globals_, env, lambda key: key.startswith("remote.") and key.endswith(".push"))
    if any(_refspec_writes_main(spec, branch) for spec in line_refspecs):
        return True
    mode = _push_default(globals_, env, git_cwd)
    if mode == "matching":
        return True
    if mode == "nothing" or not branch:
        return False
    if mode in ("upstream", "tracking"):
        merges = _line_config(globals_, env, lambda key: key == f"branch.{branch}.merge".lower())
        merge = merges[-1] if merges else _git(["config", "--get", f"branch.{branch}.merge"], git_cwd)
        return merge == _MAIN_REF
    return branch == "main"


def _gh_api_moves_main(body: list[str]) -> bool:
    """A `gh api` write that moves main of this repository (Story 157.4): its ref (any method but DELETE, which is
    protected-ref-deletion's), a merge into a branch (`merges`), or a file's contents with no field naming another
    branch (an `--input` body names none)."""
    parts = _gh_api_write_endpoint(body)
    if len(parts) < 4 or parts[0] != "repos" or not _is_this_repository(parts[1], parts[2]):
        return False
    path = parts[3:]
    if path == ["git", "refs", "heads", "main"]:
        return "DELETE" not in _gh_api_methods(body[2:])
    if path == ["merges"]:
        return True
    if path[:1] != ["contents"]:
        return False
    branches = []
    for i, tok in enumerate(body):
        field = None
        if tok in _GH_API_FIELD_OPTIONS and i + 1 < len(body):
            field = body[i + 1]
        elif tok.startswith(("--field=", "--raw-field=")):
            field = tok.split("=", 1)[1]
        elif tok.startswith(("-f", "-F")) and len(tok) > 2:
            field = tok[2:]
        if field is not None and field.startswith("branch="):
            branches.append(field.split("=", 1)[1])
    return not any(branch not in ("main", _MAIN_REF) for branch in branches)


def match_git_push_to_main(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """`git-push-to-main` (steward Story 157.4, ruling D20): a write that moves main of this repository without a
    pull request -- a `git push` whose refspec, `--all`/`--branches`, or default target writes main, or a `gh api`
    write of its ref, a merge or a file's contents. A push that writes nothing (`--dry-run`, `-h`) and a deletion
    (protected-ref-deletion's) never match. Marshal finalize's promote push runs inside marshal's own process."""
    literal = _quoted_words(ctx.command)
    exported: dict[str, str] = {}
    for tokens in _reread(ctx.subcommands):
        _exported(tokens, exported)
        _env, body = _strip_env_prefix(tokens)
        if _gh_api_moves_main(_past_runners(body)) or _git_push_moves_main(tokens, ctx.cwd, literal, exported):
            return str(rule["reason"])
    return None


_GITHUB_SLUG_RE = re.compile(
    r"^(?:https?://(?:[^/@]+@)?github\.com/|git@github\.com:|ssh://(?:[^/@]+@)?github\.com/)([^/]+)/([^/]+?)(?:\.git)?(?:/.*)?$",
    re.IGNORECASE,
)
_GH_PR_URL_RE = re.compile(
    r"^https?://github\.com/([^/]+)/([^/]+)/pull/\d+",
    re.IGNORECASE,
)
_GH_ISSUE_URL_RE = re.compile(
    r"^https?://github\.com/([^/]+)/([^/]+)/issues/\d+",
    re.IGNORECASE,
)
_CONDA_SMITHY_OUTWARD = frozenset(
    {
        "register-github",
        "register-ci",
        "register-feedstock-token",
        "update-anaconda-token",
        "rotate-anaconda-token",
        "update-binstar-token",
        "rotate-binstar-token",
    }
)


def _normalize_repo_slug(text: str) -> Optional[str]:
    raw = text.strip().strip('"').strip("'")
    if not raw:
        return None
    this_slug = _this_forge_slug()
    if raw.lower() == this_slug.lower():
        return this_slug
    if "/" in raw and "://" not in raw and not raw.startswith("git@"):
        owner, repo = raw.split("/", 1)
        repo = repo.removesuffix(".git")
        if owner and repo:
            return f"{owner.lower()}/{repo.lower()}"
    m = _GITHUB_SLUG_RE.match(raw)
    if m:
        return f"{m.group(1).lower()}/{m.group(2).lower()}"
    return None


def _is_local_recipes_slug(slug: Optional[str]) -> bool:
    """True for this checkout's own forge slug, `FORGE_SLUGS[roots.this]`."""
    return slug is not None and slug.lower() == _this_forge_slug().lower()


_CONDA_FORGE_FEEDSTOCK_RE = re.compile(r"^conda-forge/[a-z0-9][a-z0-9._-]*-feedstock$")


def _is_conda_forge_feedstock_slug(slug: Optional[str]) -> bool:
    """A conda-forge feedstock the operator asked this session to update. Not staged-recipes.

    The hook cannot read the chat, so the operator's explicit ask is a switch set when the session starts:
    ``PYFORGE_ALLOW_FEEDSTOCK_PR=1``. Absent or any other value, a feedstock is foreign like any other repository.
    """
    if os.environ.get("PYFORGE_ALLOW_FEEDSTOCK_PR") != "1":
        return False
    return slug is not None and _CONDA_FORGE_FEEDSTOCK_RE.fullmatch(slug.lower()) is not None


def _is_local_filesystem_destination(dest: str) -> bool:
    d = dest.strip()
    if not d:
        return False
    if d.startswith("file://"):
        return True
    if d.startswith("./") or d.startswith("../"):
        return True
    if d.startswith("/") and "github.com" not in d.lower():
        return True
    if d.startswith("~"):
        return True
    if "://" not in d and "@" not in d and "/" in d and "github.com" not in d.lower():
        return True
    return False


def _git_effective_cwd(tokens: list[str], default_cwd: str) -> str:
    i = 0
    while i < len(tokens):
        if tokens[i] != "git":
            i += 1
            continue
        j = i + 1
        while j < len(tokens):
            if tokens[j] in ("-C", "--git-dir", "--work-tree") and j + 1 < len(tokens):
                if tokens[j] == "-C":
                    return str(Path(default_cwd) / tokens[j + 1])
                j += 2
                continue
            if tokens[j].startswith("-C") and len(tokens[j]) > 2:
                return str(Path(default_cwd) / tokens[j][2:])
            if tokens[j].startswith("--git-dir=") or tokens[j].startswith("--work-tree="):
                j += 1
                continue
            if tokens[j] in ("-c", "--namespace", "--config-env") and j + 1 < len(tokens):
                j += 2
                continue
            break
        break
    return default_cwd


def _shares_git_common_dir(cwd: str, repo_root: Path) -> bool:
    common_cwd = _git(["rev-parse", "--git-common-dir"], cwd)
    common_root = _git(["rev-parse", "--git-common-dir"], str(repo_root))
    if common_cwd is None or common_root is None:
        return False
    abs_cwd = os.path.realpath(os.path.join(cwd, common_cwd))
    abs_root = os.path.realpath(os.path.join(str(repo_root), common_root))
    return abs_cwd == abs_root


def _hook_install_repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _is_local_recipes_checkout(cwd: str) -> bool:
    """True when cwd is the PyForge checkout or one of its worktrees (shared config)."""
    return _shares_git_common_dir(cwd, _hook_install_repo_root())


def _git_remote_url(name: str, cwd: str, *, push: bool = False) -> Optional[str]:
    args = ["remote", "get-url", name]
    if push:
        args.append("--push")
    return _git(args, cwd)


def _resolve_push_destination(repository: Optional[str], cwd: str) -> tuple[Optional[str], bool]:
    """Return (github_slug_or_none, is_local_path). unresolved remote -> (None, False)."""
    if repository is None:
        branch = get_branch(cwd)
        if branch is None:
            return None, False
        for key in (
            f"branch.{branch}.pushRemote",
            "remote.pushDefault",
            f"branch.{branch}.remote",
        ):
            val = _git(["config", "--get", key], cwd)
            if val:
                repository = val
                break
        if repository is None:
            repository = "origin"
    assert repository is not None
    if _is_local_filesystem_destination(repository):
        return None, True
    slug = _normalize_repo_slug(repository)
    if slug:
        return slug, False
    url = _git_remote_url(repository, cwd, push=True) or _git_remote_url(
        repository, cwd, push=False
    )
    if url is None:
        return None, False
    if _is_local_filesystem_destination(url):
        return None, True
    return _normalize_repo_slug(url), False


def _strip_env_prefix(tokens: list[str]) -> tuple[dict[str, str], list[str]]:
    env: dict[str, str] = {}
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if "=" in tok and not tok.startswith("-") and not tok.startswith("git"):
            key, _, val = tok.partition("=")
            if key.isidentifier() or key.replace("_", "").isalnum():
                env[key] = val
                i += 1
                continue
        break
    return env, tokens[i:]


def _gh_repo_from_tokens(tokens: list[str], cwd: str) -> Optional[str]:
    env, body = _strip_env_prefix(tokens)
    if "GH_REPO" in env:
        return _normalize_repo_slug(env["GH_REPO"])
    for i, tok in enumerate(body):
        if tok in ("-R", "--repo") and i + 1 < len(body):
            return _normalize_repo_slug(body[i + 1])
        if tok.startswith("--repo="):
            return _normalize_repo_slug(tok.split("=", 1)[1])
    for tok in body:
        if tok.startswith("http://") or tok.startswith("https://"):
            m = _GH_PR_URL_RE.match(tok) or _GH_ISSUE_URL_RE.match(tok)
            if m:
                return f"{m.group(1).lower()}/{m.group(2).lower()}"
    for remote in ("gh-resolved", "upstream", "github", "origin"):
        url = _git_remote_url(remote, cwd, push=False)
        if url:
            slug = _normalize_repo_slug(url)
            if slug:
                return slug
    return None


def _gh_api_endpoint_slug(tokens: list[str]) -> Optional[str]:
    env, body = _strip_env_prefix(tokens)
    i = 0
    endpoint = ""
    while i < len(body):
        tok = body[i]
        if tok in ("-X", "--method") and i + 1 < len(body):
            i += 2
            continue
        if tok.startswith("--method="):
            i += 1
            continue
        if tok.startswith("-"):
            i += 1
            continue
        endpoint = tok
        break
    endpoint = endpoint.strip("/")
    parts = endpoint.split("/")
    if len(parts) >= 2 and parts[0] == "repos":
        if parts[1] in ("{owner}", "OWNER") or parts[2] in ("{repo}", "REPO"):
            return None
        if len(parts) >= 3:
            return f"{parts[1].lower()}/{parts[2].lower()}"
    return None


def _gh_api_http_method(body: list[str]) -> str:
    method = "GET"
    i = 2
    while i < len(body):
        tok = body[i]
        if tok in ("-X", "--method") and i + 1 < len(body):
            method = body[i + 1].upper()
            i += 2
            continue
        if tok.startswith("--method="):
            method = tok.split("=", 1)[1].upper()
            i += 1
            continue
        if tok.startswith("-"):
            i += 1
            continue
        break
    if method == "GET":
        return "GET"
    return method


def _gh_api_endpoint_parts(body: list[str]) -> list[str]:
    i = 2
    while i < len(body):
        tok = body[i]
        if tok in ("-X", "--method") and i + 1 < len(body):
            i += 2
            continue
        if tok.startswith("--method="):
            i += 1
            continue
        if tok.startswith("-"):
            i += 1
            continue
        return body[i].strip("/").split("/")
    return []


def _gh_api_has_explicit_get(body: list[str]) -> bool:
    i = 2
    while i < len(body):
        tok = body[i]
        if tok in ("-X", "--method") and i + 1 < len(body):
            if body[i + 1].upper() == "GET":
                return True
            i += 2
            continue
        if tok.startswith("--method=") and tok.split("=", 1)[1].upper() == "GET":
            return True
        i += 1
    return False


_GH_API_WRITE_METHODS = ("POST", "PUT", "PATCH", "DELETE")


def _gh_api_methods(tokens: list[str]) -> list[str]:
    """Every HTTP method a `gh api` line names, wherever it stands and however it is
    spelled: `-X V`, `-XV`, `-X=V`, `--method V`, `--method=V` (Story 134.2)."""
    methods: list[str] = []
    for i, tok in enumerate(tokens):
        if tok in ("-X", "--method"):
            if i + 1 < len(tokens):
                methods.append(tokens[i + 1].upper())
        elif tok.startswith("--method="):
            methods.append(tok.split("=", 1)[1].upper())
        elif tok.startswith("-X") and len(tok) > 2:
            methods.append(tok[2:].lstrip("=").upper())
    return methods


def _gh_api_is_write(tokens: list[str]) -> bool:
    _, body = _strip_env_prefix(tokens)
    # A write method anywhere on the line is a write, even beside an explicit GET: gh
    # keeps the last value it is given, and a reader cannot tell which one wins.
    if any(m in _GH_API_WRITE_METHODS for m in _gh_api_methods(body[2:])):
        return True
    if _gh_api_has_explicit_get(body):
        return False
    method = _gh_api_http_method(body)
    if method != "GET":
        return method in _GH_API_WRITE_METHODS
    for tok in body[2:]:
        if tok in ("-f", "-F", "--field", "--raw-field", "--input"):
            return True
        if tok.startswith(("-f", "-F")) and len(tok) > 2:
            return True
        if tok.startswith(("--field=", "--raw-field=", "--input=")):
            return True
    return False


def _parse_git_remote_mutation(args: list[str]) -> Optional[str]:
    if not args or args[0] != "remote":
        return None
    if len(args) < 2:
        return None
    sub = args[1]
    if sub == "add" and len(args) >= 4:
        return args[3]
    if sub == "set-url":
        url_idx = 3
        if len(args) >= 4 and args[2] in ("--push", "--add"):
            url_idx = 4
        if len(args) > url_idx:
            return args[url_idx]
    return None


#: A shell redirection as one token: an optional descriptor or `&`, the operator, then what
#: the token holds after it -- a duplicated descriptor (`2>&1`), a target written against it
#: (`>out.log`), or nothing, when the target is the next token (`> out.log`, `>& out.log`).
#: The operators are tried longest first, so `>&`, `<>`, `<<<` and `<<` are never read as a
#: shorter operator whose target is the rest of the token (steward Story 140.1 review).
_REDIRECTION_RE = re.compile(r"^(?:\d*|&)?(?P<op>>>|>&|>\||>|<<<|<<-|<<|<>|<&|<)(?P<rest>.*)$")
#: The remote a push is judged against when a redirection's target is missing -- the
#: command was split inside it (`git push >| log <url>` splits at the `|`). Nothing
#: resolves it, so the push is denied rather than read as a push to the default remote.
_UNREADABLE_PUSH_TARGET = "<a redirection with no target>"


def _redirection_span(args: list[str], i: int, literal: frozenset[str] = frozenset()) -> int:
    """How many tokens the redirection at `args[i]` takes: 0 when it is not one, 1 when the
    token holds its own target, 2 when the target is the next token (DW-steward-134-2-1).
    A token that stood in quotes in the command (`literal`) is a word, never a redirection:
    a remote may be named `>x`."""
    tok = args[i]
    if tok in literal:
        return 0
    match = _REDIRECTION_RE.match(tok)
    if match is None:
        return 0
    rest = match.group("rest")
    if match.group("op") in (">&", "<&") and re.fullmatch(r"\d+|-", rest):
        return 1  # `2>&1`, `>&-`: a descriptor, no target word
    return 1 if rest else 2


def _quoted_words(command: Optional[str]) -> frozenset[str]:
    """Every word that stands inside single or double quotes in `command` (Story 140.1)."""
    if not command:
        return frozenset()
    found = re.findall(r"'([^']*)'|\"((?:[^\"\\]|\\.)*)\"", command)
    return frozenset(single or double for single, double in found)


def _parse_git_push_repository(args: list[str], literal: frozenset[str] = frozenset()) -> Optional[str]:
    if not args or args[0] != "push":
        return None
    i = 1
    repository: Optional[str] = None
    while i < len(args):
        tok = args[i]
        span = _redirection_span(args, i, literal)
        if span:  # `git push -h 2>&1`: a redirection is never the remote
            if i + span > len(args):
                return _UNREADABLE_PUSH_TARGET
            i += span
            continue
        if tok.startswith("--repo="):
            repository = tok.split("=", 1)[1]
            i += 1
            continue
        if tok in ("--repo",):
            if i + 1 < len(args):
                repository = args[i + 1]
            i += 2
            continue
        if tok in ("-o", "--push-option", "--receive-pack", "--exec"):
            i += 2  # these options take the next word as their value, never the remote (Story 140.1)
            continue
        if tok.startswith("-"):
            i += 1
            continue
        repository = tok
        break
    return repository


def match_outward_git_push(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    reason = str(rule["reason"])
    literal = _quoted_words(ctx.command)
    for tokens in ctx.subcommands:
        git_cwd = _git_effective_cwd(tokens, ctx.cwd)
        sub = _git_subcommand_tokens(tokens)
        if sub is None:
            continue
        remote_url = _parse_git_remote_mutation(sub)
        if remote_url is not None and _is_local_recipes_checkout(git_cwd):
            if _is_local_filesystem_destination(remote_url):
                continue
            slug = _normalize_repo_slug(remote_url)
            if slug and not _is_local_recipes_slug(slug):
                return reason
            if slug is None and not _is_local_filesystem_destination(remote_url):
                return reason
        push_repo = _parse_git_push_repository(sub, literal)
        if push_repo is not None or (sub and sub[0] == "push"):
            slug, is_local = _resolve_push_destination(push_repo, git_cwd)
            if is_local:
                continue
            if slug is None:
                return reason
            if not _is_local_recipes_slug(slug):
                return reason
    return None


#: pre-commit's id of the pre-push preflight hook (`.pre-commit-config.yaml`), as its `SKIP` variable names it.
_PRE_PUSH_HOOK_ID = "pre-push-preflight"
#: Commands that run the rest of their line and that `_normal_form` does not take off, read by the receipt's two
#: denials (steward Story 157.3's review, H1) and by Story 157.4's REST merge and `git-push-to-main`: each with the
#: verbs that must follow it (`pixi run`), the options that take the next word as their value, and the operands that
#: stand before the command it runs (`flock <file>`). `conda`, `mamba` and `micromamba run` joined with Story 157.4's
#: review (M3).
_RUNNERS: dict[str, tuple[tuple[str, ...], tuple[str, ...], int]] = {
    "conda": (("run",), ("-n", "--name", "-p", "--prefix", "--cwd"), 0),
    "mamba": (("run",), ("-n", "--name", "-p", "--prefix", "--cwd"), 0),
    "micromamba": (("run",), ("-n", "--name", "-p", "--prefix", "--cwd"), 0),
    "pixi": (("run", "r", "exec"), ("-e", "--environment", "--manifest-path", "-m", "-w", "--workspace", "-s",
                                    "--spec", "-c", "--channel", "-p", "--platform", "--color", "--config-file",
                                    "--auth-file", "--concurrent-downloads", "--concurrent-solves",
                                    "--pinning-strategy", "--pypi-keyring-provider", "--tls-root-certs"), 0),
    "uv": (("run",), ("--with", "-w", "--with-editable", "--with-requirements", "--python", "-p", "--project",
                      "--directory", "--package", "--env-file", "--extra", "--group", "--index", "--color"), 0),
    "xargs": ((), ("-I", "-L", "-n", "-P", "-s", "-d", "-E", "-a", "--arg-file", "--delimiter", "--max-args",
                   "--max-procs", "--max-lines", "--max-chars", "--eof", "--replace"), 0),
    "setsid": ((), (), 0),
    "stdbuf": ((), ("-i", "-o", "-e", "--input", "--output", "--error"), 0),
    "flock": ((), ("-w", "--timeout", "-E", "--conflict-exit-code"), 1),
    "ionice": ((), ("-c", "--class", "-n", "--classdata"), 0),
    "chrt": ((), ("-T", "--sched-runtime", "-P", "--sched-period", "-D", "--sched-deadline"), 1),
    "taskset": ((), (), 1),
    "doas": ((), ("-u", "-C"), 0),
}  # fmt: skip
#: Variables that point git at a config file the pre-push hook never reads, where `core.hooksPath` can be set.
_GIT_CONFIG_FILE_VARIABLES = ("GIT_CONFIG_GLOBAL", "GIT_CONFIG_SYSTEM", "HOME", "XDG_CONFIG_HOME")


def _past_runners(tokens: list[str]) -> list[str]:
    """`tokens` from the command that the runners in front of it run, each runner and its options taken off in turn
    (`pixi run -e <env>`, `uv run`, `xargs`, `setsid`, `stdbuf -o0`, `flock <file>`, `chrt <priority>`, ...); never
    past any other command, so `echo git push --no-verify` stays an `echo`."""
    rest = tokens
    for _ in range(len(tokens)):
        runner = _RUNNERS.get(os.path.basename(rest[0])) if rest else None
        if runner is None:
            return rest
        verbs, value_options, operands = runner
        i = 1
        if verbs:
            while i < len(rest) and rest[i].startswith("-") and rest[i] != "--":
                i += 2 if rest[i] in value_options else 1  # an option before the verb (`pixi -v run`)
            if i >= len(rest) or rest[i] not in verbs:
                return rest
            i += 1
        while i < len(rest) and rest[i].startswith("-") and rest[i] != "-":
            if rest[i] == "--":
                i += 1
                break
            i += 2 if rest[i] in value_options else 1
        rest = rest[i + operands :]
    return rest


def _bare(token: str) -> str:
    """`token` up to a redirect, `&`, `;`, `|` or parenthesis glued to it (`--no-verify>log`, `--no-verify&`), as
    `_has_long_flag` reads a flag."""
    return re.split(r"[)(;<>|&]", token, maxsplit=1)[0]


def _names_hooks_path(spec: str) -> bool:
    """A `-c` or `--config-env` operand (`<key>[=<value>]`), or a `GIT_CONFIG_KEY_<n>` value, naming core.hooksPath or
    a config file git includes (`include.path`, `includeIf.<condition>.path`), which can set it (the review's M1); the
    key read in any case, as git reads a section and key name."""
    key = spec.split("=", 1)[0].strip().lower()
    return key in ("core.hookspath", "include.path") or (key.startswith("includeif.") and key.endswith(".path"))


def _env_skips_pre_push(env: dict[str, str]) -> bool:
    """Assignments that keep git's pre-push hook from running the preflight: core.hooksPath or an included file
    through git's environment (`GIT_CONFIG_KEY_<n>`, `GIT_CONFIG_PARAMETERS`), a config file the hook cannot read
    (`GIT_CONFIG_GLOBAL`, `GIT_CONFIG_SYSTEM`, or a global one moved with `HOME` or `XDG_CONFIG_HOME`), or
    pre-commit's `SKIP` naming the hook."""
    if any(name in env for name in _GIT_CONFIG_FILE_VARIABLES):
        return True
    if any(re.fullmatch(r"GIT_CONFIG_KEY_[0-9]+", key) and _names_hooks_path(value) for key, value in env.items()):
        return True
    parameters = env.get("GIT_CONFIG_PARAMETERS", "").lower()
    if any(key in parameters for key in ("core.hookspath", "include.path", "includeif.")):
        return True
    return _PRE_PUSH_HOOK_ID in [part.strip() for part in env.get("SKIP", "").split(",")]


def _exported(tokens: list[str], exported: dict[str, str]) -> None:
    """Record the variables one subcommand sets for the commands after it on the line (the review's M1): `export`,
    `declare -x` and `typeset -x` of `NAME=value`, and a subcommand of assignments alone, read as exported, since a
    variable the shell already exports stays exported when it is assigned (failing closed)."""
    if tokens and all(_ASSIGNMENT_RE.match(tok) for tok in tokens):
        assignments = tokens
    elif tokens and (
        tokens[0] == "export"
        or (tokens[0] in ("declare", "typeset") and any(t.startswith("-") and "x" in t[1:] for t in tokens[1:]))
    ):
        assignments = [tok for tok in tokens[1:] if _ASSIGNMENT_RE.match(tok)]
    else:
        return
    for tok in assignments:
        key, _, value = tok.partition("=")
        exported[key.rstrip("+")] = value


def match_git_push_skips_pre_push_hook(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """`git-push-skips-pre-push-hook` (steward Story 157.3): a `git push` that runs without the pre-push preflight
    and leaves no line in .steward/preflight-skips.log -- `--no-verify` or an abbreviation git takes (`--no-veri` and
    longer), a core.hooksPath override or an included config file on git's command line or in its environment, a
    config file the hook cannot read (`GIT_CONFIG_GLOBAL`, `GIT_CONFIG_SYSTEM`, `HOME`, `XDG_CONFIG_HOME`), or
    pre-commit's `SKIP` naming the hook, each set before the command, through `env` or exported earlier on the line;
    behind a runner (`pixi run`, `uv run`, `xargs`, ...) too, and with a redirect or `&` glued to a word (the review's
    H1 and M1). `PYFORGE_PREFLIGHT_SKIP=1`, the journaled opt-out, is not read here. A git alias that runs a push
    stays instruction-only."""
    reason = str(rule["reason"])
    exported: dict[str, str] = {}
    for tokens in _reread(ctx.subcommands):
        _exported(tokens, exported)
        env = dict(exported)
        rest = tokens
        for _ in range(len(tokens) + 1):
            i = 0
            while i < len(rest) and _ASSIGNMENT_RE.match(rest[i]):
                key, _, value = rest[i].partition("=")
                env[key.rstrip("+")] = value
                i += 1
            command = _past_runners(rest[i:])
            normal = _normal_form(command)
            if normal == command:
                rest = command
                break
            rest = normal
        if not rest or os.path.basename(rest[0]) != "git":
            continue
        override = False
        j = 1
        while j < len(rest):
            tok = rest[j]
            if tok in ("-c", "--config-env") and j + 1 < len(rest):
                override = override or _names_hooks_path(rest[j + 1])
                j += 2
                continue
            if tok.startswith("--config-env="):
                override = override or _names_hooks_path(tok.split("=", 1)[1])
                j += 1
                continue
            if tok in _GIT_VALUE_OPTIONS and j + 1 < len(rest):
                j += 2
                continue
            if tok.startswith("-"):
                j += 1
                continue
            break
        if j >= len(rest) or _bare(rest[j]) != "push":
            continue
        args = [_bare(tok) for tok in rest[j + 1 :]]
        if "--" in args:
            args = args[: args.index("--")]
        no_verify = any(len(tok) >= len("--no-veri") and "--no-verify".startswith(tok) for tok in args)
        if override or no_verify or _env_skips_pre_push(env):
            return reason
    return None


_GH_WRITE_PR = frozenset(
    {"create", "comment", "review", "edit", "merge", "close", "reopen", "ready"}
)
_GH_WRITE_ISSUE = frozenset(
    {
        "create",
        "comment",
        "edit",
        "close",
        "reopen",
        "delete",
        "transfer",
        "lock",
        "unlock",
        "pin",
        "unpin",
    }
)
_GH_WRITE_RELEASE = frozenset({"create", "upload", "edit", "delete", "delete-asset"})


def match_outward_github_write(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    reason = str(rule["reason"])
    for tokens in ctx.subcommands:
        env, body = _strip_env_prefix(tokens)
        if not body:
            continue
        if body[0] != "gh":
            continue
        if len(body) >= 2 and body[1] == "repo":
            if len(body) >= 3 and body[2] == "fork":
                arg = next((tok for tok in body[3:] if not tok.startswith("-")), None)
                slug = _normalize_repo_slug(arg) if arg else None
                if _is_conda_forge_feedstock_slug(slug):
                    continue
                return reason
            if len(body) >= 3 and body[2] == "create":
                return reason
        if len(body) >= 2 and body[1] == "gist":
            if len(body) >= 3 and body[2] in ("create", "edit", "delete"):
                return reason
        if len(body) >= 3 and body[1] == "api":
            if body[2] == "graphql":
                continue
            if not _gh_api_is_write(body):
                continue
            parts = _gh_api_endpoint_parts(body)
            if parts[:2] == ["user", "repos"]:
                return reason
            if len(parts) >= 3 and parts[0] == "orgs" and parts[2] == "repos":
                return reason
            if parts[:1] == ["gists"]:
                return reason
            if len(parts) >= 4 and parts[0] == "repos" and parts[3] == "forks":
                return reason
            if len(parts) >= 3 and parts[0] == "repos":
                api_slug = f"{parts[1].lower()}/{parts[2].lower()}"
                if _is_local_recipes_slug(api_slug):
                    continue
            return reason
        if len(body) >= 3 and body[1] in ("pr", "issue", "release"):
            family = body[1]
            verb = body[2]
            write_set = (
                _GH_WRITE_PR
                if family == "pr"
                else _GH_WRITE_ISSUE
                if family == "issue"
                else _GH_WRITE_RELEASE
            )
            if verb not in write_set:
                continue
            slug = _gh_repo_from_tokens(tokens, ctx.cwd)
            if slug is None:
                if _is_local_recipes_checkout(ctx.cwd):
                    return reason
                continue
            if not _is_local_recipes_slug(slug):
                if family == "pr" and _is_conda_forge_feedstock_slug(slug):
                    continue
                return reason
    return None


#: `gh api`'s options that take the next word as their value, so it is never the endpoint.
_GH_API_VALUE_OPTIONS = frozenset(
    {"-X", "--method", "-f", "-F", "--field", "--raw-field", "--input", "-H", "--header", "-q", "--jq", "-t",
     "--template", "--hostname", "-p", "--preview", "--cache"}
)  # fmt: skip


def _gh_api_write_endpoint(body: list[str]) -> list[str]:
    """The endpoint of a `gh api` write (any method or field form `_gh_api_is_write` reads), split on `/`, read past
    the options that take a value and past a full API URL's host; `[]` for a read or no `gh api` at all."""
    if len(body) < 3 or body[0] != "gh" or body[1] != "api" or not _gh_api_is_write(body):
        return []
    parts: list[str] = []
    i = 2
    while i < len(body):
        if body[i] in _GH_API_VALUE_OPTIONS:
            i += 2
        elif body[i].startswith("-"):
            i += 1
        else:
            # GitHub routes a query string or a fragment alike (Story 157.4's review, M5).
            parts = body[i].split("?", 1)[0].split("#", 1)[0].strip("/").split("/")
            break
    if parts and parts[0].endswith(":"):
        parts = parts[3:]  # `https:`, ``, the host, then the path
    return parts


def _is_this_repository(owner: str, repo: str) -> bool:
    """`<owner>/<repo>` of an API path names this checkout's repository: its slug in any case, or gh's
    `{owner}/{repo}` placeholders, which gh fills from this checkout."""
    return f"{owner}/{repo}" == "{owner}/{repo}" or _is_local_recipes_slug(f"{owner}/{repo}")


def match_preflight_receipt_hand_post(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """`preflight-receipt-hand-post` (steward Story 157.3): a commit status written on this repository by hand
    (`repos/<this repository>/statuses/<sha>`), whatever its context, since a body can come from `--input`; the
    receipt is the only status this repository's sessions post, and `pyforge steward preflight receipt post` posts it
    from steward's own process. Read behind a runner too (`pixi run gh api ...`; the 157.3 review's H1)."""
    for tokens in _reread(ctx.subcommands):
        _env, body = _strip_env_prefix(tokens)
        parts = _gh_api_write_endpoint(_past_runners(body))
        if len(parts) >= 4 and parts[0] == "repos" and parts[3] == "statuses" and _is_this_repository(*parts[1:3]):
            return str(rule["reason"])
    return None


def _tokens_have_yes(tokens: list[str]) -> bool:
    return any(t == "--yes" or t == "-y" for t in tokens)


def _is_mason_invocation(tokens: list[str]) -> bool:
    low = [Path(t).name for t in _command_tokens(tokens)]
    if not low:
        return False
    if low[:2] == ["pyforge", "mason"]:
        return True
    if low[0] == "mason":
        return True
    if _PY_INTERPRETER_RE.fullmatch(low[0]) and len(low) >= 3 and low[1] == "-m":
        mod = low[2]
        return mod in ("pyforge.mason", "pyforge.mason.cli")
    return False


def _mason_submit_denied(tokens: list[str]) -> bool:
    if not _is_mason_invocation(tokens):
        return False
    low = [Path(t).name for t in tokens]
    if "recipe" in low:
        idx = low.index("recipe")
        if idx + 1 < len(low) and low[idx + 1] == "submit" and _tokens_have_yes(tokens):
            return True
    if "package" in low:
        idx = low.index("package")
        rest = low[idx + 1 :]
        has_ship = any(
            tok == "ship" or tok == "--ship" or tok.startswith("--ship") for tok in rest
        )
        if has_ship and _tokens_have_yes(tokens):
            return True
    return False


#: The factory's outward submission tasks and the scripts they run.
_SUBMIT_TASKS = frozenset({"submit-pr", "prepare-pr"})
_SUBMIT_SCRIPTS = frozenset({"submit_pr.sh", "submit_pr.py", "prepare_pr.py"})
#: The shell MCP client (`.agents/mcp/mcp_call.py`) calls conda_forge_server from a Bash command, where no MCP call
#: reaches the hook (steward Story 168.1, review H1). A command that runs it is read for the tool it names.
_MCP_CALL_SCRIPT = "mcp_call.py"
_MCP_CALL_TOOL_RE = re.compile(r"[A-Za-z0-9_-]+")
#: An interpreter that runs the script named after its own options.
_SCRIPT_INTERPRETER_RE = re.compile(r"(python3?(\.\d+)?|bash|sh|zsh|dash|ksh)")


def _uncommented(tokens: list[str]) -> list[str]:
    """`tokens` up to a word that opens a shell comment: `# --dry-run` after a command is not an argument."""
    for i, token in enumerate(tokens):
        if token.startswith("#"):
            return tokens[:i]
    return tokens


def _script_run(program: list[str]) -> Optional[str]:
    """The file a command executes: the executable itself, or the script an interpreter runs (`python <script>`,
    `bash <script>`); `None` for `python -c` / `-m` and for any other command, which only reads its operands."""
    if not program:
        return None
    if not _SCRIPT_INTERPRETER_RE.fullmatch(Path(program[0]).name):
        return program[0]
    for word in program[1:]:
        if word in ("-c", "-m"):
            return None
        if not word.startswith("-"):
            return word
    return None


def _mcp_call_denied(program: list[str], script: str) -> bool:
    """A run of the shell MCP client that submits: its tool operand names `submit_pr` or `prepare_submission_branch`
    without a JSON-true `dry_run` in the arguments operand, or `migrate_to_v1` at all, read as the MCP rule reads them
    (`outward-mcp-submission`). An operand the hook cannot read (a variable or a substitution, malformed JSON) is
    denied: it cannot be shown to be a dry run or a read-only tool."""
    operands = program[program.index(script) + 1 :]
    if not operands or operands[0].startswith("-"):
        return False
    if not _MCP_CALL_TOOL_RE.fullmatch(operands[0]):
        return True
    tool = operands[0].lower().replace("-", "_")
    if tool not in _MCP_SUBMISSION_SHORT:
        return False
    if tool == "migrate_to_v1":
        return True
    try:
        arguments = json.loads(operands[1]) if len(operands) > 1 else {}
    except ValueError:
        return True
    return not (isinstance(arguments, dict) and arguments.get("dry_run") is True)


def _cfe_submit_denied(tokens: list[str]) -> bool:
    """An outward CFE submission: the `submit-pr` / `prepare-pr` task, or its script, without `--dry-run`, or the shell
    MCP client running a submission tool (`_mcp_call_denied`).

    Keyed on the task name and never on the environment's name (steward Story 159.1,
    spec-pyforge-steward CAP-188): the factory's tasks move from `local-recipes` to `cfe`, and the
    denial holds in whichever environment runs them, the default one included. The command is read past
    its runners (`pixi run|r` with any option, `uv run`, ...) and without a commented-out tail; a script
    counts only where it is executed, so `cat`, `grep` or `ruff check` of it never does (the review of
    steward Epic 159).
    """
    words = _uncommented(_command_tokens(_normal_form(tokens)))
    dry_run = "--dry-run" in words
    program = _past_runners(words)
    if program and program[0] in _SUBMIT_TASKS:
        return not dry_run
    script = _script_run(program)
    name = Path(script).name if script else ""
    if script and name == _MCP_CALL_SCRIPT:
        return _mcp_call_denied(program, script)
    if name == "submit_pr.sh":
        return True
    return name in _SUBMIT_SCRIPTS and not dry_run


def match_outward_package_submission(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    reason = str(rule["reason"])
    for tokens in ctx.subcommands:
        low = [Path(t).name.lower() for t in _command_tokens(tokens)]
        if low and low[0] == "feedrattler":
            if len(low) >= 2 and low[1] in ("--help", "--version", "-h"):
                if len(low) == len(tokens):
                    continue
            else:
                return reason
        if low and low[0] == "conda-smithy" and len(low) >= 2:
            if low[1] in _CONDA_SMITHY_OUTWARD:
                return reason
        if _mason_submit_denied(tokens):
            return reason
        if _cfe_submit_denied(tokens):
            return reason
    return None


def match_outward_mcp_submission(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    reason = str(rule["reason"])
    name = ctx.mcp_tool_name
    if name is None:
        return None
    if name == "migrate_to_v1":
        return reason
    dry = ctx.mcp_tool_input.get("dry_run")
    if dry is True:
        return None
    return reason


# --------------------------------------------------------------------------
# This checkout's root and the root of record -- the writer lock (steward
# Story 121.4, fnd:CAP-8, fnd:AD-24).
# --------------------------------------------------------------------------

_CUTOVER_ROOT_MODULE = "pyforge.core.cutover_root"
_LOOP_HOME_MODULE = "pyforge.core.loop_home"
_PLANNING_STORE_MODULE = "pyforge.core.planning_store"
_CORE_SOURCE = Path("src") / "shared" / "packages" / "pyforge-core" / "src"
_ROOTS_CACHE: dict[str, Any] = {}


def _core_module(name: str) -> Any:
    """A stdlib-only `pyforge.core` module, reused here and never copied.

    The installed module when this interpreter carries pyforge-core; otherwise
    this hook's own tree's core source, put on `sys.path` for the one import
    (the `_commit_msg_hook` precedent: reuse by path). The module is
    stdlib-only, so the bare `python3` that runs this hook imports it. Neither
    is a RuntimeError -- fail loud (exit 2), never a guessed value.
    """
    cached = _ROOTS_CACHE.get(name)
    if cached is not None:
        return cached
    try:
        module = importlib.import_module(name)
    except ImportError:
        source = _hook_install_repo_root() / _CORE_SOURCE
        if not (source / Path(*name.split("."))).with_suffix(".py").is_file():
            raise RuntimeError(
                f"cannot load {name}: pyforge-core is not installed "
                f"and {source} holds no core source"
            ) from None
        sys.path.insert(0, str(source))
        try:
            module = importlib.import_module(name)
        finally:
            sys.path.remove(str(source))
    _ROOTS_CACHE[name] = module
    return module


def _cutover_root() -> Any:
    """`pyforge.core.cutover_root`: the one home of the root of record and of
    each root's forge slug (`FORGE_SLUGS`; marshal Story 117.2,
    spec-pyforge-core:CAP-13), loaded by `_core_module`."""
    return _core_module(_CUTOVER_ROOT_MODULE)


def _this_root() -> str:
    """`roots.this` from the hook's own tree's roster: the root this checkout
    is, read as data (the name only; its slug is core's `FORGE_SLUGS`)."""
    cached = _ROOTS_CACHE.get("this")
    if cached is not None:
        return str(cached)
    roster_path = _hook_install_repo_root() / "docs" / "governance" / "guild-roster.json"
    data = json.loads(roster_path.read_text(encoding="utf-8"))
    roots = data.get("roots")
    this = roots.get("this") if isinstance(roots, dict) else None
    if not isinstance(this, str) or not this:
        raise RuntimeError(
            f"{roster_path} declares no 'roots.this': the hook cannot tell which root this checkout is"
        )
    _ROOTS_CACHE["this"] = this
    return this


def _this_forge_slug() -> str:
    """This checkout's forge repository slug: `FORGE_SLUGS[roots.this]`."""
    slugs = _cutover_root().FORGE_SLUGS
    this = _this_root()
    if this not in slugs:
        raise RuntimeError(
            f"roots.this {this!r} has no entry in {_CUTOVER_ROOT_MODULE}.FORGE_SLUGS"
        )
    return str(slugs[this])


def _chain_glob_to_re(pattern: str) -> re.Pattern[str]:
    """One `paths` glob read the way doctor's writer-lock source reads it
    (chain.py's `_glob_to_re`, the branch half, spec-pyforge-doctor:CAP-100):
    `**` spans path separators, `*` and `?` do not, anything else is literal."""
    out: list[str] = []
    i = 0
    while i < len(pattern):
        if pattern[i : i + 2] == "**":
            out.append(".*")
            i += 2
        elif pattern[i] == "*":
            out.append("[^/]*")
            i += 1
        elif pattern[i] == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(pattern[i]))
            i += 1
    return re.compile("^" + "".join(out) + "$")


def _chain_path(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """The edited file's path relative to its checkout when one of the
    denial's declared `paths` globs matches it, else None."""
    if ctx.file_path is None:
        return None
    globs = rule.get("paths")
    if not isinstance(globs, list) or not globs or not all(isinstance(g, str) and g for g in globs):
        raise RuntimeError(f"session_denials entry {rule.get('id')!r} declares no 'paths' glob list")
    try:
        # realpath raises ValueError on an embedded NUL: an unusable path, judged as one
        # outside the checkout (as `_is_loop_home` judges it a missing one).
        target = os.path.realpath(_resolve_against_cwd(ctx.cwd, ctx.file_path))
        rel = Path(target).relative_to(os.path.realpath(ctx.repo_root)).as_posix()
    except (OSError, ValueError):
        return None
    return rel if any(_chain_glob_to_re(g).match(rel) for g in globs) else None


def _root_of_record_at(repo_root: Path) -> Any:
    """`root_of_record()` as the checkout the write lands in sees it:
    `PYFORGE_FLAGS_PATH` first, else core's walk up from that checkout -- the
    hook process's own cwd is the harness's, not necessarily the tool call's.
    A tree that raises `CutoverRootError` is not caught: it fails loud (exit 2)."""
    module = _cutover_root()
    before = os.getcwd()
    os.chdir(repo_root)
    try:
        return module.root_of_record()
    finally:
        os.chdir(before)


def match_chain_write_off_the_writer(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """Steward Story 121.4: the session half of the writer lock. An Edit or
    Write to a chain path is allowed only on the writer -- `root_of_record()`
    read from a flag tree (`source == 'flag-tree'`) names this checkout's
    `roots.this`. A `default` answer proves no writer and denies with its own
    reason. A Bash write is not matched here: doctor's writer-lock source
    (Story 56.5) judges the branch for every harness."""
    if _chain_path(ctx, rule) is None:
        return None
    this = _this_root()
    record = _root_of_record_at(ctx.repo_root)
    reasons = rule["reason"]
    if record.source != "flag-tree":
        return str(reasons["default"]).format(root=record.root, slug=record.forge_slug)
    if record.root == this:
        return None
    return str(reasons["off_writer"]).format(root=record.root, slug=record.forge_slug)


# --------------------------------------------------------------------------
# Steward Story 168.4 (STEWRD-CAP-205; operator rulings 2026-12-19 (ek), principles P2 and P5, (er), and (ev) to
# (ey)): what binds at the moment of the call -- an outside model's tool or another harness's agent, a write to the
# guard itself, a landing finalize not chained to its merge by `&&`, and a session start from a child session. Each
# rule reads a shell command with its here-document bodies cut out: a body is text, not a command line.
# --------------------------------------------------------------------------

#: `headroom wrap <harness> ...`, the wrapper marshal's harness profiles run a harness behind.
_HARNESS_WRAPPER = ["headroom", "wrap"]
#: The roster file: only its `session_denials` rows are the guard's; an edit of another key is not judged here.
_ROSTER = "docs/governance/guild-roster.json"
#: Shell commands that write every file operand, that write their last operand (and, for a folder, each source's
#: entry in it), and that write every operand with `-i` (steward Story 168.4).
_SHELL_WRITES_EVERY_OPERAND = frozenset({"rm", "unlink", "truncate", "shred", "tee", "mv"})
_SHELL_WRITES_THE_DESTINATION = frozenset({"cp", "install", "ln", "rsync"})
_SHELL_WRITES_IN_PLACE = frozenset({"sed", "perl"})
#: Of those, the commands that remove or move a whole folder, which then holds a guarded file.
_SHELL_REMOVES_A_TREE = frozenset({"rm", "shred", "mv"})
_GIT_PATH_WRITES = frozenset({"rm", "mv", "checkout", "restore"})
#: The shell builtins that move the working directory for the commands after them on the line (review M1).
_DIRECTORY_MOVERS = frozenset({"cd", "pushd", "popd"})
#: Marshal's landing finalize, as a module and as its package's script.
_FINALIZE_MODULE = "pyforge.marshal.dispatch_land_finalize"
_FINALIZE_SCRIPT = "dispatch_land_finalize/__main__.py"
#: How much of a transcript's head the lineage reader reads: its first lines, before the conversation's first turn.
_LINEAGE_HEAD_BYTES = 1 << 18
_LINEAGE_HEAD_LINES = 8
_CONVERSATION_RECORDS = frozenset({"user", "assistant"})


def _rule_names(rule: dict[str, Any], key: str) -> frozenset[str]:
    """A session_denials entry's declared name list ``key``; an entry without one fails loud."""
    names = rule.get(key)
    if not isinstance(names, list) or not names or not all(isinstance(n, str) and n for n in names):
        raise RuntimeError(f"session_denials entry {rule.get('id')!r} declares no {key!r} list")
    return frozenset(names)


def _read_only_forms(rule: dict[str, Any]) -> dict[str, frozenset[tuple[str, ...]]]:
    """The entry's `read_only` object: for `*` (every command) and for each command, the argument lists with which it
    starts no session, each read as words; an entry without one fails loud."""
    table = rule.get("read_only")
    if not isinstance(table, dict) or "*" not in table:
        raise RuntimeError(f"session_denials entry {rule.get('id')!r} declares no 'read_only' object with a '*' list")
    forms: dict[str, frozenset[tuple[str, ...]]] = {}
    for command, entries in table.items():
        if not isinstance(entries, list) or not all(isinstance(e, str) and e.strip() for e in entries):
            raise RuntimeError(f"session_denials entry {rule.get('id')!r}: read_only {command!r} is not a list of forms")
        forms[command] = frozenset(tuple(e.split()) for e in entries)
    return forms


def _shell_subcommands(ctx: Context) -> list[list[str]]:
    """`ctx.subcommands` read again with every here-document body cut out."""
    if not ctx.command:
        return []
    return normalised_subcommands(_without_heredoc_bodies(ctx.command)[0])


def _server_listed(server: str, servers: frozenset[str]) -> bool:
    """``server`` names one of ``servers`` as a whole word of it, read in lower case with `-`, `.` and `:` as `_`:
    `gemini`, a prefixed `plugin_x_gemini` or `plugin:x:gemini`, `gemini-cli`, `gemini_server` and `google-gemini-mcp`
    alike, never `geminix`."""
    name = re.sub(r"[-.:]", "_", server.lower())
    for listed in (re.sub(r"[-.:]", "_", s.lower()) for s in servers):
        if name == listed or name.startswith(listed + "_") or name.endswith("_" + listed) or f"_{listed}_" in name:
            return True
    return False


def _outside_model_mcp(name: Optional[str], server: Optional[str], servers: frozenset[str], tools: frozenset[str]) -> bool:
    """Whether an MCP call names a tool of a listed server, in any harness's spelling: the server the payload names
    apart (Claude Code's `mcp_server.name`, Cursor's `mcp_server_name`, Antigravity's `ServerName`), or the server in
    `mcp__<server>__<tool>`, `mcp_<server>_<tool>`, `<server>-<tool>`, `<server>/<tool>` or `<server>.<tool>`.
    Cursor's `MCP:<tool>` names no server, so its tool is read against the listed tools."""
    if server is not None and _server_listed(server, servers):
        return True
    if name is None:
        return False
    lowered = name.lower()
    if lowered.startswith("mcp:"):
        return lowered[len("mcp:") :] in {t.lower() for t in tools}
    if lowered.startswith("mcp__"):
        named, sep, _tool = lowered[len("mcp__") :].partition("__")
        return bool(sep) and _server_listed(named, servers)
    for listed in (s.lower() for s in servers):
        if lowered.startswith(f"mcp_{listed}_") or any(lowered.startswith(listed + sep) for sep in "-/."):
            return True
    return False


def _without_redirections(args: list[str]) -> list[str]:
    """``args`` with each redirection (`2>&1`, `>file`, `&>/dev/null`, `> file`) and a lone `&` taken off."""
    kept: list[str] = []
    i = 0
    while i < len(args):
        span = _redirection_span(args, i)
        if span:
            i += span
        elif args[i] == "&":
            i += 1
        else:
            kept.append(args[i])
            i += 1
    return kept


def _harness_launch(tokens: list[str], commands: frozenset[str], read_only: dict[str, frozenset[tuple[str, ...]]]) -> bool:
    """A command that starts one of ``commands`` (a harness's command-line agent), behind the runners
    `_past_runners` takes off and `headroom wrap`, other than in a read-only form (ruling (ex)): only flags of the
    `*` list, a form listed for that command, or subcommand words ending in `--help` or `-h`, redirections aside."""
    program = _past_runners(_command_tokens(tokens))
    if program[:2] == _HARNESS_WRAPPER:
        program = program[2:]
    if not program:
        return False
    name = os.path.basename(_bare(program[0]))
    if name not in commands:
        return False
    args = _without_redirections(program[1:])
    flags = {form[0] for form in read_only["*"] if len(form) == 1}
    if args and all(arg in flags for arg in args):
        return False
    if tuple(args) in read_only.get(name, frozenset()):
        return False
    if args and args[-1] in ("--help", "-h") and not any(arg.startswith("-") for arg in args[:-1]):
        return False
    return True


def match_outside_model_session(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """Rulings (er) and (ex): an MCP tool of a server that sends a prompt to another vendor's model, and a shell
    launch of a harness's command-line agent, are the operator's to run; its read-only forms stay allowed."""
    reason = str(rule["reason"])
    if ctx.kind == "mcp":
        servers, tools = _rule_names(rule, "mcp_servers"), _rule_names(rule, "mcp_tools")
        return reason if _outside_model_mcp(ctx.mcp_name, ctx.mcp_server, servers, tools) else None
    commands, read_only = _rule_names(rule, "commands"), _read_only_forms(rule)
    return reason if any(_harness_launch(t, commands, read_only) for t in _shell_subcommands(ctx)) else None


_VARIABLE_RE = re.compile(r"\$(?:\{([A-Za-z_][A-Za-z0-9_]*)\}|([A-Za-z_][A-Za-z0-9_]*))")


def _expand_known(word: str, env: dict[str, str]) -> str:
    """``word`` with each `$NAME` and `${NAME}` the line assigned a literal value earlier replaced by that value (re-review
    L-A); any other variable is left as written."""
    return _VARIABLE_RE.sub(lambda m: env.get(m.group(1) or m.group(2) or "", m.group(0)), word)


def _assign_literals(tokens: list[str], env: dict[str, str]) -> None:
    """Record in ``env`` the `NAME=value` words of a part that only assigns (`S=/x`, `export S=/x`): a value that still
    holds a variable or a substitution after ``env`` is applied, and a `NAME+=` append, make NAME unknown."""
    words = tokens[1:] if tokens[:1] == ["export"] else tokens
    if not words or not all(_ASSIGNMENT_RE.match(word) for word in words):
        return
    for word in words:
        name, value = word.split("=", 1)
        value = _expand_known(value, env)
        if name.endswith("+") or any(ch in value for ch in "$`"):
            env.pop(name.rstrip("+"), None)
        else:
            env[name] = value


def _paren_counts(tokens: list[str]) -> tuple[int, int]:
    """The subshell parentheses a part opens before its first word and closes after its last; a substitution's own
    balanced parentheses (`$(pwd)`, `<(cmd)`) in the last word are not a close."""
    if not tokens:
        return 0, 0
    first, last = tokens[0], tokens[-1]
    opens = len(first) - len(first.lstrip("("))
    closes = len(last) - len(last.rstrip(")"))
    if last is not first or not opens:
        closes = max(0, closes - last.count("("))
    return opens, closes


def _moved_directory(tokens: list[str], cwd: str, stack: list[str], env: dict[str, str]) -> Optional[str]:
    """The working directory after a `cd`, `pushd` or `popd` at the head of ``tokens``, or None when the line does
    not say where it goes (`cd -`, a variable the line did not assign, a bare `pushd`) or the folder does not exist
    (re-review L-B: such a `cd` fails and the shell stays where it was): the words after it are then read against
    ``cwd``."""
    head = tokens[0].lstrip("({")
    words = [t for t in tokens[1:] if not (t.startswith("-") and t != "-") and t not in (")", "}")]
    if head == "popd":
        return stack.pop() if stack else None
    target = _expand_known(words[0].rstrip(")}"), env) if words else ("~" if head == "cd" else "")
    if not target or target == "-" or any(ch in target for ch in "$`"):
        return None
    moved = os.path.realpath(_resolve_against_cwd(cwd, os.path.expanduser(target)))
    if not os.path.isdir(moved):
        return None
    if head == "pushd":
        stack.append(cwd)
    return moved


def _parts_with_cwd(command: str, cwd: str) -> list[tuple[list[list[str]], str, dict[str, str]]]:
    """Each part of ``command`` (`_split_with_operators`) as its normalised subcommands, with the working directory
    it runs in and the literal variables assigned before it: a `cd X`, `pushd X` or `popd` part moves the directory
    for the parts after it (review M1), unless it stands inside a subshell's parentheses, whose `cd` ends with them,
    or names a folder that does not exist (re-review L-B). A heuristic, not a shell."""
    parts: list[tuple[list[list[str]], str, dict[str, str]]] = []
    stack: list[str] = []
    env: dict[str, str] = {}
    current = cwd
    depth = 0
    for part, _ops in _split_with_operators(command):
        tokens = _tokenize(part)
        opens, closes = _paren_counts(tokens)
        inside = depth + opens
        depth = max(0, inside - closes)
        if tokens and tokens[0].lstrip("({") in _DIRECTORY_MOVERS:
            if inside == 0:
                moved = _moved_directory(tokens, current, stack, env)
                current = moved if moved is not None else current
            continue
        _assign_literals(tokens, env)
        parts.append((normalised_subcommands(part), current, dict(env)))
    return parts


def _shell_write_words(tokens: list[str], cwd: str) -> list[tuple[str, str, bool]]:
    """`(word, cwd, tree)` for each word a shell command writes as a file: a redirection's target; every operand of
    rm, unlink, truncate, shred, tee and mv, and of sed or perl with -i; the destination of cp, install, ln and rsync
    (`-t` too), with each source's entry in it; dd's `of=`; the paths git rm, mv, checkout and restore name, read
    against `git -C`. ``tree`` marks a word whose whole folder is removed or moved. A heuristic, not a sandbox: a
    script or an interpreter that writes the file is not seen."""
    found: list[tuple[str, str, bool]] = []
    plain: list[str] = []
    i = 0
    while i < len(tokens):
        span = _redirection_span(tokens, i)
        if not span:
            plain.append(tokens[i])
            i += 1
            continue
        match = _REDIRECTION_RE.match(tokens[i])
        assert match is not None
        op = match.group("op")
        target = match.group("rest") if span == 1 else (tokens[i + 1] if i + 1 < len(tokens) else "")
        if op in (">", ">>", ">|", "<>") or (op == ">&" and not re.fullmatch(r"\d+|-", target)):
            found.append((target, cwd, False))
        i += span
    program = _past_runners(_command_tokens(plain))
    if not program:
        return found
    name = os.path.basename(_bare(program[0]))
    args = program[1:]
    operands = [arg for arg in args if not arg.startswith("-")]
    if name in _SHELL_WRITES_EVERY_OPERAND:
        found += [(word, cwd, name in _SHELL_REMOVES_A_TREE) for word in operands]
        if name == "mv" and len(operands) >= 2:
            found += [(os.path.join(operands[-1], os.path.basename(src)), cwd, False) for src in operands[:-1]]
    elif name in _SHELL_WRITES_IN_PLACE:
        if any(arg == "--in-place" or arg.startswith("--in-place=") or (arg[:1] == "-" and arg[1:2] != "-" and "i" in arg[1:]) for arg in args):
            found += [(word, cwd, False) for word in operands]
    elif name in _SHELL_WRITES_THE_DESTINATION:
        folder = next(
            (
                args[k + 1] if arg in ("-t", "--target-directory") else arg.split("=", 1)[1]
                for k, arg in enumerate(args)
                if (arg in ("-t", "--target-directory") and k + 1 < len(args)) or arg.startswith("--target-directory=")
            ),
            None,
        )
        sources = [word for word in operands if word != folder]
        if folder is None and len(sources) >= 2:
            folder, sources = sources[-1], sources[:-1]
            found.append((folder, cwd, False))
        if folder is not None:
            found += [(os.path.join(folder, os.path.basename(src.rstrip("/"))), cwd, False) for src in sources]
    elif name == "dd":
        found += [(arg[len("of=") :], cwd, False) for arg in args if arg.startswith("of=")]
    elif name == "git":
        verb = _git_subcommand_tokens(program)
        if verb and verb[0] in _GIT_PATH_WRITES:
            git_cwd = _git_effective_cwd(program, cwd)
            found += [(word, git_cwd, verb[0] in ("rm", "mv")) for word in verb[1:] if not word.startswith("-")]
    return found


def _guarded_target(ctx: Context, word: str, cwd: str, guarded: frozenset[str], *, tree: bool) -> Optional[str]:
    """The guarded path ``word`` writes, relative to its checkout, when that checkout is the repository this hook is
    installed in or one of its worktrees, wherever the call's cwd is; with ``tree``, also a folder of the checkout
    holding one. A scratch clone of the repository (`git clone`) is another repository, so its files are not guarded,
    whether the call names them from it or from elsewhere: that is where a patch for the operator is made."""
    if not word:
        return None
    try:
        expanded = os.path.expanduser(word)
        if any(ch in expanded for ch in "*?["):
            matches = sorted(glob.glob(str(_resolve_against_cwd(cwd, expanded))))
        else:
            matches = [str(_resolve_against_cwd(cwd, expanded))]
        targets = [Path(os.path.realpath(m)) for m in matches]
    except (OSError, ValueError):
        return None
    for target in targets:
        text = target.as_posix()
        exact = [rel for rel in guarded if text.endswith("/" + rel)]
        held = [rel for rel in guarded if tree and f"/{target.name}/" in f"/{rel}"]
        if not exact and not held:
            continue
        start = target if target.is_dir() else target.parent
        while not start.exists() and start != start.parent:
            start = start.parent
        top = _git(["rev-parse", "--show-toplevel"], str(start))
        if not top:
            continue
        root = Path(os.path.realpath(top))
        try:
            rel_target = target.relative_to(root).as_posix()
        except ValueError:
            continue
        hits = [rel for rel in guarded if rel == rel_target or (tree and rel_target != "." and rel.startswith(rel_target + "/"))]
        if not hits:
            continue
        if _shares_git_common_dir(str(root), _hook_install_repo_root()):
            return sorted(hits)[0]
    return None


def _session_denials_unchanged(before_text: Optional[str], after_text: Optional[str]) -> bool:
    """Whether an edit of the roster leaves its `session_denials` rows as they are; an edit the hook cannot read
    (another harness's shape, an old text not in the file, a file that does not parse) is judged as one that
    changes them."""
    if before_text is None or after_text is None:
        return False
    try:
        before, after = json.loads(before_text), json.loads(after_text)
    except ValueError:
        return False
    return isinstance(before, dict) and isinstance(after, dict) and before.get("session_denials") == after.get("session_denials")


def match_session_guard_write(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """Ruling (ek), principle P5, the 2026-12-16 record and rulings (ew) and (ey): the session guard, the roster's
    `session_denials` rows and the settings and hook files that register the guard change only by a patch the
    operator applies, in every session; the operator edits them by hand."""
    reason = str(rule["reason"])
    guarded = _rule_names(rule, "paths") | {_ROSTER}
    if ctx.kind == "edit_write":
        if ctx.file_path is None:
            return None
        rel = _guarded_target(ctx, ctx.file_path, ctx.cwd, guarded, tree=False)
        if rel is None:
            return None
        if rel == _ROSTER:
            path = Path(os.path.realpath(_resolve_against_cwd(ctx.cwd, ctx.file_path)))
            try:
                before: Optional[str] = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                before = None
            after = None if before is None else _text_after_edit(ctx.edit_input, before)
            if _session_denials_unchanged(before, after):
                return None
        return reason
    if not ctx.command:
        return None
    for subcommands, cwd, env in _parts_with_cwd(_without_heredoc_bodies(ctx.command)[0], ctx.cwd):
        for tokens in subcommands:
            for word, word_cwd, tree in _shell_write_words([_expand_known(token, env) for token in tokens], cwd):
                if _guarded_target(ctx, word, word_cwd, guarded, tree=tree) is not None:
                    return reason
    return None


#: Epic 245: the gate registry, the flag tree and its overlays.
_GATE_REGISTRY = "scripts/gate_flags.toml"
_FLAGS_JSON = "src/platform/config/flags.json"
_FLAG_OVERLAYS = "src/platform/config/flag-overlays.json"


def _read_text(path: Path) -> Optional[str]:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def _protected_gate_keys(registry_text: Optional[str]) -> Optional[frozenset[str]]:
    """Keys of rows with ``protected = true`` in ``scripts/gate_flags.toml``, or None when the registry cannot be read."""
    if registry_text is None:
        return None
    try:
        payload = tomllib.loads(registry_text)
    except tomllib.TOMLDecodeError:
        return None
    rows = payload.get("gate")
    if not isinstance(rows, list):
        return None
    keys: set[str] = set()
    for row in rows:
        if not isinstance(row, dict) or row.get("protected") is not True:
            continue
        key = row.get("key")
        if isinstance(key, str) and key:
            keys.add(key)
    return frozenset(keys)


def _flag_switches(text: Optional[str], keys: frozenset[str]) -> Optional[dict[str, Optional[str]]]:
    """Each protected key's ``defaultVariant`` in flags.json, None when the key is absent; None when the file cannot be read."""
    if text is None:
        return None
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return None
    flags = payload.get("flags") if isinstance(payload, dict) else None
    if not isinstance(flags, dict):
        return None
    switches: dict[str, Optional[str]] = {}
    for key in keys:
        entry = flags.get(key)
        if not isinstance(entry, dict):
            switches[key] = None
            continue
        variant = entry.get("defaultVariant")
        switches[key] = variant if isinstance(variant, str) else None
    return switches


def _overlay_protected(text: Optional[str], keys: frozenset[str]) -> Optional[dict[str, dict[str, Any]]]:
    """Each environment's protected-key overlay values; None when the file cannot be read."""
    if text is None:
        return {"": {}}
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return None
    if not isinstance(payload, dict):
        return None
    found: dict[str, dict[str, Any]] = {}
    for env, named in payload.items():
        if not isinstance(env, str) or not isinstance(named, dict):
            return None
        found[env] = {key: named[key] for key in keys if key in named}
    return found


def _registry_clears_protected(before: Optional[str], after: Optional[str]) -> bool:
    """True when a registry write clears or removes a protected mark, or cannot be read (fail closed)."""
    old, new = _protected_gate_keys(before), _protected_gate_keys(after)
    if old is None or new is None:
        return True
    return not old <= new


def _flags_change_protected(before: Optional[str], after: Optional[str], keys: Optional[frozenset[str]]) -> bool:
    if keys is None:
        return True
    old, new = _flag_switches(before, keys), _flag_switches(after, keys)
    if old is None or new is None:
        return True
    return old != new


def _overlays_change_protected(before: Optional[str], after: Optional[str], keys: Optional[frozenset[str]]) -> bool:
    if keys is None:
        return True
    old, new = _overlay_protected(before, keys), _overlay_protected(after, keys)
    if old is None or new is None:
        return True
    return old != new


def _edit_changes_protected_gate(rel: str, path: Path, checkout: Path, edit: dict[str, Any]) -> bool:
    """Whether this edit of a gate-switch file changes a protected switch or a protected mark."""
    before = _read_text(path)
    after = None if before is None else _text_after_edit(edit, before)
    if rel == _GATE_REGISTRY:
        return _registry_clears_protected(before, after)
    keys = _protected_gate_keys(_read_text(checkout / _GATE_REGISTRY))
    if rel == _FLAGS_JSON:
        return _flags_change_protected(before, after, keys)
    if rel == _FLAG_OVERLAYS:
        return _overlays_change_protected(before, after, keys)
    return True


def match_protected_gate_switch_write(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """Epic 245 / STEWRD-CAP-222 / Dream 2026-12-29 decision 2: only the operator changes a protected gate's switch.
    An edit is judged by comparing the protected keys before and after; a shell write to the flag tree, its overlays
    or the registry is judged as one that changes them (fail closed), the same posture as a shell write to the roster."""
    reason = str(rule["reason"])
    guarded = _rule_names(rule, "paths")
    if ctx.kind == "edit_write":
        if ctx.file_path is None:
            return None
        rel = _guarded_target(ctx, ctx.file_path, ctx.cwd, guarded, tree=False)
        if rel is None:
            return None
        path = Path(os.path.realpath(_resolve_against_cwd(ctx.cwd, ctx.file_path)))
        top = _git(["rev-parse", "--show-toplevel"], str(path.parent if path.parent.exists() else path.parent.parent))
        if not top:
            return reason
        checkout = Path(os.path.realpath(top))
        return reason if _edit_changes_protected_gate(rel, path, checkout, ctx.edit_input) else None
    if not ctx.command:
        return None
    for subcommands, cwd, env in _parts_with_cwd(_without_heredoc_bodies(ctx.command)[0], ctx.cwd):
        for tokens in subcommands:
            for word, word_cwd, tree in _shell_write_words([_expand_known(token, env) for token in tokens], cwd):
                if _guarded_target(ctx, word, word_cwd, guarded, tree=tree) is not None:
                    return reason
    return None


def _finalize_call(text: str) -> bool:
    """A command part that runs marshal's landing finalize (`python -m pyforge.marshal.dispatch_land_finalize`, or the
    package's `__main__.py`), behind any runner."""
    for tokens in normalised_subcommands(text):
        program = _past_runners(_command_tokens(tokens))
        if not program or not _PY_INTERPRETER_RE.fullmatch(os.path.basename(program[0])):
            continue
        if any(word == _FINALIZE_MODULE or word.rstrip("/").endswith(_FINALIZE_SCRIPT) for word in program[1:]):
            return True
    return False


def _merge_call(text: str) -> bool:
    return any(_is_gh_pr_merge(_past_runners(_command_tokens(tokens))) for tokens in normalised_subcommands(text))


def _pieces_with_operators(line: str) -> list[tuple[str, tuple[str, ...]]]:
    """`_split_with_operators(line)`, a part that runs a command in the background (`a & b`) split at its `&`."""
    pieces: list[tuple[str, tuple[str, ...]]] = []
    for part, ops in _split_with_operators(line):
        tokens = _tokenize(part)
        if "&" not in tokens:
            pieces.append((part, ops))
            continue
        segments = _background_segments(tokens)
        if not segments:  # `&` alone: no command
            continue
        pieces += [(shlex.join(segment), ("&",)) for segment in segments[:-1]]
        pieces.append((shlex.join(segments[-1]), ("&", *ops) if tokens[-1] == "&" else ops))
    return pieces


def match_gh_pr_merge_finalize_unchained(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """The landing finalize after `gh pr merge` on one line with an operator other than `&&` between them (`;`, a new
    line, `||`, `|` or `&`), so that it runs after a merge that failed; a `bash -c` payload is read too."""
    reason = str(rule["reason"])
    lines = [_without_heredoc_bodies(ctx.command or "")[0]]
    lines += [inner for tokens in ctx.subcommands if (inner := _shell_c_payload(tokens)) is not None]
    for line in lines:
        merged = chained = False
        for piece, ops in _pieces_with_operators(line):
            if merged and not chained and _finalize_call(piece):
                return reason
            if _merge_call(piece):
                merged = chained = True
            if merged and any(op != "&&" for op in ops):
                chained = False
    return None


def _launched_by_a_session(transcript_path: Optional[str]) -> bool:
    """Whether a lineage record at the transcript's head, the one Claude Code's desktop app writes there, names another
    Claude Code session that launched this one (`derived-from`, `claude_code_session`, `via` launch). The record may
    follow other metadata lines (a `session-owner` record), so the first lines before the conversation's first turn
    are read (review L4). It is not documented and the transcript is written asynchronously, so the reading is
    advisory: a missing, unreadable or other head reads as no launching session."""
    if not transcript_path:
        return False
    try:
        with open(transcript_path, encoding="utf-8", errors="replace") as handle:
            head = handle.read(_LINEAGE_HEAD_BYTES)
    except OSError:
        return False
    lines = head.split("\n")
    if len(head) == _LINEAGE_HEAD_BYTES:
        lines = lines[:-1]  # the last line may be cut short
    for line in lines[:_LINEAGE_HEAD_LINES]:
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if not isinstance(record, dict) or record.get("type") in _CONVERSATION_RECORDS:
            break
        sessions = record.get("sessions") if record.get("type") == "derived-from" else None
        if isinstance(sessions, list) and any(
            isinstance(s, dict) and s.get("type") == "claude_code_session" and s.get("via") == "launch"
            and isinstance(s.get("id"), str) and bool(s.get("id"))
            for s in sessions
        ):
            return True
    return False


def match_child_session_spawn(ctx: Context, rule: dict[str, Any]) -> Optional[str]:
    """Rulings (ek), principle P5, and (ev): a subagent, or a session another session started, starts no session of
    its own; its nested Agent calls stay allowed, since a subagent's subagents report to it. Claude Code's `agent_id`
    marks a call made inside a subagent (documented); the transcript's lineage record marks a session another
    session launched (undocumented, advisory). Cursor and Antigravity send neither, so this rule reads Claude Code's
    payload only."""
    if ctx.harness != "claude" or ctx.mcp_name is None or ctx.mcp_name not in _rule_names(rule, "tools"):
        return None
    reasons = rule["reason"]
    if ctx.agent_id is not None:
        return str(reasons["subagent"])
    if _launched_by_a_session(ctx.transcript_path):
        return str(reasons["launched"])
    return None


MATCHERS: dict[str, Callable[[Context, dict[str, Any]], Optional[str]]] = {
    "adhoc-package-install": match_adhoc_package_install,
    "pixi-add-or-update": match_pixi_add_or_update,
    "steward-estate-transitive": match_steward_estate_transitive,
    "steward-estate-realize-yes": match_steward_estate_realize_yes,
    "steward-deploy-nic-up-yes": match_steward_deploy_nic_up_yes,
    "git-commit-guardrail": match_git_commit_guardrail,
    "gh-pr-merge-squash": match_gh_pr_merge_squash,
    "gh-pr-merge-admin": match_gh_pr_merge_admin,
    "gh-pr-create-missing-repo": match_gh_pr_create_missing_repo,
    "uv-run-outside-repo-root": match_uv_run_outside_repo_root,
    "spec-surface-bare-write-baseline": match_spec_surface_bare_write_baseline,
    "direct-write-governed-path": match_direct_write_governed_path,
    "protected-ref-deletion": match_protected_ref_deletion,
    "unreachable-ref-deletion": match_unreachable_ref_deletion,
    "git-push-to-main": match_git_push_to_main,
    "git-push-skips-pre-push-hook": match_git_push_skips_pre_push_hook,
    "outward-git-push": match_outward_git_push,
    "preflight-receipt-hand-post": match_preflight_receipt_hand_post,
    "outward-github-write": match_outward_github_write,
    "outward-package-submission": match_outward_package_submission,
    "outward-mcp-submission": match_outward_mcp_submission,
    "chain-write-off-the-writer": match_chain_write_off_the_writer,
    "outside-model-session": match_outside_model_session,
    "session-guard-write": match_session_guard_write,
    "protected-gate-switch-write": match_protected_gate_switch_write,
    "gh-pr-merge-finalize-unchained": match_gh_pr_merge_finalize_unchained,
    "child-session-spawn": match_child_session_spawn,
}


def load_denial_rules(repo_root: Path) -> dict[str, dict[str, Any]]:
    """Load and validate `session_denials` -- the ONE declared source.

    Raises if the file is missing/malformed, or if its declared ids and
    `MATCHERS`'s implemented ids are not exactly the same set: a drift here
    means either a rule is declared but silently unenforced, or enforced but
    ungoverned -- both are the "fail loud, never silent skip" case.
    """
    roster_path = repo_root / "docs" / "governance" / "guild-roster.json"
    data = json.loads(roster_path.read_text(encoding="utf-8"))
    rules = data.get("session_denials")
    if not isinstance(rules, list) or not rules:
        raise RuntimeError(
            f"{roster_path} is missing a non-empty 'session_denials' list"
        )
    by_id: dict[str, dict[str, Any]] = {}
    for rule in rules:
        rid = rule.get("id")
        if not rid:
            raise RuntimeError(f"a session_denials entry in {roster_path} has no 'id'")
        by_id[rid] = rule

    declared = set(by_id)
    implemented = set(MATCHERS)
    if declared != implemented:
        missing_impl = sorted(declared - implemented)
        missing_decl = sorted(implemented - declared)
        raise RuntimeError(
            "session_denials in guild-roster.json and pre-shell.py's MATCHERS have "
            f"drifted: declared-but-unimplemented={missing_impl} "
            f"implemented-but-undeclared={missing_decl}"
        )
    return by_id


# --------------------------------------------------------------------------
# Output -- harness-specific decision format.
# --------------------------------------------------------------------------


def emit_deny(harness: str, kind: str, reason: str) -> None:
    if harness == "claude":
        print(
            json.dumps(
                {
                    "hookSpecificOutput": {
                        "hookEventName": "PreToolUse",
                        "permissionDecision": "deny",
                        "permissionDecisionReason": reason,
                    }
                }
            )
        )
        return
    if harness == "cursor":
        # beforeShellExecution, beforeMCPExecution and preToolUse all take `permission: deny` (afterFileEdit never
        # reaches here; see emit_warn).
        print(
            json.dumps(
                {
                    "permission": "deny",
                    "user_message": reason,
                    "agent_message": reason,
                }
            )
        )
        return
    if harness == "antigravity":
        # Story 158.2: agy's PreToolUse decision on stdout, honored with exit 0 (the capture of 2026-12-02).
        print(json.dumps({"decision": "deny", "reason": reason}))
        return
    # Cursor's afterFileEdit has no deny/message-injection output (see module
    # docstring) -- the best available signal is a loud, visible stderr line
    # plus a non-zero exit, which is why emit_deny is not called for this
    # (harness, kind) pair; see emit_warn.


def emit_warn(reason: str) -> None:
    print(f"[pre-shell guardrail] {reason}", file=sys.stderr)


# --------------------------------------------------------------------------
# Entry point.
# --------------------------------------------------------------------------


def _session_denials_skipped() -> bool:
    """True when origin/main (or the PR base) turns session_denials off.

    The hook is stdlib-only, so the consult loads ``pyforge.core.gate_switch``
    through ``_core_module``. A missing or unreadable switch reads on, so the
    denials still run. A skip prints to stderr: hook stdout is the harness
    verdict.
    """
    try:
        gate_switch = _core_module("pyforge.core.gate_switch")
        if gate_switch.read_gate("session_denials"):
            return False
        print("skipped session_denials: switch off", file=sys.stderr)
        return True
    except Exception:
        return False


def main() -> int:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        # Infra-level failure outside this script's control (malformed
        # stdin) -- degrade to allow rather than block every tool call.
        print("[pre-shell guardrail] could not parse hook stdin as JSON", file=sys.stderr)
        return 0

    harness, kind = detect(payload)
    if kind == "gated-unknown" and harness == "antigravity":
        # Story 158.2: a gated Antigravity tool whose args lack the key the hook reads; agy's deny shape, exit 0.
        name = (_antigravity_call(payload) or ("?", {}))[0]
        if name in _ANTIGRAVITY_UNVERIFIED_TOOLS:
            # The review of Story 158.2, M1: a tool no capture has shown, without the key the hook reads.
            key = "CommandLine" if name in _ANTIGRAVITY_UNVERIFIED_SHELL_TOOLS else "Path"
            reason = (
                f".agents/hooks/pre-shell.py has not yet verified Antigravity's {name!r} against a live capture and "
                f"this call carries no `{key}` it reads, so it denies the call (fail closed); use run_command, "
                "write_file or edit_file, or capture the tool's payload (DW-steward-158-2-review-2026-12-02-1)"
            )
        else:
            reason = (
                ".agents/hooks/pre-shell.py cannot read the args of this Antigravity tool call "
                f"(tool {name!r}), a tool a session denial covers, so it denies the call (fail closed); teach "
                "build_context() the args key, with a captured fixture"
            )
        emit_deny(harness, kind, reason)
        return 0
    if kind == "gated-unknown":
        # Story 156.5 (ruling D8): fail closed. Exit 2 blocks in Claude Code and in Cursor alike; the JSON line is
        # Cursor's deny shape, for a harness that reads stdout.
        reason = (
            ".agents/hooks/pre-shell.py does not recognise this hook payload "
            f"(event {payload.get('hook_event_name')!r}, tool {payload.get('tool_name')!r}) on a gated tool, so it "
            "denies the call (fail closed); teach detect() the harness's payload, with a captured fixture"
        )
        print(json.dumps({"permission": "deny", "user_message": reason, "agent_message": reason}))
        print(f"[pre-shell guardrail] {reason}", file=sys.stderr)
        return 2
    if kind not in ("bash", "edit_write", "mcp"):
        return 0

    if _session_denials_skipped():
        return 0

    ctx = build_context(harness, kind, payload)
    rules = load_denial_rules(_hook_install_repo_root())

    for rule_id, matcher in MATCHERS.items():
        rule = rules[rule_id]
        applies_to = rule.get("applies_to")
        # One kind, or a list of kinds for a rule that reads more than one (steward Story 168.4).
        if applies_to != kind and not (isinstance(applies_to, list) and kind in applies_to):
            continue
        reason = matcher(ctx, rule)
        if not reason:
            continue
        if harness == "cursor" and kind == "edit_write" and payload.get("hook_event_name") == "afterFileEdit":
            emit_warn(reason)
            return 1
        emit_deny(harness, kind, reason)
        return 0
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        traceback.print_exc(file=sys.stderr)
        # Claude Code's PreToolUse contract only blocks the tool call on exit
        # code 2 (any other non-zero exit is non-blocking) -- a governance-file
        # integrity failure must fail loud, not proceed as if nothing happened.
        sys.exit(2)
