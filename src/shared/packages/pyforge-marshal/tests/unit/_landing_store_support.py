"""Scratch repositories for the landing's ticket-tree tests (marshal Story 139.6).

``scratch_landing`` builds a kit-built store (``pyforge.testing_kit.ticket_store``), with the ticket tree's own script
when the caller passes the checkout to copy it from (only a ``live_tree`` test does), commits it on ``main``, pushes it
to a bare remote on disk and clones that remote as the operator's checkout. Nothing here reads or touches this
repository or a real remote.
"""

from __future__ import annotations

import re
import subprocess
from collections.abc import Sequence
from pathlib import Path

from pyforge.core import ticket_tree
from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store, install_tickets_script

STATION = "marshal"


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    assert result.returncode == 0, f"git {' '.join(args)}: {result.stderr}"
    return result.stdout


def initiatives(statuses: Sequence[str | None], *, epic_id: int = 1) -> list[Initiative]:
    """The marshal initiative with one epic (``epic_id``) whose entry ``n`` (ref ``<epic_id>.n``) has a plan reading
    ``statuses[n-1]``, or no plan when that status is ``None``."""
    entries = tuple(
        Entry(n, f"Ticket number {n}", plan=None if status is None else Plan(status))
        for n, status in enumerate(statuses, start=1)
    )
    return [Initiative(STATION, epics=(Epic(epic_id, "The landing", entries=entries),))]


def scratch_landing(
    tmp_path: Path, statuses: Sequence[str | None], *, script_from: Path | None = None, epic_id: int = 1
) -> tuple[Path, Path]:
    """``(bare remote, operator clone)``: ``main`` holds the store and, with ``script_from``, the ticket tree's script
    copied from that checkout (a read of the live tree, so only a ``live_tree`` test passes it), pushed. Reads nothing
    outside ``tmp_path`` itself."""
    seed, remote, clone = tmp_path / "seed", tmp_path / "remote.git", tmp_path / "clone"
    seed.mkdir()
    build_store(seed, initiatives(statuses, epic_id=epic_id))
    if script_from is not None:
        install_tickets_script(seed, script_from)
    subprocess.run(["git", "init", "-q", "-b", "main", str(seed)], check=True)
    git(seed, "config", "user.email", "t@example.com")
    git(seed, "config", "user.name", "T")
    git(seed, "add", "-A")
    git(seed, "commit", "-qm", "the store")
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(remote)], check=True)
    git(seed, "push", "-q", str(remote), "main")
    subprocess.run(["git", "clone", "-q", str(remote), str(clone)], check=True, capture_output=True)
    git(clone, "config", "user.email", "t@example.com")
    git(clone, "config", "user.name", "T")
    return remote, clone


def tip(remote: Path) -> str:
    return git(remote, "rev-parse", "refs/heads/main").strip()


def install_refusing_pre_push_hook(clone: Path) -> Path:
    """A ``pre-push`` hook in ``clone`` that refuses every push unless ``PYFORGE_PREFLIGHT_SKIP=1`` (the journaled
    opt-out ``scripts/pre_push_preflight.sh`` honours), and appends the reason it was given to a log beside the clone.
    Returns that log (it exists only once a push got through on the opt-out). The clone's own ``core.hooksPath`` is
    pinned, so a global one cannot shadow the hook."""
    log = clone.parent / "skips.log"
    hooks = clone / ".git" / "hooks"
    hooks.mkdir(exist_ok=True)
    git(clone, "config", "core.hooksPath", str(hooks))
    hook = hooks / "pre-push"
    hook.write_text(
        "#!/bin/sh\n"
        'if [ "$PYFORGE_PREFLIGHT_SKIP" = "1" ]; then\n'
        f'  printf \'%s\\n\' "$PYFORGE_PREFLIGHT_SKIP_REASON" >> "{log}"\n'
        "  exit 0\n"
        "fi\n"
        "echo 'the preflight refuses this push' >&2\n"
        "exit 1\n",
        encoding="utf-8",
    )
    hook.chmod(0o755)
    return log


def with_status(text: str, status: str) -> str:
    """``text`` with its frontmatter ``status`` set to ``status``, byte for byte as it was when it already reads that
    (the kit quotes the value, and a rewrite that only unquotes it would change the file)."""
    [match] = list(re.finditer(r'(?m)^status: "?([^"\n]*)"?$', text))
    if match.group(1) == status:
        return text
    return text[: match.start()] + f"status: {status}" + text[match.end() :]


def stand_in_ticket_mark(monkeypatch, status: str) -> list[str]:
    """Replace the ticket tree script's ``mark`` (``pyforge.core.ticket_tree.mark``) by one that writes ``status`` into
    the ticket's plan, in the tree it is given, as the script does; the script itself needs the live tree, which a
    package-half test never reads. Returns the list the refs it was asked to mark are appended to."""
    asked: list[str] = []

    def mark(tree, station, ref, _status, **_kwargs):
        asked.append(ref)
        [row] = [row for row in ticket_tree.read_statuses(tree, station) if row.ref == ref]
        assert row.plan is not None
        row.plan.write_text(with_status(row.plan.read_text(encoding="utf-8"), status), encoding="utf-8")
        return {}

    monkeypatch.setattr(ticket_tree, "mark", mark)
    return asked
