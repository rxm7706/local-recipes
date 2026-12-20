"""steward Story 164.8 (STEWRD-CAP-199): the execution branch's procedure is one how-to page.

``docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md`` states how a Story of the move to BMAD v7 is built,
reviewed, released and judged on ``bmad-v7-execution-2026-12-11``. This test fails when the page leaves out one of the
parts the Story lists, each looked for in its own section (so a ruling's label never stands in for the part it names),
when a section is missing, and when a command the page names to run is neither a pixi task in the environment it names
nor a script that exists.

Story 164.14 (STEWRD-CAP-199, as amended 2026-12-11) extends it for the wave: the page's parts for a
wave's branch, the worktree cut from it, the one pull request a wave lands as, who writes ``done`` and when, who
merges a wave and what the lead session's standing word reaches, and rulings (by) to (cd). The page quotes no ruling's
text as the operator's words beyond the picked labels and (by)'s own words, which ``ruling_quotes`` holds.

Story 164.15 (STEWRD-CAP-199, as amended 2026-12-12 for operator ruling (ce)) extends it for the group:
the page's parts for one station's related Stories of a wave, what a group shares (a worktree, a build session and a
review session), that the session which builds a group never reviews it, what each Story of a group keeps, the Story
of a group that leaves the wave, and that a Story may still be built alone; the two parts that held "own worktree" and
"by one session" hold them to a Story built alone or to a group; and ruling (ce).

The commands the page names to run are its fenced shell or console blocks (a leading ``$ `` prompt dropped) and its
inline ``pixi run …`` spans; of those, a ``pixi run`` names a task the named environment has (or a package's declared
entry point, ``pyforge``), and a path ending ``.py`` names a script. System tools (``git``, ``gh``) are not the
repository's commands and are not judged.

Stdlib only (``tomllib`` reads ``pixi.toml``), so it runs in ``pyforge-ci`` with the rest of ``tests/scripts``.
"""

from __future__ import annotations

import re
import shlex
import tomllib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
PAGE_REL = "docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md"
PAGE = REPO_ROOT / PAGE_REL

# The page's sections, in order, by heading. The planning-freeze section went when the move merged into `main` on
# 2026-12-18 and the freeze with it (DW-steward-165-9).
SECTIONS: tuple[str, ...] = (
    "The branch",
    "A wave of Stories",
    "Build one Story",
    "Who writes `done`",
    "Who merges a wave",
    "One bar",
    "Pushing while the full preflight is red",
    "The rulings behind this page",
)

# The rulings the page names by their picked labels, and (by) by the operator's own words.
BY_WORDS = "bmad-method 7.2.1 is available now - we should just upgrade to that"
RULING_LABELS: tuple[str, ...] = (
    "(m): 'Attended on the branch (Recommended)'",
    "(n): 'Through bmad-agent-po (Recommended)'",
    "(o): 'Freeze planning on main (Recommended)'",
    "(p): 'One bar (Recommended)'",
    "(q): 'Confirm (m), (o), (p) text (Recommended)'",
    "(r): 'Notice PR at branch open (Recommended)'",
    "(br): 'Allow existing-key moves (Recommended)'",
    "(bs): 'Allowlist entry (Recommended)'",
    "(bt): 'Merge on your word (Recommended)'",
    "(bu): 'Correct both (Recommended)'",
    "(bv): 'Name changed heading lines (Recommended)'",
    "(bx): 'Review + one re-review (Recommended)'",
    f'(by): "{BY_WORDS}"',
    "(bz): 'Wave PRs (Recommended)'",
    "(ca): 'Release all three (Recommended)'",
    "(cb): 'Release all 75 (Recommended)'",
    "(cc): 'Claude merges waves (Recommended)'",
    "(cd): 'Pre-approve, keep final gate (Recommended)'",
    "(ce): 'Group by station (Recommended)'",
)
# The other picked labels the page names (rulings (s), (t) and (bf)), which the page's parts do not require.
OTHER_LABELS: tuple[str, ...] = (
    "One PR on main first (Recommended)",
    "Ride the same PR (Recommended)",
    "Confirm all seven (Recommended)",
)

# Each part the Story lists: the section that states it and the patterns that section must hold.
REQUIRED_PARTS: dict[str, tuple[str, tuple[str, ...]]] = {
    "the branch's name": ("The branch", (r"bmad-v7-execution-2026-12-11",)),
    "the move's target": (
        "The branch",
        (r"bmad-method 7\.2\.1", r"operator ruling \(by\)"),
    ),
    "the wave's branch": (
        "A wave of Stories",
        (
            r"A wave is one branch",
            r"cut from `origin/bmad-v7-execution-2026-12-11`",
            r"operator ruling \(bz\)",
        ),
    ),
    "the order a wave builds in": (
        "A wave of Stories",
        (r"\*\*Deps\*\* are not met", r"does not start"),
    ),
    "what the wave's pull request carries": (
        "A wave of Stories",
        (
            r"one pull request into the execution branch",
            r"the releases, the builds and `done`",
            r"for each Story whose review passed",
        ),
    ),
    "the Story that leaves a wave": (
        "A wave of Stories",
        (r"whose review has not passed leaves the wave", r"joins a later one"),
    ),
    # Story 164.15 (operator ruling (ce)): the group of one station's related Stories.
    "a group is one station's related Stories of a wave": (
        "A wave of Stories",
        (
            r"A group is one station's related Stories of a wave",
            r"operator ruling \(ce\)",
        ),
    ),
    "what a group shares: a worktree, a build session and a review session": (
        "A wave of Stories",
        (
            r"A group shares one worktree, cut from the wave's branch,",
            r"one build session",
            r"one separate review session",
            r"built in sequence",
        ),
    ),
    "the session that builds a group never reviews it": (
        "A wave of Stories",
        (r"The session that builds a group never reviews it",),
    ),
    "what each Story of a group keeps": (
        "A wave of Stories",
        (
            r"Each Story of a group keeps",
            r"its own plan",
            r"its own commits",
            r"its own evidence",
            r"its own `done`",
        ),
    ),
    "the Story of a group that leaves the wave": (
        "A wave of Stories",
        (
            r"A Story of a group whose review has not passed leaves the wave",
            r"the group's other Stories join it",
        ),
    ),
    "a Story may still be built alone": (
        "A wave of Stories",
        (r"A Story may still be built alone, in its own worktree, by one session",),
    ),
    # Story 164.15: ruling (ce) holds "own worktree" to a Story built alone, and gives a group one worktree.
    "the worktree for a Story built alone, and for a group": (
        "Build one Story",
        (
            r"A Story built alone is built in its own worktree",
            r"a group is built in one worktree",
            r"cut from `origin/bmad-v7-execution-2026-12-11`",
        ),
    ),
    "the separate review session": ("Build one Story", (r"separate review session",)),
    # DW-steward-165-9: the retired freeze section held this pattern; the step that states it stays.
    "a Story's branch never merges main": ("Build one Story", (r"never merges `main`",)),
    "the review budget": (
        "Build one Story",
        (
            r"one full review and one re-review",
            r"deferred-work row",
            r"operator ruling \(bx\)",
        ),
    ),
    "the operator's release": ("Build one Story", (r"operator's release",)),
    "the releases of 2026-12-11": (
        "Build one Story",
        (
            r"the 77 Stories before the cutover",
            r"operator rulings \(ca\) and \(cb\)",
            r"Story 74\.6",
            r"the 20 Stories that follow the cutover",
            r"never flips a `blocked` key",
            r"counted 75",
            r"ruling \(av\)",
            r"74 moved beyond wave 1's three",
        ),
    ),
    "the worktree cut from the wave's branch, by one session or one build session": (
        "Build one Story",
        (
            r"its own worktree, cut from the wave's branch, never from `main`, by one session",
            r"one worktree, cut from the wave's branch, by one build session",
        ),
    ),
    "a group's review is one full review and one re-review": (
        "Build one Story",
        (
            r"a group's review is one full review and one re-review of the fixes",
            r"under operator ruling \(bx\)",
        ),
    ),
    # Story 164.9's And: the page says both.
    "the Skills CLI on a committed tree": (
        "Build one Story",
        (r"Skills CLI", r"only in a worktree whose tree is committed"),
    ),
    "a checkout without symbolic links": (
        "Build one Story",
        (r"without symbolic links is out of scope",),
    ),
    # Story 164.3 converted the planning tree and closed the ledger route; the page keeps one sentence of that route's
    # history (the lead wrote the key through the isolated Tier-3 feed and the sync), and no longer documents its steps
    # (the epic row, the link test, the REPAIRED pass) or the link where the done folder went (green-fix final pass, 2026-12-17).
    "who writes done before Story 164.3": (
        "Who writes `done`",
        (
            r"the lead wrote the key",
            r"isolated Tier-3 feed",
            r"sprint-ledger-sync",
            r"archive-v6/",
        ),
    ),
    "who writes done after Story 164.3": (
        "Who writes `done`",
        (r"tickets\.py mark <ref> done",),
    ),
    "who writes done, and when, in a wave": (
        "Who writes `done`",
        (
            r"only after that Story's separate review passes",
            r"before the wave's pull request merges",
        ),
    ),
    "who merges a wave, and on which three conditions": (
        "Who merges a wave",
        (
            r"The lead session merges a wave's pull request into the execution branch",
            r"`gh pr merge --merge`",
            r"every Story's separate review passed",
            r"its station suites are green",
            r"CI has completed",
            r"operator ruling \(cc\)",
        ),
    ),
    "nothing merges into main on the standing word": (
        "Who merges a wave",
        (
            r"for the execution branch alone",
            r"no pull request into `main` merges on it",
            r"the one execution pull request into `main` stays the operator's",
        ),
    ),
    "what the standing word reaches": (
        "Who merges a wave",
        (
            r"operator ruling \(cd\)",
            r"`SPEC\.md` of the move",
            r"each render's diff in the wave's report",
            r"upstream v7\.2's default",
            r"the lead session's, made under \(cd\)",
            r"never as the operator's words",
            r"wave's contents and order",
            r"decides deferrals",
            r"team-memory capture into `main` when its checks are green",
        ),
    ),
    "what the standing word does not reach": (
        "Who merges a wave",
        (
            r"does not reach the execution pull request into `main`",
            r"a tag, a repository setting",
            r"a feedstock, staged-recipes or upstream pull request",
            r"an upload to a channel",
            r"a command the session hook denies",
            r"a secret",
            r"team-memory archives of scribe's Story 44\.9",
        ),
    ),
    "the tickets.py mark rule": (
        "Who writes `done`",
        (r"tickets\.py mark <ref> ready-for-dev",),
    ),
    "the bmad-agent-po rule": ("Who writes `done`", (r"only through `bmad-agent-po`",)),
    "the bar": (
        "One bar",
        (r"[Oo]ne bar", r"PYFORGE_PREFLIGHT_SCOPE=full", r"Story 165\.9"),
    ),
    "what a push runs": (
        "Pushing while the full preflight is red",
        (
            r"`touched`",
            r"diff from `origin/main`",
            r"PYFORGE_PREFLIGHT_SKIP=1",
            r"PYFORGE_PREFLIGHT_SKIP_REASON",
            r"Story 165\.11",
            # The hook's execution-branch cases went when the move merged (DW-steward-165-9-2); the page says so.
            r"Until the move merged into `main` on 2026-12-18 \(`abee5b826d`",
            r"Since the merge the hook has no case for the execution branch",
        ),
    ),
    # CAP-199's success: the page's test fails on a page that leaves out one of rulings (m) to (r) of 2026-12-06 and
    # 2026-12-07, and Story 164.8's amended Then adds (br) to (bv) and (bx) of 2026-12-11; Story 164.14's adds (by) to
    # (cd) of that day; Story 164.15's adds (ce) of 2026-12-12. The page names each by its picked label ((by) by the
    # operator's own words), and quotes nothing else as the operator's words.
    "rulings (m) to (r), (br) to (bv), (bx) and (by) to (ce)": (
        "The rulings behind this page",
        tuple(re.escape(label) for label in RULING_LABELS),
    ),
}

_FENCE = re.compile(r"^\s*(`{3,}|~{3,})\s*([\w+-]*)")
_SHELL_FENCES = {"", "bash", "sh", "shell", "console", "zsh", "shell-session"}
_SECTION = re.compile(r"^## (.+)$", re.MULTILINE)
_INLINE_PIXI = re.compile(r"`(pixi run [^`]+)`")
_ENV_ASSIGNMENT = re.compile(r"^[A-Z_][A-Z0-9_]*=")
_PIXI_FLAGS_WITH_VALUE = {"-e", "--environment", "--manifest-path"}
_PIXI_FLAGS = {
    "--frozen",
    "--locked",
    "--no-install",
    "-q",
    "--quiet",
    "-v",
    "--verbose",
}


def sections(text: str) -> dict[str, str]:
    """Each ``## `` section's body, by its heading."""
    heads = list(_SECTION.finditer(text))
    return {
        head.group(1).strip(): text[head.end() : nxt.start() if nxt else len(text)]
        for head, nxt in zip(heads, [*heads[1:], None], strict=True)
    }


def missing_parts(text: str) -> list[str]:
    body = sections(text)
    return [
        part
        for part, (section, patterns) in REQUIRED_PARTS.items()
        if not all(re.search(p, body.get(section, "")) for p in patterns)
    ]


def without_section(text: str, heading: str) -> str:
    """The page with one ``## `` section, heading and body, cut out."""
    body = sections(text)[heading]
    return text.replace(f"## {heading}{body}", "", 1)


_PICKED_LABEL = re.compile(r"'([^'\n]*\(Recommended\))'")
_DOUBLE_QUOTED = re.compile(r'"([^"\n]+)"')


def ruling_quotes(text: str) -> list[str]:
    """Each quoted span of the page that quotes a ruling beyond its picked label or (by)'s own words.

    A single-quoted span that ends ``(Recommended)`` is a picked label, and must be one the page's rulings name; a
    double-quoted span is the operator's own words, and must be (by)'s.
    """
    labels = {
        match.group(1)
        for label in RULING_LABELS
        for match in _PICKED_LABEL.finditer(label)
    } | set(OTHER_LABELS)
    return [
        *(f"'{span}'" for span in _PICKED_LABEL.findall(text) if span not in labels),
        *(f'"{span}"' for span in _DOUBLE_QUOTED.findall(text) if span != BY_WORDS),
    ]


def _console_scripts(root: Path) -> dict[str, set[str]]:
    """Each entry point the estate's packages declare (``pyforge`` among them), with the package folders declaring it."""
    names: dict[str, set[str]] = {}
    for pyproject in (root / "src").glob("**/pyproject.toml"):
        if "node_modules" in pyproject.parts:
            continue
        scripts = (
            tomllib.loads(pyproject.read_text(encoding="utf-8"))
            .get("project", {})
            .get("scripts", {})
        )
        for name in scripts:
            names.setdefault(name, set()).add(
                pyproject.parent.relative_to(root).as_posix()
            )
    return names


def _environment_packages(root: Path) -> dict[str, set[str]]:
    """Each environment's package folders: the ``path`` dependencies its features declare."""
    data = tomllib.loads((root / "pixi.toml").read_text(encoding="utf-8"))
    by_feature: dict[str, set[str]] = {}
    for feature, table in data.get("feature", {}).items():
        for kind in ("dependencies", "pypi-dependencies"):
            for spec in (table.get(kind) or {}).values():
                if isinstance(spec, dict) and "path" in spec:
                    by_feature.setdefault(feature, set()).add(spec["path"].rstrip("/"))
    _, envs = _pixi_tables(root)
    return {
        env: set().union(*(by_feature.get(f, set()) for f in features))
        for env, features in envs.items()
    }


def _pixi_tables(root: Path) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    """Each task's features (``default`` for the top-level table), and each environment's features."""
    data = tomllib.loads((root / "pixi.toml").read_text(encoding="utf-8"))
    tasks: dict[str, set[str]] = {}
    for name in data.get("tasks", {}):
        tasks.setdefault(name, set()).add("default")
    for feature, table in data.get("feature", {}).items():
        for name in table.get("tasks", {}):
            tasks.setdefault(name, set()).add(feature)
    envs: dict[str, set[str]] = {}
    for name, spec in data.get("environments", {}).items():
        if isinstance(spec, list):
            spec = {"features": spec}
        envs[name] = set(spec.get("features", [])) | (
            set() if spec.get("no-default-feature") else {"default"}
        )
    envs.setdefault("default", {"default"})
    return tasks, envs


def command_lines(text: str) -> list[str]:
    """The lines of the page's shell or console fences (``` or ~~~, any indent), then its inline ``pixi run`` spans."""
    lines: list[str] = []
    opener: str | None = None
    shell = False
    for line in text.splitlines():
        fence = _FENCE.match(line)
        if opener is None:
            if fence is not None:
                opener, shell = fence.group(1), fence.group(2) in _SHELL_FENCES
        elif (
            fence is not None
            and fence.group(1)[0] == opener[0]
            and len(fence.group(1)) >= len(opener)
            and not fence.group(2)
        ):
            opener = None
        elif shell:
            lines.append(line.strip().removeprefix("$ "))
    lines += _INLINE_PIXI.findall(text)
    return [line for line in lines if line and not line.startswith("#")]


def unknown_commands(text: str, root: Path = REPO_ROOT) -> list[str]:
    tasks, envs = _pixi_tables(root)
    scripts = _console_scripts(root)
    packages = _environment_packages(root)
    problems: list[str] = []
    for line in command_lines(text):
        for segment in re.split(r"&&|\|\||;", line):
            try:
                words = shlex.split(segment)
            except ValueError:
                problems.append(f"{segment.strip()}: cannot be split")
                continue
            while words and _ENV_ASSIGNMENT.match(words[0]):
                words.pop(0)
            if not words:
                continue
            if words[:2] == ["pixi", "run"]:
                rest = words[2:]
                env = "default"
                while rest and rest[0].startswith("-"):
                    flag = rest.pop(0)
                    if flag in _PIXI_FLAGS_WITH_VALUE and rest:
                        value = rest.pop(0)
                        if flag in {"-e", "--environment"}:
                            env = value
                            if value not in envs:
                                problems.append(
                                    f"{segment.strip()}: no pixi environment {value!r}"
                                )
                    elif flag not in _PIXI_FLAGS:
                        problems.append(
                            f"{segment.strip()}: unknown pixi flag {flag!r}"
                        )
                if not rest:
                    problems.append(f"{segment.strip()}: names no task")
                elif rest[0] in {"python", "python3"}:
                    pass
                elif rest[0] in scripts:
                    if env in packages and not scripts[rest[0]] & packages[env]:
                        problems.append(
                            f"{segment.strip()}: {rest[0]!r} is not installed in environment {env!r}"
                        )
                elif rest[0] not in tasks:
                    problems.append(f"{segment.strip()}: no pixi task {rest[0]!r}")
                elif env in envs and not tasks[rest[0]] & envs[env]:
                    problems.append(
                        f"{segment.strip()}: task {rest[0]!r} is not in environment {env!r}"
                    )
                words = rest
            for word in words:
                if word.endswith(".py") and not (root / word).is_file():
                    problems.append(f"{segment.strip()}: no script {word!r}")
    return problems


def test_the_page_exists_with_its_frontmatter() -> None:
    text = PAGE.read_text(encoding="utf-8")
    assert text.startswith("---\nsources:\n"), (
        "the page opens with its sources: frontmatter"
    )
    assert re.search(r"^verified: \d{4}-\d{2}-\d{2}$", text, re.MULTILINE)


def test_the_page_states_every_part_of_the_procedure() -> None:
    assert missing_parts(PAGE.read_text(encoding="utf-8")) == []


def test_the_page_has_its_sections_in_order() -> None:
    assert tuple(sections(PAGE.read_text(encoding="utf-8"))) == SECTIONS


def test_the_page_no_longer_states_a_pull_request_for_each_story() -> None:
    # Story 164.14 replaces the per-Story pull request and the `done` written after its merge with a wave's one
    # pull request, and `done` written in it before it merges.
    text = PAGE.read_text(encoding="utf-8")
    for old in (
        r"operator's release has merged it",
        r"only on the operator's release of that Story",
    ):
        assert re.search(old, text) is None, old


def test_the_page_no_longer_gives_every_story_its_own_worktree() -> None:
    # Story 164.15 (operator ruling (ce)): a Story built alone has its own worktree and one session, and a group has
    # one worktree and one build session, so no sentence of the page may hold "own worktree" and "by one session" to
    # every Story, as Story 164.14's three did.
    text = PAGE.read_text(encoding="utf-8")
    for old in (
        r"Each Story of the wave is built in its own worktree",
        r"Each Story of a wave is built in its own worktree",
        r"each in its own worktree, by one session",
    ):
        assert re.search(old, text) is None, old


def test_the_page_quotes_no_ruling_text_beyond_the_labels_and_by() -> None:
    assert ruling_quotes(PAGE.read_text(encoding="utf-8")) == []


@pytest.mark.parametrize(
    "planted",
    [
        "The operator ruled 'One PR per wave of several Stories (Recommended)'.\n",
        'The operator said "Claude merges a wave PR into the execution branch".\n',
        "The operator ruled 'Wave PRs (Recommended) and more (Recommended)'.\n",
    ],
)
def test_a_page_quoting_a_ruling_beyond_its_label_fails(planted: str) -> None:
    text = PAGE.read_text(encoding="utf-8") + "\n" + planted
    assert ruling_quotes(text) != []


@pytest.mark.parametrize("part", list(REQUIRED_PARTS))
def test_a_part_moved_out_of_its_section_fails(part: str) -> None:
    # The part's words are cut from the section that must state them and set down in another section, so the page
    # still holds them: only a search scoped to the part's own section names the part missing.
    text = PAGE.read_text(encoding="utf-8")
    section, patterns = REQUIRED_PARTS[part]
    body = sections(text)[section]
    moved: list[str] = []
    cut = body
    for pattern in patterns:
        moved += [match.group(0) for match in re.finditer(pattern, cut)]
        cut = re.sub(pattern, "", cut)
    other = SECTIONS[0] if section != SECTIONS[0] else SECTIONS[1]
    text = text.replace(body, cut, 1)
    other_body = sections(text)[other]
    text = text.replace(other_body, other_body + "\n" + " ".join(moved) + "\n", 1)

    assert all(re.search(pattern, text) for pattern in patterns)
    assert part in missing_parts(text)


@pytest.mark.parametrize("heading", SECTIONS)
def test_a_page_without_one_of_its_sections_names_that_section_s_parts(
    heading: str,
) -> None:
    text = without_section(PAGE.read_text(encoding="utf-8"), heading)
    own = {part for part, (section, _) in REQUIRED_PARTS.items() if section == heading}

    assert f"## {heading}" not in text
    assert own, f"no part is stated in {heading!r}"
    assert own <= set(missing_parts(text))


def test_every_command_the_page_names_exists() -> None:
    text = PAGE.read_text(encoding="utf-8")
    assert command_lines(text), "the page names at least one command"
    assert unknown_commands(text) == []


@pytest.mark.parametrize(
    "bad",
    [
        "```bash\npixi run -e pyforge-guild no-such-task-164-8\n```\n",
        "```bash\npixi run -e no-such-env v6-planning-path-check\n```\n",
        "```bash\npython scripts/no_such_script_164_8.py\n```\n",
        "Run `pixi run --frozen -e pyforge-guild no-such-task-164-8` first.\n",
        "```bash\npixi run -e pyforge-ci v6-planning-path-check\n```\n",
        "```console\n$ pixi run -e pyforge-guild no-such-task-164-8\n```\n",
        "   ```bash\n   python scripts/no_such_script_164_8.py\n   ```\n",
        "```text\nnot a command\n```\n\nProse.\n\n```bash\npixi run -e pyforge-guild no-such-task-164-8\n```\n",
        "~~~bash\npixi run -e pyforge-guild no-such-task-164-8\n~~~\n",
        "```bash\npixi run -e pyforge-ci pyforge steward workspace start x\n```\n",
        "1. A step:\n\n    ```bash\n    pixi run -e pyforge-guild no-such-task-164-8\n    ```\n",
        "```zsh\npixi run -e pyforge-guild no-such-task-164-8\n```\n",
        "```shell-session\n$ pixi run -e pyforge-guild no-such-task-164-8\n```\n",
    ],
)
def test_a_page_naming_a_command_that_does_not_exist_fails(bad: str) -> None:
    assert unknown_commands(PAGE.read_text(encoding="utf-8") + "\n" + bad) != []


def test_the_planning_freeze_check_is_retired_with_its_page_section() -> None:
    # DW-steward-165-9: the freeze the move's merge ended took its check, its test, its pixi task and its page section.
    text = PAGE.read_text(encoding="utf-8")
    assert "## Planning is frozen on `main`" not in text
    for gone in ("planning-freeze-check", "planning_freeze_check"):
        assert gone not in text, gone
    assert not (REPO_ROOT / "scripts" / "planning_freeze_check.py").exists()
    assert not (REPO_ROOT / "tests" / "scripts" / "test_planning_freeze_check.py").exists()
    tasks, _ = _pixi_tables(REPO_ROOT)
    assert "planning-freeze-check" not in tasks


def test_the_page_has_its_row_in_the_docs_map() -> None:
    rows = (REPO_ROOT / "docs" / "map.yaml").read_text(encoding="utf-8")
    assert "  - path: how-to/build-a-story-on-the-bmad-v7-execution-branch.md\n" in rows
