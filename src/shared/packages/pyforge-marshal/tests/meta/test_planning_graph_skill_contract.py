"""Meta test -- Story 28.9's AC wiring: the build session calls what marshal ships.

Story 116.1 (MARSHL-CAP-305): the module reads the repository's build skill and overrides, outside this
package, so it is marked ``live_tree`` and fails, never skips, when they are absent.

Marshal Story 139.9 (MARSHL-CAP-310): under v7 the build skill is installed from a pinned source and
planning-graph retrieval is an ``activation_steps_append`` entry of its tracked override, so this contract reads the
workflow ``render_skill.py`` prints (``tests/_support/build_session_render.py``), never a file of the installed skill.
Marshal Story 141.1 (MARSHL-CAP-313): the build skill is ``bmad-agent-dev`` in auto mode and the override is
``_bmad/custom/bmad-agent-dev.toml``.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

from pyforge.marshal.cli.main import _build_parser
from pyforge.marshal.core import planning_graph as planning
from pyforge.marshal.core.findings import REGISTERED_CODES
from pyforge.marshal.core.verdict import Verdict, classify

pytestmark = pytest.mark.live_tree

_SUPPORT_FILE = Path(__file__).resolve().parents[1] / "_support" / "build_session_render.py"


def _support() -> ModuleType:
    """``tests/_support`` is not a package on ``sys.path``; load the check by path, once per process."""
    name = "pyforge_marshal_tests_support_build_session_render"
    loaded = sys.modules.get(name)
    if loaded is not None:
        return loaded
    spec = importlib.util.spec_from_file_location(name, _SUPPORT_FILE)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {_SUPPORT_FILE}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _retrieval_step() -> str:
    """The rendered session's append steps, which run before the session routes its request (the repository root is
    found here, never at import: Story 116.2)."""
    check = _support()
    return check.render_session(Path(__file__).resolve().parents[6]).section(check.APPEND)


class TestPlanningGraphSkillContract:
    def test_the_retrieval_step_calls_the_retrieve_verb_marshal_registers(self):
        assert "marshal context retrieve" in _retrieval_step()
        choices = _top_level_choices()
        assert "context" in choices
        assert "retrieve" in _nested_choices(choices["context"], "context_command")

    def test_the_retrieval_step_reads_the_modes_marshal_emits(self):
        text = _retrieval_step()
        assert f"`{planning.MODE_GRAPH}`" in text
        assert f"`{planning.MODE_EPIC_CONTEXT_FALLBACK}`" in text

    def test_the_retrieval_step_treats_plan_findings_as_advisory(self):
        assert "MRS-PLAN-*" in _retrieval_step()
        plan_codes = {code for code in REGISTERED_CODES if code.startswith("MRS-PLAN-")}
        assert plan_codes == {"MRS-PLAN-001"}
        assert classify("MRS-PLAN-001") is Verdict.WARN


def _top_level_choices() -> dict:
    parser = _build_parser()
    for action in parser._actions:
        if getattr(action, "dest", None) == "command" and action.choices:
            return dict(action.choices)
    raise AssertionError("marshal CLI parser has no top-level command choices")


def _nested_choices(parser, dest: str) -> set[str]:
    for action in parser._actions:
        if getattr(action, "dest", None) == dest and action.choices:
            return set(action.choices)
    raise AssertionError(f"no nested {dest!r} choices on {parser.prog!r}")
