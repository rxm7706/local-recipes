"""Steward Story 168.1, re-review N3: the shell MCP client refuses the same tools the session hook denies as MCP calls.

``.agents/mcp/mcp_call.py`` keeps its own copy of the outward-submission set (``SUBMISSION_TOOLS``, with the one tool it
never calls, ``NEVER_FROM_HERE``) because the hook sees these tools only as MCP calls and never as a Bash command that runs
the client. A tool added to the hook's ``_MCP_SUBMISSION_SHORT`` and not to the client would stay callable from the shell,
so this module reads both files, as text, and holds the two equal. The hook is read, never imported or changed.
"""

from __future__ import annotations

import ast
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HOOK = REPO / ".agents" / "hooks" / "pre-shell.py"
CLIENT = REPO / ".agents" / "mcp" / "mcp_call.py"
HOOK_SET = "_MCP_SUBMISSION_SHORT"
HOOK_RULE = "match_outward_mcp_submission"
CLIENT_SET = "SUBMISSION_TOOLS"
CLIENT_NEVER = "NEVER_FROM_HERE"


def _assigned(tree: ast.AST, name: str) -> ast.expr | None:
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return node.value
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == name:
            return node.value
    return None


def _strings(value: ast.expr | None) -> frozenset[str] | None:
    """The strings of ``frozenset({...})``, a bare ``frozenset()`` or a set, list or tuple literal; ``None`` otherwise."""
    if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id == "frozenset":
        if not value.args and not value.keywords:
            return frozenset()
        value = value.args[0] if value.args else None
    if not isinstance(value, (ast.Set, ast.List, ast.Tuple)):
        return None
    if not all(isinstance(e, ast.Constant) and isinstance(e.value, str) for e in value.elts):
        return None
    return frozenset(e.value for e in value.elts if isinstance(e, ast.Constant))


def _always_denied(hook: ast.AST) -> frozenset[str]:
    """The tool names the hook's MCP rule compares ``name`` with and answers at once, whatever the arguments."""
    for node in ast.walk(hook):
        if isinstance(node, ast.FunctionDef) and node.name == HOOK_RULE:
            return frozenset(
                comparator.value
                for compare in ast.walk(node)
                if isinstance(compare, ast.Compare) and isinstance(compare.left, ast.Name) and compare.left.id == "name"
                for comparator in compare.comparators
                if isinstance(comparator, ast.Constant) and isinstance(comparator.value, str)
            )
    return frozenset()


def findings(client_source: str, hook_source: str) -> list[str]:
    """What keeps the client's refusal set from being the hook's, one line each."""
    client, hook = ast.parse(client_source), ast.parse(hook_source)
    hook_tools = _strings(_assigned(hook, HOOK_SET))
    client_tools = _strings(_assigned(client, CLIENT_SET))
    client_never = _strings(_assigned(client, CLIENT_NEVER))
    if hook_tools is None:
        return [
            f"the hook no longer holds {HOOK_SET} as a literal set of strings; this test must be taught its new form"
        ]
    if client_tools is None or client_never is None:
        return [f"the client no longer holds {CLIENT_SET} and {CLIENT_NEVER} as literal sets of strings"]
    found = [f"the hook denies {tool} and the client does not refuse it" for tool in sorted(hook_tools - client_tools)]
    found += [f"the client refuses {tool}, which the hook does not deny" for tool in sorted(client_tools - hook_tools)]
    always = _always_denied(hook)
    found += [
        f"the hook denies {tool} whatever its arguments and the client does not"
        for tool in sorted(always - client_never)
    ]
    found += [
        f"the client never calls {tool}, which the hook allows with a dry run" for tool in sorted(client_never - always)
    ]
    return found


def test_the_client_refuses_exactly_the_tools_the_hook_denies() -> None:
    assert findings(CLIENT.read_text(encoding="utf-8"), HOOK.read_text(encoding="utf-8")) == []


def test_the_hook_still_denies_migrate_to_v1_whatever_its_arguments() -> None:
    """The live hook is read for the always-denied name, so the test cannot pass on two empty sets."""
    assert _always_denied(ast.parse(HOOK.read_text(encoding="utf-8"))) == {"migrate_to_v1"}
    assert _strings(_assigned(ast.parse(HOOK.read_text(encoding="utf-8")), HOOK_SET)) == {
        "submit_pr",
        "prepare_submission_branch",
        "migrate_to_v1",
    }


def test_a_tool_the_hook_gains_and_the_client_lacks_is_found() -> None:
    hook = HOOK.read_text(encoding="utf-8").replace(
        '_MCP_SUBMISSION_SHORT = frozenset({"submit_pr", "prepare_submission_branch", "migrate_to_v1"})',
        '_MCP_SUBMISSION_SHORT = frozenset({"submit_pr", "prepare_submission_branch", "migrate_to_v1", "publish_feedstock"})',
    )
    assert hook != HOOK.read_text(encoding="utf-8"), "the planted edit must change the hook's text"

    assert findings(CLIENT.read_text(encoding="utf-8"), hook) == [
        "the hook denies publish_feedstock and the client does not refuse it"
    ]


def test_a_tool_the_client_gains_and_the_hook_lacks_is_found() -> None:
    client = CLIENT.read_text(encoding="utf-8").replace(
        'SUBMISSION_TOOLS = frozenset({"submit_pr", "prepare_submission_branch", "migrate_to_v1"})',
        'SUBMISSION_TOOLS = frozenset({"submit_pr", "prepare_submission_branch", "migrate_to_v1", "trigger_build"})',
    )
    assert client != CLIENT.read_text(encoding="utf-8")

    assert findings(client, HOOK.read_text(encoding="utf-8")) == [
        "the client refuses trigger_build, which the hook does not deny"
    ]


def test_a_tool_the_hook_always_denies_and_the_client_lets_through_a_dry_run_is_found() -> None:
    client = CLIENT.read_text(encoding="utf-8").replace(
        'NEVER_FROM_HERE = frozenset({"migrate_to_v1"})', "NEVER_FROM_HERE = frozenset()"
    )
    assert client != CLIENT.read_text(encoding="utf-8")

    assert findings(client, HOOK.read_text(encoding="utf-8")) == [
        "the hook denies migrate_to_v1 whatever its arguments and the client does not"
    ]


def test_a_hook_that_changes_the_form_of_its_set_is_reported_not_passed() -> None:
    hook = HOOK.read_text(encoding="utf-8").replace(HOOK_SET + " = frozenset(", HOOK_SET + " = tuple(", 1)

    assert findings(CLIENT.read_text(encoding="utf-8"), hook)[0].startswith("the hook no longer holds")
