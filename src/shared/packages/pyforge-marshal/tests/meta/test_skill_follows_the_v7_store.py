"""The compiled marshal skill and its brief describe the tree the BMAD v7 move left (Story 139.20) and what the code
does (Story 142.3).

MARSHL-CAP-157, -159, -229, -307, -309, -312 and -313. The compiled skill is the version under
``.agents/skills/pyforge-marshal/`` that ``active`` names. A new version is built with ``skf-update-skill`` and
``skf-export-skill``; a correction at the same version is made in place, with a dated note in ``SKILL.md`` and in
``skill-brief.yaml``. This check holds what both must leave:

* every ``[SRC:<path>:L<m>(-L<n>)]`` citation of the body and of each reference names a file of the package and lines
  that exist (the ``[AST:...]`` anchors are held by ``test_skf_domain_skill.py``), and a citation of a TOML file covers
  a line that sets the key, or the value, the text before it names (Story 142.3);
* the skill and its brief name the station contract where the conversion left it (``pyforge-marshal/contract.md`` in
  the initiative's ticket tree), name no ``planning-artifacts`` path, no sprint-status file, no ``epics.md`` and no
  ``chain-regenerate`` (Story 139.22 removed it) except on a dated line, and write no skill path under a harness folder;
* the body and the CLI contracts reference describe ``factory spin``, ``attach`` and ``resume`` as parked, in the words
  of ``core.status.PARKED_REASON`` itself: each cause and the condition that ends the park (MARSHL-CAP-309);
* each top-level verb of the command line's own parser has a row in the body's verb table and a paragraph in the CLI
  contracts reference, and that reference describes no verb the parser does not have (Story 142.3);
* the brief's ``version`` is the active version's, the one ``metadata.json`` records;
* the body of ``SKILL.md`` fits skill-check's limits (500 lines, 5000 whitespace-split tokens) because the detail
  lives in ``references/*.md``, each linked from the body, and the citations of a reference are held as the body's are.

Each failure mode is planted below and named by the helper that reports it. The module reads the repository, so it
runs in the live-tree half.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from pathlib import Path

import pytest
from pyforge.core.planning_store import initiative_dir

from pyforge.marshal.cli.main import top_level_verbs
from pyforge.marshal.core.status import PARKED_CODE, PARKED_REASON

pytestmark = pytest.mark.live_tree

SKILL_NAME = "pyforge-marshal"
STATION = "marshal"
PACKAGE_REL = Path("src") / "shared" / "packages" / SKILL_NAME

_SRC_CITATION = re.compile(r"\[SRC:(?P<path>[^\]:]+):L(?P<first>\d+)(?:-L(?P<last>\d+))?\]")
_TOML_SETTING = re.compile(r"\s*(?P<key>[\w.-]+)\s*=\s*(?P<value>\S.*)")
_CONTRACT_PATH = re.compile(r"(?P<path>_bmad-output/program-pyforge/[^`\s]*contract\.md)")
#: Spelled in two pieces, so this module names none.
_HARNESS_SKILL_PATH = re.compile(r"\.(?:" + "claude" + "|" + "devin" + ")/" + "skil" + "ls/")
#: Each spelled in pieces, so this module names none of the v6 paths its check looks for.
_PLANNING = "-".join(("planning", "artifacts"))
_SPRINT = "-".join(("sprint", "status"))
_EPICS = ".".join(("epics", "md"))
_REGENERATE = "-".join(("chain", "regenerate"))
_V6_STORE = re.compile("|".join(re.escape(name) for name in (_PLANNING, _SPRINT, _EPICS, _REGENERATE)))
_DATED = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _skill_dir(root: Path) -> Path:
    return root / ".agents" / "skills" / SKILL_NAME


def _active_package(root: Path) -> Path:
    return (_skill_dir(root) / "active").resolve() / SKILL_NAME


def _skill_texts(package: Path) -> dict[str, str]:
    """SKILL.md and every references/*.md of one compiled skill package, by path inside the package."""
    texts = {"SKILL.md": (package / "SKILL.md").read_text(encoding="utf-8")}
    for ref in sorted((package / "references").glob("*.md")):
        texts[f"references/{ref.name}"] = ref.read_text(encoding="utf-8")
    return texts


# The compiled skill passes the operator's skill-check, which reports body.max_lines at 500 (an error) and
# body.max_tokens at 5000 (a warning); the detail Quick Start carried lives in references/ (marshal Story 139.20).
_FRONTMATTER = re.compile(r"\A---\n.*?\n---\n(?P<body>.*)\Z", re.DOTALL)
SKILL_CHECK_MAX_BODY_LINES = 500
SKILL_CHECK_MAX_BODY_TOKENS = 5000
_REFERENCE_LINK = re.compile(r"\]\((?P<path>references/[^)#\s]+)(?:#[^)\s]*)?\)")

#: The reference that holds each verb's paragraph, and the head such a paragraph starts with: ``**Title** (`marshal
#: <verb> ...`)``.
CONTRACTS = "references/full-cli-contracts.md"
_VERB_HEAD = re.compile(r"(?m)^\*\*[^*\n]+\*\* \(`marshal (?P<verb>[a-z][\w-]*)")
_VERB_TABLE_HEAD = "| Verb | What it does |"
_UNESCAPED_PIPE = re.compile(r"(?<!\\)\|")
_CODE_SPAN_VERB = re.compile(r"`(?P<verb>[a-z][\w-]*)")


def park_facts() -> tuple[str, ...]:
    """What a text that describes the park must say (MARSHL-CAP-309), taken from the code that parks the three verbs:
    their names, the code they refuse with, and each clause of ``PARKED_REASON``. The reason names the retired
    sprint-status feed; a skill may not (``stale_text_problems``), so that name is left out of the clause."""
    reason = " ".join(PARKED_REASON.split()).replace(f"{_SPRINT} ", "")
    clauses = tuple(re.split(r"(?<=[:;.]) ", reason))
    return ("`factory spin`, `attach` and `resume`", PARKED_CODE, *clauses)


def body_size(skill_md: str) -> tuple[int, int]:
    """Lines and tokens of the body after the frontmatter, counted as skill-check counts them."""
    match = _FRONTMATTER.match(skill_md)
    assert match, "SKILL.md has no frontmatter"
    body = match["body"]
    return len(body.split("\n")), len([word for word in re.split(r"\s+", body) if word])


def reference_link_problems(texts: dict[str, str]) -> list[str]:
    """References the body does not link, and body links that name no references/*.md file."""
    linked = {match["path"] for match in _REFERENCE_LINK.finditer(texts["SKILL.md"])}
    found = [f"{name} is not linked from the body" for name in texts if name != "SKILL.md" and name not in linked]
    found += [f"{path} is linked from the body and is not a file" for path in sorted(linked) if path not in texts]
    return found


def src_citation_problems(text: str, package: Path) -> list[str]:
    """Each ``[SRC:...]`` citation of ``text`` whose file or lines are not in ``package``, or whose lines of a TOML
    file set nothing the text names (``_names_a_setting``)."""
    problems: list[str] = []
    for match in _SRC_CITATION.finditer(text):
        rel, first = match["path"], int(match["first"])
        last = int(match["last"] or first)
        path = package / rel
        if not path.is_file():
            problems.append(f"{match[0]}: {rel} is not a file of the package")
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        if not 1 <= first <= last <= len(lines):
            problems.append(f"{match[0]}: {rel} has {len(lines)} lines")
        elif path.suffix == ".toml" and not _names_a_setting(text[: match.start()], lines[first - 1 : last]):
            problems.append(f"{match[0]}: the text before it names nothing that {rel} sets there")
    return problems


def _names_a_setting(before: str, lines: list[str]) -> bool:
    """Does one of ``lines`` of a TOML file set a key that ``before`` names, or a value it quotes? What a citation is
    about is the text since the paragraph began or since the last ``[SRC:...]`` citation, whichever is nearer."""
    about = " ".join(_SRC_CITATION.split(before.rpartition("\n\n")[2])[-1].split())
    for setting in filter(None, map(_TOML_SETTING.match, lines)):
        value = setting["value"].strip().strip("\"'").rstrip(".")
        if value in about or re.search(rf"(?<![\w-]){re.escape(setting['key'])}(?![\w-])", about):
            return True
    return False


def verb_problems(texts: Mapping[str, str], verbs: frozenset[str]) -> list[str]:
    """Each of ``verbs`` with no row in the verb table of ``SKILL.md`` or no paragraph in the CLI contracts reference,
    and each verb that reference describes and ``verbs`` does not hold."""
    rows: set[str] = set()
    in_table = False
    for line in texts["SKILL.md"].splitlines():
        in_table = line.startswith("|") and (in_table or line.startswith(_VERB_TABLE_HEAD))
        if in_table:
            rows |= {match["verb"] for match in _CODE_SPAN_VERB.finditer(_UNESCAPED_PIPE.split(line)[1])}
    described = {match["verb"] for match in _VERB_HEAD.finditer(texts[CONTRACTS])}
    return [
        *(f"SKILL.md has no row for `{verb}` in its verb table" for verb in sorted(verbs - rows)),
        *(f"{CONTRACTS} has no paragraph on `marshal {verb}`" for verb in sorted(verbs - described)),
        *(f"{CONTRACTS} describes `marshal {verb}`, which the parser has not" for verb in sorted(described - verbs)),
    ]


def contract_problems(text: str, root: Path, station: str = STATION) -> list[str]:
    """What ``text`` says about the station contract: it must name the initiative's ``pyforge-<station>/contract.md``
    and only it."""
    expected = (initiative_dir(root, station) / f"pyforge-{station}" / "contract.md").relative_to(root).as_posix()
    named = {match["path"] for match in _CONTRACT_PATH.finditer(text)}
    problems = [f"names a contract at {path}, not at {expected}" for path in sorted(named - {expected})]
    if expected not in named:
        problems.append(f"does not name the contract at {expected}")
    if not (root / expected).is_file():
        problems.append(f"{expected} is not a file")
    return problems


def stale_text_problems(text: str) -> list[str]:
    """Each line of ``text`` that names a v6 planning path, a sprint-status file, ``epics.md`` or the removed
    ``chain-regenerate`` without a date (a dated line is history), or a skill path under a harness folder."""
    problems: list[str] = []
    for n, line in enumerate(text.splitlines(), start=1):
        if _V6_STORE.search(line) and not _DATED.search(line):
            problems.append(f"line {n} names a v6 planning path or a removed verb")
        if _HARNESS_SKILL_PATH.search(line):
            problems.append(f"line {n} names a skill path under a harness folder")
    return problems


def park_problems(text: str) -> list[str]:
    """Each fact of the park that ``text`` does not state."""
    flowing = " ".join(text.split())
    return [f"does not say: {fact!r}" for fact in park_facts() if fact not in flowing]


def version_problems(brief_text: str, active_target: str, metadata: Mapping[str, object]) -> list[str]:
    match = re.search(r"(?m)^version:\s*['\"]?(?P<version>[\w.]+)['\"]?\s*$", brief_text)
    brief = match["version"] if match else None
    problems = []
    if brief != active_target:
        problems.append(f"the brief says version {brief}; active is {active_target}")
    if metadata.get("version") != active_target:
        problems.append(f"metadata.json says version {metadata.get('version')}; active is {active_target}")
    return problems


# --- the live tree ---------------------------------------------------------------------------------------------


def test_every_src_citation_of_the_active_skill_resolves() -> None:
    root = _repo_root()
    texts = _skill_texts(_active_package(root))
    assert _SRC_CITATION.search(texts["SKILL.md"]), "SKILL.md carries no [SRC:...] citation"
    assert [
        f"{name}: {problem}"
        for name, text in texts.items()
        for problem in src_citation_problems(text, root / PACKAGE_REL)
    ] == []


def test_the_active_skill_names_the_contract_where_the_conversion_left_it() -> None:
    root = _repo_root()
    text = (_active_package(root) / "SKILL.md").read_text(encoding="utf-8")
    assert contract_problems(text, root) == []


def test_the_brief_names_the_contract_and_the_glossary_where_the_conversion_left_them() -> None:
    root = _repo_root()
    text = (_skill_dir(root) / "skill-brief.yaml").read_text(encoding="utf-8")
    folder = (initiative_dir(root, STATION) / f"pyforge-{STATION}").relative_to(root).as_posix()
    assert f"url: {folder}/contract.md" in text
    assert f"url: {folder}/glossary.md" in text
    assert (root / folder / "glossary.md").is_file()
    assert _PLANNING not in text  # the brief's own notes name what the move retired


def test_the_active_skill_names_no_stale_path() -> None:
    root = _repo_root()
    package = _active_package(root)
    for name, text in _skill_texts(package).items():
        assert stale_text_problems(text) == [], name
    snippet = (package / "context-snippet.md").read_text(encoding="utf-8")
    # Skill Forge writes the snippet's root through the harness link (snippet_skill_root_override); it names no v6 path.
    assert [problem for problem in stale_text_problems(snippet) if "harness folder" not in problem] == []


def test_the_brief_names_no_harness_skill_path() -> None:
    root = _repo_root()
    text = (_skill_dir(root) / "skill-brief.yaml").read_text(encoding="utf-8")
    assert [problem for problem in stale_text_problems(text) if "harness folder" in problem] == []


def test_the_active_skill_describes_the_loop_homes_as_parked() -> None:
    root = _repo_root()
    texts = _skill_texts(_active_package(root))
    assert park_problems(texts[CONTRACTS]) == [], CONTRACTS
    assert park_problems(texts["SKILL.md"]) == [], "the body itself must say it, not only a reference"


def test_the_active_skill_describes_every_verb_of_the_parser() -> None:
    assert verb_problems(_skill_texts(_active_package(_repo_root())), top_level_verbs()) == []


def test_the_brief_version_is_the_active_version() -> None:
    root = _repo_root()
    active = (_skill_dir(root) / "active").resolve().name
    brief = (_skill_dir(root) / "skill-brief.yaml").read_text(encoding="utf-8")
    metadata = json.loads((_active_package(root) / "metadata.json").read_text(encoding="utf-8"))
    assert version_problems(brief, active, metadata) == []


def test_skill_body_fits_skill_check_limits() -> None:
    lines, tokens = body_size((_active_package(_repo_root()) / "SKILL.md").read_text(encoding="utf-8"))
    assert lines <= SKILL_CHECK_MAX_BODY_LINES, f"body.max_lines: {lines} > {SKILL_CHECK_MAX_BODY_LINES}"
    assert tokens <= SKILL_CHECK_MAX_BODY_TOKENS, f"body.max_tokens: {tokens} > {SKILL_CHECK_MAX_BODY_TOKENS}"


def test_every_reference_is_linked_from_the_body() -> None:
    texts = _skill_texts(_active_package(_repo_root()))
    assert len(texts) > 1, "the body fits only because the detail moved to references/*.md: none is there"
    assert reference_link_problems(texts) == []


# --- planted inputs: each check reds where it must ---------------------------------------------------------------


def test_a_citation_past_the_end_or_in_a_missing_file_is_named(tmp_path: Path) -> None:
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "a.py").write_text("one\ntwo\nthree\n", encoding="utf-8")
    text = "[SRC:src/a.py:L2] [SRC:src/a.py:L1-L3] [SRC:src/a.py:L3-L4] [SRC:src/a.py:L9] [SRC:src/b.py:L1]"
    assert src_citation_problems(text, tmp_path) == [
        "[SRC:src/a.py:L3-L4]: src/a.py has 3 lines",
        "[SRC:src/a.py:L9]: src/a.py has 3 lines",
        "[SRC:src/b.py:L1]: src/b.py is not a file of the package",
    ]


def test_a_contract_named_at_the_v6_place_is_named() -> None:
    root = _repo_root()
    expected = (initiative_dir(root, STATION) / f"pyforge-{STATION}" / "contract.md").relative_to(root).as_posix()
    other = "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md"
    assert contract_problems(f"The contract is `{expected}`.", root) == []
    assert contract_problems(f"The contract is `{other}`.", root) == [
        f"names a contract at {other}, not at {expected}",
        f"does not name the contract at {expected}",
    ]
    assert contract_problems("No contract here.", root) == [f"does not name the contract at {expected}"]


def test_a_stale_line_is_named() -> None:
    planted = (
        "clean\n"
        f"see `_bmad-output/projects/x/{_PLANNING}/specs/contract.md`\n"
        f"a queue read from {_EPICS} and the {_SPRINT} ledger\n"
        f"run `marshal planning {_REGENERATE}`\n"
        f"on 2026-12-12 Story 139.22 removed {_REGENERATE}, and {_EPICS} went to archive-v6\n"
        f"each directory of `.{'claude'}/skills/` git lists\n"
    )
    assert stale_text_problems(planted) == [
        "line 2 names a v6 planning path or a removed verb",
        "line 3 names a v6 planning path or a removed verb",
        "line 4 names a v6 planning path or a removed verb",
        "line 6 names a skill path under a harness folder",
    ]
    assert stale_text_problems("reads the initiative's `tickets.toml` and `.agents/skills/`\n") == []


def test_a_skill_that_does_not_say_the_park_is_named() -> None:
    v6 = "factory spin detach-launches a bmad-loop run; attach and resume follow it.\n"
    assert park_problems(v6) == [f"does not say: {fact!r}" for fact in park_facts()]
    # The code's own reason, wrapped as a page wraps it and without the retired feed's name, says every fact.
    said = f"`factory spin`, `attach` and `resume` refuse with {PARKED_CODE}: " + PARKED_REASON.replace(
        f"{_SPRINT} ", ""
    )
    assert park_problems(said.replace(", ", ",\n")) == []


def test_a_cause_the_code_adds_to_the_park_is_named(monkeypatch: pytest.MonkeyPatch) -> None:
    said = "`factory spin`, `attach` and `resume` refuse with MRS-SPIN-019: the homes are parked: one cause."
    monkeypatch.setitem(park_facts.__globals__, "PARKED_REASON", "the homes are parked: one cause.")
    assert park_problems(said) == []
    monkeypatch.setitem(park_facts.__globals__, "PARKED_REASON", "the homes are parked: one cause. A second cause.")
    assert park_problems(said) == ["does not say: 'A second cause.'"]


def test_a_verb_the_skill_leaves_out_or_the_parser_has_not_is_named() -> None:
    texts = {
        "SKILL.md": (
            "`marshal land` is named here and has no row.\n\n"
            "| Verb | What it does | Gotcha |\n|---|---|---|\n"
            "| `check [--scope a\\|b]` | routes | see `watch` |\n\n"
            "| `watch` | another table | - |\n"
        ),
        CONTRACTS: "**Check** (`marshal check`): routes. `marshal land` too.\n\n**Gone** (`marshal gone`): left.\n",
    }
    assert verb_problems(texts, frozenset({"check", "land", "watch"})) == [
        "SKILL.md has no row for `land` in its verb table",
        "SKILL.md has no row for `watch` in its verb table",
        f"{CONTRACTS} has no paragraph on `marshal land`",
        f"{CONTRACTS} has no paragraph on `marshal watch`",
        f"{CONTRACTS} describes `marshal gone`, which the parser has not",
    ]


def test_a_toml_citation_that_lands_beside_its_setting_is_named(tmp_path: Path) -> None:
    (tmp_path / "p.toml").write_text(
        'description = "Runs it."\n\n[project.scripts]\none = "a:main"\n# a comment\none-mcp = "b:main"\n',
        encoding="utf-8",
    )
    right = "Runs it [SRC:p.toml:L1]. `one = a:main` [SRC:p.toml:L4] and `one-mcp = b:main` [SRC:p.toml:L6]."
    assert src_citation_problems(right, tmp_path) == []
    assert src_citation_problems("The script `one` [SRC:p.toml:L3-L4].", tmp_path) == []
    for line in ("L2", "L3", "L5", "L6", "L5-L6"):
        assert src_citation_problems(f"The script `one` [SRC:p.toml:{line}].", tmp_path) == [
            f"[SRC:p.toml:{line}]: the text before it names nothing that p.toml sets there"
        ]


def test_a_brief_version_that_is_not_the_active_version_is_named() -> None:
    assert version_problems("name: x\nversion: 0.1.4\n", "0.1.5", {"version": "0.1.5"}) == [
        "the brief says version 0.1.4; active is 0.1.5"
    ]
    assert version_problems("version: 0.1.5\n", "0.1.5", {"version": "0.1.4"}) == [
        "metadata.json says version 0.1.4; active is 0.1.5"
    ]
    assert version_problems("version: 0.1.5\n", "0.1.5", {"version": "0.1.5"}) == []


def test_body_size_counts_lines_and_whitespace_split_tokens() -> None:
    assert body_size("---\nname: x\n---\n" + "one two\n" * 600) == (601, 1200)


def test_a_reference_the_body_does_not_link_is_found() -> None:
    texts = {
        "SKILL.md": "See [the verbs](references/verbs.md) and [gone](references/gone.md#top).\n",
        "references/verbs.md": "x\n",
        "references/orphan.md": "y\n",
    }
    assert reference_link_problems(texts) == [
        "references/orphan.md is not linked from the body",
        "references/gone.md is linked from the body and is not a file",
    ]
