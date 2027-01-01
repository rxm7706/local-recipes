"""``scripts/story_covers_check.py``: a Story cover its own initiative declares sits in its epic's covers."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "story_covers_check.py"
REPO = Path(__file__).resolve().parents[2]


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def tree(root: Path, *, story_covers: str, epic_covers: str) -> None:
    init = "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor"
    slug = "epic-a"
    write(
        root,
        f"{init}/initiative-pyforge-doctor.md",
        "# doctor\n\n## Requirements\n\n- DOCTOR-CAP-1: one.\n- DOCTOR-CAP-2: two.\n",
    )
    write(
        root,
        f"{init}/tickets/tickets.toml",
        f'[[epic]]\nid = 1\nslug = "{slug}"\ntitle = "a"\ncovers = [{epic_covers}]\n',
    )
    write(
        root,
        f"{init}/tickets/{slug}/{slug}.md",
        f"---\ntype: epic\ncovers: [{epic_covers}]\n---\n\n# a\n",
    )
    write(
        root,
        f"{init}/tickets/{slug}/tickets/tickets.toml",
        f'[[entry]]\nid = 1\ntype = "story"\ntitle = "s"\ncovers = [{story_covers}]\n',
    )
    write(
        root,
        f"{init}/tickets/{slug}/tickets/story-s.md",
        f"---\nid: 1\ntype: story\ncovers: [{story_covers}]\n---\n\n# s\n",
    )


def run(root: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def test_a_cover_inside_the_epic_passes(tmp_path: Path) -> None:
    tree(tmp_path, story_covers='"DOCTOR-CAP-1"', epic_covers='"DOCTOR-CAP-1"')
    code, out = run(tmp_path)
    assert code == 0, out
    assert "story-covers-check: ok" in out


def test_a_declared_cover_the_epic_lacks_fails(tmp_path: Path) -> None:
    tree(
        tmp_path,
        story_covers='"DOCTOR-CAP-1", "DOCTOR-CAP-2"',
        epic_covers='"DOCTOR-CAP-1"',
    )
    code, out = run(tmp_path)
    assert code == 1, out
    assert "DOCTOR-CAP-2" in out
    assert "1.1" in out


def test_a_declared_req_cover_the_epic_lacks_fails(tmp_path: Path) -> None:
    tree(
        tmp_path,
        story_covers='"DOCTOR-CAP-1", "DOCTOR-REQ-83"',
        epic_covers='"DOCTOR-CAP-1"',
    )
    ticket = (
        tmp_path
        / "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor"
        / "initiative-pyforge-doctor.md"
    )
    ticket.write_text(
        ticket.read_text(encoding="utf-8") + "- DOCTOR-REQ-83 (FR-83): the live form.\n",
        encoding="utf-8",
    )
    code, out = run(tmp_path)
    assert code == 1, out
    assert "DOCTOR-REQ-83" in out
    assert "1.1" in out


def test_a_cover_of_another_initiative_is_not_judged(tmp_path: Path) -> None:
    tree(
        tmp_path,
        story_covers='"DOCTOR-CAP-1", "STEWRD-CAP-1"',
        epic_covers='"DOCTOR-CAP-1"',
    )
    code, out = run(tmp_path)
    assert code == 0, out


def test_a_tree_with_no_store_cannot_be_judged(tmp_path: Path) -> None:
    code, out = run(tmp_path)
    assert code == 2, out
    assert "cannot judge" in out


def test_a_per_story_bookkeeping_file_is_not_a_story_ticket(tmp_path: Path) -> None:
    """Story 95.1: ``story-<slug>-bookkeeping.md`` sits beside the Story and has
    no frontmatter. The cover check must skip it the way it skips a plan or result."""
    tree(tmp_path, story_covers='"DOCTOR-CAP-1"', epic_covers='"DOCTOR-CAP-1"')
    write(
        tmp_path,
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor"
        "/tickets/epic-a/tickets/story-s-bookkeeping.md",
        "- (event) Surface reconcile 2027-01-01 (pyforge-doctor): pkg/a.py\n",
    )
    code, out = run(tmp_path)
    assert code == 0, out
    assert "story-covers-check: ok" in out
    assert "cannot judge" not in out


