"""Meta test -- the derived-context layer's contract with the build session (Story 28.8, SPEC-marshal-token-economy
CAP-5; restated by marshal Story 139.9, MARSHL-CAP-310).

Under v6 the build skill's step 1 compiled an epic-context distill (``compile-epic-context.md``) and asked
``marshal context refresh`` whether the cached copy and its previous-story extract were fresh, so this module held the
skill's text to what marshal shipped. Under v7 the build skill is installed from a pinned source with no
``compile-epic-context.md``: the session reads the ticket's story file and its epic file, and the epic-context cache
retires (MARSHL-CAP-178 as amended; ``docs/governance/bmad-override-dispositions.toml`` rows
``build-auto-step-01-epic-context-freshness`` and ``build-auto-compile-epic-context``). The contract that is left is
that no part of the rendered session compiles, reads or refreshes the distill, so marshal's freshness answer has no
reader in the session; marshal's own declarations follow in Story 139.13.

This contract reads the workflow ``render_skill.py`` prints and the snapshot it renders
(``tests/_support/build_session_render.py``), never a file of the installed skill. Story 116.1
(MARSHL-CAP-305): the module reads the repository's build skill and overrides, outside this package, so
it is marked ``live_tree`` and fails, never skips, when they are absent.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

pytestmark = pytest.mark.live_tree

_SUPPORT_FILE = Path(__file__).resolve().parents[1] / "_support" / "build_session_render.py"

#: What a session that used the epic-context cache names: the compile step, the distill and its previous-story
#: extract, and the freshness verb.
_CACHE_WORDS = (
    "compile-epic-context",
    "epic-<N>-context.md",
    "epic-<N>-continuity",
    "marshal context refresh",
)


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


def _rendered() -> dict[str, str]:
    """The printed workflow and every rendered Markdown file of its snapshot (the repository root is found here,
    never at import: Story 116.2)."""
    session = _support().render_session(Path(__file__).resolve().parents[6])
    return {"(printed workflow)": session.workflow, **session.rendered_markdown()}


class TestTheSessionKeepsNoEpicContextCache:
    def test_no_rendered_file_compiles_reads_or_refreshes_the_distill(self):
        rendered = _rendered()
        assert "references/build.md" in rendered  # marshal Story 141.1: the file `bmad-agent-dev` builds from
        hits = {name: [word for word in _CACHE_WORDS if word in text] for name, text in rendered.items()}
        assert {name: words for name, words in hits.items() if words} == {}

    def test_the_snapshot_holds_no_compile_step(self):
        assert not [name for name in _rendered() if "compile-epic-context" in name]
