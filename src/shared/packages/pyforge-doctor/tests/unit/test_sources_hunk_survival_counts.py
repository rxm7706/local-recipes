"""Doctor Story 78.2 (DOCTOR-CAP-102, amended 2026-11-30; rows DW-doctor-cursor-pilot-2026-11-30-2 and
DW-doctor-cursor-pilot-2026-11-30-3): hunk survival counts a repeated line, and fails closed in CI.

Row -2, the count rule. A hunk whose lines no longer read contiguous at head is undone when the 2026-11-29 rule says so
(none of its telling added lines is in the file and every telling removed line is), or when its lines are counted
against the fix commit's own post-image: each telling line it added occurs at head fewer times by at least its copies in
the hunk, each telling line it removed occurs at least its copies more, and either it removed a telling line or its own
pre-image (its context and removed lines, in order) reads contiguous at head again. So a revert of one site of a line
the file repeats is read, and a refactor that folds two added copies into one helper is not.

Doctor bug 77.3. A hunk may replace nothing but inert lines (an import's name, a bracket) with a line that says something:
a name kept under a ``# noqa`` until a later commit takes the import out. It is undone when the lines it replaced are back,
as any other hunk is, and not when both the old line and the new one are gone; a blank line is not asked back.

Row -3, ``--fail-unevaluable``. With the flag, which ``hunk-survival`` takes (and, since doctor Stories 84.3 and 84.4, ``ticket-trace`` and
``spec-lint``), the source's cannot-evaluate WARN and
the outer net's WARN for a gather that raised are one FAIL, check ``hunk-survival-unevaluable``, evidence
``unevaluable: true`` (a raised gather's ``exception`` kept); without it, both stay WARNs.

Two kinds of case. The row nodes (``test_row_*``) run the source as a subprocess through
``doctor_source_child.run_source_child``, which asserts first that the child did not crash (rulings D45, D49 and D54),
on a real git repository built under ``tmp_path``; every line and commit is dated before
``RESOLUTION_EVIDENCE_CUTOFF``, so Story 78.1's citation pass grandfathers them. The in-process cases call ``_undone``
directly. This module reads nothing of the repository it lives in, so it runs in the package half of the doctor suite.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest
from doctor_source_child import run_source_child

from pyforge.doctor.sources import hunk_survival, store

_DAY = "2026-11-20"
_ROW = "DW-p-1"
_SURVIVAL = "hunk-survival"
_UNEVALUABLE = "hunk-survival-unevaluable"
_FLAG = "--fail-unevaluable"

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


# Tracked paths are spelled as joins (steward's trigger-map scan reads a bare tracked-path literal as a read of the
# live tree, and this module reads none).
#: Doctor Story 83.7: the row's ledger is doctor's initiative ledger, where the store adapter puts it.
_LEDGER = store.deferred_work_ledger_rel("doctor")
_ENGINES = "/".join(("src", "app", "engines.py"))
_CLI = "/".join(("src", "app", "cli.py"))
_KEYS = "/".join(("src", "app", "keys.py"))
_JOURNAL_TESTS = "/".join(("tests", "test_journal.py"))


def _git(repo: Path, *args: str) -> str:
    stamp = f"{_DAY}T12:00:00+00:00"
    env = {**os.environ, "GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp}
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True, env=env).stdout


def _write(repo: Path, rel: str, text: str) -> None:
    path = repo.joinpath(*rel.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _ledger(location: str, resolution: str | None) -> str:
    status = "resolved" if resolution else "open"
    lines = ["# Deferred work", "", f"## {_ROW}: a finding", f"- location: `{location}`", f"  status: {status}"]
    if resolution:
        lines.append(f"  resolution: {resolution}")
    return "\n".join([*lines, ""])


class _Repo:
    """A fixture repository: ``origin/main`` at its seed, a branch on top, every commit dated before the cutoff."""

    def __init__(self, tmp_path: Path, location: str, text: str, *, origin_main: bool = True) -> None:
        self.path = tmp_path / "repo"
        self.path.mkdir(parents=True)
        self.location = location
        for args in (
            ("init", "-q", "--initial-branch=main"),
            ("config", "user.email", "doctor-test@example.com"),
            ("config", "user.name", "Doctor Test"),
            ("config", "commit.gpgsign", "false"),
            ("config", "core.hooksPath", "/dev/null"),
        ):
            _git(self.path, *args)
        self.base = self.commit("seed", text)
        if origin_main:
            _git(self.path, "update-ref", "refs/remotes/origin/main", self.base)
        _git(self.path, "checkout", "-q", "-b", "burn-down")

    def commit(self, message: str, text: str, *, resolution: str | None = None) -> str:
        _write(self.path, self.location, text)
        _write(self.path, _LEDGER, _ledger(self.location, resolution))
        _git(self.path, "add", "-A")
        _git(self.path, "commit", "-q", "--allow-empty", "-m", message)
        return _git(self.path, "rev-parse", "HEAD").strip()

    def fix(self, text: str) -> str:
        """The fix commit: ``text`` at the row's location, and the row resolved with a ``fixed:`` line."""
        return self.commit("fix the row", text, resolution=f"{_DAY} — fixed: `{self.location}`")

    def later(self, text: str) -> str:
        """A later commit on the branch that changes only the row's file (the row stays resolved)."""
        return self.commit("a later change", text, resolution=f"{_DAY} — fixed: `{self.location}`")


def _run(repo: Path, *args: str, expect: str | None = None) -> tuple[int, list[dict]]:
    """Run ``hunk-survival`` as a subprocess, through the crash guard, and return its exit code and JSON findings."""
    result = run_source_child(["-m", "pyforge.doctor.sources", "hunk-survival", *args, "--json"], repo, expect=expect)
    assert result.returncode in (0, 2), result.stdout[-2000:] + result.stderr[-2000:]
    return result.returncode, json.loads(result.stdout)


def _survival(repo: _Repo) -> tuple[int, list[dict]]:
    return _run(repo.path, "--base", repo.base, "--head", "HEAD")


def _failed(findings: list[dict], check: str = _SURVIVAL) -> dict[str, dict]:
    return {f["evidence"]["id"]: f for f in findings if f["check"] == check and f["status"] == "fail"}


def _ok(findings: list[dict], check: str = _SURVIVAL) -> list[dict]:
    return [f for f in findings if f["check"] == check and f["status"] == "ok"]


# ---------------------------------------------------------------------------------------------------------------
# Row -2's fixtures: a fix, then a later commit that reverts one site, deletes one line, folds two copies, or moves
# a test.
# ---------------------------------------------------------------------------------------------------------------

#: Three call sites hand-write the same argv; the fix replaces the first two with one constant, and the third keeps
#: the old line, so each line the fix adds and removes also occurs elsewhere in the file.
_ENGINES_BASE = '''"""engines."""


def first(here):
    """The first engine."""
    return compute(
        name="one",
        argv=["tool", "--version"],
        cwd=here,
    )


def second(there):
    """The second engine."""
    return compute(
        owner="two",
        argv=["tool", "--version"],
        cwd=there,
    )


def third(where):
    """The third engine."""
    return compute(
        label="three",
        argv=["tool", "--version"],
        cwd=where,
    )
'''
_ENGINES_FIX = (
    _ENGINES_BASE.replace('"""engines."""\n', '"""engines."""\n\nTOOL_VERSION_ARGV = ["tool", "--version"]\n')
    .replace('name="one",\n        argv=["tool", "--version"],', 'name="one",\n        argv=TOOL_VERSION_ARGV,')
    .replace('owner="two",\n        argv=["tool", "--version"],', 'owner="two",\n        argv=TOOL_VERSION_ARGV,')
)
#: The second site only, back to the hand-written argv (the audit's probe on `03a5cff7a6`'s `OsvEngine` site).
_ENGINES_ONE_SITE_REVERTED = _ENGINES_FIX.replace(
    'owner="two",\n        argv=TOOL_VERSION_ARGV,', 'owner="two",\n        argv=["tool", "--version"],'
)

#: The fix adds a keyword line to `scan` that `report` already carries; the later commit deletes it from `scan` only
#: (the audit's probe on `6469e67443`'s `cli.py:1857` line).
_CLI_BASE = '''"""cli."""


def report(config):
    return render(
        title=config.title,
        warn_as_error=config.warn_as_error,
        footer=config.footer,
    )


def scan(config, args):
    """Run the scan."""
    return render_scan(
        warn_only=args.warn_only,
        downgraded=args.downgraded,
        actuation=args.actuation,
        advisory=args.advisory,
    )
'''
_CLI_FIX = _CLI_BASE.replace(
    "        downgraded=args.downgraded,\n",
    "        downgraded=args.downgraded,\n        warn_as_error=config.warn_as_error,\n",
)

#: The fix adds one timeout line to each of two calls; the later refactor folds both calls into one helper that
#: keeps the line once (steward's `d093c2cb8f`, which folded two `keys.py` sites into `_age_to`).
_KEYS_BASE = '''"""keys."""

_AGE_TIMEOUT_S = 30


def unwrap(key_one):
    out = run(
        ["age", "-d"],
        input=key_one,
        check=True,
    )
    return out.stdout


def wrap(key_two):
    out = run(
        ["age", "-e"],
        input=key_two,
        check=True,
    )
    return out.stdout
'''
_KEYS_FIX = _KEYS_BASE.replace(
    "        input=key_one,\n", "        input=key_one,\n        timeout=_AGE_TIMEOUT_S,\n"
).replace("        input=key_two,\n", "        input=key_two,\n        timeout=_AGE_TIMEOUT_S,\n")
_KEYS_FOLDED = '''"""keys."""

_AGE_TIMEOUT_S = 30


def _age_to(argv, data):
    return run(
        argv,
        input=data,
        timeout=_AGE_TIMEOUT_S,
        check=True,
    )


def unwrap(key_one):
    out = _age_to(["age", "-d"], key_one)
    return out.stdout


def wrap(key_two):
    out = _age_to(["age", "-e"], key_two)
    return out.stdout
'''

#: The fix adds a test whose first body line two other tests also hold; the later commit removes it at its site and
#: adds a parametrized test at the end of the file that shares none of its lines (marshal's `DW-FU-3-2-9`).
_JOURNAL_BASE = '''"""journal tests."""

from journal import Journal


def test_fold_keeps_a_finite_value(tmp_path):
    journal = Journal(tmp_path)
    journal.append({"x": 1.0})
    assert journal.fold().quarantined == 0


def test_fold_keeps_the_order(tmp_path):
    journal = Journal(tmp_path)
    journal.append({"x": 2.0})
    assert journal.fold().order == [2.0]
'''
_JOURNAL_FIX = _JOURNAL_BASE.replace(
    "\n\ndef test_fold_keeps_the_order",
    "\n\ndef test_fold_quarantines_infinity(tmp_path):\n    journal = Journal(tmp_path)\n"
    '    journal.append({"x": float("inf")})\n    assert journal.fold().quarantined == 1\n'
    "\n\ndef test_fold_keeps_the_order",
)
_JOURNAL_REBUILT = (
    _JOURNAL_BASE + '\n\n@pytest.mark.parametrize("constant", ["Infinity", "-Infinity", "NaN"])\n'
    "def test_fold_quarantines_a_nonfinite_json_constant(tmp_path, constant):\n"
    "    store = Journal(tmp_path)\n"
    "    store.append_raw(f'{{\"x\": {constant}}}')\n"
    "    assert store.fold().quarantined == 1\n"
)


def test_the_fixtures_change_what_they_say() -> None:
    assert _ENGINES_FIX.count("argv=TOOL_VERSION_ARGV,") == 2
    assert _ENGINES_ONE_SITE_REVERTED.count("argv=TOOL_VERSION_ARGV,") == 1
    assert _CLI_FIX.count("warn_as_error=config.warn_as_error,") == 2
    assert _KEYS_FIX.count("timeout=_AGE_TIMEOUT_S,") == 2
    assert _KEYS_FOLDED.count("timeout=_AGE_TIMEOUT_S,") == 1
    assert "test_fold_quarantines_infinity" in _JOURNAL_FIX
    assert "journal = Journal(tmp_path)" in _JOURNAL_REBUILT


# ---------------------------------------------------------------------------------------------------------------
# Row -2's nodes: the source as a subprocess, judged on its exit code and JSON.
# ---------------------------------------------------------------------------------------------------------------


#: Bug 77.3: the fix stops calling a reader and marks the import it no longer uses; the lines between keep the two hunks
#: apart.
_GATE_NAME = "    is_result_file,\n"
_GATE_MARKED = "    is_result_file,  # noqa: F401 -- unused; a later commit takes it out\n"
_GATE_BASE = f'''"""gate."""
from files import (
    has_result,
{_GATE_NAME}    parse_reason,
)

ONE = 1
TWO = 2
THREE = 3
FOUR = 4


def reason(path, text):
    return parse_reason(text) if is_result_file(path) else None
'''
_GATE_FIX = _GATE_BASE.replace(_GATE_NAME, _GATE_MARKED).replace(
    "if is_result_file(path) else", "if path is not None else"
)


def test_row_a_revert_of_one_site_of_a_repeated_line_is_undone(tmp_path: Path) -> None:
    repo = _Repo(tmp_path, _ENGINES, _ENGINES_BASE)
    fix = repo.fix(_ENGINES_FIX)
    repo.later(_ENGINES_ONE_SITE_REVERTED)

    code, findings = _survival(repo)

    assert code == 2, findings
    failed = _failed(findings)
    assert set(failed) == {_ROW}, findings
    assert failed[_ROW]["evidence"]["commit"] == fix
    assert failed[_ROW]["evidence"]["files"] == [_ENGINES]


def test_row_a_repeated_line_deleted_at_its_own_site_is_undone(tmp_path: Path) -> None:
    repo = _Repo(tmp_path, _CLI, _CLI_BASE)
    fix = repo.fix(_CLI_FIX)
    repo.later(_CLI_BASE)

    code, findings = _survival(repo)

    assert code == 2, findings
    failed = _failed(findings)
    assert set(failed) == {_ROW}, findings
    assert failed[_ROW]["evidence"]["commit"] == fix
    assert failed[_ROW]["evidence"]["files"] == [_CLI]


def test_row_two_added_copies_folded_into_one_helper_stand(tmp_path: Path) -> None:
    repo = _Repo(tmp_path, _KEYS, _KEYS_BASE)
    repo.fix(_KEYS_FIX)
    repo.later(_KEYS_FOLDED)

    code, findings = _survival(repo)

    assert code == 0, findings
    assert not _failed(findings), findings
    assert [f["evidence"]["judged"] for f in _ok(findings)] == [1], findings


def test_row_a_test_removed_at_its_site_and_rebuilt_elsewhere_is_undone(tmp_path: Path) -> None:
    repo = _Repo(tmp_path, _JOURNAL_TESTS, _JOURNAL_BASE)
    fix = repo.fix(_JOURNAL_FIX)
    repo.later(_JOURNAL_REBUILT)

    code, findings = _survival(repo)

    assert code == 2, findings
    failed = _failed(findings)
    assert set(failed) == {_ROW}, findings
    assert failed[_ROW]["evidence"]["commit"] == fix
    assert not _failed(findings, "hunk-survival-scope"), findings


def test_row_an_unreverted_fix_of_a_repeated_line_stands(tmp_path: Path) -> None:
    repo = _Repo(tmp_path, _ENGINES, _ENGINES_BASE)
    repo.fix(_ENGINES_FIX)
    repo.later(_ENGINES_FIX + '\n\ndef fourth():\n    """The fourth engine."""\n    return None\n')

    code, findings = _survival(repo)

    assert code == 0, findings
    assert not _failed(findings), findings
    assert [f["evidence"]["judged"] for f in _ok(findings)] == [1], findings


def test_row_a_marked_import_taken_out_later_leaves_the_fix_standing(tmp_path: Path) -> None:
    # Bug 77.3: the fix stops using a name and marks its import; a later commit takes the import out.
    repo = _Repo(tmp_path, _KEYS, _GATE_BASE)
    repo.fix(_GATE_FIX)
    repo.later(_GATE_FIX.replace(_GATE_MARKED, ""))

    code, findings = _survival(repo)

    assert code == 0, findings
    assert not _failed(findings), findings
    assert [f["evidence"]["judged"] for f in _ok(findings)] == [1], findings


def test_row_a_marked_import_whose_mark_is_taken_off_is_undone(tmp_path: Path) -> None:
    repo = _Repo(tmp_path, _KEYS, _GATE_BASE)
    fix = repo.fix(_GATE_FIX)
    repo.later(_GATE_FIX.replace(_GATE_MARKED, _GATE_NAME))

    code, findings = _survival(repo)

    assert code == 2, findings
    assert _failed(findings)[_ROW]["evidence"]["commit"] == fix


# ---------------------------------------------------------------------------------------------------------------
# Row -3's nodes: --fail-unevaluable.
# ---------------------------------------------------------------------------------------------------------------


def _only(findings: list[dict]) -> dict:
    assert len(findings) == 1, findings
    return findings[0]


def test_row_fail_unevaluable_fails_an_unresolvable_base(tmp_path: Path) -> None:
    repo = _Repo(tmp_path, _CLI, _CLI_BASE)

    code, findings = _run(repo.path, "--base", "refs/heads/no-such-ref", _FLAG)
    bare_code, bare = _run(repo.path, "--base", "refs/heads/no-such-ref")

    failed = _only(findings)
    assert (code, failed["check"], failed["status"]) == (2, _UNEVALUABLE, "fail"), findings
    assert failed["evidence"]["unevaluable"] is True
    assert failed["evidence"]["base"] == "no-such-ref"  # the ref as refs.display_ref shows it
    warned = _only(bare)
    assert (bare_code, warned["check"], warned["status"]) == (0, _UNEVALUABLE, "warn"), bare
    assert warned["evidence"] == failed["evidence"]


def test_row_fail_unevaluable_fails_the_blocking_steps_command_without_origin_main(tmp_path: Path) -> None:
    # The blocking Detectors step passes neither --base nor --head: the default base is refs/remotes/origin/main.
    repo = _Repo(tmp_path, _CLI, _CLI_BASE, origin_main=False)

    code, findings = _run(repo.path, _FLAG)
    bare_code, bare = _run(repo.path)

    failed = _only(findings)
    assert (code, failed["check"], failed["status"]) == (2, _UNEVALUABLE, "fail"), findings
    assert failed["evidence"]["unevaluable"] is True
    warned = _only(bare)
    assert (bare_code, warned["check"], warned["status"]) == (0, _UNEVALUABLE, "warn"), bare


#: The child for a gather that raises: it patches the inner gather, which exists without the fix (read first, so a
#: missing name crashes; never a patch that creates it), to raise the sentinel, then exits through the dispatcher.
_RAISING_CHILD = """
import sys
from pyforge.doctor.sources import hunk_survival
from pyforge.doctor.sources.__main__ import main

assert callable(hunk_survival._gather)


def _raise(*args, **kwargs):
    raise RuntimeError(sys.argv[1])


hunk_survival._gather = _raise
sys.exit(main(sys.argv[2:]))
"""


def test_row_fail_unevaluable_fails_a_gather_that_raises(tmp_path: Path) -> None:
    sentinel = "doctor 78.2 sentinel: the inner gather raised"
    expect = f"RuntimeError: {sentinel}"

    flagged = run_source_child(["-c", _RAISING_CHILD, sentinel, "hunk-survival", _FLAG, "--json"], tmp_path, expect)
    bare = run_source_child(["-c", _RAISING_CHILD, sentinel, "hunk-survival", "--json"], tmp_path, expect)

    failed = _only(json.loads(flagged.stdout))
    assert (flagged.returncode, failed["check"], failed["status"]) == (2, _UNEVALUABLE, "fail"), flagged.stdout
    assert failed["evidence"] == {"exception": "RuntimeError", "unevaluable": True}
    assert sentinel in failed["message"]
    warned = _only(json.loads(bare.stdout))
    assert (bare.returncode, warned["check"], warned["status"]) == (0, _SURVIVAL, "warn"), bare.stdout
    assert warned["evidence"] == {"exception": "RuntimeError"}


def test_row_fail_unevaluable_is_refused_for_another_source(tmp_path: Path) -> None:
    repo = _Repo(tmp_path, _CLI, _CLI_BASE)

    result = run_source_child(["-m", "pyforge.doctor.sources", "ledger-regression", _FLAG, "--json"], repo.path)

    assert result.returncode == 2, result.stdout[-2000:] + result.stderr[-2000:]
    assert not result.stdout.strip(), result.stdout[-2000:]
    assert (
        f"argument {_FLAG}: only valid for 'hunk-survival', 'ticket-trace', 'spec-lint', 'id-mint-collision', got 'ledger-regression'"
        in result.stderr
    ), result.stderr


# ---------------------------------------------------------------------------------------------------------------
# The in-process cases: `_undone` on a hunk built by hand.
# ---------------------------------------------------------------------------------------------------------------


def _hunk(found: list[str], left: list[str], removed: list[str], added: list[str]) -> hunk_survival._Hunk:
    return hunk_survival._Hunk(found=found, left=left, removed=removed, added=added)


def _undone(head: list[str], hunk: hunk_survival._Hunk, post: list[str]) -> bool:
    return hunk_survival._undone(head, {line.strip() for line in head}, hunk, post)


def test_a_hunk_that_added_two_copies_stands_while_one_copy_is_left() -> None:
    # Review M1 (78.2): the site reads as it did before the fix, so the guard passes, and one of the two copies the
    # hunk added lives on elsewhere: the count dropped by one, fewer than the hunk's two copies, so the hunk stands.
    added = ["    total += weight_of(item)", "    total += weight_of(item)"]
    hunk = _hunk(["def f():", "    return total"], ["def f():", *added, "    return total"], [], added)
    post = ["def f():", *added, "    return total"]
    one_left_elsewhere = ["def f():", "    return total", "", "def g():", added[0], "    return total"]

    assert not _undone(one_left_elsewhere, hunk, post)
    assert _undone(["def f():", "    return total"], hunk, post)


def test_a_refined_fix_whose_old_line_returns_elsewhere_stands() -> None:
    # Review M1 (78.2): the fix's added line still stands as often as the fix left it, so its count did not drop,
    # though the fix's site was edited and the line it replaced came back in another call.
    removed, added = ["    argv=['tool', '--version'],"], ["    argv=TOOL_ARGV,"]
    hunk = _hunk(["call(", *removed, ")"], ["call(", *added, ")"], removed, added)
    post = ["call(", *added, ")"]
    refined = ["call(", *added, "    timeout=5,", ")", "other(", *removed, ")"]

    assert not _undone(refined, hunk, post)


def test_the_membership_rule_is_the_floor() -> None:
    # Every added line is gone and the hunk removed nothing, so the 2026-11-29 rule reads undone, though the pre-image
    # does not read contiguous at head (the count rule's guard on a pure addition would not).
    added = ["    check_the_flag(config)"]
    hunk = _hunk(["def f(config):", "    return config"], ["def f(config):", *added, "    return config"], [], added)
    post = ["def f(config):", *added, "    return config"]
    head = ["def f(config):", "    log(config)", "    return config"]

    assert _undone(head, hunk, post)


def test_a_line_the_fix_removed_must_come_back_by_its_copies() -> None:
    removed, added = ["    argv=['tool', '--version'],"], ["    argv=TOOL_ARGV,"]
    hunk = _hunk(["call(", *removed, ")"], ["call(", *added, ")"], removed, added)
    post = ["call(", *added, ")", "other(", *removed, ")", "more(", *added, ")"]
    # The fix's site is rewritten, its added line is gone there, but the removed line did not come back.
    rewritten = ["call(", "    argv=build_argv(),", ")", "other(", *removed, ")", "more(", *added, ")"]
    reverted = ["call(", *removed, ")", "other(", *removed, ")", "more(", *added, ")"]

    assert not _undone(rewritten, hunk, post)
    assert _undone(reverted, hunk, post)


@pytest.mark.parametrize(
    ("replaced", "head", "undone"),
    [
        (["    gate,"], ["from m import (", ")"], False),
        (["    gate,"], ["from m import (", "    gate,", ")"], True),
        (["    gate,", ""], ["from m import (", "    gate,", ")"], True),
        (["    gate,", "    other,"], ["from m import (", "    other,", ")"], False),
        ([], ["from m import (", ")"], True),
        ([""], ["from m import (", ")"], True),
        (["    pass"], ["from m import (", ")"], False),
    ],
    ids=[
        "both-gone",
        "back",
        "back-with-a-blank",
        "one-of-two-back",
        "pure-addition",
        "a-blank-replaced",
        "a-short-line-gone",
    ],
)
def test_a_hunk_that_replaced_inert_lines_is_undone_when_they_are_back(replaced, head, undone) -> None:
    added = ["    gate,  # noqa: F401 -- unused"]
    hunk = _hunk(["from m import (", *replaced, ")"], ["from m import (", *added, ")"], replaced, added)

    assert _undone(head, hunk, ["from m import (", *added, ")"]) is undone


def test_a_telling_line_back_is_enough_whatever_inert_line_stood_beside_it() -> None:
    # The old call also stands in `g`, so the count rule stays silent and the membership rule alone decides.
    replaced, added = ["    gate,", "    check(gate)"], ["    open_gate()"]
    elsewhere = ["def g():", "    check(gate)"]
    hunk = _hunk(["(", *replaced, ")"], ["(", *added, ")"], replaced, added)

    assert _undone(["(", ")", *elsewhere], hunk, ["(", *added, ")", *elsewhere])
