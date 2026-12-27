"""The landing path names no sprint feed and no ledger (marshal Story 139.6; the lead's decision 2 of 2026-12-12).

The Story's grep clause, ``git grep -n -e sprint-status -e sprint_status -e promote_sprint_status`` over marshal's
``src``, narrowed to the landing path: a file under marshal's own ``src`` that holds a hit is one of the files the
Story allows (``_ALLOWED``: the parked harness seam), or is pinned in ``_NOT_YET`` with its hit count and the Story that owns its retirement. Every other file --
the landing's own modules among them -- holds none.

``_NOT_YET`` only shrinks: a file not on it that gains a hit fails, a count above its pin fails, and a count below its
pin fails until the pin is lowered (or the entry removed at zero). Reads marshal's own package only.
"""

from __future__ import annotations

import re
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "src" / "pyforge" / "marshal"
_PATTERN = re.compile(r"sprint-status|sprint_status|promote_sprint_status")
_SUFFIXES = frozenset({".py", ".json", ".toml", ".md", ".yaml", ".yml", ".txt"})

_ALLOWED = frozenset({"adapters/harness_bmadloop.py", "ports/harness.py"})

# path -> (hits, owner). Lower a pin as its owner retires the hits; never raise one or add a file.
_NOT_YET: dict[str, tuple[int, str]] = {
    "cli/adapters.py": (3, "marshal Story 139.17"),
    "cli/config.py": (1, "the retirement of scripts/promote_sprint_status.py, deferred whole by marshal Story 139.6"),
    "cli/dispatch.py": (1, "marshal Story 139.17 (MRS-DISP-049, the steward session check's feed item)"),
    "cli/init.py": (5, "marshal Story 139.17"),
    "cli/refresh.py": (11, "marshal Story 139.7"),
    "cli/loop_run.py": (2, "marshal Story 139.7"),
    "cli/status.py": (3, "marshal Story 139.18"),
    # The registered codes' text goes with its verb: MRS-STATUS-005 (139.18), MRS-REFRESH-008 and MRS-PREFLIGHT-016
    # (139.7), MRS-DISP-049 (the steward session check's feed item, read by cli/dispatch.py).
    "core/findings.py": (6, "marshal Stories 139.18 and 139.7, and the steward session check"),
    "core/gate.py": (1, "marshal Story 139.8: the default epic surface's docstring, on its Surface"),
    "core/refresh.py": (5, "marshal Story 139.7"),
    "core/status.py": (6, "marshal Story 139.18"),
    "core/verdict.py": (2, "marshal Stories 139.18 (MRS-STATUS-005) and 139.7 (MRS-REFRESH-008)"),
    "schemas/status.json": (1, "marshal Story 139.18"),
}


def _hits() -> dict[str, int]:
    counts: dict[str, int] = {}
    for path in sorted(_SRC.rglob("*")):
        if not path.is_file() or path.suffix not in _SUFFIXES or "__pycache__" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        n = sum(1 for line in text.splitlines() if _PATTERN.search(line))
        if n:
            counts[path.relative_to(_SRC).as_posix()] = n
    return counts


def _problems(counts: dict[str, int]) -> list[str]:
    problems = []
    for rel, n in sorted(counts.items()):
        if rel in _ALLOWED:
            continue
        if rel not in _NOT_YET:
            problems.append(f"{rel} names a sprint feed or ledger {n} time(s): the landing path names none")
        elif n > _NOT_YET[rel][0]:
            problems.append(f"{rel} holds {n} hits, above its pin {_NOT_YET[rel][0]}: the list only shrinks")
    for rel, (pin, _owner) in sorted(_NOT_YET.items()):
        if counts.get(rel, 0) < pin:
            problems.append(f"{rel} holds {counts.get(rel, 0)} hits, below its pin {pin}: lower the pin")
    return problems


def test_the_landing_path_names_no_sprint_feed_or_ledger() -> None:
    assert _SRC.is_dir(), _SRC
    assert _problems(_hits()) == []


def test_the_landing_modules_are_on_no_list() -> None:
    landing = {
        "dispatch_land.py",
        "dispatch_land_heal.py",
        "dispatch_land_finalize/__main__.py",
        "dispatch_supervisor/__main__.py",
        "core/dispatch_landing.py",
        "adapters/vcs_git.py",
        "ports/commit.py",
        "cli/land.py",
        "cli/deploy.py",
        "core/promotion.py",
    }
    assert not landing & (_ALLOWED | set(_NOT_YET))
    assert all((_SRC / rel).is_file() for rel in landing)


def test_a_new_hit_a_raised_count_and_a_stale_pin_each_fail() -> None:
    base = {rel: pin for rel, (pin, _owner) in _NOT_YET.items()}
    assert _problems(base) == []
    assert _problems({**base, "dispatch_land.py": 1}) == [
        "dispatch_land.py names a sprint feed or ledger 1 time(s): the landing path names none"
    ]
    assert _problems({**base, "cli/refresh.py": 12})[0].startswith("cli/refresh.py holds 12 hits, above its pin 11")
    assert _problems({**base, "cli/refresh.py": 10})[0].startswith("cli/refresh.py holds 10 hits, below its pin 11")
