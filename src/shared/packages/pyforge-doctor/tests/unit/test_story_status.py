"""What a Story's key means to the ledger and landing guards (Story 41.2)."""

from __future__ import annotations

from pyforge.doctor.sources.story_status import is_epic_aggregate_key


def test_epic_aggregate_keys_are_not_story_keys() -> None:
    assert is_epic_aggregate_key("epic-9")
    assert is_epic_aggregate_key("epic-9-retrospective")
    assert not is_epic_aggregate_key("9-1-a-story")
