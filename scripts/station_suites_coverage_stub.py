#!/usr/bin/env python3
"""Write a stub coverage JSON when ``station_suites`` skipped the suite (Story 245.1).

Station pytest exits 0 on that skip and writes no coverage report. The suite
job's upload-artifact step uses ``if-no-files-found: error``, so a missing
file would red the job. When the switch is off and the named report is
absent, write an empty coverage.py JSON. When the switch is on, leave the
tree alone. Stdlib-only: suite jobs already have pixi, and this script also
runs after that environment is set up.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_STUB = {
    "meta": {"version": "0", "timestamp": "", "branch_coverage": False, "show_contexts": False},
    "files": {},
    "totals": {
        "covered_lines": 0,
        "num_statements": 0,
        "percent_covered": 100.0,
        "percent_covered_display": "100",
        "missing_lines": 0,
        "excluded_lines": 0,
    },
}


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("usage: station_suites_coverage_stub.py <coverage.json>", file=sys.stderr)
        return 2
    core_src = ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src"
    if str(core_src) not in sys.path:
        sys.path.insert(0, str(core_src))
    try:
        from pyforge.core.gate_switch import read_gate
    except ImportError:
        return 0
    if read_gate("station_suites", repo=ROOT):
        return 0
    path = Path(args[0])
    if path.is_file():
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(_STUB) + "\n", encoding="utf-8")
    print(f"wrote stub coverage for skipped station_suites: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
