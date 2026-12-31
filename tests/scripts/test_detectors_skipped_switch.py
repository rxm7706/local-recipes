"""Story 241.3 (STEWRD-CAP-218): a detector whose switch is off is listed as skipped."""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "detectors.py"
_FLAGS_REL = Path("src") / "platform" / "config" / "flags.json"
_OVERLAYS_REL = Path("src") / "platform" / "config" / "flag-overlays.json"
_GATE_KEY = "pyforge.steward.gate.prove_rows"
_DETECTOR = "prove_rows"


def _load():
    spec = importlib.util.spec_from_file_location("detectors_under_test", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _git_env() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args],
        cwd=repo,
        env=_git_env(),
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def _flags_document(variant: str) -> str:
    return json.dumps(
        {
            "flags": {
                _GATE_KEY: {
                    "state": "ENABLED",
                    "variants": {"on": True, "off": False},
                    "defaultVariant": variant,
                }
            }
        }
    )


def _write(repo: Path, rel: Path, text: str) -> None:
    path = repo.joinpath(*rel.parts)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _repo_with_origin_main_switch(tmp_path: Path, variant: str) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(repo, "config", key, value)
    _git(repo, "config", "core.hooksPath", "/dev/null")
    _write(repo, _FLAGS_REL, _flags_document(variant))
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "seed flags")
    _git(repo, "update-ref", "refs/remotes/origin/main", _git(repo, "rev-parse", "HEAD").strip())
    _git(repo, "checkout", "-q", "-b", "work")
    return repo


def test_a_detector_whose_switch_is_off_is_listed_as_skipped(monkeypatch, capsys) -> None:
    detectors = _load()
    target = "flag_gate_check"
    monkeypatch.setattr(detectors, "_detector_enabled", lambda name: name != target)
    monkeypatch.setattr(
        detectors,
        "_run_detectors_and_sources",
        lambda selected, timeout, jobs, scope: [
            {
                "name": item["name"],
                "path": item["path"],
                "status": "pass",
                "rc": 0,
                "secs": 0.0,
                "summary": "ok",
                "output": "",
            }
            for item in selected
        ],
    )
    monkeypatch.setattr("sys.argv", ["detectors.py", "--scope", "repo", "--json"])
    code = detectors.main()
    payload = json.loads(capsys.readouterr().out)
    skipped = [row for row in payload["results"] if row["name"] == target]
    assert skipped, payload["results"]
    assert skipped[0]["status"] == "skipped"
    ran = [row["name"] for row in payload["results"] if row["status"] != "skipped"]
    assert target not in ran
    assert code == 0


def test_skip_listing_reads_the_origin_main_switch_not_the_working_tree(tmp_path: Path, monkeypatch) -> None:
    """A branch cannot turn a detector off only in its own flags.json."""
    detectors = _load()
    repo = _repo_with_origin_main_switch(tmp_path, "on")
    _write(repo, _FLAGS_REL, _flags_document("off"))
    monkeypatch.setattr(detectors, "ROOT", repo)
    assert detectors._detector_enabled(_DETECTOR) is True


def test_skip_listing_honours_an_origin_main_switch_that_is_off(tmp_path: Path, monkeypatch) -> None:
    detectors = _load()
    repo = _repo_with_origin_main_switch(tmp_path, "off")
    _write(repo, _FLAGS_REL, _flags_document("on"))
    monkeypatch.setattr(detectors, "ROOT", repo)
    assert detectors._detector_enabled(_DETECTOR) is False


def test_a_missing_origin_main_switch_reads_on(tmp_path: Path, monkeypatch) -> None:
    detectors = _load()
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(repo, "config", key, value)
    _git(repo, "config", "core.hooksPath", "/dev/null")
    (repo / "README").write_text("seed\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "seed")
    _git(repo, "update-ref", "refs/remotes/origin/main", _git(repo, "rev-parse", "HEAD").strip())
    monkeypatch.setattr(detectors, "ROOT", repo)
    assert detectors._detector_enabled(_DETECTOR) is True
