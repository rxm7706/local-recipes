"""Story 59.2 (ATLAS-REQ-80): atlas makes no deprecated Kedro call.

Kedro deprecated ``session.run(pipeline_name=...)`` in 1.2 in favour of ``pipeline_names=[...]``. Kedro 1.9.0 says so
through its logger, not through ``KedroDeprecationWarning``, so raising that warning as an error (this package's
``filterwarnings``) cannot catch the call. This module reads the source instead:

* no call to a ``run`` method passes the keyword ``pipeline_name``, in ``src/``, ``tools/`` or ``tests/``;
* one place under ``src/`` reads the key ``pipeline_name`` from a mapping, and no other. A Kedro 1.9.0 session's
  ``run_params`` holds ``pipeline_names`` and no singular key, so a reader of the singular key alone gets its default
  on every session run. kedro-dagster 0.8.1 builds its own ``run_params`` with ``pipeline_name`` alone, so the
  observability hook reads it as its fallback; ``tests/unit/observability/`` holds both shapes.

Each scan is shown to find what it looks for, on source held in the test itself.
"""

from __future__ import annotations

import ast
from pathlib import Path

MEMBER_DIR = Path(__file__).resolve().parents[2]
SCANNED_FOR_CALLS = ("src", "tools", "tests")
DEPRECATED_KEYWORD = "pipeline_name"
#: The one module that may read the singular key: the span's fallback for a run of the Dagster plane.
FALLBACK_READER = "src/pyforge/atlas/observability.py"


def _python_files(*folders: str) -> list[Path]:
    files = [path for folder in folders for path in sorted((MEMBER_DIR / folder).rglob("*.py"))]
    assert files, f"no Python file under {folders} of {MEMBER_DIR}"
    return files


def run_calls_with_the_deprecated_keyword(source: str) -> list[int]:
    """Line numbers of each ``<something>.run(..., pipeline_name=...)`` call in ``source``."""
    return sorted(
        node.lineno
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "run"
        and any(keyword.arg == DEPRECATED_KEYWORD for keyword in node.keywords)
    )


def reads_of_the_deprecated_key(source: str) -> list[int]:
    """Line numbers of each ``x["pipeline_name"]`` or ``x.get("pipeline_name", ...)`` in ``source``."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Subscript) and _is_the_key(node.slice):
            found.append(node.lineno)
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "get"
            and node.args
            and _is_the_key(node.args[0])
        ):
            found.append(node.lineno)
    return sorted(found)


def _is_the_key(node: ast.AST) -> bool:
    return isinstance(node, ast.Constant) and node.value == DEPRECATED_KEYWORD


def test_the_call_scan_finds_a_run_with_the_deprecated_keyword() -> None:
    source = 'session.run(pipeline_name="core")\nsession.run(pipeline_names=["core"])\nrun(pipeline_name="x")\n'
    assert run_calls_with_the_deprecated_keyword(source) == [1]


def test_the_key_scan_finds_a_subscript_and_a_get() -> None:
    source = 'a = run_params["pipeline_name"]\nb = run_params.get("pipeline_name")\nc = run_params["pipeline_names"]\n'
    assert reads_of_the_deprecated_key(source) == [1, 2]


def test_no_run_call_passes_the_deprecated_keyword() -> None:
    this_file = Path(__file__).resolve()
    offenders = {
        str(path.relative_to(MEMBER_DIR)): lines
        for path in _python_files(*SCANNED_FOR_CALLS)
        if path.resolve() != this_file
        and (lines := run_calls_with_the_deprecated_keyword(path.read_text(encoding="utf-8")))
    }
    assert offenders == {}, f"pass pipeline_names=[...] to KedroSession.run: {offenders}"


def test_only_the_span_s_fallback_reads_the_singular_key() -> None:
    readers = {
        str(path.relative_to(MEMBER_DIR)): lines
        for path in _python_files("src")
        if (lines := reads_of_the_deprecated_key(path.read_text(encoding="utf-8")))
    }
    assert list(readers) == [FALLBACK_READER], f"a Kedro session's run_params holds pipeline_names: {readers}"
    assert len(readers[FALLBACK_READER]) == 1, f"more than the one fallback read: {readers}"
