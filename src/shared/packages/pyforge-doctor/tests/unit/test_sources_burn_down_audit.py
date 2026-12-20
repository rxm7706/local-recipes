"""Doctor Story 78.3 (DOCTOR-CAP-103; row DW-doctor-cursor-pilot-2026-11-30-4): a burn-down story cannot
read ``done`` with an empty audit.

``burn-down-audit`` reads every plan and story file of the planning store (doctor Story 83.6: through the store
adapter, ``store.ticket_files``; before the move, every tracked story spec). A spec whose frontmatter ``context:`` lists
``docs/how-to/run-a-deferral-burn-down.md`` is a burn-down story; when its ``status:`` reads ``done``, its ``## Audit``
section must hold a Markdown table with at least one data row whose every cell is filled (a cell holding only ``-``,
``—``, ``TBD`` or ``TODO`` is empty), or it is one FAIL ``burn-down-audit`` naming the spec, its status and what is
missing. A spec whose frontmatter cannot be read but whose text names the page is a FAIL too. No plan or story file is
one ``burn-down-audit-unevaluable`` WARN, and so is a tree with no planning store. The OK finding counts the specs
read, the burn-down stories and those judged.

Two kinds of case. The row nodes (``test_row_*``) run the source as a subprocess through
``doctor_source_child.run_source_child``, which asserts first that the child did not crash (rulings D45, D49 and D54),
on a program store the testing kit's builder writes under ``tmp_path`` (one plan per spec a test names; the test then
writes the plan's text, since the kit writes only frontmatter that parses). The in-process cases call the module's
helpers. This module reads nothing of the repository it lives in, so it runs in the package half of the doctor suite.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from doctor_source_child import run_source_child
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY
from pyforge.doctor.sources import burn_down_audit

_CHECK = "burn-down-audit"
_UNEVALUABLE = "burn-down-audit-unevaluable"
_PAGE = "/".join(("docs", "how-to", "run-a-deferral-burn-down.md"))

# `cli_bridge.run_git` reads os.environ at call time, so an inherited GIT_DIR must not decide what a gather sees.
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


@pytest.fixture(autouse=True)
def _isolate_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


#: The plan each spec name of the last ``_tree`` was written to, relative to the tree's root.
_PATHS: dict[str, str] = {}

_COMPLETE = "| Failure class | Gate | Verdict | Evidence |\n|---|---|---|---|\n| Same-session review | none | Missed | a fresh session audited the diff |\n"
_HEADER_ONLY = "| Failure class | Gate | Verdict | Evidence |\n|---|---|---|---|\n"
_SHORT_ROW = "| Failure class | Gate | Verdict | Evidence |\n|---|---|---|---|\n| Same-session review |\n"
_SEPARATOR_TWICE = "| Failure class | Gate | Verdict | Evidence |\n|---|---|---|---|\n|---|:---|---:|---|\n"
_PLACEHOLDERS = "| Failure class | Gate | Verdict | Evidence |\n|---|---|---|---|\n| Same-session review | — | TBD | - |\n| Scope creep | TODO |  | — |\n"


def _spec(
    status: str, *, context: bool = True, surface: bool = False, audit: str | None = None, page: str = _PAGE
) -> str:
    """A story spec: its frontmatter (``page`` the ``context:`` entry), an Intent section, an optional ``## Audit``
    section, a Spec Change Log."""
    front = ["---", "title: 'n.m: a story'", f"status: '{status}'"]
    if surface:
        front += ["surface:", f"  - '{_PAGE}'"]
    front += ["context:", "  - docs/dreams/pyforge-doctor.md"]
    if context:
        front.append(f"  - {page}")
    body = ["---", "", "## Intent", "", "The story closes rows.", ""]
    if audit is not None:
        body += ["## Audit", "", "*Written by the independent audit session.*", "", audit.rstrip("\n"), ""]
    body += ["## Spec Change Log", "", "- 2026-12-02: built.", ""]
    return "\n".join(front + body)


def _tree(tmp_path: Path, specs: dict[str, str | bytes]) -> Path:
    """A program store whose one initiative holds one plan per name in ``specs``, each holding that text."""
    root = tmp_path / "tree"
    entries = tuple(kit.Entry(id=number, title=name, plan=kit.Plan()) for number, name in enumerate(specs, start=1))
    built = kit.build_store(
        root, (kit.Initiative(name="doctor", epics=(kit.Epic(id=1, title="Burn-down fixture", entries=entries),)),)
    )
    _PATHS.clear()
    for number, (name, text) in enumerate(specs.items(), start=1):
        path = built.plans[f"doctor:1.{number}"]
        if isinstance(text, bytes):
            path.write_bytes(text)
        else:
            path.write_text(text, encoding="utf-8")
        _PATHS[name] = path.relative_to(root).as_posix()
    return root


def _run(root: Path) -> tuple[int, list[dict]]:
    """Run ``burn-down-audit`` as a subprocess, through the crash guard; its exit code and JSON findings."""
    result = run_source_child(["-m", "pyforge.doctor.sources", "burn-down-audit", "--json"], root)
    assert result.returncode in (0, 2), result.stdout[-2000:] + result.stderr[-2000:]
    return result.returncode, json.loads(result.stdout)


def _failed(findings: list[dict]) -> dict[str, dict]:
    return {f["evidence"]["path"]: f for f in findings if f["check"] == _CHECK and f["status"] == "fail"}


def _rel(name: str) -> str:
    return _PATHS[name]


# ---------------------------------------------------------------------------------------------------------------
# The row nodes: the source as a subprocess, judged on its exit code and JSON.
# ---------------------------------------------------------------------------------------------------------------


def test_row_a_done_burn_down_story_with_no_audit_section_fails(tmp_path: Path) -> None:
    specs = {
        "1-none": _spec("done"),
        # 78.3 review, L1: the status read case-folded, a context: entry without its ./ or #fragment.
        "1-capital": _spec("Done"),
        "1-dotted": _spec("done", page=f"./{_PAGE}#7-review-in-a-fresh-session"),
    }

    code, findings = _run(_tree(tmp_path, specs))

    assert code == 2, findings
    failed = _failed(findings)
    assert set(failed) == {_rel("1-none"), _rel("1-capital"), _rel("1-dotted")}, findings
    for name in ("1-none", "1-capital", "1-dotted"):
        assert failed[_rel(name)]["evidence"]["missing"] == "no section", failed[_rel(name)]
        assert failed[_rel(name)]["evidence"]["status"] == "done", failed[_rel(name)]


def test_row_a_done_burn_down_story_whose_audit_table_has_no_complete_row_fails(tmp_path: Path) -> None:
    specs = {
        "2-header": _spec("done", audit=_HEADER_ONLY),
        "3-placeholders": _spec("done", audit=_PLACEHOLDERS),
        "4-prose": _spec("done", audit="The audit ran and found nothing.\n"),
        # 78.3 review, M1: a row shorter than its header; L2: a second separator row.
        "4-short": _spec("done", audit=_SHORT_ROW),
        "4-separators": _spec("done", audit=_SEPARATOR_TWICE),
    }

    code, findings = _run(_tree(tmp_path, specs))

    assert code == 2, findings
    failed = _failed(findings)
    assert set(failed) == {_rel(n) for n in ("2-header", "3-placeholders", "4-prose", "4-short", "4-separators")}, (
        findings
    )
    assert failed[_rel("4-short")]["evidence"]["missing"] == "no complete row"
    assert failed[_rel("4-separators")]["evidence"]["missing"] == "no complete row"
    assert failed[_rel("2-header")]["evidence"]["missing"] == "no complete row"
    assert failed[_rel("3-placeholders")]["evidence"]["missing"] == "no complete row"
    assert failed[_rel("4-prose")]["evidence"]["missing"] == "no table"
    assert "no complete row" in failed[_rel("2-header")]["message"]
    assert _rel("2-header") in failed[_rel("2-header")]["message"]


def test_row_a_burn_down_spec_whose_frontmatter_cannot_be_read_fails(tmp_path: Path) -> None:
    unreadable = f"---\ntitle: 'n.m: a story\nstatus: done\n---\n\n## Intent\n\nThis run follows `{_PAGE}`.\n"
    unclosed = f"---\ntitle: 'n.m: a story'\nstatus: 'done'\n\n## Intent\n\nThis run follows `{_PAGE}`.\n"
    unrelated = "---\ntitle: 'n.m: a story\nstatus: done\n---\n\n## Intent\n\nNo burn-down here.\n"

    # 78.3 review, M2: a byte-order mark or blank lines before the fence; a stray cp1252 byte, with and without the
    # how-to named. (Doctor Story 83.6: the v6 case of a tracked spec the checkout lost has no v7 form; the store is
    # its folder, so a plan that is not there is an entry with no plan.)
    latin1 = _spec("done").encode() + b"\nA \x93quoted\x94 note.\n"
    specs: dict[str, str | bytes] = {
        "5-broken": unreadable,
        "6-unclosed": unclosed,
        "7-unrelated": unrelated,
        "8-bom": "\ufeff" + _spec("done"),
        "8-blank": "\n\n" + _spec("done"),
        "9-latin1": latin1,
        "9-latin1-unrelated": b"---\ntitle: 'x'\n---\n\nA \x93quoted\x94 note.\n",
    }
    tree = _tree(tmp_path, specs)

    code, findings = _run(tree)

    assert code == 2, findings
    failed = _failed(findings)
    assert set(failed) == {_rel(n) for n in ("5-broken", "6-unclosed", "8-bom", "8-blank", "9-latin1")}, findings
    assert failed[_rel("5-broken")]["evidence"]["missing"] == "unreadable frontmatter"
    assert failed[_rel("8-bom")]["evidence"]["missing"] == "no section"
    assert failed[_rel("8-blank")]["evidence"]["missing"] == "no section"
    assert failed[_rel("9-latin1")]["evidence"]["missing"] == "unreadable text", failed[_rel("9-latin1")]
    assert "cannot be read as UTF-8 text" in failed[_rel("9-latin1")]["message"], failed[_rel("9-latin1")]


def test_row_a_complete_audit_and_the_stories_it_does_not_judge_pass(tmp_path: Path) -> None:
    specs = {
        "8-complete": _spec("done", audit=_COMPLETE),
        "9-in-review": _spec("in-review"),
        "10-surface-only": _spec("done", context=False, surface=True),
        "11-body-only": _spec("done", context=False) + f"\nThe how-to `{_PAGE}` is named in the body only.\n",
    }

    code, findings = _run(_tree(tmp_path, specs))

    assert code == 0, findings
    assert not _failed(findings), findings
    (ok,) = [f for f in findings if f["check"] == _CHECK and f["status"] == "ok"]
    assert (ok["evidence"]["specs"], ok["evidence"]["burn_down"], ok["evidence"]["judged"]) == (4, 2, 1), ok


def test_row_a_store_with_no_plan_or_story_file_is_unevaluable(tmp_path: Path) -> None:
    code, findings = _run(_tree(tmp_path, {}))

    assert code == 0, findings
    assert [(f["check"], f["status"], f["evidence"].get("unevaluable")) for f in findings] == [
        (_UNEVALUABLE, "warn", True)
    ], findings


# ---------------------------------------------------------------------------------------------------------------
# The in-process cases: the module's helpers.
# ---------------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("context", "expected"),
    [
        ([_PAGE], True),
        (["docs/dreams/pyforge-doctor.md", f"  {_PAGE}  "], True),
        (_PAGE, True),
        (["docs/how-to/run-and-understand-detectors.md"], False),
        (None, False),
        ([], False),
    ],
)
def test_a_spec_is_a_burn_down_story_when_its_context_lists_the_page(context: object, expected: bool) -> None:
    assert burn_down_audit._is_burn_down({"context": context}) is expected


def test_the_audit_section_runs_from_its_heading_to_the_next_level_two_heading() -> None:
    text = (
        "## Intent\n\nx\n\n## Audit\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n### Notes\n\ny\n\n## Spec Change Log\n\nz\n"
    )

    section = burn_down_audit._audit_section(text)

    assert section is not None
    assert "| 1 | 2 |" in section and "### Notes" in section and "Spec Change Log" not in section
    assert burn_down_audit._audit_section("## Intent\n\n## Auditing notes\n") is None


@pytest.mark.parametrize(
    ("section", "missing"),
    [
        (_COMPLETE, None),
        (_HEADER_ONLY, "no complete row"),
        (_PLACEHOLDERS, "no complete row"),
        ("prose only\n", "no table"),
        ("| a \\| b | c |\n|:---|---:|\n| x \\| y | z |\n", None),
        ("| a | b |\n| x | y |\n", "no table"),
        (_SHORT_ROW, "no complete row"),
        (_SEPARATOR_TWICE, "no complete row"),
        ("| a | b |\n|---|\n| x | y |\n", "no table"),
        ("| a | b |\n|---|---|\n| x | y | extra |\n", None),
    ],
)
def test_an_audit_section_needs_a_table_with_one_complete_row(section: str, missing: str | None) -> None:
    assert burn_down_audit._audit_missing(f"## Audit\n\n{section}\n## Next\n") == missing


def test_an_absent_audit_section_reads_as_no_section() -> None:
    assert burn_down_audit._audit_missing("## Intent\n\nx\n") == "no section"


@pytest.mark.parametrize("cell", ["", "  ", "-", "—", "TBD", "TODO", "tbd"])
def test_a_placeholder_cell_is_empty(cell: str) -> None:
    assert burn_down_audit._cell_empty(cell)


def test_a_filled_cell_is_not_empty() -> None:
    assert not burn_down_audit._cell_empty("Missed (no gate)")


def test_the_subject_is_every_plan_and_story_file_of_the_store(tmp_path: Path) -> None:
    """Doctor Story 83.6: every plan and story file the store adapter lists, and nothing else under the initiative."""
    root = tmp_path / "tree"
    entries = (
        kit.Entry(id=1, title="Done", plan=kit.Plan(status="done")),
        kit.Entry(id=2, title="Unstarted", story={"difficulty": "low"}),
        kit.Entry(id=3, title="Not started", plan=None),
    )
    built = kit.build_store(
        root,
        (
            kit.Initiative(
                name="doctor", epics=(kit.Epic(id=1, title="E", entries=entries),), files={"x/spec-1-1-a.md": "x"}
            ),
        ),
    )
    expected = sorted(
        (
            built.plans["doctor:1.1"].relative_to(root).as_posix(),
            built.story_files["doctor:1.2"].relative_to(root).as_posix(),
        )
    )

    assert burn_down_audit._story_specs(root) == (tuple(expected), ())


def test_a_tree_with_no_planning_store_is_one_unevaluable_warn(tmp_path: Path) -> None:
    """Doctor Story 83.6: a tree the adapter cannot list is unevaluable, never a pass over nothing."""
    specs, unlisted = burn_down_audit._story_specs(tmp_path)
    assert specs == ()
    assert len(unlisted) == 1

    (finding,) = burn_down_audit.gather(tmp_path)
    assert (finding.check, finding.status.value) == (_UNEVALUABLE, "warn")
    assert finding.evidence[UNEVALUABLE_EVIDENCE_KEY] is True
    assert finding.evidence["reason"] == unlisted[0]  # the store's own reason, not the generic no-file WARN


def test_an_initiative_the_adapter_cannot_list_is_unevaluable_beside_the_others(tmp_path: Path) -> None:
    root = tmp_path / "tree"
    built = kit.build_store(
        root,
        (
            kit.Initiative(
                name="doctor",
                epics=(kit.Epic(id=1, title="E", entries=(kit.Entry(id=1, title="A", plan=kit.Plan()),)),),
            ),
            kit.Initiative(name="marshal", epics=(kit.Epic(id=1, title="E", entries=()),)),
        ),
    )
    built.plans["doctor:1.1"].write_text(_spec("done", audit=_COMPLETE), encoding="utf-8")
    (built.initiatives["marshal"] / "tickets" / "tickets.toml").write_text("[[epic]\n", encoding="utf-8")

    findings = burn_down_audit.gather(root)

    assert sorted((f.check, f.status.value) for f in findings) == [(_CHECK, "ok"), (_UNEVALUABLE, "warn")], findings

    # Beside a FAIL too: the initiative that cannot be listed is never hidden by a finding on a file that could be.
    built.plans["doctor:1.1"].write_text(_spec("done", audit=_HEADER_ONLY), encoding="utf-8")

    findings = burn_down_audit.gather(root)

    assert sorted((f.check, f.status.value) for f in findings) == [(_CHECK, "fail"), (_UNEVALUABLE, "warn")], findings


def test_gather_reports_the_counts_in_process(tmp_path: Path) -> None:
    findings = burn_down_audit.gather(_tree(tmp_path, {"1-complete": _spec("done", audit=_COMPLETE)}))

    assert [(f.check, f.status.value, f.evidence["judged"]) for f in findings] == [(_CHECK, "ok", 1)]


def test_gather_folds_a_raised_inner_gather_into_one_warn(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def _raise(*_args: object) -> tuple[()]:
        raise RuntimeError("the inner gather raised")

    monkeypatch.setattr(burn_down_audit, "_gather", _raise)

    (finding,) = burn_down_audit.gather(tmp_path)
    assert (finding.check, finding.status.value, finding.evidence) == (_CHECK, "warn", {"exception": "RuntimeError"})


def test_gather_fails_closed_on_a_spec_it_cannot_read_in_process(tmp_path: Path) -> None:
    specs: dict[str, str | bytes] = {
        "1-bom": "\ufeff" + _spec("Done"),
        "2-latin1": _spec("done").encode() + b"\nA \x93quoted\x94 note.\n",
        "3-latin1-unrelated": b"---\ntitle: 'x'\n---\n\nA \x93quoted\x94 note.\n",
        "5-short": _spec("done", page=f"./{_PAGE}", audit=_SHORT_ROW),
    }
    tree = _tree(tmp_path, specs)

    findings = burn_down_audit.gather(tree)

    missing = {f.evidence["path"]: f.evidence["missing"] for f in findings if f.status.value == "fail"}
    assert missing == {
        _rel("1-bom"): "no section",
        _rel("2-latin1"): "unreadable text",
        _rel("5-short"): "no complete row",
    }, findings
