"""The planning store's two untracked parts stay out of git (steward Story 165.8; DW-steward-165-8-6).

A crashed holder of a deferral ledger's lock leaves its sidecar, ``deferred-work-ledger.md.lock``, beside the ledger in
the program tree, and the migration to v7 leaves its backup folder at the root. ``.gitignore`` names both, and this file
asks git itself whether it ignores a planted path of each, so a change that drops either line, or turns it into a
pattern that no longer matches, fails here.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UNTRACKED_PARTS = (
    "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md.lock",
    ".v6-v7-migration-backup-2026-12-18/_bmad-output/README.md",
)


def not_ignored(root: Path, paths: tuple[str, ...]) -> list[str]:
    """The paths git does not ignore by the ignore files at ``root`` (``git check-ignore --no-index``)."""
    done = subprocess.run(
        ["git", "-C", str(root), "check-ignore", "--no-index", "--stdin", "-z"],
        input="\0".join(paths) + "\0",
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode in (0, 1), done.stderr
    ignored = {item for item in done.stdout.split("\0") if item}
    return [path for path in paths if path not in ignored]


def test_the_store_s_two_untracked_parts_are_ignored() -> None:
    assert not_ignored(ROOT, UNTRACKED_PARTS) == []
