"""A Story is minted from a short spec by one command (marshal Story 139.30, MARSHL-CAP-307).

Live half: the checkout's own ``scripts/mint_story.py`` runs on a kit-built store of two initiatives (an epic of marshal's
that declares two capabilities, a later epic, and a steward epic) into which the checkout's own
``_bmad/method/scripts/tickets.py`` is installed. The script runs with this interpreter, as
``test_drain_reads_the_ticket_tree.py`` runs it, so ``status``, ``trace`` and ``add`` are the script's own answers and
doctor's forward-dependency source runs for real on the tmp store.

The refusal cases each plant the one defect the Story names and hold the whole store (every file under
``_bmad-output`` and ``docs``) byte for byte: refused means nothing was written.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import tomllib
from collections.abc import Mapping, Sequence
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
import yaml
from pyforge.core import ticket_tree
from pyforge.core.process import BytesProcessResult, PosixProcess, ProcessResult
from pyforge.testing_kit import ticket_store as kit

pytestmark = pytest.mark.live_tree

_REPO = Path(__file__).resolve().parents[6]
_DATE = "2026-12-17"
_EPIC_BODY = (
    "## Requirements\n\n"
    "- MARSHL-CAP-307: the story feed is the ticket tree\n"
    "- MARSHL-CAP-308: a ticket waits on another station's ticket\n"
)
_DREAM_MARSHAL = "# Dream\n\n## 2026-12-01 — An earlier entry\n\nProse.\n"
_DREAM_STEWARD = "# Dream\n\n## 2026-12-02 — Another earlier entry\n\nProse.\n"
_STATUS_NOTE = "minted on 2026-12-17 by a test; not released: only the operator releases a Story of the move"


def _script() -> ModuleType:
    path = _REPO / "scripts" / "mint_story.py"
    spec = importlib.util.spec_from_file_location("_mint_story_test", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    # On Python 3.14 a dataclass resolves its string annotations through sys.modules[cls.__module__].
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class ScriptProcess(PosixProcess):
    """``PosixProcess``, except that ``uv run <tickets.py> ...`` (the ``uv`` runner of ``pyforge.core.ticket_tree``) runs
    the installed script with this interpreter, as the default runner already does. It keeps
    every argv it was given; ``fail_add_from`` makes the ``add`` calls from that number on (1-based) exit 2."""

    def __init__(self, fail_add_from: int | None = None) -> None:
        self.calls: list[list[str]] = []
        self.fail_add_from = fail_add_from

    def _argv(self, argv: Sequence[str]) -> list[str]:
        argv = list(argv)
        self.calls.append(argv)
        return [sys.executable, *argv[2:]] if argv[:2] == ["uv", "run"] else argv

    def run(
        self,
        argv: Sequence[str],
        *,
        cwd: Path,
        timeout_s: float | None = None,
        env: Mapping[str, str] | None = None,
        inherit_stdio: bool = False,
    ) -> ProcessResult:
        return super().run(self._argv(argv), cwd=cwd, timeout_s=timeout_s, env=env, inherit_stdio=inherit_stdio)

    def run_bytes(
        self,
        argv: Sequence[str],
        *,
        cwd: Path,
        timeout_s: float | None = None,
        env: Mapping[str, str] | None = None,
        input: bytes | None = None,
    ) -> BytesProcessResult:
        if self.fail_add_from is not None and "add" in argv and self.adds() + 1 >= self.fail_add_from:
            self.calls.append(list(argv))
            return BytesProcessResult(2, b"", b'{"error": "planted refusal of the second add"}\n')
        return super().run_bytes(self._argv(argv), cwd=cwd, timeout_s=timeout_s, env=env, input=input)

    def adds(self) -> int:
        return sum(1 for argv in self.calls if "add" in argv[2:])


def _store(root: Path, later_status: str = "ready-for-dev", planted_after: Sequence[int | str] | None = None) -> None:
    marshal = [kit.Entry(1, "Done first", plan=kit.Plan("done"), story={}), kit.Entry(2, "Open second", story={})]
    if planted_after is not None:
        marshal.append(kit.Entry(3, "Planted", after=planted_after, story={}))
    later = [kit.Entry(1, "Later one", plan=kit.Plan(later_status), story={})]
    steward = [kit.Entry(1, "Steward one", story={})]
    kit.build_store(
        root,
        [
            kit.Initiative(
                "marshal",
                [
                    kit.Epic(139, "Marshal epic", marshal, body=_EPIC_BODY),
                    kit.Epic(140, "Later epic", later, body=_EPIC_BODY),
                ],
            ),
            kit.Initiative("steward", [kit.Epic(7, "Steward epic", steward, body=_EPIC_BODY)]),
        ],
    )
    kit.install_tickets_script(root, _REPO)
    dreams = root / "docs" / "dreams"
    dreams.mkdir(parents=True)
    (dreams / "pyforge-marshal.md").write_text(_DREAM_MARSHAL, encoding="utf-8")
    (dreams / "pyforge-steward.md").write_text(_DREAM_STEWARD, encoding="utf-8")


@pytest.fixture
def root(tmp_path: Path) -> Path:
    checkout = tmp_path / "checkout"
    checkout.mkdir()
    _store(checkout)
    return checkout


def _spec(**changes: Any) -> dict[str, Any]:
    spec: dict[str, Any] = {
        "station": "marshal",
        "epic": 139,
        "expect": "139.3",
        "title": "A minted Story",
        "summary": "the thing the Story changes",
        "story": {
            "as": "the operator who mints by hand",
            "want": "a command that mints it",
            "so": "every entry has one form",
        },
        "effort": "S",
        "fr_ad": "MARSHL-CAP-307 (the story feed is the ticket tree); no AD moves",
        "surface": "`scripts/mint_story.py` and its test",
        "given": "a planted store",
        "when": "the command runs",
        "then": "the entry is added (a test)",
        "also": ["nothing else moves"],
        "covers": ["MARSHL-CAP-307"],
        "after": [],
        "risk": "low",
        "notes": ["from: a planted ruling"],
        "status_note": _STATUS_NOTE,
        "dream": "The gap, DW-marshal-1-1 at `cli/x.py:1`.\n\nWhy it waits.",
    }
    spec.update(changes)
    return {key: value for key, value in spec.items() if value is not None}


def _digest(root: Path) -> dict[str, str]:
    """Every file under ``_bmad-output`` and ``docs`` with its hash: the store as a refusal must leave it."""
    return {
        str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest()
        for folder in ("_bmad-output", "docs")
        for path in sorted((root / folder).rglob("*"))
        if path.is_file()
    }


def _run(
    root: Path,
    specs: Sequence[dict[str, Any]],
    capsys: pytest.CaptureFixture[str],
    *flags: str,
    process: ScriptProcess | None = None,
) -> tuple[int, dict[str, Any], dict[str, Any], ScriptProcess]:
    """The exit code, stdout and stderr (each a JSON object, or ``{}``) and the process seam of one run on ``specs``."""
    process = process or ScriptProcess()
    files = []
    for number, spec in enumerate(specs):
        path = root.parent / f"spec-{number}.yaml"
        path.write_text(yaml.safe_dump(spec, sort_keys=False, allow_unicode=True), encoding="utf-8")
        files.append(str(path))
    capsys.readouterr()
    code = _script().main([*flags, "--repo-root", str(root), "--date", _DATE, *files], process=process)
    captured = capsys.readouterr()
    return code, json.loads(captured.out or "{}"), json.loads(captured.err or "{}"), process


def _entries(root: Path, station: str, epic_slug: str) -> list[dict[str, Any]]:
    folder = (
        root / "_bmad-output" / "program-pyforge" / "tickets" / f"initiative-pyforge-{station}" / "tickets" / epic_slug
    )
    return tomllib.loads((folder / "tickets" / "tickets.toml").read_text(encoding="utf-8"))["entry"]


GOLDEN_DESCRIPTION = "\n".join(
    [
        "the thing the Story changes",
        "",
        "As the operator who mints by hand,",
        "I want a command that mints it,",
        "So that every entry has one form.",
        "",
        "**Type:** chore • **Effort:** S • **Deps:** none • **FR/AD:** MARSHL-CAP-307 (the story feed is the ticket tree); no AD moves",
        "**Flag:** none (type chore)",
        "**Surface:** `scripts/mint_story.py` and its test",
        "**Given** a planted store",
        "**When** the command runs",
        "**Then** the entry is added (a test)",
        "**And** nothing else moves",
        f"**Status:** backlog ({_STATUS_NOTE})",
    ]
)

GOLDEN_DREAM = """\
## 2026-12-17 — Story 139.3 is minted: A minted Story

1. **Story 139.3** (Epic 139): A minted Story
   The gap, DW-marshal-1-1 at `cli/x.py:1`.

   Why it waits.

Each is minted `backlog`; only the operator releases a Story of the move.

Owner `spec-pyforge-marshal` (Epic 139; MARSHL-CAP-307).
"""


# -- a planted spec mints --------------------------------------------------------------------------------------------


def test_a_planted_spec_mints_with_the_expected_ref_and_form_and_appends_the_dream_lines(
    root: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    code, out, err, process = _run(root, [_spec()], capsys)

    assert (code, err) == (0, {}), (out, err)
    assert out["minted"] == ["139.3"]
    assert out["dreams"] == ["docs/dreams/pyforge-marshal.md"]
    assert out["problems"] == []
    entry = _entries(root, "marshal", "epic-marshal-epic")[-1]
    assert entry == {
        "id": 3,
        "type": "story",
        "title": "A minted Story",
        "description": GOLDEN_DESCRIPTION,
        "verify": "the entry is added (a test)",
        "covers": ["MARSHL-CAP-307"],
        "after": [],
        "hitl": False,
        "risk": "low",
        "notes": ["from: a planted ruling"],
    }
    dream = (root / "docs" / "dreams" / "pyforge-marshal.md").read_text(encoding="utf-8")
    assert dream == _DREAM_MARSHAL + "\n" + GOLDEN_DREAM
    assert (root / "docs" / "dreams" / "pyforge-steward.md").read_text(encoding="utf-8") == _DREAM_STEWARD


def test_a_minted_entry_has_no_status_and_no_plan_and_the_command_never_marks(
    root: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    code, _out, _err, process = _run(root, [_spec()], capsys)

    assert code == 0
    row = next(row for row in ticket_tree.read_statuses(root, "marshal") if row.ref == "139.3")
    assert (row.status, row.story, row.plan) == ("planned", None, None)
    assert "status" not in _entries(root, "marshal", "epic-marshal-epic")[-1]
    assert "blocked" not in json.dumps(_entries(root, "marshal", "epic-marshal-epic")[-1])
    assert not any("mark" in argv[2:] or "--blocked" in argv for argv in process.calls)
    assert process.adds() == 1


@pytest.mark.parametrize("key", ["status", "blocked"])
def test_a_spec_that_gives_a_status_or_a_blocked_key_is_refused(
    root: Path, capsys: pytest.CaptureFixture[str], key: str
) -> None:
    before = _digest(root)

    code, out, err, process = _run(root, [_spec(**{key: "blocked"})], capsys)

    assert (code, out) == (2, {})
    assert any(f"`{key}` is not a key of a spec" in problem for problem in err["refused"]), err
    assert _digest(root) == before
    assert process.adds() == 0


# -- the three refusals: nothing is written ------------------------------------------------------------------------


def test_a_spec_with_an_undeclared_cover_is_refused_before_anything_is_written(
    root: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    before = _digest(root)

    code, out, err, process = _run(root, [_spec(covers=["MARSHL-CAP-307", "MARSHL-CAP-999"])], capsys)

    assert (code, out) == (2, {})
    assert any("undeclared cover MARSHL-CAP-999" in problem for problem in err["refused"]), err
    assert not any("MARSHL-CAP-307:" in problem for problem in err["refused"])
    assert _digest(root) == before
    assert process.adds() == 0


def test_a_sub_id_of_a_declared_cover_is_declared(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code, out, err, _process = _run(root, [_spec(covers=["MARSHL-CAP-307.2"])], capsys)

    assert (code, out["minted"], err) == (0, ["139.3"], {})


@pytest.mark.parametrize("after", [["140.1"], ["140.*"], ["epic-later-epic"], [1, "140.1"]])
def test_a_spec_with_a_forward_wait_is_refused_before_anything_is_written(
    root: Path, capsys: pytest.CaptureFixture[str], after: list[Any]
) -> None:
    before = _digest(root)

    code, out, err, process = _run(root, [_spec(after=after)], capsys)

    assert (code, out) == (2, {})
    assert any(
        "forward wait on" in problem and ("140.1" in problem or "epic-later-epic" in problem or "140.*" in problem)
        for problem in err["refused"]
    ), err
    assert _digest(root) == before
    assert process.adds() == 0


def test_a_wait_on_an_earlier_ticket_is_no_forward_wait(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code, out, err, _process = _run(root, [_spec(after=[1, "139.2"])], capsys)

    assert (code, out["minted"], out["problems"], err) == (0, ["139.3"], [], {})
    assert _entries(root, "marshal", "epic-marshal-epic")[-1]["after"] == [1, "139.2"]


def test_a_wait_on_a_later_ticket_that_is_done_is_minted_and_the_scripts_own_flags_are_reported(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Doctor's source judges a wait forward only while its target is not ``done``, so the Story is minted; the ticket
    script flags any wait on a later epic (``undeclared_after`` and ``order_conflict``), and those are the run's
    problems (exit 1) rather than a refusal, with no forward-dependency finding among them."""
    checkout = tmp_path / "checkout"
    checkout.mkdir()
    _store(checkout, later_status="done")

    code, out, err, _process = _run(checkout, [_spec(after=["140.1"])], capsys)

    assert (code, out["minted"], err) == (1, ["139.3"], {}), out
    assert len(out["problems"]) == 2
    assert all(problem.startswith("pyforge-marshal: new `status` problem") for problem in out["problems"])
    assert all("epic-later-epic" in problem for problem in out["problems"])


@pytest.mark.parametrize(
    ("after", "later_status", "forward"),
    [
        (["140.1"], "ready-for-dev", True),
        (["140.*"], "ready-for-dev", True),
        (["epic-later-epic"], "ready-for-dev", True),
        ([1, "140.1"], "ready-for-dev", True),
        ([1, "139.2"], "ready-for-dev", False),
        (["140.1"], "done", False),
    ],
)
def test_the_waits_it_refuses_are_the_ones_doctors_source_fails(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], after: list[Any], later_status: str, forward: bool
) -> None:
    """The same ``after`` list planted as a listed entry 139.3: doctor's forward-dependency source, run for real,
    fails it exactly when the command refuses a spec that gives it."""
    planted = tmp_path / "planted"
    planted.mkdir()
    _store(planted, later_status=later_status, planted_after=after)
    refused = tmp_path / "refused"
    refused.mkdir()
    _store(refused, later_status=later_status)

    doctor = _script().forward_dependency_problems(planted, [("marshal", "139.3")], ScriptProcess())
    code, _out, err, _process = _run(refused, [_spec(after=after)], capsys)

    assert bool(doctor) is forward, doctor
    assert (code == 2 and any("forward wait on" in problem for problem in err["refused"])) is forward, err


def test_an_after_item_that_names_nothing_is_refused(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    before = _digest(root)

    code, _out, err, _process = _run(root, [_spec(after=["139.9"])], capsys)

    assert code == 2
    assert any("`after` '139.9' names nothing in the tree" in problem for problem in err["refused"]), err
    assert _digest(root) == before


@pytest.mark.parametrize(
    "note",
    [
        "needs: the operator's release",
        "needs: marshal 139.1",
        "needs: steward:7.9",
        "needs: nowhere:7.1",
        "needs: steward:9.*",
    ],
)
def test_a_needs_note_that_names_no_ticket_is_refused_before_anything_is_written(
    root: Path, capsys: pytest.CaptureFixture[str], note: str
) -> None:
    before = _digest(root)

    code, out, err, process = _run(root, [_spec(notes=["from: a planted ruling", note])], capsys)

    assert (code, out) == (2, {})
    assert any(
        "names no ticket" in problem and note.split(": ", 1)[1].split()[0] in problem for problem in err["refused"]
    ), err
    assert _digest(root) == before
    assert process.adds() == 0


def test_a_needs_note_that_names_a_ticket_and_a_gated_note_are_minted(
    root: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    notes = ["needs: steward:7.1", "needs: marshal:140.*", "gated: the operator's release"]

    code, out, err, _process = _run(root, [_spec(notes=notes)], capsys)

    assert (code, out["minted"], err) == (0, ["139.3"], {})
    assert _entries(root, "marshal", "epic-marshal-epic")[-1]["notes"] == notes


# -- the rest of what is refused ---------------------------------------------------------------------------------------


def test_a_spec_that_expects_another_ref_is_refused(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    before = _digest(root)

    code, _out, err, _process = _run(root, [_spec(expect="139.9")], capsys)

    assert code == 2
    assert any(
        "expects ref 139.9, but the next ref of epic-marshal-epic is 139.3" in problem for problem in err["refused"]
    )
    assert _digest(root) == before


def test_an_expected_ref_that_yaml_reads_as_a_number_is_refused(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    path = root.parent / "spec-float.yaml"
    path.write_text(
        yaml.safe_dump(_spec(), sort_keys=False).replace("expect: '139.3'", "expect: 139.3"), encoding="utf-8"
    )
    before = _digest(root)

    code = _script().main(["--repo-root", str(root), str(path)], process=ScriptProcess())

    assert code == 2
    assert "expect: 139.3" in path.read_text(encoding="utf-8")
    assert "`expect` is missing or not a string" in capsys.readouterr().err
    assert _digest(root) == before


def test_an_epic_that_is_not_in_the_initiative_is_refused(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code, _out, err, _process = _run(root, [_spec(epic=999)], capsys)

    assert code == 2
    assert any("epic '999' is no epic of pyforge-marshal" in problem for problem in err["refused"]), err


def test_a_missing_dream_and_an_entry_already_in_it_are_refused(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    spec = _spec(dream_heading="A fixed heading")
    dream = root / "docs" / "dreams" / "pyforge-marshal.md"
    dream.write_text(_DREAM_MARSHAL + f"\n## {_DATE} — A fixed heading\n\nAlready here.\n", encoding="utf-8")
    code, _out, err, _process = _run(root, [spec], capsys)
    assert code == 2
    assert any("already holds" in problem for problem in err["refused"]), err

    dream.unlink()
    code, _out, err, _process = _run(root, [spec], capsys)
    assert code == 2
    assert any("no Dream at docs/dreams/pyforge-marshal.md" in problem for problem in err["refused"]), err


def test_a_spec_with_a_wrong_shape_is_refused_with_every_problem(
    root: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    code, _out, err, process = _run(
        root, [_spec(risk="huge", covers=[], extra="x", story={"as": "x"}, effort=None)], capsys
    )

    assert code == 2
    text = " | ".join(err["refused"])
    for fragment in (
        "unknown key `extra`",
        "`risk` is one of",
        "`covers` names at least one",
        "`story` is a mapping",
        "`effort` is missing",
    ):
        assert fragment in text, text
    assert process.calls == []


# -- a batch -----------------------------------------------------------------------------------------------------------


def test_a_batch_mints_in_order_with_one_dream_entry_for_each_station(
    root: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    specs = [
        _spec(title="First of the batch", dream="The first gap."),
        _spec(
            expect="139.4",
            title="Second of the batch",
            after=[3],
            notes=["needs: marshal:139.3"],
            covers=["MARSHL-CAP-308"],
            dream="The second gap.",
        ),
        _spec(
            station="pyforge-steward",
            epic="epic-steward-epic",
            expect="7.2",
            title="A steward one",
            dream="The steward gap.",
        ),
    ]

    code, out, err, process = _run(root, specs, capsys)

    assert (code, err, out["minted"], out["problems"]) == (0, {}, ["139.3", "139.4", "7.2"], [])
    assert [e["title"] for e in _entries(root, "marshal", "epic-marshal-epic")][-2:] == [
        "First of the batch",
        "Second of the batch",
    ]
    assert _entries(root, "steward", "epic-steward-epic")[-1]["id"] == 2
    marshal = (root / "docs" / "dreams" / "pyforge-marshal.md").read_text(encoding="utf-8")
    assert marshal.count(f"## {_DATE} — ") == 1
    assert f"## {_DATE} — 2 Stories minted for marshal: 139.3, 139.4\n" in marshal
    assert "1. **Story 139.3** (Epic 139): First of the batch\n   The first gap." in marshal
    assert "2. **Story 139.4** (Epic 139): Second of the batch\n   The second gap." in marshal
    assert marshal.endswith("Owner `spec-pyforge-marshal` (Epic 139; MARSHL-CAP-307, MARSHL-CAP-308).\n")
    steward = (root / "docs" / "dreams" / "pyforge-steward.md").read_text(encoding="utf-8")
    assert f"## {_DATE} — Story 7.2 is minted: A steward one\n" in steward
    assert steward.endswith("Owner `spec-pyforge-steward` (Epic 7; MARSHL-CAP-307).\n")
    assert process.adds() == 3


def test_a_batch_with_one_refused_spec_writes_nothing_for_the_others(
    root: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    before = _digest(root)
    specs = [_spec(), _spec(expect="139.4", title="Second", covers=["MARSHL-CAP-999"])]

    code, _out, err, process = _run(root, specs, capsys)

    assert code == 2
    assert len(err["refused"]) == 1 and "undeclared cover MARSHL-CAP-999" in err["refused"][0]
    assert _digest(root) == before
    assert process.adds() == 0


def test_an_add_that_fails_part_way_leaves_the_dream_lines_of_what_was_minted(
    root: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    specs = [_spec(), _spec(expect="139.4", title="Second", dream="The second gap.")]

    code, out, err, process = _run(root, specs, capsys, process=ScriptProcess(fail_add_from=2))

    assert (code, out) == (1, {})
    assert "planted refusal of the second add" in err["error"] and "minted ['139.3']" in err["error"]
    assert [e["title"] for e in _entries(root, "marshal", "epic-marshal-epic")][-1] == "A minted Story"
    dream = (root / "docs" / "dreams" / "pyforge-marshal.md").read_text(encoding="utf-8")
    assert dream == _DREAM_MARSHAL + "\n" + GOLDEN_DREAM


def test_a_dry_run_checks_and_writes_nothing(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    before = _digest(root)

    code, out, err, process = _run(root, [_spec()], capsys, "--dry-run")

    assert (code, out, err) == (0, {"dry_run": True, "would_mint": ["139.3"], "problems": []}, {})
    assert _digest(root) == before
    assert process.adds() == 0


# -- the check after the writes ----------------------------------------------------------------------------------------


class _Findings(PosixProcess):
    """A seam whose one answer is the given standard output."""

    def __init__(self, stdout: str) -> None:
        self.stdout = stdout

    def run(
        self,
        argv: Sequence[str],
        *,
        cwd: Path,
        timeout_s: float | None = None,
        env: Mapping[str, str] | None = None,
        inherit_stdio: bool = False,
    ) -> ProcessResult:
        return ProcessResult(returncode=1, stdout=self.stdout, stderr="")


def _forward(story: str, message: str, station: str = "pyforge-marshal") -> dict[str, Any]:
    return {
        "check": "forward-dep",
        "status": "fail",
        "message": message,
        "evidence": {"station": station, "story": story},
    }


def test_a_forward_dependency_finding_for_a_minted_story_is_a_problem(tmp_path: Path) -> None:
    script = _script()
    findings = json.dumps([_forward("139.3", "waits on 140.1"), _forward("139.2", "not ours")])

    ours = script.forward_dependency_problems(tmp_path, [("marshal", "139.3")], _Findings(findings))
    clean = script.forward_dependency_problems(tmp_path, [("marshal", "139.4")], _Findings(findings))
    broken = script.forward_dependency_problems(tmp_path, [("marshal", "139.3")], _Findings("not json"))

    assert ours == ["forward-dependency: waits on 140.1"]
    assert clean == []
    assert len(broken) == 1 and "could not run" in broken[0]


def test_a_forward_dependency_finding_on_another_station_s_same_numbered_ticket_is_not_the_story_s(
    tmp_path: Path,
) -> None:
    """marshal 139.30's review: a FAIL on doctor's 139.3 is no problem of marshal's new 139.3; the finding's station
    must be the Story's too."""
    script = _script()
    findings = json.dumps([_forward("139.3", "doctor's own wait", station="pyforge-doctor")])

    assert script.forward_dependency_problems(tmp_path, [("marshal", "139.3")], _Findings(findings)) == []
    assert script.forward_dependency_problems(tmp_path, [("doctor", "139.3")], _Findings(findings)) == [
        "forward-dependency: doctor's own wait"
    ]


@pytest.mark.parametrize("value", ["2026-12-7", "17-12-2026", "2026-13-01", "2026-02-30", "today", "2026-12-17 "])
def test_a_date_that_is_not_yyyy_mm_dd_is_refused_before_anything_is_written(
    root: Path, capsys: pytest.CaptureFixture[str], value: str
) -> None:
    """marshal 139.30's review: a typo in ``--date`` landed in the Dream heading."""
    before = _digest(root)
    spec = root.parent / "spec-date.yaml"
    spec.write_text(yaml.safe_dump(_spec(), sort_keys=False, allow_unicode=True), encoding="utf-8")
    capsys.readouterr()

    code = _script().main(["--repo-root", str(root), "--date", value, str(spec)], process=ScriptProcess())

    err = json.loads(capsys.readouterr().err)
    assert code == 2
    assert any("--date" in problem and "YYYY-MM-DD" in problem for problem in err["refused"]), err
    assert _digest(root) == before


def test_the_template_is_a_spec_the_command_reads() -> None:
    script = _script()

    spec, problems = script.load_spec(_REPO / "scripts" / "mint_story_template.yaml")

    assert problems == []
    assert (spec.station, spec.epic, spec.expect, spec.type, spec.kind) == (
        "marshal",
        "139",
        "139.31",
        "story",
        "chore",
    )
    assert sorted(
        yaml.safe_load((_REPO / "scripts" / "mint_story_template.yaml").read_text(encoding="utf-8"))
    ) == sorted(key for key in script._KEYS)
