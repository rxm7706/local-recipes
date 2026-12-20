"""A landing's finalize marks the ticket's plan ``done`` on ``origin/main`` and writes no feed or ledger (marshal
Story 139.6, MARSHL-CAP-229, MARSHL-CAP-244 and MARSHL-CAP-277).

End to end on a scratch repository: a kit-built store with the ticket tree's own script (installed from this checkout,
so the module is ``live_tree``), a bare remote, and the landing's merge already on the remote's ``main``.
``finalize_dispatch_land`` runs in-process with its repository root pointed at the scratch clone, which has no
Tier-3 folder.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from _landing_store_support import git, scratch_landing, tip
from pyforge.core import planning_store, ticket_tree
from pyforge.core.process import ProcessResult

from pyforge.marshal.core.promotion import read_spec_status
from pyforge.marshal.dispatch_land import PLAN_MARK_FAILED_CODE
from pyforge.marshal.dispatch_land_finalize import __main__ as finalize

pytestmark = pytest.mark.live_tree

SLUG = "pyforge-marshal"


def _checkout_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "_bmad").is_dir():
            return candidate
    raise AssertionError("could not locate the checkout root (pixi.toml + _bmad)")


class _CleanIntake:
    def run(self, argv, **kwargs):
        return ProcessResult(returncode=0, stdout="", stderr="")


def _merged(tmp_path: Path, statuses: list[str | None]) -> tuple[Path, Path]:
    """The landing's merge of a story branch, pushed onto the remote's ``main``; the clone is the primary, clean."""
    remote, clone = scratch_landing(tmp_path, statuses, script_from=_checkout_root())
    git(clone, "checkout", "-q", "-b", "pyforge-marshal/1.1")
    (clone / "src").mkdir()
    (clone / "src" / "feature.py").write_text("FEATURE = 1\n", encoding="utf-8")
    git(clone, "add", "-A")
    git(clone, "commit", "-qm", "the story's work")
    git(clone, "checkout", "-q", "main")
    git(clone, "merge", "-q", "--no-ff", "-m", "Merge pyforge-marshal/1.1 into main", "pyforge-marshal/1.1")
    git(clone, "push", "-q", "origin", "main")
    return remote, clone


def _finalize(monkeypatch, clone: Path, ref: str) -> int:
    monkeypatch.setattr(finalize, "repo_root", lambda: clone)
    return finalize.finalize_dispatch_land(SLUG, ref, process=_CleanIntake())


def _journal(clone: Path) -> list[dict]:
    runs = planning_store.execution_dir(clone, SLUG) / "runs"
    return [json.loads(line) for path in sorted(runs.glob("*/journal.jsonl")) for line in path.read_text().splitlines()]


def _written_bookkeeping(tmp_path: Path) -> list[str]:
    """Every file under ``tmp_path`` named like a sprint feed or ledger, or under a Tier-3 folder but the journal."""
    found = []
    for path in tmp_path.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        rel = path.relative_to(tmp_path).as_posix()
        if "sprint-status" in rel or "sprint_status" in rel:
            found.append(rel)
        elif "implementation-artifacts" in path.parts and path.name != "journal.jsonl":
            found.append(rel)
    return sorted(found)


def test_a_built_ticket_lands_done_on_origin_main_with_no_feed_or_ledger(tmp_path, monkeypatch):
    remote, clone = _merged(tmp_path, ["built"])
    [row] = ticket_tree.read_statuses(clone, SLUG)
    assert row.plan is not None
    rel = row.plan.relative_to(clone).as_posix()
    assert not planning_store.execution_dir(clone, SLUG).exists()
    merged = tip(remote)

    assert _finalize(monkeypatch, clone, "1.1") == 0

    after = tip(remote)
    assert after != merged
    assert read_spec_status(git(remote, "show", f"{after}:{rel}")) == "done"
    assert git(remote, "diff", "--name-only", merged, after).split() == [rel]
    # The primary was a clean `main`, so it is fast-forwarded onto the mark; nothing else moved in it.
    assert git(clone, "rev-parse", "HEAD").strip() == after
    assert git(clone, "status", "--porcelain", "--untracked-files=no") == ""
    # The Tier-3 folder did not exist: finalize created its journal there, and only that.
    assert planning_store.execution_dir(clone, SLUG).is_dir()
    [entry] = [e for e in _journal(clone) if e.get("kind") == finalize._FINALIZE_RESYNC_KIND]
    assert entry["payload"]["plan_marked_done"] is True
    assert _written_bookkeeping(tmp_path) == []


def test_a_failed_mark_exits_1_journals_the_code_and_leaves_origin_main_as_it_was(tmp_path, monkeypatch, capsys):
    remote, clone = _merged(tmp_path, ["built"])
    merged = tip(remote)

    assert _finalize(monkeypatch, clone, "1.9") == 1

    assert tip(remote) == merged
    assert PLAN_MARK_FAILED_CODE in capsys.readouterr().err
    [entry] = [e for e in _journal(clone) if e.get("kind") == finalize._FINALIZE_RESYNC_KIND]
    assert entry["payload"]["plan_marked_done"] is False
    assert PLAN_MARK_FAILED_CODE in [f["code"] for f in entry["payload"]["findings"]]
    assert _written_bookkeeping(tmp_path) == []
