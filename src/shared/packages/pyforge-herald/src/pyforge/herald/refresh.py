"""The refresh run's derive plan: what each derived file is made from, and with what
(spec-pyforge-herald CAP-66, CAP-33, CAP-36, CAP-55; herald Story 67.5).

One module holds the plan, so the two sides that must agree on it read the same code:
``scripts/deck_trio.py`` and ``scripts/deck_export.py`` stamp each file they derive
with its inputs' hashes and the tool versions (``stamps.write_stamp``), and
``sync_all`` skips a step whose every target is still current (``stamps.is_current``)
behind the ``pyforge.herald.deck_refresh`` flag.

* **Targets.** ``trio_target`` (the Infographic Deck, made from the standalone poster)
  and ``export_targets`` (the Marp standalone HTML and the two pptx, each made from
  the newest dated Marp source of its kind; on a ``.potx`` deck the deck pptx is made
  from its template and content plan). A target's ``output`` is the file the derive
  writes when it is stale; ``current_output`` is the newest file of its kind already
  on disk, the one whose stamp is judged.
* **Tools.** ``tool_versions``: the ``pyforge-herald`` package version, a hash of the
  script that derives, and the versions of the conda packages it runs, read from the
  ``conda-meta`` records of the Guild environment (``.pixi/envs/pyforge-guild``) --
  installed from the pixi lock, never probed from the host.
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

TRIO_PACKAGES = ("playwright-python", HEADLESS_SHELL_PACKAGE)
EXPORT_PACKAGES = ("marp-cli", HEADLESS_SHELL_PACKAGE)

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


def tool_versions(
    repo_root: Path, *, script: str | None, packages: Sequence[str], prefix: Path | None = None
) -> dict[str, str]:
    """The tools a derive ran with: this package's version, a hash of ``scripts/<script>``
    (``absent`` when it is not in the tree) and each conda package's version in
    ``prefix`` (default: the Guild environment). A stamp changes when one of these does."""
    repo_root = Path(repo_root)
    tools = {"pyforge-herald": __version__}
    if script is not None:
        script_path = repo_root / "scripts" / script
        digest = hashlib.sha256(script_path.read_bytes()).hexdigest()[:16] if script_path.is_file() else "absent"
        tools[script] = digest
    prefix = guild_prefix(repo_root) if prefix is None else Path(prefix)
    for package in packages:
        tools[package] = conda_version(prefix, package)
    return tools


def trio_tools(repo_root: Path) -> dict[str, str]:
    return tool_versions(repo_root, script="deck_trio.py", packages=TRIO_PACKAGES)


def export_tools(repo_root: Path) -> dict[str, str]:
    return tool_versions(repo_root, script="deck_export.py", packages=EXPORT_PACKAGES)


# --- fonts --------------------------------------------------------------------


def bundled_font_css(repo_root: Path) -> str:
    """``@font-face`` rules for every face the bundled set lists, each inlined as a
    ``data:`` URI; ``""`` when no set is on disk. A ``fonts.json`` is a list of
    ``{"family", "file"[, "weight", "style"]}`` objects, ``file`` relative to it."""
    rules: list[str] = []
    for manifest in sorted(Path(repo_root).glob(FONTS_GLOB)):
        try:
            faces = json.loads(manifest.read_text(encoding="utf-8"))
        except OSError, ValueError:
            continue
        if not isinstance(faces, list):
            continue
        for face in faces:
            if not isinstance(face, dict) or not face.get("family") or not face.get("file"):
                continue
            font = manifest.parent / str(face["file"])
            fmt = _FONT_FORMATS.get(font.suffix.lower())
            if fmt is None or not font.is_file():
                continue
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
    """The Infographic Deck, made from the standalone poster; ``None`` with no poster."""
    standalone = poster(repo_root, slug)
    if standalone is None:
        return None
    persona = standalone.name[: -len(POSTER_SUFFIX)]
    deck = standalone.parent / f"{persona}{DECK_SUFFIX}"
    return Target("deck", deck, deck if deck.is_file() else None, (standalone,))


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
    """The exports a deck derives, each with the inputs it is made from: the Marp
    standalone HTML and infographic pptx from the newest infographic source, and the
    deck pptx from the newest deck source -- or, on a deck whose README registers a
    ``.potx``, from that template and ``src/content_plan.json``."""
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
                (source,),
            )
        )
        info_pptx = newest_dated(pptx_dir, f"{slug}_infographic_deck-", ".pptx")
        targets.append(
            Target(
                "infographic-pptx",
                pptx_dir / f"{slug}_infographic_deck-{day}.pptx",
                info_pptx[0] if info_pptx else None,
                (source,),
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
                    (source,),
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
    tools = export_tools(repo_root)
    for target in export_targets(repo_root, slug):
        if not target_current(repo_root, target, tools):
            stale.add(target.name)
    return frozenset(stale)
