"""DW-6-8-5 (Story 38.1): load_waivers rejects a duplicate top-level key.

Own module so ``steward preflight prove-row`` can judge it: a new test in an
existing file makes origin/main's pytest exit 4 (node not found), which
prove-row cannot score.
"""

from __future__ import annotations

import pytest

from pyforge.warden.waiver import WaiverParseError, load_waivers

_ACCEPTED = "2026-01-01T00:00:00+00:00"
_EXPIRES = "2026-12-31T00:00:00+00:00"


def test_waivers_duplicate_top_level_key_raises_parse_error(tmp_path):
    """Plain yaml.safe_load keeps the LAST of two duplicate mapping keys
    silently -- two ``waivers:`` sections would drop the first before the
    duplicate-id check can see it. load_waivers must reject the document
    with WaiverParseError, as load_baseline does."""
    path = tmp_path / ".warden-waivers.yaml"
    path.write_text(
        "version: 1\n"
        "waivers:\n"
        "  - id: 'hygiene:DEP002:requests'\n"
        "    reason: 'a'\n"
        "    authorized_by: 'alice'\n"
        f"    accepted_at: {_ACCEPTED!r}\n"
        f"    expires_at: {_EXPIRES!r}\n"
        "waivers:\n"
        "  - id: 'hygiene:DEP002:flask'\n"
        "    reason: 'b'\n"
        "    authorized_by: 'bob'\n"
        f"    accepted_at: {_ACCEPTED!r}\n"
        f"    expires_at: {_EXPIRES!r}\n",
        encoding="utf-8",
    )
    with pytest.raises(WaiverParseError, match="duplicate key"):
        load_waivers(path)
