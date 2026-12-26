"""Unit tests for ``pyforge.marshal.adapters.harness_bmadloop.BmadLoopHarness``
(Story 1.7, AD-3/AD-19) -- ``ports.HarnessPort``'s sole implementation,
against the REAL installed ``bmad_loop`` 0.9.0 (no fakes for the package
itself; ``cli/init.py::run_preflight``'s own tests in ``test_init.py`` use a
``FakeHarness`` for the CLI-layer I/O matrix). Kept in a file separate from
``test_harness_policy_render.py`` (Story 1.10's own ``render_policy_toml``/
``write_policy_toml`` coverage) since this is a distinct concern: seven new
``HarnessPort`` methods, none of which render or write ``policy.toml``.

Story 1.9 adds a direct-unit-coverage section at the end of this file for
the harness-version-range functions relocated here from ``cli/init.py``
(``harness_version_tuple``, ``harness_version_in_range``, and the new
``harness_version_is_major_mismatch``) -- pure functions, no ``BmadLoopHarness``
instance or real ``bmad_loop`` subprocess call involved.
"""

from __future__ import annotations

import subprocess
import sys

import pytest

from pyforge.marshal.adapters.harness_bmadloop import (
    BmadLoopHarness,
    HarnessError,
    harness_version_in_range,
    harness_version_is_major_mismatch,
    harness_version_tuple,
)

# Story 116.2 (MARSHL-CAP-305): a path literal that names a tracked file is joined from its
# segments, so steward's trigger-map derivation does not read it as a file this suite opens -- each is a
# fixture path or a value the code under test names, never a read of the tracked tree.


@pytest.fixture
def harness() -> BmadLoopHarness:
    return BmadLoopHarness()


# --- binary_present ----------------------------------------------------------


def test_binary_present_true_for_the_real_harness_binary(harness):
    assert harness.binary_present("bmad-loop") is True


def test_binary_present_false_when_not_on_path(harness, monkeypatch, tmp_path):
    monkeypatch.setenv("PATH", str(tmp_path))
    assert harness.binary_present("bmad-loop") is False


def test_binary_present_false_for_a_nonsense_name(harness):
    assert harness.binary_present("definitely-not-a-real-binary-xyz") is False


# --- harness_version -----------------------------------------------------------


def test_harness_version_matches_the_real_installed_package(harness):
    """``harness_version()`` reads the same version the installed
    ``bmad_loop`` package reports, whichever release in the declared range
    (``HARNESS_VERSION_RANGE_TEXT``) the environment carries."""
    import bmad_loop

    assert harness.harness_version() == bmad_loop.__version__


def test_harness_version_none_when_binary_absent(harness, monkeypatch, tmp_path):
    monkeypatch.setenv("PATH", str(tmp_path))
    assert harness.harness_version() is None


def test_harness_version_none_on_a_nonzero_exit(harness, monkeypatch):
    import pyforge.marshal.adapters.harness_bmadloop as module

    def _fake_run(args, **kwargs):
        return subprocess.CompletedProcess(args=args, returncode=1, stdout="", stderr="boom")

    monkeypatch.setattr(module.subprocess, "run", _fake_run)
    assert harness.harness_version() is None


def test_harness_version_none_on_unparseable_output(harness, monkeypatch):
    import pyforge.marshal.adapters.harness_bmadloop as module

    def _fake_run(args, **kwargs):
        return subprocess.CompletedProcess(args=args, returncode=0, stdout="\n", stderr="")

    monkeypatch.setattr(module.subprocess, "run", _fake_run)
    assert harness.harness_version() is None


def test_harness_version_none_on_missing_binary_launch_failure(harness, monkeypatch):
    import pyforge.marshal.adapters.harness_bmadloop as module

    def _raise_not_found(*args, **kwargs):
        raise FileNotFoundError("no such file: bmad-loop")

    monkeypatch.setattr(module.subprocess, "run", _raise_not_found)
    assert harness.harness_version() is None


def test_harness_version_none_on_a_hung_process(harness, monkeypatch):
    import pyforge.marshal.adapters.harness_bmadloop as module

    def _raise_timeout(*args, **kwargs):
        raise subprocess.TimeoutExpired(cmd=["bmad-loop"], timeout=10.0)

    monkeypatch.setattr(module.subprocess, "run", _raise_timeout)
    assert harness.harness_version() is None


def test_harness_version_parses_the_token_after_the_last_space(harness, monkeypatch):
    """argparse's own ``action="version"`` output shape: ``"<prog> <version>"``."""
    import pyforge.marshal.adapters.harness_bmadloop as module

    def _fake_run(args, **kwargs):
        return subprocess.CompletedProcess(args=args, returncode=0, stdout="bmad-loop 0.10.2\n", stderr="")

    monkeypatch.setattr(module.subprocess, "run", _fake_run)
    assert harness.harness_version() == "0.10.2"


# --- multiplexer_backend_available ----------------------------------------------


def test_multiplexer_backend_available_returns_a_real_selected_backend(harness):
    backend_name, available = harness.multiplexer_backend_available()
    assert isinstance(backend_name, str) and backend_name
    assert isinstance(available, bool)


def test_multiplexer_backend_available_raises_harness_error_when_bmad_loop_unimportable(harness, monkeypatch):
    # sys.modules[name] = None is the documented way to force ImportError for
    # ONE submodule without disturbing the (already-imported, cached) parent
    # package other tests in this session depend on.
    monkeypatch.setitem(sys.modules, "bmad_loop.adapters.multiplexer", None)
    with pytest.raises(HarnessError, match="not importable"):
        harness.multiplexer_backend_available()


def test_multiplexer_backend_available_returns_empty_when_no_row_is_selected(harness, monkeypatch):
    """No installed multiplexer matches this platform (or all detection
    failed): ``detect_multiplexers()`` can legitimately return rows where
    none has ``selected=True`` -- the empty-sentinel branch, distinct from
    both the real-selected-backend and the raised-error paths above."""
    import bmad_loop.adapters.multiplexer as mux

    def _none_selected():
        return [
            mux.MuxBackendInfo(
                name="tmux",
                matches_platform=False,
                available=False,
                version=None,
                selected=False,
                reason="",
                version_error=None,
            )
        ]

    monkeypatch.setattr(mux, "detect_multiplexers", _none_selected)
    assert harness.multiplexer_backend_available() == ("", False)


def test_multiplexer_backend_available_raises_harness_error_not_raw_on_multiplexer_error(harness, monkeypatch):
    """Review finding: ``HarnessError``'s docstring named ``MultiplexerError``
    as caught-and-re-raised while nothing actually caught it --
    ``detect_multiplexers`` documents "never raises", but this module's own
    contract (no ``bmad_loop`` exception type escapes raw) must not rest on
    an upstream promise."""
    import bmad_loop.adapters.multiplexer as mux

    def _boom():
        raise mux.MultiplexerError("backend probe blew up")

    monkeypatch.setattr(mux, "detect_multiplexers", _boom)
    with pytest.raises(HarnessError, match="multiplexer detection failed"):
        harness.multiplexer_backend_available()


# --- adapter_binary / adapter_seed_files / adapter_first_run_note --------------


def test_adapter_binary_for_the_real_claude_profile(harness, tmp_path):
    assert harness.adapter_binary("claude", tmp_path) == "claude"


def test_adapter_seed_files_for_the_real_claude_profile(harness, tmp_path):
    seed_files = harness.adapter_seed_files("claude", tmp_path)
    assert ".mcp.json" in seed_files
    assert "/".join((".claude", "settings.json")) in seed_files


def test_adapter_first_run_note_for_the_real_claude_profile(harness, tmp_path):
    note = harness.adapter_first_run_note("claude", tmp_path)
    assert "claude" in note


def test_adapter_skill_trees_covers_every_packaged_profile(harness, tmp_path):
    """Story 6.2 (FR-41): every one of the six packaged profiles resolves,
    keyed by adapter name -- ``claude``/``opencode-http`` at the canonical
    tree, the other four at ``.agents/skills`` (this repo's own motivating
    evidence: four of six find nothing without projection)."""
    skill_trees = harness.adapter_skill_trees(tmp_path)
    assert skill_trees["claude"] == ".claude/skills"
    assert skill_trees["opencode-http"] == ".claude/skills"
    for name in ("codex", "gemini", "copilot", "antigravity"):
        assert skill_trees[name] == ".agents/skills"


def test_adapter_skill_trees_includes_a_project_local_overlay(harness, tmp_path):
    profiles_dir = tmp_path / ".bmad-loop" / "profiles"
    profiles_dir.mkdir(parents=True)
    (profiles_dir / "custom.toml").write_text(
        'name = "custom"\nbinary = "custom-cli"\nskill_tree = ".custom/skills"\n[hooks]\ndialect = "none"\n',
        encoding="utf-8",
    )
    skill_trees = harness.adapter_skill_trees(tmp_path)
    assert skill_trees["custom"] == ".custom/skills"


def test_adapter_skill_trees_raises_harness_error_when_bmad_loop_unimportable(harness, tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "bmad_loop.adapters.profile", None)
    with pytest.raises(HarnessError, match="not importable"):
        harness.adapter_skill_trees(tmp_path)


def test_adapter_skill_trees_raises_harness_error_not_raw_when_profile_overlay_is_not_utf8(harness, tmp_path):
    profiles_dir = tmp_path / ".bmad-loop" / "profiles"
    profiles_dir.mkdir(parents=True)
    (profiles_dir / "broken.toml").write_bytes(b'name = "broken"\nbinary = "\xff\xfe"\n')

    with pytest.raises(HarnessError):
        harness.adapter_skill_trees(tmp_path)


def test_adapter_binary_differs_from_name_for_antigravity_profile(harness, tmp_path):
    """The precise reason ``HarnessPort`` needs a dedicated ``adapter_binary``
    method rather than reusing the adapter NAME as its own binary: two of the
    six packaged profiles diverge."""
    assert harness.adapter_binary("antigravity", tmp_path) == "agy"


def test_adapter_binary_raises_harness_error_for_an_unknown_adapter(harness, tmp_path):
    with pytest.raises(HarnessError):
        harness.adapter_binary("not-a-real-adapter", tmp_path)


def test_adapter_seed_files_raises_harness_error_for_an_unknown_adapter(harness, tmp_path):
    with pytest.raises(HarnessError):
        harness.adapter_seed_files("not-a-real-adapter", tmp_path)


def test_adapter_binary_raises_harness_error_when_bmad_loop_unimportable(harness, tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "bmad_loop.adapters.profile", None)
    with pytest.raises(HarnessError, match="not importable"):
        harness.adapter_binary("claude", tmp_path)


def test_adapter_binary_raises_harness_error_not_raw_when_profile_overlay_is_not_utf8(harness, tmp_path):
    """Review finding: ``get_profile`` reads EVERY ``.bmad-loop/profiles/
    *.toml`` overlay file (via ``load_profiles``) before looking up the
    requested name, via plain ``Path.read_text(encoding="utf-8")`` -- a
    corrupt overlay file raises ``UnicodeDecodeError`` RAW, past
    ``ProfileError``, even when looking up an UNRELATED adapter name
    (``claude``, never mentioned in the broken file)."""
    profiles_dir = tmp_path / ".bmad-loop" / "profiles"
    profiles_dir.mkdir(parents=True)
    (profiles_dir / "broken.toml").write_bytes(b'name = "broken"\nbinary = "\xff\xfe"\n')

    with pytest.raises(HarnessError):
        harness.adapter_binary("claude", tmp_path)


def test_adapter_binary_raises_harness_error_when_profile_overlay_field_is_wrong_typed(harness, tmp_path):
    """Same gap as the non-UTF-8 case above, one layer up (second review
    pass): a VALID-TOML overlay with a wrong-typed field
    (``usage_grace_s = "boom"``) must surface as ``HarnessError``, never a
    raw ``ValueError`` -- even when looking up an UNRELATED adapter name
    the broken file never mentions. Under bmad_loop 0.9.x the raw
    ``float()`` coercion escaped ``ProfileError`` and Marshal's own
    catch-all supplied the message; 0.11.x types the error upstream
    (``malformed field value``), which Marshal translates through its
    ``ProfileError`` branch instead -- either way the contract here is the
    exception TYPE, plus a message naming the malformed field value."""
    profiles_dir = tmp_path / ".bmad-loop" / "profiles"
    profiles_dir.mkdir(parents=True)
    (profiles_dir / "broken.toml").write_text(
        'name = "broken"\nbinary = "broken"\nusage_grace_s = "boom"\n[hooks]\ndialect = "none"\n',
        encoding="utf-8",
    )

    with pytest.raises(HarnessError, match="malformed field value"):
        harness.adapter_binary("claude", tmp_path)


def _seed_bmad_config(project, *, valid_config: bool = True) -> None:
    bmad_dir = project / "_bmad" / "bmm"
    bmad_dir.mkdir(parents=True)
    if valid_config:
        (bmad_dir / "config.yaml").write_text(
            "implementation_artifacts: '{project-root}/_bmad-output/implementation-artifacts'\n"
            "planning_artifacts: '{project-root}/_bmad-output/planning'\n",
            encoding="utf-8",
        )


def test_story_feed_error_none_for_a_valid_feed(harness, tmp_path):
    _seed_bmad_config(tmp_path)
    feed_dir = tmp_path / "_bmad-output" / "implementation-artifacts"
    feed_dir.mkdir(parents=True)
    harness.story_feed_path(tmp_path, feed_dir).write_text("development_status: {}\n", encoding="utf-8")
    assert harness.story_feed_error(tmp_path) is None


def test_story_feed_error_when_bmad_config_missing(harness, tmp_path):
    error = harness.story_feed_error(tmp_path)
    assert error is not None
    assert "config" in error.lower() or "bmad" in error.lower()


def test_story_feed_error_when_sprint_status_file_missing(harness, tmp_path):
    _seed_bmad_config(tmp_path)
    error = harness.story_feed_error(tmp_path)
    assert error is not None
    assert "sprint status" in error.lower() or "not found" in error.lower()


def test_story_feed_error_when_sprint_status_is_invalid_yaml(harness, tmp_path):
    _seed_bmad_config(tmp_path)
    feed_dir = tmp_path / "_bmad-output" / "implementation-artifacts"
    feed_dir.mkdir(parents=True)
    harness.story_feed_path(tmp_path, feed_dir).write_text("not: valid: yaml: [", encoding="utf-8")
    error = harness.story_feed_error(tmp_path)
    assert error is not None


def test_story_feed_error_never_raises_when_bmad_config_is_not_utf8(harness, tmp_path):
    """Review finding: ``bmadconfig.load_paths`` reads the module's
    ``config.yaml`` via plain ``Path.read_text(encoding="utf-8")`` BEFORE its
    own ``BmadConfigError`` handling begins -- non-UTF-8 bytes previously
    raised ``UnicodeDecodeError`` RAW past this method's documented "never
    raises" contract."""
    bmad_dir = tmp_path / "_bmad" / "bmm"
    bmad_dir.mkdir(parents=True)
    (bmad_dir / "config.yaml").write_bytes(b"implementation_artifacts: \xff\xfe\n")

    error = harness.story_feed_error(tmp_path)
    assert error is not None


def test_story_feed_error_never_raises_when_bmad_config_top_level_is_a_list(harness, tmp_path):
    """Second review pass, same contract one shape over: ``load_paths`` calls
    ``doc.get(...)`` on whatever ``yaml.safe_load`` returned without an
    isinstance check, so a config.yaml whose top level is a LIST (valid YAML,
    wrong shape) raised ``AttributeError`` RAW past both
    ``BmadConfigError`` and the OSError/UnicodeDecodeError catches."""
    bmad_dir = tmp_path / "_bmad" / "bmm"
    bmad_dir.mkdir(parents=True)
    (bmad_dir / "config.yaml").write_text("- a\n- b\n", encoding="utf-8")

    error = harness.story_feed_error(tmp_path)
    assert error is not None
    # bmad-loop <0.12 raised AttributeError here and marshal's guard reported
    # "invalid bmad-config shape"; 0.12.0 validates the shape itself and raises
    # BmadConfigError("... must contain a top-level mapping"), which the harness
    # passes through verbatim. The contract under test is "never raises, reports".
    assert "shape" in error or "bmad-config" in error or "top-level mapping" in error


def test_story_feed_error_never_raises_when_sprint_status_is_not_utf8(harness, tmp_path):
    """Same gap as the config.yaml case above, one layer down:
    ``sprintstatus.load`` reads the feed file the same unguarded way."""
    _seed_bmad_config(tmp_path)
    feed_dir = tmp_path / "_bmad-output" / "implementation-artifacts"
    feed_dir.mkdir(parents=True)
    harness.story_feed_path(tmp_path, feed_dir).write_bytes(b"development_status: \xff\xfe\n")

    error = harness.story_feed_error(tmp_path)
    assert error is not None


def test_story_feed_error_never_raises_when_bmad_loop_unimportable(harness, tmp_path, monkeypatch):
    # `from bmad_loop import bmadconfig, sprintstatus` resolves `bmadconfig`
    # as a FROMLIST name of the already-imported `bmad_loop` package -- once
    # any earlier test (this file's own `test_story_feed_error_none_for_a_
    # valid_feed`, first in file order) has imported it successfully, Python
    # caches it as an ATTRIBUTE of the `bmad_loop` module object, and
    # `_handle_fromlist` checks that attribute BEFORE consulting
    # `sys.modules` -- so poisoning `sys.modules` alone (sufficient for the
    # dotted-submodule imports above) does not reliably force ImportError
    # here; the attribute must be removed too.
    import bmad_loop

    monkeypatch.setitem(sys.modules, "bmad_loop.bmadconfig", None)
    monkeypatch.delattr(bmad_loop, "bmadconfig", raising=False)
    error = harness.story_feed_error(tmp_path)
    assert error is not None
    assert "not importable" in error


# --- Story 1.9: harness_version_tuple / harness_version_in_range / ---------
# harness_version_is_major_mismatch (relocated from cli/init.py) -----------


def test_harness_version_tuple_parses_an_exact_version():
    assert harness_version_tuple("0.9.0") == (0, 9, 0)


def test_harness_version_tuple_stops_at_first_non_digit_component():
    assert harness_version_tuple("0.9.0rc1") == (0, 9, 0)


def test_harness_version_tuple_none_when_first_component_has_no_digits():
    assert harness_version_tuple("dev") is None


def test_harness_version_tuple_treats_non_ascii_unicode_digits_as_non_digits():
    """``str.isdigit()`` accepts Unicode digit characters (e.g. "²") that
    ``int()`` then rejects with ValueError -- the parser must treat them as
    non-digits (parse stops, ``None`` here), never crash (review-caught,
    reproduced live before the ASCII-only guard)."""
    assert harness_version_tuple("²") is None
    assert harness_version_tuple("².9.0") is None


def test_harness_version_in_range_true_for_the_exact_floor():
    assert harness_version_in_range("0.11.0") is True


def test_harness_version_in_range_true_for_in_range_but_not_exact():
    assert harness_version_in_range("0.11.5") is True


def test_harness_version_in_range_true_for_the_verified_0_13_line():
    """Story 1.13: 0.13.0 and the verified 0.13.2 are inside ``<0.14``."""
    assert harness_version_in_range("0.13.0") is True
    assert harness_version_in_range("0.13.2") is True


def test_harness_version_in_range_false_for_same_major_out_of_minor_range():
    assert harness_version_in_range("0.14.0") is False


def test_harness_version_in_range_false_for_a_different_major():
    assert harness_version_in_range("2.0.0") is False


def test_harness_version_in_range_false_for_unparseable_text():
    assert harness_version_in_range("dev") is False


def test_harness_version_is_major_mismatch_false_for_the_exact_floor():
    assert harness_version_is_major_mismatch("0.11.0") is False


def test_harness_version_is_major_mismatch_false_for_same_major_out_of_minor_range():
    """The one case this story's split exists for: a determinable,
    same-major version outside the minor range is NOT a major mismatch --
    it warns (MRS-PREFLIGHT-011) rather than blocking (MRS-PREFLIGHT-002)."""
    assert harness_version_is_major_mismatch("0.12.2") is False


def test_harness_version_is_major_mismatch_true_for_a_different_major():
    assert harness_version_is_major_mismatch("2.0.0") is True


def test_harness_version_is_major_mismatch_true_for_unparseable_text():
    assert harness_version_is_major_mismatch("dev") is True


def test_harness_version_is_major_mismatch_true_for_none():
    assert harness_version_is_major_mismatch(None) is True


def test_a_loop_home_takes_its_station_from_bmad_active_project_then_from_its_link(tmp_path, monkeypatch):
    """DW-marshal-139-17-13: the recall's station comes from ``BMAD_ACTIVE_PROJECT``, then from the project the home's
    top-level link names; with neither, and for a link of another shape, there is none."""
    from pyforge.marshal.adapters.harness_bmadloop import resolve_loop_home_station_slug

    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", "pyforge-steward")
    assert resolve_loop_home_station_slug(tmp_path) == "pyforge-steward"
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT")
    assert resolve_loop_home_station_slug(tmp_path) is None
    link = tmp_path / "_bmad-output" / "implementation-artifacts"
    link.parent.mkdir()
    link.symlink_to("projects/pyforge-doctor/implementation-artifacts")
    assert resolve_loop_home_station_slug(tmp_path) == "pyforge-doctor"
    link.unlink()
    link.symlink_to("/somewhere/else")
    assert resolve_loop_home_station_slug(tmp_path) is None


def test_the_story_feed_path_is_the_one_the_installed_bmad_loop_reads(harness, tmp_path):
    """The smoke's scaffold writes its feed where ``bmad_loop`` itself looks for it, so no name of it is typed here."""
    from bmad_loop.bmadconfig import ProjectPaths

    impl = tmp_path / "_bmad-output" / "implementation-artifacts"
    paths = ProjectPaths(project=tmp_path, implementation_artifacts=impl, planning_artifacts=impl)
    assert harness.story_feed_path(tmp_path, impl) == paths.sprint_status
    assert harness.story_feed_path(tmp_path, impl).parent == impl


def test_the_story_feed_path_without_bmad_loop_is_a_harness_error(harness, tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "bmad_loop.bmadconfig", None)
    with pytest.raises(HarnessError, match="not importable"):
        harness.story_feed_path(tmp_path, tmp_path)


def test_feed_story_statuses_reads_the_file_it_is_given(harness, tmp_path):
    feed = tmp_path / "feed.yaml"
    feed.write_text("development_status:\n  epic-1: in-progress\n  1-1-a: done\n  1-2-b: backlog\n", encoding="utf-8")
    assert harness.feed_story_statuses(feed) == (("1-1-a", "done"), ("1-2-b", "backlog"))


@pytest.mark.parametrize("content", [None, b"development_status: \xff\xfe\n", b"not: valid: yaml: ["])
def test_feed_story_statuses_raises_for_a_feed_it_cannot_read(harness, tmp_path, content):
    """A missing, undecodable or malformed feed raises: an empty tuple would say the feed holds no story."""
    feed = tmp_path / "feed.yaml"
    if content is not None:
        feed.write_bytes(content)
    with pytest.raises(HarnessError):
        harness.feed_story_statuses(feed)
