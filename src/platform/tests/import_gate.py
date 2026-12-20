"""Import optional test dependencies, and fail instead of skip under CI."""

from __future__ import annotations

import importlib
import os

import pytest


def import_or_fail_under_ci(module: str, *, reason: str):
    """Import ``module``. Under ``CI`` a missing module is a failure."""
    if os.environ.get("CI"):
        return importlib.import_module(module)
    return pytest.importorskip(module, reason=reason)
