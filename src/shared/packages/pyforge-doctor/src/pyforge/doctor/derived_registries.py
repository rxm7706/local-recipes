"""Story 243.2: whether pixi-derived pages render on demand."""

from __future__ import annotations

from pyforge.core.flags import read_boolean

DERIVED_REGISTRIES_FLAG = "pyforge.steward.derived_registries"


def derived_registries_enabled(*, flags_path=None) -> bool:
    """True when ``pyforge.steward.derived_registries`` renders ON."""
    return read_boolean(DERIVED_REGISTRIES_FLAG, default=False, flags_path=flags_path)
