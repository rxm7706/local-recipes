"""``stamps.py``: a derived artifact's ``<artifact-path>.stamp.json`` names the hash of
each input and the tool versions that derived it -- never a commit, an etag or a time
(spec-pyforge-herald CAP-33 as amended 2026-11-28; herald Story 67.5).

``test_a_stamp_names_input_hashes_and_tools_never_a_commit_or_an_etag`` and
``test_a_stamp_does_not_change_on_unchanged_inputs`` are CAP-33's success clause: they
fail by name when a stamp names a commit or an etag in place of an input hash, or
changes on unchanged inputs. Cases that derive from an uncommitted input run against a
real, throwaway git repo under ``tmp_path``: the stamp records no working-tree state.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

import pytest

from pyforge.herald.errors import HeraldError
from pyforge.herald.stamps import Stamp, hash_inputs, is_current, read_stamp, write_stamp

TOOLS = {"pyforge-herald": "0.1.0", "deck_export.py": "0123456789abcdef", "marp-cli": "4.2.3"}


def _init_git_repo(root: Path) -> None:
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.name", "Test"], cwd=root, check=True)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=root, check=True)


def _deck(root: Path) -> tuple[Path, Path]:
    source = root / "presentations" / "pyforge-demo" / "src" / "marp" / "pyforge-demo-deck-2026-01-01.md"
    source.parent.mkdir(parents=True)
    source.write_text("# Demo\n", encoding="utf-8")
    artifact = root / "presentations" / "pyforge-demo" / "src" / "pptx" / "pyforge-demo-deck-2026-01-01.pptx"
    artifact.parent.mkdir(parents=True)
    artifact.write_bytes(b"binary")
    return source, artifact


def _sidecar(artifact: Path) -> Path:
    return artifact.with_name(artifact.name + ".stamp.json")


def test_a_stamp_names_input_hashes_and_tools_never_a_commit_or_an_etag(tmp_path: Path) -> None:
    source, artifact = _deck(tmp_path)

    assert write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS) is True

    raw = json.loads(_sidecar(artifact).read_text(encoding="utf-8"))
    assert set(raw) == {"inputs", "tools"}
    assert raw["inputs"] == {
        "presentations/pyforge-demo/src/marp/pyforge-demo-deck-2026-01-01.md": hashlib.sha256(b"# Demo\n").hexdigest()
    }
    assert raw["tools"] == TOOLS
    assert not {"tree", "etag", "derived_at"} & set(raw)
    stamp = read_stamp(artifact)
    assert isinstance(stamp, Stamp)
    assert not stamp.legacy
    assert dict(stamp.inputs) == raw["inputs"]
    assert dict(stamp.tools) == TOOLS


def test_a_stamp_does_not_change_on_unchanged_inputs(tmp_path: Path) -> None:
    source, artifact = _deck(tmp_path)
    write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS)
    sidecar = _sidecar(artifact)
    before = (sidecar.read_bytes(), sidecar.stat().st_mtime_ns)

    assert write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS) is False

    assert (sidecar.read_bytes(), sidecar.stat().st_mtime_ns) == before


def test_a_moved_input_or_tool_rewrites_the_stamp(tmp_path: Path) -> None:
    source, artifact = _deck(tmp_path)
    write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS)
    source.write_text("# Demo, edited\n", encoding="utf-8")
    assert write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS) is True
    assert next(iter(read_stamp(artifact).inputs.values())) == hashlib.sha256(b"# Demo, edited\n").hexdigest()
    newer = {**TOOLS, "marp-cli": "4.3.0"}
    assert write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=newer) is True
    assert read_stamp(artifact).tools["marp-cli"] == "4.3.0"


def test_stamp_path_appends_stamp_json_to_the_full_filename(tmp_path: Path) -> None:
    """``<artifact-path>.stamp.json`` -- appended to the whole filename, not a suffix swap."""
    source, artifact = _deck(tmp_path)
    write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS)
    assert _sidecar(artifact).is_file()
    assert not artifact.with_suffix(".stamp.json").exists()


def test_deriving_from_a_dirty_tree_is_never_refused_and_names_no_working_tree_state(tmp_path: Path) -> None:
    """A stamp names inputs and tools only: an input left uncommitted at derive time is
    never refused and never recorded, so nothing in the stamp goes stale on a commit."""
    source, artifact = _deck(tmp_path)
    _init_git_repo(tmp_path)
    source.write_text("# Demo, uncommitted\n", encoding="utf-8")

    assert write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS) is True

    assert set(json.loads(_sidecar(artifact).read_text(encoding="utf-8"))) == {"inputs", "tools"}
    assert read_stamp(artifact).uncommitted == ()


def test_committing_an_uncommitted_input_does_not_rewrite_the_stamp(tmp_path: Path) -> None:
    """A stamp changes only when an input or a tool version does -- not when an input
    left uncommitted at derive time is committed."""
    source, artifact = _deck(tmp_path)
    _init_git_repo(tmp_path)
    source.write_text("# Demo, uncommitted\n", encoding="utf-8")
    write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS)
    before = _sidecar(artifact).read_bytes()
    subprocess.run(["git", "commit", "-qam", "commit it"], cwd=tmp_path, check=True)
    assert write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS) is False
    assert _sidecar(artifact).read_bytes() == before


def test_an_older_stamp_carrying_uncommitted_reads_is_current_and_the_next_write_drops_it(tmp_path: Path) -> None:
    source, artifact = _deck(tmp_path)
    rel = "presentations/pyforge-demo/src/marp/pyforge-demo-deck-2026-01-01.md"
    old = {"inputs": hash_inputs(tmp_path, (source,)), "tools": TOOLS, "uncommitted": [rel]}
    _sidecar(artifact).write_text(json.dumps(old), encoding="utf-8")

    assert read_stamp(artifact).uncommitted == (rel,)
    assert is_current(artifact, repo_root=tmp_path, inputs=(source,), tools=TOOLS)
    assert write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS) is True
    assert set(json.loads(_sidecar(artifact).read_text(encoding="utf-8"))) == {"inputs", "tools"}
    assert write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS) is False


def test_a_stamp_write_runs_no_git(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Nothing about the working tree is asked: a stamp write runs no subprocess at all."""
    source, artifact = _deck(tmp_path)

    def _no_subprocess(*_args, **_kwargs):
        raise AssertionError("a stamp write ran a subprocess")

    monkeypatch.setattr(subprocess, "run", _no_subprocess)
    monkeypatch.setattr(subprocess, "Popen", _no_subprocess)
    assert write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS) is True


def test_is_current_only_while_inputs_and_tools_match(tmp_path: Path) -> None:
    source, artifact = _deck(tmp_path)
    assert not is_current(artifact, repo_root=tmp_path, inputs=(source,), tools=TOOLS)  # no stamp yet
    write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS)
    assert is_current(artifact, repo_root=tmp_path, inputs=(source,), tools=TOOLS)
    assert not is_current(artifact, repo_root=tmp_path, inputs=(source,), tools={**TOOLS, "marp-cli": "9"})
    source.write_text("# moved\n", encoding="utf-8")
    assert not is_current(artifact, repo_root=tmp_path, inputs=(source,), tools=TOOLS)


def test_is_current_is_false_for_a_missing_artifact_or_input(tmp_path: Path) -> None:
    source, artifact = _deck(tmp_path)
    write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS)
    source.unlink()
    assert not is_current(artifact, repo_root=tmp_path, inputs=(source,), tools=TOOLS)
    artifact.unlink()
    assert not is_current(artifact, repo_root=tmp_path, inputs=(), tools=TOOLS)


def test_a_legacy_tree_and_etag_stamp_reads_as_legacy_and_is_never_current(tmp_path: Path) -> None:
    """The tracked stamps of the retired shape read, record no input, and their
    artifacts re-derive at the next refresh."""
    source, artifact = _deck(tmp_path)
    _sidecar(artifact).write_text(
        json.dumps({"tree": "a1b2c3", "etag": "E9", "derived_at": "2026-09-15T00:00:00+00:00"}), encoding="utf-8"
    )
    stamp = read_stamp(artifact)
    assert stamp is not None and stamp.legacy and dict(stamp.inputs) == {}
    assert not is_current(artifact, repo_root=tmp_path, inputs=(source,), tools=TOOLS)
    assert write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS) is True
    assert not read_stamp(artifact).legacy


def test_write_stamp_requires_an_input(tmp_path: Path) -> None:
    _, artifact = _deck(tmp_path)
    with pytest.raises(HeraldError, match="at least one input"):
        write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(), tools=TOOLS)


def test_an_input_outside_the_repository_raises_herald_error(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    root.mkdir()
    _, artifact = _deck(root)
    outside = tmp_path / "elsewhere.md"
    outside.write_text("x", encoding="utf-8")
    with pytest.raises(HeraldError, match="not inside the repository"):
        hash_inputs(root, (outside,))
    with pytest.raises(HeraldError, match="not inside the repository"):
        write_stamp(artifact, repo_root=root, slug="pyforge-demo", inputs=(outside,), tools=TOOLS)


def test_a_missing_input_raises_herald_error_naming_it(tmp_path: Path) -> None:
    source, artifact = _deck(tmp_path)
    source.unlink()
    with pytest.raises(HeraldError, match="pyforge-demo-deck-2026-01-01.md could not be read"):
        write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS)


def test_read_stamp_of_a_missing_sidecar_returns_none(tmp_path: Path) -> None:
    assert read_stamp(tmp_path / "nope.pptx") is None


def test_read_stamp_of_non_json_sidecar_raises_herald_error(tmp_path: Path) -> None:
    artifact = tmp_path / "out.pptx"
    _sidecar(artifact).write_text("not json", encoding="utf-8")
    with pytest.raises(HeraldError, match="not valid JSON"):
        read_stamp(artifact)


def test_read_stamp_of_a_non_object_json_sidecar_raises_herald_error(tmp_path: Path) -> None:
    artifact = tmp_path / "out.pptx"
    _sidecar(artifact).write_text("[1, 2]", encoding="utf-8")
    with pytest.raises(HeraldError, match="JSON object"):
        read_stamp(artifact)


def test_read_stamp_of_a_sidecar_missing_a_field_raises_herald_error(tmp_path: Path) -> None:
    artifact = tmp_path / "out.pptx"
    _sidecar(artifact).write_text(json.dumps({"inputs": {"a": "b"}}), encoding="utf-8")
    with pytest.raises(HeraldError, match="missing field"):
        read_stamp(artifact)


@pytest.mark.parametrize("extra", ["tree", "etag", "derived_at", "typo"])
def test_read_stamp_of_a_new_stamp_with_an_unknown_field_raises_herald_error(tmp_path: Path, extra: str) -> None:
    """A stamp that records inputs and also a commit, an etag or a time is not the
    present shape: refused by name, never silently read."""
    artifact = tmp_path / "out.pptx"
    _sidecar(artifact).write_text(json.dumps({"inputs": {"a": "b"}, "tools": {}, extra: "x"}), encoding="utf-8")
    with pytest.raises(HeraldError, match="unknown field"):
        read_stamp(artifact)


def test_read_stamp_of_a_wrongly_typed_field_raises_herald_error(tmp_path: Path) -> None:
    artifact = tmp_path / "out.pptx"
    _sidecar(artifact).write_text(json.dumps({"inputs": {"a": 1}, "tools": {}}), encoding="utf-8")
    with pytest.raises(HeraldError, match="'inputs' must map strings to strings"):
        read_stamp(artifact)
    _sidecar(artifact).write_text(json.dumps({"inputs": {}, "tools": {}, "uncommitted": "a"}), encoding="utf-8")
    with pytest.raises(HeraldError, match="'uncommitted' must be a list"):
        read_stamp(artifact)


def test_write_stamp_wraps_a_failed_replace_as_herald_error(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    source, artifact = _deck(tmp_path)

    def _boom(*_args, **_kwargs):
        raise OSError("disk full")

    monkeypatch.setattr("pyforge.herald.stamps.atomic_write_text", _boom)
    with pytest.raises(HeraldError, match="could not write stamp"):
        write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS)


def test_read_stamp_wraps_an_unreadable_sidecar_as_herald_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    artifact = tmp_path / "out.pptx"
    _sidecar(artifact).write_text("{}", encoding="utf-8")
    real = Path.read_text

    def _unreadable(self: Path, *args, **kwargs):
        if self.name.endswith(".stamp.json"):
            raise PermissionError("denied")
        return real(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", _unreadable)
    with pytest.raises(HeraldError, match="could not be read"):
        read_stamp(artifact)


def test_write_stamp_writes_atomically_leaving_no_temp_file(tmp_path: Path) -> None:
    source, artifact = _deck(tmp_path)
    write_stamp(artifact, repo_root=tmp_path, slug="pyforge-demo", inputs=(source,), tools=TOOLS)
    assert sorted(p.name for p in artifact.parent.iterdir()) == sorted([artifact.name, _sidecar(artifact).name])
