"""Marshal Story 139.11 (MARSHL-CAP-312): the ticket tree's status vocabulary, pinned against the
installed ``tickets.py``.

Moved out of ``test_bmad_loop_status_vocabulary.py`` with its body unchanged: it reads
``_bmad/method/scripts/tickets.py`` from the checkout, outside this package, so it sits in a module of its own, marked
``live_tree`` as a whole, and the package half of the suite reads nothing outside its package (steward's station-tests
trigger map holds that).
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest
from pyforge.core import planning_store

from pyforge.marshal.core import ticket_status

pytestmark = pytest.mark.live_tree


def test_the_status_table_s_plan_statuses_equal_the_installed_ticket_script_s():
    """Marshal Story 139.11 (MARSHL-CAP-312): the status table's plan statuses are ``STATUSES`` of the
    installed ``_bmad/method/scripts/tickets.py``, in its order, so a status upstream adds, drops or respells reds here
    instead of reaching marshal as an unknown. The script is read, never run (``ast``): it is a ``uv`` script with
    inline dependencies."""
    repo_root = Path(__file__).resolve().parents[6]
    script = planning_store.tickets_script(repo_root)
    statuses = None
    for node in ast.parse(script.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "STATUSES" for target in node.targets
        ):
            statuses = ast.literal_eval(node.value)
    assert statuses is not None, f"{script} assigns no STATUSES"
    assert ticket_status.PLAN_STATUSES == tuple(statuses)
