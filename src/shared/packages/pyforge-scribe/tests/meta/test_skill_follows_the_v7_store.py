"""The compiled scribe skill, its brief and scribe's policy describe the tree the BMAD v7 move left (Story 44.11).

SCRIBE-CAP-2, -16 and -32. The compiled skill is the version under ``.agents/skills/pyforge-scribe/`` that ``active``
names; it is rebuilt with ``skf-update-skill`` and ``skf-export-skill`` (never edited by hand) and this check holds
what the rebuild must leave:

* every ``[SRC:<path>:L<m>(-L<n>)]`` citation names a file of the package and lines that exist (the
  ``[AST:...]`` anchors are held by ``test_skf_skill_ownership.py``);
* the skill and its brief name the station contract where the conversion left it (the initiative's ``contract.md``,
  read through ``pyforge.core.planning_store``), name no ``planning-artifacts`` path and no source the v7 catalog
  stopped reading, and write no skill path under a harness folder;
* the brief's ``version`` is the active version's, the one ``metadata.json`` records;
* the body of ``SKILL.md`` fits skill-check's limits (500 lines, 5000 whitespace-split tokens) because the detail
  lives in ``references/*.md``, each linked from the body, and the citations of a reference are held as the body's are;
* scribe's ``marshal-policy.toml`` names no skill path under a harness folder.

Each failure mode is planted below and named by the helper that reports it. The module reads the repository, so it
runs in the live-tree half.
"""

from __future__ import annotations

import json
import re
import tomllib
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import pytest
import typer.main
from pyforge.core.planning_store import initiative_dir

from pyforge.scribe.cli import app

pytestmark = pytest.mark.live_tree

SKILL_NAME = "pyforge-scribe"
PACKAGE_REL = Path("src") / "shared" / "packages" / SKILL_NAME

_SRC_CITATION = re.compile(r"\[SRC:(?P<path>[^\]:]+):L(?P<first>\d+)(?:-L(?P<last>\d+))?\]")
_CONTRACT_PATH = re.compile(r"`(?P<path>_bmad-output/[^`\s]*contract\.md)`")
#: Spelled in two pieces, as test_no_harness_skill_path.py does, so this module names none.
_HARNESS_SKILL_PATH = re.compile(r"\.(?:" + "claude" + "|" + "devin" + ")/" + "skil" + "ls/")
#: Sources the v6 estate catalog read and the v7 one does not (Story 44.3): a skill that still says so is stale.
RETIRED_SOURCES = ("bmad-help.csv", "skill-manifest.csv", "files-manifest.csv")
_PLANNING = "-".join(("planning", "artifacts"))
_HARNESS = "." + "claude"
_V6_STORE = re.compile(_PLANNING)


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
# body.max_tokens at 5000 (a warning); the detail Quick Start carried lives in references/ (scribe Story 44.11).
_FRONTMATTER = re.compile(r"\A---\n.*?\n---\n(?P<body>.*)\Z", re.DOTALL)
SKILL_CHECK_MAX_BODY_LINES = 500
SKILL_CHECK_MAX_BODY_TOKENS = 5000
_REFERENCE_LINK = re.compile(r"\]\((?P<path>references/[^)#\s]+)(?:#[^)\s]*)?\)")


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
    """Each ``[SRC:...]`` citation of ``text`` whose file or lines are not in ``package``."""
    problems: list[str] = []
    for match in _SRC_CITATION.finditer(text):
        rel, first = match["path"], int(match["first"])
        last = int(match["last"] or first)
        path = package / rel
        if not path.is_file():
            problems.append(f"{match[0]}: {rel} is not a file of the package")
            continue
        length = len(path.read_text(encoding="utf-8").splitlines())
        if not 1 <= first <= last <= length:
            problems.append(f"{match[0]}: {rel} has {length} lines")
    return problems


def contract_problems(text: str, root: Path, station: str = "scribe") -> list[str]:
    """What ``text`` says about the station contract: it must name the initiative's ``contract.md`` and only it."""
    expected = (initiative_dir(root, station) / "contract.md").relative_to(root).as_posix()
    named = {match["path"] for match in _CONTRACT_PATH.finditer(text)}
    problems = [f"names a contract at {path}, not at {expected}" for path in sorted(named - {expected})]
    if expected not in named:
        problems.append(f"does not name the contract at {expected}")
    if not (root / expected).is_file():
        problems.append(f"{expected} is not a file")
    return problems


def stale_text_problems(text: str) -> list[str]:
    """Each line of ``text`` that names a v6 planning path, a retired catalog source or a harness skill path."""
    problems: list[str] = []
    for n, line in enumerate(text.splitlines(), start=1):
        if _V6_STORE.search(line):
            problems.append(f"line {n} names a v6 planning path")
        if _HARNESS_SKILL_PATH.search(line):
            problems.append(f"line {n} names a skill path under a harness folder")
        problems += [
            f"line {n} names {source}, which the v7 catalog no longer reads"
            for source in RETIRED_SOURCES
            if source in line
        ]
    return problems


#: A backticked span that opens with a scribe verb, with or without the leading `scribe`: a verb row of the Quick Start
#: table (`capture --type ...`) or a contract's heading (`scribe graph compile [--nightly]`).
_CLI_SPAN = re.compile(r"`(?:scribe )?(?P<span>(?:capture|graph|recall|index|catalog)(?: [^`\n]*)?)`")
_CLI_FLAG = re.compile(r"--[a-z][a-z-]*")


def cli_text_problems(text: str, root: Any) -> list[str]:
    """Each verb path and each flag that a verb span of ``text`` names and the live Typer tree ``root`` does not hold.

    A span's verb path is its leading words up to the first flag, argument or bracket; the last word may list
    alternatives (`build|report|refresh`), and a flag must belong to at least one of them."""
    problems: list[str] = []
    for match in _CLI_SPAN.finditer(text):
        span = match["span"].replace("\\|", "|")
        words: list[str] = []
        for word in span.split():
            if word.startswith(("-", "[", "<", '"', "...", "…")):
                break
            words.append(word)
        options: set[str] = set()
        resolved = True
        for alternative in words[-1].split("|"):
            command: Any = root
            for part in [*words[:-1], alternative]:
                command = getattr(command, "commands", {}).get(part)
                if command is None:
                    problems.append(f"`{span}`: `{' '.join([*words[:-1], alternative])}` is no verb of the live app")
                    resolved = False
                    break
            else:
                options |= {opt for param in command.params for opt in param.opts}
        if resolved:  # a flag is judged against a verb that is there
            problems += [
                f"`{span}`: {flag} is no flag of its verb"
                for flag in dict.fromkeys(_CLI_FLAG.findall(span))
                if flag not in options
            ]
    return problems


def policy_problems(policy_text: str) -> list[str]:
    """Each line of a station policy that names a skill path under a harness folder."""
    return [
        f"marshal-policy.toml:{n} names a skill path under a harness folder: name the real tree, .agents/skills/"
        for n, line in enumerate(policy_text.splitlines(), start=1)
        if _HARNESS_SKILL_PATH.search(line)
    ]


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


def test_the_brief_names_the_contract_where_the_conversion_left_it() -> None:
    root = _repo_root()
    text = (_skill_dir(root) / "skill-brief.yaml").read_text(encoding="utf-8")
    expected = (initiative_dir(root, "scribe") / "contract.md").relative_to(root).as_posix()
    assert f"url: {expected}" in text
    assert _V6_STORE.search(text) is None


def test_the_active_skill_names_no_stale_path_or_source() -> None:
    root = _repo_root()
    package = _active_package(root)
    texts = {
        **_skill_texts(package),
        "context-snippet.md": (package / "context-snippet.md").read_text(encoding="utf-8"),
    }
    for name, text in texts.items():
        found = stale_text_problems(text)
        if name == "context-snippet.md":
            # Skill Forge writes the snippet's root through the harness link (snippet_skill_root_override); it names
            # no v6 path and no retired source.
            found = [problem for problem in found if "harness folder" not in problem]
        assert found == [], f"{name}: {found}"


def test_the_brief_names_no_harness_skill_path_and_no_retired_source() -> None:
    root = _repo_root()
    text = (_skill_dir(root) / "skill-brief.yaml").read_text(encoding="utf-8")
    assert [problem for problem in stale_text_problems(text) if "v6 planning path" not in problem] == []


def test_the_brief_version_is_the_active_version() -> None:
    root = _repo_root()
    active = (_skill_dir(root) / "active").resolve().name
    brief = (_skill_dir(root) / "skill-brief.yaml").read_text(encoding="utf-8")
    metadata = json.loads((_active_package(root) / "metadata.json").read_text(encoding="utf-8"))
    assert version_problems(brief, active, metadata) == []


def test_scribes_marshal_policy_names_no_harness_skill_path() -> None:
    root = _repo_root()
    policy = initiative_dir(root, "scribe") / "marshal-policy.toml"
    text = policy.read_text(encoding="utf-8")
    tomllib.loads(text)
    assert policy_problems(text) == []


def test_the_verbs_and_flags_the_active_skill_names_are_the_live_apps() -> None:
    texts = _skill_texts(_active_package(_repo_root()))
    root = typer.main.get_command(app)
    assert _CLI_SPAN.search(texts["SKILL.md"]) and _CLI_SPAN.search(texts["references/full-cli-contracts.md"])
    problems = [f"{name}: {line}" for name, text in texts.items() for line in cli_text_problems(text, root)]
    assert not problems, "\n".join(problems)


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


def test_a_contract_named_at_the_v6_place_is_named(tmp_path: Path) -> None:
    root = _repo_root()
    expected = (initiative_dir(root, "scribe") / "contract.md").relative_to(root).as_posix()
    v6_path = f"_bmad-output/projects/x/{_PLANNING}/specs/spec-x/contract.md"
    v6 = f"`{v6_path}`"
    assert contract_problems(f"The contract is `{expected}`.", root) == []
    assert contract_problems(f"The contract is {v6}.", root) == [
        f"names a contract at {v6_path}, not at {expected}",
        f"does not name the contract at {expected}",
    ]
    assert contract_problems("No contract here.", root) == [f"does not name the contract at {expected}"]


def test_a_stale_line_is_named() -> None:
    planted = (
        "clean\n"
        f"see `_bmad-output/projects/x/{_PLANNING}/specs/contract.md`\n"
        "reads the installed manifests and bmad-help.csv\n"
        f"each directory of `{_HARNESS}/skills/` git lists\n"
    )
    assert stale_text_problems(planted) == [
        "line 2 names a v6 planning path",
        "line 3 names bmad-help.csv, which the v7 catalog no longer reads",
        "line 4 names a skill path under a harness folder",
    ]
    assert stale_text_problems("reads `skills-lock.json` and `.agents/skills/`\n") == []


_QUICK_START_ROWS = (
    "| `capture --type feedback\\|project\\|reference --text TEXT [--hub NAME] [--description RULE]`, or `--promote` | w |\n"
    "| `graph compile [--nightly]` | w |\n"
    "| `recall <query> [--semantic] [--scope SLUG] [--kind KIND]... [--mode planning\\|memory\\|code]` | w |\n"
    "| `index build\\|report\\|refresh [--target PATH]` | w |\n"
    "| `catalog bmad-estate [--write \\| --check]` | w |\n"
)


def test_the_verb_rows_of_the_quick_start_table_hold_no_problem_on_the_live_app() -> None:
    assert cli_text_problems(_QUICK_START_ROWS, typer.main.get_command(app)) == []


@pytest.mark.parametrize(
    ("old", "new", "named"),
    [
        ("[--hub NAME]", "[--topic NAME]", "--topic"),
        ("[--scope SLUG]", "[--project SLUG]", "--project"),
        ("graph compile", "graph build", "`graph build` is no verb"),
        ("index build\\|report\\|refresh", "index build\\|report\\|rebuild", "`index rebuild` is no verb"),
        ("catalog bmad-estate", "catalog estate", "`catalog estate` is no verb"),
        ("[--write \\| --check]", "[--write \\| --verify]", "--verify"),
    ],
    ids=[
        "renamed-hub-flag",
        "renamed-scope-flag",
        "renamed-group-verb",
        "renamed-alternative",
        "renamed-leaf",
        "renamed-flag",
    ],
)
def test_a_renamed_verb_or_flag_in_the_skill_text_is_named(old: str, new: str, named: str) -> None:
    assert old in _QUICK_START_ROWS
    problems = cli_text_problems(_QUICK_START_ROWS.replace(old, new), typer.main.get_command(app))
    assert len(problems) == 1 and named in problems[0], problems


def test_a_policy_line_under_a_harness_folder_is_named() -> None:
    planted = f'a = 1\n  "{_HARNESS}/skills/pyforge-scribe/0.1.3/pyforge-scribe/SKILL.md",\n  ".agents/skills/x/**",\n'
    assert policy_problems(planted) == [
        "marshal-policy.toml:2 names a skill path under a harness folder: name the real tree, .agents/skills/"
    ]


def test_a_brief_version_that_is_not_the_active_version_is_named() -> None:
    assert version_problems("name: x\nversion: 0.1.3\n", "0.1.4", {"version": "0.1.4"}) == [
        "the brief says version 0.1.3; active is 0.1.4"
    ]
    assert version_problems("version: 0.1.4\n", "0.1.4", {"version": "0.1.3"}) == [
        "metadata.json says version 0.1.3; active is 0.1.4"
    ]
    assert version_problems("version: 0.1.4\n", "0.1.4", {"version": "0.1.4"}) == []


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
