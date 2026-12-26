"""Unit tests for ``pyforge.doctor.retirement``: the retirement map's grammar, one key a line.

No test here reads this repository, so the module runs in the package half.
"""

from __future__ import annotations

from pyforge.doctor import retirement

_PATH_KEY = "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-a/tickets/story-b-plan.md"


def test_a_map_lists_one_key_a_line_and_skips_blank_lines_and_comments() -> None:
    parsed = retirement.parse_retirement(
        f"# Stories whose result left the tree\n\n36-2\n 67-2-five-decks \n{_PATH_KEY}\n"
    )

    assert parsed.clean
    assert parsed.keys == ("36-2", "67-2-five-decks", _PATH_KEY)


def test_a_line_that_is_not_one_key_is_reported_by_position_and_never_guessed_at() -> None:
    lines = [
        "36-2",
        "36-3 -> 37-1",
        "- 36-4",
        "36-5 # the guard is gone",
        "/rooted/story-a-plan.md",
        "a//story-b-plan.md",
    ]

    parsed = retirement.parse_retirement("\n".join(lines) + "\n")

    assert not parsed.clean
    assert parsed.keys == ("36-2",)
    assert parsed.malformed == tuple((number, lines[number - 1]) for number in range(2, 7))
    assert parsed.duplicates == ()


def test_a_key_listed_twice_is_reported_and_kept_once() -> None:
    parsed = retirement.parse_retirement(f"36-2\n{_PATH_KEY}\n36-2\n{_PATH_KEY}\n")

    assert not parsed.clean
    assert parsed.keys == ("36-2", _PATH_KEY)
    assert parsed.duplicates == ((3, "36-2"), (4, _PATH_KEY))
    assert parsed.malformed == ()


def test_an_empty_map_is_clean_and_lists_no_key() -> None:
    parsed = retirement.parse_retirement("# nothing yet\n\n")

    assert parsed.clean
    assert parsed.keys == ()
