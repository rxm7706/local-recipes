"""Typer CliRunner smoke tests for the `scribe` CLI (FR-14 contract proof).

Every test that touches the filesystem `monkeypatch.chdir()`s into a fresh
`tmp_path` first — never the real repo `.agents/memory/` tree — matching
the I/O & Edge-Case Matrix in
spec-1-1-package-scaffold-direct-capture-into-team-memory.md.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest
from typer.testing import CliRunner

import pyforge.scribe.cli as cli_module
import pyforge.scribe.promote as promote_module
from pyforge.scribe.cli import app
from pyforge.scribe.extras import cocoindex_flow as cocoindex_module
from pyforge.scribe.extras import graphify as graphify_module
from pyforge.scribe.graph_store import FlatFileGraphStore

runner = CliRunner()


class _FakeGraph:
    def __init__(self, nodes: dict[str, dict]) -> None:
        self._nodes = nodes

    def nodes(self, data: bool = False):
        items = list(self._nodes.items())
        return items if data else [nid for nid, _ in items]

    def number_of_nodes(self) -> int:
        return len(self._nodes)

    def number_of_edges(self) -> int:
        return 0


class _FakeGraphifyModule:
    def __init__(self, nodes: dict[str, dict], god: list[dict] | None = None) -> None:
        self._nodes = nodes
        self._god = god or []

    def collect_files(self, target, root=None):
        return [Path(target) / "a.py"]

    def extract(self, files, cache_root=None, root=None, parallel=True):
        return {"nodes": [], "edges": [], "hyperedges": []}

    def build_from_json(self, extraction, root=None):
        return _FakeGraph(self._nodes)

    def god_nodes(self, graph, top_n=10):
        return self._god


class _FakeFingerprint:
    """Duck-typed double for `cocoindex._internal.core.Fingerprint` --
    mirrors `test_extras_cocoindex_flow.py`'s own fake exactly."""

    def __init__(self, obj: object) -> None:
        import hashlib

        self._digest = hashlib.sha256(repr(obj).encode("utf-8")).digest()[:16]

    def __bytes__(self) -> bytes:
        return self._digest


class _FakeCocoindexModule:
    def memo_fingerprint(self, obj: object) -> _FakeFingerprint:
        return _FakeFingerprint(obj)


_MEMORY_MD_STARTER = """# Team Memory Index

## Feedback

## Project

## Reference
"""


def _scaffold_memory_root(cwd: Path) -> Path:
    root = cwd / ".agents" / "memory"
    for capture_type in ("feedback", "project", "reference"):
        (root / capture_type).mkdir(parents=True)
    (root / "MEMORY.md").write_text(_MEMORY_MD_STARTER, encoding="utf-8")
    (root / "hubs").mkdir()
    for hub in ("feedback", "project", "reference"):
        (root / "hubs" / f"{hub}.md").write_text(f"# {hub.title()}\n\n## Entries\n", encoding="utf-8")
    return root


def _combined_output(result) -> str:
    """stdout+stderr regardless of the installed Click's stream-mixing default."""
    text = result.output
    try:
        text += result.stderr
    except ValueError, AttributeError:
        pass
    return text


def test_version_flag_prints_version_and_exits_0() -> None:
    result = runner.invoke(app, ["--version"])

    assert result.exit_code == 0
    from pyforge.scribe import __version__

    assert f"scribe {__version__}" in _combined_output(result)


def test_capture_happy_path(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(
        app,
        [
            "capture",
            "--type",
            "project",
            "--text",
            "ADR-005b: in-house gateway replaces LiteLLM",
        ],
    )

    assert result.exit_code == 0
    memory = tmp_path / ".agents" / "memory"
    project_dir = memory / "project"
    written = list(project_dir.glob("*.md"))
    assert len(written) == 1
    assert "ADR-005b" in written[0].read_text(encoding="utf-8")
    assert written[0].name in (memory / "hubs" / "project.md").read_text(encoding="utf-8")
    assert (memory / "MEMORY.md").read_text(encoding="utf-8") == _MEMORY_MD_STARTER


def test_capture_hub_files_the_line_under_that_hub(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 37.3: `--hub` names the hub that lists the record; MEMORY.md never moves."""
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    memory = tmp_path / ".agents" / "memory"
    (memory / "hubs" / "ci-workflows.md").write_text("# CI workflows\n\n## Entries\n", encoding="utf-8")
    before = (memory / "MEMORY.md").read_bytes()

    result = runner.invoke(
        app, ["capture", "--type", "feedback", "--text", "Pin the runner image.", "--hub", "ci-workflows"]
    )

    assert result.exit_code == 0, result.output
    assert "pin-the-runner-image" in (memory / "hubs" / "ci-workflows.md").read_text(encoding="utf-8")
    assert "- [" not in (memory / "hubs" / "feedback.md").read_text(encoding="utf-8")
    assert (memory / "MEMORY.md").read_bytes() == before


def test_capture_unknown_hub_writes_nothing_and_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(app, ["capture", "--type", "feedback", "--text", "some text", "--hub", "nowhere"])

    assert result.exit_code == 2
    assert "unknown hub 'nowhere'" in result.output
    assert "feedback, project, reference" in result.output
    assert list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md")) == []


@pytest.mark.parametrize("mode", ["--promote", "--transcripts"])
def test_capture_hub_is_exclusive_with_promote_and_transcripts(
    mode: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(app, ["capture", mode, "--hub", "feedback"])

    assert result.exit_code == 2
    assert "--hub" in result.output


def test_capture_description_names_the_frontmatter_and_the_hub_line(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 37.4: `--description` is written as given, whitespace collapsed, never derived from --text."""
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    memory = tmp_path / ".agents" / "memory"
    text = "A long body whose first 120 characters would never make a rule. " * 4

    result = runner.invoke(
        app,
        ["capture", "--type", "feedback", "--text", text, "--description", "  Pin  the runner\nimage. "],
    )

    assert result.exit_code == 0, result.output
    (record,) = (memory / "feedback").glob("*.md")
    assert 'description: "Pin the runner image."' in record.read_text(encoding="utf-8")
    hub = (memory / "hubs" / "feedback.md").read_text(encoding="utf-8")
    assert hub.rstrip("\n").endswith(f"({'../feedback/' + record.name}) — Pin the runner image.")


def test_capture_description_at_the_limit_is_kept_whole(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    description = "x" * 120

    result = runner.invoke(app, ["capture", "--type", "project", "--text", "body", "--description", description])

    assert result.exit_code == 0, result.output
    hub = (tmp_path / ".agents" / "memory" / "hubs" / "project.md").read_text(encoding="utf-8")
    assert hub.rstrip("\n").endswith(" — " + description)


@pytest.mark.parametrize(
    ("description", "message"),
    [("x" * 121, "--description is 121 characters"), ("  \n ", "--description must not be blank")],
    ids=["over-the-limit", "blank"],
)
def test_capture_description_refused_writes_nothing_and_exits_2(
    description: str, message: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    memory = tmp_path / ".agents" / "memory"
    hub_before = (memory / "hubs" / "feedback.md").read_bytes()

    result = runner.invoke(app, ["capture", "--type", "feedback", "--text", "body", "--description", description])

    assert result.exit_code == 2
    assert message in result.output
    assert list((memory / "feedback").glob("*.md")) == []
    assert (memory / "hubs" / "feedback.md").read_bytes() == hub_before


@pytest.mark.parametrize("mode", ["--promote", "--transcripts"])
def test_capture_description_is_exclusive_with_promote_and_transcripts(
    mode: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(app, ["capture", mode, "--description", "A rule."])

    assert result.exit_code == 2
    assert "--description" in result.output


def test_capture_invalid_type_writes_nothing_and_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(app, ["capture", "--type", "decision", "--text", "some text"])

    assert result.exit_code == 2
    for capture_type in ("feedback", "project", "reference"):
        assert list((tmp_path / ".agents" / "memory" / capture_type).glob("*.md")) == []


def test_capture_missing_text_writes_nothing_and_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(app, ["capture", "--type", "feedback"])

    assert result.exit_code == 2
    assert list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md")) == []


def test_capture_blank_text_writes_nothing_and_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(app, ["capture", "--type", "feedback", "--text", "   "])

    assert result.exit_code == 2
    assert list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md")) == []


def test_capture_slug_collision_writes_second_distinct_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    args = ["capture", "--type", "feedback", "--text", "repeat capture text"]
    first = runner.invoke(app, args)
    second = runner.invoke(app, args)

    assert first.exit_code == 0
    assert second.exit_code == 0
    memory = tmp_path / ".agents" / "memory"
    written = sorted((memory / "feedback").glob("*.md"))
    assert len(written) == 2
    hub = (memory / "hubs" / "feedback.md").read_text(encoding="utf-8")
    assert hub.count("- [") == 2
    assert (memory / "MEMORY.md").read_text(encoding="utf-8") == _MEMORY_MD_STARTER


def _scaffold_source_entry(source_root: Path, filename: str, content: str) -> Path:
    path = source_root / filename
    path.write_text(content, encoding="utf-8")
    return path


def test_capture_promote_confirm_yes_writes_file_and_prints_proposal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "feedback_run_tests_first.md",
        "---\n"
        "name: run-tests-first\n"
        "description: I prefer running the tests before opening a PR.\n"
        "type: feedback\n"
        "---\n"
        "I prefer that contributors run the full test suite before opening a PR.\n",
    )

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="y\n")

    assert result.exit_code == 0
    written = list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md"))
    assert len(written) == 1
    assert written[0].name == "run-tests-first.md"
    content = written[0].read_text(encoding="utf-8")
    assert "I prefer" not in content

    output = _combined_output(result)
    assert "team-relevant" in output
    assert "run-tests-first" in output
    assert "pointer-stub:" in output

    hub = (tmp_path / ".agents" / "memory" / "hubs" / "feedback.md").read_text(encoding="utf-8")
    assert "run-tests-first" in hub
    assert "hubs/feedback.md line:" in output

    # Source is rewritten to a pointer stub (Story 1.4, FR-5), not left untouched; it keeps the original body below
    # its pointer line (Story 46.2).
    source_content = (source_root / "feedback_run_tests_first.md").read_text(encoding="utf-8")
    assert "promoted: true" in source_content
    assert ".agents/memory/feedback/run-tests-first.md" in source_content
    assert source_content.endswith("I prefer that contributors run the full test suite before opening a PR.\n")


def test_capture_promote_reinvocation_after_confirm_reports_nothing_to_promote(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "feedback_run_tests_first.md",
        "---\nname: run-tests-first\ndescription: Run tests first.\ntype: feedback\n---\n"
        "Run the full test suite before opening a PR.\n",
    )

    first = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="y\n")
    assert first.exit_code == 0
    written_after_first = list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md"))
    assert len(written_after_first) == 1

    # Re-invocation: no input needed -- if the code still called
    # typer.confirm() here (nothing promotable), CliRunner would abort.
    second = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)])

    assert second.exit_code == 0
    assert "Nothing to promote" in _combined_output(second)
    written_after_second = list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md"))
    assert written_after_second == written_after_first


def test_capture_promote_confirm_no_writes_nothing_and_exits_0(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "feedback_run_tests_first.md",
        "---\nname: run-tests-first\ndescription: Run tests first.\ntype: feedback\n---\n"
        "Run the full test suite before opening a PR.\n",
    )

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="n\n")

    assert result.exit_code == 0
    assert "Cancelled" in _combined_output(result)
    assert list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md")) == []


def test_capture_promote_mixed_classifications_only_writes_team_relevant(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "feedback_relevant.md",
        "---\nname: relevant\ndescription: A rule worth sharing.\ntype: feedback\n---\n"
        "Always rerender after a feedstock push.\n",
    )
    _scaffold_source_entry(
        source_root,
        "feedback_tone.md",
        "---\nname: tone\ndescription: Keep responses terse.\ntype: feedback\n---\nPersonal tone preference.\n",
    )
    _scaffold_source_entry(
        source_root,
        "feedback_done.md",
        "---\nname: done\ndescription: Already done.\ntype: feedback\npromoted: true\n---\n"
        "Promoted to .agents/memory/feedback/done.md.\n",
    )
    _scaffold_source_entry(
        source_root,
        "feedback_stale.md",
        "---\nname: stale\ndescription: References a dead path.\ntype: feedback\n---\n"
        "See `src/pyforge/scribe/nope.py` for details.\n",
    )

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="y\n")

    assert result.exit_code == 0
    written = list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md"))
    assert len(written) == 1
    assert written[0].name == "relevant.md"


def test_capture_promote_nothing_to_promote_skips_confirm_prompt(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "feedback_tone.md",
        "---\nname: tone\ndescription: Keep responses terse.\ntype: feedback\n---\nBody.\n",
    )

    # No input provided -- if the code incorrectly still called typer.confirm()
    # for an empty proposal, CliRunner would raise/abort for lack of stdin.
    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)])

    assert result.exit_code == 0
    assert "Nothing to promote" in _combined_output(result)


def test_capture_promote_missing_source_dir_writes_nothing_and_exits_2(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(app, ["capture", "--promote", "--source", str(tmp_path / "does-not-exist")])

    assert result.exit_code == 2
    for capture_type in ("feedback", "project", "reference"):
        assert list((tmp_path / ".agents" / "memory" / capture_type).glob("*.md")) == []


def test_capture_promote_mutually_exclusive_with_type_and_text_exits_2(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(
        app,
        ["capture", "--promote", "--type", "feedback", "--text", "some text"],
    )

    assert result.exit_code == 2
    assert list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md")) == []


def _assistant_transcript_line(text: str, *, timestamp: str = "2026-08-20T12:00:00.000Z") -> str:
    entry = {
        "type": "assistant",
        "timestamp": timestamp,
        "message": {"content": [{"type": "text", "text": text}]},
    }
    return json.dumps(entry)


def _scaffold_transcript_entry(transcript_root: Path, filename: str, lines: list[str]) -> Path:
    path = transcript_root / filename
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def test_capture_transcripts_confirm_yes_writes_file_and_prints_proposal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    source_path = _scaffold_transcript_entry(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )
    original_bytes = source_path.read_bytes()

    result = runner.invoke(app, ["capture", "--transcripts", "--source", str(transcript_root)], input="y\n")

    assert result.exit_code == 0
    written = list((tmp_path / ".agents" / "memory" / "project").glob("*.md"))
    assert len(written) == 1
    content = written[0].read_text(encoding="utf-8")
    assert "We decided to use SQLite for the local cache." in content

    output = _combined_output(result)
    assert "session-a.jsonl:L1" in output
    assert "captured:" in output

    hubs = (tmp_path / ".agents" / "memory" / "hubs").glob("*.md")
    assert any("SQLite" in hub.read_text(encoding="utf-8") for hub in hubs)

    # No pointer-stub write-back (unlike --promote): the source transcript
    # is left byte-for-byte unmodified -- it's a historical log, not a
    # directory Scribe owns.
    assert source_path.read_bytes() == original_bytes


def test_capture_transcripts_confirm_no_writes_nothing_and_exits_0(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    _scaffold_transcript_entry(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )

    result = runner.invoke(app, ["capture", "--transcripts", "--source", str(transcript_root)], input="n\n")

    assert result.exit_code == 0
    assert "Cancelled" in _combined_output(result)
    assert list((tmp_path / ".agents" / "memory" / "project").glob("*.md")) == []


def test_capture_transcripts_nothing_to_promote_skips_confirm_prompt(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    _scaffold_transcript_entry(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("Nothing decision-shaped happened in this turn.")],
    )

    # No input provided -- if the code incorrectly still called typer.confirm()
    # for an empty proposal, CliRunner would raise/abort for lack of stdin.
    result = runner.invoke(app, ["capture", "--transcripts", "--source", str(transcript_root)])

    assert result.exit_code == 0
    assert "Nothing to promote" in _combined_output(result)


def test_capture_transcripts_missing_source_dir_writes_nothing_and_exits_2(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(app, ["capture", "--transcripts", "--source", str(tmp_path / "does-not-exist")])

    assert result.exit_code == 2
    for capture_type in ("feedback", "project", "reference"):
        assert list((tmp_path / ".agents" / "memory" / capture_type).glob("*.md")) == []


def test_capture_transcripts_mutually_exclusive_with_promote_exits_2(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(app, ["capture", "--transcripts", "--promote"])

    assert result.exit_code == 2
    for capture_type in ("feedback", "project", "reference"):
        assert list((tmp_path / ".agents" / "memory" / capture_type).glob("*.md")) == []


def test_capture_transcripts_mutually_exclusive_with_type_and_text_exits_2(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(
        app,
        ["capture", "--transcripts", "--type", "feedback", "--text", "some text"],
    )

    assert result.exit_code == 2
    assert list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md")) == []


def test_capture_transcripts_confirm_yes_writes_full_sentence_at_truncation_boundary(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    long_sentence = (
        "We decided to migrate the entire ingestion pipeline from the legacy REST "
        "polling architecture to a fully event-driven Kafka-based system after "
        "benchmarking showed a forty percent reduction in end-to-end latency "
        "during peak load testing."
    )
    assert len(long_sentence) > 120
    _scaffold_transcript_entry(transcript_root, "session-a.jsonl", [_assistant_transcript_line(long_sentence)])

    result = runner.invoke(app, ["capture", "--transcripts", "--source", str(transcript_root)], input="y\n")

    assert result.exit_code == 0
    written = list((tmp_path / ".agents" / "memory" / "project").glob("*.md"))
    assert len(written) == 1
    content = written[0].read_text(encoding="utf-8")
    assert long_sentence in content

    # The printed proposal shows only the truncated snippet -- never the
    # full sentence (Boundaries & Constraints: "quote only a truncated
    # snippet... never the full message"). The permanent captured file
    # (asserted above) is the only place the full sentence appears.
    assert long_sentence not in _combined_output(result)


def test_capture_transcripts_forwards_cap_warnings_to_stderr(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    for name, sentence in (
        ("aaa-old.jsonl", "We decided to archive the oldest ingestion job."),
        ("bbb-mid.jsonl", "We chose to deprecate the legacy webhook retry queue entirely."),
        ("ccc-new.jsonl", "Settled on keeping the build script single-threaded for now."),
    ):
        _scaffold_transcript_entry(transcript_root, name, [_assistant_transcript_line(sentence)])

    real_scan = cli_module.scan_transcripts

    def _scan_with_file_cap(transcript_root_arg, **kwargs):
        return real_scan(transcript_root_arg, max_files=2, memory_root=kwargs["memory_root"])

    monkeypatch.setattr(cli_module, "scan_transcripts", _scan_with_file_cap)

    result = runner.invoke(app, ["capture", "--transcripts", "--source", str(transcript_root)], input="n\n")

    assert result.exit_code == 0
    output = _combined_output(result)
    assert "warning:" in output
    assert "capped" in output
    assert "max_files=2" in output


def test_capture_transcripts_confirm_yes_writes_every_candidate_in_batch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    _scaffold_transcript_entry(
        transcript_root,
        "session-a.jsonl",
        [
            _assistant_transcript_line("We decided to use SQLite for the local cache."),
            _assistant_transcript_line("We chose to deprecate the legacy webhook retry queue entirely."),
        ],
    )

    result = runner.invoke(app, ["capture", "--transcripts", "--source", str(transcript_root)], input="y\n")

    assert result.exit_code == 0
    written = list((tmp_path / ".agents" / "memory" / "project").glob("*.md"))
    assert len(written) == 2
    bodies = {path.read_text(encoding="utf-8") for path in written}
    assert any("SQLite" in body for body in bodies)
    assert any("webhook retry queue" in body for body in bodies)
    assert _combined_output(result).count("captured:") == 2


def test_capture_transcripts_confirm_yes_capture_failure_exits_2_cleanly(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    _scaffold_transcript_entry(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )

    def _boom(*args, **kwargs):
        raise ValueError("simulated capture failure")

    monkeypatch.setattr(cli_module, "capture_write", _boom)

    result = runner.invoke(app, ["capture", "--transcripts", "--source", str(transcript_root)], input="y\n")

    assert result.exit_code == 2
    assert "simulated capture failure" in _combined_output(result)


def test_capture_missing_memory_root_exits_2_and_creates_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """DW-scribe-1-1-2: a checkout with no .agents/memory is refused before any write."""
    monkeypatch.chdir(tmp_path)
    result = runner.invoke(app, ["capture", "--type", "feedback", "--text", "x"])
    assert result.exit_code == 2
    assert "does not exist" in result.output
    assert not (tmp_path / ".claude").exists()


def test_graph_compile_missing_memory_root_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["graph", "compile", "--nightly"])

    assert result.exit_code == 2
    assert not (tmp_path / ".claude" / "data").exists()


def test_graph_compile_happy_path_is_unattended_and_reports_node_count(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    (tmp_path / ".agents" / "memory" / "feedback" / "one.md").write_text(
        '---\nname: "one"\ndescription: "d"\nmetadata:\n  type: feedback\n---\nBody text.\n',
        encoding="utf-8",
    )

    # No input provided -- if compile ever prompted, CliRunner would abort
    # for lack of stdin (the unattended AC).
    result = runner.invoke(app, ["graph", "compile", "--nightly"])

    assert result.exit_code == 0
    assert "compiled 1 node(s)" in _combined_output(result)
    assert (tmp_path / ".claude" / "data" / "pyforge-scribe" / "graph.json").is_file()


def test_graph_compile_overlapping_run_skips_with_exit_0(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 3.3: an overlapping cron firing (or a manual run while the
    nightly is still going) must be a clean exit-0 skip -- never a
    corrupted double-write, never red cron mail."""
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    from pyforge.scribe import compile as compile_module

    store_path = tmp_path / ".claude" / "data" / "pyforge-scribe" / "graph.json"
    with compile_module._compile_lock(store_path):
        result = runner.invoke(app, ["graph", "compile", "--nightly"])

    assert result.exit_code == 0
    assert "skipped" in _combined_output(result)
    assert not store_path.exists()


def test_recall_no_compiled_graph_yet_reports_no_grounded_answer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["recall", "why did we pick X"])

    assert result.exit_code == 0
    assert "no grounded answer found" in _combined_output(result)
    assert not (tmp_path / ".claude").exists()


def test_recall_after_compile_returns_grounded_cited_answer(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    (tmp_path / ".agents" / "memory" / "project" / "kuzu-drop.md").write_text(
        '---\nname: "kuzu-drop"\ndescription: "d"\nmetadata:\n  type: project\n---\n'
        "We dropped Kuzu because it was archived upstream after an acquisition.\n",
        encoding="utf-8",
    )
    compile_result = runner.invoke(app, ["graph", "compile", "--nightly"])
    assert compile_result.exit_code == 0

    result = runner.invoke(app, ["recall", "why did we drop Kuzu"])

    assert result.exit_code == 0
    output = _combined_output(result)
    assert "archived upstream" in output
    assert "[source: .agents/memory/project/kuzu-drop.md]" in output


def test_graph_compile_registers_transcript_surface_and_recall_finds_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """End-to-end proof of Story 3.2 (CAP-2): an un-curated transcript
    decision, present only in a raw session transcript, is registered as a
    compile source and is actually queryable via `scribe recall` --
    exercises `compile_graph()`'s real `default_transcript_root()` default
    wiring through the CLI, not an injected `transcript_root` override."""
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    _scaffold_transcript_entry(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )
    monkeypatch.setattr("pyforge.scribe.compile.default_transcript_root", lambda: transcript_root)

    compile_result = runner.invoke(app, ["graph", "compile", "--nightly"])

    assert compile_result.exit_code == 0
    assert "compiled 1 node(s)" in _combined_output(compile_result)

    result = runner.invoke(app, ["recall", "why sqlite for the cache"])

    assert result.exit_code == 0
    output = _combined_output(result)
    assert "We decided to use SQLite for the local cache." in output
    assert "[source: session-a.jsonl:L1]" in output


def test_recall_unknown_kind_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    result = runner.invoke(app, ["recall", "why", "--kind", "nope"])
    assert result.exit_code == 2
    assert "unknown recall kind" in _combined_output(result)


def test_recall_mode_and_kind_together_exit_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    result = runner.invoke(app, ["recall", "why", "--mode", "planning", "--kind", "doc"])
    assert result.exit_code == 2
    assert "exclusive" in _combined_output(result)


def test_recall_unknown_mode_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    result = runner.invoke(app, ["recall", "why", "--mode", "lexical"])
    assert result.exit_code == 2
    assert "unknown recall mode" in _combined_output(result)


# --- Story 6.1: `scribe index build|report|move-list` -----------------------


def test_index_build_missing_target_reports_zero_and_exits_0(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["index", "build"])

    assert result.exit_code == 0
    assert "indexed 0 code node(s)" in _combined_output(result)


def test_index_build_happy_path_writes_nodes_through_the_store(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")
    fake_nodes = {
        "python:example": {
            "label": "example",
            "source_file": "src/shared/packages/example.py",
            "source_location": "L1",
        }
    }
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule(fake_nodes))

    result = runner.invoke(app, ["index", "build"])

    assert result.exit_code == 0
    assert "indexed 1 code node(s)" in _combined_output(result)
    store_path = tmp_path / ".claude" / "data" / "pyforge-scribe" / "graph.json"
    assert store_path.is_file()
    document = json.loads(store_path.read_text(encoding="utf-8"))
    assert "code:python:example" in document["nodes"]


def test_index_build_graphify_unavailable_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(sys.modules, "graphify", None)  # Story 33.1: absent, whatever the env installs
    monkeypatch.chdir(tmp_path)
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")

    result = runner.invoke(app, ["index", "build"])

    assert result.exit_code == 2


def test_index_report_writes_derived_gitignored_artifact(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    fake_nodes = {"a": {"label": "A", "source_file": "src/shared/packages/a.py"}}
    god = [{"id": "a", "label": "A", "degree": 3}]
    monkeypatch.setattr(
        graphify_module,
        "_import_graphify",
        lambda: _FakeGraphifyModule(fake_nodes, god),
    )

    result = runner.invoke(app, ["index", "report"])

    assert result.exit_code == 0
    report_path = tmp_path / ".claude" / "data" / "pyforge-scribe" / "graph-report.md"
    assert report_path.is_file()
    text = report_path.read_text(encoding="utf-8")
    assert "GRAPH_REPORT" in text
    assert "A (degree=3)" in text


def test_index_report_missing_target_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["index", "report"])

    assert result.exit_code == 2


def test_index_move_list_writes_json_with_findings(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    src = tmp_path / "src" / "platform" / "app.py"
    src.parent.mkdir(parents=True)
    src.write_text("import pyforge.scribe\nimport sys\nsys.path.insert(0, 'x')\n", encoding="utf-8")

    result = runner.invoke(app, ["index", "move-list"])

    assert result.exit_code == 0
    move_list_path = tmp_path / ".claude" / "data" / "pyforge-scribe" / "move-list.json"
    assert move_list_path.is_file()
    document = json.loads(move_list_path.read_text(encoding="utf-8"))
    categories = {f["category"] for f in document["findings"]}
    assert "import_pyforge" in categories
    assert "sys_path_insert" in categories


def test_index_move_list_does_not_require_graphify(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The move-list scan is independent of graphifyy/SCRIBE_GRAPHIFY_EXTRA."""
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["index", "move-list"])

    assert result.exit_code == 0
    assert "0 finding(s)" in _combined_output(result)


# --- Story 6.2: `scribe index refresh` (cocoindex incremental extra) --------


def test_index_refresh_off_by_default_always_rebuilds_both_artifacts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC1: `SCRIBE_COCOINDEX_EXTRA` unset -- behaves like `index build` +
    `index move-list` back to back, every invocation, no fingerprint index."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("SCRIBE_COCOINDEX_EXTRA", raising=False)
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")
    fake_nodes = {
        "python:example": {
            "label": "example",
            "source_file": "src/shared/packages/example.py",
            "source_location": "L1",
        }
    }
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule(fake_nodes))

    first = runner.invoke(app, ["index", "refresh"])
    second = runner.invoke(app, ["index", "refresh"])

    assert first.exit_code == 0
    assert second.exit_code == 0
    for result in (first, second):
        output = _combined_output(result)
        assert "cocoindex extra off, full rebuild" in output
        assert "graphify-ingest (1 node(s))" in output
        assert "move-list (0 finding(s))" in output
    index_path = tmp_path / ".claude" / "data" / "pyforge-scribe" / "cocoindex-index.json"
    assert not index_path.exists()


def test_index_refresh_on_mode_second_run_unchanged_skips_both(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """AC2: two consecutive `index refresh` runs over unchanged sources ->
    zero recompute on the second run."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("SCRIBE_COCOINDEX_EXTRA", "1")
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")
    fake_nodes = {
        "python:example": {
            "label": "example",
            "source_file": "src/shared/packages/example.py",
            "source_location": "L1",
        }
    }
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule(fake_nodes))

    first = runner.invoke(app, ["index", "refresh"])
    assert first.exit_code == 0
    first_output = _combined_output(first)
    assert "refreshed: move-list (0 finding(s)), graphify-ingest (1 node(s))" in first_output
    assert "skipped (unchanged): (none)" in first_output

    second = runner.invoke(app, ["index", "refresh"])

    assert second.exit_code == 0
    second_output = _combined_output(second)
    assert "refreshed: (none)" in second_output
    assert "skipped (unchanged): move-list, graphify-ingest" in second_output


def test_index_refresh_on_mode_one_changed_source_refreshes_only_that_artifact(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC2: exactly one changed source -> exactly one refresh, the other
    derived artifact stays skipped/untouched."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("SCRIBE_COCOINDEX_EXTRA", "1")
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")
    fake_nodes = {
        "python:example": {
            "label": "example",
            "source_file": "src/shared/packages/example.py",
            "source_location": "L1",
        }
    }
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule(fake_nodes))
    # Outside every graphify target (Story 35.1: `src/platform` is one, so an
    # edit there now recomputes graphify-ingest too).
    move_list_source = tmp_path / "tools" / "app.py"
    move_list_source.parent.mkdir(parents=True)
    move_list_source.write_text("x = 1\n", encoding="utf-8")

    assert runner.invoke(app, ["index", "refresh"]).exit_code == 0
    move_list_path = tmp_path / ".claude" / "data" / "pyforge-scribe" / "move-list.json"
    move_list_written_at = move_list_path.stat().st_mtime_ns

    move_list_source.write_text("import pyforge.scribe\n", encoding="utf-8")
    result = runner.invoke(app, ["index", "refresh"])

    assert result.exit_code == 0
    output = _combined_output(result)
    assert "refreshed: move-list (1 finding(s))" in output
    assert "skipped (unchanged): graphify-ingest" in output
    assert move_list_path.stat().st_mtime_ns != move_list_written_at
    document = json.loads(move_list_path.read_text(encoding="utf-8"))
    assert any(f["category"] == "import_pyforge" for f in document["findings"])


def test_index_refresh_graphify_unavailable_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(sys.modules, "graphify", None)  # Story 33.1: absent, whatever the env installs
    monkeypatch.chdir(tmp_path)
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")

    result = runner.invoke(app, ["index", "refresh"])

    assert result.exit_code == 2


def test_index_refresh_cocoindex_unavailable_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """AC/fix: `SCRIBE_COCOINDEX_EXTRA` on but `cocoindex` not installed ->
    a clean exit 2 (`CocoindexUnavailableError`), never an unhandled
    traceback. Deliberately does NOT fake `_import_cocoindex` -- like
    `test_index_refresh_graphify_unavailable_exits_2` it makes the real lazy
    import fail (Story 33.1: `sys.modules["cocoindex"] = None`), so the branch
    runs where cocoindex is installed instead of skipping there."""
    monkeypatch.setitem(sys.modules, "cocoindex", None)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("SCRIBE_COCOINDEX_EXTRA", "1")

    result = runner.invoke(app, ["index", "refresh"])

    assert result.exit_code == 2
    assert "cocoindex" in _combined_output(result).lower()


# --- Story 28.28 (marshal token-economy CAP-5): `index refresh --declare` --


def _write_declare_manifest(cwd: Path, *, sources_a: str = "a.md", sources_b: str = "b.md") -> Path:
    (cwd / sources_a).write_text("a\n", encoding="utf-8")
    (cwd / sources_b).write_text("b\n", encoding="utf-8")
    manifest = {
        "artifacts": [
            {
                "name": "marshal:demo:epic-1-context",
                "sources": [sources_a],
                "output": "out/epic-1-context.md",
            },
            {
                "name": "marshal:demo:epic-1-continuity",
                "sources": [sources_b],
                "output": None,
            },
        ]
    }
    manifest_path = cwd / "manifest.json"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    return manifest_path


def test_index_refresh_declare_first_run_refreshes_all_declared_artifacts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A caller-declared manifest's artifacts are all `refreshed` (never
    seen before), independent of `SCRIBE_COCOINDEX_EXTRA` -- the explicit
    `--declare` invocation is its own opt-in."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("SCRIBE_COCOINDEX_EXTRA", raising=False)
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    manifest_path = _write_declare_manifest(tmp_path)

    result = runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path)])

    assert result.exit_code == 0
    output = _combined_output(result)
    assert "refreshed: marshal:demo:epic-1-context, marshal:demo:epic-1-continuity" in output
    assert "skipped (unchanged): (none)" in output


def test_index_refresh_declare_second_run_unchanged_sources_skips_all(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    manifest_path = _write_declare_manifest(tmp_path)
    assert runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path)]).exit_code == 0

    result = runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path)])

    assert result.exit_code == 0
    output = _combined_output(result)
    assert "refreshed: (none)" in output
    assert "skipped (unchanged): marshal:demo:epic-1-context, marshal:demo:epic-1-continuity" in output


def test_index_refresh_declare_one_changed_source_refreshes_only_that_artifact(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    manifest_path = _write_declare_manifest(tmp_path)
    assert runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path)]).exit_code == 0

    (tmp_path / "a.md").write_text("a changed\n", encoding="utf-8")
    result = runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path)])

    assert result.exit_code == 0
    output = _combined_output(result)
    assert "refreshed: marshal:demo:epic-1-context" in output
    assert "skipped (unchanged): marshal:demo:epic-1-continuity" in output


def test_index_refresh_declare_uses_its_own_index_file_not_the_graph_move_list_one(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The `--declare` path's fingerprint index is namespaced apart from
    `default_cocoindex_index_path` -- it must never read or write
    `cocoindex-index.json`, the graph/move-list index."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    manifest_path = _write_declare_manifest(tmp_path)

    result = runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path)])

    assert result.exit_code == 0
    data_dir = tmp_path / ".claude" / "data" / "pyforge-scribe"
    assert (data_dir / "declared-artifacts-index.json").is_file()
    assert not (data_dir / "cocoindex-index.json").exists()


def test_index_refresh_declare_malformed_json_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    manifest_path = tmp_path / "manifest.json"
    manifest_path.write_text("{not json", encoding="utf-8")

    result = runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path)])

    assert result.exit_code == 2
    assert "not valid JSON" in _combined_output(result)


def test_index_refresh_declare_missing_artifacts_key_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    manifest_path = tmp_path / "manifest.json"
    manifest_path.write_text(json.dumps({}), encoding="utf-8")

    result = runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path)])

    assert result.exit_code == 2
    assert "no non-empty 'artifacts' list" in _combined_output(result)


def test_index_refresh_declare_malformed_entry_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    manifest_path = tmp_path / "manifest.json"
    manifest_path.write_text(json.dumps({"artifacts": [{"sources": ["a.md"]}]}), encoding="utf-8")

    result = runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path)])

    assert result.exit_code == 2
    assert "malformed artifact entry" in _combined_output(result)


def test_index_refresh_declare_missing_manifest_file_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["index", "refresh", "--declare", str(tmp_path / "does-not-exist.json")])

    assert result.exit_code == 2
    assert "could not read declare manifest" in _combined_output(result)


def test_index_refresh_declare_cocoindex_unavailable_exits_2(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Mirrors `test_index_refresh_cocoindex_unavailable_exits_2` -- a
    `--declare` run needs the real `cocoindex` package exactly as much as
    the built-in path does, even though it never consults
    `SCRIBE_COCOINDEX_EXTRA`."""
    monkeypatch.setitem(sys.modules, "cocoindex", None)  # Story 33.1: absent, whatever the env installs
    monkeypatch.chdir(tmp_path)
    manifest_path = _write_declare_manifest(tmp_path)

    result = runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path)])

    assert result.exit_code == 2
    assert "cocoindex" in _combined_output(result).lower()


# --- Story 35.1: refresh fingerprints every graphify target; errors exit 2 ---


def test_index_refresh_fingerprints_every_graphify_target(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Defect 2: with no `--target`, an edit under any target the ingest walks recomputes graphify-ingest."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("SCRIBE_COCOINDEX_EXTRA", "1")
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    fake_nodes = {
        "python:example": {
            "label": "example",
            "source_file": "src/shared/packages/example.py",
            "source_location": "L1",
        }
    }
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule(fake_nodes))
    assert len(graphify_module.DEFAULT_GRAPHIFY_TARGETS) == 3
    for rel in graphify_module.DEFAULT_GRAPHIFY_TARGETS:
        (tmp_path / rel).mkdir(parents=True)
        (tmp_path / rel / "example.py").write_text("x = 1\n", encoding="utf-8")

    assert runner.invoke(app, ["index", "refresh"]).exit_code == 0

    for rel in graphify_module.DEFAULT_GRAPHIFY_TARGETS:
        (tmp_path / rel / "edited.py").write_text("y = 2\n", encoding="utf-8")
        result = runner.invoke(app, ["index", "refresh"])
        assert result.exit_code == 0
        refreshed = _combined_output(result).split("skipped (unchanged):")[0]
        assert "graphify-ingest" in refreshed, f"an edit under {rel.as_posix()} read unchanged"

    settled = runner.invoke(app, ["index", "refresh"])
    assert "skipped (unchanged): move-list, graphify-ingest" in _combined_output(settled)


def test_index_refresh_absent_graphify_target_is_not_a_missing_source(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 35.1: a named target the tree lacks is skipped, as the ingest skips it, and one that appears is a change."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("SCRIBE_COCOINDEX_EXTRA", "1")
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule({}))
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")

    first = runner.invoke(app, ["index", "refresh"])
    assert first.exit_code == 0
    assert "does not exist" not in _combined_output(first)

    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "tool.py").write_text("y = 2\n", encoding="utf-8")
    second = runner.invoke(app, ["index", "refresh"])
    assert "graphify-ingest" in _combined_output(second).split("skipped (unchanged):")[0]


def test_capture_lock_timeout_exits_2_without_a_traceback(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Defect 4: the capture lock's `TimeoutError` is one line on stderr and exit 2."""
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    def _locked_out(*args, **kwargs):
        raise TimeoutError("timed out waiting for capture lock: /tmp/pyforge-scribe-x.lock")

    monkeypatch.setattr(cli_module, "capture_write", _locked_out)

    result = runner.invoke(app, ["capture", "--type", "project", "--text", "a decision"])

    assert result.exit_code == 2
    assert isinstance(result.exception, SystemExit)
    output = _combined_output(result)
    assert "timed out waiting for capture lock" in output
    assert "Traceback" not in output


@pytest.mark.parametrize(
    "argv",
    [
        ["recall", "anything"],
        ["graph", "compile"],
        ["index", "build"],
        ["index", "refresh"],
    ],
)
def test_graph_store_plugin_error_exits_2_without_a_traceback(
    argv: list[str], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Defect 4: a `PluginError` from `open_graph_store` is one line on stderr and exit 2."""
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    monkeypatch.delenv("SCRIBE_COCOINDEX_EXTRA", raising=False)
    monkeypatch.setenv("PYFORGE_GRAPHSTORE_OWNER", "nobody-owns-this")
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule({}))

    result = runner.invoke(app, argv)

    assert result.exit_code == 2
    assert isinstance(result.exception, SystemExit)
    output = _combined_output(result)
    assert "nobody-owns-this" in output
    assert "Traceback" not in output


def test_index_refresh_on_mode_plugin_error_exits_2_without_a_traceback(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Defect 4, the cocoindex-on path: the derive step's `PluginError` leaves the same way."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("SCRIBE_COCOINDEX_EXTRA", "1")
    monkeypatch.setenv("PYFORGE_GRAPHSTORE_OWNER", "nobody-owns-this")
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule({}))

    result = runner.invoke(app, ["index", "refresh"])

    assert result.exit_code == 2
    assert isinstance(result.exception, SystemExit)
    assert "nobody-owns-this" in _combined_output(result)


def test_capture_promote_lock_timeout_exits_2_without_a_traceback(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Defect 4, the `--promote` path: it writes through the same locked `capture()`."""
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "feedback_run_tests_first.md",
        "---\n"
        "name: run-tests-first\n"
        "description: I prefer running the tests before opening a PR.\n"
        "type: feedback\n"
        "---\n"
        "I prefer that contributors run the full test suite before opening a PR.\n",
    )

    def _locked_out(*args, **kwargs):
        raise TimeoutError("timed out waiting for capture lock: /tmp/pyforge-scribe-x.lock")

    monkeypatch.setattr(promote_module, "capture_write", _locked_out)

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="y\n")

    assert result.exit_code == 2
    assert isinstance(result.exception, SystemExit)
    output = _combined_output(result)
    assert "timed out waiting for capture lock" in output
    assert "Traceback" not in output
    assert list((tmp_path / ".agents" / "memory" / "feedback").glob("*.md")) == []


@pytest.mark.parametrize(
    ("argv", "cocoindex"),
    [
        (["graph", "compile"], False),
        (["index", "build"], False),
        (["index", "refresh"], False),
        (["index", "refresh"], True),
    ],
)
def test_graph_store_lock_timeout_exits_2_without_a_traceback(
    argv: list[str], cocoindex: bool, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Defect 4: the flat-file store's commit lock `TimeoutError` is one line on stderr and exit 2."""
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    monkeypatch.delenv("PYFORGE_GRAPHSTORE_OWNER", raising=False)
    if cocoindex:
        monkeypatch.setenv("SCRIBE_COCOINDEX_EXTRA", "1")
        monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    else:
        monkeypatch.delenv("SCRIBE_COCOINDEX_EXTRA", raising=False)
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule({}))

    def _locked_out(self) -> None:
        raise TimeoutError("timed out waiting for graph-store lock: /tmp/graph.json.lock")

    monkeypatch.setattr(FlatFileGraphStore, "commit", _locked_out)

    result = runner.invoke(app, argv)

    assert result.exit_code == 2
    assert isinstance(result.exception, SystemExit)
    output = _combined_output(result)
    assert "timed out waiting for graph-store lock" in output
    assert "Traceback" not in output


# --- Story 46.2 (SCRIBE-CAP-40): refusals, the proposal's classes and its hub ----------------------------------------


def _token() -> str:
    """A secret-shaped value assembled at run time, so no file of the repository holds one."""
    return "gh" + "p_" + "aB1" * 14


def _memory_tree(root: Path) -> dict[str, bytes]:
    return {str(p.relative_to(root)): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def test_capture_text_with_a_secret_exits_2_naming_the_pattern_and_writes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    memory = _scaffold_memory_root(tmp_path)
    before = _memory_tree(memory)

    result = runner.invoke(
        app, ["capture", "--type", "feedback", "--text", f"Log in with {_token()}.", "--description", "Log in."]
    )

    assert result.exit_code == 2
    output = _combined_output(result)
    assert "github-token" in output
    assert "the text matches" in output
    assert _token() not in output
    assert _memory_tree(memory) == before


def test_capture_description_with_a_secret_exits_2_naming_the_pattern_and_writes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    memory = _scaffold_memory_root(tmp_path)
    before = _memory_tree(memory)

    result = runner.invoke(
        app, ["capture", "--type", "feedback", "--text", "Log in.", "--description", f"Token {_token()}"]
    )

    assert result.exit_code == 2
    output = _combined_output(result)
    assert "the description matches the 'github-token'" in output
    assert _token() not in output
    assert _memory_tree(memory) == before


def test_capture_promote_of_a_note_with_a_secret_exits_2_before_the_proposal_and_writes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    memory = _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    leaky = _scaffold_source_entry(
        source_root,
        "feedback_leaky.md",
        f"---\nname: leaky\ndescription: A rule.\ntype: feedback\n---\nLog in with {_token()} first.\n",
    )
    before, source_before = _memory_tree(memory), leaky.read_bytes()

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="y\n")

    assert result.exit_code == 2
    output = _combined_output(result)
    assert "feedback_leaky.md: the note matches the 'github-token' secret pattern (line 6)" in output
    assert _token() not in output  # the proposal, which would print the text, was never shown
    assert "Write these promotions?" not in output
    assert _memory_tree(memory) == before
    assert leaky.read_bytes() == source_before


def test_capture_promote_proposal_names_each_class_and_the_hub_the_rule_files_under(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    memory = _scaffold_memory_root(tmp_path)
    (memory / "hubs" / "widget-builds.md").write_text(
        "# Widget builds\n\nRead when: editing the widget pipeline, or reading a widget build log.\n\n## Entries\n",
        encoding="utf-8",
    )
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "feedback_widget_log.md",
        "---\nname: widget-log\ndescription: Read the widget build log before editing the widget pipeline.\n"
        "type: feedback\n---\nThe widget build log names the failing step.\n",
    )
    _scaffold_source_entry(
        source_root,
        "project_landing.md",
        '---\nname: landing\ndescription: "PR #4242 merged (merge `0ab12cd34e`)"\nmetadata:\n  type: project\n---\nMerged.\n',
    )
    _scaffold_source_entry(
        source_root,
        "project_state.md",
        '---\nname: state\ndescription: "DONE: finished"\nmetadata:\n  type: project\n---\nFinished.\n',
    )

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="y\n")

    assert result.exit_code == 0, _combined_output(result)
    output = _combined_output(result)
    assert "[receipt] project_landing.md -- description-is-a-receipt" in output
    assert "[spent] project_state.md -- finished-status" in output
    assert "hubs/widget-builds.md line:" in output
    assert "hub chosen by:" in output
    hub = (memory / "hubs" / "widget-builds.md").read_text(encoding="utf-8")
    assert "[widget-log](../feedback/widget-log.md)" in hub.split("## Entries")[1]
    assert "- [" not in (memory / "hubs" / "feedback.md").read_text(encoding="utf-8")


def test_capture_transcripts_leaves_out_a_candidate_with_a_secret_and_warns_naming_the_pattern(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A transcript is a log the package must never mutate, so a candidate that holds a secret cannot be cleaned at
    its source: it is left out, with a warning, and the clean candidates still land."""
    monkeypatch.chdir(tmp_path)
    memory = _scaffold_memory_root(tmp_path)
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    _scaffold_transcript_entry(
        transcript_root,
        "session-a.jsonl",
        [
            _assistant_transcript_line(f"We decided to use {_token()} for the registry login."),
            _assistant_transcript_line(
                "We decided to use SQLite for the local cache.", timestamp="2026-08-20T12:01:00.000Z"
            ),
        ],
    )

    result = runner.invoke(app, ["capture", "--transcripts", "--source", str(transcript_root)], input="y\n")

    assert result.exit_code == 0, _combined_output(result)
    output = _combined_output(result)
    assert "session-a.jsonl:L1" in output
    assert "github-token" in output
    assert _token() not in output
    written = list((memory / "project").glob("*.md"))
    assert len(written) == 1
    assert "SQLite" in written[0].read_text(encoding="utf-8")
    assert _token() not in "".join(p.read_text(encoding="utf-8") for p in memory.rglob("*.md"))


@pytest.mark.parametrize("mode", ["capture", "promote", "transcripts"])
def test_a_secret_table_that_cannot_be_read_refuses_with_exit_2_and_no_traceback(
    mode: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A gate that cannot read its rules does not pass: every writing path exits 2 and writes nothing."""
    import pyforge.scribe.secret_scan as secret_scan_module

    monkeypatch.chdir(tmp_path)
    memory = _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "feedback_rule.md",
        "---\nname: rule\ndescription: A rule.\ntype: feedback\n---\nRun the tests first.\n",
    )
    _scaffold_transcript_entry(
        source_root, "session-a.jsonl", [_assistant_transcript_line("We decided to use SQLite for the local cache.")]
    )

    def _unreadable(*args, **kwargs):
        raise secret_scan_module.SecretTableUnavailableError("cannot read the secret-pattern table in keys.py: gone")

    monkeypatch.setattr(secret_scan_module, "load_patterns", _unreadable)
    argv = {
        "capture": ["capture", "--type", "feedback", "--text", "Run the tests first.", "--description", "A rule."],
        "promote": ["capture", "--promote", "--source", str(source_root)],
        "transcripts": ["capture", "--transcripts", "--source", str(source_root)],
    }[mode]
    before = _memory_tree(memory)

    result = runner.invoke(app, argv, input="y\n")

    assert result.exit_code == 2
    assert isinstance(result.exception, SystemExit)
    output = _combined_output(result)
    assert "cannot read the secret-pattern table" in output
    assert "Traceback" not in output
    assert _memory_tree(memory) == before


def test_capture_promote_proposal_names_the_opt_out_that_kept_a_note(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "project_done_stories.md",
        '---\nname: done-stories\ndescription: "DONE stories are read from the ledger"\nmetadata:\n  type: project\n'
        "promote: true\n---\nRead the ledger.\n",
    )

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="n\n")

    assert result.exit_code == 0
    assert (
        "[team-relevant] project_done_stories.md -- passes the team-relevance test "
        "(receipt and spent checks skipped: promote: true)"
    ) in _combined_output(result)


def test_capture_enforcement_flag_writes_the_enforcement_line(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    memory = _scaffold_memory_root(tmp_path)

    result = runner.invoke(
        app,
        [
            "capture",
            "--type",
            "feedback",
            "--text",
            "Never merge with --rebase.",
            "--description",
            "Merge with --merge",
            "--enforcement",
            "hook -- gh-pr-merge-rebase denial",
        ],
    )

    assert result.exit_code == 0, _combined_output(result)
    written = next((memory / "feedback").glob("*.md")).read_text(encoding="utf-8")
    assert written.endswith("Never merge with --rebase.\n\nEnforcement: hook — gh-pr-merge-rebase denial\n")


def test_capture_without_the_enforcement_flag_writes_the_prose_default_for_feedback_only(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    memory = _scaffold_memory_root(tmp_path)

    feedback = runner.invoke(app, ["capture", "--type", "feedback", "--text", "A rule.", "--description", "The rule"])
    project = runner.invoke(app, ["capture", "--type", "project", "--text", "A ruling.", "--description", "The ruling"])

    assert feedback.exit_code == 0 and project.exit_code == 0
    assert (
        next((memory / "feedback").glob("*.md"))
        .read_text(encoding="utf-8")
        .endswith("\n\nEnforcement: prose — The rule\n")
    )
    assert "Enforcement:" not in next((memory / "project").glob("*.md")).read_text(encoding="utf-8")


def test_capture_enforcement_that_is_not_a_tier_exits_2_and_writes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    memory = _scaffold_memory_root(tmp_path)
    before = _memory_tree(memory)

    result = runner.invoke(app, ["capture", "--type", "feedback", "--text", "A rule.", "--enforcement", "advice — x"])

    assert result.exit_code == 2
    assert "detector, hook, prose" in _combined_output(result)
    assert _memory_tree(memory) == before


@pytest.mark.parametrize("mode", ["--promote", "--transcripts"])
def test_capture_enforcement_is_exclusive_with_promote_and_transcripts(
    mode: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)

    result = runner.invoke(app, ["capture", mode, "--enforcement", "prose — x"])

    assert result.exit_code == 2
    assert "mutually exclusive" in _combined_output(result)
    assert "--enforcement" in _combined_output(result)


def test_capture_promote_proposal_shows_the_enforcement_line_a_feedback_record_will_end_with(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "feedback_run_tests_first.md",
        "---\nname: run-tests-first\ndescription: Run tests first.\ntype: feedback\n---\nRun the full suite first.\n",
    )

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="n\n")

    assert result.exit_code == 0
    assert "Enforcement: prose — Run tests first." in _combined_output(result)


def test_capture_promote_names_an_unreadable_note_and_proposes_the_rest(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    (source_root / "feedback_binary.md").write_bytes(b"\xff\xfe not utf-8")
    _scaffold_source_entry(
        source_root,
        "feedback_fine.md",
        "---\nname: fine\ndescription: A rule.\ntype: feedback\n---\nRun the tests first.\n",
    )

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="n\n")

    assert result.exit_code == 0
    output = _combined_output(result)
    assert "[stale] feedback_binary.md -- unreadable: " in output
    assert "[team-relevant] feedback_fine.md" in output


def test_capture_promote_proposal_shows_exactly_one_enforcement_line_per_feedback_note(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A note that already carries the line is previewed with it once; one without gets the default, once."""
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    _scaffold_source_entry(
        source_root,
        "feedback_a_with.md",
        "---\nname: with\ndescription: With a line.\ntype: feedback\n---\nRule one.\n\nEnforcement: prose - its own\n",
    )
    _scaffold_source_entry(
        source_root,
        "feedback_b_without.md",
        "---\nname: without\ndescription: Without a line.\ntype: feedback\n---\nRule two.\n",
    )

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="n\n")

    assert result.exit_code == 0
    lines = [line.strip() for line in result.output.splitlines() if "Enforcement:" in line]
    assert lines == ["Enforcement: prose \u2014 its own", "Enforcement: prose \u2014 Without a line."]


def test_capture_promote_with_a_bad_enforcement_line_in_one_note_exits_2_naming_it_and_writes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    memory = _scaffold_memory_root(tmp_path)
    source_root = tmp_path / "source"
    source_root.mkdir()
    for name, body in (
        ("feedback_a_first.md", "Rule one.\n"),
        ("feedback_b_bad.md", "Rule two.\n\nEnforcement: none\n"),
        ("feedback_c_last.md", "Rule three.\n"),
    ):
        _scaffold_source_entry(source_root, name, f"---\nname: x\ndescription: A rule.\ntype: feedback\n---\n{body}")
    before = _memory_tree(memory)
    sources_before = {p.name: p.read_bytes() for p in source_root.glob("*.md")}

    result = runner.invoke(app, ["capture", "--promote", "--source", str(source_root)], input="y\n")

    assert result.exit_code == 2
    assert "feedback_b_bad.md" in _combined_output(result)
    assert _memory_tree(memory) == before
    assert {p.name: p.read_bytes() for p in source_root.glob("*.md")} == sources_before


# --- steward Story 22.7: every scribe command takes --format and --json ------------------------------------------


_JSON_SPELLINGS = pytest.mark.parametrize("spelling", [["--format", "json"], ["--json"]])


def _one_object(result) -> dict:
    assert result.exit_code == 0, _combined_output(result)
    payload = json.loads(result.stdout)
    assert isinstance(payload, dict)
    return payload


@_JSON_SPELLINGS
def test_capture_in_json_names_the_record_written(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    argv = ["capture", "--type", "project", "--text", "ADR-005b: in-house gateway replaces LiteLLM"]

    text = runner.invoke(app, argv)
    payload = _one_object(
        runner.invoke(app, ["capture", "--type", "project", "--text", "ADR-006: a second", *spelling])
    )

    written = sorted((tmp_path / ".agents" / "memory" / "project").glob("*.md"))
    assert len(written) == 2
    assert set(payload) == {"captured"}
    assert (tmp_path / payload["captured"]).resolve() in written
    assert "ADR-006" in Path(payload["captured"]).read_text(encoding="utf-8")
    (first,) = [path for path in written if path != (tmp_path / payload["captured"]).resolve()]
    assert text.stdout == f"captured: .agents/memory/project/{first.name}\n"
    assert first.name.startswith("adr-005b-")


@_JSON_SPELLINGS
def test_capture_in_json_refuses_the_interactive_flows(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    before = sorted(tmp_path.rglob("*"))

    for flow in ("--promote", "--transcripts"):
        result = runner.invoke(app, ["capture", flow, "--source", str(tmp_path), *spelling])
        assert result.exit_code == 2
        assert result.stdout == ""
        assert "interactive" in _combined_output(result)
    assert sorted(tmp_path.rglob("*")) == before


@_JSON_SPELLINGS
def test_a_json_failure_prints_nothing_on_stdout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)

    result = runner.invoke(app, ["index", "refresh", "--declare", "missing.json", *spelling])

    assert result.exit_code == 2
    assert result.stdout == ""
    assert "could not read declare manifest missing.json" in _combined_output(result)


@_JSON_SPELLINGS
def test_graph_compile_in_json_names_its_counts_and_store(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    (tmp_path / ".agents" / "memory" / "feedback" / "one.md").write_text(
        '---\nname: "one"\ndescription: "d"\nmetadata:\n  type: feedback\n---\nBody text.\n',
        encoding="utf-8",
    )

    text = runner.invoke(app, ["graph", "compile", "--nightly"])
    payload = _one_object(runner.invoke(app, ["graph", "compile", "--nightly", *spelling]))

    assert set(payload) == {"node_count", "invalidated_count", "stale_count", "store_path", "warnings", "skipped"}
    assert payload["node_count"] == 1 and payload["skipped"] is None
    assert text.stdout == (
        f"compiled {payload['node_count']} node(s), 0 invalidated, {payload['stale_count']} stale -> "
        f"{payload['store_path']}\n"
    )


def test_graph_compile_in_json_reports_an_overlapping_run_as_skipped(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    from pyforge.scribe import compile as compile_module

    store_path = tmp_path / ".claude" / "data" / "pyforge-scribe" / "graph.json"
    with compile_module._compile_lock(store_path):
        payload = _one_object(runner.invoke(app, ["graph", "compile", "--json"]))

    assert payload["skipped"] and payload["node_count"] is None


@_JSON_SPELLINGS
def test_recall_in_json_carries_the_answer_and_its_citation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    _scaffold_memory_root(tmp_path)
    (tmp_path / ".agents" / "memory" / "project" / "kuzu-drop.md").write_text(
        '---\nname: "kuzu-drop"\ndescription: "d"\nmetadata:\n  type: project\n---\n'
        "We dropped Kuzu because it was archived upstream after an acquisition.\n",
        encoding="utf-8",
    )
    assert runner.invoke(app, ["graph", "compile", "--nightly"]).exit_code == 0

    text = runner.invoke(app, ["recall", "why did we drop Kuzu"])
    payload = _one_object(runner.invoke(app, ["recall", "why did we drop Kuzu", *spelling]))
    missing = _one_object(runner.invoke(app, ["recall", "zzz qqq unrelated", *spelling]))

    assert payload == {"grounded": True, "answer": payload["answer"], "citation": ".agents/memory/project/kuzu-drop.md"}
    assert text.stdout == f"{payload['answer']}\n[source: {payload['citation']}]\n"
    assert missing == {"grounded": False, "answer": None, "citation": None}


@_JSON_SPELLINGS
def test_index_build_in_json_names_the_count_and_the_store(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)

    text = runner.invoke(app, ["index", "build"])
    payload = _one_object(runner.invoke(app, ["index", "build", *spelling]))

    assert set(payload) == {"indexed", "store_path", "warnings"}
    assert text.stdout == f"indexed {payload['indexed']} code node(s) -> {payload['store_path']}\n"


@_JSON_SPELLINGS
def test_index_report_in_json_names_the_file_written(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "src" / "shared" / "packages").mkdir(parents=True)
    fake_nodes = {"a": {"label": "A", "source_file": "src/shared/packages/a.py"}}
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule(fake_nodes))

    text = runner.invoke(app, ["index", "report"])
    payload = _one_object(runner.invoke(app, ["index", "report", *spelling]))

    assert set(payload) == {"wrote"}
    assert text.stdout == f"wrote {payload['wrote']}\n"


@_JSON_SPELLINGS
def test_index_move_list_in_json_names_the_file_and_the_count(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)

    text = runner.invoke(app, ["index", "move-list"])
    payload = _one_object(runner.invoke(app, ["index", "move-list", *spelling]))

    assert payload == {"wrote": payload["wrote"], "findings": 0}
    assert text.stdout == f"wrote {payload['wrote']} (0 finding(s))\n"


@_JSON_SPELLINGS
def test_index_refresh_in_json_names_what_it_refreshed_and_skipped(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, spelling: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("SCRIBE_COCOINDEX_EXTRA", raising=False)
    (tmp_path / "src" / "shared" / "packages").mkdir(parents=True)
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule({}))

    text = runner.invoke(app, ["index", "refresh"])
    payload = _one_object(runner.invoke(app, ["index", "refresh", *spelling]))

    assert payload == {
        "mode": "full-rebuild",
        "refreshed": ["graphify-ingest", "move-list"],
        "skipped": [],
        "counts": {"graphify-ingest": 0, "move-list": 0},
        "index_path": None,
        "warnings": [],
    }
    assert text.stdout == (
        "refreshed: graphify-ingest (0 node(s)), move-list (0 finding(s)) -- cocoindex extra off, full rebuild\n"
    )


def test_index_refresh_declared_in_json_names_its_index(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    manifest_path = _write_declare_manifest(tmp_path)

    payload = _one_object(runner.invoke(app, ["index", "refresh", "--declare", str(manifest_path), "--json"]))

    assert payload["mode"] == "declared"
    assert payload["refreshed"] == ["marshal:demo:epic-1-context", "marshal:demo:epic-1-continuity"]
    assert payload["skipped"] == [] and payload["counts"] == {}
    assert payload["index_path"].endswith("declared-artifacts-index.json")


def test_index_refresh_incremental_in_json_names_what_it_skipped(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("SCRIBE_COCOINDEX_EXTRA", "1")
    monkeypatch.setattr(cocoindex_module, "_import_cocoindex", lambda: _FakeCocoindexModule())
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "example.py").write_text("x = 1\n", encoding="utf-8")
    fake_nodes = {"python:example": {"label": "example", "source_file": "src/shared/packages/example.py"}}
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule(fake_nodes))

    text = runner.invoke(app, ["index", "refresh"])
    payload = _one_object(runner.invoke(app, ["index", "refresh", "--json"]))

    assert payload == {
        "mode": "incremental",
        "refreshed": [],
        "skipped": ["move-list", "graphify-ingest"],
        "counts": {},
        "index_path": payload["index_path"],
        "warnings": [],
    }
    assert text.stdout == (
        "refreshed: move-list (0 finding(s)), graphify-ingest (1 node(s)); skipped (unchanged): (none) -> "
        f"{payload['index_path']}\n"
    )


class _ChattyGraphifyModule(_FakeGraphifyModule):
    """graphify's own extract prints its cache progress to stdout, as the real library does."""

    def extract(self, files, cache_root=None, root=None, parallel=True):
        print("AST cache: 0/1 files served from cache (0%); 1 to extract")
        return super().extract(files, cache_root=cache_root, root=root, parallel=parallel)


@pytest.mark.parametrize("argv", [["index", "build"], ["index", "report"], ["index", "refresh"], ["graph", "compile"]])
def test_json_stdout_holds_only_the_object_when_graphify_prints_its_progress(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, argv: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("SCRIBE_GRAPHIFY_EXTRA", "1")
    _scaffold_memory_root(tmp_path)
    target = tmp_path / "src" / "shared" / "packages"
    target.mkdir(parents=True)
    (target / "a.py").write_text("x = 1\n", encoding="utf-8")
    fake_nodes = {"python:a": {"label": "a", "source_file": "src/shared/packages/a.py", "source_location": "L1"}}
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _ChattyGraphifyModule(fake_nodes))

    payload = _one_object(runner.invoke(app, [*argv, "--json"]))
    text = runner.invoke(app, argv)

    assert payload
    assert text.exit_code == 0
    assert text.stdout.startswith("AST cache: 0/1 files served from cache (0%); 1 to extract\n")
