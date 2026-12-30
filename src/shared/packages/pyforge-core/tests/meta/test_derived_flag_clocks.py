"""Story 96.3 (DOCTOR-CAP-124): the core flag tests keep no hand-kept clock table."""

from __future__ import annotations

from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

_TEST_FLAGS = Path(__file__).resolve().parents[1] / "unit" / "test_flags.py"


def test_the_core_flag_tests_have_no_hand_kept_clock_table() -> None:
    text = _TEST_FLAGS.read_text(encoding="utf-8")
    assert "_SHIPPED_CLOCKS" not in text
    assert "per_environment" not in text
