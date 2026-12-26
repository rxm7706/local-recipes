"""Story 168.2 (STEWRD-CAP-203): ``steward session check`` reports a machine's departures from the repository's policy.

Behind the flag ``pyforge.steward.machine_baseline`` the check gains three advisory rows after its eight:
``machine-allows``, ``machine-guards`` and ``machine-only-denials``. They never change its exit code (the eight rows'
convention: a finding that informs and never gates), and with the flag off the check prints exactly its eight rows.
Every test runs against a fixture checkout and a fixture home folder given through ``HOME``.
"""

from __future__ import annotations

import json
import subprocess
from collections.abc import Callable
from pathlib import Path

import pytest
from machine_baseline_testkit import _checkout, _clean_home, _dirty_home

from pyforge.steward.cli import EXIT_FAILED, EXIT_OK, main
from pyforge.steward.session import SessionFinding, format_session_report, gather_session_findings

_EIGHT = (
    "pixi-guild",
    "bmad-method",
    "token-kit",
    "gh-auth",
    "codegraph-index",
    "ticket-store",
    "scribe-recall",
    "git-hooks",
)
_THREE = ("machine-allows", "machine-guards", "machine-only-denials")


@pytest.fixture
def stub_the_eight(monkeypatch: pytest.MonkeyPatch) -> Callable[[bool], None]:
    """Replace the eight probes with fixed answers, so a test reads only what the baseline rows add."""

    def _stub(*, ok: bool) -> None:
        stub = SessionFinding(name="stub", ok=ok, detail="stubbed", remedy=None if ok else "fix")
        for probe in (
            "_pixi_guild_finding",
            "_bmad_method_finding",
            "_scribe_reachability_finding",
            "_git_hooks_finding",
        ):
            monkeypatch.setattr(f"pyforge.steward.session.{probe}", lambda *_a, _s=stub, **_k: _s)
        monkeypatch.setattr("pyforge.steward.session._gh_auth_finding", lambda **_k: stub)
        monkeypatch.setattr("pyforge.steward.session._ticket_store_finding", lambda **_k: stub)
        monkeypatch.setattr("pyforge.steward.session._seed_kit_findings", lambda _root: (stub, stub))

    return _stub


def _session_check(root: Path, capsys: pytest.CaptureFixture[str], *flags: str) -> tuple[int, str]:
    code = main(["session", "check", "--repo", str(root), *flags])
    captured = capsys.readouterr()
    return code, captured.out or captured.err


def _fixture_machine(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, *, dirty: bool) -> Path:
    root, home = _checkout(tmp_path), tmp_path / "home"
    (_dirty_home if dirty else _clean_home)(home, root)
    monkeypatch.setenv("HOME", str(home))
    return root


def test_with_the_flag_off_the_check_prints_exactly_its_eight_rows_and_never_reads_the_home(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    stub_the_eight: Callable[..., None],
) -> None:
    stub_the_eight(ok=True)
    baseline_flag(False)
    root = _fixture_machine(tmp_path, monkeypatch, dirty=True)
    monkeypatch.setattr(
        "pyforge.steward.machine_baseline.baseline_rows", lambda *_a, **_k: pytest.fail("read the home")
    )

    code, out = _session_check(root, capsys, "--json")

    assert code == EXIT_OK
    payload = json.loads(out)
    assert len(payload["findings"]) == 8
    assert all(set(finding) == {"name", "ok", "detail", "remedy"} for finding in payload["findings"])
    assert "machine-" not in out


def test_with_the_flag_on_the_three_rows_follow_the_eight_in_order(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    baseline_flag: Callable[[bool], None],
) -> None:
    baseline_flag(True)
    root = _fixture_machine(tmp_path, monkeypatch, dirty=False)
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: None)
    monkeypatch.setattr(
        "pyforge.steward.session._run_seed_check", lambda _root: (_ for _ in ()).throw(OSError("no kit"))
    )
    monkeypatch.setattr(
        "pyforge.steward.upgrade._run_bmad_drift_task",
        lambda repo, runner=None: type("R", (), {"ok": True, "detail": "ok"})(),
    )

    names = [finding.name for finding in gather_session_findings(root=root)]

    assert names[:8] == list(_EIGHT)
    assert names[8:] == list(_THREE)


def test_the_exit_code_with_the_departures_equals_the_exit_code_without_them(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    stub_the_eight: Callable[..., None],
) -> None:
    baseline_flag(True)
    for eight_ok, expected in ((True, EXIT_OK), (False, EXIT_FAILED)):
        stub_the_eight(ok=eight_ok)
        codes = []
        for dirty in (False, True):
            root = _fixture_machine(tmp_path / f"{eight_ok}-{dirty}", monkeypatch, dirty=dirty)
            code, out = _session_check(root, capsys)
            codes.append(code)
            assert all(row in out for row in _THREE), "the rows ran, so the equal exit codes say something"
        assert codes == [expected, expected], f"eight rows ok={eight_ok}"


def test_the_dirty_machine_is_reported_by_name_under_its_rows_in_text(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    stub_the_eight: Callable[..., None],
) -> None:
    baseline_flag(True)
    stub_the_eight(ok=True)
    root = _fixture_machine(tmp_path, monkeypatch, dirty=True)

    code, out = _session_check(root, capsys)

    assert code == EXIT_OK
    assert out.rstrip().endswith("steward session check: PASS")
    lines = out.splitlines()
    for row in _THREE:
        assert any(line.startswith(f"  WARN {row}: ") for line in lines), row
    assert "       - Antigravity ~/.gemini/antigravity-cli/settings.json: command(git push origin main)" in out
    assert 'Bash(pkill -f "tail -f")' in out and "Bash(scripts/shared-launcher pyforge-herald *)" in out
    assert "       - folder trust (Claude Code): this checkout is not trusted" in out
    assert "operator step: start Claude Code here and accept its trust prompt" in out
    assert "       - attribution (Claude Code): the harness adds its own commit and pull-request attribution" in out
    assert "Bash(rm -rf /)" in out
    assert "       remedy: remove the allow from that file by hand" in out
    assert str(tmp_path) not in out, "a home path is shown as ~"


def test_a_clean_machine_reports_each_of_the_three_rows_ok_with_nothing_listed(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    stub_the_eight: Callable[..., None],
) -> None:
    baseline_flag(True)
    stub_the_eight(ok=True)
    root = _fixture_machine(tmp_path, monkeypatch, dirty=False)

    code, out = _session_check(root, capsys, "--json")

    assert code == EXIT_OK
    findings = {finding["name"]: finding for finding in json.loads(out)["findings"]}
    for row in _THREE:
        assert findings[row]["ok"] is True and findings[row]["items"] == [] and findings[row]["remedy"] is None
        assert findings[row]["advisory"] is True
    text_code, text = _session_check(root, capsys)
    assert text_code == EXIT_OK
    assert "WARN" not in text and "       - " not in text


def test_the_json_report_marks_the_three_rows_advisory_and_lists_their_items(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    stub_the_eight: Callable[..., None],
) -> None:
    baseline_flag(True)
    stub_the_eight(ok=True)
    root = _fixture_machine(tmp_path, monkeypatch, dirty=True)

    code, out = _session_check(root, capsys, "--json")

    payload = json.loads(out)
    assert code == EXIT_OK and payload["ok"] is True
    rows = {finding["name"]: finding for finding in payload["findings"]}
    assert all(rows[name]["ok"] is False and rows[name]["advisory"] is True for name in _THREE)
    assert len(rows["machine-allows"]["items"]) == 4
    assert not any("advisory" in finding for finding in payload["findings"][:8])


def test_a_policy_that_cannot_be_read_is_an_advisory_row_and_not_a_failed_check(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    stub_the_eight: Callable[..., None],
) -> None:
    baseline_flag(True)
    stub_the_eight(ok=True)
    root = _checkout(tmp_path, policy="[[file\n")
    monkeypatch.setenv("HOME", str(tmp_path / "home"))

    code, out = _session_check(root, capsys)

    assert code == EXIT_OK
    assert "WARN machine-allows: not evaluated: docs/governance/machine-baseline.toml cannot be read" in out


def test_the_text_report_shows_an_advisory_row_as_warn_and_counts_it_for_nothing() -> None:
    findings = (
        SessionFinding(name="a", ok=True, detail="fine"),
        SessionFinding(name="b", ok=False, detail="2 found", remedy="fix it", advisory=True, items=("one", "two")),
    )

    text = format_session_report(findings, as_json=False)

    assert "  WARN b: 2 found" in text and "       - one\n       - two" in text and "       remedy: fix it" in text
    assert text.endswith("steward session check: PASS")
    assert json.loads(format_session_report(findings, as_json=True))["ok"] is True


def test_the_check_reads_the_checkout_it_is_pointed_at_not_the_one_it_runs_in(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, baseline_flag: Callable[[bool], None]
) -> None:
    baseline_flag(True)
    root = _fixture_machine(tmp_path, monkeypatch, dirty=False)
    subprocess.run(["git", "init", "-q", str(tmp_path / "elsewhere")], check=True, capture_output=True)
    monkeypatch.chdir(tmp_path / "elsewhere")
    monkeypatch.setattr("pyforge.steward.session.shutil.which", lambda _name: None)

    findings = {f.name: f for f in gather_session_findings(root=root)}

    assert findings["machine-guards"].ok is True


def _real_reader() -> bool:
    """The real flag read, past the suite's autouse stub of ``baseline_enabled`` (it defaults the flag off)."""
    from pyforge.core.flags import read_boolean

    from pyforge.steward.machine_baseline import FLAG_KEY

    return read_boolean(FLAG_KEY, default=False)


def test_a_flagd_tree_with_the_key_on_turns_the_rows_on(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The real reader, not the stub: ``pyforge.steward.machine_baseline`` at ``"on"`` reads on (the flag gate's
    two-state proof for Story 168.2, with the test below)."""
    from pyforge.testing_kit import flagd_tree

    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(flagd_tree(tmp_path, {"pyforge.steward.machine_baseline": "on"})))

    assert _real_reader() is True


def test_a_flagd_tree_with_the_key_off_turns_the_rows_off(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """``pyforge.steward.machine_baseline`` at ``"off"`` reads off."""
    from pyforge.testing_kit import flagd_tree

    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(flagd_tree(tmp_path, {"pyforge.steward.machine_baseline": "off"})))

    assert _real_reader() is False
