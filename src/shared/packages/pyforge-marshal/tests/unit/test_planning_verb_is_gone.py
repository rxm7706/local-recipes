"""``marshal planning`` and its one verb are gone, with their modules (marshal Story 139.22).

Operator ruling 2026-12-10 (bg): 'Retire it (Recommended)'. The verb drove six planning skills, five of which BMAD
v7 removes, through a folder the store conversion retires; after the move a station's chain is written through the
v7 skills. Package half: the verb and its group are refused as any unknown verb is, with marshal's usage exit code,
and ``marshal --help`` lists no ``planning``. That none of its modules is tracked is the Story's ``git ls-files``
measure, kept out of a test so the Story's grep for the module names finds no live file; the verb's name
below is the one match this file holds, the argument the refusal is tested with.
"""

from __future__ import annotations

import re

import pytest

from pyforge.marshal.cli import main as marshal_main
from pyforge.marshal.core.verdict import EXIT_USAGE


@pytest.mark.parametrize("argv", [["planning", "chain-regenerate"], ["planning"]])
def test_the_verb_and_its_group_are_refused_as_any_unknown_verb_is(
    argv: list[str], capsys: pytest.CaptureFixture[str]
) -> None:
    unknown = marshal_main.main(["no-such-verb"])
    unknown_err = capsys.readouterr().err
    code = marshal_main.main(argv)
    err = capsys.readouterr().err
    assert code == unknown == EXIT_USAGE
    assert "invalid choice: 'planning'" in err
    assert err.replace("'planning'", "'no-such-verb'") == unknown_err


def test_marshal_help_lists_no_planning(capsys: pytest.CaptureFixture[str]) -> None:
    code = marshal_main.main(["--help"])
    out = capsys.readouterr().out
    choices = re.search(r"\{([^}]*)\}", out)
    assert code == 0 and choices is not None and "factory" in choices[1].split(",")
    assert "planning" not in choices[1].split(",")
    assert not re.search(r"^\s+planning\s", out, flags=re.MULTILINE)
