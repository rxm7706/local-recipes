"""The planning store's untracked part stays out of git (steward Story 165.8; DW-steward-165-8-6).

A crashed holder of a deferral ledger's lock leaves its sidecar, ``deferred-work-ledger.md.lock``, beside the ledger in
the program tree. ``.gitignore`` names it, and this file asks git itself whether it ignores a planted path, so a change
that drops the line, or turns it into a pattern that no longer matches, fails here.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UNTRACKED_PARTS = (
    "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md.lock",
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


def test_the_store_s_untracked_part_is_ignored() -> None:
    assert not_ignored(ROOT, UNTRACKED_PARTS) == []
