"""DW-6-3-4 (Story 38.1): EffectiveConfig.currency_policy shares the module default.

Own module so ``steward preflight prove-row`` can judge a new test without
origin/main's pytest exit-4 (node not found in an existing file).
"""

from __future__ import annotations

from types import MappingProxyType

from pyforge.warden.config import EffectiveConfig
from pyforge.warden.models import CurrencyVerdict, Status


def test_currency_policy_returns_monkeypatched_default_currency_policy(monkeypatch):
    """With currency.DEFAULT_CURRENCY_POLICY monkeypatched to a different
    mapping, EffectiveConfig.default().currency_policy returns that mapping
    -- proving the non-gating branch reads the shared table, not a hand copy."""
    sentinel = MappingProxyType(
        {
            CurrencyVerdict.EOL: Status.POLICY_VIOLATION,
            CurrencyVerdict.UNKNOWN: Status.INDETERMINATE,
        }
    )
    monkeypatch.setattr(
        "pyforge.warden.currency.DEFAULT_CURRENCY_POLICY",
        sentinel,
    )
    assert EffectiveConfig.default().currency_policy == dict(sentinel)
