"""Story 40.2 conformance: ``docs_currency`` never subprocesses a file under ``target``.

DW-doctor-40-1-2 (high, unverified) named the pre-fix site at
``sources/docs_currency.py`` running ``target / <generator> --check``. This
meta test pins the trust model: every :func:`cli_bridge.run_check_script`
call in ``docs_currency.py`` passes a checkout-resolved script path and
includes ``--root`` so the judged tree is data only.

Story 74.1 (``spec-pyforge-doctor`` CAP-101) holds ``deck_currency.py`` to the same model: every
:func:`cli_bridge.run_argv` call there runs a script bound from ``locate_checkout_script`` and passes the judged
tree only as the ``--root`` value (the section at the end of this module).
"""

from __future__ import annotations

import ast
from pathlib import Path

DOCS_CURRENCY_SOURCE = (
    Path(__file__).resolve().parents[2] / "src" / "pyforge" / "doctor" / "sources" / "docs_currency.py"
)


def _parse(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def _run_check_script_calls(tree: ast.Module) -> list[ast.Call]:
    calls: list[ast.Call] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if isinstance(func, ast.Name) and func.id == "run_check_script":
            calls.append(node)
        elif (
            isinstance(func, ast.Attribute)
            and func.attr == "run_check_script"
            and isinstance(func.value, ast.Name)
            and func.value.id == "run_check_script"
        ):
            calls.append(node)
    return calls


def _expr_uses_target(expr: ast.expr) -> bool:
    for sub in ast.walk(expr):
        if isinstance(sub, ast.Name) and sub.id == "target":
            return True
        if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Div):
            left, right = sub.left, sub.right
            if isinstance(left, ast.Name) and left.id == "target":
                return True
            if isinstance(right, ast.Name) and right.id == "target":
                return True
    return False


def test_docs_currency_run_check_script_never_targets_judged_tree_script() -> None:
    tree = _parse(DOCS_CURRENCY_SOURCE)
    calls = _run_check_script_calls(tree)
    assert calls, "expected at least one run_check_script call in docs_currency.py"

    for call in calls:
        script_arg = call.args[0]
        assert not _expr_uses_target(script_arg), (
            f"run_check_script must not receive a path under target (line {script_arg.lineno})"
        )
        string_args: list[str] = []
        for arg in call.args:
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                string_args.append(arg.value)
            elif isinstance(arg, ast.List):
                for elt in arg.elts:
                    if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                        string_args.append(elt.value)
        assert "--root" in string_args, (
            f"run_check_script call at line {call.lineno} must pass --root for the judged tree"
        )


# --- Story 74.1 (spec-pyforge-doctor CAP-101): deck_currency runs the checkout's script, never target's ---------
#
# Every ``cli_bridge.run_argv`` call in ``deck_currency.py`` passes an argv list literal whose script element is
# ``str(<name>)`` for a name the same function binds from ``locate_checkout_script(...)``; nothing in that element, or
# in the call's ``cwd``, is built from ``target``; and ``target`` appears only as the value after ``--root``.

DECK_CURRENCY_SOURCE = DOCS_CURRENCY_SOURCE.with_name("deck_currency.py")


def _module_strings(tree: ast.Module) -> dict[str, str]:
    consts: dict[str, str] = {}
    for node in tree.body:
        if (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
        ):
            consts[node.targets[0].id] = node.value.value
    return consts


def _string_value(node: ast.expr, consts: dict[str, str]) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.Name):
        return consts.get(node.id)
    return None


def _is_run_argv(call: ast.Call) -> bool:
    func = call.func
    return (isinstance(func, ast.Name) and func.id == "run_argv") or (
        isinstance(func, ast.Attribute) and func.attr == "run_argv"
    )


def _checkout_bound_names(function: ast.FunctionDef) -> set[str]:
    """Names ``function`` binds from a ``locate_checkout_script(...)`` call."""
    names: set[str] = set()
    for node in ast.walk(function):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            func = node.value.func
            called = func.id if isinstance(func, ast.Name) else func.attr if isinstance(func, ast.Attribute) else None
            if called == "locate_checkout_script":
                names.update(t.id for t in node.targets if isinstance(t, ast.Name))
    return names


def _run_argv_calls_by_function(tree: ast.Module) -> list[tuple[ast.FunctionDef, ast.Call]]:
    found: list[tuple[ast.FunctionDef, ast.Call]] = []
    for function in ast.walk(tree):
        if isinstance(function, ast.FunctionDef):
            for node in ast.walk(function):
                if isinstance(node, ast.Call) and _is_run_argv(node):
                    found.append((function, node))
    return found


def _deck_currency_trust_violations(source: str) -> list[str]:
    tree = ast.parse(source)
    consts = _module_strings(tree)
    calls = _run_argv_calls_by_function(tree)
    if not calls:
        return ["no run_argv call in deck_currency.py"]
    problems: list[str] = []
    for function, call in calls:
        line = call.lineno
        argv = call.args[0] if call.args else None
        if not isinstance(argv, ast.List) or len(argv.elts) < 2:
            problems.append(f"line {line}: argv is not a list literal naming an interpreter and a script")
            continue
        script = argv.elts[1]
        bound = _checkout_bound_names(function)
        if not (
            isinstance(script, ast.Call)
            and isinstance(script.func, ast.Name)
            and script.func.id == "str"
            and len(script.args) == 1
            and isinstance(script.args[0], ast.Name)
            and script.args[0].id in bound
        ):
            problems.append(f"line {line}: the script element is not str(<a name bound from locate_checkout_script>)")
        if _expr_uses_target(script):
            problems.append(f"line {line}: the script element is built from target")
        strings = [_string_value(element, consts) for element in argv.elts]
        if "--root" not in strings:
            problems.append(f"line {line}: argv passes no --root")
        else:
            root_index = strings.index("--root")
            value = argv.elts[root_index + 1] if root_index + 1 < len(argv.elts) else None
            if value is None or not _expr_uses_target(value):
                problems.append(f"line {line}: the --root value is not the judged target")
            others = [e for i, e in enumerate(argv.elts) if i != root_index + 1]
            if any(_expr_uses_target(e) for e in others):
                problems.append(f"line {line}: target reaches argv outside the --root value")
        for keyword in call.keywords:
            if keyword.arg == "cwd" and _expr_uses_target(keyword.value):
                problems.append(f"line {line}: cwd is built from target")
    return problems


def test_deck_currency_runs_only_the_checkout_script_with_target_as_root() -> None:
    assert _deck_currency_trust_violations(DECK_CURRENCY_SOURCE.read_text(encoding="utf-8")) == []


def test_the_deck_currency_guard_fires_when_the_script_is_built_from_target() -> None:
    source = DECK_CURRENCY_SOURCE.read_text(encoding="utf-8")
    mutated = source.replace("script = locate_checkout_script(_SCRIPT)", 'script = target / "scripts" / _SCRIPT', 1)
    assert mutated != source
    problems = _deck_currency_trust_violations(mutated)
    assert any("locate_checkout_script" in p for p in problems), problems


def test_the_deck_currency_guard_fires_on_a_target_cwd_and_a_missing_root() -> None:
    synthetic = (
        "def _run(target):\n"
        "    script = locate_checkout_script('deck_currency.py')\n"
        "    return cli_bridge.run_argv([sys.executable, str(script), '--json'], cwd=target, timeout=1)\n"
    )
    problems = _deck_currency_trust_violations(synthetic)
    assert any("cwd is built from target" in p for p in problems), problems
    assert any("no --root" in p for p in problems), problems
