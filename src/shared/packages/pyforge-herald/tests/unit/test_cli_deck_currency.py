"""``herald deck currency`` (herald Story 67.4; spec-pyforge-herald CAP-66,
pyforge-herald:AD-24): the author's thin wrapper over ``scripts/deck_currency.py``.

What is under test is the wrapper's own composition: which command it runs (this
interpreter over the checkout's script, ``--root`` defaulting to that checkout,
``--json`` from ``--json``/``-j``/``--format json``, one ``--deck`` per deck), and
that the script's exit code passes through inside herald's closed set -- ``0`` and
``2`` as they are, anything else a ``HeraldError`` (exit ``1``). The script's own
judgement is ``tests/scripts/test_deck_currency.py``'s job.
"""

from __future__ import annotations

import sys
from collections.abc import Sequence
from pathlib import Path

import pytest
from pyforge.core.process import ProcessResult

from pyforge.herald import cli, currency


def _checkout(tmp_path: Path) -> Path:
    script = tmp_path / "scripts" / "deck_currency.py"
    script.parent.mkdir(parents=True)
    script.write_text("# stand-in\n", encoding="utf-8")
    return tmp_path


class _Recorder:
    """Stands in for ``currency.PROCESS`` (``pyforge.core.process.PosixProcess``)."""

    def __init__(self, returncode: int = 0) -> None:
        self.returncode = returncode
        self.calls: list[list[str]] = []
        self.inherit_stdio: list[bool] = []

    def run(self, argv: Sequence[str], *, cwd: Path, inherit_stdio: bool = False, **_kwargs: object) -> ProcessResult:
        self.calls.append(list(argv))
        self.inherit_stdio.append(inherit_stdio)
        return ProcessResult(returncode=self.returncode, stdout="", stderr="")


@pytest.fixture
def recorder(monkeypatch: pytest.MonkeyPatch) -> _Recorder:
    rec = _Recorder()
    monkeypatch.setattr(currency, "PROCESS", rec)
    return rec


def test_deck_currency_help_exits_zero() -> None:
    assert cli.main(["deck", "currency", "--help"]) == 0


def test_root_defaults_to_the_checkout_at_or_above_the_working_directory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, recorder: _Recorder
) -> None:
    root = _checkout(tmp_path)
    nested = root / "presentations" / "pyforge-herald"
    nested.mkdir(parents=True)
    monkeypatch.chdir(nested)
    assert cli.main(["deck", "currency"]) == 0
    assert recorder.calls == [
        [sys.executable, str(root.resolve() / "scripts" / "deck_currency.py"), "--root", str(root.resolve())]
    ]
    # the script's report reaches the terminal as printed: the launcher inherits stdio, captures nothing
    assert recorder.inherit_stdio == [True]


@pytest.mark.parametrize("spelling", [["--json"], ["-j"], ["--format", "json"]])
def test_every_json_spelling_asks_the_script_for_json(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, recorder: _Recorder, spelling: list[str]
) -> None:
    monkeypatch.chdir(_checkout(tmp_path))
    assert cli.main(["deck", "currency", *spelling]) == 0
    assert recorder.calls[0][-1] == "--json"


def test_root_and_each_deck_are_forwarded(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, recorder: _Recorder) -> None:
    monkeypatch.chdir(_checkout(tmp_path))
    other = tmp_path / "clone"
    assert (
        cli.main(["deck", "currency", "--root", str(other), "--deck", "pyforge-herald", "--deck", "herald-docs"]) == 0
    )
    command = recorder.calls[0]
    assert command[2:] == ["--root", str(other), "--deck", "pyforge-herald", "--deck", "herald-docs"]


@pytest.mark.parametrize("code", [0, 2])
def test_the_scripts_own_exit_code_passes_through(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, recorder: _Recorder, code: int
) -> None:
    monkeypatch.chdir(_checkout(tmp_path))
    recorder.returncode = code
    assert cli.main(["deck", "currency"]) == code


def test_an_exit_outside_the_scripts_own_pair_is_a_herald_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, recorder: _Recorder, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(_checkout(tmp_path))
    recorder.returncode = 1
    assert cli.main(["deck", "currency"]) == 1
    assert "exited 1" in capsys.readouterr().err


def test_no_script_anywhere_is_a_herald_error_naming_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, recorder: _Recorder, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    assert cli.main(["deck", "currency", "--root", str(tmp_path / "nowhere")]) == 1
    assert currency.SCRIPT_REL.as_posix() in capsys.readouterr().err
    assert recorder.calls == []


def test_the_script_is_taken_from_root_when_the_working_directory_holds_none(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, recorder: _Recorder
) -> None:
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    root = _checkout(tmp_path / "clone")
    assert cli.main(["deck", "currency", "--root", str(root)]) == 0
    assert recorder.calls[0][1] == str(root / "scripts" / "deck_currency.py")
