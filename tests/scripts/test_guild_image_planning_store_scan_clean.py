"""The planning store the guild image ships holds no secret-shaped line (steward Story 165.8; DW-steward-165-8-5).

Since steward Story 165.5's decision (b) the image ships the program tree, ``_bmad-output/program-pyforge/``, so the
image's secrets-scan gate (``scripts/container-gates secrets-scan``, Story 48.10) reads it like any shipped file. Two
carried plans cite a synthetic secret fixture in their prose, and ``.dockerignore`` keeps them out of the image beside
the store's untracked parts (a crashed holder's lock sidecar, the migration backup at the root). This file scans, with
the same pattern table as ``steward keys audit --secrets``, every tracked file of the program tree that ``.dockerignore``
does not drop, and holds that each of the store's ``.dockerignore`` lines is still needed: remove one and a test here
fails. The sibling ``test_guild_image_package_sources_scan_clean.py`` does the same for the package sources.
"""

from __future__ import annotations

import subprocess
from pathlib import Path, PurePosixPath

import pytest

keys = pytest.importorskip("pyforge.steward.keys")

ROOT = Path(__file__).resolve().parents[2]
DOCKERIGNORE = ROOT / ".dockerignore"
STORE = "_bmad-output/program-pyforge"
UNTRACKED_PARTS = (
    "_bmad-output/program-pyforge/tickets/initiative-*/deferred-work-ledger.md.lock",
    ".v6-v7-migration-backup-*",
)


def _store_patterns(path: Path) -> list[str]:
    """The ``.dockerignore`` lines that name a path of the program tree (none of them is a negation)."""
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    return [line for line in lines if line.startswith(f"{STORE}/")]


def _dropped(rel: str, patterns: list[str]) -> bool:
    return any(PurePosixPath(rel).full_match(pattern.rstrip("/")) for pattern in patterns)


def _tracked_store_files() -> list[str]:
    listing = subprocess.run(["git", "ls-files", "-z", "--", STORE], cwd=ROOT, capture_output=True, check=True)
    return [rel for rel in listing.stdout.decode("utf-8").split("\0") if rel]


def _findings(rels: list[str]) -> dict[str, list[str]]:
    found = {rel: [f.message for f in keys.scan_file_for_secrets(ROOT / rel)] for rel in rels}
    return {rel: messages for rel, messages in found.items() if messages}


def test_the_store_files_the_guild_image_ships_scan_clean() -> None:
    patterns = _store_patterns(DOCKERIGNORE)
    shipped = [rel for rel in _tracked_store_files() if not _dropped(rel, patterns)]
    assert len(shipped) > 1000, len(shipped)  # the store ships: the image's station CLIs read the ticket tree
    assert _findings(shipped) == {}


def test_each_plan_the_dockerignore_drops_is_one_the_scan_would_name() -> None:
    patterns = _store_patterns(DOCKERIGNORE)
    tracked = set(_tracked_store_files())
    plans = [pattern for pattern in patterns if pattern in tracked]
    assert len(plans) == 2, plans
    for plan in plans:
        assert _findings([plan]), f"{plan} holds no secret-shaped line, so its .dockerignore line can go"


def test_the_store_s_untracked_parts_stay_out_of_the_image() -> None:
    lines = {line.strip() for line in DOCKERIGNORE.read_text(encoding="utf-8").splitlines()}
    assert [part for part in UNTRACKED_PARTS if part not in lines] == []
