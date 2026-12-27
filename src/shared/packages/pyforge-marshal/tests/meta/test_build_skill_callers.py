"""Marshal Story 141.1 (MARSHL-CAP-313): no live caller names the deprecated build skill.

BMAD v7.3.0 builds through ``bmad-agent-dev`` in auto mode; ``bmad-build-auto`` is a deprecated alias, and the estate
no longer carries it (steward Story 170.5). A live caller is a line that launches the build skill, reads what it
writes, or tells a reader what marshal does now: every text file of this package's ``src`` (code, data, seed
templates), the run-watch skill, and the fleet picture's advice. History is a line that records what was so. Each
line of history is listed below by its file and the words it holds, with the reason it stays, so history is glossed
and never rewritten. A new mention fails here until it is rewritten or listed.

This module reads the package's own ``src``, so it runs in the package half. The skill and the script sit outside
the package: ``test_build_skill_callers_live.py`` reads them in the live-tree half.
"""

from __future__ import annotations

from pathlib import Path

DEPRECATED = "bmad-build-auto"
_SOURCE = Path(__file__).resolve().parents[2] / "src"
_TEXT_SUFFIXES = frozenset({".py", ".toml", ".json", ".yaml", ".yml", ".md", ".j2", ".txt"})

#: Each line of ``src`` that still names the deprecated alias: its file, words the line holds, and why it stays.
HISTORY: tuple[tuple[str, str, str], ...] = (
    (
        "pyforge/marshal/core/dispatch.py",
        "#: Story 83.8: ``bmad-build-auto`` step-01 routes on story-spec frontmatter",
        "why the v6 story-spec rewrite exists; that path serves a checkout from before the move to the ticket tree",
    ),
    (
        "pyforge/marshal/core/deferred_work.py",
        "**The dispatch twin (Story 66.1, CAP-275).** A dispatched ``bmad-build-auto``",
        "the dated account of the session whose `followup_review_recommended` flag the carry was built for",
    ),
    (
        "pyforge/marshal/core/derived_context.py",
        "so ``bmad-build-auto``'s step 1 recompiled a distill only",
        "past tense: what the retired epic-context cache did under v6",
    ),
    (
        "pyforge/marshal/core/refresh.py",
        "``marshal factory dispatch``/``bmad-build-auto`` read instead: live incident",
        "the dated account of the 2026-09-10 incident",
    ),
    (
        "pyforge/marshal/cli/refresh.py",
        "``marshal factory dispatch``/``bmad-build-auto`` correctly read the ledger;",
        "the dated account of the 2026-09-10 incident",
    ),
    (
        "pyforge/marshal/cli/loop_run.py",
        "``bmad-build-auto`` actually writes carries a descriptive title after the",
        "how a v6 story spec got its file name, which the v6 reader still resolves",
    ),
    (
        "pyforge/marshal/cli/watch.py",
        "#: The ``pattern`` value of a one-story dispatch run: the skill the dispatch launches. It was ``bmad-build-auto``",
        "the gloss on the value a cached watch state written before the move still carries",
    ),
    (
        "pyforge/marshal/core/dispatch_fleet.py",
        "# bmad-build-auto's HALT wording when it finds the spec already done.",
        "the log of a run launched before the move still carries the alias's wording, and the phrase is still read",
    ),
    (
        "pyforge/marshal/core/dispatch_supervisor_finalize.py",
        '"bmad-build-auto",',
        "the log of a run launched before the move still marks a build session",
    ),
)


def _mentions(root: Path, files: list[Path]) -> list[tuple[str, str]]:
    return [
        (path.relative_to(root).as_posix(), line.strip())
        for path in files
        for line in path.read_text(encoding="utf-8").splitlines()
        if DEPRECATED in line
    ]


def _source_files() -> list[Path]:
    return [path for path in sorted(_SOURCE.rglob("*")) if path.is_file() and path.suffix in _TEXT_SUFFIXES]


def test_no_line_of_marshal_s_source_names_the_deprecated_alias_outside_history() -> None:
    listed = {(file, words) for file, words, _ in HISTORY}
    unlisted = [
        f"{file}: {line}"
        for file, line in _mentions(_SOURCE, _source_files())
        if not any(file == known and words in line for known, words in listed)
    ]
    assert unlisted == []


def test_each_line_of_history_is_still_in_the_source_and_says_why_it_stays() -> None:
    found = _mentions(_SOURCE, _source_files())
    for file, words, reason in HISTORY:
        assert reason.strip(), (file, words)
        assert sum(1 for name, line in found if name == file and words in line) == 1, (file, words)
