"""The land gate reads a result file's review sections through a markdown parser (marshal Story 142.5, MARSHL-CAP-314).

Story 142.1 found the sections, code and headings of a file with line rules of its own, and its reviews found shapes
those rules read unlike markdown (``DW-marshal-142-1-3``). A shape here is a body the gate got wrong, or one near it:
where markdown shows no exact verdict line at the end of the last review section, the file is refused. The rule itself
is held by ``test_dispatch_reads_the_v7_3_0_result_file.py``, whose helpers these tests use.
"""

from __future__ import annotations

import pytest
from test_dispatch_reads_the_v7_3_0_result_file import (
    _FAIL,
    _PASS,
    _STATED,
    _assert_failed,
    _assert_malformed,
    _assert_no_verdict,
    _result_file,
    _rounds,
)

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
    """In either form. The verdict line below it is another section's."""
    _assert_failed(_rounds(_section(_FAIL, heading, _PASS)))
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
        for above in (_PASS, _FAIL, "One finding, fixed."):
            _assert_no_verdict(
                _rounds(_section(above, block)), f"ends with the line {block.splitlines()[-1].strip()!r}"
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
    "heading", ["# Verdict: FAIL", "## Verdict: FAIL", "## **Verdict**: FAIL", "# Verdict: PASS", "- ## Verdict: PASS"]
)
def test_a_heading_that_looks_like_a_verdict_refuses(heading: str) -> None:
    """Read as a heading, a failing one would end the section at the passing line above it."""
    for parts in ([_PASS, heading], [heading, _PASS], [_PASS, heading, "## Notes"]):
        _assert_malformed(_rounds(_section(*parts)), heading)


@pytest.mark.parametrize("line", ["    Verdict: PASS", "\t- Verdict: PASS", "      Verdict: FAIL"])
def test_an_indented_line_is_code_below_a_blank_line_and_text_below_text(line: str) -> None:
    """As code it is not read. As text it is no exact line."""
    _assert_no_verdict(_rounds(_section("Two rounds.", line)), f"ends with the line {line.strip()!r}")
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
        _assert_no_verdict(verdict, "nested as deep as marshal's markdown parser reads")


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
    "written", ["review:medium: x", "review: !!bool x", 'review: !!int ""', "review: !!timestamp x"]
)
def test_a_review_key_yaml_cannot_give_is_read_as_written(written: str) -> None:
    """Each of these lines made the gate raise."""
    head = _result_file("built", review="x").replace('review: "x"', written)
    _assert_no_verdict(_rounds("## Review", head=head), "'## Review', holds no line")
