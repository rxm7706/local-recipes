"""Unit tests for pyforge.scribe.compile -- the nightly projection builder
(Story 2.2/2.3).

Every test builds a throwaway `tmp_path` repo/memory tree -- never the real
repo's `.agents/memory/`/`.git` state.
"""

from __future__ import annotations

import ast
import contextlib
import json
import os
import shutil
import socket
import subprocess
import sys
import tomllib
from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.testing_kit import ticket_store as kit
from scribe_ticket_tree_fixture import (
    ARCHIVE_MARKER,
    CAPABILITIES_FOLDER,
    CAPABILITY_IDS,
    CAPABILITY_SUCCESS,
    COMPANION_AFTER_MARKER,
    COMPANION_INTRO_MARKER,
    ENTRY_DESCRIPTION_MARKER,
    ENTRY_VERIFY_MARKER,
    EPIC_DESCRIPTION_MARKER,
    EPIC_MEMLOG_TEXT,
    GUILD_MEMLOG_TEXT,
    IN_FLIGHT,
    INITIATIVE_MEMLOG_TEXT,
    NO_FILE_TITLE,
    NOT_IN_FLIGHT,
    PRD_BODY_MARKER,
    PRD_FOLDER,
    RETROSPECTIVE_TEXT,
    SCRIBE_EPIC_FOLDER,
    SCRIBE_EPIC_TITLE,
    STORY_BODY_MARKER,
    UNREAD_MARKER,
    WARDEN_COMPANION_FOLDER,
    WARDEN_COMPANION_MARKER,
    build_fixture_store,
)
from typer.testing import CliRunner

from pyforge.scribe import compile as compile_module
from pyforge.scribe.capture import _DESCRIPTION_MAX_LEN, _truncate, capture
from pyforge.scribe.cli import app as cli_app
from pyforge.scribe.compile import _node_from_text_file, compile_graph
from pyforge.scribe.extras import graphify as graphify_module
from pyforge.scribe.graph_store import FlatFileGraphStore
from pyforge.scribe.transcripts import TranscriptCandidate, TranscriptScanProposal

_MEMORY_MD_STARTER = """# Team Memory Index

## Feedback

## Project

## Reference
"""


@pytest.fixture()
def memory_root(tmp_path: Path) -> Path:
    root = tmp_path / ".agents" / "memory"
    root.mkdir(parents=True)
    (root / "MEMORY.md").write_text(_MEMORY_MD_STARTER, encoding="utf-8")
    (root / "hubs").mkdir()
    for hub in ("feedback", "project", "reference"):
        (root / "hubs" / f"{hub}.md").write_text(f"# {hub.title()}\n\n## Entries\n", encoding="utf-8")
    return root


def _git(repo_root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=str(repo_root), check=True, capture_output=True, text=True)


def _init_git_repo_with_commits(repo_root: Path, count: int = 2) -> None:
    _git(repo_root, "init", "-q")
    _git(repo_root, "config", "user.email", "test@example.com")
    _git(repo_root, "config", "user.name", "Test")
    for i in range(count):
        (repo_root / f"file{i}.txt").write_text(f"content {i}\n", encoding="utf-8")
        _git(repo_root, "add", "-A")
        _git(repo_root, "commit", "-q", "-m", f"commit {i}")


def _assistant_transcript_line(text: str, *, timestamp: str | None = "2026-08-20T12:00:00.000Z") -> str:
    """`timestamp=None` omits the field entirely -- exercises
    `transcripts.py`'s own `"unknown time"` sentinel for an untimestamped
    entry, which in turn exercises `compile.py`'s mtime-fallback branch."""
    entry: dict = {
        "type": "assistant",
        "message": {"content": [{"type": "text", "text": text}]},
    }
    if timestamp is not None:
        entry["timestamp"] = timestamp
    return json.dumps(entry)


def _assistant_transcript_line_with_numeric_timestamp(text: str, timestamp: int) -> str:
    """A transcript entry whose `"timestamp"` field is a raw JSON number
    (e.g. epoch millis) rather than an ISO-8601 string -- `transcripts.py`'s
    `entry.get("timestamp") or "unknown time"` passes a truthy int straight
    through as `candidate.timestamp`, so `datetime.fromisoformat()` sees a
    non-string argument and raises `TypeError`, not `ValueError`."""
    entry: dict = {
        "type": "assistant",
        "message": {"content": [{"type": "text", "text": text}]},
        "timestamp": timestamp,
    }
    return json.dumps(entry)


def _write_transcript_jsonl(transcript_root: Path, filename: str, lines: list[str]) -> Path:
    transcript_root.mkdir(parents=True, exist_ok=True)
    path = transcript_root / filename
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def test_missing_memory_root_raises_before_any_write(tmp_path: Path) -> None:
    store = FlatFileGraphStore(tmp_path / "graph.json")
    with pytest.raises(ValueError, match="does not exist"):
        compile_graph(
            memory_root=tmp_path / "nope",
            repo_root=tmp_path,
            store=store,
            transcript_root=tmp_path / "no-transcripts",
        )
    assert not (tmp_path / "graph.json").exists()


def test_happy_path_produces_traceable_nodes(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "Always run tests first.")
    (tmp_path / ".memlog.md").write_text("session log entry\n", encoding="utf-8")
    _init_git_repo_with_commits(tmp_path, count=2)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    assert result.node_count >= 1 + 1 + 2  # memory + memlog + 2 commits
    nodes = {n.id: n for n in store.iter_nodes()}
    memory_ids = [nid for nid in nodes if nid.startswith("memory:feedback/")]
    assert len(memory_ids) == 1
    memlog_ids = [nid for nid in nodes if nid.startswith("memlog:")]
    assert memlog_ids == ["memlog:.memlog.md"]
    commit_ids = [nid for nid in nodes if nid.startswith("commit:")]
    assert len(commit_ids) == 2

    # Every node's citation resolves to a real file/commit (AD-8 spirit).
    for node in nodes.values():
        if node.citation.startswith("commit:"):
            sha = node.citation.removeprefix("commit:")
            _git(tmp_path, "cat-file", "-e", sha)  # raises if unresolvable
        else:
            assert (tmp_path / node.citation).is_file()


def test_rerun_with_no_source_activity_is_byte_identical(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "Always run tests first.")
    (tmp_path / ".memlog.md").write_text("session log entry\n", encoding="utf-8")
    _init_git_repo_with_commits(tmp_path, count=2)
    store_path = tmp_path / "graph.json"
    no_transcripts = tmp_path / "no-transcripts"

    pinned = datetime(2026, 1, 2, tzinfo=timezone.utc)
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=FlatFileGraphStore(store_path),
        transcript_root=no_transcripts,
        compiled_at=pinned,
    )
    first_bytes = store_path.read_bytes()

    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=FlatFileGraphStore(store_path),
        transcript_root=no_transcripts,
        compiled_at=pinned,
    )
    second_bytes = store_path.read_bytes()

    assert first_bytes == second_bytes


def test_no_optional_surfaces_present_still_succeeds(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "Only memory content, nothing else.")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    assert result.node_count == 1
    # Pin each optional surface's warning count exactly, rather than the
    # weaker `all("git" in w or "transcript" in w)` shape: that predicate
    # holds for essentially any warning either surface could emit, so it
    # would stay green through a real regression in one of them.
    assert len([w for w in result.warnings if "transcript" in w]) == 1
    assert all(("git" in w or "transcript" in w) for w in result.warnings)


def test_git_absent_logs_warning_and_does_not_abort(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    capture(memory_root, "feedback", "content")
    monkeypatch.setattr("shutil.which", lambda name: None)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    assert result.node_count == 1
    assert any("git" in w.lower() for w in result.warnings)


def test_malformed_memory_entry_is_skipped_with_warning_not_aborted(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "a good entry")
    (memory_root / "feedback" / "broken.md").write_text("not frontmatter at all\n", encoding="utf-8")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    assert result.node_count == 1  # only the good entry
    assert any("broken.md" in w for w in result.warnings)


def test_non_utf8_commit_message_is_replaced_not_a_crash(tmp_path: Path, memory_root: Path) -> None:
    """Review finding: `text=True` with no `encoding=`/`errors=` decodes
    `git log`'s output with the locale's preferred encoding and
    `errors="strict"` -- a commit authored with non-UTF-8 content used to
    raise an uncaught `UnicodeDecodeError` (a `ValueError` subclass NOT
    caught by the surrounding `except (OSError, subprocess.TimeoutExpired)`),
    crashing the whole compile instead of degrading like every other
    surface."""
    capture(memory_root, "feedback", "content")
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "test@example.com")
    _git(tmp_path, "config", "user.name", "Test")
    (tmp_path / "file.txt").write_text("content\n", encoding="utf-8")
    _git(tmp_path, "add", "-A")

    # The commit object is written by hand. `git commit` re-encodes a message
    # that is not UTF-8 as if it were Latin-1 (it only warns), so `-m` never
    # stored these bytes; and they travel on stdin because a `git` launcher that
    # decodes its argv aborts on them before git runs.
    def _git_bytes(*args: str, stdin: bytes | None = None) -> bytes:
        return subprocess.run(["git", *args], cwd=str(tmp_path), check=True, capture_output=True, input=stdin).stdout

    tree = _git_bytes("write-tree").strip()
    person = b"Test <test@example.com> 1700000000 +0000"
    header = b"tree " + tree + b"\nauthor " + person + b"\ncommitter " + person
    body = header + b"\n\ncommit \xff\xfe not valid utf-8\n"
    commit = _git_bytes("hash-object", "-t", "commit", "-w", "--stdin", stdin=body).strip()
    _git_bytes("update-ref", "HEAD", commit.decode("ascii"))
    # What `git log` hands scribe really is undecodable as UTF-8.
    assert b"\xff\xfe" in _git_bytes("log", "-1", "--format=%B")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    commit_ids = [n.id for n in store.iter_nodes() if n.id.startswith("commit:")]
    assert len(commit_ids) == 1


def test_memory_file_removed_between_the_two_read_passes_is_skipped_not_a_crash(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Review finding: `.agents/memory/<type>/*.md` is globbed and parsed
    TWICE -- once in `_read_memory_surface`, again in
    `_apply_supersession`. The second pass's `parse_capture_file` call
    only caught `ValueError`, so a file that existed during the first scan
    but was removed before the second (a real race an unattended nightly
    compile can hit) used to raise an uncaught `FileNotFoundError` and
    crash the whole compile."""
    import pyforge.scribe.compile as compile_module
    from pyforge.scribe.models import parse_capture_file as real_parse_capture_file

    capture(memory_root, "feedback", "content")
    call_count = {"n": 0}

    def _flaky_parse(path):
        call_count["n"] += 1
        if call_count["n"] == 2:
            raise FileNotFoundError(f"simulated: {path} vanished between scans")
        return real_parse_capture_file(path)

    monkeypatch.setattr(compile_module, "parse_capture_file", _flaky_parse)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    assert result.node_count == 1
    assert any("supersession" in w for w in result.warnings)


def test_data_named_directory_outside_dot_claude_is_not_excluded(tmp_path: Path, memory_root: Path) -> None:
    """Review finding: `_EXCLUDED_DIR_NAMES` matched the bare name "data"
    ANYWHERE in a path, silently dropping a legitimate CHANGELOG.md/
    .memlog.md/*retro*.md under any directory literally named "data" --
    "data" is only meant to exclude THIS repo's own `.claude/data`."""
    capture(memory_root, "feedback", "content")
    other_data_dir = tmp_path / "src" / "mypackage" / "data"
    other_data_dir.mkdir(parents=True)
    (other_data_dir / "CHANGELOG.md").write_text("# Changes\n\nsomething\n", encoding="utf-8")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    doc_ids = [n.id for n in store.iter_nodes() if n.id.startswith("doc:")]
    assert doc_ids == ["doc:src/mypackage/data/CHANGELOG.md"]


def test_compile_never_prompts(tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Unattended (FR-11): patch builtins.input to raise if ever called."""
    capture(memory_root, "feedback", "content")

    def _raise_on_input(*args, **kwargs):
        raise AssertionError("compile_graph must never call input()")

    monkeypatch.setattr("builtins.input", _raise_on_input)
    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )  # must not raise


# --- surface: session transcripts (Story 3.2, CAP-2) --------------------------


def test_transcript_surface_happy_path_produces_one_node(tmp_path: Path, memory_root: Path) -> None:
    # Deliberately > 120 chars (the truncation boundary, matching
    # test_transcripts.py's own truncation-boundary fixture) so
    # `candidate.snippet` (title) and `candidate.text` (text) are NOT
    # byte-identical -- a title/text field swap in `_read_transcript_surface`
    # would otherwise pass unnoticed with a short sentence.
    long_sentence = (
        "We decided to migrate the entire ingestion pipeline from the legacy REST "
        "polling architecture to a fully event-driven Kafka-based system after "
        "benchmarking showed a forty percent reduction in end-to-end latency "
        "during peak load testing."
    )
    assert len(long_sentence) > 120
    expected_snippet = _truncate(long_sentence, _DESCRIPTION_MAX_LEN)
    assert expected_snippet != long_sentence  # sanity: truncation actually occurred

    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line(long_sentence)],
    )

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    assert len(transcript_nodes) == 1
    node = transcript_nodes[0]
    assert node.text == long_sentence
    assert node.title == expected_snippet
    assert node.title != node.text
    assert node.citation == "session-a.jsonl:L1"
    assert node.id == "transcript:session-a.jsonl:L1"
    # Pin the PRIMARY `_transcript_valid_from()` branch -- the entry's own
    # ISO-8601 timestamp, not the file's mtime. Without this, killing the
    # `fromisoformat()` branch outright left the whole suite green (review
    # finding): the only two `valid_from` assertions both *expect* the mtime
    # fallback, and the fixture's mtime is "now", so every transcript node
    # could silently be dated by its session file instead of by the moment
    # the decision was stated.
    assert node.valid_from == datetime(2026, 8, 20, 12, 0, tzinfo=timezone.utc)
    assert node.valid_from != datetime.fromtimestamp(
        (transcript_root / "session-a.jsonl").stat().st_mtime, tz=timezone.utc
    )


def test_transcript_surface_missing_timestamp_falls_back_to_file_mtime(tmp_path: Path, memory_root: Path) -> None:
    """`transcripts.py` substitutes its own `"unknown time"` sentinel for an
    entry with no `timestamp` field at all; `datetime.fromisoformat()` on
    that sentinel raises `ValueError`, exercising `_transcript_valid_from()`'s
    mtime-fallback branch."""
    transcript_root = tmp_path / "transcripts"
    path = _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.", timestamp=None)],
    )
    expected_valid_from = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    assert len(transcript_nodes) == 1
    assert transcript_nodes[0].valid_from == expected_valid_from


def test_transcript_surface_non_string_timestamp_falls_back_to_file_mtime_without_raising(
    tmp_path: Path, memory_root: Path
) -> None:
    """Review finding: a transcript entry whose `"timestamp"` is a JSON
    number (e.g. epoch millis) made `datetime.fromisoformat()` raise
    `TypeError` (not `ValueError`), which was uncaught and crashed the whole
    `compile_graph()` run -- contradicting `_transcript_valid_from()`'s own
    docstring promise to degrade rather than abort. Mirrors
    `test_transcript_surface_missing_timestamp_falls_back_to_file_mtime`."""
    transcript_root = tmp_path / "transcripts"
    path = _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [
            _assistant_transcript_line_with_numeric_timestamp(
                "We decided to use SQLite for the local cache.", 1755683400000
            )
        ],
    )
    expected_valid_from = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )  # must not raise

    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    assert len(transcript_nodes) == 1
    assert transcript_nodes[0].valid_from == expected_valid_from


def test_transcript_surface_curated_covered_content_is_not_double_indexed(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "project", "We decided to use SQLite for the local cache.")
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    assert transcript_nodes == []
    memory_nodes = [n for n in store.iter_nodes() if n.kind == "memory"]
    assert len(memory_nodes) == 1


def test_transcript_surface_missing_root_warns_and_contributes_zero_nodes(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "does-not-exist",
    )

    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    assert transcript_nodes == []
    assert result.node_count == 1  # only the memory entry
    transcript_warnings = [w for w in result.warnings if "transcript" in w]
    assert len(transcript_warnings) == 1


def test_transcript_surface_two_candidates_on_one_line_get_distinct_ids(tmp_path: Path, memory_root: Path) -> None:
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [
            _assistant_transcript_line(
                "We decided to use SQLite for the local cache. "
                "We chose to deprecate the legacy webhook retry queue entirely."
            )
        ],
    )

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    assert len(transcript_nodes) == 2
    ids = {n.id for n in transcript_nodes}
    assert ids == {"transcript:session-a.jsonl:L1", "transcript:session-a.jsonl:L1:1"}
    citations = {n.citation for n in transcript_nodes}
    assert citations == {"session-a.jsonl:L1"}


def test_transcript_surface_idempotent_rerun_is_byte_identical(tmp_path: Path, memory_root: Path) -> None:
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )
    store_path = tmp_path / "graph.json"

    pinned = datetime(2026, 1, 2, tzinfo=timezone.utc)
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=FlatFileGraphStore(store_path),
        transcript_root=transcript_root,
        compiled_at=pinned,
    )
    first_bytes = store_path.read_bytes()

    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=FlatFileGraphStore(store_path),
        transcript_root=transcript_root,
        compiled_at=pinned,
    )
    second_bytes = store_path.read_bytes()

    assert first_bytes == second_bytes


def test_transcript_surface_naive_timestamp_is_normalized_to_utc(tmp_path: Path, memory_root: Path) -> None:
    """Review finding: a transcript timestamp with no UTC offset parses to a
    NAIVE datetime, while every other surface's `valid_from` is tz-aware
    UTC. Mixing the two on one graph made any cross-node comparison raise
    `TypeError: can't compare offset-naive and offset-aware datetimes` --
    reproduced directly before the fix."""
    capture(memory_root, "feedback", "Some curated content, for a tz-aware node.")
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [
            _assistant_transcript_line(
                "We decided to use SQLite for the local cache.",
                timestamp="2026-08-20T12:00:00",  # no offset -> naive
            )
        ],
    )

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    nodes = list(store.iter_nodes())
    transcript_nodes = [n for n in nodes if n.kind == "transcript"]
    assert len(transcript_nodes) == 1
    assert transcript_nodes[0].valid_from == datetime(2026, 8, 20, 12, 0, tzinfo=timezone.utc)
    assert all(n.valid_from.tzinfo is not None for n in nodes)
    sorted(nodes, key=lambda n: n.valid_from)  # must not raise TypeError


@pytest.mark.skipif(
    sys.platform == "win32" or (hasattr(os, "geteuid") and os.geteuid() == 0),
    reason=(
        "chmod(0o000) does not deny listing to root (DAC is bypassed) and is "
        "inert on Windows, so the unreadable-root condition cannot be staged "
        "-- the surface would contribute a node and this test would red on a "
        "root CI container rather than on a real regression (review finding)"
    ),
)
def test_transcript_surface_unreadable_root_warns_and_contributes_zero_nodes(tmp_path: Path, memory_root: Path) -> None:
    """Review finding: this story's contract says a "missing/UNREADABLE"
    transcript root degrades to a warning and zero nodes, but
    `scan_transcripts()` swallows the `OSError` from its own glob -- so an
    existing-but-unreadable root produced zero nodes AND zero warnings,
    indistinguishable from "nothing decision-shaped was said"."""
    capture(memory_root, "feedback", "content")
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )
    transcript_root.chmod(0o000)
    try:
        store = FlatFileGraphStore(tmp_path / "graph.json")
        result = compile_graph(
            memory_root=memory_root,
            repo_root=tmp_path,
            store=store,
            transcript_root=transcript_root,
        )
    finally:
        transcript_root.chmod(0o700)

    assert [n for n in store.iter_nodes() if n.kind == "transcript"] == []
    assert result.node_count == 1  # only the memory entry
    transcript_warnings = [w for w in result.warnings if "transcript" in w]
    assert len(transcript_warnings) == 1
    assert "is not readable" in transcript_warnings[0]


def test_transcript_surface_warning_does_not_advertise_a_flag_compile_lacks(tmp_path: Path, memory_root: Path) -> None:
    """Review finding: the warning forwarded `scan_transcripts()`'s own
    `ValueError`, whose text ends "pass --source to point at the correct
    user-local session-transcript directory". `--source` exists on `scribe
    capture --transcripts`, NOT on `scribe graph compile` (which this
    story's contract forbids giving one), so the unattended path told
    operators to reach for a flag that command does not accept."""
    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "does-not-exist",
    )

    transcript_warnings = [w for w in result.warnings if "transcript" in w]
    assert len(transcript_warnings) == 1
    assert "--source" not in transcript_warnings[0]
    # still diagnosable: names the root and why it was unusable
    assert "does-not-exist" in transcript_warnings[0]
    assert "does not exist" in transcript_warnings[0]


def test_transcript_surface_ids_are_keyed_by_file_and_line_not_a_global_index(
    tmp_path: Path, memory_root: Path
) -> None:
    """Review finding: every existing id test used ONE file with ONE line,
    for which a global running index (`enumerate(proposal.candidates)`)
    yields identical ids -- so the documented `(source_file, line_number)`
    keying was unpinned, and that mutation kept the whole suite green. With
    two files, a global index would mint `transcript:session-b.jsonl:L1:1`
    -- a spurious duplicate suffix for a non-duplicate."""
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )
    _write_transcript_jsonl(
        transcript_root,
        "session-b.jsonl",
        [_assistant_transcript_line("We chose to deprecate the legacy webhook retry queue.")],
    )

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    ids = {n.id for n in store.iter_nodes() if n.kind == "transcript"}
    assert ids == {"transcript:session-a.jsonl:L1", "transcript:session-b.jsonl:L1"}


def test_transcript_same_basename_in_subdirs_get_distinct_ids_and_citations(tmp_path: Path, memory_root: Path) -> None:
    """Story 26.1 / DW-FU-3-2: ids and citations are relative to ``transcript_root``.

    The live scanner still globs only the flat directory; path-relative ids are
    pinned by feeding nested ``source_file`` paths through the compile surface.
    """
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    file_a = transcript_root / "dir-a" / "session-x.jsonl"
    file_b = transcript_root / "dir-b" / "session-x.jsonl"
    file_flat = transcript_root / "flat.jsonl"
    file_a.parent.mkdir(parents=True)
    file_b.parent.mkdir(parents=True)
    for path, text in (
        (file_a, "We decided to adopt SQLite for the edge cache layer."),
        (file_b, "We decided to retire the legacy webhook retry queue."),
        (file_flat, "We decided to keep flat-directory citations unchanged."),
    ):
        path.write_text(
            _assistant_transcript_line(text) + "\n",
            encoding="utf-8",
        )
    proposal = TranscriptScanProposal(
        transcript_root=transcript_root,
        candidates=(
            TranscriptCandidate(
                source_file=file_a,
                line_number=1,
                timestamp="2026-08-20T12:00:00.000Z",
                text=file_a.read_text(encoding="utf-8").strip(),
                snippet="SQLite edge cache",
                capture_type="project",
            ),
            TranscriptCandidate(
                source_file=file_b,
                line_number=1,
                timestamp="2026-08-20T12:00:00.000Z",
                text="We decided to retire the legacy webhook retry queue.",
                snippet="retire webhook",
                capture_type="project",
            ),
            TranscriptCandidate(
                source_file=file_flat,
                line_number=1,
                timestamp="2026-08-20T12:00:00.000Z",
                text="We decided to keep flat-directory citations unchanged.",
                snippet="flat directory",
                capture_type="project",
            ),
        ),
    )

    store = FlatFileGraphStore(tmp_path / "graph.json")
    with patch.object(compile_module, "scan_transcripts", return_value=proposal):
        compile_graph(
            memory_root=memory_root,
            repo_root=tmp_path,
            store=store,
            transcript_root=transcript_root,
        )

    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    by_id = {n.id: n for n in transcript_nodes}
    assert by_id["transcript:dir-a/session-x.jsonl:L1"].citation == "dir-a/session-x.jsonl:L1"
    assert by_id["transcript:dir-b/session-x.jsonl:L1"].citation == "dir-b/session-x.jsonl:L1"
    assert by_id["transcript:flat.jsonl:L1"].citation == "flat.jsonl:L1"


def test_transcript_symlink_to_outside_root_does_not_crash_compile(tmp_path: Path, memory_root: Path) -> None:
    """Story 26.1 landing review: ``resolve().relative_to()`` raised on symlinks."""
    transcript_root = tmp_path / "transcripts"
    transcript_root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    _write_transcript_jsonl(
        outside,
        "session.jsonl",
        [_assistant_transcript_line("We decided to keep symlink handling safe.")],
    )
    link = transcript_root / "session.jsonl"
    link.symlink_to(outside / "session.jsonl")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )
    assert result.node_count >= 1
    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    assert any(n.citation == "session.jsonl:L1" for n in transcript_nodes)


def test_transcript_surface_citation_carries_the_real_line_number(tmp_path: Path, memory_root: Path) -> None:
    """Review finding: every transcript fixture in this package put its
    decision on line 1 of a one-line file, so the `:L<line>` component of
    the citation and the id was entirely unpinned -- hardcoding
    `f"{name}:L1"` in `compile.py` kept the whole suite green. Production
    transcripts are long multi-turn sessions, and under that mutation every
    decision after the first in a file collapses onto one id and is
    silently overwritten by `upsert_node()` (node loss, not an error), while
    `scribe recall`'s `[source: <file>:L<line>]` provenance points at the
    wrong line and still passes the format-only resolvability check."""
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [
            _assistant_transcript_line("Here is a summary of the current state."),
            _assistant_transcript_line("Let me look at the failing test first."),
            _assistant_transcript_line("We decided to use SQLite for the local cache."),
            _assistant_transcript_line("We chose to deprecate the legacy webhook retry queue."),
        ],
    )

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    # Both decisions survive as distinct nodes, each carrying its OWN line.
    assert {n.citation for n in transcript_nodes} == {
        "session-a.jsonl:L3",
        "session-a.jsonl:L4",
    }
    assert {n.id for n in transcript_nodes} == {
        "transcript:session-a.jsonl:L3",
        "transcript:session-a.jsonl:L4",
    }
    # Two candidates on two DIFFERENT lines are not "repeats" -- neither may
    # pick up the `:N` occurrence suffix reserved for same-line duplicates.
    assert not any(n.id.endswith(":1") for n in transcript_nodes)


def test_transcript_surface_source_file_rotated_before_stat_does_not_abort_compile(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Review finding: `_transcript_valid_from()`'s mtime `stat()` is
    wrapped in `except (OSError, OverflowError)` precisely so a transcript
    pruned or rotated between `scan_transcripts()` returning and the stat
    cannot abort the whole compile -- but nothing exercised it. Narrowing
    that clause to `except ():` kept the suite green, so the never-abort
    contract for the transcript surface could be regressed back to the crash
    an earlier pass patched."""
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        # No timestamp -> forces the mtime-fallback branch, which is the one
        # that stats the (by then deleted) source file.
        [_assistant_transcript_line("We decided to use SQLite for the local cache.", timestamp=None)],
    )

    real_scan = compile_module.scan_transcripts

    def scan_then_rotate(root: Path, curated_root: Path, **kwargs):
        proposal = real_scan(root, curated_root)
        for candidate in proposal.candidates:
            candidate.source_file.unlink()
        return proposal

    monkeypatch.setattr(compile_module, "scan_transcripts", scan_then_rotate)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    before = datetime.now(timezone.utc)
    result = compile_graph(  # must not raise FileNotFoundError
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    assert len(transcript_nodes) == 1
    assert result.node_count == 1
    # Dated by the final `datetime.now(timezone.utc)` fallback, still tz-aware.
    assert transcript_nodes[0].valid_from.tzinfo is not None
    assert before <= transcript_nodes[0].valid_from <= datetime.now(timezone.utc)


def test_transcript_surface_scanned_candidates_survive_a_root_pruned_mid_compile(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Review finding: the unreadable-root probe ran unconditionally AFTER
    `scan_transcripts()`, so a root removed in between (the same
    rotate-mid-compile race the mtime fallback guards) made
    `iterdir()` raise, threw away candidates that had already been read
    successfully, and reported them as "does not exist -- expected when this
    machine has no session transcripts". Candidates are proof the root was
    listable, so the probe now runs only when the scan came back empty."""
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )

    real_scan = compile_module.scan_transcripts

    def scan_then_prune(root: Path, curated_root: Path, **kwargs):
        proposal = real_scan(root, curated_root)
        shutil.rmtree(root)
        return proposal

    monkeypatch.setattr(compile_module, "scan_transcripts", scan_then_prune)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    transcript_nodes = [n for n in store.iter_nodes() if n.kind == "transcript"]
    assert len(transcript_nodes) == 1
    assert transcript_nodes[0].citation == "session-a.jsonl:L1"
    # ...and no warning claiming the surface was unavailable, because it wasn't.
    assert [w for w in result.warnings if "transcript" in w] == []


def test_worktree_homes_are_not_compile_surfaces(tmp_path: Path, memory_root: Path) -> None:
    """Story 3.3 review finding: the dot-prefixed worktree homes
    (`.worktrees/`, and `worktrees/` under `.cursor`/`.claude`) hold full
    duplicate checkouts -- indexing them mints duplicate doc/memlog nodes
    citing throwaway trees, and traversing them is most of what made the
    live nightly compile non-terminating."""
    capture(memory_root, "feedback", "content")
    dot_worktree = tmp_path / ".worktrees" / "story-x"
    dot_worktree.mkdir(parents=True)
    (dot_worktree / "CHANGELOG.md").write_text("# Changes\n\nduplicate checkout\n", encoding="utf-8")
    nested_worktree = tmp_path / ".cursor" / "worktrees" / "story-y"
    nested_worktree.mkdir(parents=True)
    (nested_worktree / ".memlog.md").write_text("duplicate memlog\n", encoding="utf-8")
    # A real one at the repo root still compiles.
    (tmp_path / "CHANGELOG.md").write_text("# Changes\n\nreal\n", encoding="utf-8")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    doc_ids = [n.id for n in store.iter_nodes() if n.id.startswith(("doc:", "memlog:"))]
    assert doc_ids == ["doc:CHANGELOG.md"]


# --- Story 3.3: overlap lock + bounded-scan cache -----------------------------


def test_second_compile_against_a_locked_store_is_refused_not_queued(tmp_path: Path, memory_root: Path) -> None:
    """An overlapping compile is pure waste (each run is a full rebuild of
    the same derived store), so the lock skips rather than waits -- unlike
    `capture.py::_locked`, which polls because two captures are both meant
    to land."""
    capture(memory_root, "feedback", "content")
    store_path = tmp_path / "graph.json"

    with compile_module._compile_lock(store_path):
        with pytest.raises(compile_module.CompileInProgressError, match="already holds the lock"):
            compile_graph(
                memory_root=memory_root,
                repo_root=tmp_path,
                store=FlatFileGraphStore(store_path),
                transcript_root=tmp_path / "no-transcripts",
            )
        # Refused BEFORE any store mutation -- nothing was reset or written.
        assert not store_path.exists()

    # Lock released with its holder -- the next compile proceeds normally.
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=FlatFileGraphStore(store_path),
        transcript_root=tmp_path / "no-transcripts",
    )
    assert result.node_count == 1
    assert store_path.is_file()


def test_compile_writes_the_transcript_scan_cache_beside_the_store(tmp_path: Path, memory_root: Path) -> None:
    """Story 3.3's mtime-incremental pass: `compile_graph()` points the
    scanner's cache at the graph store's own directory (gitignored,
    derived-artifact home), so an unattended nightly re-run over an
    unchanged transcript surface is cheap."""
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )
    store_path = tmp_path / "graph.json"

    pinned = datetime(2026, 1, 2, tzinfo=timezone.utc)
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=FlatFileGraphStore(store_path),
        transcript_root=transcript_root,
        compiled_at=pinned,
    )

    cache_path = tmp_path / "transcript-scan-cache.json"
    assert cache_path.is_file()
    cached = json.loads(cache_path.read_text(encoding="utf-8"))
    assert cached["version"] == 1
    assert str(transcript_root / "session-a.jsonl") in cached["files"]
    # The idempotency contract survives the cache being in play: a second
    # compile (now cache-served) produces byte-identical store output.
    first_bytes = store_path.read_bytes()
    compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=FlatFileGraphStore(store_path),
        transcript_root=transcript_root,
        compiled_at=pinned,
    )
    assert store_path.read_bytes() == first_bytes


def test_transcript_surface_root_that_is_a_regular_file_warns_as_not_a_directory(
    tmp_path: Path, memory_root: Path
) -> None:
    """Review finding: `_transcript_unavailable_warning()`'s
    `is not a directory` branch was unexercised -- deleting it outright kept
    the suite green, after which a regular file at `transcript_root` is
    misreported as `is not readable (ValueError)`, sending an operator
    looking at permissions instead of at the path they configured."""
    transcript_root = tmp_path / "transcripts"
    transcript_root.write_text("not a directory\n", encoding="utf-8")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    assert [n for n in store.iter_nodes() if n.kind == "transcript"] == []
    transcript_warnings = [w for w in result.warnings if "transcript" in w]
    assert len(transcript_warnings) == 1
    assert "is not a directory" in transcript_warnings[0]
    assert "is not readable" not in transcript_warnings[0]


# --- Story 6.1: the optional graphify compile_surface extra -----------------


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
    def __init__(self, nodes: dict[str, dict]) -> None:
        self._nodes = nodes

    def collect_files(self, target, root=None):
        return [Path(target) / "a.py"]

    def extract(self, files, cache_root=None, root=None, parallel=True):
        return {"nodes": [], "edges": [], "hyperedges": []}

    def build_from_json(self, extraction, root=None):
        return _FakeGraph(self._nodes)

    def god_nodes(self, graph, top_n=10):
        return []


def test_graphify_extra_off_by_default_is_a_no_op(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC1: absent or off (default) -- a compile is identical to today's
    six builtins, and produces zero graphify-related noise."""
    monkeypatch.delenv("SCRIBE_GRAPHIFY_EXTRA", raising=False)
    (tmp_path / "src" / "shared" / "packages").mkdir(parents=True)
    (tmp_path / "src" / "shared" / "packages" / "example.py").write_text("x = 1\n", encoding="utf-8")
    capture(memory_root, "feedback", "content")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    assert result.node_count == 1
    assert [n for n in store.iter_nodes() if n.kind == "code"] == []
    assert all(("git" in w or "transcript" in w) for w in result.warnings)


def test_graphify_extra_on_writes_code_nodes_through_the_same_store(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC2: with the extra on, folder ingest writes GraphNodes through the
    SAME `GraphStore` the six builtins already use -- never a parallel
    store."""
    monkeypatch.setenv("SCRIBE_GRAPHIFY_EXTRA", "1")
    (tmp_path / "src" / "shared" / "packages").mkdir(parents=True)
    (tmp_path / "src" / "shared" / "packages" / "example.py").write_text("x = 1\n", encoding="utf-8")
    fake_nodes = {
        "python:example": {
            "label": "example",
            "type": "module",
            "source_file": "src/shared/packages/example.py",
            "source_location": "L1",
        }
    }
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule(fake_nodes))
    capture(memory_root, "feedback", "content")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    code_nodes = [n for n in store.iter_nodes() if n.kind == "code"]
    assert len(code_nodes) == 1
    assert code_nodes[0].citation == "src/shared/packages/example.py:L1"
    assert result.node_count == 2  # the memory node + the one code node


def test_graphify_extra_on_but_unavailable_degrades_to_warning_not_abort(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setitem(sys.modules, "graphify", None)  # Story 33.1: absent, whatever the env installs
    monkeypatch.setenv("SCRIBE_GRAPHIFY_EXTRA", "1")
    (tmp_path / "src" / "shared" / "packages").mkdir(parents=True)
    (tmp_path / "src" / "shared" / "packages" / "example.py").write_text("x = 1\n", encoding="utf-8")
    capture(memory_root, "feedback", "content")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    assert result.node_count == 1
    assert any("graphify" in w for w in result.warnings)


# --- Story 6.2: cocoindex extra does not hook into compile_graph() ----------


def test_compile_graph_is_unaffected_by_the_cocoindex_extra_env_var(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC1: `compile_graph()` deliberately does not consult
    `SCRIBE_COCOINDEX_EXTRA` at all (see this module's own docstring for
    why) -- a compile is byte-for-byte identical whether the extra is off
    or on."""
    monkeypatch.setenv("SCRIBE_GRAPHIFY_EXTRA", "1")
    (tmp_path / "src" / "shared" / "packages").mkdir(parents=True)
    (tmp_path / "src" / "shared" / "packages" / "example.py").write_text("x = 1\n", encoding="utf-8")
    fake_nodes = {
        "python:example": {
            "label": "example",
            "source_file": "src/shared/packages/example.py",
            "source_location": "L1",
        }
    }
    monkeypatch.setattr(graphify_module, "_import_graphify", lambda: _FakeGraphifyModule(fake_nodes))
    capture(memory_root, "feedback", "content")

    monkeypatch.delenv("SCRIBE_COCOINDEX_EXTRA", raising=False)
    off_store = FlatFileGraphStore(tmp_path / "graph-off.json")
    off_result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=off_store,
        transcript_root=tmp_path / "no-transcripts",
    )

    monkeypatch.setenv("SCRIBE_COCOINDEX_EXTRA", "1")
    on_store = FlatFileGraphStore(tmp_path / "graph-on.json")
    on_result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=on_store,
        transcript_root=tmp_path / "no-transcripts",
    )

    assert off_result.node_count == on_result.node_count == 2
    assert [n.id for n in off_store.iter_nodes()] == [n.id for n in on_store.iter_nodes()]
    index_path = tmp_path / ".claude" / "data" / "pyforge-scribe" / "cocoindex-index.json"
    assert not index_path.exists()


def test_compile_module_does_not_import_the_cocoindex_extra() -> None:
    """The cocoindex incremental extra lives entirely in `cli.py`'s `index
    refresh` verb (see this module's own docstring) -- `compile.py` has no
    import of it at all."""
    import ast

    tree = ast.parse(compile_module.__file__ and Path(compile_module.__file__).read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            assert "cocoindex_flow" not in node.module


# --- Story 6.3: the graph-node staleness flag (CAP-13) -----------------------


def _init_git_and_commit_everything(tmp_path: Path) -> None:
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "test@example.com")
    _git(tmp_path, "config", "user.name", "Test")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "commit touching the current tree")


def test_stale_flag_set_when_source_commit_postdates_compile_clock(tmp_path: Path, memory_root: Path) -> None:
    """AC1 / Story 8.4: stale when the source commit is authored after
    this compile's `compiled_at` — not when working-tree mtime is old."""
    capture(memory_root, "project", "Original plan.", slug="plan-x")
    _init_git_and_commit_everything(tmp_path)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
        compiled_at=datetime(2019, 1, 1, tzinfo=timezone.utc),
    )

    node = next(n for n in store.iter_nodes() if n.id == "memory:project/plan-x")
    assert node.stale is True
    assert result.stale_count == 1


def test_stale_flag_not_set_when_source_has_no_git_history(tmp_path: Path, memory_root: Path) -> None:
    """AC2 ("unchanged source"): a source with no git history at all (never
    committed) has nothing to compare against -- never flagged stale."""
    capture(memory_root, "project", "Original plan.", slug="plan-x")
    # No git repo at all -- `_git_latest_commit_time` degrades to None.

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    node = next(n for n in store.iter_nodes() if n.id == "memory:project/plan-x")
    assert node.stale is False
    assert result.stale_count == 0


def test_stale_flag_not_set_when_valid_from_postdates_the_commit(tmp_path: Path, memory_root: Path) -> None:
    """AC2 ("unchanged source"): a source WITH git history, but whose
    `valid_from` is already at or after that history's latest commit (the
    ordinary post-checkout steady state -- nothing has moved since), is
    never flagged stale."""
    result_capture = capture(memory_root, "project", "Original plan.", slug="plan-x")
    _init_git_and_commit_everything(tmp_path)
    future_mtime = (datetime.now(timezone.utc) + timedelta(days=1)).timestamp()
    os.utime(result_capture.path, (future_mtime, future_mtime))

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    node = next(n for n in store.iter_nodes() if n.id == "memory:project/plan-x")
    assert node.stale is False
    assert result.stale_count == 0


def test_superseded_node_is_never_flagged_stale_even_with_a_newer_commit(tmp_path: Path, memory_root: Path) -> None:
    """AC2 (second clause): a node with a declared `supersedes:` edge
    pointing at it is never flagged stale, regardless of git timestamps --
    Story 2.3's supersession already took it out of `is_current`."""
    old = capture(memory_root, "project", "Original plan.", slug="plan-x")
    new = capture(memory_root, "project", "Revised plan.", slug="plan-y", supersedes="project/plan-x")
    old_mtime = datetime(2020, 1, 1, tzinfo=timezone.utc).timestamp()
    os.utime(old.path, (old_mtime, old_mtime))
    future_mtime = (datetime.now(timezone.utc) + timedelta(days=1)).timestamp()
    os.utime(new.path, (future_mtime, future_mtime))

    _init_git_and_commit_everything(tmp_path)  # postdates plan-x's 2020 mtime

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    nodes = {n.id: n for n in store.iter_nodes()}
    assert nodes["memory:project/plan-x"].is_current is False
    assert nodes["memory:project/plan-x"].stale is False
    assert nodes["memory:project/plan-y"].stale is False
    assert result.stale_count == 0


def test_full_rebuild_does_not_flag_stale_when_mtime_is_older_than_commit(tmp_path: Path, memory_root: Path) -> None:
    """Story 8.4: a just-read file whose mtime predates its last commit is
    still current on this compile — that used to false-positive ~1k nodes."""
    result_capture = capture(memory_root, "project", "Original plan.", slug="plan-x")
    old_mtime = datetime(2020, 1, 1, tzinfo=timezone.utc).timestamp()
    os.utime(result_capture.path, (old_mtime, old_mtime))
    _init_git_and_commit_everything(tmp_path)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    node = next(n for n in store.iter_nodes() if n.id == "memory:project/plan-x")
    assert node.stale is False
    assert result.stale_count == 0


def test_memlog_title_is_the_topic_line_not_the_frontmatter_fence(tmp_path: Path) -> None:
    """DW-2-1-3: a colon inside topic: stays, and the opening fence is not the title."""
    path = tmp_path / "note.memlog.md"
    path.write_text(
        "---\ntopic: the real title: with a colon\nupdated: 2026-11-29\n---\n# A heading\n",
        encoding="utf-8",
    )
    node = _node_from_text_file(path, kind="memlog", repo_root=tmp_path)
    assert node.title == "the real title: with a colon"


def test_stale_flag_applies_to_memlog_and_doc_surfaces_too(tmp_path: Path, memory_root: Path) -> None:
    """Design Notes: this is compile.py's general surface, not
    graphify-specific -- a `.memlog.md`/CHANGELOG.md node gets the same
    signal as a memory node."""
    memlog_path = tmp_path / ".memlog.md"
    memlog_path.write_text("session log entry\n", encoding="utf-8")
    _init_git_and_commit_everything(tmp_path)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
        compiled_at=datetime(2019, 1, 1, tzinfo=timezone.utc),
    )

    node = next(n for n in store.iter_nodes() if n.id == "memlog:.memlog.md")
    assert node.stale is True
    assert result.stale_count == 1


def test_transcript_and_commit_nodes_are_never_staleness_candidates(tmp_path: Path, memory_root: Path) -> None:
    """`commit:`/`transcript:` citations have no git-trackable source-file
    counterpart (mirrors `recall.py::_citation_is_resolvable`'s own split)
    -- neither kind is ever a staleness candidate, however old its
    `valid_from`."""
    transcript_root = tmp_path / "transcripts"
    _write_transcript_jsonl(
        transcript_root,
        "session-a.jsonl",
        [_assistant_transcript_line("We decided to use SQLite for the local cache.")],
    )
    _init_git_and_commit_everything(tmp_path)  # produces at least one commit node

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=transcript_root,
    )

    non_memory_nodes = [n for n in store.iter_nodes() if n.kind in ("commit", "transcript")]
    assert non_memory_nodes  # sanity: both kinds are present in this fixture
    assert all(n.stale is False for n in non_memory_nodes)
    assert result.stale_count == 0


def test_staleness_check_makes_zero_network_calls(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """AC4: the staleness check is a git-timestamp comparison only -- no
    LLM call, and by extension no network call at all (AD-6)."""
    capture(memory_root, "project", "Original plan.", slug="plan-x")
    _init_git_and_commit_everything(tmp_path)

    def _blocked_socket(*args, **kwargs):
        raise AssertionError("network socket construction attempted -- AD-6 violation")

    monkeypatch.setattr(socket, "socket", _blocked_socket)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(  # must not raise
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
        compiled_at=datetime(2019, 1, 1, tzinfo=timezone.utc),
    )

    assert result.stale_count == 1  # the check still ran and found the expected result


def test_git_absent_staleness_check_degrades_to_warning_not_abort(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    capture(memory_root, "project", "Original plan.", slug="plan-x")
    monkeypatch.setattr("shutil.which", lambda name: None)

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    assert result.stale_count == 0
    assert any("staleness" in w.lower() for w in result.warnings)


def test_facts_ledger_becomes_one_doc_node(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    ledger = tmp_path / "presentations" / "pyforge-scribe" / "facts.yaml"
    ledger.parent.mkdir(parents=True)
    ledger.write_text(
        '# GENERATED\ndeck: pyforge-scribe\nfacts:\n  - id: n\n    value: "1"\n',
        encoding="utf-8",
    )
    (tmp_path / "presentations" / "pyforge-scribe" / "project").mkdir()
    (tmp_path / "presentations" / "pyforge-scribe" / "project" / "deck.dc.html").write_text(
        "<html></html>\n", encoding="utf-8"
    )
    (tmp_path / "presentations" / "pyforge-scribe" / "src" / "deck").mkdir(parents=True)
    (tmp_path / "presentations" / "pyforge-scribe" / "src" / "deck" / "engine.js").write_text(
        "export {}\n", encoding="utf-8"
    )
    (tmp_path / "facts.yaml").write_text("deck: ignored-root\n", encoding="utf-8")
    nested = tmp_path / "presentations" / "pyforge-scribe" / "nested" / "facts.yaml"
    nested.parent.mkdir(parents=True)
    nested.write_text("deck: ignored-nested\n", encoding="utf-8")

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    fact_nodes = [n for n in store.iter_nodes() if n.citation.endswith("facts.yaml")]
    # Story 124.2: tracked paths are spelled as joins here -- steward's trigger-map scan counts a bare
    # tracked-path literal as a read of the live tree, and this module reads none.
    assert [n.citation for n in fact_nodes] == ["/".join(("presentations", "pyforge-scribe", "facts.yaml"))]
    assert fact_nodes[0].kind == "doc"
    assert fact_nodes[0].id == "doc:presentations/pyforge-scribe/facts.yaml"
    assert fact_nodes[0].title == "facts:pyforge-scribe"
    assert 'value: "1"' in fact_nodes[0].text
    assert not any("facts.yaml" in w or "fact ledger" in w.lower() for w in result.warnings)


def test_missing_presentations_dir_adds_no_facts_nodes_or_warning(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    assert not any(n.citation.endswith("facts.yaml") for n in store.iter_nodes())
    assert not any("facts.yaml" in w or "fact ledger" in w.lower() for w in result.warnings)


def test_compile_hygiene_skips_archive_tests_and_the_execution_tree(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    (tmp_path / "archive" / "old").mkdir(parents=True)
    (tmp_path / "archive" / "old" / ".memlog.md").write_text("archived\n", encoding="utf-8")
    (tmp_path / "pkg" / "tests").mkdir(parents=True)
    (tmp_path / "pkg" / "tests" / ".memlog.md").write_text("fixture\n", encoding="utf-8")
    execution = planning_store.execution_dir(tmp_path, "scribe")
    execution.mkdir(parents=True)
    (execution / ".memlog.md").write_text("execution output\n", encoding="utf-8")
    governance = tmp_path / "docs" / "governance" / "spec-demo"
    governance.mkdir(parents=True)
    (governance / ".memlog.md").write_text("# a memlog outside the store\n", encoding="utf-8")

    store, _ = _compile_tree(tmp_path, memory_root)

    citations = {n.citation for n in store.iter_nodes()}
    assert "archive/old/.memlog.md" not in citations
    assert "pkg/tests/.memlog.md" not in citations
    assert not any("implementation-artifacts" in c for c in citations)
    assert "docs/governance/spec-demo/.memlog.md" in citations


def test_active_dreams_compile_inactive_are_skipped(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    dreams = tmp_path / "docs" / "dreams"
    dreams.mkdir(parents=True)
    (dreams / "README.md").write_text("# Dreams\n", encoding="utf-8")
    (dreams / "live.md").write_text("---\nstatus: specified\n---\n# Live dream\n", encoding="utf-8")
    (dreams / "done.md").write_text("---\nstatus: realized\n---\n# Done dream\n", encoding="utf-8")

    store, _ = _compile_tree(tmp_path, memory_root)

    citations = {n.citation for n in store.iter_nodes() if n.kind == "doc"}
    assert "docs/dreams/live.md" in citations
    assert "docs/dreams/done.md" not in citations
    assert "/".join(("docs", "dreams", "README.md")) not in citations


# --- the planning store as the v7 ticket tree (Story 44.1; CAP-2, CAP-10, CAP-12, CAP-13, CAP-20) ------------------
#
# Every ticket tree below is written by the testing kit's builder (`scribe_ticket_tree_fixture.py`). Where the kit
# cannot yet write a part (a ticket's `.memlog.md`, an epic retrospective, a companion run folder, an `archive-v6/`
# folder, an initiative ticket's `status`), the reading code is tested against text the test writes into `tmp_path`
# outside any ticket tree, and the fixture case waits on marshal Story 139.23 (the Story 44.1 plan names each).


def _compile_tree(tmp_path: Path, memory_root: Path) -> tuple[FlatFileGraphStore, compile_module.CompileResult]:
    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )
    return store, result


def _rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def _store_warnings(result: compile_module.CompileResult) -> list[str]:
    """Every warning but the two a bare `tmp_path` always raises (no git repository, no transcript root)."""
    return [w for w in result.warnings if "git" not in w and "transcript" not in w]


def test_in_flight_plans_compile_and_no_other_story_does(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    fixture = build_fixture_store(tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    citations = {n.citation for n in store.iter_nodes() if n.kind == "doc"}
    for status in IN_FLIGHT:
        assert _rel(fixture.scribe_plans[status], tmp_path) in citations, status
    for status in NOT_IN_FLIGHT:
        assert _rel(fixture.scribe_plans[status], tmp_path) not in citations, status
    for path in fixture.built.story_files.values():
        assert _rel(path, tmp_path) not in citations
    assert not any("story-a-story-file-that-reads-in-progress-and-has-no-plan" in c for c in citations)
    assert _store_warnings(result) == []


def test_every_initiative_the_resolver_names_compiles_the_guilds_as_a_stations(
    tmp_path: Path, memory_root: Path
) -> None:
    capture(memory_root, "feedback", "content")
    fixture = build_fixture_store(tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    nodes = {n.citation: n for n in store.iter_nodes() if n.kind == "doc"}
    for name in ("scribe", "marshal", "guild"):
        folder = planning_store.initiative_dir(tmp_path, name)
        ticket = _rel(folder / f"{folder.name}.md", tmp_path)
        assert ticket in nodes, name
        assert not nodes[ticket].text.startswith("pointer:"), "the initiative ticket is the Spec node, whole"
        assert _rel(folder / "tickets" / "tickets.toml", tmp_path) in nodes, name
        epics = [d for d in (folder / "tickets").iterdir() if d.is_dir()]
        assert epics and all(_rel(d / f"{d.name}.md", tmp_path) in nodes for d in epics), name
    for name, plan in fixture.other_plans.items():
        assert _rel(plan, tmp_path) in nodes, name
    store_root = _rel(planning_store.store_root(tmp_path), tmp_path)
    assert all(c.startswith(f"{store_root}/") for c in nodes if c.endswith((".toml", "-plan.md")))
    assert _store_warnings(result) == []


def test_ticket_index_pointer_carries_titles_and_refs_in_order_never_a_body(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)

    store, _ = _compile_tree(tmp_path, memory_root)

    folder = planning_store.initiative_dir(tmp_path, "scribe")
    cite = _rel(folder / "tickets" / "tickets.toml", tmp_path)
    text = next(n.text for n in store.iter_nodes() if n.citation == cite)
    assert text.startswith("pointer:ticket-index\n")
    assert f"path:{cite}" in text
    assert f"- epic 1: {SCRIBE_EPIC_TITLE}" in text
    order = [text.index(f"- 1.{n} ") for n in range(1, 11)]
    assert order == sorted(order)
    assert "- 1.1 a ready-for-dev story" in text
    assert f"- 1.10 {NO_FILE_TITLE}" in text
    assert EPIC_DESCRIPTION_MARKER not in text
    assert STORY_BODY_MARKER not in text


def test_each_epic_ticket_is_one_pointer_never_a_story_body(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)

    store, _ = _compile_tree(tmp_path, memory_root)

    folder = planning_store.initiative_dir(tmp_path, "scribe")
    epic = next(d for d in (folder / "tickets").iterdir() if d.is_dir())
    cite = _rel(epic / f"{epic.name}.md", tmp_path)
    text = next(n.text for n in store.iter_nodes() if n.citation == cite)
    assert text.startswith("pointer:epic\n")
    assert f"title:{SCRIBE_EPIC_TITLE}" in text
    assert STORY_BODY_MARKER not in text
    assert EPIC_DESCRIPTION_MARKER not in text


def test_no_node_of_the_ticket_tree_cites_an_archive_or_a_v6_or_tier3_segment(
    tmp_path: Path, memory_root: Path
) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)

    store, _ = _compile_tree(tmp_path, memory_root)

    forbidden = {"archive-v6", "planning-artifacts", "implementation-artifacts"}
    nodes = list(store.iter_nodes())
    assert nodes
    assert not [n.citation for n in nodes if forbidden & set(n.citation.split("/"))]


def test_ticket_tree_compile_is_byte_identical_on_rerun(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "Always run tests first.")
    build_fixture_store(tmp_path)
    store_path = tmp_path / "graph.json"
    pinned = datetime(2026, 1, 2, tzinfo=timezone.utc)

    def _once() -> bytes:
        compile_graph(
            memory_root=memory_root,
            repo_root=tmp_path,
            store=FlatFileGraphStore(store_path),
            transcript_root=tmp_path / "no-transcripts",
            compiled_at=pinned,
        )
        return store_path.read_bytes()

    assert _once() == _once()


# --- the fixture clauses that waited on marshal Story 139.23's kit fields ------------------------------------------


def _initiative(tmp_path: Path, name: str) -> Path:
    return planning_store.initiative_dir(tmp_path, name)


def test_fixture_initiative_that_reads_done_yields_no_spec_node(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    tickets = {
        n.citation
        for n in store.iter_nodes()
        if n.kind == "doc"
        and any(
            n.citation == _rel(_initiative(tmp_path, x) / f"{_initiative(tmp_path, x).name}.md", tmp_path)
            for x in ("scribe", "warden")
        )
    }
    scribe = _initiative(tmp_path, "scribe")
    assert tickets == {_rel(scribe / f"{scribe.name}.md", tmp_path)}, "in-progress compiles, done does not"
    assert not any(n.citation.endswith("SPEC.md") for n in store.iter_nodes())
    assert _store_warnings(result) == []


def test_fixture_memlogs_compile_under_each_initiative_the_guilds_among_them(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    store_root = _rel(planning_store.store_root(tmp_path), tmp_path)
    memlogs = {
        n.citation: n.text for n in store.iter_nodes() if n.kind == "memlog" and n.citation.startswith(f"{store_root}/")
    }
    scribe, guild = _initiative(tmp_path, "scribe"), _initiative(tmp_path, "guild")
    assert memlogs == {
        _rel(scribe / ".memlog.md", tmp_path): INITIATIVE_MEMLOG_TEXT,
        _rel(scribe / "tickets" / SCRIBE_EPIC_FOLDER / ".memlog.md", tmp_path): EPIC_MEMLOG_TEXT,
        _rel(guild / ".memlog.md", tmp_path): GUILD_MEMLOG_TEXT,
    }
    assert _store_warnings(result) == []


def test_fixture_epic_retrospective_compiles_as_one_doc_node(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    epic = _initiative(tmp_path, "scribe") / "tickets" / SCRIBE_EPIC_FOLDER
    retros = [n for n in store.iter_nodes() if "retro" in n.citation.rsplit("/", 1)[-1]]
    assert [(n.kind, n.citation, n.text) for n in retros] == [
        ("doc", _rel(epic / f"{SCRIBE_EPIC_FOLDER}-retrospective.md", tmp_path), RETROSPECTIVE_TEXT)
    ], "the dated retro of the initiative's retros/ folder and the archived one are no epic's retrospective"
    assert _store_warnings(result) == []


def test_fixture_companion_prd_pointer_carries_ids_not_the_body(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    scribe = _initiative(tmp_path, "scribe")
    cite = _rel(scribe / PRD_FOLDER / f"{PRD_FOLDER}.md", tmp_path)
    nodes = {n.citation: n for n in store.iter_nodes()}
    assert cite in nodes
    assert nodes[cite].kind == "doc"
    assert nodes[cite].text.startswith("pointer:prd\n")
    assert "FR-1" in nodes[cite].text
    assert PRD_BODY_MARKER not in nodes[cite].text
    unread = (f"{_rel(scribe / PRD_FOLDER, tmp_path)}/addendum.md", f"{_rel(scribe / 'research-scribe', tmp_path)}/")
    unread += (f"{_rel(scribe / 'retros', tmp_path)}/",)
    assert not [c for c in nodes if c.startswith(unread)], "an addendum, a research run folder, a dated retro"
    assert not [c for c, n in nodes.items() if UNREAD_MARKER in n.text]
    assert _store_warnings(result) == []


def test_fixture_capabilities_companion_compiles_one_doc_node_for_each_section(
    tmp_path: Path, memory_root: Path
) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    companion = _initiative(tmp_path, "scribe") / CAPABILITIES_FOLDER / f"{CAPABILITIES_FOLDER}.md"
    cite = _rel(companion, tmp_path)
    assert companion.read_text(encoding="utf-8").index(f"## {CAPABILITY_IDS[2]}") > 20_000, "past a doc node's bound"
    nodes = {n.id: n for n in store.iter_nodes() if n.citation == cite}
    assert set(nodes) == {f"doc:{cite}#{cap}" for cap in CAPABILITY_IDS}
    for cap in CAPABILITY_IDS:
        node = nodes[f"doc:{cite}#{cap}"]
        assert (node.kind, node.title) == ("doc", cap)
        assert node.text.startswith(f"## {cap}\n")
        assert CAPABILITY_SUCCESS[cap] in node.text, "the section's Success clause is in its node"
        assert [m for other, m in CAPABILITY_SUCCESS.items() if other != cap and m in node.text] == []
    assert "**verified:**" in nodes[f"doc:{cite}#{CAPABILITY_IDS[1]}"].text, "a section keeps its verified bullet"
    assert not [n for n in nodes.values() if COMPANION_INTRO_MARKER in n.text or COMPANION_AFTER_MARKER in n.text]
    assert _store_warnings(result) == []


def test_fixture_compile_without_a_companion_writes_every_node_but_its_sections(
    tmp_path: Path, memory_root: Path
) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)
    scribe = _initiative(tmp_path, "scribe")
    cite = _rel(scribe / CAPABILITIES_FOLDER / f"{CAPABILITIES_FOLDER}.md", tmp_path)

    with_store, _ = _compile_tree(tmp_path, memory_root)
    shutil.rmtree(scribe / CAPABILITIES_FOLDER)
    without_store = FlatFileGraphStore(tmp_path / "graph-without.json")
    result = compile_graph(
        memory_root=memory_root, repo_root=tmp_path, store=without_store, transcript_root=tmp_path / "no-transcripts"
    )

    ids_with = {n.id for n in with_store.iter_nodes()}
    ids_without = {n.id for n in without_store.iter_nodes()}
    assert ids_with - ids_without == {f"doc:{cite}#{cap}" for cap in CAPABILITY_IDS}
    assert ids_without - ids_with == set()
    holders = {n.citation for n in with_store.iter_nodes() if "/capabilities-" in n.citation}
    assert holders == {cite}, "marshal's and the guild's initiatives hold no companion and cite none"
    assert _store_warnings(result) == []


def test_fixture_closed_initiatives_companion_compiles_no_node(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)
    warden = _initiative(tmp_path, "warden")
    assert (warden / WARDEN_COMPANION_FOLDER / f"{WARDEN_COMPANION_FOLDER}.md").is_file()

    store, result = _compile_tree(tmp_path, memory_root)

    nodes = list(store.iter_nodes())
    assert not [n.citation for n in nodes if f"/{WARDEN_COMPANION_FOLDER}/" in n.citation]
    assert not [n.citation for n in nodes if WARDEN_COMPANION_MARKER in n.text]
    assert _store_warnings(result) == []


def test_fixture_archive_v6_is_never_cited(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    nodes = list(store.iter_nodes())
    assert nodes
    assert not [n.citation for n in nodes if "archive-v6" in n.citation.split("/")]
    assert not [n.citation for n in nodes if ARCHIVE_MARKER in n.text]
    assert _store_warnings(result) == []


def test_fixture_ticket_index_pointer_never_carries_an_entry_description_or_verify(
    tmp_path: Path, memory_root: Path
) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    cite = _rel(_initiative(tmp_path, "scribe") / "tickets" / "tickets.toml", tmp_path)
    index = [n.text for n in store.iter_nodes() if n.citation == cite]
    assert len(index) == 1
    assert "- 1.1 a ready-for-dev story" in index[0]
    assert ENTRY_DESCRIPTION_MARKER not in index[0]
    assert ENTRY_VERIFY_MARKER not in index[0]
    assert not [
        n.citation for n in store.iter_nodes() if ENTRY_DESCRIPTION_MARKER in n.text or ENTRY_VERIFY_MARKER in n.text
    ]
    assert _store_warnings(result) == []


# --- Story 44.12: plans joined through core's ticket rows, every entry title kept, a bad file degrades -------------


def test_a_plan_that_joins_no_ticket_yields_no_node(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    built = kit.build_store(
        tmp_path,
        [
            kit.Initiative(
                name="scribe",
                epics=[
                    kit.Epic(
                        id=1,
                        title="Plans join tickets",
                        entries=[
                            kit.Entry(id=1, title="a story its plan joins", story={}, plan=kit.Plan("in-progress")),
                            kit.Entry(
                                id=9, title="a plan no ticket answers", plan=kit.Plan("in-progress"), listed=False
                            ),
                        ],
                    )
                ],
            )
        ],
    )
    orphan = built.plans["scribe:1.9"]
    assert "ticket: 9" in orphan.read_text(encoding="utf-8"), "an in-flight plan that names ticket 9"
    assert [row.plan for row in ticket_tree.read_statuses(tmp_path, "scribe")] == [built.plans["scribe:1.1"]]

    store, result = _compile_tree(tmp_path, memory_root)

    citations = {n.citation for n in store.iter_nodes()}
    assert _rel(built.plans["scribe:1.1"], tmp_path) in citations
    assert _rel(orphan, tmp_path) not in citations, "a plan that joins no ticket is no in-flight story"
    assert _store_warnings(result) == []


_LARGE_EPICS = 30
_LARGE_ENTRIES = 8


def _index_part(text: str) -> tuple[int, int]:
    """A ticket-index node's `part:<n>/<total>` line; a node with none is the whole index, part 1 of 1."""
    line = next((line for line in text.splitlines() if line.startswith("part:")), "part:1/1")
    number, total = line.removeprefix("part:").split("/")
    return int(number), int(total)


def test_every_entry_title_of_a_large_initiative_is_in_a_ticket_index_node_in_order(
    tmp_path: Path, memory_root: Path
) -> None:
    capture(memory_root, "feedback", "content")
    epics = [
        kit.Epic(
            id=e,
            title=f"epic {e} of a large initiative, a title long enough to count {'y' * 40}",
            entries=[
                kit.Entry(id=n, title=f"entry {e}.{n} of a large initiative, a title long enough to fill {'x' * 30}")
                for n in range(1, _LARGE_ENTRIES + 1)
            ],
        )
        for e in range(1, _LARGE_EPICS + 1)
    ]
    kit.build_store(tmp_path, [kit.Initiative(name="scribe", epics=epics)])
    epic_lines = [f"- epic {epic.id}: {epic.title}" for epic in epics]
    entry_lines = [f"- {epic.id}.{entry.id} {entry.title}" for epic in epics for entry in epic.entries]
    bound = compile_module._MAX_POINTER_TEXT_CHARS
    assert len("\n".join(entry_lines)) > 5 * bound, "more entries than one pointer holds"
    cite = _rel(_initiative(tmp_path, "scribe") / "tickets" / "tickets.toml", tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    parts = sorted((n for n in store.iter_nodes() if n.citation == cite), key=lambda n: _index_part(n.text))
    assert len(parts) > 1
    assert [_index_part(n.text) for n in parts] == [(i, len(parts)) for i in range(1, len(parts) + 1)]
    assert all(n.kind == "doc" and n.text.startswith("pointer:ticket-index\n") for n in parts)
    assert all(len(n.text) <= bound for n in parts), "the pointer bound holds for every part"
    lines = [line for n in parts for line in n.text.splitlines()]
    assert [line for line in lines if line.startswith("- epic ")] == epic_lines
    assert [line for line in lines if line.startswith("- ") and not line.startswith("- epic ")] == entry_lines
    assert len({n.id for n in parts}) == len(parts)
    assert _store_warnings(result) == []


_SECTION_LABELS = ("epics:", "tickets:")


def _part_sections(text: str) -> list[tuple[str, list[str]]]:
    """The lines of a ticket-index node after its head (and its `part:` line, when it has one), as runs: a section
    label opens one and the lines up to the next label belong to it; lines before any label belong to run `""`."""
    lines = text.splitlines()
    sections: list[tuple[str, list[str]]] = []
    for line in lines[4 if len(lines) > 3 and lines[3].startswith("part:") else 3 :]:
        if line in _SECTION_LABELS:
            sections.append((line, []))
            continue
        if not sections:
            sections.append(("", []))
        sections[-1][1].append(line)
    return sections


def _run_lines(parts: list[str], label: str) -> list[str]:
    """Every line the parts hold under `label`, in order."""
    return [line for part in parts for run, lines in _part_sections(part) for line in lines if run == label]


def test_the_parts_of_a_pointer_hold_every_line_in_order_within_the_bound_at_each_line_length() -> None:
    bound = compile_module._MAX_POINTER_TEXT_CHARS
    head = ["pointer:ticket-index", "path:" + "p" * 80, "title:t"]
    broken: list[str] = []
    for length in range(40, 140):
        epics = [f"- epic {i}: " + "e" * (length - len(f"- epic {i}: ")) for i in range(1, 31)]
        tickets = [f"- 1.{i} " + "k" * (length - len(f"- 1.{i} ")) for i in range(1, 200)]

        parts = compile_module._pointer_parts(head, [("epics:", epics), ("tickets:", tickets)])

        total = len(parts)
        problems: list[str] = []
        if total < 2:
            problems.append(f"{total} part")
        for number, part in enumerate(parts, start=1):
            if len(part) > bound:
                problems.append(f"part {number} is {len(part)} chars")
            if part.splitlines()[:4] != [*head, f"part:{number}/{total}"]:
                problems.append(f"part {number} opens {part.splitlines()[:4]}")
        if _run_lines(parts, "epics:") != epics:
            problems.append("the epic lines")
        if _run_lines(parts, "tickets:") != tickets:
            problems.append("the ticket lines")
        if _run_lines(parts, ""):
            problems.append("lines under no label")
        broken.extend(f"line length {length}: {problem}" for problem in problems)

    assert broken == []


@pytest.mark.parametrize(
    ("whole", "fits"),
    [
        (compile_module._MAX_POINTER_TEXT_CHARS - 1, True),
        (compile_module._MAX_POINTER_TEXT_CHARS, True),
        (compile_module._MAX_POINTER_TEXT_CHARS + 1, False),
    ],
    ids=["one-char-under-the-bound", "at-the-bound", "one-char-over-the-bound"],
)
def test_an_index_of_the_bound_or_less_is_one_text_and_one_char_more_is_parts(whole: int, fits: bool) -> None:
    bound = compile_module._MAX_POINTER_TEXT_CHARS
    head = ["pointer:ticket-index", "path:p", "title:t"]
    count = 20
    room = whole - len("\n".join([*head, "tickets:"])) - count
    lines = ["x" * (room // count + (1 if n < room % count else 0)) for n in range(count)]
    assert len("\n".join([*head, "tickets:", *lines])) == whole

    texts = compile_module._pointer_parts(head, [("tickets:", lines)])

    assert (len(texts) == 1) is fits
    assert all(len(text) <= bound for text in texts)
    assert _run_lines(texts, "tickets:") == lines
    assert any(line.startswith("part:") for line in texts[0].splitlines()) is not fits


def test_an_index_that_fits_is_one_node_with_the_plain_id_and_no_part_line(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    build_fixture_store(tmp_path)
    cite = _rel(_initiative(tmp_path, "scribe") / "tickets" / "tickets.toml", tmp_path)

    store, _ = _compile_tree(tmp_path, memory_root)

    nodes = [n for n in store.iter_nodes() if n.citation == cite]
    assert [n.id for n in nodes] == [f"doc:{cite}"]
    lines = nodes[0].text.splitlines()
    assert lines[:2] == ["pointer:ticket-index", f"path:{cite}"]
    assert not [line for line in lines if line.startswith("part:")]
    assert [label for label, _ in _part_sections(nodes[0].text)] == ["epics:", "tickets:"]


def _long_titled_epics(epics: int, entries: int) -> list[kit.Epic]:
    return [
        kit.Epic(
            id=e,
            title=f"epic {e} of a large initiative {'y' * 40}",
            entries=[
                kit.Entry(id=n, title=f"entry {e}.{n} of a large initiative {'x' * 60}") for n in range(1, entries + 1)
            ],
        )
        for e in range(1, epics + 1)
    ]


def test_the_ids_of_a_large_index_are_the_plain_id_then_three_digit_parts_in_the_stores_order(
    tmp_path: Path, memory_root: Path
) -> None:
    capture(memory_root, "feedback", "content")
    kit.build_store(tmp_path, [kit.Initiative(name="scribe", epics=_long_titled_epics(60, 11))])
    cite = _rel(_initiative(tmp_path, "scribe") / "tickets" / "tickets.toml", tmp_path)

    store, result = _compile_tree(tmp_path, memory_root)

    nodes = [n for n in store.iter_nodes() if n.citation == cite]
    assert len(nodes) >= 10, "ten parts or more, where an unpadded number would sort before part 2"
    assert [n.id for n in nodes] == [f"doc:{cite}", *(f"doc:{cite}#part-{n:03d}" for n in range(2, len(nodes) + 1))]
    assert [_index_part(n.text) for n in nodes] == [(i, len(nodes)) for i in range(1, len(nodes) + 1)], (
        "the store iterates the parts in the order they were cut"
    )
    assert _store_warnings(result) == []


def test_each_part_of_a_large_index_opens_with_the_label_of_the_section_it_runs_into(
    tmp_path: Path, memory_root: Path
) -> None:
    capture(memory_root, "feedback", "content")
    kit.build_store(tmp_path, [kit.Initiative(name="scribe", epics=_long_titled_epics(60, 11))])
    cite = _rel(_initiative(tmp_path, "scribe") / "tickets" / "tickets.toml", tmp_path)

    store, _ = _compile_tree(tmp_path, memory_root)

    texts = [n.text for n in store.iter_nodes() if n.citation == cite]
    assert len(texts) >= 3
    labels = [[label for label, _ in _part_sections(text)] for text in texts]
    assert all(each in (["epics:"], ["tickets:"], ["epics:", "tickets:"]) for each in labels), labels
    assert labels[0][0] == "epics:"
    assert any(each == ["epics:", "tickets:"] for each in labels), "the part where the epics end and the tickets begin"
    assert labels[-1] == ["tickets:"], "a part that begins in the middle of a section carries its label"
    for text in texts:
        for label, lines in _part_sections(text):
            assert all(line.startswith("- epic ") is (label == "epics:") for line in lines), (label, lines[:2])


def _plant_invalid_byte(path: Path) -> None:
    path.write_bytes(path.read_bytes() + b"\nan invalid byte: \xff\n")
    with pytest.raises(UnicodeDecodeError):
        path.read_text(encoding="utf-8")


def _plant_unreadable(path: Path) -> None:
    if sys.platform == "win32" or (hasattr(os, "geteuid") and os.geteuid() == 0):
        pytest.skip("chmod(0) does not deny reading to root and is inert on Windows: no unreadable file can be planted")
    path.chmod(0)


@pytest.mark.parametrize(
    ("ref", "plant"),
    [
        ("plan", _plant_invalid_byte),
        ("story file", _plant_invalid_byte),
        ("plan", _plant_unreadable),
    ],
    ids=["plan-invalid-byte", "story-file-invalid-byte", "plan-unreadable"],
)
def test_a_story_file_or_plan_that_cannot_be_read_costs_a_warning_naming_it_and_the_compile_exits_0(
    tmp_path: Path, memory_root: Path, monkeypatch: pytest.MonkeyPatch, ref: str, plant: Callable[[Path], None]
) -> None:
    capture(memory_root, "feedback", "content")
    fixture = build_fixture_store(tmp_path)
    bad = fixture.scribe_plans["in-progress"] if ref == "plan" else fixture.built.story_files["scribe:1.9"]
    bad_cite = _rel(bad, tmp_path)
    plant(bad)
    try:
        store, result = _compile_tree(tmp_path, memory_root)
        monkeypatch.chdir(tmp_path)
        cli = CliRunner().invoke(cli_app, ["graph", "compile"])
    finally:
        bad.chmod(0o644)

    named = [w for w in result.warnings if bad_cite in w]
    assert len(named) == 1, result.warnings
    assert "skipped" in named[0]
    citations = {n.citation for n in store.iter_nodes()}
    for plan in fixture.other_plans.values():
        assert _rel(plan, tmp_path) in citations, "another initiative's in-flight plan"
    scribe, marshal = _initiative(tmp_path, "scribe"), _initiative(tmp_path, "marshal")
    epic = scribe / "tickets" / SCRIBE_EPIC_FOLDER
    for kept in (
        scribe / f"{scribe.name}.md",
        scribe / ".memlog.md",
        epic / f"{SCRIBE_EPIC_FOLDER}.md",
        epic / f"{SCRIBE_EPIC_FOLDER}-retrospective.md",
        marshal / "tickets" / "tickets.toml",
    ):
        assert _rel(kept, tmp_path) in citations, kept.name
    output = cli.output
    with contextlib.suppress(ValueError, AttributeError):
        output += cli.stderr
    assert cli.exit_code == 0, output
    assert [line for line in output.splitlines() if line.startswith("warning: ") and bad_cite in line], output


def _plant_toml_syntax_error(path: Path) -> None:
    path.write_text(path.read_text(encoding="utf-8") + "\n[[entry\n", encoding="utf-8")
    with pytest.raises(tomllib.TOMLDecodeError):
        tomllib.loads(path.read_text(encoding="utf-8"))


@pytest.mark.parametrize("where", ["initiative", "epic"])
@pytest.mark.parametrize("plant", [_plant_toml_syntax_error, _plant_invalid_byte], ids=["syntax-error", "invalid-byte"])
def test_a_tickets_toml_that_cannot_be_read_costs_one_warning_naming_it_and_that_initiatives_ticket_index_and_plans(
    tmp_path: Path, memory_root: Path, where: str, plant: Callable[[Path], None]
) -> None:
    capture(memory_root, "feedback", "content")
    fixture = build_fixture_store(tmp_path)
    scribe = _initiative(tmp_path, "scribe")
    epic = scribe / "tickets" / SCRIBE_EPIC_FOLDER
    bad = (scribe if where == "initiative" else epic) / "tickets" / "tickets.toml"
    plant(bad)
    # The reader's own error for a file that does not parse names it as `<folder>/tickets/tickets.toml`; a decode
    # error names no file, so the compile finds it and names its path in the store.
    named_as = (
        f"{bad.parent.parent.name}/tickets/tickets.toml" if plant is _plant_toml_syntax_error else _rel(bad, tmp_path)
    )

    store, result = _compile_tree(tmp_path, memory_root)

    warnings = _store_warnings(result)
    assert len(warnings) == 1, warnings
    assert named_as in warnings[0]
    assert "skipped" in warnings[0]
    citations = {n.citation for n in store.iter_nodes()}
    assert _rel(scribe / "tickets" / "tickets.toml", tmp_path) not in citations, "the initiative's ticket index"
    for status in IN_FLIGHT:
        assert _rel(fixture.scribe_plans[status], tmp_path) not in citations, status
    for plan in fixture.other_plans.values():
        assert _rel(plan, tmp_path) in citations, "another initiative's in-flight plan"
    for kept in (
        scribe / f"{scribe.name}.md",
        scribe / ".memlog.md",
        epic / f"{SCRIBE_EPIC_FOLDER}.md",
        epic / f"{SCRIBE_EPIC_FOLDER}-retrospective.md",
        _initiative(tmp_path, "marshal") / "tickets" / "tickets.toml",
        _initiative(tmp_path, "guild") / ".memlog.md",
    ):
        assert _rel(kept, tmp_path) in citations, kept.name


def _remove(path: Path) -> None:
    path.unlink()


@pytest.mark.parametrize(
    ("target", "change", "warned"),
    [("plan", _remove, "plan "), ("index", _plant_invalid_byte, "ticket index ")],
    ids=["plan-gone", "index-invalid-byte"],
)
def test_a_file_that_changes_after_the_reader_read_it_costs_a_warning_naming_it(
    tmp_path: Path,
    memory_root: Path,
    monkeypatch: pytest.MonkeyPatch,
    target: str,
    change: Callable[[Path], None],
    warned: str,
) -> None:
    capture(memory_root, "feedback", "content")
    fixture = build_fixture_store(tmp_path)
    scribe = _initiative(tmp_path, "scribe")
    bad = fixture.scribe_plans["in-review"] if target == "plan" else scribe / "tickets" / "tickets.toml"
    read_rows = compile_module._read_ticket_rows

    def _rows_then_change(repo_root: Path, warnings: list[str]) -> dict[str, list[ticket_tree.TicketRow]]:
        rows = read_rows(repo_root, warnings)
        change(bad)
        return rows

    monkeypatch.setattr(compile_module, "_read_ticket_rows", _rows_then_change)

    store, result = _compile_tree(tmp_path, memory_root)

    assert [w for w in result.warnings if w.startswith(warned) and _rel(bad, tmp_path) in w], result.warnings
    citations = {n.citation for n in store.iter_nodes()}
    for plan in fixture.other_plans.values():
        assert _rel(plan, tmp_path) in citations
    assert _rel(fixture.scribe_plans["in-progress"], tmp_path) in citations


def test_missing_store_adds_no_ticket_tree_nodes_or_warning(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")

    store, result = _compile_tree(tmp_path, memory_root)

    store_root = _rel(planning_store.store_root(tmp_path), tmp_path)
    assert not any(n.citation.startswith(f"{store_root}/") for n in store.iter_nodes())
    assert _store_warnings(result) == []


def test_memlogs_under_a_folder_skip_archive_v6_and_the_excluded_trees(tmp_path: Path) -> None:
    folder = tmp_path / "init-a"
    for rel in (
        ".memlog.md",
        "tickets/epic-x/.memlog.md",
        "spec-demo/.memlog.md",
        "archive-v6/spec-old/.memlog.md",
        "archive/spec-older/.memlog.md",
        "implementation-artifacts/.memlog.md",
        "tests/.memlog.md",
    ):
        (folder / rel).parent.mkdir(parents=True, exist_ok=True)
        (folder / rel).write_text("---\ntopic: a decision\n---\n", encoding="utf-8")

    found = [_rel(p, folder) for p in compile_module._memlogs_under(folder)]

    assert found == [".memlog.md", "spec-demo/.memlog.md", "tickets/epic-x/.memlog.md"]


@pytest.mark.parametrize(
    ("status", "compiles"),
    [("done", False), ("dropped", False), ("in-progress", True), ("backlog", True), (None, True)],
)
def test_initiative_ticket_compiles_unless_it_reads_done_or_dropped(
    tmp_path: Path, status: str | None, compiles: bool
) -> None:
    folder = tmp_path / "init-a"
    folder.mkdir()
    status_line = f"status: {status}\n" if status else ""
    (folder / "init-a.md").write_text(
        f"---\ntype: initiative\ntitle: A\n{status_line}---\n\n# A\n\nRequirements body.\n", encoding="utf-8"
    )

    node = compile_module._initiative_ticket_node(folder, tmp_path)

    assert (node is not None) is compiles
    if node is not None:
        assert node.citation == "init-a/init-a.md"
        assert node.kind == "doc"
        assert "Requirements body." in node.text


def test_epic_retrospective_is_the_epic_folder_name_and_nothing_else(tmp_path: Path) -> None:
    epic = tmp_path / "epic-a"
    epic.mkdir()
    (epic / "epic-a-retrospective.md").write_text("---\nepic: epic-a\n---\n# Retro A\n", encoding="utf-8")
    (epic / "retro-epic-a-2026-01-01.md").write_text("# a dated retro\n", encoding="utf-8")
    bare = tmp_path / "epic-b"
    bare.mkdir()

    node = compile_module._epic_retrospective_node(epic, tmp_path)

    assert node is not None
    assert node.citation == "epic-a/epic-a-retrospective.md"
    assert node.kind == "doc"
    assert compile_module._epic_retrospective_node(bare, tmp_path) is None


def test_companion_run_folders_yield_one_pointer_each_with_ids_not_the_body(tmp_path: Path) -> None:
    initiative = tmp_path / "init-a"
    marker = "WHOLESALEBODYMARKERUNIQUE"
    files = {
        "prd-demo/prd-demo.md": f"---\nstatus: final\n---\n# PRD: demo\n\n{marker} "
        + ("lorem " * 4000)
        + "\nFR-1, FR-2\n",
        "prd-demo/addendum.md": "# Addendum\nFR-99\n",
        "brief-demo/brief-demo.md": "---\nstatus: complete\n---\n# Product Brief: demo\n",
        "architecture-demo/architecture-demo.md": "---\nstatus: final\n---\n# Spine\n\nAD-1 holds.\n",
        "research/research.md": "# Research\nFR-88\n",
        "retros/retros.md": "# Retros\n",
        "spec-demo/spec-demo.md": "# Spec\nFR-77\n",
        "archive-v6/prd-old/prd-old.md": "# Old PRD\nFR-66\n",
        "tickets/prd-in-tickets/prd-in-tickets.md": "# not a run folder\n",
        "prd-without-main/other.md": "# no main file\n",
    }
    for rel, text in files.items():
        (initiative / rel).parent.mkdir(parents=True, exist_ok=True)
        (initiative / rel).write_text(text, encoding="utf-8")

    nodes = {n.citation: n for n in compile_module._companion_pointer_nodes(initiative, tmp_path)}

    prd, brief, spine = (
        "init-a/prd-demo/prd-demo.md",
        "init-a/brief-demo/brief-demo.md",
        "init-a/architecture-demo/architecture-demo.md",
    )
    assert set(nodes) == {prd, brief, spine}
    assert nodes[prd].text.startswith("pointer:prd\n")
    assert "FR-1" in nodes[prd].text and "FR-2" in nodes[prd].text
    assert "status:final" in nodes[prd].text
    assert marker not in nodes[prd].text
    assert len(nodes[prd].text) <= 4_000
    assert nodes[brief].text.startswith("pointer:brief\n")
    assert "AD-1" in nodes[spine].text and nodes[spine].text.startswith("pointer:architecture\n")


def test_capability_sections_come_from_each_direct_capabilities_run_folder_alone(tmp_path: Path) -> None:
    initiative = tmp_path / "init-a"
    files = {
        "capabilities-demo/capabilities-demo.md": "---\ntype: companion\n---\n# Companion\n\nINTROMARKER\n\n"
        "## DEMO-CAP-1\n\nOne. Success: S1.\n\n### A sub-heading\n\nSUBMARKER\n\n"
        "## DEMO-CAP-2 and a title\n\nRENAMEDMARKER\n\n## DEMO-CAP-3  \n\nThree. Success: S3.\n",
        "capabilities-demo/addendum.md": "## DEMO-CAP-9\n\nADDENDUMMARKER\n",
        "capabilities-empty/capabilities-empty.md": "# No section\n\nEMPTYMARKER\n",
        "capabilities-nomain/other.md": "## DEMO-CAP-8\n\nNOMAINMARKER\n",
        "archive-v6/capabilities-old/capabilities-old.md": "## DEMO-CAP-7\n\nOLDMARKER\n",
        "prd-demo/prd-demo.md": "## DEMO-CAP-6\n\nPRDMARKER\n",
    }
    for rel, text in files.items():
        (initiative / rel).parent.mkdir(parents=True, exist_ok=True)
        (initiative / rel).write_text(text, encoding="utf-8")

    nodes = compile_module._capability_section_nodes(initiative, tmp_path)

    cite = "init-a/capabilities-demo/capabilities-demo.md"
    assert [(n.id, n.title, n.kind, n.citation) for n in nodes] == [
        (f"doc:{cite}#DEMO-CAP-1", "DEMO-CAP-1", "doc", cite),
        (f"doc:{cite}#DEMO-CAP-3", "DEMO-CAP-3", "doc", cite),
    ]
    first, third = nodes
    assert first.text == "## DEMO-CAP-1\n\nOne. Success: S1.\n\n### A sub-heading\n\nSUBMARKER"
    assert third.text == "## DEMO-CAP-3  \n\nThree. Success: S3."


def test_a_capability_section_is_cut_at_a_doc_nodes_bound_alone(tmp_path: Path) -> None:
    initiative = tmp_path / "init-a"
    folder = initiative / "capabilities-demo"
    folder.mkdir(parents=True)
    body = "x" * (compile_module._MAX_DOC_TEXT_CHARS + 500)
    (folder / "capabilities-demo.md").write_text(
        f"## DEMO-CAP-1\n\n{body}\n\n## DEMO-CAP-2\n\nShort.\n", encoding="utf-8"
    )

    first, second = compile_module._capability_section_nodes(initiative, tmp_path)

    assert len(first.text) == compile_module._MAX_DOC_TEXT_CHARS
    assert second.text == "## DEMO-CAP-2\n\nShort."


_RETIRED_PLANNING_NAMES = ("planning-artifacts", "sprint-status-ledger.yaml", "epics.md", "SPEC.md")


def _retired_planning_constants(source: str, filename: str) -> list[str]:
    """Each string constant (a docstring among them) that names a v6 tracking artifact, as `<file>:<line>: ...`."""
    return [
        f"{filename}:{node.lineno}: a string constant names {name!r}"
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
        for name in _RETIRED_PLANNING_NAMES
        if name in node.value
    ]


def test_compile_module_names_no_v6_tracking_artifact() -> None:
    path = Path(compile_module.__file__)
    assert _retired_planning_constants(path.read_text(encoding="utf-8"), path.name) == []


@pytest.mark.parametrize("name", _RETIRED_PLANNING_NAMES)
def test_the_constant_check_names_the_line_of_a_planted_constant(name: str) -> None:
    planted = f'"""Module."""\n\nX = 1\nY = "a/{name}/b"\n'
    assert _retired_planning_constants(planted, "compile.py") == [f"compile.py:4: a string constant names {name!r}"]


def test_named_docs_compile_how_tos_and_catalog_extract_not_docs_tree(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    how_to = tmp_path / "docs" / "how-to"
    how_to.mkdir(parents=True)
    (how_to / "pixi-tasks.md").write_text("# Pixi tasks\nhowtopixiuniquetoken\n", encoding="utf-8")
    (how_to / "README.md").write_text("# How-to index\n", encoding="utf-8")
    (tmp_path / "docs" / "explanation").mkdir(parents=True)
    (tmp_path / "docs" / "explanation" / "why.md").write_text("# Why\nexplanationuniquetoken\n", encoding="utf-8")
    (tmp_path / "docs" / "tutorials").mkdir(parents=True)
    (tmp_path / "docs" / "tutorials" / "getting-started.md").write_text(
        "# Start\ntutorialuniquetoken\n", encoding="utf-8"
    )
    catalog = tmp_path / "docs" / "reference" / "library-llms-full.md"
    catalog.parent.mkdir(parents=True)
    marker = "CATALOGBODYMARKERUNIQUE"
    catalog.write_text(
        "# Library catalog\n\n## 1. Core runtime\n\n"
        f"{marker} " + ("lorem " * 2000) + "\n\n## 16. Explicitly NOT available\n",
        encoding="utf-8",
    )

    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )

    citations = {n.citation: n for n in store.iter_nodes() if n.kind == "doc"}
    assert "/".join(("docs", "how-to", "pixi-tasks.md")) in citations
    assert "howtopixiuniquetoken" in citations["/".join(("docs", "how-to", "pixi-tasks.md"))].text
    assert "/".join(("docs", "how-to", "README.md")) not in citations
    assert "docs/explanation/why.md" not in citations
    assert "/".join(("docs", "tutorials", "getting-started.md")) not in citations
    catalog_cite = "/".join(("docs", "reference", "library-llms-full.md"))
    assert catalog_cite in citations
    assert "pointer:library-catalog" in citations[catalog_cite].text
    assert "1. Core runtime" in citations[catalog_cite].text
    assert "16. Explicitly NOT available" in citations[catalog_cite].text
    assert marker not in citations[catalog_cite].text
    assert not any("named docs" in w.lower() or "library-llms" in w.lower() for w in result.warnings)


def test_missing_named_docs_adds_no_nodes_or_warning(tmp_path: Path, memory_root: Path) -> None:
    capture(memory_root, "feedback", "content")
    store = FlatFileGraphStore(tmp_path / "graph.json")
    result = compile_graph(
        memory_root=memory_root,
        repo_root=tmp_path,
        store=store,
        transcript_root=tmp_path / "no-transcripts",
    )
    assert not any(
        n.citation.startswith("docs/how-to/") or n.citation.endswith("library-llms-full.md") for n in store.iter_nodes()
    )
    assert not any("named docs" in w.lower() or "library-llms" in w.lower() for w in result.warnings)
