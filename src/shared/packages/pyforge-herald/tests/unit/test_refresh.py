"""``refresh.py`` -- the refresh run's derive plan (herald Story 67.5;
HERALD-CAP-66, HERALD-CAP-33, HERALD-CAP-55): the pinned headless shell and tool versions read from the
Guild environment's ``conda-meta`` (never a system Chrome), the bundled fonts inlined
as ``data:`` URIs, each deck's targets with their inputs, and which steps are stale."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pyforge.herald.refresh as refresh_module
from pyforge.herald import refresh, registry, stamps

SLUG = "pyforge-demo"


def _conda_meta(prefix: Path, name: str, version: str, files: list[str] | None = None) -> None:
    meta = prefix / "conda-meta"
    meta.mkdir(parents=True, exist_ok=True)
    (meta / f"{name}-{version}-h0_0.json").write_text(
        json.dumps({"name": name, "version": version, "files": files or []}), encoding="utf-8"
    )


def test_headless_shell_is_the_pinned_package_binary(tmp_path: Path) -> None:
    prefix = refresh.guild_prefix(tmp_path)
    rel = "share/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
    _conda_meta(prefix, refresh.HEADLESS_SHELL_PACKAGE, "156.0.8078.4", ["share/ms-playwright/x/ABOUT", rel])
    (prefix / rel).parent.mkdir(parents=True)
    (prefix / rel).write_text("#!/bin/sh\n", encoding="utf-8")
    assert refresh.headless_shell(prefix) == prefix / rel


def test_no_pinned_package_or_binary_is_none(tmp_path: Path) -> None:
    prefix = refresh.guild_prefix(tmp_path)
    assert refresh.headless_shell(prefix) is None  # no conda-meta at all
    _conda_meta(prefix, refresh.HEADLESS_SHELL_PACKAGE, "156", ["bin/chrome-headless-shell"])
    assert refresh.headless_shell(prefix) is None  # listed but not on disk


def test_conda_version_matches_the_exact_package_name(tmp_path: Path) -> None:
    prefix = tmp_path / "env"
    _conda_meta(prefix, "playwright", "1.64.0")
    _conda_meta(prefix, "playwright-python", "1.62.0")
    (prefix / "conda-meta" / "playwright-broken-1.json").write_text("{", encoding="utf-8")
    assert refresh.conda_version(prefix, "playwright") == "1.64.0"
    assert refresh.conda_version(prefix, "playwright-python") == "1.62.0"
    assert refresh.conda_version(prefix, "marp-cli") == "absent"


def test_tool_versions_name_the_package_script_and_conda_packages(tmp_path: Path) -> None:
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "deck_trio.py").write_text("print('x')\n", encoding="utf-8")
    _conda_meta(refresh.guild_prefix(tmp_path), "playwright-python", "1.62.0")
    tools = refresh.trio_tools(tmp_path)
    assert len(tools["deck_trio.py"]) == 16
    assert tools["playwright-python"] == "1.62.0"
    assert tools[refresh.HEADLESS_SHELL_PACKAGE] == "absent"
    assert refresh.export_tools(tmp_path)["deck_export.py"] == "absent"
    assert "x.py" not in refresh.tool_versions(tmp_path, script=None, packages=(), prefix=tmp_path / "other")


def _digest(module: str) -> str:
    path = Path(refresh_module.__file__).with_name(f"{module}.py")
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def test_the_trio_and_html_record_the_code_that_rewrites_their_bytes_not_the_package_version(tmp_path: Path) -> None:
    """The package version is a constant that does not move when the code does: the
    Infographic Deck records refresh.py's hash (its font inlining), the HTML refresh.py's
    and twins.py's (vendor_standalone_html), each beside its script's own hash."""
    trio = refresh.trio_tools(tmp_path)
    assert "pyforge-herald" not in trio
    assert trio["pyforge.herald.refresh"] == _digest("refresh")
    assert refresh.target_tools(tmp_path, "deck") == trio
    html = refresh.target_tools(tmp_path, "html")
    assert "pyforge-herald" not in html
    assert html["pyforge.herald.refresh"] == _digest("refresh")
    assert html["pyforge.herald.twins"] == _digest("twins")
    assert {"deck_export.py", "marp-cli"} <= set(html)
    assert refresh.module_digest("no_such_module") == "absent"


def test_a_pptx_records_the_code_that_rewrites_its_bytes_not_the_package_version(tmp_path: Path) -> None:
    """A Marp pptx renders from the offline copy ``refresh.bundled_font_css`` is inlined
    into, exactly as the HTML does: its tools record refresh.py's hash beside the script,
    marp and the shell, and no constant package version."""
    for name in ("infographic-pptx", "deck-pptx"):
        tools = refresh.target_tools(tmp_path, name)
        assert tools == refresh.export_tools(tmp_path)
        assert set(tools) == {"pyforge.herald.refresh", "deck_export.py", *refresh.EXPORT_PACKAGES}
        assert tools["pyforge.herald.refresh"] == _digest("refresh")


def test_bundled_font_css_inlines_each_listed_face(tmp_path: Path) -> None:
    fonts = tmp_path / "presentations/_design-systems/modernist/fonts"
    fonts.mkdir(parents=True)
    (fonts / "archivo.woff2").write_bytes(b"wOF2")
    (fonts / "serif.ttf").write_bytes(b"\x00\x01")
    (fonts / "fonts.json").write_text(
        json.dumps(
            [
                {"family": "Archivo", "file": "archivo.woff2", "weight": 800},
                {"family": "Source Serif 4", "file": "serif.ttf", "style": "italic"},
                {"family": "Gone", "file": "missing.woff2"},
                {"family": "Bitmap", "file": "archivo.png"},
                {"file": "archivo.woff2"},
                "not an object",
            ]
        ),
        encoding="utf-8",
    )
    css = refresh.bundled_font_css(tmp_path)
    assert css.count("@font-face") == 2
    assert 'font-family:"Archivo";font-weight:800;font-style:normal;src:url(data:font/woff2;base64,d09GMg==)' in css
    assert 'font-family:"Source Serif 4";font-weight:400;font-style:italic;' in css
    assert 'format("truetype")' in css


def test_no_bundled_set_or_a_bad_manifest_is_no_css(tmp_path: Path) -> None:
    assert refresh.bundled_font_css(tmp_path) == ""
    fonts = tmp_path / "presentations/_design-systems/broadsheet/fonts"
    fonts.mkdir(parents=True)
    (fonts / "fonts.json").write_text("{", encoding="utf-8")
    assert refresh.bundled_font_css(tmp_path) == ""
    (fonts / "fonts.json").write_text('{"family": "x"}', encoding="utf-8")
    assert refresh.bundled_font_css(tmp_path) == ""


def _fonts(root: Path) -> Path:
    fonts = root / "presentations/_design-systems/modernist/fonts"
    fonts.mkdir(parents=True)
    (fonts / "archivo.woff2").write_bytes(b"wOF2")
    (fonts / "LICENSE.txt").write_text("OFL\n", encoding="utf-8")
    (fonts / "fonts.json").write_text(
        json.dumps([{"family": "Archivo", "file": "archivo.woff2"}, {"family": "Gone", "file": "gone.woff2"}]),
        encoding="utf-8",
    )
    return fonts


def test_the_bundled_font_inputs_are_each_manifest_and_the_faces_it_inlines(tmp_path: Path) -> None:
    assert refresh.bundled_font_inputs(tmp_path) == ()
    fonts = _fonts(tmp_path)
    assert refresh.bundled_font_inputs(tmp_path) == (fonts / "fonts.json", fonts / "archivo.woff2")


def _deck(root: Path) -> Path:
    deck = root / "presentations" / SLUG
    (deck / "project").mkdir(parents=True)
    (deck / "project" / "Demo Infographic standalone.html").write_text("<p>p</p>", encoding="utf-8")
    marp = deck / "src" / "marp"
    marp.mkdir(parents=True)
    for name in (
        f"{SLUG}-deck-2026-01-01.md",
        f"{SLUG}-deck-2026-02-02.md",
        f"{SLUG}-infographic-2026-02-02.md",
        f"{SLUG}-infographic-deck-narration-2026-03-03.md",
        f"{SLUG}-infographic-2026-13-45.md",
    ):
        (marp / name).write_text(f"# {name}\n", encoding="utf-8")
    (deck / "README.md").write_text("# demo\n", encoding="utf-8")
    return deck


def test_targets_name_the_newest_dated_source_of_each_kind(tmp_path: Path) -> None:
    deck = _deck(tmp_path)
    trio = refresh.trio_target(tmp_path, SLUG)
    assert trio.output == deck / "project" / "Demo - Infographic Deck.dc.html"
    assert trio.current_output is None
    targets = {t.name: t for t in refresh.export_targets(tmp_path, SLUG)}
    assert set(targets) == {"html", "infographic-pptx", "deck-pptx"}
    assert targets["html"].inputs == (deck / f"src/marp/{SLUG}-infographic-2026-02-02.md",)
    assert targets["html"].output == deck / f"src/marp/{SLUG}-infographic-standalone-2026-02-02.html"
    assert targets["deck-pptx"].inputs == (deck / f"src/marp/{SLUG}-deck-2026-02-02.md",)
    assert targets["deck-pptx"].output == deck / f"src/pptx/{SLUG}-deck-2026-02-02.pptx"


def test_no_poster_no_trio_and_no_sources_no_exports(tmp_path: Path) -> None:
    (tmp_path / "presentations" / SLUG).mkdir(parents=True)
    assert refresh.trio_target(tmp_path, SLUG) is None
    assert refresh.export_targets(tmp_path, SLUG) == []
    assert refresh.stale_steps(tmp_path, SLUG) == frozenset()


def test_a_potx_deck_derives_its_pptx_from_the_template_and_content_plan(tmp_path: Path) -> None:
    deck = _deck(tmp_path)
    registry.register_potx_template(deck / "README.md", "templates/demo.potx")
    (deck / "src" / "pptx").mkdir(parents=True)
    existing = deck / "src" / "pptx" / f"{SLUG}-deck-2026-01-05.pptx"
    existing.write_bytes(b"pptx")
    (deck_pptx,) = [t for t in refresh.export_targets(tmp_path, SLUG) if t.name == "deck-pptx"]
    assert deck_pptx.inputs == (tmp_path / "templates/demo.potx", deck / "src" / "content_plan.json")
    assert deck_pptx.output == existing == deck_pptx.current_output


def test_stale_steps_follow_the_stamps(tmp_path: Path) -> None:
    deck = _deck(tmp_path)
    assert refresh.stale_steps(tmp_path, SLUG) == {"trio", "html", "infographic-pptx", "deck-pptx"}
    trio = refresh.trio_target(tmp_path, SLUG)
    trio.output.write_text("deck", encoding="utf-8")
    stamps.write_stamp(
        trio.output, repo_root=tmp_path, slug=SLUG, inputs=trio.inputs, tools=refresh.trio_tools(tmp_path)
    )
    for target in refresh.export_targets(tmp_path, SLUG):
        target.output.parent.mkdir(parents=True, exist_ok=True)
        target.output.write_bytes(b"x")
        stamps.write_stamp(
            target.output,
            repo_root=tmp_path,
            slug=SLUG,
            inputs=target.inputs,
            tools=refresh.target_tools(tmp_path, target.name),
        )
    assert refresh.stale_steps(tmp_path, SLUG) == frozenset()
    (deck / "src" / "marp" / f"{SLUG}-infographic-2026-02-02.md").write_text("# moved\n", encoding="utf-8")
    assert refresh.stale_steps(tmp_path, SLUG) == {"html", "infographic-pptx"}
    newer = deck / "src" / "marp" / f"{SLUG}-deck-2026-04-04.md"
    newer.write_text("# newer\n", encoding="utf-8")
    assert "deck-pptx" in refresh.stale_steps(tmp_path, SLUG)


def _all_current(root: Path) -> None:
    trio = refresh.trio_target(root, SLUG)
    trio.output.write_text("deck", encoding="utf-8")
    stamps.write_stamp(trio.output, repo_root=root, slug=SLUG, inputs=trio.inputs, tools=refresh.trio_tools(root))
    for target in refresh.export_targets(root, SLUG):
        target.output.parent.mkdir(parents=True, exist_ok=True)
        target.output.write_bytes(b"x")
        tools = refresh.target_tools(root, target.name)
        stamps.write_stamp(target.output, repo_root=root, slug=SLUG, inputs=target.inputs, tools=tools)
    assert refresh.stale_steps(root, SLUG) == frozenset()


def test_a_bundled_font_change_stales_the_trio_and_every_marp_render(tmp_path: Path) -> None:
    """The Infographic Deck is laid out with the bundled fonts, and the HTML and both Marp
    pptx render from a source they are inlined into: a font or its manifest moving is an
    input moving for each."""
    _deck(tmp_path)
    fonts = _fonts(tmp_path)
    trio = refresh.trio_target(tmp_path, SLUG)
    assert fonts / "fonts.json" in trio.inputs and fonts / "archivo.woff2" in trio.inputs
    for target in refresh.export_targets(tmp_path, SLUG):
        assert target.inputs == refresh.marp_inputs(tmp_path, target.inputs[0])
        assert target.inputs[1:] == (fonts / "fonts.json", fonts / "archivo.woff2"), target.name
    _all_current(tmp_path)
    (fonts / "archivo.woff2").write_bytes(b"wOF2, hinted")
    assert refresh.stale_steps(tmp_path, SLUG) == {"trio", "html", "infographic-pptx", "deck-pptx"}
    _all_current(tmp_path)
    (fonts / "fonts.json").write_text(json.dumps([{"family": "Archivo", "file": "archivo.woff2"}]), encoding="utf-8")
    assert refresh.stale_steps(tmp_path, SLUG) == {"trio", "html", "infographic-pptx", "deck-pptx"}
    _all_current(tmp_path)
    (fonts / "LICENSE.txt").write_text("OFL 1.1\n", encoding="utf-8")  # not a face the set lists
    assert refresh.stale_steps(tmp_path, SLUG) == frozenset()


def test_the_deck_folder_s_support_js_is_a_trio_input_only_when_present(tmp_path: Path) -> None:
    """The Infographic Deck loads ./support.js only when its folder ships one: adding or
    removing the file moves the Deck's bytes, so either stales it."""
    deck = _deck(tmp_path)
    support = deck / "project" / refresh.SUPPORT_JS
    assert support not in refresh.trio_target(tmp_path, SLUG).inputs
    _all_current(tmp_path)
    support.write_text("// runtime\n", encoding="utf-8")
    assert support in refresh.trio_target(tmp_path, SLUG).inputs
    assert refresh.stale_steps(tmp_path, SLUG) == {"trio"}
    _all_current(tmp_path)
    support.unlink()
    assert refresh.stale_steps(tmp_path, SLUG) == {"trio"}


def test_the_deck_folder_s_deck_stage_js_is_a_trio_input_only_when_present(tmp_path: Path) -> None:
    """The Infographic Deck imports ./deck-stage.js only when its folder ships one: adding
    or removing the file moves the Deck's bytes, so either stales it."""
    deck = _deck(tmp_path)
    stage = deck / "project" / refresh.DECK_STAGE_JS
    assert stage not in refresh.trio_target(tmp_path, SLUG).inputs
    _all_current(tmp_path)
    stage.write_text("// deck-stage\n", encoding="utf-8")
    assert stage in refresh.trio_target(tmp_path, SLUG).inputs
    assert refresh.stale_steps(tmp_path, SLUG) == {"trio"}
    _all_current(tmp_path)
    stage.write_text("// deck-stage, edited\n", encoding="utf-8")
    assert refresh.stale_steps(tmp_path, SLUG) == {"trio"}
    _all_current(tmp_path)
    stage.unlink()
    assert refresh.stale_steps(tmp_path, SLUG) == {"trio"}


def test_a_target_with_a_missing_input_is_never_current(tmp_path: Path) -> None:
    target = refresh.Target("x", tmp_path / "out", tmp_path / "out", (tmp_path / "gone.md",))
    (tmp_path / "out").write_bytes(b"x")
    assert not refresh.target_current(tmp_path, target, {})


def test_an_ambiguous_poster_is_no_poster(tmp_path: Path) -> None:
    deck = _deck(tmp_path)
    (deck / "project" / "Zeta Infographic standalone.html").write_text("x", encoding="utf-8")
    assert refresh.poster(tmp_path, SLUG) is None
    assert refresh.newest_dated(tmp_path / "nowhere", "a", ".md") is None
