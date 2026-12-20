"""Story 28.9 (SPEC-marshal-token-economy CAP-6/CAP-13) -- ``marshal context
retrieve`` and the scribe recall seam.

Marshal Story 139.13 (MARSHL-CAP-179 as amended 2026-12-06): a retrieval answers for one ticket,
``<station>:<epic>.<entry>``, from the station's initiative folder, and its fallback names the ticket's story file and
its epic file, never ``epics.md`` or an epic-context file. The store is built with ``pyforge.testing_kit``; the scribe
seam is a ``ScribeCli`` over a fake process."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.core.process import ProcessError, ProcessResult
from pyforge.testing_kit import ticket_store as kit

from pyforge.marshal.adapters import scribe_cli
from pyforge.marshal.adapters.scribe_cli import ScribeCli, ScribeRecallOutcome
from pyforge.marshal.cli import context as context_cli
from pyforge.marshal.cli.config import REPO_POLICY_DEFAULTS_RELPATH
from pyforge.marshal.core import planning_graph as planning
from pyforge.marshal.core.verdict import EXIT_OK

_SLUG = "pyforge-marshal"


class _FakeProcess:
    def __init__(self, result=None, error: Exception | None = None) -> None:
        self.result = result
        self.error = error
        self.calls: list[tuple[tuple[str, ...], Path, float | None]] = []

    def run(self, argv, *, cwd, timeout_s=None):
        self.calls.append((tuple(argv), Path(cwd), timeout_s))
        if self.error is not None:
            raise self.error
        return self.result


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.fixture
def store(tmp_path: Path, monkeypatch) -> kit.BuiltStore:
    """Marshal's initiative with epic 139: ticket 13 has a story file, ticket 9 a story file and a plan."""
    monkeypatch.setattr(scribe_cli.shutil, "which", lambda _name: "/usr/bin/scribe")
    return kit.build_store(
        tmp_path,
        [
            kit.Initiative(
                "marshal",
                epics=[
                    kit.Epic(
                        139,
                        "Marshal runs on the ticket tree",
                        entries=[
                            kit.Entry(9, "the build-session rules", story={}, plan=kit.Plan(status="done")),
                            kit.Entry(13, "the context layer reads the ticket tree", story={}, after=[9]),
                        ],
                    )
                ],
            )
        ],
    )


@pytest.fixture
def repo(store: kit.BuiltStore) -> Path:
    return store.root


def _rel(store: kit.BuiltStore, path: Path) -> str:
    return path.relative_to(store.root).as_posix()


def _epic_file(store: kit.BuiltStore) -> str:
    folder = store.epics["marshal:139"]
    return _rel(store, folder / f"{folder.name}.md")


#: An epic-context distill (``epic-<N>-context.md``) or the wholesale ``epics.md``, named anywhere in an output.
_V6_PLANNING_NAME = re.compile(r"epics\.md|epic-\d+-context\.md|epic-context file")


def _declare_layer(repo: Path, *, enabled: bool) -> None:
    policy_path = planning_store.initiative_dir(repo, _SLUG) / "marshal-policy.toml"
    _write(
        policy_path,
        f"[context.planning-graph]\nenabled = {str(enabled).lower()}\n",
    )


class TestScribeRecallAdapter:
    def test_grounded_recall_parses(self, tmp_path):
        process = _FakeProcess(
            ProcessResult(
                returncode=0,
                stdout="Scoped epic context.\n[source: initiative-pyforge-marshal.md:L10]\n",
                stderr="",
            )
        )
        outcome = ScribeCli(process).recall(
            repo_root=tmp_path,
            query="Epic 28 planning",
            binary_path="/usr/bin/scribe",
        )
        assert outcome == ScribeRecallOutcome(
            ok=True,
            grounded=True,
            text="Scoped epic context.",
            citation="initiative-pyforge-marshal.md:L10",
            argv=(
                "/usr/bin/scribe",
                "recall",
                "Epic 28 planning",
                "--mode",
                "planning",
            ),
        )

    def test_miss_is_ok_but_not_grounded(self, tmp_path):
        process = _FakeProcess(
            ProcessResult(
                returncode=0,
                stdout="no grounded answer found\n",
                stderr="",
            )
        )
        outcome = ScribeCli(process).recall(
            repo_root=tmp_path,
            query="Epic 28 planning",
            binary_path="/usr/bin/scribe",
        )
        assert outcome.ok is True
        assert outcome.grounded is False

    def test_missing_binary_degrades(self, tmp_path, monkeypatch):
        monkeypatch.setattr(scribe_cli.shutil, "which", lambda _name: None)
        outcome = ScribeCli().recall(repo_root=tmp_path, query="q")
        assert outcome.ok is False
        assert "planning-graph" in (outcome.reason or "")

    def test_non_zero_exit_degrades(self, tmp_path):
        process = _FakeProcess(ProcessResult(returncode=2, stdout="", stderr="graph not compiled\n"))
        outcome = ScribeCli(process).recall(
            repo_root=tmp_path,
            query="q",
            binary_path="/usr/bin/scribe",
        )
        assert outcome.ok is False

    def test_launch_failure_degrades(self, tmp_path):
        process = _FakeProcess(error=ProcessError("timeout"))
        outcome = ScribeCli(process).recall(
            repo_root=tmp_path,
            query="q",
            binary_path="/usr/bin/scribe",
        )
        assert outcome.ok is False


class TestContextRetrieveCli:
    def test_layer_off_reports_fallback_without_calling_scribe(self, repo: Path, capsys):
        _declare_layer(repo, enabled=False)
        process = _FakeProcess(ProcessResult(returncode=0, stdout="should not run\n", stderr=""))
        exit_code = context_cli.run_context_retrieve(
            _args(repo, epic="139", story="13", json=True),
            scribe=ScribeCli(process),
        )
        assert exit_code == EXIT_OK
        assert process.calls == []
        payload = json.loads(capsys.readouterr().out)
        assert payload["data"]["mode"] == planning.MODE_EPIC_CONTEXT_FALLBACK

    def test_graph_mode_answers_for_the_ticket_from_the_initiative(self, store: kit.BuiltStore, capsys):
        repo = store.root
        _declare_layer(repo, enabled=True)
        story = _rel(store, store.story_files["marshal:139.13"])
        process = _FakeProcess(
            ProcessResult(returncode=0, stdout=f"Bounded planning slice.\n[source: {story}:L5]\n", stderr="")
        )
        exit_code = context_cli.run_context_retrieve(
            _args(repo, epic="139", story="13", json=True),
            scribe=ScribeCli(process),
        )
        assert exit_code == EXIT_OK
        out = capsys.readouterr().out
        payload = json.loads(out)
        assert payload["data"]["mode"] == planning.MODE_GRAPH
        assert payload["data"]["ticket"] == "marshal:139.13"
        assert payload["data"]["grounded"] is True
        assert payload["data"]["text"] == "Bounded planning slice."
        assert payload["data"]["tokens_saved"] == 109_500
        argv = process.calls[0][0]
        assert "marshal:139.13" in argv[argv.index("recall") + 1]
        assert argv[-2:] == ("--scope", _SLUG)
        assert _V6_PLANNING_NAME.search(out) is None

    def test_the_fallback_names_the_tickets_story_file_and_its_epic_file(self, store: kit.BuiltStore, capsys):
        repo = store.root
        _declare_layer(repo, enabled=False)
        exit_code = context_cli.run_context_retrieve(_args(repo, epic="139", story="13", json=True))
        assert exit_code == EXIT_OK
        out = capsys.readouterr().out
        payload = json.loads(out)
        assert payload["data"]["mode"] == planning.MODE_EPIC_CONTEXT_FALLBACK
        assert payload["data"]["ticket"] == "marshal:139.13"
        assert payload["data"]["fallback"] == {
            "ticket": "marshal:139.13",
            "reads": [_rel(store, store.story_files["marshal:139.13"]), _epic_file(store)],
        }
        assert _V6_PLANNING_NAME.search(out) is None

    def test_the_fallback_of_an_epic_names_its_epic_file(self, store: kit.BuiltStore, capsys):
        repo = store.root
        context_cli.run_context_retrieve(_args(repo, epic="139", json=True))
        payload = json.loads(capsys.readouterr().out)
        assert payload["data"]["ticket"] == "marshal:139"
        assert payload["data"]["fallback"] == {"ticket": "marshal:139", "reads": [_epic_file(store)]}

    def test_the_text_fallback_names_the_files_and_no_v6_planning_document(self, store: kit.BuiltStore, capsys):
        repo = store.root
        context_cli.run_context_retrieve(_args(repo, epic="139", story="13"))
        out = capsys.readouterr().out
        assert "ticket=marshal:139.13" in out
        assert f"reads: {_rel(store, store.story_files['marshal:139.13'])}" in out
        assert f"reads: {_epic_file(store)}" in out
        assert _V6_PLANNING_NAME.search(out) is None

    def test_stale_only_miss_falls_back_with_warn(self, repo: Path, capsys):
        _declare_layer(repo, enabled=True)
        process = _FakeProcess(
            ProcessResult(
                returncode=0,
                stdout="no grounded answer found\n",
                stderr="",
            )
        )
        exit_code = context_cli.run_context_retrieve(
            _args(repo, epic="139", story="13", json=True),
            scribe=ScribeCli(process),
        )
        assert exit_code == EXIT_OK
        out = capsys.readouterr().out
        payload = json.loads(out)
        assert payload["data"]["mode"] == planning.MODE_EPIC_CONTEXT_FALLBACK
        assert any(f["code"] == "MRS-PLAN-001" for f in payload["findings"])
        assert _V6_PLANNING_NAME.search(out) is None

    def test_grammar_failure_falls_back(self, store: kit.BuiltStore, capsys):
        repo = store.root
        _declare_layer(repo, enabled=True)
        process = _FakeProcess(ProcessResult(returncode=2, stdout="", stderr="no graph\n"))
        context_cli.run_context_retrieve(
            _args(repo, epic="139", story="13", json=True),
            scribe=ScribeCli(process),
        )
        out = capsys.readouterr().out
        payload = json.loads(out)
        assert payload["data"]["mode"] == planning.MODE_EPIC_CONTEXT_FALLBACK
        assert _rel(store, store.story_files["marshal:139.13"]) in payload["data"]["fallback"]["reads"]
        assert _V6_PLANNING_NAME.search(out) is None

    def test_a_station_with_no_initiative_folder_is_unevaluable_and_calls_no_scribe(self, repo: Path, capsys):
        policy_path = repo / REPO_POLICY_DEFAULTS_RELPATH
        _write(policy_path, "[context.planning-graph]\nenabled = true\n")
        process = _FakeProcess(ProcessResult(returncode=0, stdout="should not run\n", stderr=""))
        context_cli.run_context_retrieve(
            _args(repo, epic="139", story="13", json=True, project="pyforge-scribe"),
            scribe=ScribeCli(process),
        )
        payload = json.loads(capsys.readouterr().out)
        assert [f["code"] for f in payload["findings"]] == ["MRS-CTX-001"]
        assert process.calls == []


def _args(repo: Path, *, epic: str, story: str | None = None, json: bool = False, project: str = _SLUG):
    import argparse

    return argparse.Namespace(
        root=str(repo),
        project=project,
        epic=epic,
        story=story,
        format="json" if json else "text",
    )
