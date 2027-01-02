#!/usr/bin/env python3
"""Skip a CI summary job when ``summary_checks`` is off on origin/main (Story 245.1).

The live summary jobs stay in bash for the suite-result judge (Story 241.1).
This stdlib consult runs first, after estate Python is set up: exit 0 after
printing the skip when the switch is off; exit 3 when the bash judge should run.
A missing reader or source fail-opens (exit 3).
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXIT_RUN = 3


def main() -> int:
    core_src = ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src"
    if str(core_src) not in sys.path:
        sys.path.insert(0, str(core_src))
    try:
        from pyforge.core.gate_switch import skip_script_if_off
    except ImportError:
        return EXIT_RUN
    skipped = skip_script_if_off("summary_checks", repo=ROOT)
    if skipped is not None:
        return 0
    return EXIT_RUN


if __name__ == "__main__":
    raise SystemExit(main())
