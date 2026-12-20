#!/usr/bin/env python3
"""
Entrypoint wrapper for conda-forge-expert → failure_catalog_generator.py
Stable public CLI surface for pixi tasks and external callers.
Canonical implementation: .agents/skills/conda-forge-expert/scripts/failure_catalog_generator.py
Do NOT put logic here — delegate entirely to the canonical script.
"""
import subprocess
import sys
from pathlib import Path

_SKILL_SCRIPT = (
    Path(__file__).resolve().parents[3]
    / ".agents" / "skills" / "conda-forge-expert" / "scripts" / "failure_catalog_generator.py"
)

if __name__ == "__main__":
    sys.exit(subprocess.run([sys.executable, str(_SKILL_SCRIPT)] + sys.argv[1:]).returncode)
