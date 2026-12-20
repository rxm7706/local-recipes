"""Story 28.8 (SPEC-marshal-token-economy CAP-5) -- ``marshal context
refresh`` -- and Story 46.2's ``marshal context bundle``.

Marshal Story 139.13 (MARSHL-CAP-178 as amended 2026-12-06): v7's build reads the ticket's story file,
its epic file and the plans of its prerequisites and compiles no epic-context or continuity distill, so ``refresh``
declares no artifact: it reports ``none-declared``, writes no manifest, starts no scribe process and exits 0, and a
policy that turns the ``derived-context`` layer on is one WARN finding, never an error. The tests of the incremental
refresh (zero recompute on unchanged sources, one refresh on a source edit, the manifest and the grammar, and its
degradations: fourteen tests) went with the declaration they tested. ``bundle`` takes the station's initiative folder
through ``pyforge.core.planning_store``; the fixture store is built with ``pyforge.testing_kit``.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import ClassVar

import pytest
from pyforge.core import planning_store
from pyforge.core.process import ProcessResult
from pyforge.testing_kit import ticket_store as kit

from pyforge.marshal.adapters.fs_local import FsError
from pyforge.marshal.cli import context as context_cli
from pyforge.marshal.cli.main import main
from pyforge.marshal.core import derived_context as derived
from pyforge.marshal.core.verdict import EXIT_OK

_SLUG = "pyforge-marshal"

#: The mode ``refresh`` reports from the cutover (spelled here, so a red run is an assertion, not a missing name).
_NONE_DECLARED = "none-declared"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A checkout root holding marshal's initiative with epic 28 and one ticket, built by the kit."""
    kit.build_store(
        tmp_path,
        [
            kit.Initiative(
                "marshal",
                epics=[
                    kit.Epic(28, "Token economy", entries=[kit.Entry(1, "the policy renders the layers", story={})])
                ],
            )
        ],
    )
    return tmp_path


def _declare_layer(repo: Path, *, enabled: bool) -> None:
    policy_path = planning_store.initiative_dir(repo, _SLUG) / "marshal-policy.toml"
    _write(
        policy_path,
        f"[context.derived-context]\nenabled = {str(enabled).lower()}\n",
    )


def _args(repo: Path, *, epic: str = "28", project: str | None = _SLUG):
    return argparse.Namespace(project=project, epic=epic, root=str(repo), format="json")


def _run(repo: Path, capsys, **kwargs) -> dict:
    code = context_cli.run_context_refresh(_args(repo, **kwargs))
    envelope = json.loads(capsys.readouterr().out)
    envelope["exit_code"] = code
    return envelope


def _bundle_args(
    repo: Path,
    *,
    epic: str = "28",
    project: str | None = _SLUG,
    expect_digest: str | None = None,
    format: str = "json",
):
    return argparse.Namespace(
        project=project,
        epic=epic,
        root=str(repo),
        expect_digest=expect_digest,
        format=format,
    )


def _run_bundle(repo: Path, capsys, **kwargs) -> dict:
    code = context_cli.run_context_bundle(_bundle_args(repo, **kwargs))
    envelope = json.loads(capsys.readouterr().out)
    envelope["exit_code"] = code
    return envelope


class _ScribeRecorder:
    """Stands in for ``ScribeCli`` in ``cli/context.py``: records every construction and call, runs nothing."""

    calls: ClassVar[list[str]] = []

    def __init__(self, *_args, **_kwargs) -> None:
        type(self).calls.append("init")

    def __getattr__(self, name: str):
        type(self).calls.append(name)
        return lambda *_a, **_k: None


@pytest.fixture
def scribe_calls(monkeypatch) -> list[str]:
    _ScribeRecorder.calls = []
    monkeypatch.setattr(context_cli, "ScribeCli", _ScribeRecorder)
    return _ScribeRecorder.calls


def _manifest_dir(repo: Path) -> Path:
    return repo / ".claude/data/pyforge-marshal/derived-context"


class TestRefreshDeclaresNothing:
    """CAP-178 as amended: no artifact is declared, whatever the layer says; the layer turned on is a finding."""

    def test_with_the_layer_off_it_reports_none_declared_and_writes_nothing(self, repo, scribe_calls, capsys):
        _declare_layer(repo, enabled=False)
        envelope = _run(repo, capsys)
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "clean"
        assert envelope["data"]["mode"] == _NONE_DECLARED
        assert envelope["data"]["layer"]["enabled"] is False
        assert envelope["data"]["artifacts"] == []
        assert envelope["findings"] == []
        assert scribe_calls == []
        assert not _manifest_dir(repo).exists()

    def test_an_absent_context_block_is_the_same_as_declared_off(self, repo, scribe_calls, capsys):
        """Story 28.1's "absent block = every layer off" composes through here with no second rule."""
        envelope = _run(repo, capsys)
        assert envelope["data"]["layer"]["enabled"] is False
        assert envelope["data"]["mode"] == _NONE_DECLARED
        assert envelope["findings"] == []
        assert scribe_calls == []

    def test_a_policy_that_turns_the_layer_on_is_one_warn_finding_and_exit_0(self, repo, scribe_calls, capsys):
        _declare_layer(repo, enabled=True)
        envelope = _run(repo, capsys)
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "warn"
        assert envelope["data"]["mode"] == _NONE_DECLARED
        assert envelope["data"]["layer"]["enabled"] is True
        assert envelope["data"]["artifacts"] == []
        assert [(f["code"], f["severity"]) for f in envelope["findings"]] == [("MRS-CTX-002", "warn")]
        assert "no artifact is declared" in envelope["findings"][0]["message"]
        assert scribe_calls == []
        assert not _manifest_dir(repo).exists()

    def test_it_reads_no_planning_document(self, repo, scribe_calls, capsys, monkeypatch):
        _declare_layer(repo, enabled=True)
        read: list[str] = []
        original = Path.read_text
        monkeypatch.setattr(
            Path,
            "read_text",
            lambda self, *a, **k: (read.append(str(self)), original(self, *a, **k))[1],
        )
        _run(repo, capsys)
        assert [name for name in read if name.endswith(".md")] == []


class TestCliSurface:
    def test_is_registered_as_a_top_level_verb_with_a_required_action(self, capsys):
        assert main(["context"]) != EXIT_OK
        capsys.readouterr()

    def test_epic_is_required(self, capsys):
        assert main(["context", "refresh", "--project", _SLUG]) != EXIT_OK
        capsys.readouterr()

    def test_runs_end_to_end_through_main_with_the_layer_off(self, repo, capsys):
        code = main(
            [
                "context",
                "refresh",
                "--project",
                _SLUG,
                "--epic",
                "28",
                "--root",
                str(repo),
                "--format",
                "json",
            ]
        )
        envelope = json.loads(capsys.readouterr().out)
        assert code == EXIT_OK
        assert envelope["data"]["mode"] == _NONE_DECLARED

    def test_text_rendering_names_the_layer_and_the_mode(self, repo, scribe_calls, capsys):
        _declare_layer(repo, enabled=True)
        context_cli.run_context_refresh(argparse.Namespace(project=_SLUG, epic="28", root=str(repo), format="text"))
        out = capsys.readouterr().out
        assert derived.DERIVED_CONTEXT_LAYER in out
        assert f"mode={_NONE_DECLARED}" in out
        assert "MRS-CTX-002 warn" in out


class TestContextBundle:
    """Story 46.2 (MARSHL-CAP-192) -- ``marshal context
    bundle``: no scribe subprocess, no freshness state, just the declared
    sources plus the resolved layer config, hashed. Two independent runs
    against the SAME fixture tree must produce byte-identical digests, and
    ``--expect-digest`` names any drift as ``MRS-CTX-008`` (WARN, never
    blocking) rather than silently reporting a new number."""

    def test_two_runs_against_the_same_fixture_tree_produce_an_identical_digest(self, repo, capsys):
        first = _run_bundle(repo, capsys)
        second = _run_bundle(repo, capsys)
        assert first["exit_code"] == EXIT_OK
        assert first["verdict"] == "clean"
        assert isinstance(first["data"]["digest"], str)
        assert len(first["data"]["digest"]) == 64
        assert first["data"]["digest"] == second["data"]["digest"]
        assert first["data"]["bundle"] == second["data"]["bundle"]
        assert first["data"]["bundle"]["derived_context"]["declarations"] == []
        assert first["findings"] == []

    def test_the_bundle_names_the_epic_and_carries_both_layers(self, repo, capsys):
        _declare_layer(repo, enabled=True)
        envelope = _run_bundle(repo, capsys)
        bundle = envelope["data"]["bundle"]
        assert bundle["epic"] == "28"
        assert bundle["derived_context"]["enabled"] is True
        assert isinstance(bundle["derived_context"]["declarations"], list)
        assert "planning_graph" in bundle

    def test_expect_digest_matching_reports_match_true_with_no_finding(self, repo, capsys):
        first = _run_bundle(repo, capsys)
        digest = first["data"]["digest"]
        second = _run_bundle(repo, capsys, expect_digest=digest)
        assert second["exit_code"] == EXIT_OK
        assert second["verdict"] == "clean"
        assert second["data"]["match"] is True
        assert second["findings"] == []

    def test_expect_digest_mismatched_emits_mrs_ctx_008_warn_and_match_false(self, repo, capsys):
        envelope = _run_bundle(repo, capsys, expect_digest="0" * 64)
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "warn"
        assert envelope["data"]["match"] is False
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-008"]

    def test_a_malformed_epic_is_unevaluable_with_no_digest_computed(self, repo, capsys):
        envelope = _run_bundle(repo, capsys, epic="twenty-eight")
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-001"]
        assert envelope["data"]["digest"] is None
        assert envelope["data"]["bundle"] is None

    @staticmethod
    def _plant_v6_planning(repo, slug):
        """A v6 planning folder for ``slug``: the bundle reads none of it."""
        planning = repo / "_bmad-output" / "projects" / slug / "planning-artifacts"
        planning.mkdir(parents=True)
        (planning / "epics.md").write_text("## Epic 28: Token economy\n", encoding="utf-8")

    def test_a_station_with_no_initiative_folder_is_unevaluable(self, repo, capsys):
        self._plant_v6_planning(repo, "pyforge-scribe")
        envelope = _run_bundle(repo, capsys, project="pyforge-scribe")
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-001"]
        assert "initiative folder" in envelope["findings"][0]["message"]
        assert envelope["data"]["digest"] is None

    def test_a_slug_that_names_no_station_is_unevaluable(self, repo, capsys):
        self._plant_v6_planning(repo, "pyforge-nowhere")
        envelope = _run_bundle(repo, capsys, project="pyforge-nowhere")
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-001"]
        assert "names no station" in envelope["findings"][0]["message"]
        assert envelope["data"]["digest"] is None

    def test_a_malformed_slug_is_unevaluable_never_an_interpolated_path(self, repo, capsys):
        envelope = _run_bundle(repo, capsys, project="../escape")
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-001"]
        assert envelope["data"]["digest"] is None

    def test_runs_end_to_end_through_main_with_the_layer_off(self, repo, capsys):
        code = main(
            [
                "context",
                "bundle",
                "--project",
                _SLUG,
                "--epic",
                "28",
                "--root",
                str(repo),
                "--format",
                "json",
            ]
        )
        envelope = json.loads(capsys.readouterr().out)
        assert code == EXIT_OK
        assert envelope["data"]["bundle"]["derived_context"]["enabled"] is False

    def test_text_rendering_names_the_digest_and_the_match(self, repo, capsys):
        context_cli.run_context_bundle(_bundle_args(repo, format="text"))
        out = capsys.readouterr().out
        assert "digest=" in out
        assert "match=None" in out


def _advisory_args(repo: Path, *, project: str | None = _SLUG, format: str = "json"):
    return argparse.Namespace(project=project, root=str(repo), format=format)


def _run_advisory(repo: Path, capsys, *, scribe=None, process=None, fs=None, **kwargs) -> dict:
    code = context_cli.run_context_advisory(
        _advisory_args(repo, **kwargs),
        scribe=scribe,
        process=process,
        fs=fs,
    )
    envelope = json.loads(capsys.readouterr().out)
    envelope["exit_code"] = code
    return envelope


def _declare(repo: Path, layer: str, *, enabled: bool) -> None:
    """Declares one ``[context.<layer>]`` block, appending to (rather than
    overwriting) any prior declaration in the same fixture -- so a test can
    declare more than one layer active at once."""
    policy_path = planning_store.initiative_dir(repo, _SLUG) / "marshal-policy.toml"
    existing = policy_path.read_text(encoding="utf-8") if policy_path.is_file() else ""
    _write(policy_path, existing + f"\n[context.{layer}]\nenabled = {str(enabled).lower()}\n")


class _ScribeBinaryDouble:
    """A minimal ``ScribeCli`` double -- ``_lapsed_layer_findings`` only
    ever calls ``resolve_binary``, so nothing else needs a real
    implementation."""

    def __init__(self, binary: str | None) -> None:
        self._binary = binary

    def resolve_binary(self, repo_root=None, *, fallback_bin_dirs=None):
        return self._binary


class _FakeGitLogProcess:
    """Answers ``git log -1 --format=%ct`` with a fixed HEAD timestamp, so
    a codegraph-index staleness comparison is deterministic without a real
    git history in the fixture tree."""

    def __init__(self, head_ts: int) -> None:
        self._head_ts = head_ts

    def run(self, argv, *, cwd, timeout_s=None):
        return ProcessResult(returncode=0, stdout=f"{self._head_ts}\n", stderr="")


class _AppendLineRaisesFs:
    """A minimal ``FsPort`` double -- Story 46.6 review triage fix 3.
    Directory creation and the sidecar write behave like a normal
    filesystem, but ``append_line`` (the final step of the journal write,
    outside the original ``try`` block's coverage) always raises
    ``FsError``. Proves the write's ``FsError`` guard now covers the WHOLE
    write, not just ``ensure_dir``/``create_dir_exclusive`` -- the command
    must degrade cleanly (no journal, clean exit code) rather than crash."""

    def ensure_dir(self, path: Path) -> None:
        path.mkdir(parents=True, exist_ok=True)

    def create_dir_exclusive(self, path: Path) -> None:
        path.mkdir(parents=False, exist_ok=False)

    def write_text_atomic(self, path: Path, content: str) -> None:
        path.write_text(content, encoding="utf-8")

    def append_line(self, path: Path, line: str, *, fsync: bool) -> None:
        raise FsError("simulated append_line failure (Story 46.6 review triage fix 3)")


class TestContextAdvisory:
    """Story 46.6 (MARSHL-CAP-193, fold-remint of
    spec-marshal-token-economy CAP-20) -- ``marshal context advisory``: a
    persistence advisory naming which declared-active [context] layers have
    lapsed, journaled once per invocation under a sibling
    ``session-advisories/`` Tier-3 run directory -- never ``dispatch-runs/``,
    so no existing dispatch-run reader is ever affected."""

    def test_every_layer_off_emits_no_findings_and_writes_no_journal(self, repo, capsys):
        envelope = _run_advisory(repo, capsys)
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "clean"
        assert envelope["findings"] == []
        assert envelope["data"]["journal"] is None

    def test_a_missing_kit_item_emits_one_finding_and_writes_the_journal(self, repo, capsys, monkeypatch):
        from pyforge.marshal.seed.detect import kit as kit_module

        _declare(repo, "structure-graph", enabled=True)
        monkeypatch.setattr(kit_module.shutil, "which", lambda _n: "/usr/bin/codegraph")
        # No .codegraph/codegraph.db written under repo -> MISSING.
        envelope = _run_advisory(repo, capsys)
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "warn"
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-009"]
        assert envelope["data"]["journal"] is not None
        journal = Path(envelope["data"]["journal"])
        assert journal.is_file()
        assert "session-advisories" in str(journal)
        assert "dispatch-runs" not in str(journal)

    def test_a_stale_kit_item_emits_one_finding(self, repo, capsys, monkeypatch):
        from pyforge.marshal.seed.detect import kit as kit_module

        _declare(repo, "structure-graph", enabled=True)
        monkeypatch.setattr(kit_module.shutil, "which", lambda _n: "/usr/bin/codegraph")
        index = repo / ".codegraph" / "codegraph.db"
        index.parent.mkdir(parents=True, exist_ok=True)
        index.write_bytes(b"stale")
        envelope = _run_advisory(repo, capsys, process=_FakeGitLogProcess(9999999999))
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "warn"
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-009"]
        assert envelope["data"]["journal"] is not None

    def test_layer_enabled_but_instrument_unavailable_emits_nothing(self, repo, capsys, monkeypatch):
        """Story 46.6 review triage fix 1: ``KitStatus.UNAVAILABLE`` means
        the instrument itself cannot exist on this platform (a linux-64-only
        tool probed on macOS, say) -- ``kit.py``'s own
        ``_FINDING_FOR_STATUS`` already classifies that ``Severity.INFO``,
        not ``DRIFT``. Treating it as lapsed here would emit a persistent,
        unfixable WARN every single run on a platform that will never have
        the instrument, so it must produce no finding at all."""
        from pyforge.marshal.seed.detect import kit as kit_module

        _declare(repo, "wire", enabled=True)
        monkeypatch.setattr(kit_module.shutil, "which", lambda _n: None)
        envelope = _run_advisory(repo, capsys)
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "clean"
        assert envelope["findings"] == []
        assert envelope["data"]["journal"] is None

    def test_an_enabled_scribe_backed_layer_with_no_resolvable_binary_emits_one_finding(self, repo, capsys):
        _declare(repo, "derived-context", enabled=True)
        envelope = _run_advisory(repo, capsys, scribe=_ScribeBinaryDouble(None))
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "warn"
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-009"]
        assert envelope["data"]["journal"] is not None

    def test_an_enabled_planning_graph_layer_with_no_resolvable_binary_emits_one_finding(self, repo, capsys):
        """Story 46.6 review triage fix 4: the scribe-binary branch pair
        (``derived-context``, ``planning-graph``) had only ``derived-context``
        exercised, even though Tasks & Acceptance names both layers."""
        _declare(repo, "planning-graph", enabled=True)
        envelope = _run_advisory(repo, capsys, scribe=_ScribeBinaryDouble(None))
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "warn"
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-009"]
        assert envelope["data"]["journal"] is not None

    def test_every_declared_active_layer_still_resolving_emits_nothing(self, repo, capsys, monkeypatch):
        from pyforge.marshal.seed.detect import kit as kit_module

        _declare(repo, "wire", enabled=True)
        _declare(repo, "derived-context", enabled=True)
        monkeypatch.setattr(kit_module.shutil, "which", lambda _n: "/usr/bin/headroom")
        (repo / ".marshal" / "wire").mkdir(parents=True, exist_ok=True)
        envelope = _run_advisory(repo, capsys, scribe=_ScribeBinaryDouble("/usr/bin/scribe"))
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "clean"
        assert envelope["findings"] == []
        assert envelope["data"]["journal"] is None

    def test_two_simultaneously_lapsed_layers_write_one_journal_entry_naming_both(self, repo, capsys, monkeypatch):
        """Story 46.6 review triage fix 5: every existing test lapses only
        one layer at a time -- none proves the "one entry naming every
        lapsed layer" AC for the 2+-simultaneous case. Lapses a kit layer
        (``structure-graph``, MISSING) and a scribe-backed layer
        (``derived-context``, unresolvable binary) together."""
        from pyforge.marshal.seed.detect import kit as kit_module

        _declare(repo, "structure-graph", enabled=True)
        _declare(repo, "derived-context", enabled=True)
        monkeypatch.setattr(kit_module.shutil, "which", lambda _n: "/usr/bin/codegraph")
        # No .codegraph/codegraph.db written under repo -> MISSING.
        envelope = _run_advisory(repo, capsys, scribe=_ScribeBinaryDouble(None))
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "warn"
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-009", "MRS-CTX-009"]
        assert envelope["data"]["journal"] is not None

        journal = Path(envelope["data"]["journal"])
        lines = journal.read_text(encoding="utf-8").splitlines()
        assert len(lines) == 1
        record = json.loads(lines[0])
        lapsed = record["payload"]["lapsed"]
        assert len(lapsed) == 2
        messages = [entry["message"] for entry in lapsed]
        assert any("structure-graph" in message for message in messages)
        assert any("derived-context" in message for message in messages)

    def test_the_journal_entry_is_a_single_valid_observation_never_matched_by_the_dispatch_runs_glob(
        self, repo, capsys, monkeypatch
    ):
        from pyforge.marshal.seed.detect import kit as kit_module

        _declare(repo, "structure-graph", enabled=True)
        monkeypatch.setattr(kit_module.shutil, "which", lambda _n: "/usr/bin/codegraph")
        # No .codegraph/codegraph.db written under repo -> MISSING.
        envelope = _run_advisory(repo, capsys)
        journal = Path(envelope["data"]["journal"])
        lines = journal.read_text(encoding="utf-8").splitlines()
        assert len(lines) == 1
        record = json.loads(lines[0])
        assert record["phase"] == "observation"
        assert "intent_id" not in record
        assert record["kind"] == "context-advisory"
        assert record["payload"]["lapsed"][0]["code"] == "MRS-CTX-009"

        implementation_dir = repo / f"_bmad-output/projects/{_SLUG}/implementation-artifacts"
        dispatch_runs_dir = implementation_dir / "dispatch-runs"
        matched = list(dispatch_runs_dir.glob("*/journal.jsonl")) if dispatch_runs_dir.is_dir() else []
        assert matched == []
        assert journal.relative_to(implementation_dir).parts[0] == "session-advisories"

    def test_findings_without_an_active_project_are_still_emitted_with_a_skip_reason_and_no_journal(
        self, repo, capsys, monkeypatch
    ):
        """Story 46.6 review triage fix 2: no ``--project`` and no
        ``BMAD_ACTIVE_PROJECT`` -- a common state -- resolves ``slug`` to
        ``""``. Repo-default ``[context]``
        layers still compose in that state (``resolve_context_layers``
        folds ``_bmad-output/policy-defaults.toml`` even with no project
        layer), so a real lapse can still be found with nothing safe to
        journal it under. That must not look identical to "nothing lapsed"
        -- ``journal`` stays ``None`` but ``journal_skipped_reason`` names
        why."""
        from pyforge.marshal.seed.detect import kit as kit_module

        monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
        _write(repo / "_bmad-output" / "policy-defaults.toml", "[context.wire]\nenabled = true\n")
        monkeypatch.setattr(kit_module.shutil, "which", lambda _n: "/usr/bin/headroom")
        # No .marshal/wire directory written under repo -> MISSING.
        envelope = _run_advisory(repo, capsys, project=None)
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["data"]["project"] == ""
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-009"]
        assert envelope["data"]["journal"] is None
        assert envelope["data"]["journal_skipped_reason"] == context_cli._NO_ACTIVE_PROJECT_REASON

    def test_an_fs_error_during_the_journal_write_degrades_cleanly_rather_than_crashing(
        self, repo, capsys, monkeypatch
    ):
        """Story 46.6 review triage fix 3: the original ``try/except
        FsError`` only wrapped ``ensure_dir``/``create_dir_exclusive``. An
        ``FsError`` from ``append_line`` (the final write step) must also
        degrade cleanly -- no journal path, no reason, a normal exit code --
        rather than propagate uncaught through ``cli/main.py::run()``."""
        from pyforge.marshal.seed.detect import kit as kit_module

        _declare(repo, "structure-graph", enabled=True)
        monkeypatch.setattr(kit_module.shutil, "which", lambda _n: "/usr/bin/codegraph")
        # No .codegraph/codegraph.db written under repo -> MISSING.
        envelope = _run_advisory(repo, capsys, fs=_AppendLineRaisesFs())
        assert envelope["exit_code"] == EXIT_OK
        assert envelope["verdict"] == "warn"
        assert [f["code"] for f in envelope["findings"]] == ["MRS-CTX-009"]
        assert envelope["data"]["journal"] is None
        assert envelope["data"]["journal_skipped_reason"] is None

    def test_runs_end_to_end_through_main_with_every_layer_off(self, repo, capsys):
        code = main(
            [
                "context",
                "advisory",
                "--project",
                _SLUG,
                "--root",
                str(repo),
                "--format",
                "json",
            ]
        )
        envelope = json.loads(capsys.readouterr().out)
        assert code == EXIT_OK
        assert envelope["data"]["journal"] is None

    def test_text_rendering_names_the_project_and_the_journal(self, repo, capsys):
        context_cli.run_context_advisory(_advisory_args(repo, format="text"))
        out = capsys.readouterr().out
        assert f"project={_SLUG}" in out
        assert "journal=None" in out
