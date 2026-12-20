"""Unit tests for ``pyforge.doctor.sources.policy_enforcers`` (Story 86.3, DOCTOR-CAP-112).

Every ``gather()``-level test drives a fixture tree under ``tmp_path`` (an AGENTS.md, the map, the roster, a
``scripts/detectors.py`` and test files), never the repository the module lives in, so it runs in the package half of
the doctor suite and carries no mark. The one test of the real tree is in ``test_live_sources_policy_enforcers.py``.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from pyforge.doctor.sources import __main__ as dispatch
from pyforge.doctor.sources import policy_enforcers

# The map's place under a fixture tree, read from the source so this package-half test names no path of the live tree.
_MAP_REL = policy_enforcers.MAP_REL

_BULLET_A = "Never run the thing."
_BULLET_B = "Merge with `the-tool --merge`; never `--rebase`."
_BULLET_C = "Keep the lid on."

_DETECTORS_PY = """\
_DOCTOR_SOURCE_TASKS = (
    ("ledger-regression", "ledger-regression-check"),
    ("writer-lock", "writer-lock-check"),
)
"""

_TEST_PY = "def test_the_rule_holds():\n    assert True\n\n\nclass TestGroup:\n    def test_in_a_class(self):\n        assert True\n"


def _quote(text: str) -> str:
    return json.dumps(text, ensure_ascii=False)


def _row(
    bullet: str,
    *,
    hooks: tuple[str, ...] = (),
    detectors: tuple[str, ...] = (),
    tests: tuple[str, ...] = (),
    prose_only: str | None = None,
    gap: str | None = None,
) -> str:
    lines = ["[[policy]]", f"bullet = {_quote(bullet)}"]
    enforcers = [f'{{ kind = "hook", id = {_quote(h)} }}' for h in hooks]
    enforcers += [f'{{ kind = "detector", name = {_quote(d)} }}' for d in detectors]
    enforcers += [f'{{ kind = "test", node = {_quote(t)} }}' for t in tests]
    if enforcers:
        lines.append("enforcers = [" + ", ".join(enforcers) + "]")
    if prose_only is not None:
        lines.append(f"prose_only = {_quote(prose_only)}")
    if gap is not None:
        lines.append(f"gap = {_quote(gap)}")
    return "\n".join(lines) + "\n"


def _tree(
    tmp_path: Path,
    *,
    bullets: tuple[str, ...] = (_BULLET_A, _BULLET_B),
    rows: tuple[str, ...] | None = None,
    hook_ids: tuple[str, ...] = ("a-hook",),
    detectors_py: str | None = _DETECTORS_PY,
    check_scripts: tuple[str, ...] = (),
    runtime_check_scripts: tuple[str, ...] = (),
    tests: dict[str, str] | None = None,
    agents_text: str | None = None,
    map_text: str | None = None,
) -> Path:
    """A tree whose AGENTS.md Policy section holds ``bullets`` and whose map holds ``rows`` (by default one clean
    row per bullet)."""
    tree = tmp_path / "tree"
    (tree / "docs" / "governance").mkdir(parents=True)
    (tree / "scripts").mkdir()
    if agents_text is None:
        agents_text = (
            "# Guide\n\n## Policy\n\n"
            + "\n".join(f"- {b}" for b in bullets)
            + "\n\n## Where things are\n\n- not a policy line\n"
        )
    (tree / "AGENTS.md").write_text(agents_text, encoding="utf-8")
    if rows is None:
        rows = (
            _row(_BULLET_A, hooks=("a-hook",)),
            _row(_BULLET_B, prose_only="no enforcer reads it", gap="--rebase is not denied"),
        )
    if map_text is None:
        map_text = "\n".join(rows)
    (tree / _MAP_REL).write_text(map_text, encoding="utf-8")
    roster = {"session_denials": [{"id": hook_id, "applies_to": "bash"} for hook_id in hook_ids]}
    (tree / "docs" / "governance" / "guild-roster.json").write_text(json.dumps(roster), encoding="utf-8")
    if detectors_py is not None:
        (tree / "scripts" / "detectors.py").write_text(detectors_py, encoding="utf-8")
    for name in check_scripts:
        (tree / "scripts" / f"{name}.py").write_text('DETECTOR = {"scope": "repo"}\n', encoding="utf-8")
    for name in runtime_check_scripts:
        (tree / "scripts" / f"{name}.py").write_text('DETECTOR = {"scope": "runtime"}\n', encoding="utf-8")
    for rel, text in (tests or {}).items():
        path = tree / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return tree


def _fails(findings: tuple[Finding, ...]) -> list[Finding]:
    return [f for f in findings if f.status is DoctorStatus.FAIL]


def _checks(findings: tuple[Finding, ...]) -> list[str]:
    return sorted(f.check for f in _fails(findings))


# --- AC1: each defect is a FAIL, and the source exits 2 -------------------------------------------------------------


def test_a_clean_tree_is_one_ok_summary_and_exits_zero(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    tree = _tree(tmp_path)

    findings = policy_enforcers.gather(tree)

    assert _fails(findings) == []
    assert [f.check for f in findings] == ["policy-enforcers"]
    assert findings[0].status is DoctorStatus.OK
    assert findings[0].source is Source.POLICY_ENFORCERS
    assert findings[0].evidence["bullets"] == 2
    assert findings[0].evidence["rows"] == 2
    monkeypatch.chdir(tree)
    assert dispatch.main(["policy-enforcers"]) == 0
    capsys.readouterr()


def test_a_bullet_with_no_row_fails_naming_the_bullet(tmp_path: Path) -> None:
    tree = _tree(tmp_path, bullets=(_BULLET_A, _BULLET_B, _BULLET_C))

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-bullet-without-row"]
    assert fails[0].evidence["bullet"] == _BULLET_C
    assert _BULLET_C in fails[0].message


def test_a_row_naming_a_hook_id_the_roster_lacks_fails(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, hooks=("no-such-hook",)), _row(_BULLET_B, prose_only="no enforcer")),
    )

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert fails[0].evidence["kind"] == "hook"
    assert fails[0].evidence["ref"] == "no-such-hook"
    assert fails[0].evidence["bullet"] == _BULLET_A


def test_a_row_naming_an_unregistered_detector_fails(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, detectors=("no-such-detector",)), _row(_BULLET_B, prose_only="no enforcer")),
    )

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert fails[0].evidence["kind"] == "detector"
    assert fails[0].evidence["ref"] == "no-such-detector"


def test_a_row_naming_a_missing_test_file_fails(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, tests=("tests/test_gone.py::test_the_rule_holds",)), _row(_BULLET_B, prose_only="none")),
    )

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert fails[0].evidence["kind"] == "test"
    assert "test_gone.py" in fails[0].message


def test_a_row_naming_a_missing_test_function_fails(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, tests=("tests/test_rule.py::test_not_there",)), _row(_BULLET_B, prose_only="none")),
        tests={"tests/test_rule.py": _TEST_PY},
    )

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert fails[0].evidence["ref"] == "tests/test_rule.py::test_not_there"


def test_a_row_whose_bullet_agents_md_no_longer_holds_fails(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(
            _row(_BULLET_A, hooks=("a-hook",)),
            _row(_BULLET_B, prose_only="none"),
            _row("A bullet that was reworded.", prose_only="none"),
        ),
    )

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-row-without-bullet"]
    assert fails[0].evidence["bullet"] == "A bullet that was reworded."


def test_a_reworded_bullet_fails_both_ways(tmp_path: Path) -> None:
    tree = _tree(tmp_path, bullets=(_BULLET_A, "Merge with `the-tool --merge`; never `--rebase` or `--admin`."))

    assert _checks(policy_enforcers.gather(tree)) == ["policy-bullet-without-row", "policy-row-without-bullet"]


def test_each_defect_exits_two_through_the_cli(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    tree = _tree(tmp_path, bullets=(_BULLET_A, _BULLET_B, _BULLET_C))
    monkeypatch.chdir(tree)

    assert dispatch.main(["policy-enforcers"]) == 2
    assert "[policy-enforcers] policy-bullet-without-row: fail" in capsys.readouterr().out


# --- the rest of the map's contract ---------------------------------------------------------------------------------


def test_a_row_with_no_enforcer_and_no_reason_is_malformed(tmp_path: Path) -> None:
    tree = _tree(tmp_path, rows=(_row(_BULLET_A, hooks=("a-hook",)), _row(_BULLET_B)))

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-row-malformed"]


def test_a_blank_prose_only_reason_is_malformed(tmp_path: Path) -> None:
    tree = _tree(tmp_path, rows=(_row(_BULLET_A, hooks=("a-hook",)), _row(_BULLET_B, prose_only="  ")))

    assert _checks(policy_enforcers.gather(tree)) == ["policy-row-malformed"]


def test_an_unknown_enforcer_kind_is_malformed(tmp_path: Path) -> None:
    text = _row(_BULLET_A, hooks=("a-hook",)) + _row(_BULLET_B, prose_only="none")
    text = text.replace('kind = "hook"', 'kind = "wish"')

    tree = _tree(tmp_path, map_text=text)

    assert _checks(policy_enforcers.gather(tree)) == ["policy-row-malformed"]


def test_two_rows_for_one_bullet_fail(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(
            _row(_BULLET_A, hooks=("a-hook",)),
            _row(_BULLET_A, hooks=("a-hook",)),
            _row(_BULLET_B, prose_only="none"),
        ),
    )

    assert _checks(policy_enforcers.gather(tree)) == ["policy-row-malformed"]


def test_a_gap_note_is_allowed_beside_enforcers(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, hooks=("a-hook",), gap="one clause is not denied"), _row(_BULLET_B, prose_only="none")),
    )

    assert _fails(policy_enforcers.gather(tree)) == []


def test_a_registered_detector_is_a_doctor_source_or_a_check_script(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(
            _row(_BULLET_A, detectors=("writer-lock", "ledger-regression", "pin_policy_check")),
            _row(_BULLET_B, prose_only="none"),
        ),
        check_scripts=("pin_policy_check",),
    )

    assert _fails(policy_enforcers.gather(tree)) == []


def test_a_check_script_with_no_detector_declaration_is_not_registered(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, detectors=("helper_check",)), _row(_BULLET_B, prose_only="none")),
    )
    (tree / "scripts" / "helper_check.py").write_text("DETECTOR = None\n", encoding="utf-8")

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-enforcer-missing"]


def test_a_check_script_of_runtime_scope_is_not_a_merge_bar_enforcer(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, detectors=("host_check",)), _row(_BULLET_B, prose_only="none")),
        runtime_check_scripts=("host_check",),
    )

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert fails[0].evidence["ref"] == "host_check"
    assert "runtime" in fails[0].message
    assert "detectors-ci" in fails[0].message


def test_a_check_script_with_an_unreadable_scope_is_not_registered(tmp_path: Path) -> None:
    tree = _tree(tmp_path, rows=(_row(_BULLET_A, detectors=("odd_check",)), _row(_BULLET_B, prose_only="none")))
    (tree / "scripts" / "odd_check.py").write_text('DETECTOR = {"scope": "somewhere"}\n', encoding="utf-8")

    assert _checks(policy_enforcers.gather(tree)) == ["policy-enforcer-missing"]


def test_a_doctor_source_of_runtime_scope_is_not_a_merge_bar_enforcer(tmp_path: Path) -> None:
    tasks = _DETECTORS_PY.replace(
        '    ("writer-lock", "writer-lock-check"),\n', '    ("pages-liveness", "pages-liveness-check"),\n'
    )
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, detectors=("pages-liveness",)), _row(_BULLET_B, prose_only="none")),
        detectors_py=tasks,
    )

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert "runtime" in fails[0].message


def test_an_advisory_doctor_source_is_not_a_merge_bar_enforcer(tmp_path: Path) -> None:
    advisory = _DETECTORS_PY + '_ADVISORY_SOURCES: dict[str, str] = {"writer-lock": "until its count is zero"}\n'
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, detectors=("writer-lock",)), _row(_BULLET_B, prose_only="none")),
        detectors_py=advisory,
    )

    fails = _fails(policy_enforcers.gather(tree))

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert "advisory" in fails[0].message


def test_a_doctor_source_that_names_no_source_is_not_an_enforcer(tmp_path: Path) -> None:
    tasks = _DETECTORS_PY.replace('"writer-lock", "writer-lock-check"', '"not-a-source", "not-a-source-check"')
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, detectors=("not-a-source",)), _row(_BULLET_B, prose_only="none")),
        detectors_py=tasks,
    )

    assert _checks(policy_enforcers.gather(tree)) == ["policy-enforcer-missing"]


def test_a_test_node_found_as_a_function_or_a_method(tmp_path: Path) -> None:
    tree = _tree(
        tmp_path,
        rows=(
            _row(
                _BULLET_A,
                tests=("tests/test_rule.py::test_the_rule_holds", "tests/test_rule.py::TestGroup::test_in_a_class"),
            ),
            _row(_BULLET_B, prose_only="none"),
        ),
        tests={"tests/test_rule.py": _TEST_PY},
    )

    assert _fails(policy_enforcers.gather(tree)) == []


def _node_fails(tmp_path: Path, node: str, *, tests: dict[str, str] | None = None) -> list[Finding]:
    tree = _tree(
        tmp_path,
        rows=(_row(_BULLET_A, tests=(node,)), _row(_BULLET_B, prose_only="none")),
        tests=tests if tests is not None else {"tests/test_rule.py": _TEST_PY},
    )
    return _fails(policy_enforcers.gather(tree))


def test_a_test_node_outside_the_tree_fails(tmp_path: Path) -> None:
    (tmp_path / "outside.py").write_text(_TEST_PY, encoding="utf-8")

    fails = _node_fails(tmp_path, "../outside.py::test_the_rule_holds")

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert "outside the tree" in fails[0].message


@pytest.mark.parametrize(
    "node", ["tests/test_rule.py", "tests/test_rule.py::", "::test_the_rule_holds", "a.py::B::c::d"]
)
def test_a_malformed_test_node_fails(tmp_path: Path, node: str) -> None:
    fails = _node_fails(tmp_path, node)

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert "not <file>::<function>" in fails[0].message


def test_a_test_node_naming_a_class_the_file_lacks_fails(tmp_path: Path) -> None:
    fails = _node_fails(tmp_path, "tests/test_rule.py::TestMissing::test_in_a_class")

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert "no class TestMissing" in fails[0].message


def test_a_test_file_that_does_not_parse_fails(tmp_path: Path) -> None:
    fails = _node_fails(tmp_path, "tests/test_broken.py::test_x", tests={"tests/test_broken.py": "def test_x(:\n"})

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert "does not parse" in fails[0].message


def test_a_method_is_not_a_module_level_function(tmp_path: Path) -> None:
    fails = _node_fails(tmp_path, "tests/test_rule.py::test_in_a_class")

    assert [f.check for f in fails] == ["policy-enforcer-missing"]
    assert "no function test_in_a_class" in fails[0].message


def test_a_function_nested_in_a_test_is_not_a_test_node(tmp_path: Path) -> None:
    nested = "def test_outer():\n    def test_inner():\n        assert True\n    test_inner()\n"

    fails = _node_fails(tmp_path, "tests/test_nested.py::test_inner", tests={"tests/test_nested.py": nested})

    assert [f.check for f in fails] == ["policy-enforcer-missing"]


def test_a_method_of_another_class_is_not_this_classs_method(tmp_path: Path) -> None:
    two = "class TestA:\n    def test_a(self):\n        assert True\n\n\nclass TestB:\n    def test_b(self):\n        assert True\n"

    fails = _node_fails(tmp_path, "tests/test_two.py::TestA::test_b", tests={"tests/test_two.py": two})

    assert [f.check for f in fails] == ["policy-enforcer-missing"]


def test_a_continued_bullet_is_one_bullet(tmp_path: Path) -> None:
    agents = "## Policy\n\n- First half\n  second half.\n- Another one.\n\n## Next\n"
    tree = _tree(
        tmp_path,
        agents_text=agents,
        rows=(_row("First half second half.", hooks=("a-hook",)), _row("Another one.", prose_only="none")),
    )

    assert _fails(policy_enforcers.gather(tree)) == []


def test_only_the_policy_section_is_read(tmp_path: Path) -> None:
    tree = _tree(tmp_path, bullets=(_BULLET_A, _BULLET_B))
    text = (tree / "AGENTS.md").read_text(encoding="utf-8")
    assert "not a policy line" in text

    findings = policy_enforcers.gather(tree)

    assert _fails(findings) == []
    assert findings[0].evidence["bullets"] == 2


# --- cannot evaluate, and a map that does not load -------------------------------------------------------------------


def test_no_policy_heading_is_one_fail_not_a_warn(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    tree = _tree(tmp_path, agents_text="# Guide\n\n## Rules\n\n- " + _BULLET_A + "\n")

    findings = policy_enforcers.gather(tree)

    assert [f.check for f in findings] == ["policy-section-missing"]
    assert findings[0].status is DoctorStatus.FAIL
    assert UNEVALUABLE_EVIDENCE_KEY not in findings[0].evidence
    monkeypatch.chdir(tree)
    assert dispatch.main(["policy-enforcers"]) == 2
    assert "[policy-enforcers] policy-section-missing: fail" in capsys.readouterr().out


def test_a_policy_heading_with_no_dash_bullet_is_one_fail(tmp_path: Path) -> None:
    tree = _tree(tmp_path, agents_text="# Guide\n\n## Policy\n\n* " + _BULLET_A + "\n* " + _BULLET_B + "\n")

    findings = policy_enforcers.gather(tree)

    assert [f.check for f in findings] == ["policy-section-missing"]
    assert findings[0].status is DoctorStatus.FAIL


def test_no_agents_md_is_one_cannot_evaluate_warn(tmp_path: Path) -> None:
    tree = tmp_path / "bare"
    tree.mkdir()

    findings = policy_enforcers.gather(tree)

    assert [f.check for f in findings] == ["policy-enforcers-unevaluable"]
    assert findings[0].status is DoctorStatus.WARN


def test_a_missing_map_fails_every_bullet(tmp_path: Path) -> None:
    tree = _tree(tmp_path)
    (tree / _MAP_REL).unlink()

    assert _checks(policy_enforcers.gather(tree)) == ["policy-bullet-without-row"] * 2


def test_a_map_that_does_not_parse_is_one_fail(tmp_path: Path) -> None:
    tree = _tree(tmp_path, map_text="[[policy]\nbullet = \n")

    assert _checks(policy_enforcers.gather(tree)) == ["policy-map-unreadable"]


def test_a_missing_roster_fails_each_hook_row_not_the_run(tmp_path: Path) -> None:
    tree = _tree(tmp_path)
    (tree / "docs" / "governance" / "guild-roster.json").unlink()

    assert _checks(policy_enforcers.gather(tree)) == ["policy-enforcer-missing"]
