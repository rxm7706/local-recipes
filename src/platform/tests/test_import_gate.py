"""CI turns a missing optional import into a failure."""

import pytest

from tests.import_gate import import_or_fail_under_ci


def test_a_missing_module_skips_off_ci(monkeypatch) -> None:
    monkeypatch.delenv("CI", raising=False)
    missing = "this_module_is_not_installed_anywhere"
    with pytest.raises(pytest.skip.Exception):
        import_or_fail_under_ci(missing, reason="absent")


def test_a_missing_module_fails_under_ci(monkeypatch) -> None:
    monkeypatch.setenv("CI", "1")
    missing = "this_module_is_not_installed_anywhere"
    with pytest.raises(ModuleNotFoundError):
        import_or_fail_under_ci(missing, reason="absent")
