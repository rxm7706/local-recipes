"""Stories 122.3, 122.4 and 136.2 (spec-pyforge-steward:CAP-179): steward's help, output, comments, docstrings and
three package-data files cite today's capability ids.

The Specs steward absorbed on 2026-09-17 kept their own numbering in steward's strings: `steward --help` named pin
fan-out and prove-landed by the core-upgrade Spec's ids four and five, which ``SPEC.md`` now calls
``spec-pyforge-steward CAP-12`` and ``spec-pyforge-steward CAP-13``, and report, journal and PR-body strings did the
same, so a reader who looked an id up landed on another capability (today's ``spec-pyforge-steward CAP-4`` is the
budget duty, not pin fan-out). Help and output are public contract (CAP-179). This module holds every capability id in
steward's non-docstring string constants to today's ids, and fails, naming the module, the line and the id, when:

* a bare ``CAP-n`` (or one qualified with ``spec-pyforge-steward``) is not an id ``SPEC.md`` defines, or is not in
  the citing module's allowed set: the capabilities whose ``oracle-map.md`` row names that module among its source
  modules (Story 123.1, spec-pyforge-steward:CAP-181);
* a qualified id names no live Spec: ``spec-<x>:CAP-n`` (or ``spec-<x> CAP-n``) needs a ``spec-<x>/SPEC.md`` outside
  ``archive/``, and ``<prefix>:CAP-n`` needs a prefix ``CHAIN-STANDARD.md`` § 0 lists or one a live Spec declares
  for its own ids (``cite this Spec's ids as `fnd:CAP-N```);
* a ``_HELP`` string in ``cli.py`` cites a capability that no ``contract.md`` row of that duty carries;
* a line changed on the branch (``origin/main...HEAD`` plus the working tree, under the steward package) re-keys an
  id other than by the Spec's provenance map: a re-key from ``CAP-old`` to ``CAP-new`` is valid only when the
  id map's provenance of ``CAP-new`` reads ``spec-<absorbed> CAP-old`` and that absorbed Spec is in the module's
  family list (``MODULE_FAMILIES``). This catches a re-key inside one family that picks the wrong sibling
  (``spec-pyforge-steward CAP-12`` for ``spec-pyforge-steward CAP-13``), which the allowed set alone does not. A
  re-key line is one whose text, with every capability and architecture citation masked, is unchanged; it skips
  loudly when ``origin/main`` is not in the checkout. Four rewrites keep a line's meaning and are not re-keys: a bare
  id qualified, same number, with the Spec it always named (the atomic write's bare id becomes
  ``spec-pyforge-core CAP-2``); a run of adjacent ids that all re-key to one of today's ids, written once (an
  absorbed id beside its new id, ``spec-<absorbed> CAP-old / spec-pyforge-steward CAP-new``, becomes
  ``spec-pyforge-steward CAP-new``); a form of before the move written as the prefixed id
  ``docs/foundry/capability-id-map.yaml`` gives it (``pyforge-atlas:CAP-1`` or ``fnd:CAP-9`` becomes ``ATLAS-CAP-1`` or
  ``CUTOVR-CAP-9``; the map's ``cited_as``, ``ledger`` and ``dated_forms`` are the pairs, and a form it writes as one
  id and a line that writes it as another is a finding; a line may list the renamed ids sorted, the order the
  prefixed ids sort in, where the forms of before were not, and in no other order); and a line that only gained or
  only lost its citations (a citation turned into prose, a reworded docstring), which moves no id to another. A
  qualifier the map holds no Spec for, written as a prefix its table lacks (a fixture's own ``pyforge-demo:CAP-1`` and
  ``DEMO-CAP-1``), names no capability to re-key. Story 165.13 rewrote thousands of steward lines, so two lines pair
  only when they are the same line: their text with every citation masked is unchanged, or, in a run of rewritten
  lines that keeps its line count, at least ``SAME_LINE`` alike; a wholly rewritten line is no re-key of every id the
  line it replaced held.

Story 122.4 adds the comment and docstring domain: every comment (read with ``tokenize``) and every docstring (read
with ``ast``) of every ``.py`` under the package's ``src`` and ``tests``. There a bare ``CAP-n`` is the module's own
capability: one ``SPEC.md`` defines and the module's allowed set holds (for a source module its oracle-map source
modules, as above; for a test module the capabilities whose oracle-map row names it under *Tests*). A comment that
cites another capability qualifies it, ``spec-pyforge-steward CAP-n``, which needs only to be defined; a range's end
takes its start's qualifier (``spec-pyforge-steward CAP-9..CAP-13``). Qualified ids of other Specs and prefixes are
held as in string constants.

Story 136.2 adds three package-data files (``DATA_FILE_CAPABILITIES``): the ledger-query schema, the measure catalog
config and the estate catalog declaration, which cited the absorbed Specs' ids. Each line of each file is read as
text: a steward id must be one ``SPEC.md`` defines, another Spec's id must resolve as above (an absorbed Spec is not
live, so citing one again is a finding), and the file must cite its own capability qualified with steward's Spec.

Story 165.13 (STEWRD-CAP-195) reads the prefixed form beside the earlier ones: the move writes each live citation as
its Spec's prefix and number (``STEWRD-CAP-12``, ``MARSHL-CAP-12``), the prefix table of
``docs/foundry/capability-id-map.yaml`` saying which Spec a prefix names. A steward id so written is qualified (it
needs only to be defined, by a requirement line of steward's initiative ticket); another Spec's id must be a row of the
map; a prefix the table lacks is a finding. A short qualifier the table lists (``fnd:``, ``daf:``) is declared, as the
map is now the one place a qualifier is given. A file the citation list ``scripts/cap_citation_files.toml`` keeps
whole quotes the forms as its subject (the fold's tests plant them) and is not read for comments and docstrings.

The ``fires`` tests plant one fault each and prove the checker names it. The module reads ``SPEC.md``,
``contract.md``, ``oracle-map.md``, ``CHAIN-STANDARD.md`` and the live Specs, so it is a live-tree test; the repository
root is found inside a function, never at import.
"""

from __future__ import annotations

import ast
import difflib
import fnmatch
import functools
import io
import re
import subprocess
import tokenize
from dataclasses import dataclass, field
from pathlib import Path

import pytest
from pyforge.core import planning_store

pytestmark = pytest.mark.live_tree

STEWARD_PACKAGE = "src/shared/packages/pyforge-steward"
SOURCE_ROOT = f"{STEWARD_PACKAGE}/src/pyforge/steward"
STEWARD_SPEC = "spec-pyforge-steward"
# Story 165.5: the steward Spec's companions sit where the fold (Story 164.4) left them, in the initiative's
# ``pyforge-steward/`` folder; its ``SPEC.md`` is archived there byte for byte. Story 165.13: the capabilities steward
# defines are the requirement lines of its initiative ticket (``STEWARD_TICKET``). Steward Story 165.9: the
# provenance arrows, which no requirement line carries, are the ``provenance`` of each steward row of the id map
# (``ID_MAP``), no longer read from the archived copy.
_STEWARD_INITIATIVE = planning_store.initiative_dir(Path(), "steward").as_posix()
STEWARD_SPEC_DIR = f"{_STEWARD_INITIATIVE}/pyforge-steward"
STEWARD_TICKET = f"{_STEWARD_INITIATIVE}/{Path(_STEWARD_INITIATIVE).name}.md"
#: The tracked list of which files cite a capability as live text (Story 165.13); a file it keeps whole is not read.
CITATION_LIST = "scripts/cap_citation_files.toml"
CHAIN_STANDARD = f"{planning_store.initiative_dir(Path(), 'guild').as_posix()}/one-chain-per-station/CHAIN-STANDARD.md"
#: Where a live Spec's ``SPEC.md`` sits: since the fold, each Spec lives on in its initiative and its ``SPEC.md`` is
#: archived there byte for byte (``archive-v6/specs/``); a Spec under a v6 ``archive/`` folder is not live.
LIVE_SPEC_GLOBS: tuple[str, ...] = (
    f"{planning_store.store_root(Path()).as_posix()}/tickets/*/archive-v6/specs/spec-*/SPEC.md",
)
ORIGIN_MAIN = "refs/remotes/origin/main"
#: How alike two rewritten lines must be, citations masked (``difflib`` ratio), to be read as one line changed and
#: not as one line replaced by another. On the branch, the closest wholesale rewrite that held ids on both sides
#: scores 0.69 and the least alike same-line pair 0.76, so 0.75 sits between them with a margin of 0.01 on the
#: upper side (``test_a_rewritten_line_is_not_read_as_a_rekey_of_the_ids_it_held`` plants both).
SAME_LINE = 0.75

#: Module glob (relative to the steward package root) -> the absorbed Specs whose ids that module's lines may be
#: re-keyed from. A re-key in a module no glob matches, or from a Spec its list lacks, is a finding.
MODULE_FAMILIES: dict[str, tuple[str, ...]] = {
    "src/pyforge/steward/cli.py": (
        "spec-bmad-method-core-upgrade",
        "spec-bmad-suite-channel-product",
        "spec-secure-live-dashboards",
        "spec-bmad-suite-install-class-wiring",
        "spec-intelligence-hub",
        "spec-scratch-worktree-lifecycle",
        "spec-vocabulary-one-name-one-job",
    ),
    "src/pyforge/steward/upgrade.py": ("spec-bmad-method-core-upgrade", "spec-bmad-suite-channel-product"),
    "src/pyforge/steward/suite.py": ("spec-bmad-suite-channel-product", "spec-bmad-suite-install-class-wiring"),
    "src/pyforge/steward/suite_advance.py": ("spec-bmad-suite-channel-product",),
    "src/pyforge/steward/deploy.py": ("spec-secure-live-dashboards",),
    "src/pyforge/steward/dashboard/*.py": ("spec-secure-live-dashboards",),
    "src/pyforge/steward/dashboard/models.py": ("spec-work-passports-dated-extracts",),
    "src/pyforge/steward/dashboard/views_htmx.py": (
        "spec-work-passports-dated-extracts",
        "spec-sprint-ledger-query-module",
    ),
    "src/pyforge/steward/fresh_clone.py": ("spec-bmad-suite-install-class-wiring",),
    "src/pyforge/steward/provision.py": (
        "spec-bmad-suite-channel-product",
        "spec-bmad-suite-install-class-wiring",
        "spec-bmad-suite-lifecycle",
    ),
    "src/pyforge/steward/corridor.py": ("spec-work-passports-dated-extracts",),
    "src/pyforge/steward/glass.py": ("spec-work-passports-dated-extracts",),
    "src/pyforge/steward/passport.py": ("spec-work-passports-dated-extracts",),
    "src/pyforge/steward/quarantine.py": ("spec-work-passports-dated-extracts",),
    "src/pyforge/steward/catalog.py": ("spec-self-hosted-bmad-marketplace",),
    "src/pyforge/steward/frames.py": ("spec-intelligence-hub",),
    "src/pyforge/steward/guards.py": ("spec-intelligence-hub",),
    "src/pyforge/steward/track.py": ("spec-intelligence-hub",),
    "src/pyforge/steward/measures.py": ("spec-build-league-scorecard",),
    "src/pyforge/steward/sprint_ledger_query.py": ("spec-sprint-ledger-query-module",),
    "src/pyforge/steward/sync.py": ("spec-jira-github-projects-sync",),
    "src/pyforge/steward/workspace.py": ("spec-scratch-worktree-lifecycle", "spec-multi-repo-workspaces"),
    "src/pyforge/steward/data/bmad_core_releases/*.yaml": ("spec-bmad-method-core-upgrade",),
    "src/pyforge/steward/data/track.schema.json": ("spec-intelligence-hub",),
    "src/pyforge/steward/data/sprint-ledger-query.schema.json": ("spec-sprint-ledger-query-module",),
    "measures/measures.yaml": ("spec-build-league-scorecard",),
    "catalog/catalog.yaml": ("spec-self-hosted-bmad-marketplace",),
    "tests/unit/test_upgrade_*.py": ("spec-bmad-method-core-upgrade",),
    "tests/unit/test_upgrade_native_path_spot_checks.py": ("spec-bmad-suite-channel-product",),
    "tests/unit/test_fresh_clone_*.py": ("spec-bmad-suite-install-class-wiring",),
    "tests/unit/test_provision_install_class_playbook.py": ("spec-bmad-suite-install-class-wiring",),
    "tests/unit/test_provision_list_modules.py": ("spec-bmad-suite-channel-product",),
    "tests/unit/test_suite_wired_class_predicates.py": ("spec-bmad-suite-install-class-wiring",),
    "tests/unit/test_suite_advance.py": ("spec-bmad-suite-channel-product",),
    "tests/unit/test_suite_pipeline_truth.py": ("spec-bmad-suite-channel-product",),
    "tests/unit/test_dashboard_*.py": ("spec-secure-live-dashboards",),
    "tests/unit/test_deploy_perimeter.py": ("spec-secure-live-dashboards",),
    "tests/unit/test_deploy_static.py": ("spec-secure-live-dashboards",),
    "tests/meta/test_invariants.py": ("spec-secure-live-dashboards",),
    "tests/meta/test_adoption_register.py": ("spec-bmad-suite-lifecycle",),
    "tests/meta/test_release_cadence_runbook.py": ("spec-bmad-suite-lifecycle",),
    "tests/unit/test_catalog.py": ("spec-self-hosted-bmad-marketplace",),
    "tests/unit/test_guards.py": ("spec-intelligence-hub",),
    "tests/unit/test_track.py": ("spec-intelligence-hub",),
    "tests/unit/test_quarantine.py": ("spec-work-passports-dated-extracts",),
    "tests/unit/test_sprint_ledger_query.py": ("spec-sprint-ledger-query-module",),
    "tests/unit/test_sync_reconcile_propagation.py": ("spec-jira-github-projects-sync",),
    "tests/unit/test_workspace.py": ("spec-scratch-worktree-lifecycle",),
}

#: Package-data file (relative to the steward package root) -> the capability it realizes, which it cites qualified
#: with steward's Spec (Story 136.2). Each cited an absorbed Spec's id until then.
DATA_FILE_CAPABILITIES: dict[str, int] = {
    "src/pyforge/steward/data/sprint-ledger-query.schema.json": 148,
    "measures/measures.yaml": 45,
    "catalog/catalog.yaml": 117,
}

#: One capability citation: ``CAP-n``, ``CAP-n/m/k``, ``spec-<x>:CAP-n``, ``spec-<x> CAP-n``, ``<prefix>:CAP-n`` (a
#: short prefix, ``fnd``, or a Spec's slug, ``pyforge-atlas``) or the prefixed ``<PREFIX>-CAP-n`` (Story 165.13);
#: an open question's ``OQ-CAP-66-1`` carries a further number and is none.
_CITATION = re.compile(
    r"(?<![\w-])(?:(?P<spec>spec-[a-z0-9]+(?:-[a-z0-9]+)*)[: ]|(?P<prefix>[a-z]+(?:-[a-z0-9]+)*):"
    r"|(?P<pid>[A-Z][A-Z0-9]{0,5})-)?"
    r"CAP-(?P<number>\d+)(?P<more>(?:/\d+)+)?(?!\d|-\d)"
)
#: An architecture-decision citation, masked with the capability ones when a changed line is matched to its old text.
_AD_CITATION = re.compile(r"(?<![\w-])(?:[a-z]+:)?AD-\d+(?!\d)")
_REQUIREMENT = re.compile(r"^- (?P<pid>[A-Z][A-Z0-9]{0,5})-CAP-(?P<number>\d+):", re.MULTILINE)
_PROVENANCE = re.compile(r"^(spec-[a-z0-9-]+) CAP-(\d+)(?!\d)")
_DECLARED_ALIAS = re.compile(r"ids as `?([a-z]+):CAP-")
_CONTRACT_ID = re.compile(r"(?<![\w-])(?:(spec-[a-z0-9-]+):)?CAP-(\d+)(?!\d)")
_TICK = re.compile(r"`([^`]+)`")
_HEADING = re.compile(r"^## (.+?)\s*$")
_SEPARATOR_CELL = re.compile(r"^:?-+:?$")
_HUNK = re.compile(r"^@@ ")


# --------------------------------------------------------------------------- where things are


#: The fold's capability id map: each prefix with the Spec it names (Story 164.4).
ID_MAP = "docs/foundry/capability-id-map.yaml"
_PREFIXED_ID = re.compile(r"(?:(spec-[a-z0-9-]+):)?([A-Z]+)-CAP-(\d+)(?!\d)")


def _unprefixed(text: str) -> str:
    """Companion text with the fold's prefixed ids read back as the ids the code cites until Story 165.13: steward's
    ``STEWRD-CAP-n`` as ``CAP-n``, another Spec's ``spec-x:PREFIX-CAP-n`` or bare ``PREFIX-CAP-n`` as
    ``spec-x:CAP-n`` (Story 165.5)."""
    import yaml

    prefixes = yaml.safe_load((_repo_root() / ID_MAP).read_text(encoding="utf-8"))["prefixes"]
    spec_of = {str(p["prefix"]): f"spec-{p['spec']}" for p in prefixes}

    def one(match: re.Match[str]) -> str:
        spec = match.group(1) or spec_of.get(match.group(2))
        if spec is None:
            return match.group(0)
        return f"CAP-{match.group(3)}" if spec == "spec-pyforge-steward" else f"{spec}:CAP-{match.group(3)}"

    return _PREFIXED_ID.sub(one, text)


@functools.cache
def _repo_root() -> Path:
    """The checkout this test reads, resolved inside a function and never at import (the live-tree split rule)."""
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / SOURCE_ROOT).is_dir():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside the steward package)")


def _read(rel: str) -> str:
    return (_repo_root() / rel).read_text(encoding="utf-8")


# --------------------------------------------------------------------------- reading a citation


@dataclass(frozen=True)
class Citation:
    """One capability id as written: its qualifier (a Spec name or a prefix, or neither) and its number."""

    spec: str | None
    prefix: str | None
    number: int
    pid: str | None = None  # the prefix of a prefixed id (``STEWRD`` of ``STEWRD-CAP-12``)

    @property
    def steward(self) -> bool:
        """A bare id, or one qualified with steward's own Spec or written with its prefix, is a steward capability."""
        if self.pid is not None:
            return self.spec == STEWARD_SPEC
        return self.prefix is None and self.spec in (None, STEWARD_SPEC)

    def text(self) -> str:
        if self.pid:
            return f"{self.pid}-CAP-{self.number}"
        if self.spec:
            return f"{self.spec} CAP-{self.number}"
        if self.prefix:
            return f"{self.prefix}:CAP-{self.number}"
        return f"CAP-{self.number}"


@functools.cache
def _id_map() -> dict:
    import yaml

    return yaml.safe_load((_repo_root() / ID_MAP).read_text(encoding="utf-8"))


def _prefix_specs() -> dict[str, str]:
    """Each prefix of the map's table -> the Spec it names (``STEWRD`` -> ``spec-pyforge-steward``)."""
    return {str(p["prefix"]): f"spec-{p['spec']}" for p in _id_map()["prefixes"]}


def _renames(id_map: dict | None = None) -> dict[str, str]:
    """Each form of before the move, as ``Citation.text`` writes it, -> the prefixed id the map gives it: the map's
    ``cited_as`` and ``ledger`` forms of every capability and its ``dated_forms`` (``id_map`` is the live map unless
    a test plants one). Read from the map, never derived from a prefix, because one Spec holds more than one id
    space (``pap:CAP-1`` is ``PLTFRM-CAP-1`` and ``spec-pyforge-unifying-strategy CAP-1`` is ``UNIFY-CAP-1``)."""
    id_map = _id_map() if id_map is None else id_map
    found: dict[str, str] = {}
    pairs = [(form, row["id"]) for row in id_map["capabilities"] for form in (*row["cited_as"], row.get("ledger"))]
    pairs += [(row["form"], row["id"]) for row in id_map.get("dated_forms") or ()]
    for form, written in pairs:
        for cited in citations(str(form))[:1]:
            found.setdefault(cited.text(), str(written))
    return found


def _citation(match: re.Match[str], number: str, spec: str | None, prefix: str | None) -> Citation:
    pid = match.group("pid")
    if pid is not None:
        return Citation(_prefix_specs().get(pid), None, int(number), pid)
    return Citation(spec, prefix, int(number))


def citations(text: str) -> list[Citation]:
    """Every capability id ``text`` cites, in order; ``spec-pyforge-steward CAP-2/6/7`` is three."""
    found: list[Citation] = []
    for match in _CITATION.finditer(text):
        numbers = [match.group("number"), *(match.group("more") or "").split("/")[1:]]
        for number in numbers:
            found.append(_citation(match, number, match.group("spec"), match.group("prefix")))
    return found


def written_citations(text: str) -> list[Citation]:
    """``citations``, except that a range's end takes its start's qualifier: in
    ``spec-pyforge-steward CAP-9..CAP-13`` both ends are qualified."""
    found: list[Citation] = []
    previous_end, qualifier = -1, (None, None)
    for match in _CITATION.finditer(text):
        spec, prefix = match.group("spec"), match.group("prefix")
        if spec is None and prefix is None and text[previous_end : match.start()] == "..":
            spec, prefix = qualifier
        numbers = [match.group("number"), *(match.group("more") or "").split("/")[1:]]
        found.extend(_citation(match, number, spec, prefix) for number in numbers)
        previous_end, qualifier = match.end(), (spec, prefix)
    return found


def mask(text: str) -> str:
    """``text`` with every capability and architecture citation replaced by one placeholder each."""
    return _AD_CITATION.sub("AD-#", _CITATION.sub("CAP-#", text))


def _docstring_ids(tree: ast.AST) -> set[int]:
    nodes = (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
    return {
        id(node.body[0].value)
        for node in ast.walk(tree)
        if isinstance(node, nodes)
        and node.body
        and isinstance(node.body[0], ast.Expr)
        and isinstance(node.body[0].value, ast.Constant)
    }


def string_constants(source: str) -> list[tuple[int, str]]:
    """``(line, value)`` for every str constant of a module that is not a docstring (f-string parts included)."""
    tree = ast.parse(source)
    docstrings = _docstring_ids(tree)
    return sorted(
        (node.lineno, node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docstrings
    )


def comment_and_docstring_lines(source: str) -> list[tuple[int, str]]:
    """``(line, text)`` for every comment of a module (read with ``tokenize``) and every line of each of its
    docstrings (read with ``ast``)."""
    found = [
        (token.start[0], token.string)
        for token in tokenize.generate_tokens(io.StringIO(source).readline)
        if token.type == tokenize.COMMENT
    ]
    tree = ast.parse(source)
    docstrings = _docstring_ids(tree)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) in docstrings:
            found.extend((node.lineno + offset, text) for offset, text in enumerate(node.value.splitlines()))
    return sorted(found)


# --------------------------------------------------------------------------- reading the Specs


@dataclass(frozen=True)
class Spec:
    """What the citations are judged against, read from the tree (or planted by a ``fires`` test)."""

    defined: frozenset[int]
    provenance: dict[int, tuple[str, int]]
    allowed: dict[str, frozenset[int]]
    live_specs: frozenset[str]
    prefixes: frozenset[str]
    aliases: dict[str, str]
    duty_capabilities: dict[str, frozenset[str]]
    tested: dict[str, frozenset[int]]
    map_ids: frozenset[str] = frozenset()
    #: A form of before the move as ``Citation.text`` writes it -> the prefixed id the map gives it.
    renames: dict[str, str] = field(default_factory=dict)

    def allowed_for(self, module: str) -> frozenset[int]:
        """The capabilities whose oracle-map row names ``module`` (relative to the steward source root)."""
        return frozenset(
            number
            for pattern, numbers in self.allowed.items()
            if fnmatch.fnmatchcase(module, pattern)
            for number in numbers
        )

    def allowed_for_path(self, path: str) -> frozenset[int]:
        """A file's own capabilities (``path`` relative to the steward package root): a source module's oracle-map
        source-module rows, a test module's oracle-map *Tests* rows, nothing for any other file."""
        source_root = SOURCE_ROOT.removeprefix(STEWARD_PACKAGE + "/") + "/"
        if path.startswith(source_root):
            return self.allowed_for(path.removeprefix(source_root))
        if path.startswith("tests/"):
            module = path.removeprefix("tests/")
            return frozenset(
                number
                for pattern, numbers in self.tested.items()
                if fnmatch.fnmatchcase(module, pattern)
                for number in numbers
            )
        return frozenset()

    def canonical(self, citation: Citation) -> str:
        """``CAP-n`` for a steward id, ``spec-<x>:CAP-n`` for another Spec's (a declared prefix resolved)."""
        if citation.steward:
            return f"CAP-{citation.number}"
        if citation.spec:
            return f"{citation.spec}:CAP-{citation.number}"
        if citation.pid:
            return citation.text()  # a prefix the map's table lacks: itself
        assert citation.prefix is not None
        spec = self.aliases.get(citation.prefix)
        if spec == STEWARD_SPEC:
            return f"CAP-{citation.number}"
        return f"{spec}:CAP-{citation.number}" if spec else f"{citation.prefix}:CAP-{citation.number}"


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def tables(text: str) -> dict[str, list[dict[str, str]]]:
    """``##`` heading -> its table rows, each a ``{column: cell}`` map."""
    found: dict[str, list[dict[str, str]]] = {}
    heading: str | None = None
    header: list[str] | None = None
    for line in text.splitlines():
        match = _HEADING.match(line)
        if match:
            heading, header = match.group(1), None
            continue
        if heading is None or not line.lstrip().startswith("|"):
            if not line.strip():
                header = None
            continue
        cells = _cells(line)
        if header is None:
            header = cells
            continue
        if all(_SEPARATOR_CELL.match(cell) for cell in cells if cell):
            continue
        found.setdefault(heading, []).append(dict(zip(header, cells, strict=False)))
    return found


def allowed_sets(map_text: str, column: str = "Source modules") -> dict[str, frozenset[int]]:
    """Pattern in ``column`` -> the steward capabilities whose ``oracle-map.md`` row names it (the source modules by
    default; ``Tests`` for the test modules, there relative to the steward ``tests/`` root)."""
    allowed: dict[str, set[int]] = {}
    for row in tables(map_text).get("Capabilities", []):
        match = re.fullmatch(r"CAP-(\d+)(?:\.\.CAP-(\d+))?", row.get("Capability", "").strip())
        if not match:
            continue
        first = int(match.group(1))
        last = int(match.group(2) or first)
        for token in _TICK.findall(row.get(column, "")):
            allowed.setdefault(token.strip(), set()).update(range(first, last + 1))
    return {pattern: frozenset(numbers) for pattern, numbers in allowed.items()}


def duty_capabilities(contract_text: str) -> dict[str, frozenset[str]]:
    """Duty (the verb after ``steward``) -> the canonical capability ids its ``contract.md`` verb rows carry."""
    duties: dict[str, set[str]] = {}
    for row in tables(contract_text).get("CLI verbs and flags", []):
        paths = _TICK.findall(row.get("Verb path", ""))
        if not paths:
            continue
        words = paths[0].split()
        if len(words) < 2 or words[0] != "steward":
            continue
        ids = duties.setdefault(words[1], set())
        for spec, number in _CONTRACT_ID.findall(row.get("Capability", "")):
            ids.add(f"CAP-{number}" if spec in ("", STEWARD_SPEC) else f"{spec}:CAP-{number}")
    return {duty: frozenset(ids) for duty, ids in duties.items()}


def chain_standard_prefixes(text: str) -> frozenset[str]:
    """The citation prefixes ``CHAIN-STANDARD.md`` § 0 lists (the row whose first cell starts with ```AD-n```)."""
    for line in text.splitlines():
        cells = _cells(line) if line.lstrip().startswith("|") else []
        if cells and cells[0].startswith("`AD-n`"):
            return frozenset(re.findall(r"`([a-z]+):`", cells[0]))
    return frozenset()


def live_spec_texts() -> dict[str, str]:
    """Live Spec name -> its ``SPEC.md`` text (never a Spec under ``archive/``)."""
    root = _repo_root()
    found: dict[str, str] = {}
    for pattern in LIVE_SPEC_GLOBS:
        for path in sorted(root.glob(pattern)):
            found[path.parent.name] = path.read_text(encoding="utf-8")
    return found


@functools.cache
def live_spec() -> Spec:
    map_text = _unprefixed(_read(f"{STEWARD_SPEC_DIR}/oracle-map.md"))
    specs = live_spec_texts()
    aliases: dict[str, str] = {}
    for name, text in specs.items():
        for prefix in _DECLARED_ALIAS.findall(text):
            aliases.setdefault(prefix, name)
    # Story 165.13: the map's table is the one place a qualifier is given; a short one (`fnd`, `daf`) is declared there.
    for row in _id_map()["prefixes"]:
        for word in row.get("cited_by") or ():
            if re.fullmatch(r"[a-z]+(?:-[a-z0-9]+)*", str(word)) and not str(word).startswith("spec-"):
                aliases.setdefault(str(word), f"spec-{row['spec']}")
    steward = next(p for p, s in _prefix_specs().items() if s == STEWARD_SPEC)
    return Spec(
        defined=frozenset(
            int(m.group("number")) for m in _REQUIREMENT.finditer(_read(STEWARD_TICKET)) if m.group("pid") == steward
        ),
        map_ids=frozenset(str(row["id"]) for row in _id_map()["capabilities"]),
        renames=_renames(),
        provenance={
            int(row["n"]): (match.group(1), int(match.group(2)))
            for row in _id_map()["capabilities"]
            if row["spec"] == STEWARD_SPEC.removeprefix("spec-")
            and (match := _PROVENANCE.match(str(row.get("provenance") or "")))
            and match.group(1) != STEWARD_SPEC
        },
        allowed=allowed_sets(map_text),
        live_specs=frozenset(specs),
        prefixes=chain_standard_prefixes(_read(CHAIN_STANDARD)),
        aliases=aliases,
        duty_capabilities=duty_capabilities(_unprefixed(_read(f"{STEWARD_SPEC_DIR}/contract.md"))),
        tested=allowed_sets(map_text, "Tests"),
    )


# --------------------------------------------------------------------------- the checks


def _qualifier_finding(where: str, citation: Citation, spec: Spec) -> str | None:
    """Why another Spec's id (or a prefixed one) does not resolve, or None when it does."""
    if citation.pid is not None:
        if citation.spec is None:
            return f"{where}: the prefix `{citation.pid}` is not in the table of {ID_MAP}"
        if citation.text() not in spec.map_ids:
            return f"{where} is no row of {ID_MAP}"
        return None
    if citation.spec and citation.spec not in spec.live_specs:
        return f"{where} names no live Spec"
    if citation.prefix and citation.prefix not in spec.prefixes and citation.prefix not in spec.aliases:
        return f"{where}: the prefix `{citation.prefix}:` is neither in CHAIN-STANDARD.md nor declared"
    return None


def citation_findings(module: str, source: str, spec: Spec) -> list[str]:
    """Every fault of the ids ``module``'s non-docstring string constants cite (``module`` relative to the source root)."""
    findings: list[str] = []
    allowed = spec.allowed_for(module)
    for line, value in string_constants(source):
        for citation in citations(value):
            where = f"{module}:{line}: `{citation.text()}`"
            if citation.steward:
                if citation.number not in spec.defined:
                    findings.append(f"{where} is not an id SPEC.md defines")
                elif citation.number not in allowed:
                    findings.append(f"{where} is not in {module}'s allowed set (no oracle-map.md row names it)")
            else:
                finding = _qualifier_finding(where, citation, spec)
                if finding:
                    findings.append(finding)
    return findings


def comment_findings(path: str, source: str, spec: Spec) -> list[str]:
    """Every fault of the ids ``path``'s comments and docstrings cite (``path`` relative to the steward package root):
    a bare id must be defined and the file's own (``Spec.allowed_for_path``); one qualified with steward's Spec must
    be defined; another Spec's id must resolve."""
    findings: list[str] = []
    allowed = spec.allowed_for_path(path)
    for line, text in comment_and_docstring_lines(source):
        for citation in written_citations(text):
            where = f"{path}:{line}: `{citation.text()}`"
            if citation.steward:
                if citation.number not in spec.defined:
                    findings.append(f"{where} is not an id SPEC.md defines")
                elif citation.spec is None and citation.pid is None and citation.number not in allowed:
                    findings.append(
                        f"{where} is not in {path}'s allowed set (no oracle-map.md row names it); "
                        f"cite another capability as `{STEWARD_SPEC} CAP-{citation.number}`"
                    )
            else:
                finding = _qualifier_finding(where, citation, spec)
                if finding:
                    findings.append(finding)
    return findings


def data_file_findings(path: str, text: str, spec: Spec, own: int) -> list[str]:
    """Every fault of the ids a package-data file cites (``path`` relative to the steward package root), each line
    read as text: a steward id must be defined, another Spec's id must resolve, and the file must cite ``own``, the
    capability it realizes, qualified with steward's Spec."""
    findings: list[str] = []
    cites_own = False
    for line, row in enumerate(text.splitlines(), start=1):
        for citation in written_citations(row):
            where = f"{path}:{line}: `{citation.text()}`"
            if citation.steward:
                if citation.number not in spec.defined:
                    findings.append(f"{where} is not an id SPEC.md defines")
                cites_own = cites_own or (
                    citation.spec == STEWARD_SPEC and citation.number == own
                )  # qualified or prefixed
            else:
                finding = _qualifier_finding(where, citation, spec)
                if finding:
                    findings.append(finding)
    if not cites_own:
        findings.append(f"{path} does not cite its own capability as `{_steward_prefix()}-CAP-{own}`")
    return findings


def _steward_prefix() -> str:
    return next(p for p, s in _prefix_specs().items() if s == STEWARD_SPEC)


def help_strings(cli_source: str) -> dict[str, str]:
    """The ``_HELP`` mapping of ``cli.py``: duty -> its help text (the constant parts of an f-string joined)."""
    for node in ast.parse(cli_source).body:
        if isinstance(node, ast.Assign):
            targets, mapping = node.targets, node.value
        elif isinstance(node, ast.AnnAssign):
            targets, mapping = [node.target], node.value
        else:
            continue
        if any(isinstance(target, ast.Name) and target.id == "_HELP" for target in targets):
            assert isinstance(mapping, ast.Dict), "_HELP is not a dict literal"
            found: dict[str, str] = {}
            for key, value in zip(mapping.keys, mapping.values, strict=True):
                if isinstance(key, ast.Constant) and isinstance(key.value, str):
                    found[key.value] = "".join(
                        part.value
                        for part in ast.walk(value)
                        if isinstance(part, ast.Constant) and isinstance(part.value, str)
                    )
            return found
    raise AssertionError("cli.py has no module-level _HELP")


def help_findings(cli_source: str, spec: Spec) -> list[str]:
    """Every ``_HELP`` capability id that no ``contract.md`` row of that duty carries."""
    findings: list[str] = []
    for duty, text in help_strings(cli_source).items():
        carried = spec.duty_capabilities.get(duty, frozenset())
        for citation in citations(text):
            if spec.canonical(citation) not in carried:
                findings.append(
                    f"_HELP[{duty!r}] cites `{citation.text()}`, which no contract.md row of `steward {duty}` carries "
                    f"({sorted(carried) or 'none'})"
                )
    return findings


def families_for(module: str) -> tuple[str, ...]:
    """The absorbed Specs a module's lines may be re-keyed from (``module`` relative to the package root)."""
    return tuple(
        name for pattern, names in MODULE_FAMILIES.items() if fnmatch.fnmatchcase(module, pattern) for name in names
    )


@dataclass(frozen=True)
class Hunk:
    path: str
    old: tuple[str, ...]
    new: tuple[str, ...]


def hunks(diff_text: str) -> list[Hunk]:
    """The hunks of a ``git diff -U0``: each file's removed and added lines, per hunk."""
    found: list[Hunk] = []
    path: str | None = None
    in_hunk = False
    old: list[str] = []
    new: list[str] = []

    def close() -> None:
        if path is not None and (old or new):
            found.append(Hunk(path, tuple(old), tuple(new)))

    for line in diff_text.splitlines():
        if line.startswith("diff --git "):
            close()
            path, in_hunk, old, new = None, False, [], []
        elif not in_hunk and line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif _HUNK.match(line):
            close()
            in_hunk, old, new = True, [], []
        elif in_hunk and line.startswith("-"):
            old.append(line[1:])
        elif in_hunk and line.startswith("+"):
            new.append(line[1:])
    close()
    return found


#: Citations of one run (``CAP-# / CAP-#``, ``CAP-#, CAP-#``) read as one: a run written once, or split, is one line.
_RUN = re.compile(r"CAP-#(?:\s*(?:[/,+&]|\.\.|\band\b)\s*CAP-#)+")


def shape(line: str) -> str:
    """``line`` with every citation masked and each run of them read as one: what two versions of a line share."""
    return _RUN.sub("CAP-#", mask(line))


def rekey_pairs(hunk: Hunk) -> list[tuple[str, str]]:
    """The (old, new) line pairs of a hunk: lines whose text is unchanged once every citation is masked, and,
    between those, a run of rewritten lines that keeps its line count, paired in order when the two are the same line
    reworded (``SAME_LINE``); a line the move replaced by another is not paired with it."""
    shapes_old = [shape(line) for line in hunk.old]
    shapes_new = [shape(line) for line in hunk.new]
    pairs: list[tuple[str, str]] = []
    matcher = difflib.SequenceMatcher(None, shapes_old, shapes_new, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            pairs.extend(zip(hunk.old[i1:i2], hunk.new[j1:j2], strict=True))
        elif tag == "replace" and i2 - i1 == j2 - j1:
            for k in range(i2 - i1):
                alike = difflib.SequenceMatcher(None, shapes_old[i1 + k], shapes_new[j1 + k], autojunk=False).ratio()
                if alike >= SAME_LINE:
                    pairs.append((hunk.old[i1 + k], hunk.new[j1 + k]))
    return pairs


def invented(old: Citation, new: Citation, spec: Spec) -> bool:
    """True for a qualifier the map holds no Spec for written as a prefix its table lacks: a fixture's own made-up
    Spec (``pyforge-demo:CAP-1`` becomes ``DEMO-CAP-1``), which names no capability of the estate to re-key."""
    qualifier = old.spec or old.prefix
    if qualifier is None or new.pid is None or new.spec is not None:
        return False
    return qualifier not in spec.live_specs and qualifier not in spec.aliases and qualifier not in spec.aliases.values()


def rekey_fault(old: Citation, new: Citation, spec: Spec, module: str) -> str | None:
    """Why rewriting ``old`` as ``new`` is off the Spec's provenance map within ``module``'s family, or None when it
    holds. A bare id qualified, same number, with another Spec is not a re-key: the qualified id is judged where it
    stands (the live-Spec rule). A form of before the move (``pyforge-atlas:CAP-1``, ``fnd:CAP-9``) written as a
    prefixed id holds only as the id the map gives that form."""
    pair = f"({old.text()}, {new.text()})"
    if invented(old, new, spec):
        return None
    written = spec.renames.get(old.text()) if new.pid is not None and old.pid is None else None
    if written is not None:
        if written == new.text():
            return None
        return f"{pair} is not the map's rename ({ID_MAP} writes `{old.text()}` as `{written}`)"
    if spec.canonical(old) == spec.canonical(new):
        return None
    if not new.steward:
        if old.spec is None and old.prefix is None and old.number == new.number:
            return None
        return f"{pair} re-keys to another Spec's id, not through steward's map"
    absorbed, number = spec.provenance.get(new.number, ("", -1))
    if number != old.number or (old.spec not in (None, absorbed)):
        held = f"{absorbed} CAP-{number}" if absorbed else "no absorbed id"
        return f"{pair} is not on the map (CAP-{new.number} <- {held})"
    if absorbed not in families_for(module):
        return f"{pair} draws on {absorbed}, which is not in {module}'s family list"
    return None


def collapses(old_ids: list[Citation], new_ids: list[Citation], spec: Spec, module: str) -> bool:
    """True when each new id stands for a run of one or more adjacent old ids that all re-key to it (an absorbed
    id written beside its new id, ``spec-<absorbed> CAP-old / spec-pyforge-steward CAP-new``, kept once)."""
    if not new_ids or len(old_ids) <= len(new_ids):
        return False
    index = 0
    for position, new in enumerate(new_ids):
        if index >= len(old_ids) or rekey_fault(old_ids[index], new, spec, module) is not None:
            return False
        index += 1
        still_needed = len(new_ids) - position - 1
        while index < len(old_ids) - still_needed and rekey_fault(old_ids[index], new, spec, module) is None:
            index += 1
    return index == len(old_ids)


def renamed_in_sorted_order(old_ids: list[Citation], new_ids: list[Citation], spec: Spec) -> bool:
    """True when the new ids are the prefixed ids the map gives the old forms, listed in the order prefixed ids sort
    in (prefix, then number): the move wrote ``["pyforge-unifying-strategy:CAP-1", "pap:CAP-1"]`` as
    ``["PLTFRM-CAP-1", "UNIFY-CAP-1"]``. Any other new order, or an id the map does not rename, is judged id by id,
    so ids that swap what they stand for (``CAP-4 reads, CAP-5 writes`` written ``CAP-5 reads, CAP-4 writes``) are
    a re-key."""
    written = [spec.renames.get(old.text()) for old in old_ids]
    if None in written or any(new.pid is None for new in new_ids):
        return False
    renamed = [cited for text in written for cited in citations(str(text))[:1]]
    ordered = sorted(renamed, key=lambda cited: (cited.pid or "", cited.number))
    return [cited.text() for cited in ordered] == [new.text() for new in new_ids]


def rekey_findings(diff_text: str, spec: Spec, package: str = STEWARD_PACKAGE) -> list[str]:
    """Every re-key on a changed line that the Spec's provenance map, within the module's family, does not hold."""
    findings: list[str] = []
    for hunk in hunks(diff_text):
        if not hunk.path.startswith(package + "/"):
            continue
        module = hunk.path.removeprefix(package + "/")
        for old_line, new_line in rekey_pairs(hunk):
            old_ids, new_ids = citations(old_line), citations(new_line)
            if not old_ids or not new_ids:
                continue  # a line that only gained or only lost its citations moves no id to another
            where = f"{module}: `{old_line.strip()}` -> `{new_line.strip()}`"
            if len(old_ids) != len(new_ids):
                if not collapses(old_ids, new_ids, spec, module):
                    findings.append(f"{where}: the line cites {len(old_ids)} id(s) before and {len(new_ids)} after")
                continue
            faults = [rekey_fault(old, new, spec, module) for old, new in zip(old_ids, new_ids, strict=True)]
            if any(faults) and not renamed_in_sorted_order(old_ids, new_ids, spec):
                findings.extend(f"{where}: {fault}" for fault in faults if fault)
    return findings


def _git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=_repo_root(), capture_output=True, text=True, check=False)


def branch_diff() -> str:
    """``git diff -U0`` from the branch's base on ``origin/main`` to the working tree, under the steward package;
    skips loudly when ``origin/main`` is not in this checkout."""
    if _git("rev-parse", "--verify", "--quiet", f"{ORIGIN_MAIN}^{{commit}}").returncode != 0:
        pytest.skip(f"{ORIGIN_MAIN} is not available in this checkout; the re-key guard needs the base ref")
    base = _git("merge-base", ORIGIN_MAIN, "HEAD")
    assert base.returncode == 0, base.stderr
    diff = _git("diff", "-U0", "--no-color", "--no-ext-diff", base.stdout.strip(), "--", STEWARD_PACKAGE)
    assert diff.returncode == 0, diff.stderr
    return diff.stdout


def source_modules() -> dict[str, str]:
    """Every steward source module, relative to the source root -> its text."""
    root = _repo_root() / SOURCE_ROOT
    return {path.relative_to(root).as_posix(): path.read_text(encoding="utf-8") for path in sorted(root.rglob("*.py"))}


def package_modules() -> dict[str, str]:
    """Every ``.py`` under the steward package's ``src`` and ``tests``, relative to the package root -> its text."""
    root = _repo_root() / STEWARD_PACKAGE
    return {
        path.relative_to(root).as_posix(): path.read_text(encoding="utf-8")
        for top in ("src", "tests")
        for path in sorted((root / top).rglob("*.py"))
    }


def kept_whole_by_the_citation_list(rel: str) -> bool:
    """True for a file (repo-relative) that ``CITATION_LIST`` keeps whole: its text quotes the forms as its subject."""
    import tomllib
    from pathlib import PurePosixPath

    kept = tomllib.loads(_read(CITATION_LIST)).get("kept", {})
    path = PurePosixPath(rel)
    return any(
        isinstance(reason, str) and (key == rel or (any(c in key for c in "*?[") and path.full_match(key)))
        for key, reason in kept.items()
    )


def _report(what: str, findings: list[str]) -> str:
    return f"{what}:\n  " + "\n  ".join(findings)


# --------------------------------------------------------------------------- the live tree


def test_the_inputs_are_read_not_empty() -> None:
    spec = live_spec()
    assert len(spec.defined) >= 180
    assert spec.provenance[13] == ("spec-bmad-method-core-upgrade", 5)
    assert spec.allowed_for("cli.py") and spec.allowed_for("dashboard/audit.py")
    assert spec.allowed_for_path("src/pyforge/steward/upgrade.py") == spec.allowed_for("upgrade.py")
    assert spec.allowed_for_path("tests/unit/test_upgrade_pin_fan_out.py") == frozenset({12})
    assert {"canopy", "pap", "fnd"} <= spec.prefixes
    assert spec.aliases.get("fnd") == "spec-python-foundry-cutover"
    assert {"deploy", "upgrade", "suite", "track", "guards"} <= set(spec.duty_capabilities)


def test_string_constants_cite_defined_ids_in_their_modules_allowed_set() -> None:
    spec = live_spec()
    findings = [
        finding for module, source in source_modules().items() for finding in citation_findings(module, source, spec)
    ]
    assert not findings, _report("steward string constants cite ids that are not today's", findings)


def test_comments_and_docstrings_cite_todays_ids() -> None:
    spec = live_spec()
    modules = package_modules()
    assert any(path.startswith("src/") for path in modules) and any(path.startswith("tests/") for path in modules)
    read = {p: s for p, s in modules.items() if not kept_whole_by_the_citation_list(f"{STEWARD_PACKAGE}/{p}")}
    assert "tests/unit/test_bmad_v7_fold.py" not in read and "src/pyforge/steward/cli.py" in read
    findings = [finding for path, source in read.items() for finding in comment_findings(path, source, spec)]
    assert not findings, _report("steward comments and docstrings cite ids that are not today's", findings)


def test_package_data_files_cite_todays_ids() -> None:
    spec = live_spec()
    findings = [
        finding
        for path, own in DATA_FILE_CAPABILITIES.items()
        for finding in data_file_findings(path, _read(f"{STEWARD_PACKAGE}/{path}"), spec, own)
    ]
    assert not findings, _report("steward package-data files cite ids that are not today's", findings)


def test_help_strings_cite_only_their_duty_capabilities() -> None:
    findings = help_findings(_read(f"{SOURCE_ROOT}/cli.py"), live_spec())
    assert not findings, _report("steward --help cites capabilities its duties do not carry", findings)


def test_module_families_are_absorbed_specs_and_match_files() -> None:
    spec = live_spec()
    absorbed = {name for name, _ in spec.provenance.values()}
    package = _repo_root() / STEWARD_PACKAGE
    files = [path.relative_to(package).as_posix() for path in package.rglob("*") if path.is_file()]
    for pattern, names in MODULE_FAMILIES.items():
        assert any(fnmatch.fnmatchcase(path, pattern) for path in files), f"{pattern} matches no steward module"
        missing = [name for name in names if name not in absorbed]
        assert not missing, f"{pattern}: {missing} is on no provenance of the id map"


def test_rekey_pairs_follow_the_provenance_map() -> None:
    findings = rekey_findings(branch_diff(), live_spec())
    assert not findings, _report("a changed steward line re-keys an id off the Spec's provenance map", findings)


# --------------------------------------------------------------------------- the checker fires


def test_fires_on_an_undefined_id() -> None:
    findings = citation_findings("suite.py", 'X = "see CAP-9999 for the rest"\n', live_spec())
    assert findings == ["suite.py:1: `CAP-9999` is not an id SPEC.md defines"]


def test_fires_on_an_id_outside_the_modules_allowed_set() -> None:
    findings = citation_findings("suite.py", 'X = "pin-fan-out report (CAP-4 report-only)"\n', live_spec())
    assert findings == ["suite.py:1: `CAP-4` is not in suite.py's allowed set (no oracle-map.md row names it)"]


def test_fires_on_a_qualifier_that_names_no_live_spec_or_listed_prefix() -> None:
    source = 'X = "(Story 53.3 / hub:CAP-3)"\nY = "(Story 61.4, spec-work-passports-dated-extracts CAP-4)"\n'
    findings = citation_findings("track.py", source, live_spec())
    assert findings == [
        "track.py:1: `hub:CAP-3`: the prefix `hub:` is neither in CHAIN-STANDARD.md nor declared",
        "track.py:2: `spec-work-passports-dated-extracts CAP-4` names no live Spec",
    ]


def test_fires_on_a_comment_citing_an_id_outside_the_modules_allowed_set() -> None:
    source = 'X = "pin fan-out"  # pin-fan-out report (CAP-4 report-only)\n# the qualified form: spec-pyforge-steward CAP-12\n'
    findings = comment_findings("src/pyforge/steward/suite.py", source, live_spec())
    assert len(findings) == 1 and findings[0].startswith("src/pyforge/steward/suite.py:1: `CAP-4` is not in"), findings


def test_fires_on_a_docstring_citing_an_undefined_id_a_dead_spec_or_an_unlisted_prefix() -> None:
    source = '"""See CAP-9999.\n\n(Story 61.4, spec-work-passports-dated-extracts CAP-4; Story 53.3 / hub:CAP-3)."""\n'
    findings = comment_findings("src/pyforge/steward/track.py", source, live_spec())
    assert findings == [
        "src/pyforge/steward/track.py:1: `CAP-9999` is not an id SPEC.md defines",
        "src/pyforge/steward/track.py:3: `spec-work-passports-dated-extracts CAP-4` names no live Spec",
        "src/pyforge/steward/track.py:3: `hub:CAP-3`: the prefix `hub:` is neither in CHAIN-STANDARD.md nor declared",
    ]


def test_fires_on_a_test_docstring_citing_a_capability_the_test_does_not_prove() -> None:
    spec = live_spec()
    path = "tests/unit/test_upgrade_pin_fan_out.py"
    assert comment_findings(path, '"""Story 14.4 — CAP-12: pin fan-out."""\n', spec) == []
    assert comment_findings(path, '"""Range: spec-pyforge-steward CAP-9..CAP-13."""\n', spec) == []
    findings = comment_findings(path, '"""Story 14.4 — CAP-4: pin fan-out."""\n', spec)
    assert len(findings) == 1 and findings[0].startswith(f"{path}:1: `CAP-4` is not in {path}'s allowed set"), findings


def test_fires_on_a_data_file_citing_an_absorbed_spec_an_undefined_id_or_not_its_own_capability() -> None:
    spec = live_spec()
    path = "measures/measures.yaml"
    assert data_file_findings(path, "# Config (Story 62.2, spec-pyforge-steward:CAP-45).\n", spec, 45) == []
    assert data_file_findings(path, "# Config (Story 62.2, spec-build-league-scorecard CAP-2).\n", spec, 45) == [
        f"{path}:1: `spec-build-league-scorecard CAP-2` names no live Spec",
        f"{path} does not cite its own capability as `STEWRD-CAP-45`",
    ]
    assert data_file_findings(path, "# spec-pyforge-steward:CAP-45\nkey: 1  # CAP-9999\n", spec, 45) == [
        f"{path}:2: `CAP-9999` is not an id SPEC.md defines"
    ]
    assert data_file_findings(path, "# Config (Story 62.2, CAP-45).\n", spec, 45) == [
        f"{path} does not cite its own capability as `STEWRD-CAP-45`"
    ]
    assert data_file_findings(path, "# Config (Story 62.2, STEWRD-CAP-45).\n", spec, 45) == []


def test_rekey_pairs_accept_a_qualification_and_a_collapsed_pair_but_not_a_wrong_one() -> None:
    def diff(module: str, old: str, new: str) -> str:
        path = f"{STEWARD_PACKAGE}/{module}"
        return f"diff --git a/{path} b/{path}\n--- a/{path}\n+++ b/{path}\n@@ -1 +1 @@\n-{old}\n+{new}\n"

    spec = live_spec()
    held = diff(
        "src/pyforge/steward/keys.py", "    (Story 14.2, CAP-2 --", "    (Story 14.2, spec-pyforge-core CAP-2 --"
    ) + diff(
        "src/pyforge/steward/passport.py",
        "spec-work-passports-dated-extracts CAP-2 / spec-pyforge-steward CAP-140).",
        "spec-pyforge-steward CAP-140).",
    )
    assert rekey_findings(held, spec) == []
    wrong = diff(
        "src/pyforge/steward/keys.py", "    (Story 14.2, CAP-2 --", "    (Story 14.2, spec-pyforge-core CAP-3 --"
    )
    wrong += diff("src/pyforge/steward/upgrade.py", "# CAP-4 / CAP-5 report", "# CAP-13 report")
    findings = rekey_findings(wrong, spec)
    assert len(findings) == 2, findings
    assert "re-keys to another Spec's id, not through steward's map" in findings[0]
    assert "the line cites 2 id(s) before and 1 after" in findings[1]


def test_fires_on_a_help_string_citing_a_capability_its_duty_lacks() -> None:
    planted = '_HELP = {"track": "assemble one track.json (Story 53.4 / CAP-55)", "guards": "catalog (CAP-55)"}\n'
    findings = help_findings(planted, live_spec())
    assert len(findings) == 1 and findings[0].startswith("_HELP['track'] cites `CAP-55`"), findings


def test_rekey_pairs_fires_on_a_wrong_sibling_and_a_foreign_family() -> None:
    diff = (
        f"diff --git a/{SOURCE_ROOT}/upgrade.py b/{SOURCE_ROOT}/upgrade.py\n"
        f"--- a/{SOURCE_ROOT}/upgrade.py\n+++ b/{SOURCE_ROOT}/upgrade.py\n"
        "@@ -1,2 +1,2 @@\n"
        '-    "steward upgrade pin-fan-out — CAP-4 report-only",\n'
        '-    "steward upgrade prove-landed — CAP-5 post-apply verification",\n'
        '+    "steward upgrade pin-fan-out — CAP-13 report-only",\n'
        '+    "steward upgrade prove-landed — CAP-13 post-apply verification",\n'
        f"diff --git a/{SOURCE_ROOT}/suite.py b/{SOURCE_ROOT}/suite.py\n"
        f"--- a/{SOURCE_ROOT}/suite.py\n+++ b/{SOURCE_ROOT}/suite.py\n"
        "@@ -9 +9 @@\n"
        '-    "pin-fan-out (CAP-4 report-only)",\n'
        '+    "pin-fan-out (CAP-12 report-only)",\n'
    )
    findings = rekey_findings(diff, live_spec())
    assert len(findings) == 2, findings
    assert "(CAP-4, CAP-13) is not on the map (CAP-13 <- spec-bmad-method-core-upgrade CAP-5)" in findings[0]
    assert (
        "draws on spec-bmad-method-core-upgrade, which is not in src/pyforge/steward/suite.py's family" in findings[1]
    )


def test_a_prefixed_id_is_read_and_held_to_the_map() -> None:
    spec = live_spec()
    path = "src/pyforge/steward/suite.py"
    held = '"""Story 1.1 (STEWRD-CAP-12, MARSHL-CAP-12, CUTOVR-CAP-12; an open question OQ-CAP-66-1)."""\n'
    assert comment_findings(path, held, spec) == []
    planted = '"""See STEWRD-CAP-9999, MARSHL-CAP-9999 and NOPE-CAP-1."""\n'
    assert comment_findings(path, planted, spec) == [
        f"{path}:1: `STEWRD-CAP-9999` is not an id SPEC.md defines",
        f"{path}:1: `MARSHL-CAP-9999` is no row of {ID_MAP}",
        f"{path}:1: `NOPE-CAP-1`: the prefix `NOPE` is not in the table of {ID_MAP}",
    ]


def test_a_rewrite_to_the_prefixed_form_is_no_rekey_but_a_wrong_prefixed_id_is() -> None:
    path = f"{STEWARD_PACKAGE}/src/pyforge/steward/keys.py"
    head = f"diff --git a/{path} b/{path}\n--- a/{path}\n+++ b/{path}\n@@ -1 +1 @@\n"
    spec = live_spec()
    held = (
        head
        + "-# (Story 14.2, spec-pyforge-core CAP-2; spec-pyforge-steward CAP-12)\n+# (Story 14.2, CORE-CAP-2; STEWRD-CAP-12)\n"
    )
    assert rekey_findings(held, spec) == []
    wrong = head + "-# (Story 14.2, spec-pyforge-core CAP-2)\n+# (Story 14.2, CORE-CAP-3)\n"
    findings = rekey_findings(wrong, spec)
    assert len(findings) == 1 and "is not the map's rename" in findings[0], findings


def _planted_diff(module: str, old: list[str], new: list[str]) -> str:
    """A ``git diff -U0`` of one hunk in a steward module that removes ``old`` and adds ``new``."""
    path = f"{STEWARD_PACKAGE}/{module}"
    body = "".join(f"-{line}\n" for line in old) + "".join(f"+{line}\n" for line in new)
    return f"diff --git a/{path} b/{path}\n--- a/{path}\n+++ b/{path}\n@@ -1,{len(old)} +1,{len(new)} @@\n{body}"


def test_a_form_of_before_the_move_is_renamed_by_the_map_and_by_no_other_id() -> None:
    """The move wrote each form of before (``pyforge-atlas:CAP-1``, ``fnd:CAP-9``, ``pap:CAP-1``) as the prefixed id
    ``docs/foundry/capability-id-map.yaml`` gives it, so a rename the map makes is no re-key, and one it does not
    (another Spec, another number, the right Spec's other id space) still is."""
    spec, module = live_spec(), "src/pyforge/steward/keys.py"
    renames = [
        ('{"id": "pyforge-atlas:CAP-1"}', '{"id": "ATLAS-CAP-1"}'),
        ("(Story 1.1; fnd:CAP-9, fcl:CAP-1)", "(Story 1.1; CUTOVR-CAP-9, CAPBLT-CAP-1)"),
        ("# spec-pyforge-core:CAP-2", "# CORE-CAP-2"),
        ("# pap:CAP-1 and pyforge-unifying-strategy:CAP-2", "# PLTFRM-CAP-1 and UNIFY-CAP-2"),
        ("# daf:CAP-1", "# ACCEL-CAP-1"),
        ("# pap:CAP-7", "# UNIFY-CAP-7"),  # a form only the map's dated_forms holds
        # the prefixed ids sort in another order than the forms of before, and the line lists them sorted
        ('ids == ["pyforge-unifying-strategy:CAP-1", "pap:CAP-1"]', 'ids == ["PLTFRM-CAP-1", "UNIFY-CAP-1"]'),
    ]
    for old, new in renames:
        assert rekey_findings(_planted_diff(module, [old], [new]), spec) == [], (old, new)
    wrong = [
        ('{"id": "pyforge-atlas:CAP-1"}', '{"id": "MARSHL-CAP-1"}'),  # another Spec, the same number
        ('{"id": "pyforge-atlas:CAP-1"}', '{"id": "STEWRD-CAP-1"}'),  # steward's own id
        ("(Story 1.1; fnd:CAP-9)", "(Story 1.1; CUTOVR-CAP-10)"),  # the right Spec, another number
        ("(Story 1.1; fnd:CAP-9)", "(Story 1.1; REGEN-CAP-9)"),  # a short qualifier of another Spec
        ("# pap:CAP-1", "# UNIFY-CAP-1"),  # the right Spec's other id space
        ("# pap:CAP-7", "# PLTFRM-CAP-7"),  # the same, for the form only dated_forms holds
        ("# spec-pyforge-core:CAP-2", "# CORE-CAP-3"),
    ]
    for old, new in wrong:
        findings = rekey_findings(_planted_diff(module, [old], [new]), spec)
        assert len(findings) == 1 and "is not the map's rename" in findings[0], (old, new, findings)
    reordered = _planted_diff(
        module,
        ['ids == ["pyforge-unifying-strategy:CAP-1", "pap:CAP-1"]'],
        ['ids == ["PLTFRM-CAP-1", "UNIFY-CAP-2"]'],
    )
    assert len(rekey_findings(reordered, spec)) == 2


def test_a_rewritten_line_is_not_read_as_a_rekey_of_the_ids_it_held() -> None:
    """The move rewrote whole lines that held a citation (a docstring reworded, a comment moved, a citation turned
    into prose). Lines pair only when their text, citations masked, is the same line; a line that only gained or
    only lost its citations moves no id to another, and a re-key beside a rewritten line is still found."""
    spec, module = live_spec(), "src/pyforge/steward/upgrade.py"
    rewritten = _planted_diff(
        module,
        [
            '"""``{module name: source}`` from ``_bmad/_config/manifest.yaml`` (CAP-15).',
            "return layers_ok_env, tuple(notes)",
        ],
        [
            '"""Every file under *folder* as the real tree holds it (Story 164.13).',
            "# the apply (CAP-10, CAP-11, CAP-14, CAP-15)",
        ],
    )
    assert rekey_findings(rewritten, spec) == []
    replaced = _planted_diff(
        module,
        ["    return read_manifest(root)  # the modules the manifest lists (CAP-15)", "    notes.append(note)"],
        [
            '"""Every file under *folder* as the real tree holds it (Story 164.13; CAP-13)."""',
            "    return tuple(notes)",
        ],
    )
    assert rekey_findings(replaced, spec) == []
    prose = _planted_diff(
        module,
        ["* Case ids are in ``case-list.md`` (``fnr:CAP-1``), read with the rule"],
        ["* Case ids are in ``case-list.md`` (the regenerate-not-fold Spec's companion), read with the rule"],
    )
    assert rekey_findings(prose, spec) == []
    # a line that only lost, or only gained, its citation moves no id to another (the lines are alike enough to pair)
    for old, new in [
        ("    # the apply runs after the pin step (CAP-4)", "    # the apply runs after the pin step"),
        ("    # the apply runs after the pin step", "    # the apply runs after the pin step (CAP-4)"),
    ]:
        assert rekey_findings(_planted_diff(module, [old], [new]), spec) == [], (old, new)
    # the same line reworded, whose id moved to another capability, is a re-key (the lines pair, SAME_LINE)
    for old, new in [
        ("# the apply (CAP-10) runs after the pin step", "# the apply (CAP-13) runs once after the pin"),
        ("# reads the manifest and lists the modules (CAP-15)", "# reads the manifest and lists its modules (CAP-13)"),
    ]:
        findings = rekey_findings(_planted_diff(module, [old], [new]), spec)
        assert len(findings) == 1 and "is not on the map" in findings[0], (old, new, findings)
    # the branch's two lines closest to SAME_LINE: a same-line pair just over it pairs (0.76), a wholesale rewrite just
    # under it does not (0.69)
    cli = "src/pyforge/steward/cli.py"
    over = _planted_diff(
        cli,
        ['        "BMAD-METHOD core upgrade — bmad-core pre-flight (CAP-9), "'],
        ['        "BMAD move by pinned refs — bmad-core pre-flight (CAP-13), "'],
    )
    findings = rekey_findings(over, spec)
    assert len(findings) == 1 and "(CAP-9, CAP-13) is not on the map" in findings[0], findings
    under = _planted_diff(
        cli,
        ['        "deliberate --apply (CAP-10), CAP-11 clobber detect/re-apply, "'],
        ['        "deliberate --apply through the Skills CLI (CAP-13), CAP-11 custom gate, "'],
    )
    assert rekey_findings(under, spec) == []
    beside = _planted_diff(
        module,
        ["x = 1", '    "steward upgrade pin-fan-out — CAP-4 report-only",'],
        ["y = 2  # the apply (CAP-10)", '    "steward upgrade pin-fan-out — CAP-13 report-only",'],
    )
    findings = rekey_findings(beside, spec)
    assert len(findings) == 1 and "(CAP-4, CAP-13) is not on the map" in findings[0], findings


def test_the_renames_read_each_form_the_map_holds() -> None:
    """A form of before the move is renamed as the map writes it: by a capability's ``cited_as`` (``spec-x:CAP-n``
    read as ``spec-x CAP-n``), by its ``ledger`` form, or, for a form no row carries, by ``dated_forms``."""
    planted = {
        "capabilities": [
            {
                "id": "ATLAS-CAP-5",
                "cited_as": ["spec-pyforge-atlas CAP-5", "spec-pyforge-atlas:CAP-5"],
                "ledger": "pyforge-atlas:CAP-5",
            },
            {"id": "CORE-CAP-6", "cited_as": ["spec-pyforge-core CAP-6"]},
        ],
        "dated_forms": [{"form": "pap:CAP-7", "id": "UNIFY-CAP-7"}],
    }
    assert _renames(planted) == {
        "spec-pyforge-atlas CAP-5": "ATLAS-CAP-5",
        "pyforge-atlas:CAP-5": "ATLAS-CAP-5",
        "spec-pyforge-core CAP-6": "CORE-CAP-6",
        "pap:CAP-7": "UNIFY-CAP-7",
    }
    assert _renames({"capabilities": []}) == {}


def test_ids_change_places_on_a_line_only_as_the_renamed_ids_sort() -> None:
    """The prefixed ids sort in another order than the forms of before, so a line that lists them may list them
    sorted; a line whose ids swap what they stand for (``CAP-4 reads, CAP-5 writes`` written ``CAP-5 reads, CAP-4
    writes``) is a re-key, bare or prefixed, and is judged id by id."""
    spec = live_spec()
    swapped = [
        ("# CAP-4 reads, CAP-5 writes", "# CAP-5 reads, CAP-4 writes"),
        ("# CAP-5 reads, CAP-4 writes", "# CAP-4 reads, CAP-5 writes"),  # sorted, but no form of before is renamed
        (
            "# spec-pyforge-steward CAP-4 reads, spec-pyforge-steward CAP-5 writes",
            "# STEWRD-CAP-5 reads, STEWRD-CAP-4 writes",
        ),
        ("# pyforge-atlas:CAP-1 reads, pap:CAP-1 writes", "# PLTFRM-CAP-1 reads, ATLAS-CAP-1 writes"),
    ]
    for old, new in swapped:
        findings = rekey_findings(_planted_diff("src/pyforge/steward/upgrade.py", [old], [new]), spec)
        assert len(findings) == 2, (old, new, findings)
    held = _planted_diff(
        "src/pyforge/steward/keys.py",
        ["# the ids: pyforge-unifying-strategy:CAP-1, pap:CAP-1"],
        ["# the ids: PLTFRM-CAP-1, UNIFY-CAP-1"],
    )
    assert rekey_findings(held, spec) == []
