"""``deck_pipeline`` -- a deck's derive path: the exporters (``PixiDeckExporter``,
``PptxTemplateExporter``, ``_PixiPartialDeckExporter``), ``select_exporter``'s
routing on the README's § *PowerPoint template* section, and
``_discover_export_files``'s newest-dated-file discovery.

Every subprocess is a monkeypatched ``subprocess.run`` or a hand-written
``FakeExporter``; no ``pixi`` or ``npm`` runs. The Design round trip these
tests used to cover (seed, pull, status, push, the windowed read and adopt)
retired with spec-pyforge-herald CAP-4 on 2026-11-28 (herald Story 67.3).
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import pytest
from pptx import Presentation

from pyforge.herald import deck_pipeline as deck_pipeline_module
from pyforge.herald import registry, stamps
from pyforge.herald.deck_pipeline import (
    DeckExporter,
    PixiDeckExporter,
    PptxTemplateExporter,
    _PixiPartialDeckExporter,
    select_exporter,
)
from pyforge.herald.errors import HeraldError, PptxTemplateError


class FakeExporter:
    def __init__(self, *, fails: HeraldError | None = None):
        self.calls: list[tuple[str, Path]] = []
        self._fails = fails

    def export(self, *, slug: str, repo_root: Path) -> None:
        self.calls.append((slug, repo_root))
        if self._fails is not None:
            raise self._fails


class _Completed:
    def __init__(self, returncode: int = 0, stdout: str = "", stderr: str = "") -> None:
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr


def test_the_real_exporters_satisfy_the_deck_exporter_protocol():
    assert isinstance(PixiDeckExporter(), DeckExporter)
    assert isinstance(_PixiPartialDeckExporter(), DeckExporter)
    assert isinstance(PptxTemplateExporter(html_exporter=FakeExporter()), DeckExporter)
    assert isinstance(FakeExporter(), DeckExporter)


# --- PixiDeckExporter: the Guild env (spec-pyforge-herald CAP-51) -------------


def test_pixi_deck_exporter_shells_deck_export_in_the_guild_env(monkeypatch, tmp_path: Path):
    calls: list[tuple[list[str], dict]] = []

    def _run(cmd, **kwargs):
        calls.append((cmd, kwargs))
        return _Completed()

    monkeypatch.setattr(subprocess, "run", _run)
    PixiDeckExporter().export(slug="pyforge-warden", repo_root=tmp_path)

    assert [cmd for cmd, _ in calls] == [["pixi", "run", "-e", "pyforge-guild", "deck-export", "pyforge-warden"]]
    assert calls[0][1]["cwd"] == tmp_path
    assert calls[0][1]["check"] is False


def test_pixi_deck_exporter_maps_a_nonzero_exit_to_a_herald_error(monkeypatch, tmp_path: Path):
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kwargs: _Completed(returncode=2, stderr="boom"))

    with pytest.raises(HeraldError, match="exited 2: boom"):
        PixiDeckExporter().export(slug="pyforge-warden", repo_root=tmp_path)


def test_pixi_deck_exporter_maps_a_launch_oserror_to_a_herald_error(monkeypatch, tmp_path: Path):
    def _run(cmd, **kwargs):
        raise FileNotFoundError("pixi")

    monkeypatch.setattr(subprocess, "run", _run)

    with pytest.raises(HeraldError, match="could not run"):
        PixiDeckExporter().export(slug="pyforge-warden", repo_root=tmp_path)


def test_pixi_deck_exporter_maps_a_timeout_to_a_herald_error(monkeypatch, tmp_path: Path):
    def _run(cmd, **kwargs):
        raise subprocess.TimeoutExpired(cmd, kwargs["timeout"])

    monkeypatch.setattr(subprocess, "run", _run)

    with pytest.raises(HeraldError, match="exceeded 1.5s"):
        PixiDeckExporter(timeout=1.5).export(slug="pyforge-warden", repo_root=tmp_path)


# --- _discover_export_files ----------------------------------------------------


def _write_export_html(tmp_path: Path, slug: str, date: str, body: str) -> Path:
    marp_dir = tmp_path / "presentations" / slug / "src" / "marp"
    marp_dir.mkdir(parents=True, exist_ok=True)
    path = marp_dir / f"{slug}-infographic-standalone-{date}.html"
    path.write_text(body, encoding="utf-8")
    return path


def _write_export_pptx(tmp_path: Path, slug: str, kind: str, date: str, raw_bytes: bytes) -> Path:
    """``kind`` is ``"deck"`` or ``"infographic"`` -- the two PPTX filename
    shapes ``scripts/deck_export.py`` produces (Story 23.4). The content is
    arbitrary bytes, never a real ``.pptx`` zip: nothing in
    ``_discover_export_files`` parses PPTX structure, only reads and hashes
    raw bytes."""
    pptx_dir = tmp_path / "presentations" / slug / "src" / "pptx"
    pptx_dir.mkdir(parents=True, exist_ok=True)
    name = {
        "deck": f"{slug}-deck-{date}.pptx",
        "infographic": f"{slug}_infographic_deck-{date}.pptx",
    }[kind]
    path = pptx_dir / name
    path.write_bytes(raw_bytes)
    return path


def _discover(tmp_path: Path, slug: str = "pyforge-warden"):
    return deck_pipeline_module._discover_export_files(tmp_path / "presentations" / slug, slug)


def test_discover_export_files_with_nothing_on_disk_yet_is_empty(tmp_path: Path):
    (tmp_path / "presentations" / "pyforge-warden").mkdir(parents=True)

    assert _discover(tmp_path) == []


def test_discover_export_files_ignores_a_non_dated_stray_file(tmp_path: Path):
    """Regression: a plain lexicographic sort put a stray same-prefix file
    (a hand-copied backup, an aborted draft) AFTER every real dated file --
    letters sort after digits -- so `matches[-1]` silently picked the
    stale/unrelated file over the genuine current export. The date segment
    must actually parse as `YYYY-MM-DD` to be considered a candidate."""
    real = _write_export_html(tmp_path, "pyforge-warden", "2026-08-07", "<html>REAL</html>")
    stray = real.with_name("pyforge-warden-infographic-standalone-old-backup.html")
    stray.write_text("<html>STALE</html>", encoding="utf-8")

    candidates = _discover(tmp_path)

    assert len(candidates) == 1
    assert candidates[0].filename == "pyforge-warden-infographic-standalone-2026-08-07.html"
    assert candidates[0].local_path == real
    assert candidates[0].local_hash == hashlib.sha256(b"<html>REAL</html>").hexdigest()


def test_discover_export_files_picks_the_newest_of_several_dated_files(tmp_path: Path):
    _write_export_html(tmp_path, "pyforge-warden", "2026-08-01", "<html>older</html>")
    _write_export_html(tmp_path, "pyforge-warden", "2026-08-07", "<html>newer</html>")

    candidates = _discover(tmp_path)

    assert len(candidates) == 1
    assert candidates[0].local_hash == hashlib.sha256(b"<html>newer</html>").hexdigest()


def test_discover_export_files_discovers_html_and_both_pptx_kinds(tmp_path: Path):
    _write_export_html(tmp_path, "pyforge-warden", "2026-08-07", "<html>v1</html>")
    _write_export_pptx(tmp_path, "pyforge-warden", "deck", "2026-08-07", b"DECK-BYTES")
    _write_export_pptx(tmp_path, "pyforge-warden", "infographic", "2026-08-07", b"INFOGRAPHIC-BYTES")

    candidates = _discover(tmp_path)

    assert {c.filename for c in candidates} == {
        "pyforge-warden-infographic-standalone-2026-08-07.html",
        "pyforge-warden-deck-2026-08-07.pptx",
        "pyforge-warden_infographic_deck-2026-08-07.pptx",
    }


def test_discover_export_files_pptx_only_when_no_html_exists_yet(tmp_path: Path):
    _write_export_pptx(tmp_path, "pyforge-warden", "deck", "2026-08-07", b"DECK")

    candidates = _discover(tmp_path)

    assert len(candidates) == 1
    assert candidates[0].filename == "pyforge-warden-deck-2026-08-07.pptx"


def test_discover_export_files_picks_the_newest_pptx_of_each_kind(tmp_path: Path):
    _write_export_pptx(tmp_path, "pyforge-warden", "deck", "2026-08-01", b"OLD")
    _write_export_pptx(tmp_path, "pyforge-warden", "deck", "2026-08-07", b"NEW")

    candidates = _discover(tmp_path)

    assert len(candidates) == 1
    assert candidates[0].filename == "pyforge-warden-deck-2026-08-07.pptx"


def test_discover_export_files_hashes_the_raw_bytes(tmp_path: Path):
    raw = b"RAW-PPTX-BYTES"
    _write_export_pptx(tmp_path, "pyforge-warden", "deck", "2026-08-07", raw)

    (candidate,) = _discover(tmp_path)

    assert candidate.local_hash == hashlib.sha256(raw).hexdigest()


def test_discover_export_files_raises_herald_error_when_html_cannot_be_read(tmp_path: Path):
    marp_dir = tmp_path / "presentations" / "pyforge-warden" / "src" / "marp"
    marp_dir.mkdir(parents=True)
    # A directory where a file is expected: `read_bytes` raises `OSError`
    # (`IsADirectoryError`), exercising the same catch a genuinely
    # unreadable file would hit.
    (marp_dir / "pyforge-warden-infographic-standalone-2026-08-07.html").mkdir()

    with pytest.raises(HeraldError, match="could not read"):
        _discover(tmp_path)


def test_discover_export_files_raises_herald_error_when_pptx_cannot_be_read(tmp_path: Path):
    pptx_dir = tmp_path / "presentations" / "pyforge-warden" / "src" / "pptx"
    pptx_dir.mkdir(parents=True)
    (pptx_dir / "pyforge-warden-deck-2026-08-07.pptx").mkdir()

    with pytest.raises(HeraldError, match="could not read"):
        _discover(tmp_path)


# --- Story 23.3: select_exporter and the .potx path ----------------------------


def _init_git_repo(root: Path) -> None:
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=root, check=True)
    subprocess.run(["git", "config", "user.name", "Test"], cwd=root, check=True)
    (root / "README.md").write_text("scratch repo\n", encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=root, check=True)


def _make_potx_deck(tmp_path: Path, slug: str, *, template_rel: str) -> Path:
    """A deck directory with a real (blank) ``.pptx`` template at
    ``template_rel``, a README declaring it via ``register_potx_template``,
    and a minimal valid ``content_plan.json`` -- the shape
    ``PptxTemplateExporter``/``select_exporter`` need to run for real,
    without mocking ``pptx_pipeline`` itself (it is already covered by
    ``test_pptx_pipeline.py``)."""
    deck_dir = tmp_path / "presentations" / slug
    deck_dir.mkdir(parents=True)
    (deck_dir / "README.md").write_text(f"# {slug}\n\nBody.\n", encoding="utf-8")
    template_path = tmp_path / template_rel
    template_path.parent.mkdir(parents=True, exist_ok=True)
    Presentation().save(str(template_path))
    registry.register_potx_template(deck_dir / "README.md", template_rel)
    (deck_dir / "src").mkdir(parents=True, exist_ok=True)
    (deck_dir / "src" / "content_plan.json").write_text(
        json.dumps({"slides": [{"layout": 0, "placeholders": {}}]}), encoding="utf-8"
    )
    return deck_dir


def test_select_exporter_returns_pixi_exporter_when_no_potx_declared(tmp_path: Path):
    deck_dir = tmp_path / "presentations" / "pyforge-warden"
    deck_dir.mkdir(parents=True)
    (deck_dir / "README.md").write_text("# pyforge-warden\n", encoding="utf-8")

    exporter = select_exporter(slug="pyforge-warden", repo_root=tmp_path)

    assert isinstance(exporter, PixiDeckExporter)


def test_select_exporter_returns_pixi_exporter_when_the_deck_has_no_readme(tmp_path: Path):
    assert isinstance(select_exporter(slug="pyforge-warden", repo_root=tmp_path), PixiDeckExporter)


def test_select_exporter_returns_pptx_template_exporter_when_potx_declared(tmp_path: Path):
    _make_potx_deck(
        tmp_path,
        "pyforge-warden",
        template_rel="presentations/pyforge-warden/project/deck.pptx",
    )

    exporter = select_exporter(slug="pyforge-warden", repo_root=tmp_path)

    assert isinstance(exporter, PptxTemplateExporter)


def test_pptx_template_exporter_fills_the_template_and_stamps_the_pptx(tmp_path: Path):
    deck_dir = _make_potx_deck(
        tmp_path,
        "pyforge-warden",
        template_rel="presentations/pyforge-warden/project/deck.pptx",
    )
    _init_git_repo(tmp_path)
    html_exporter = FakeExporter()

    PptxTemplateExporter(html_exporter=html_exporter, now=lambda: datetime(2026, 9, 16, tzinfo=timezone.utc)).export(
        slug="pyforge-warden", repo_root=tmp_path
    )

    out_path = deck_dir / "src" / "pptx" / "pyforge-warden-deck-2026-09-16.pptx"
    assert out_path.is_file()
    # A real, filled presentation -- not a Marp render.
    prs = Presentation(str(out_path))
    assert len(prs.slides) == 1
    # html/infographic-pptx still produced via deck-export, explicit
    # targets excluding deck-pptx.
    assert html_exporter.calls == [("pyforge-warden", tmp_path)]
    # The filled PPTX is stamped; deck-export's own subprocess is
    # responsible for stamping html/infographic-pptx (out of this class's
    # scope).
    stamp = stamps.read_stamp(out_path)
    assert stamp is not None and not stamp.legacy
    # Herald Story 67.5 (CAP-33): the stamp names the template's and the content
    # plan's hashes, never a commit.
    # Built from the fixture tree, not spelled as literals: a literal naming a tracked path is a read of the live
    # tree to steward's trigger-map derivation, and this module is the package half.
    plan_rel = (deck_dir / "src" / "content_plan.json").relative_to(tmp_path).as_posix()
    assert sorted(stamp.inputs) == ["presentations/pyforge-warden/project/deck.pptx", plan_rel]


def test_pptx_template_exporter_re_fills_only_when_an_input_moved(tmp_path: Path):
    """Herald Story 67.5 (CAP-22, CAP-66): a second export on an unchanged template
    and content plan fills nothing (the html exporter still runs; ``deck-export``
    gates its own targets); ``force`` fills again; a moved content plan re-fills."""
    deck_dir = _make_potx_deck(
        tmp_path, "pyforge-warden", template_rel="presentations/pyforge-warden/project/deck.pptx"
    )
    out_path = deck_dir / "src" / "pptx" / "pyforge-warden-deck-2026-09-16.pptx"
    first = PptxTemplateExporter(html_exporter=FakeExporter(), now=lambda: datetime(2026, 9, 16, tzinfo=timezone.utc))
    first.export(slug="pyforge-warden", repo_root=tmp_path)
    before = out_path.stat().st_mtime_ns

    html_exporter = FakeExporter()
    html_exporter.skipped = ("infographic-pptx",)  # type: ignore[attr-defined]
    later = PptxTemplateExporter(html_exporter=html_exporter, now=lambda: datetime(2026, 9, 20, tzinfo=timezone.utc))
    later.export(slug="pyforge-warden", repo_root=tmp_path)
    assert html_exporter.calls == [("pyforge-warden", tmp_path)]
    assert later.skipped == ("infographic-pptx",)
    assert out_path.stat().st_mtime_ns == before
    assert not (deck_dir / "src" / "pptx" / "pyforge-warden-deck-2026-09-20.pptx").exists()

    forced = PptxTemplateExporter(
        html_exporter=FakeExporter(), now=lambda: datetime(2026, 9, 21, tzinfo=timezone.utc), force=True
    )
    forced.export(slug="pyforge-warden", repo_root=tmp_path)
    assert (deck_dir / "src" / "pptx" / "pyforge-warden-deck-2026-09-21.pptx").is_file()

    (deck_dir / "src" / "content_plan.json").write_text(
        json.dumps({"slides": [{"layout": 0, "placeholders": {}}, {"layout": 0, "placeholders": {}}]}),
        encoding="utf-8",
    )
    PptxTemplateExporter(html_exporter=FakeExporter(), now=lambda: datetime(2026, 9, 22, tzinfo=timezone.utc)).export(
        slug="pyforge-warden", repo_root=tmp_path
    )
    assert (deck_dir / "src" / "pptx" / "pyforge-warden-deck-2026-09-22.pptx").is_file()


def test_the_pixi_exporters_pass_force_and_read_the_skipped_targets(monkeypatch, tmp_path: Path):
    calls: list[list[str]] = []

    def _run(cmd, **kwargs):
        calls.append(cmd)
        return _Completed(
            stdout="x: derive-skipped: no chrome (infographic-pptx)\nx: derive-skipped: no chrome (deck-pptx)\n"
        )

    monkeypatch.setattr(subprocess, "run", _run)
    full = PixiDeckExporter(force=True)
    full.export(slug="pyforge-warden", repo_root=tmp_path)
    partial = _PixiPartialDeckExporter(force=True)
    partial.export(slug="pyforge-warden", repo_root=tmp_path)
    assert calls[0][-1] == "--force" and calls[1][-1] == "--force"
    assert full.skipped == ("infographic-pptx", "deck-pptx")
    assert partial.skipped == ("infographic-pptx", "deck-pptx")
    assert isinstance(select_exporter("pyforge-warden", tmp_path, force=True), PixiDeckExporter)


def test_pptx_template_exporter_raises_when_no_potx_registered(tmp_path: Path):
    deck_dir = tmp_path / "presentations" / "pyforge-warden"
    deck_dir.mkdir(parents=True)
    (deck_dir / "README.md").write_text("# pyforge-warden\n", encoding="utf-8")

    with pytest.raises(HeraldError, match="no PowerPoint template registered"):
        PptxTemplateExporter(html_exporter=FakeExporter()).export(slug="pyforge-warden", repo_root=tmp_path)


def test_pptx_template_exporter_raises_naming_the_missing_content_plan(tmp_path: Path):
    deck_dir = tmp_path / "presentations" / "pyforge-warden"
    deck_dir.mkdir(parents=True)
    (deck_dir / "README.md").write_text("# pyforge-warden\n", encoding="utf-8")
    template_path = deck_dir / "project" / "deck.pptx"
    template_path.parent.mkdir(parents=True)
    Presentation().save(str(template_path))
    registry.register_potx_template(deck_dir / "README.md", "presentations/pyforge-warden/project/deck.pptx")

    content_plan_path = deck_dir / "src" / "content_plan.json"
    with pytest.raises(HeraldError, match=str(content_plan_path)):
        PptxTemplateExporter(html_exporter=FakeExporter()).export(slug="pyforge-warden", repo_root=tmp_path)


def test_pptx_template_exporter_propagates_a_missing_template_as_pptx_template_error(tmp_path: Path):
    """The template-file-missing case propagates unchanged from
    ``pptx_pipeline.run_fill`` (unlike the content-plan case above, which
    this class pre-checks itself)."""
    deck_dir = tmp_path / "presentations" / "pyforge-warden"
    deck_dir.mkdir(parents=True)
    (deck_dir / "README.md").write_text("# pyforge-warden\n", encoding="utf-8")
    registry.register_potx_template(deck_dir / "README.md", "presentations/pyforge-warden/project/missing.pptx")
    (deck_dir / "src").mkdir(parents=True)
    (deck_dir / "src" / "content_plan.json").write_text(json.dumps({"slides": []}), encoding="utf-8")

    with pytest.raises(PptxTemplateError):
        PptxTemplateExporter(html_exporter=FakeExporter()).export(slug="pyforge-warden", repo_root=tmp_path)


def test_pptx_template_exporter_propagates_an_html_exporter_failure(tmp_path: Path):
    _make_potx_deck(
        tmp_path,
        "pyforge-warden",
        template_rel="presentations/pyforge-warden/project/deck.pptx",
    )
    html_exporter = FakeExporter(fails=HeraldError("deck-export failed"))

    with pytest.raises(HeraldError, match="deck-export failed"):
        PptxTemplateExporter(html_exporter=html_exporter).export(slug="pyforge-warden", repo_root=tmp_path)


def test_pixi_partial_deck_exporter_excludes_deck_pptx_from_its_subprocess_command(monkeypatch, tmp_path: Path):
    """The one hardcoded invariant this class exists for: its shelled
    ``deck-export`` targets must be exactly ``html``/``infographic-pptx``,
    never ``deck-pptx`` -- that target is what ``PptxTemplateExporter``
    fills itself. A regression here would silently overwrite a just-filled
    ``.potx``-based PowerPoint with a Marp render (Story 23.3 follow-up
    review)."""
    calls: list[list[str]] = []

    def _run(cmd, **kwargs):
        calls.append(cmd)
        return _Completed()

    monkeypatch.setattr(subprocess, "run", _run)
    _PixiPartialDeckExporter().export(slug="pyforge-warden", repo_root=tmp_path)

    assert calls == [
        ["pixi", "run", "-e", "pyforge-guild", "deck-export", "pyforge-warden", "html", "infographic-pptx"]
    ]
    assert "deck-pptx" not in calls[0]


def test_pixi_partial_deck_exporter_maps_a_nonzero_exit_to_a_herald_error(monkeypatch, tmp_path: Path):
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kwargs: _Completed(returncode=1, stdout="nope"))

    with pytest.raises(HeraldError, match="exited 1: nope"):
        _PixiPartialDeckExporter().export(slug="pyforge-warden", repo_root=tmp_path)
