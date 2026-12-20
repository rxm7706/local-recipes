"""The refresh run's derive plan: what each derived file is made from, and with what
(HERALD-CAP-66, HERALD-CAP-33, HERALD-CAP-36, HERALD-CAP-55; herald Story 67.5).

One module holds the plan, so the two sides that must agree on it read the same code:
``scripts/deck_trio.py`` and ``scripts/deck_export.py`` stamp each file they derive
with its inputs' hashes and the tool versions (``stamps.write_stamp``), and
``sync_all`` skips a step whose every target is still current (``stamps.is_current``)
behind the ``pyforge.herald.deck_refresh`` flag.

* **Targets.** ``trio_target`` (the Infographic Deck, made from the standalone poster
  and laid out with the bundled fonts) and ``export_targets`` (the Marp standalone
  HTML, made from the newest dated infographic source with the bundled fonts, and the
  two pptx, each made from the newest dated Marp source of its kind; on a ``.potx``
  deck the deck pptx is made from its template and content plan). A target's
  ``output`` is the file the derive writes when it is stale; ``current_output`` is the
  newest file of its kind already on disk, the one whose stamp is judged. A target's
  ``inputs`` are every tracked file whose bytes change its bytes: the bundled fonts
  (``bundled_font_inputs``: each ``fonts.json`` and the faces it lists) are inputs of
  the Infographic Deck and of every Marp render (the HTML and both Marp pptx,
  ``marp_inputs``), and the deck folder's ``support.js`` and ``deck-stage.js`` of the
  Infographic Deck when the folder ships them.
* **Tools.** ``target_tools``: a hash of the script that derives, the versions of the
  conda packages it runs, read from the ``conda-meta`` records of the Guild environment
  (``.pixi/envs/pyforge-guild``) -- installed from the pixi lock, never probed from the
  host -- and a hash of each of this package's modules that rewrites the target's
  bytes (``TRIO_MODULES``, ``HTML_MODULES``, ``PPTX_MODULES``) in place of the package
  version, a constant that does not move when the code does.
* **The browser.** ``headless_shell``: the pinned Playwright headless shell the lock
  installs into the Guild environment (``playwright-chromium-headless-shell``), never
  a system Chrome. Absent, a derive that needs it reports ``derive-skipped: no
  chrome`` and the run goes on.
* **Fonts.** ``bundled_font_css``: one ``@font-face`` block, with each face inlined as
  a ``data:`` URI, from the bundled set under ``presentations/_design-systems/*/fonts/``
  (each directory's ``fonts.json`` lists its faces). The derive serves it and fetches
  no remote font; with no bundled set on disk the browser falls back to its own.
"""

from __future__ import annotations

import base64
import hashlib
import json
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from . import __version__, registry, stamps

DECK_REFRESH_FLAG = "pyforge.herald.deck_refresh"
"""On: ``herald deck sync-all`` re-derives only where an input hash moved. Off: every
step runs on every run, as before (the flag's fallback)."""

GUILD_ENVIRONMENT = "pyforge-guild"
HEADLESS_SHELL_PACKAGE = "playwright-chromium-headless-shell"
POSTER_SUFFIX = " Infographic standalone.html"
DECK_SUFFIX = " - Infographic Deck.dc.html"
FONTS_GLOB = "presentations/_design-systems/*/fonts/fonts.json"
SUPPORT_JS = "support.js"
"""The ``x-dc`` runtime a deck folder may ship beside its Infographic Deck; the Deck
loads it only when the folder has it, so its presence is one of the Deck's inputs."""
DECK_STAGE_JS = "deck-stage.js"
"""The ``deck-stage`` component a deck folder may ship beside its Infographic Deck; the
Deck imports it (``<x-import ... from="./deck-stage.js">``) only when the folder has it,
so its presence is one of the Deck's inputs."""

TRIO_PACKAGES = ("playwright-python", HEADLESS_SHELL_PACKAGE)
EXPORT_PACKAGES = ("marp-cli", HEADLESS_SHELL_PACKAGE)
TRIO_MODULES = ("refresh",)
"""This package's modules that rewrite the Infographic Deck's bytes: ``refresh`` inlines
the bundled fonts into the measuring page, and the measure decides each slide break."""
HTML_MODULES = ("refresh", "twins")
"""This package's modules that rewrite the Marp standalone HTML's bytes: ``refresh``
inlines the bundled fonts into the offline source, ``twins.vendor_standalone_html``
rewrites the export."""
PPTX_MODULES = ("refresh",)
"""This package's modules that rewrite a pptx's bytes: ``refresh`` inlines the bundled
fonts into the offline source a Marp pptx renders from."""

_SHELL_NAMES = ("chrome-headless-shell", "chrome-headless-shell.exe")
_FONT_FORMATS = {".woff2": "woff2", ".woff": "woff", ".ttf": "truetype", ".otf": "opentype"}


@dataclass(frozen=True)
class Target:
    """One derived file of a deck: its kind, the file a derive writes, the newest file
    of its kind already on disk (``None`` when there is none), and its inputs."""

    name: str
    output: Path
    current_output: Path | None
    inputs: tuple[Path, ...]


# --- the environment ----------------------------------------------------------


def guild_prefix(repo_root: Path) -> Path:
    """The Guild environment the derive tasks run in, as the pixi lock installs it."""
    return Path(repo_root) / ".pixi" / "envs" / GUILD_ENVIRONMENT


def _conda_record(prefix: Path, package: str) -> dict | None:
    meta = prefix / "conda-meta"
    if not meta.is_dir():
        return None
    for path in sorted(meta.glob(f"{package}-*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except OSError, ValueError:
            continue
        if isinstance(record, dict) and record.get("name") == package:
            return record
    return None


def conda_version(prefix: Path, package: str) -> str:
    """``package``'s installed version in ``prefix``, or ``absent``."""
    record = _conda_record(prefix, package)
    version = record.get("version") if record else None
    return str(version) if version else "absent"


def headless_shell(prefix: Path) -> Path | None:
    """The pinned Playwright headless shell installed in ``prefix``, or ``None``. Read
    from the package's own ``conda-meta`` file list; a system Chrome is never used."""
    record = _conda_record(prefix, HEADLESS_SHELL_PACKAGE)
    if record is None:
        return None
    for rel in record.get("files", []):
        if isinstance(rel, str) and rel.rsplit("/", 1)[-1] in _SHELL_NAMES:
            candidate = prefix / rel
            if candidate.is_file():
                return candidate
    return None


def module_digest(module: str) -> str:
    """The sha256 prefix of this package's ``<module>.py`` as installed (``absent`` when
    there is no such file): the code that ran, where the package version is a constant."""
    path = Path(__file__).with_name(f"{module}.py")
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16] if path.is_file() else "absent"


def tool_versions(
    repo_root: Path,
    *,
    script: str | None,
    packages: Sequence[str],
    prefix: Path | None = None,
    modules: Sequence[str] | None = None,
) -> dict[str, str]:
    """The tools a derive ran with: a hash of ``scripts/<script>`` (``absent`` when it is
    not in the tree), each conda package's version in ``prefix`` (default: the Guild
    environment), and either this package's version (``modules`` is ``None``) or a hash
    of each named module of this package (``pyforge.herald.<module>``, ``module_digest``).
    A stamp changes when one of these does."""
    repo_root = Path(repo_root)
    tools: dict[str, str] = {}
    if modules is None:
        tools["pyforge-herald"] = __version__
    else:
        for module in modules:
            tools[f"pyforge.herald.{module}"] = module_digest(module)
    if script is not None:
        script_path = repo_root / "scripts" / script
        digest = hashlib.sha256(script_path.read_bytes()).hexdigest()[:16] if script_path.is_file() else "absent"
        tools[script] = digest
    prefix = guild_prefix(repo_root) if prefix is None else Path(prefix)
    for package in packages:
        tools[package] = conda_version(prefix, package)
    return tools


def trio_tools(repo_root: Path) -> dict[str, str]:
    """The Infographic Deck's tools: ``deck_trio.py``, ``TRIO_MODULES`` and the browser."""
    return tool_versions(repo_root, script="deck_trio.py", packages=TRIO_PACKAGES, modules=TRIO_MODULES)


def html_tools(repo_root: Path) -> dict[str, str]:
    """The Marp standalone HTML's tools: ``deck_export.py``, ``HTML_MODULES`` and marp."""
    return tool_versions(repo_root, script="deck_export.py", packages=EXPORT_PACKAGES, modules=HTML_MODULES)


def export_tools(repo_root: Path) -> dict[str, str]:
    """A pptx's tools: ``deck_export.py``, ``PPTX_MODULES``, marp and the browser."""
    return tool_versions(repo_root, script="deck_export.py", packages=EXPORT_PACKAGES, modules=PPTX_MODULES)


def target_tools(repo_root: Path, name: str) -> dict[str, str]:
    """The tools a target of kind ``name`` is stamped with (``deck``: the Infographic
    Deck; ``html``; ``infographic-pptx`` and ``deck-pptx``)."""
    if name == "deck":
        return trio_tools(repo_root)
    if name == "html":
        return html_tools(repo_root)
    return export_tools(repo_root)


# --- fonts --------------------------------------------------------------------


def _bundled_faces(repo_root: Path) -> tuple[list[Path], list[tuple[dict, Path, str]]]:
    """Each bundled ``fonts.json`` on disk, and each face one lists that ``bundled_font_css``
    inlines: ``(face, font file, format)``. A ``fonts.json`` is a list of ``{"family",
    "file"[, "weight", "style"]}`` objects, ``file`` relative to it; an unreadable list,
    a face missing a field, a file absent or of a format other than woff2, woff, ttf or
    otf is skipped."""
    manifests: list[Path] = []
    faces: list[tuple[dict, Path, str]] = []
    for manifest in sorted(Path(repo_root).glob(FONTS_GLOB)):
        if not manifest.is_file():
            continue
        manifests.append(manifest)
        try:
            listed = json.loads(manifest.read_text(encoding="utf-8"))
        except OSError, ValueError:
            continue
        if not isinstance(listed, list):
            continue
        for face in listed:
            if not isinstance(face, dict) or not face.get("family") or not face.get("file"):
                continue
            font = manifest.parent / str(face["file"])
            fmt = _FONT_FORMATS.get(font.suffix.lower())
            if fmt is None or not font.is_file():
                continue
            faces.append((face, font, fmt))
    return manifests, faces


def bundled_font_inputs(repo_root: Path) -> tuple[Path, ...]:
    """The files the bundled fonts are made of, as stamp inputs: every ``fonts.json`` on
    disk and every face file ``bundled_font_css`` inlines from it."""
    manifests, faces = _bundled_faces(repo_root)
    return (*manifests, *(font for _face, font, _fmt in faces))


def bundled_font_css(repo_root: Path) -> str:
    """``@font-face`` rules for every face the bundled set lists, each inlined as a
    ``data:`` URI; ``""`` when no set is on disk (``_bundled_faces`` says which faces)."""
    rules: list[str] = []
    for face, font, fmt in _bundled_faces(repo_root)[1]:
        data = base64.b64encode(font.read_bytes()).decode("ascii")
        rules.append(
            "@font-face{"
            f"font-family:{json.dumps(str(face['family']))};"
            f"font-weight:{face.get('weight', 400)};"
            f"font-style:{face.get('style', 'normal')};"
            f"src:url(data:font/{fmt};base64,{data}) format({json.dumps(fmt)});"
            "}"
        )
    return "\n".join(rules)


# --- targets ------------------------------------------------------------------


def poster(repo_root: Path, slug: str) -> Path | None:
    """The deck's one standalone poster, or ``None`` (absent or ambiguous)."""
    hits = sorted((Path(repo_root) / "presentations" / slug / "project").glob(f"*{POSTER_SUFFIX}"))
    return hits[0] if len(hits) == 1 else None


def trio_target(repo_root: Path, slug: str) -> Target | None:
    """The Infographic Deck, made from the standalone poster and laid out with the bundled
    fonts; ``None`` with no poster. The deck folder's ``support.js`` and ``deck-stage.js``,
    each when it has one, are inputs too: the Deck references each only then, so its
    presence moves the Deck's bytes."""
    standalone = poster(repo_root, slug)
    if standalone is None:
        return None
    persona = standalone.name[: -len(POSTER_SUFFIX)]
    deck = standalone.parent / f"{persona}{DECK_SUFFIX}"
    shipped = (standalone.parent / name for name in (SUPPORT_JS, DECK_STAGE_JS))
    inputs = (standalone, *bundled_font_inputs(repo_root), *(path for path in shipped if path.is_file()))
    return Target("deck", deck, deck if deck.is_file() else None, inputs)


def marp_inputs(repo_root: Path, source: Path) -> tuple[Path, ...]:
    """What a Marp render (the HTML or a Marp pptx) is made from: its ``source`` and the
    bundled fonts, which ``scripts/deck_export.py`` inlines into the offline copy it
    renders when the source imports a remote font."""
    return (Path(source), *bundled_font_inputs(repo_root))


def newest_dated(directory: Path, prefix: str, suffix: str) -> tuple[Path, str] | None:
    """The newest ``<prefix><YYYY-MM-DD><suffix>`` file directly under ``directory``,
    with its date; an exact date segment only (a narration file is not a deck source)."""
    if not directory.is_dir():
        return None
    pattern = re.compile(rf"^{re.escape(prefix)}(\d{{4}}-\d{{2}}-\d{{2}}){re.escape(suffix)}$")
    dated: list[tuple[str, Path]] = []
    for path in directory.iterdir():
        match = pattern.match(path.name)
        if match is None:
            continue
        try:
            date.fromisoformat(match.group(1))
        except ValueError:
            continue
        dated.append((match.group(1), path))
    if not dated:
        return None
    day, path = max(dated)
    return path, day


def export_targets(repo_root: Path, slug: str) -> list[Target]:
    """The exports a deck derives, each with the inputs it is made from
    (``marp_inputs``): the Marp standalone HTML and the infographic pptx from the newest
    infographic source and the bundled fonts, and the deck pptx from the newest deck
    source and the bundled fonts -- or, on a deck whose README registers a ``.potx``,
    from that template and ``src/content_plan.json``."""
    repo_root = Path(repo_root)
    deck_dir = repo_root / "presentations" / slug
    marp_dir = deck_dir / "src" / "marp"
    pptx_dir = deck_dir / "src" / "pptx"
    targets: list[Target] = []
    info = newest_dated(marp_dir, f"{slug}-infographic-", ".md")
    if info is not None:
        source, day = info
        html_current = newest_dated(marp_dir, f"{slug}-infographic-standalone-", ".html")
        targets.append(
            Target(
                "html",
                marp_dir / f"{slug}-infographic-standalone-{day}.html",
                html_current[0] if html_current else None,
                marp_inputs(repo_root, source),
            )
        )
        info_pptx = newest_dated(pptx_dir, f"{slug}_infographic_deck-", ".pptx")
        targets.append(
            Target(
                "infographic-pptx",
                pptx_dir / f"{slug}_infographic_deck-{day}.pptx",
                info_pptx[0] if info_pptx else None,
                marp_inputs(repo_root, source),
            )
        )
    deck_pptx = newest_dated(pptx_dir, f"{slug}-deck-", ".pptx")
    template_rel = registry.read_potx_template(deck_dir / "README.md") if (deck_dir / "README.md").is_file() else None
    if template_rel is not None:
        inputs = (repo_root / template_rel, deck_dir / "src" / "content_plan.json")
        output = deck_pptx[0] if deck_pptx else pptx_dir / f"{slug}-deck-{date.today().isoformat()}.pptx"
        targets.append(Target("deck-pptx", output, deck_pptx[0] if deck_pptx else None, inputs))
    else:
        deck_source = newest_dated(marp_dir, f"{slug}-deck-", ".md")
        if deck_source is not None:
            source, day = deck_source
            targets.append(
                Target(
                    "deck-pptx",
                    pptx_dir / f"{slug}-deck-{day}.pptx",
                    deck_pptx[0] if deck_pptx else None,
                    marp_inputs(repo_root, source),
                )
            )
    return targets


def target_current(repo_root: Path, target: Target, tools: Mapping[str, str]) -> bool:
    """Whether ``target`` needs no derive: the newest file of its kind is the one a
    derive would write, and its stamp records the inputs' current hashes and these
    tools. A missing input is never current (the derive reports it)."""
    if target.current_output is None or target.current_output != target.output:
        return False
    if not all(path.is_file() for path in target.inputs):
        return False
    return stamps.is_current(target.output, repo_root=repo_root, inputs=target.inputs, tools=tools)


def stale_steps(repo_root: Path, slug: str) -> frozenset[str]:
    """The steps of ``slug``'s derive whose targets are not current: ``trio`` and each
    export target's name (``html``, ``infographic-pptx``, ``deck-pptx``)."""
    stale: set[str] = set()
    trio = trio_target(repo_root, slug)
    if trio is not None and not target_current(repo_root, trio, trio_tools(repo_root)):
        stale.add("trio")
    for target in export_targets(repo_root, slug):
        if not target_current(repo_root, target, target_tools(repo_root, target.name)):
            stale.add(target.name)
    return frozenset(stale)
