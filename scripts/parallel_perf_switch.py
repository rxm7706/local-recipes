#!/usr/bin/env python3
"""The switch of the performance kit in ``evals/parallel-perf`` (steward Story 117.59, STEWRD-CAP-175).

Exits 1 when the flag ``pyforge.steward.parallel_perf_kit`` is off in this checkout's ``src/platform/config/flags.json``,
and 0 when it is on or cannot be read. ``kit/lib.sh`` asks before it clones or runs anything. Standard library only,
because the kit starts before any pixi environment exists.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

FLAG = "pyforge.steward.parallel_perf_kit"
TREE = Path(__file__).resolve().parents[1] / "src" / "platform" / "config" / "flags.json"


def switched_on(tree: Path = TREE) -> bool:
    try:
        flag = json.loads(tree.read_text(encoding="utf-8"))["flags"][FLAG]
        return flag["state"] != "DISABLED" and flag["variants"][flag["defaultVariant"]] is not False
    except (OSError, ValueError, KeyError, TypeError):
        return True


if __name__ == "__main__":
    sys.exit(0 if switched_on() else 1)
