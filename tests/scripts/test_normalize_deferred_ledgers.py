"""``scripts/normalize_deferred_ledgers.py`` reads each initiative's ledger (steward Story 165.11, STEWRD-CAP-197).

The tracked deferred-work ledgers moved from the v6 projects into the initiatives of the v7 program store. The
script finds them through ``pyforge.core.planning_store``; this test builds the store with the testing kit and runs
the script on it, a dry run and then ``--write``.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

# tests/scripts/conftest.py puts the testing kit on sys.path
from pyforge.testing_kit import ticket_store as kit

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "normalize_deferred_ledgers.py"

ANONYMOUS = """# Deferred work

- source_spec: spec-1-1-package-scaffold.md
  summary: the scaffold leaves a stray file. More text.
"""


def _script() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "normalize_deferred_ledgers_under_test", SCRIPT
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules["normalize_deferred_ledgers_under_test"] = module
    spec.loader.exec_module(module)
    return module


def test_each_initiatives_ledger_is_read_and_written_on_a_kit_built_store(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    built = kit.build_store(
        tmp_path,
        [
            kit.Initiative("steward", deferred_work=ANONYMOUS),
            kit.Initiative("doctor"),
            kit.Initiative("guild"),
        ],
    )
    ledger = built.initiatives["steward"] / "deferred-work-ledger.md"
    module = _script()
    monkeypatch.setattr(module, "REPO_ROOT", tmp_path)

    monkeypatch.setattr(sys, "argv", [SCRIPT.name])
    assert module.main() == 0
    out = capsys.readouterr().out
    rows = [
        line
        for line in out.splitlines()
        if "entries=" in line and not line.startswith("TOTAL")
    ]
    assert rows == [
        f"{built.initiatives['steward'].name} entries=  1 +ids=  1 +status=  1 had-status=  0 CHANGED"
    ]
    assert ledger.read_text(encoding="utf-8") == ANONYMOUS

    monkeypatch.setattr(sys, "argv", [SCRIPT.name, "--write"])
    assert module.main() == 0
    written = ledger.read_text(encoding="utf-8")
    assert "## DW-1-1-1 — the scaffold leaves a stray file" in written
    assert "  status: open" in written
