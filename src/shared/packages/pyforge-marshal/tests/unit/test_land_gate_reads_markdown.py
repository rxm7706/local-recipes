"""The land gate reads a result file's review sections through a markdown parser (marshal Story 142.5, MARSHL-CAP-314).

Story 142.1 found the sections, code and headings of a file with line rules of its own, and its reviews found shapes
those rules read unlike markdown (``DW-marshal-142-1-3``). A shape here is a body the gate got wrong, or one near it:
where markdown shows no exact verdict line at the end of the last review section, the file is refused. The rule itself
is held by ``test_dispatch_reads_the_v7_3_0_result_file.py``, whose helpers these tests use.

The last part holds a plan's ``blocked_reason`` to the reading it had before Story 142.1.
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import pytest
from pyforge.core import ticket_tree
from pyforge.testing_kit import ticket_store as kit
from test_dispatch_fleet import (
    FakeBuildHarness,
    FakeFs,
    FakeVcs,
    _cycle,
    _init_git_repo,
    _seed_done_worktree_spec,
    _seed_fleet,
    _seed_live_dispatch_journal,
    _status_by_station,
)
from test_dispatch_reads_the_v7_3_0_result_file import (
    _FAIL,
    _PASS,
    _STATED,
    _assert_failed,
    _assert_malformed,
    _assert_no_verdict,
    _assert_stray,
    _halt_reason,
    _log,
    _result_file,
    _rounds,
)
from test_dispatch_supervisor_main_loop import _SLUG, FakeProcess

from pyforge.marshal.adapters.fs_local import LocalFs
from pyforge.marshal.cli import dispatch as dispatch_cli
from pyforge.marshal.cli import status as status_cli
from pyforge.marshal.core import dispatch_harness_done
from pyforge.marshal.core.dispatch_completion import DispatchGitFacts
from pyforge.marshal.core.dispatch_fleet import FleetCampaignMode, StationCycleStatus
from pyforge.marshal.core.dispatch_harness_done import (
    LandOnlySpecGateVerdict,
    land_only_spec_refusal_message,
    parse_blocking_condition,
)
from pyforge.marshal.dispatch_supervisor import __main__ as supervisor_main

_FAILED_ROUND = f"## Re-review\n\n{_FAIL}"
_FAILED_ROUND_ENTRY = "## Re-review: Verdict: FAIL"


def _section(*parts: str) -> str:
    """A review section that holds ``parts``, a blank line between each two."""
    return "\n\n".join(["## Review", *parts])


# -- the six forms of DW-marshal-142-1-3 ---------------------------------------------------------------------------


@pytest.mark.parametrize("indent", ["        ", "      ", "    ", "\t"], ids=["eight", "six", "four", "tab"])
@pytest.mark.parametrize("mark", ["````", "~~~"])
def test_an_inner_fence_closes_no_outer_one(mark: str, indent: str) -> None:
    """The passing line stays quoted, so the section ends with code."""
    _assert_no_verdict(_rounds(_section(_FAIL, f"{mark}\n{indent}{mark}\n{_PASS}\n{mark}")), f"the line {mark!r}")


@pytest.mark.parametrize("line", ["    ```", "    ~~~", "\t```", "-     ```", "    - ```"])
@pytest.mark.parametrize("above", [_PASS, "Verdict: PASS"])
def test_a_fence_line_that_is_indented_code_hides_no_later_round(above: str, line: str) -> None:
    _assert_failed(_rounds(_section(above, line), _FAILED_ROUND), _FAILED_ROUND_ENTRY)


@pytest.mark.parametrize(
    "heading",
    ["# Appendix", "Appendix\n========", "Appendix\n--------", "Two lines\nof text\n---", "#", " # Appendix #"],
)
def test_a_heading_of_level_1_or_2_ends_a_review_section(heading: str) -> None:
    """In either form. The verdict line below it is another section's, and refuses the file as one that stands in no
    review section."""
    _assert_stray(_rounds(_section(_FAIL, heading, _PASS)), _PASS)
    _assert_failed(_rounds(_section(_FAIL, heading, "Failed runs of the nightly job.")))
    assert _rounds(_section(_PASS, heading, "Failed runs of the nightly job.")).permitted


def test_an_underlined_heading_opens_a_review_section_at_level_2() -> None:
    _assert_failed(_rounds(_section(_PASS, "Re-review\n---------", _FAIL)), "Re-review: Verdict: FAIL")
    assert _rounds(_section(_FAIL, "Re-review\n---------", _PASS)).permitted


@pytest.mark.parametrize("below", ["", "\n\n## Notes\n\nNone."])
def test_a_review_heading_in_a_comment_opens_no_section(below: str) -> None:
    """The comment stands at the section's end, where a verdict line belongs."""
    commented = f"<!--\n## Re-review\n\n{_PASS}\n## x\n-->"
    _assert_no_verdict(_rounds(_section(_FAIL, commented) + below), "ends with the line '-->'")
    _assert_failed(_rounds(_section(commented, _FAIL) + below))
    assert _rounds(_section(commented.replace("PASS", "FAIL"), _PASS) + below).permitted


@pytest.mark.parametrize("marker", ["-", "*", "+", "1.", "7.", "12)", "003."])
def test_each_list_marker_may_stand_before_a_verdict(marker: str) -> None:
    for bold in ("", "**"):
        line = f"{marker} {bold}Verdict: PASS{bold}"
        assert _rounds(_section(f"The reviewer read both files.\n\n{line}")).permitted
        _assert_failed(_rounds(_section(f"The reviewer read both files.\n\n{line.replace('PASS', 'FAIL')}")))


@pytest.mark.parametrize(
    "heading",
    ["## The review_model key", "## The `review_model` key", "## code_review notes", "## review_2", "## The preview"],
)
def test_a_heading_that_names_another_word_opens_no_review_section(heading: str) -> None:
    assert _rounds(_section(_PASS), f"{heading}\n\nHow the key is read.").permitted


@pytest.mark.parametrize(
    "heading",
    [
        "## _Review_",
        "## **Re-review**",
        "## `Reviews`",
        "## Re**view**",
        "## [Review](x.md)",
        "## _Review",
        "## Review_",
        "## Re-review<br>round 2",
        "## Re-review<sup>2</sup>",
        "## <b>Review</b>",
        "## Review<!-- the second -->",
        "The second\nreview\n---",
        "The second  \nreview\n---",
    ],
)
def test_the_word_is_read_in_a_heading_s_text(heading: str) -> None:
    """Without the marks around it, as a reader sees it."""
    entry = f"{heading.splitlines()[0].strip()}: Verdict: FAIL"
    _assert_failed(_rounds(_section(_PASS), f"\n{heading}\n\n{_FAIL}"), entry)


# -- the two shapes the unlanded round of Story 142.1 let through --------------------------------------------------


@pytest.mark.parametrize(
    "fence",
    ["```\nls\n    ```", "~~~\nls\n\t~~~", "- ```\n  ls\n```", "10. ```\n    ls\n   ```"],
    ids=["closing-line-indented", "tab", "closing-line-left-of-the-item", "numbered-item"],
)
def test_a_fence_that_never_closes_lands_no_file(fence: str) -> None:
    """Commit ``776d491d`` read the later round as code, as markdown does, and let the pass above the fence stand. A
    closing line indented four blanks closes nothing, and one left of its list item opens a fence of its own."""
    _assert_no_verdict(_rounds(_section(_PASS, fence), _FAILED_ROUND), "ends with the line '- Verdict: FAIL'")


# -- a verdict below the last review section -----------------------------------------------------------------------


@pytest.mark.parametrize("review", ["medium", "none", ""])
@pytest.mark.parametrize(
    "heading",
    [
        "# Second pass",
        "Second pass, after the fix\n---",
        "Second pass\n===",
        "## Notes",
        "## The review_model key",
        "## Review Triage Log",
    ],
)
@pytest.mark.parametrize("line", [_FAIL, _PASS, "**Verdict: FAIL**", _STATED, "> Verdict: PASS", "# Verdict: FAIL"])
def test_a_verdict_below_the_last_review_section_refuses(line: str, heading: str, review: str) -> None:
    """A later round whose heading lacks the word would be passed over, so the line is neither read nor left out."""
    head = _result_file("built", review=review)
    for last in (_PASS, _FAIL):
        _assert_stray(_rounds(_section(last), f"\n{heading}\n{line}", head=head), line)
    _assert_stray(_rounds(_section(_PASS), f"\n{heading}\n\n{_PASS}\n\n## Files\n\n{line}\n\nNone.", head=head), line)


def test_a_verdict_heading_of_any_level_below_the_last_review_section_refuses() -> None:
    for marks in ("#", "##", "###", "######"):
        for word in ("PASS", "FAIL"):
            line = f"{marks} Verdict: {word}"
            _assert_stray(_rounds(_section(_PASS), f"\n## Second pass\n\n{line}"), line)


def test_a_verdict_between_two_review_sections_counts_neither_way() -> None:
    for between in (_PASS, _FAIL, _STATED):
        apart = f"\n# Second pass\n\n{between}"
        assert _rounds(_section(_FAIL), apart, f"\n## Review\n\n{_PASS}").permitted
        _assert_failed(_rounds(_section(_PASS), apart, f"\n{_FAILED_ROUND}"), _FAILED_ROUND_ENTRY)


@pytest.mark.parametrize("line", [_PASS, _FAIL, _STATED])
def test_a_verdict_with_no_review_section_above_it_is_not_read(line: str) -> None:
    """Nor is one below the last review section in code or a comment, or in a file with no ``review`` key."""
    noted = f"## Notes\n\n{line}"
    _assert_no_verdict(_rounds(noted), "it has no review section")
    assert _rounds(noted, head=_result_file("built", review="none")).permitted
    assert _rounds(_section(_PASS), noted, head=_result_file("built", review=None)).permitted
    for hidden in (f"```\n{line}\n```", f"Read:\n\n    {line}", f"<!--\n{line}\n-->"):
        assert _rounds(_section(_PASS), f"\n## Notes\n\n{hidden}").permitted


def test_a_verdict_below_the_last_review_section_is_named_beside_another_refusal() -> None:
    def message(verdict: LandOnlySpecGateVerdict) -> str:
        return land_only_spec_refusal_message(story_key="51.11", verdict=verdict)

    below = f"\n## Notes\n\n{_FAIL}"
    stands = f"the line {_FAIL!r} stands below the last review section"
    in_progress = _rounds(_section(_PASS), below, status="in-progress")
    _assert_stray(in_progress, _FAIL)
    assert "worktree spec status is 'in-progress'" in message(in_progress)
    malformed = _rounds(_section(_STATED), below)
    _assert_malformed(malformed, _STATED)
    assert stands in message(malformed)
    logged = _rounds(_section(_PASS), below, head=_log("Independent review: FAIL"))
    _assert_failed(logged, "Independent review: FAIL")
    assert stands in message(logged)


# -- what ends the section -----------------------------------------------------------------------------------------

_NO_TEXT = {
    "fence": "```\n{}\n```",
    "open-fence": "```\n{}",
    "indented-code": "Read:\n\n    {}",
    "comment": "<!-- {} -->",
    "comment-block": "<!--\n{}\n-->",
    "rule": "***",
    "link-definition": "[1]: https://example.org",
    "definition-with-a-title": "[1]: x\n'{}'",
}


@pytest.mark.parametrize("form", _NO_TEXT.values(), ids=_NO_TEXT)
def test_a_block_that_is_no_text_ends_no_review(form: str) -> None:
    """Whatever it holds, and whatever stands above it."""
    for quoted in ("Verdict: PASS", "Verdict: FAIL", "ls"):
        block = form.format(quoted)
        last = block.splitlines()[-1]
        for above in (_PASS, _FAIL, "One finding, fixed."):
            _assert_no_verdict(
                _rounds(_section(above, block)),
                f"ends with the {'indented ' if last.startswith(' ') else ''}line {last.strip()!r}",
            )
        if form != _NO_TEXT["open-fence"]:
            assert _rounds(_section(block, _PASS)).permitted
            _assert_failed(_rounds(_section(block, _FAIL)))


def test_a_comment_that_never_closes_lands_no_file() -> None:
    for words in (_PASS, _FAIL, "ls"):
        for text in (_section(_PASS, f"<!--\n{words}"), _section(f"<!--\n{words}", _PASS)):
            assert not _rounds(text).permitted


@pytest.mark.parametrize(
    "block",
    [
        "<details>\nVerdict: PASS\n</details>",
        "<div>\nVerdict: PASS",
        "</details>\n- Verdict: PASS",
        "> The reviewer:\nVerdict: PASS",
        "> - Verdict: PASS",
        "- > The reviewer:\nVerdict: PASS",
        "> - The reviewer:\nVerdict: PASS",
        "- - The reviewer:\nVerdict: PASS",
        "| Level | Found |\n| --- | --- |\n| medium | 2 |\nVerdict: PASS",
        "- Round 2\n  - Verdict: PASS",
        "- Round 2\n\n  Verdict: PASS",
        "- # Verdict: PASS\nVerdict: PASS\n===",
        "The second of two rounds:\n2. Verdict: PASS",
        "Two rounds.\nVerdict: PASS\n---",
        "Verdict: PASS\n===",
    ],
    ids=[
        "html-block",
        "open-html-block",
        "below-a-closing-tag",
        "quote-s-last-line",
        "list-in-a-quote",
        "quote-in-a-list",
        "list-s-last-line-in-a-quote",
        "nested-item-s-last-line",
        "table-s-last-row",
        "nested-item",
        "item-s-second-paragraph",
        "heading-in-an-item",
        "no-list-marker",
        "underlined-level-2",
        "underlined-level-1",
    ],
)
def test_an_exact_line_markdown_reads_as_something_else_refuses(block: str) -> None:
    """A verdict is a line of a paragraph, or of an item of a list, that stands in the section itself. Elsewhere the
    same words only look like one, and refuse beside a verdict too."""
    line = next(part for part in reversed(block.splitlines()) if "Verdict: PASS" in part)
    for word in ("PASS", "FAIL"):
        written, looks = (text.replace("Verdict: PASS", f"Verdict: {word}") for text in (block, line))
        for parts in ([written], [_PASS, written], [written, _PASS], [_FAIL, written], [written, "## Notes"]):
            _assert_malformed(_rounds(_section(*parts)), looks)


@pytest.mark.parametrize(
    "heading",
    [
        "# Verdict: FAIL",
        "## Verdict: FAIL",
        "### Verdict: FAIL",
        "###### Verdict: PASS",
        "## **Verdict**: FAIL",
        "# Verdict: PASS",
        "- ## Verdict: PASS",
    ],
)
def test_a_heading_that_looks_like_a_verdict_refuses(heading: str) -> None:
    """Read as a heading, a failing one of level 1 or 2 would end the section at the passing line above it."""
    for parts in ([_PASS, heading], [heading, _PASS], [_PASS, heading, "## Notes"]):
        _assert_malformed(_rounds(_section(*parts)), heading)


@pytest.mark.parametrize("line", ["    Verdict: PASS", "\t- Verdict: PASS", "      Verdict: FAIL"])
def test_an_indented_line_is_code_below_a_blank_line_and_text_below_text(line: str) -> None:
    """As code it is not read. As text it is no exact line."""
    _assert_no_verdict(_rounds(_section("Two rounds.", line)), f"ends with the indented line {line.strip()!r}")
    assert _rounds(_section("Two rounds.", line, _PASS)).permitted
    for above in ("Two rounds.", "- Two rounds.", "Verdict: PASS", _PASS):
        _assert_malformed(_rounds(_section(f"{above}\n{line}")), line)


@pytest.mark.parametrize("above", ["One finding, fixed.\n", "- One finding, fixed.\n", "| a | b |\n| --- | --- |\n\n"])
def test_the_last_line_of_a_paragraph_or_a_list_decides(above: str) -> None:
    assert _rounds(_section(f"{above}Verdict: PASS")).permitted
    _assert_failed(_rounds(_section(f"{above}Verdict: FAIL")))


# -- a line that only looks like a verdict -------------------------------------------------------------------------


@pytest.mark.parametrize(
    "hidden",
    [
        f"```\n{_STATED}\n```",
        f"- Read:\n  ```\n  {_STATED}\n  ```",
        f"> ```\n> {_STATED}\n> ```",
        f"Read:\n\n    {_STATED}",
        f"<!--\n{_STATED}\n-->",
        f"- <!--\n  {_STATED}\n  -->",
    ],
    ids=["fence", "fence-in-an-item", "fence-in-a-quote", "indented", "comment", "comment-in-an-item"],
)
def test_a_look_alike_in_code_or_a_comment_is_not_read(hidden: str) -> None:
    assert _rounds(_section(hidden, _PASS)).permitted
    _assert_failed(_rounds(_section(hidden, _FAIL)))


@pytest.mark.parametrize(
    "block",
    [
        "- Round 2\n  - Files\n    1. {}",
        "> > {}",
        "<div>\n{}\n</div>",
        "<pre>\n{}\n</pre>",
        "[x]:\n{}",
        "<!--\n--> {}",
        "See <!-- the note\n{}\n--> here.",
    ],
    ids=["deep-item", "deep-quote", "html", "pre", "link-definition", "after-a-comment", "comment-inside-a-line"],
)
@pytest.mark.parametrize("words", ["Verdict:FAIL", "**Verdict:**"])
def test_a_look_alike_refuses_at_any_depth(block: str, words: str) -> None:
    line = next(part for part in block.format(words).splitlines() if words in part)
    _assert_malformed(_rounds(_section(block.format(words), _PASS)), line)


# -- what the message tells the operator to do ---------------------------------------------------------------------

_RULE = (
    "a line that is exactly `Verdict: PASS` or `Verdict: FAIL`, not indented, in no code, quote, table or HTML, with a "
    "blank line above and below it"
)


@pytest.mark.parametrize(
    "block",
    [
        "- finding\n  - detail\nVerdict: PASS",
        "> the finding\nVerdict: PASS",
        "| a |\n| --- |\n| 1 |\nVerdict: PASS",
        "<br>\nVerdict: PASS",
        "<div>\nVerdict: PASS\n</div>",
        "Two rounds.\n    Verdict: PASS",
        "- Round 2\n\n  Verdict: PASS",
        "Two rounds.\nVerdict: PASS\n---",
        "Two rounds:\n2. Verdict: PASS",
        "# Verdict: PASS",
        "- Verdict: PASS, two defects fixed",
    ],
)
def test_the_step_for_a_line_that_looks_like_a_verdict_ends_the_refusal(block: str) -> None:
    """The message says no more of the line than that it is not read as a verdict, for it may be an exact one."""
    line = next(part for part in block.splitlines() if "Verdict: PASS" in part)
    refused = _rounds(_section(block))
    _assert_malformed(refused, line)
    message = land_only_spec_refusal_message(story_key="51.11", verdict=refused)
    assert f"the line {line.strip()!r} of a review section looks like a verdict and is not read as one" in message
    assert f"write its verdict as {_RULE}, or take the line away" in message
    for heeded in ("\n\nVerdict: PASS\n\n", ""):
        assert _rounds(_section(block.replace(line, heeded), _PASS)).permitted


@pytest.mark.parametrize(
    ("body", "stands"),
    [
        ("## Review\n\n    Verdict: PASS", "'## Review', ends with the indented line 'Verdict: PASS'"),
        ("## Review\n\n```\nVerdict: PASS", "'## Review', ends with the line 'Verdict: PASS'"),
        ("# Review\n\nVerdict: PASS", "'# Review', ends with the line 'Verdict: PASS'"),
        ("## Review\n\n- Level: medium", "'## Review', ends with the line '- Level: medium'"),
    ],
    ids=["indented", "open-fence", "level-1", "prose"],
)
def test_the_message_is_true_of_an_exact_line_that_is_no_verdict(body: str, stands: str) -> None:
    refused = _rounds(body)
    _assert_no_verdict(refused, f"its last review section, {stands}, which is not read as a verdict)")
    message = land_only_spec_refusal_message(story_key="51.11", verdict=refused)
    assert (
        f"give the file a last review section headed `## Review` that ends with {_RULE}, to land finished work"
        in message
    )


# -- a level-1 heading with the word -------------------------------------------------------------------------------


@pytest.mark.parametrize("heading", ["# Re-review", "Re-review\n========="])
def test_a_review_under_a_level_1_heading_lands_no_file(heading: str) -> None:
    """A review section stands under a level-2 heading. A later round under a level-1 one is neither read nor passed
    over: until a level-2 review section follows it, the file is refused."""
    stands = "its last review section, '{}', ends with".format(heading.splitlines()[0])
    for first in (_PASS, _FAIL):
        for later in (_PASS, _FAIL, "One finding is open."):
            _assert_no_verdict(_rounds(_section(first), f"\n{heading}\n\n{later}"), stands)
    assert _rounds(f"{heading}\n\n{_FAIL}", _section(_PASS)).permitted
    _assert_failed(_rounds(f"{heading}\n\n{_PASS}", _section(_FAIL)))


# -- the parser's own limit ----------------------------------------------------------------------------------------


def _assert_too_deep(verdict: LandOnlySpecGateVerdict) -> None:
    """The refusal says that the text cannot be read, and its step names that text and no verdict line."""
    assert (verdict.permitted, verdict.refusal_code) == (False, "MRS-DISP-074")
    message = land_only_spec_refusal_message(story_key="51.11", verdict=verdict)
    assert "is nested too deep for marshal's markdown parser to read" in message
    assert "or nest that text less deep to land finished work" in message and "Verdict:" not in message


@pytest.mark.parametrize("review", ["medium", "none"])
@pytest.mark.parametrize(
    ("nested", "reads"),
    [
        *[("".join(f"{'  ' * n}- a\n" for n in range(depth)), depth < 10) for depth in (9, 10, 11, 40)],
        *[(f"{'> ' * depth}a\n", depth < 19) for depth in (18, 19, 20, 40)],
    ],
    ids=[
        f"{kind}-{depth}"
        for kind, depths in (("list", (9, 10, 11, 40)), ("quote", (18, 19, 20, 40)))
        for depth in depths
    ],
)
def test_a_file_nested_as_deep_as_the_parser_reads_is_refused(nested: str, reads: bool, review: str) -> None:
    """At its limit the parser drops the text it has not read, the later round among it, and says nothing."""
    head = _result_file("built", review=review)
    verdict = _rounds(_section(_PASS), f"## Notes\n\n{nested}", _FAILED_ROUND, head=head)
    if reads:
        _assert_failed(verdict, _FAILED_ROUND_ENTRY)
    else:
        _assert_too_deep(verdict)


#: Each two marks are one emphasis inside another: the parser reads them, and the tree of them is too deep for Python.
_DEEP_EMPHASIS = f"{'*' * 1000}word{'*' * 1000}"


@pytest.mark.parametrize("review", ["medium", "none"])
@pytest.mark.parametrize("deep", [_DEEP_EMPHASIS, f"## {_DEEP_EMPHASIS}"], ids=["paragraph", "heading"])
def test_a_text_too_deep_for_the_tree_is_refused(deep: str, review: str) -> None:
    """The gate raised ``RecursionError``."""
    head = _result_file("built", review=review)
    _assert_too_deep(_rounds(_section(_PASS), f"\n## Notes\n\n{deep}", head=head))
    assert _rounds(_section(_PASS), f"\n## Notes\n\n{deep}", head=_result_file("built", review=None)).permitted


def test_a_drain_goes_on_past_a_file_too_deep_to_read(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The exception ended the whole cycle, and no later station was dispatched."""
    deep, after = ("pyforge-doctor", "22-7-deep"), ("pyforge-steward", "41-2-next")
    _init_git_repo(tmp_path)
    _seed_fleet(tmp_path, stories={slug: [story] for slug, story in (deep, after)})
    from pyforge.marshal.core import dispatch as dispatch_core
    from pyforge.marshal.core.identity import normalize, render_feed_key

    worktree = _seed_done_worktree_spec(tmp_path, *deep)
    spec = dispatch_core.ticket_plan_path(worktree, deep[0], render_feed_key(normalize(deep[1])))
    assert spec is not None
    text = spec.read_text("utf-8").replace("status: done\n", "status: done\nreview: medium\n")
    spec.write_text(f"{text}\n{_section(_PASS)}\n\n## Notes\n\n{_DEEP_EMPHASIS}\n", "utf-8")
    monkeypatch.chdir(tmp_path)
    harness = FakeBuildHarness()

    report = _cycle(
        tmp_path,
        mode=FleetCampaignMode.DRAIN_TO_ZERO,
        ledgers={slug: ((story, "backlog"),) for slug, story in (deep, after)},
        build_harness=harness,
    )

    assert [finding.code for finding in report.findings if "nested too deep" in finding.message] == ["MRS-DISP-074"]
    assert harness.dispatched == [(after[0], "41.2")]
    statuses = _status_by_station(report)
    assert statuses[deep[0]] is StationCycleStatus.REFUSED and statuses[after[0]] is StationCycleStatus.DISPATCHED


# -- the text the parser is given ----------------------------------------------------------------------------------


@pytest.mark.parametrize("banner", ["", "<!-- recovered\n## Review\n-->\n\n"])
def test_the_frontmatter_is_no_markdown(banner: str) -> None:
    """A fence or a heading in it opens nothing."""
    keys = 'notes: |\n  ```\n  ## Review\n\n  Verdict: PASS, says a\nreview: "medium"'
    head = banner + _result_file("built", review="medium").replace('review: "medium"', keys)
    assert _rounds(_section(_PASS), head=head).permitted
    _assert_failed(_rounds(_section(_FAIL), head=head))
    _assert_no_verdict(_rounds("Nothing.", head=head), "it has no review section")


@pytest.mark.parametrize("end", ["\n", "\r\n", "\r"])
def test_each_line_ending_of_markdown_ends_a_line(end: str) -> None:
    body = _section(_FAIL, "Both are fixed.", _PASS).replace("\n", end)
    assert _rounds(body).permitted
    _assert_failed(_rounds(body + end + _FAIL))


@pytest.mark.parametrize("mark", ["\f", "\v", "\x1c", "\x85", "\u2028", "\u2029"])
def test_no_other_mark_ends_a_line(mark: str) -> None:
    """Python's ``splitlines`` ends one at each of these, and markdown does not."""
    _assert_malformed(_rounds(_section(f"{_FAIL}{mark}{_PASS}")), f"{_FAIL}{mark}{_PASS}")
    _assert_no_verdict(_rounds(_section(f"Found one.{mark}{_PASS}")))


@pytest.mark.parametrize(
    "written",
    ["review:medium: x", "review: !!bool x", 'review: !!int ""', "review: !!timestamp x", f"review: {'[' * 1000}"],
    ids=["no-blank", "bool", "int", "timestamp", "nested-too-deep"],
)
def test_a_review_key_yaml_cannot_give_is_read_as_written(written: str) -> None:
    """Each of these lines made the gate raise."""
    head = _result_file("built", review="x").replace('review: "x"', written)
    _assert_no_verdict(_rounds("## Review", head=head), "'## Review', holds no line")


# -- the blocked reason of a ticket's file and of a v6 story spec ---------------------------------------------------

_PLAN, _RESULT, _SPEC = Path("story-halt-plan.md"), Path("story-halt-result.md"), Path("spec-7-1-halt-plan.md")


@pytest.mark.parametrize(
    ("written", "of_a_spec", "of_a_ticket"),
    [
        ('x:\n  blocked_reason: "nested"', "nested", None),
        ('  blocked_reason: "indented"', "indented", None),
        ("blocked_reason: waits on a ruling", None, "waits on a ruling"),
        ("blocked_reason: null", "null", None),
        ('"blocked_reason": "x y"', None, "x y"),
        ('blocked_reason : "x y"', None, "x y"),
        ("blocked_reason: |\n  a\n  b", None, "a b"),
        ('blocked_reason: "x y"', "x y", "x y"),
    ],
    ids=["nested", "indented", "sentence", "null", "quoted-key", "blank-colon", "block", "quoted"],
)
def test_a_blocked_reason_reads_as_yaml_gives_it_in_a_ticket_s_file_alone(
    written: str, of_a_spec: str | None, of_a_ticket: str | None
) -> None:
    """A plan reads as a result file does since marshal Story 142.6: a v7.3.0 build writes the key into either. Each
    value of a v6 story spec is what the reader of ``dab3ff93`` gave for the text."""
    text = f'---\nstatus: blocked\n{written}\nblocking_condition: "the fallback"\n---\n'
    assert parse_blocking_condition(text) == (of_a_spec or "the fallback")
    assert parse_blocking_condition(text, path=_SPEC) == (of_a_spec or "the fallback")
    assert parse_blocking_condition(text, path=_PLAN) == (of_a_ticket or "the fallback")
    assert parse_blocking_condition(text, path=_RESULT) == (of_a_ticket or "the fallback")


@pytest.mark.parametrize(
    ("name", "is_one"),
    [
        ("story-read-it-result.md", True),
        ("bug-read-it-result.md", True),
        ("story-read-it-plan.md", True),
        ("story-read-it.md", False),
        ("spec-12-3-read-the-result.md", False),
        ("spec-12-3-read-the-plan.md", False),
    ],
)
def test_a_ticket_s_plan_or_result_file_is_known_by_its_name(name: str, is_one: bool) -> None:
    """A v6 story spec, ``spec-<key>-<title>.md``, is none, though its title may end in either word."""
    assert dispatch_harness_done.is_plan_or_result_file(Path("tickets") / name) is is_one


_UNQUOTED = "waits on a ruling"
#: A blocked stop whose reason is a sentence without quotes, which every reader below gives for either file.
_UNQUOTED_STOP = textwrap.dedent(f"""\
    ---
    ticket: 11
    status: blocked
    blocked_reason: {_UNQUOTED}
    baseline_revision: {"a" * 40}
    ---
    """)


_KINDS = pytest.mark.parametrize("kind", ["plan", "result"])


@_KINDS
def test_the_supervisor_reads_the_reason_of_a_halt(tmp_path: Path, kind: str) -> None:
    assert _halt_reason(tmp_path, f"{_UNQUOTED_STOP}\n## Auto Run Result\n", kind=kind) == (_UNQUOTED, False)


@_KINDS
def test_the_supervisor_s_stop_before_verification_does_too(tmp_path: Path, kind: str) -> None:
    entry = kit.Entry(1, "One", story={"surface": ["src/**"], "difficulty": "low"})
    store = [kit.Initiative("marshal", [kit.Epic(7, "Epic", [entry])])]
    kit.build_store(tmp_path / "checkout", store)
    worktree = tmp_path / "worktree"
    (story_file,) = kit.build_store(worktree, store).story_files.values()
    ticket_file = story_file.with_name(f"{story_file.stem}-{kind}.md")
    ticket_file.write_text(_UNQUOTED_STOP.replace("ticket: 11", "ticket: 1"), encoding="utf-8")
    reason = supervisor_main._spec_land_block_reason(
        fs=LocalFs(),
        repo_root=tmp_path / "checkout",
        slug=_SLUG,
        story_key="7.1",
        worktree=worktree,
        git_facts=DispatchGitFacts(
            baseline_head_sha="a" * 40,
            current_head_sha="a" * 40,
            changed_paths=(),
            branch_merged=False,
            story_merged_on_main=False,
        ),
    )
    assert reason == _UNQUOTED


@_KINDS
def test_the_board_does_too(tmp_path: Path, kind: str) -> None:
    file = tmp_path / f"story-one-{kind}.md"
    file.write_text(_UNQUOTED_STOP, encoding="utf-8")
    row = ticket_tree.TicketRow(ref="7.1", title="One", type="story", v6_key=None, status="blocked", plan=file)
    assert status_cli._blocked_reasons([row]) == {"7.1": _UNQUOTED}


@_KINDS
def test_a_drain_s_block_facts_do_too(tmp_path: Path, kind: str) -> None:
    entry = kit.Entry(1, "One", story={"surface": ["src/**"], "difficulty": "low"})
    store = [kit.Initiative("marshal", [kit.Epic(7, "Epic", [entry])])]
    worktree = tmp_path / ".worktrees" / f"dispatch-{_SLUG}"
    (story_file,) = kit.build_store(tmp_path, store).story_files.values()
    kit.build_store(worktree, store)
    ticket_file = story_file.with_name(f"{story_file.stem}-{kind}.md")
    ticket_file.write_text("---\nticket: 1\nstatus: in-progress\n---\n", encoding="utf-8")
    (worktree / ticket_file.relative_to(tmp_path)).write_text(
        _UNQUOTED_STOP.replace("ticket: 11", "ticket: 1"), encoding="utf-8"
    )
    _seed_live_dispatch_journal(
        tmp_path, slug=_SLUG, run_id="run-7-1", story_key="7.1", baseline_head_sha="baseline1234"
    )

    facts = dispatch_cli.station_story_block_facts(
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        process=FakeProcess(alive=False),
        repo_root=tmp_path,
        slug=_SLUG,
        story_key="7.1",
        effective_policy=dispatch_cli._compose_policy(_SLUG),
    )

    assert facts is not None
    assert "status: blocked" in facts.reason
    assert _UNQUOTED in facts.reason
