"""Story 46.10 — release-cadence.md is one verified runbook (CAP-37).

Meta gate: every numbered step carries a Verified pass block; the @next rehearsal
argv matches ``NEXT_REHEARSAL_ARGV`` from Story 14.10; the rehearsal disclaimer
is present; the runbook body never uses the word "improvised".
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest
from pyforge.core import planning_store

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _load_next_rehearsal_argv() -> list[str]:
    """``NEXT_REHEARSAL_ARGV`` as the unit test writes it, read as a literal: the unit module is not run, so its
    imports (``upgrade_testkit`` beside it, on no path when this file runs alone) never need to resolve."""
    unit_path = Path(__file__).resolve().parents[1] / "unit" / "test_upgrade_next_rehearsal.py"
    tree = ast.parse(unit_path.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "NEXT_REHEARSAL_ARGV" for target in node.targets
        ):
            argv = ast.literal_eval(node.value)
            assert isinstance(argv, list) and all(isinstance(token, str) for token in argv)
            return argv
    raise AssertionError(f"{unit_path.name} assigns no NEXT_REHEARSAL_ARGV literal")


# Story 165.5: the companion is reached through the resolver.
RUNBOOK_RELATIVE = (
    planning_store.initiative_dir(Path(), "steward") / "pyforge-steward" / "release-cadence.md"
).as_posix()


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _runbook_text(root: Path) -> str:
    return (root / RUNBOOK_RELATIVE).read_text(encoding="utf-8")


def _numbered_steps_section(text: str) -> str:
    match = re.search(
        r"(?ms)^## Steps \(owner → verb → gate\)\n(.*?)(?=^## The `@next` rehearsal|\Z)",
        text,
    )
    if not match:
        raise AssertionError("could not locate Steps section in release-cadence.md")
    return match.group(1)


def _next_rehearsal_section(text: str) -> str:
    match = re.search(
        r"(?ms)^## The `@next` rehearsal.*?\n(.*?)(?=^## Watches|\Z)",
        text,
    )
    if not match:
        raise AssertionError("could not locate @next rehearsal section")
    return match.group(1)


def _argv_fence_tokens(section: str) -> list[str]:
    fence_match = re.search(r"```text\n(.*?)```", section, re.DOTALL)
    if not fence_match:
        raise AssertionError("@next section missing ```text argv fence")
    raw = fence_match.group(1)
    flattened = re.sub(r"\\\s*\n\s*", " ", raw)
    tokens: list[str] = []
    for line in flattened.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        tokens.extend(re.findall(r'"[^"]+"|<[^>]+>|[^\s]+', line))
    return [t.strip('"') for t in tokens]


def _normalize_argv_token(token: str) -> str:
    """Placeholders in the runbook may differ in wrapper form; compare semantic tokens."""
    if token.startswith("<") and token.endswith(">"):
        return token.lower()
    return token


@pytest.fixture(scope="module")
def runbook_text() -> str:
    return _runbook_text(_repo_root())


def test_each_numbered_step_has_verified_pass(runbook_text: str) -> None:
    steps_body = _numbered_steps_section(runbook_text)
    for step_num in range(1, 10):
        pattern = rf"(?ms)^{step_num}\.\s+\*\*.*?Verified pass"
        assert re.search(pattern, steps_body), f"step {step_num} missing a Verified pass block in release-cadence.md"


def test_verified_pass_blocks_name_owner_command_exit(runbook_text: str) -> None:
    """Each block, from its heading to its evidence, names an owner and the exit code of what the owner ran."""
    blocks = [block.split("evidence:", 1)[0] for block in runbook_text.split("**Verified pass")[1:]]
    assert len(blocks) >= 9, f"expected a Verified pass block for each of the nine steps, found {len(blocks)}"
    named = re.compile(r"\):\*\* owner \*\*\w+\*\*.*?\|.*?\bexit\s+\*\*\d+\*\*", re.DOTALL)
    silent = [block.splitlines()[0] for block in blocks if named.search(block) is None]
    assert silent == [], f"Verified pass blocks that name no owner or no exit code: {silent}"


def test_next_rehearsal_argv_matches_next_rehearsal_argv_constant(runbook_text: str) -> None:
    section = _next_rehearsal_section(runbook_text)
    fence_tokens = [_normalize_argv_token(t) for t in _argv_fence_tokens(section)]
    expected = [_normalize_argv_token(t) for t in _load_next_rehearsal_argv()]
    assert fence_tokens == expected, f"runbook argv {fence_tokens!r} != NEXT_REHEARSAL_ARGV {expected!r}"


def test_next_rehearsal_disclaims_live_proof(runbook_text: str) -> None:
    section = _next_rehearsal_section(runbook_text)
    lowered = section.lower()
    assert "not live proof" in lowered or "report-only" in lowered
    assert "does not flip" in lowered or "does **not** flip" in section.lower()
    assert "spec-bmad-method-core-upgrade" in section


def test_runbook_body_has_no_improvised_wording(runbook_text: str) -> None:
    assert "improvis" not in runbook_text.lower(), (
        'release-cadence.md must not contain "improvised" — use Verified pass blocks instead'
    )
