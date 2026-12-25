#!/usr/bin/env python3
"""Regenerate a presentation deck's derived export artifacts from its Marp sources.

The Marp ``.md`` files under ``presentations/<slug>/src/marp/`` are the source of
truth for the non-React exports (see ``docs/how-to/presentation-deck.md`` §
*Standard export set*). This tool re-derives the companions with ``marp`` so they
never drift from their source and stay reproducible:

    html              src/marp/<slug>-infographic-standalone-<date>.html   (marp --html)
    infographic-pptx  src/pptx/<slug>_infographic_deck-<date>.pptx         (marp --pptx)
    deck-pptx         src/pptx/<slug>-deck-<date>.pptx                     (marp --pptx)

Story 21.5 (spec-deck-family-lockstep CAP-3) also stamps the exec summary and
the three marp sources with a small marked-fact band from ``facts.yaml``, then
dates the marp sources to the rebuild day so the Standard export set is current.

Every export is gated on its inputs' hash (herald Story 67.5,
HERALD-CAP-22, HERALD-CAP-33, HERALD-CAP-66): its ``<artifact>.stamp.json`` records its inputs' hashes and
the tool versions (``pyforge.herald.refresh``: ``export_targets`` names the inputs,
``target_tools`` the tools). Every Marp render -- the html and both pptx -- reads
``offline_source``'s copy with the bundled fonts inlined, so each stamp's inputs are
its Marp source and the bundled fonts (``refresh.marp_inputs``: each ``fonts.json``
and the faces it lists) and its tools include the content hash of each herald module
that rewrites its bytes (``pyforge.herald.refresh``; the html also
``pyforge.herald.twins``). An export whose stamp still matches is not re-exported --
so a pptx re-exports only when its source, a bundled font or a tool moved, and a
second run on unchanged inputs writes nothing. A Marp source or the exec summary is
rewritten only when its ledger band moved, never re-dated to the same bytes.

Usage (run inside the pyforge-guild pixi env, the session default; it carries
``marp`` since steward Story 63.8)::

    pixi run -e pyforge-guild deck-export <slug> [html|deck-pptx|infographic-pptx ...]
    pixi run -e pyforge-guild deck-export <slug> --format all|pptx|summary|html
    pixi run -e pyforge-guild deck-export <slug> --force    # re-export even current targets

With no targets and no ``--format`` it regenerates every stale marp export.
The two pptx targets render in the pinned Playwright headless shell the pixi lock
installs into the Guild environment (``CHROME_PATH`` is set to it, never to a system
Chrome); without it they report ``derive-skipped: no chrome`` and the run exits 0.
``html`` is pure Node. A source that imports a remote font renders from an offline
copy (the import dropped, the bundled fonts inlined). ``DECK_EXPORT_DATE=YYYY-MM-DD``
pins the rebuild day (tests).
"""
from __future__ import annotations

import argparse
import glob
import html
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

from pyforge.herald import deck_versions, refresh, stamps, twins

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VALID_TARGETS = {"html", "deck-pptx", "infographic-pptx"}
FORMATS = {"all", "pptx", "summary", "html"}
LEDGER_FACT_IDS = (
    "tree_commit_date",
    "cfe_skill_version",
    "bmad_core_version",
    "fleet_epics_done_total",
    "fleet_stories_done_total",
)
BAND_ATTR = "data-herald-ledger-band"
MARP_BAND = "<!-- herald-ledger-band -->"
MARP_KINDS = ("deck", "executive-summary", "infographic")


def find_source(marp_dir: str, slug: str, kind: str):
    """Return (path, date) for the newest ``<slug>-<kind>-<YYYY-MM-DD>.md``.

    Exact kind+date only. A looser ``{slug}-{kind}-*.md`` glob would prefer
    ``<slug>-infographic-deck-narration-2026-07-31.md`` over
    ``<slug>-infographic-2026-09-15.md`` because ``deck`` sorts after ``2``.
    """
    dated = re.compile(
        rf"^{re.escape(slug)}-{re.escape(kind)}-(\d{{4}}-\d{{2}}-\d{{2}})\.md$"
    )
    scored: list[tuple[str, str]] = []
    for p in glob.glob(os.path.join(marp_dir, f"{slug}-{kind}-*.md")):
        m = dated.match(os.path.basename(p))
        if m:
            scored.append((m.group(1), p))
    if not scored:
        return None, None
    day, src = max(scored, key=lambda item: item[0])
    return src, day


def chrome_path() -> str | None:
    """The pinned Playwright headless shell in the Guild environment, or ``None``.
    Never a system Chrome and never a host ``CHROME_PATH`` (herald Story 67.5)."""
    shell = refresh.headless_shell(refresh.guild_prefix(Path(ROOT)))
    return str(shell) if shell is not None else None


def chrome_available() -> bool:
    """Whether the ``--pptx`` targets can render: the pinned shell is installed."""
    return chrome_path() is not None


_REMOTE_FONT = re.compile(
    r"@import\s+url\(\s*['\"]?https?://fonts\.(?:googleapis|gstatic)\.com/[^)]*\)\s*;?"
    r"|<link\b[^>]*\bhref=['\"]https?://fonts\.(?:googleapis|gstatic)\.com/[^'\"]*['\"][^>]*>",
    re.IGNORECASE,
)


def offline_source(md: str) -> tuple[str, Path | None]:
    """The Marp source to render: ``md`` itself, or -- when it imports a remote font
    -- an offline copy beside it (so relative images still resolve) with the import
    dropped and the bundled fonts inlined. Returns the path and the copy to delete."""
    text = Path(md).read_text(encoding="utf-8")
    offline = _REMOTE_FONT.sub("", text)
    if offline == text:
        return md, None
    css = refresh.bundled_font_css(Path(ROOT))
    if css:
        block = f"\n<style>\n{css}\n</style>\n"
        if offline.startswith("---\n") and "\n---\n" in offline[4:]:
            end = offline.index("\n---\n", 4) + len("\n---\n")
            offline = offline[:end] + block + offline[end:]
        else:
            offline = block + offline
    copy = Path(md).with_name(Path(md).stem + ".deck-export-offline.md")
    copy.write_text(offline, encoding="utf-8")
    return str(copy), copy


def run_marp(extra: list[str]) -> None:
    marp_bin = shutil.which("marp")
    if not marp_bin:
        sys.exit(
            "error: 'marp' not on PATH — run via: "
            "pixi run -e pyforge-guild deck-export ..."
        )
    cmd = [marp_bin, "--allow-local-files", *extra]
    print("  $", " ".join(cmd))
    subprocess.run(cmd, check=True)


def rebuild_day() -> str:
    pinned = os.environ.get("DECK_EXPORT_DATE", "").strip()
    if pinned:
        return pinned
    return date.today().isoformat()


def load_fact_values(facts_path: Path) -> dict[str, str]:
    """Tiny facts.yaml reader — id/value pairs only (no PyYAML required)."""
    out: dict[str, str] = {}
    current: str | None = None
    if not facts_path.is_file():
        return out
    for raw in facts_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("- id:"):
            current = line.split(":", 1)[1].strip().strip("\"'")
        elif current and line.startswith("value:"):
            out[current] = line.split(":", 1)[1].strip().strip("\"'")
            current = None
    return out


def ledger_cells(facts: dict[str, str]) -> list[tuple[str, str]]:
    return [(fid, facts[fid]) for fid in LEDGER_FACT_IDS if fid in facts]


def html_ledger_band(facts: dict[str, str]) -> str:
    cells = []
    for fid, value in ledger_cells(facts):
        cells.append(
            f'<span data-fact="{html.escape(fid, quote=True)}">'
            f"{html.escape(value)}</span>"
        )
    inner = " · ".join(cells) if cells else ""
    return (
        f'<div {BAND_ATTR}="1" style="font-size:14px;opacity:0.85;margin-top:16px;">'
        f"Ledger {inner}</div>"
    )


def stamp_exec_summary(path: Path, facts: dict[str, str]) -> None:
    text = path.read_text(encoding="utf-8")
    band = html_ledger_band(facts)
    pattern = re.compile(
        rf"<div {re.escape(BAND_ATTR)}=\"1\"[^>]*>.*?</div>",
        re.DOTALL,
    )
    if pattern.search(text):
        text = pattern.sub(band, text, count=1)
    else:
        for end in ("</x-dc>", "</body>"):
            if end in text:
                text = text.replace(end, band + "\n" + end, 1)
                break
        else:
            text = text.rstrip() + "\n" + band + "\n"
    if text != path.read_text(encoding="utf-8"):
        path.write_text(text, encoding="utf-8")


def marp_ledger_slide(facts: dict[str, str]) -> str:
    bits = []
    for fid, value in ledger_cells(facts):
        bits.append(f'<span data-fact="{html.escape(fid, quote=True)}">{html.escape(value)}</span>')
    body = " · ".join(bits)
    return f"\n\n{MARP_BAND}\n\n---\n\n## Ledger\n\n{body}\n"


def stamp_marp_source(src: Path, dest: Path, facts: dict[str, str]) -> None:
    """Write ``src`` with a current ledger band to ``dest`` (the rebuild day's dated
    name), retiring the older dated source -- unless the band is already current, in
    which case nothing is written and ``src`` keeps its date (no re-dated copy)."""
    original = src.read_text(encoding="utf-8")
    slide = marp_ledger_slide(facts)
    if MARP_BAND in original:
        text = original.split(MARP_BAND, 1)[0].rstrip() + slide
    else:
        text = original.rstrip() + slide
    if text == original:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    deck_versions.retire_superseded(dest)


def find_exec_summary(deck_dir: Path) -> Path | None:
    hits = sorted(deck_dir.joinpath("project").glob("*Executive Summary.dc.html"))
    return hits[0] if hits else None


def stamp_marp_kinds(marp_dir: Path, slug: str, facts: dict[str, str], day: str) -> None:
    for kind in MARP_KINDS:
        src, _ = find_source(str(marp_dir), slug, kind)
        if not src:
            continue
        dest = marp_dir / f"{slug}-{kind}-{day}.md"
        stamp_marp_source(Path(src), dest, facts)


def format_to_targets(fmt: str | None, positional: list[str]) -> set[str]:
    if fmt == "summary":
        return set()
    if fmt == "pptx":
        return {"deck-pptx", "infographic-pptx"}
    if fmt == "html":
        return {"html"}
    if fmt == "all" or (fmt is None and not positional):
        return set(VALID_TARGETS)
    return set(positional)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("slug", help="deck directory under presentations/")
    ap.add_argument(
        "targets",
        nargs="*",
        help="any of: html deck-pptx infographic-pptx (default: all three after stamp)",
    )
    ap.add_argument(
        "--format",
        dest="fmt",
        choices=sorted(FORMATS),
        help="Story 21.5: summary stamps the exec; pptx/html/all also stamp marp then export",
    )
    ap.add_argument(
        "--force",
        action="store_true",
        help="re-export even a target whose stamp records the current inputs and tools "
        "(herald deck sync-all passes it when pyforge.herald.deck_refresh is off)",
    )
    args = ap.parse_args()

    if args.targets and args.fmt:
        sys.exit("error: pass positional targets or --format, not both")

    targets = format_to_targets(args.fmt, args.targets)
    bad = targets - VALID_TARGETS
    if bad:
        sys.exit(
            f"error: unknown target(s): {', '.join(sorted(bad))}; "
            f"valid: {', '.join(sorted(VALID_TARGETS))}"
        )

    deck_dir = Path(ROOT) / "presentations" / args.slug
    marp_dir = deck_dir / "src" / "marp"
    pptx_dir = deck_dir / "src" / "pptx"
    if not marp_dir.is_dir():
        sys.exit(f"error: {marp_dir.relative_to(ROOT)} not found")
    pptx_dir.mkdir(parents=True, exist_ok=True)

    facts = load_fact_values(deck_dir / "facts.yaml")
    day = rebuild_day()
    stamp_summary = args.fmt in ("all", "summary")
    stamp_marp = args.fmt in ("all", "pptx", "html")

    if stamp_summary:
        exec_path = find_exec_summary(deck_dir)
        if exec_path is None:
            sys.exit(f"error: no Executive Summary.dc.html under {deck_dir / 'project'}")
        stamp_exec_summary(exec_path, facts)
        print(f"  stamped {exec_path.relative_to(ROOT)}")

    if stamp_marp:
        stamp_marp_kinds(marp_dir, args.slug, facts, day)

    if not targets:
        print(f"\n{args.slug}: stamped summary (no marp export requested)")
        return

    deck_md, deck_date = find_source(str(marp_dir), args.slug, "deck")
    info_md, info_date = find_source(str(marp_dir), args.slug, "infographic")

    # The pinned headless shell, never a system Chrome (herald Story 67.5).
    chrome = chrome_path()
    if chrome is not None:
        os.environ["CHROME_PATH"] = chrome
    else:
        os.environ.pop("CHROME_PATH", None)
    chrome_ok = chrome_available()
    root = Path(ROOT)
    plan = {target.name: target for target in refresh.export_targets(root, args.slug)}
    produced: list[str] = []

    def current(name: str) -> bool:
        target = plan.get(name)
        if args.force or target is None or not refresh.target_current(root, target, refresh.target_tools(root, name)):
            return False
        print(f"{args.slug}: unchanged {target.output.relative_to(root).as_posix()} (inputs and tools unchanged)")
        return True

    def render(extra_before: list[str], md: str, out: str) -> None:
        source, copy = offline_source(md)
        try:
            run_marp([*extra_before, source, "-o", out])
        finally:
            if copy is not None:
                copy.unlink(missing_ok=True)

    if "html" in targets:
        if not info_md:
            sys.exit("error: no infographic .md source for the 'html' target")
        if not current("html"):
            out = os.path.join(str(marp_dir), f"{args.slug}-infographic-standalone-{info_date}.html")
            render([], info_md, out)
            produced.append(out)
            out_path = Path(out)
            twins.vendor_standalone_html(out_path)
            stamps.write_stamp(
                out_path,
                repo_root=root,
                slug=args.slug,
                inputs=plan["html"].inputs,
                tools=refresh.target_tools(root, "html"),
            )
            deck_versions.retire_superseded(out_path)
    if "infographic-pptx" in targets:
        if not info_md:
            sys.exit("error: no infographic .md source for 'infographic-pptx'")
        if not current("infographic-pptx"):
            if not chrome_ok:
                print(f"{args.slug}: derive-skipped: no chrome (infographic-pptx)")
            else:
                out = os.path.join(pptx_dir, f"{args.slug}_infographic_deck-{info_date}.pptx")
                render(["--pptx"], info_md, out)
                produced.append(out)
                out_path = Path(out)
                stamps.write_stamp(
                    out_path,
                    repo_root=root,
                    slug=args.slug,
                    inputs=refresh.marp_inputs(root, Path(info_md)),
                    tools=refresh.target_tools(root, "infographic-pptx"),
                )
                deck_versions.retire_superseded(out_path)
    if "deck-pptx" in targets:
        if not deck_md:
            sys.exit("error: no deck .md source for the 'deck-pptx' target")
        if not current("deck-pptx"):
            if not chrome_ok:
                print(f"{args.slug}: derive-skipped: no chrome (deck-pptx)")
            else:
                out = os.path.join(pptx_dir, f"{args.slug}-deck-{deck_date}.pptx")
                render(["--pptx"], deck_md, out)
                produced.append(out)
                out_path = Path(out)
                stamps.write_stamp(
                    out_path,
                    repo_root=root,
                    slug=args.slug,
                    inputs=refresh.marp_inputs(root, Path(deck_md)),
                    tools=refresh.target_tools(root, "deck-pptx"),
                )
                deck_versions.retire_superseded(out_path)

    print(f"\n{args.slug}: regenerated {len(produced)} artifact(s):")
    for p in produced:
        print("  ", os.path.relpath(p, ROOT))


if __name__ == "__main__":
    main()
