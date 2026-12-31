"""Story 72.2 (SCRIBE-CAP-52): live team memory matches the CI merge gate.

Reads the live hubs and records under ``.agents/memory/``. A record another live
record names in ``supersedes:`` is not live. Dated rulings stay as written.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from pyforge.scribe.models import parse_capture_file

pytestmark = pytest.mark.live_tree

_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
_SUPERSEDES = re.compile(r'^supersedes:\s*"?([^"\n]+)"?\s*$', re.MULTILINE)
_REQUIRES_FULL_PREFLIGHT_BEFORE_PUSH = re.compile(
    r"before pushing.{0,80}(run|replicate).{0,60}full"
    r"|"
    r"run the full preflight.{0,80}before pushing"
    r"|"
    r"run the full preflight.{0,40}push"
    r"|"
    r"full preflight only after.{0,80}never push"
    r"|"
    r"never push between"
    r"|"
    r"full pr-preflight exit 0"
    r"|"
    r"one full run per review round"
    r"|"
    r"new full run before the push"
    r"|"
    r"needs a new full run"
    r"|"
    r"Detectors receipt check refuses"
    r"|"
    r"Detectors job.{0,80}waits"
    r"|"
    r"last step waits.{0,80}preflight-full",
    re.IGNORECASE | re.DOTALL,
)


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    pytest.fail(f"{here} is not inside the repository")


def _memory() -> Path:
    return _repo_root() / ".agents" / "memory"


def _live_records() -> list[tuple[str, Path, str]]:
    records: list[tuple[str, Path, str]] = []
    for kind in ("feedback", "project", "reference"):
        folder = _memory() / kind
        for path in sorted(folder.glob("*.md")):
            records.append((f"{kind}/{path.stem}", path, path.read_text(encoding="utf-8")))
    return records


def _superseded_ids(records: list[tuple[str, Path, str]]) -> set[str]:
    named: set[str] = set()
    for _ident, _path, text in records:
        match = _FRONTMATTER.match(text)
        block = match.group(1) if match else ""
        found = _SUPERSEDES.search(block)
        if found:
            named.add(found.group(1).strip())
    return named


def _current_records() -> list[tuple[str, Path, str]]:
    records = _live_records()
    superseded = _superseded_ids(records)
    return [row for row in records if row[0] not in superseded]


def test_preflight_gates_hub_states_no_hook_denies_a_skipped_preflight() -> None:
    text = (_memory() / "hubs" / "preflight-gates.md").read_text(encoding="utf-8")
    lowered = text.lower()
    assert "no session hook denies" in lowered or "no hook denies" in lowered
    assert "skip" in lowered


def test_landing_ledger_hub_states_auto_merge_is_on() -> None:
    text = (_memory() / "hubs" / "landing-ledger.md").read_text(encoding="utf-8")
    assert "auto-merge is on" in text.lower()
    assert "auto-merge is off" not in text.lower()


def test_project_hub_records_d2_and_d3_amendments() -> None:
    text = (_memory() / "hubs" / "project.md").read_text(encoding="utf-8")
    lowered = text.lower()
    assert "d2 amended 2026-12-29" in lowered
    assert "d3 amended 2026-12-29" in lowered


def test_no_current_record_requires_a_full_preflight_before_a_push() -> None:
    from pyforge.scribe.gate_flags import team_memory_gate_enabled

    team_memory_gate_enabled()
    offenders: list[str] = []
    for ident, path, text in _current_records():
        parsed = parse_capture_file(path)
        blob = f"{parsed.description}\n{parsed.text}".replace("`", "")
        if _REQUIRES_FULL_PREFLIGHT_BEFORE_PUSH.search(blob) and not re.search(
            r"no longer|is optional|not a (merge )?condition|not a requirement|optional evidence",
            blob,
            re.IGNORECASE,
        ):
            offenders.append(f"{ident} ({path.name})")
    assert offenders == [], "live records still require a full preflight before a push: " + ", ".join(offenders)


def test_project_hub_records_the_twelve_decisions_of_2026_12_29() -> None:
    text = (_memory() / "hubs" / "project.md").read_text(encoding="utf-8")
    assert "12 decisions of 2026-12-29" in text or "twelve decisions of 2026-12-29" in text.lower()


def test_project_hub_records_the_eight_decisions_of_2026_12_30() -> None:
    text = (_memory() / "hubs" / "project.md").read_text(encoding="utf-8")
    assert "eight decisions of 2026-12-30" in text.lower() or "8 decisions of 2026-12-30" in text


def test_project_hub_records_the_mason_req_45_answer() -> None:
    text = (_memory() / "hubs" / "project.md").read_text(encoding="utf-8")
    assert "MASON-REQ-45" in text
    assert "MASON-CAP-7" in text


def test_project_hub_records_the_pending_ledger_answer() -> None:
    text = (_memory() / "hubs" / "project.md").read_text(encoding="utf-8")
    lowered = text.lower()
    assert "later-phase capabilities stay pending" in lowered
    assert "stories are minted" in lowered


def test_project_hub_records_the_three_retired_exemptions() -> None:
    text = (_memory() / "hubs" / "project.md").read_text(encoding="utf-8")
    assert "no-new-user-surface" in text
    assert "docs-only" in text
    assert "standalone-product" in text
