"""DW-FU-41-4-13: stage one stays the last statement of the production leaf."""

import ast
from pathlib import Path

_PRODUCTION = Path("src/platform/config/settings/production.py")


def test_run_stage_one_is_the_last_statement_after_any_broker_url():
    tree = ast.parse(_PRODUCTION.read_text(encoding="utf-8"))
    call_line = None
    broker_line = None
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "CELERY_BROKER_URL":
                    broker_line = node.lineno
        value = node.value if isinstance(node, ast.Expr) else None
        if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id == "run_stage_one":
            call_line = node.lineno
    assert call_line == tree.body[-1].lineno
    if broker_line is not None:
        assert broker_line < call_line
