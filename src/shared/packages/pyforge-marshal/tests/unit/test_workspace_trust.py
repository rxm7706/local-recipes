"""marshal Story 136.2 (spec-pyforge-marshal CAP-306 as amended 2026-11-30; AD-11 target (e); rulings D34, D38, D47
and Story 136.7's lock): marshal writes a harness's workspace trust only for exactly the path
``dispatch_worktree_path()`` returns for the run, under the settings file's advisory lock, and fails closed.

Every case runs on a fixture settings file with the real ``LocalFs``. The writer tests run real processes that meet at
a file barrier before the lock (a barrier inside the lock would deadlock), each recording the list it read under the
lock; the control stubs the lock out and holds both processes after their read, so both read before either writes.
"""

from __future__ import annotations

import importlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from pyforge.marshal.adapters.fs_local import LocalFs
from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core import harness_profile
from pyforge.marshal.core.harness_profile import load_packaged_profiles, load_profiles

_SLUG = "pyforge-marshal"
_KEY = "136-2-an-antigravity-dispatch-profile"
_EARLIER = "/srv/already/trusted"


def _module():
    return importlib.import_module("pyforge.marshal.adapters.workspace_trust")


@pytest.fixture
def env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict[str, Path]:
    """A scratch HOME holding agy's settings file, a primary checkout, and this run's dispatch path."""
    home = tmp_path / "home"
    settings = home / ".gemini" / "antigravity-cli" / "settings.json"
    settings.parent.mkdir(parents=True)
    settings.write_text(json.dumps({"trustedWorkspaces": [_EARLIER], "theme": "dark"}, indent=2), encoding="utf-8")
    repo = tmp_path / "repo"
    repo.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("BMAD_LOOP_HOME_ROOT", raising=False)
    return {
        "home": home,
        "settings": settings,
        "repo": repo,
        "dispatch": dispatch_core.dispatch_worktree_path(repo, _SLUG, _KEY),
    }


def _trust(settings: Path):
    return harness_profile.WorkspaceTrust(settings_file=str(settings), list_key="trustedWorkspaces")


def _listed(settings: Path) -> list[str]:
    return json.loads(settings.read_text(encoding="utf-8"))["trustedWorkspaces"]


def _run(env: dict[str, Path], *, worktree: Path | None = None, trust=None, **kwargs):
    return _module().trust_dispatch_worktree(
        LocalFs(),
        trust or _trust(env["settings"]),
        worktree=worktree if worktree is not None else env["dispatch"],
        dispatch_path=env["dispatch"],
        repo_root=env["repo"],
        **kwargs,
    )


def test_workspace_trust_adds_exactly_the_dispatch_worktree_path_once(env: dict[str, Path]) -> None:
    first = _run(env)
    written = env["settings"].read_bytes()
    second = _run(env)

    assert (first.outcome, second.outcome) == ("added", "already-present")
    assert _listed(env["settings"]) == [_EARLIER, str(env["dispatch"].resolve())]
    assert env["settings"].read_bytes() == written, "a second dispatch to the same worktree writes nothing"


def test_workspace_trust_write_is_atomic_and_keeps_existing_entries(env: dict[str, Path]) -> None:
    before = env["settings"].read_text(encoding="utf-8")

    assert _run(env).outcome == "added"

    document = json.loads(env["settings"].read_text(encoding="utf-8"))
    assert document["theme"] == "dark" and document["trustedWorkspaces"][0] == _EARLIER
    backup = env["settings"].with_name("settings.json.bak")
    assert backup.read_text(encoding="utf-8") == before, "the previous file is kept beside it"
    assert sorted(p.name for p in env["settings"].parent.iterdir()) == ["settings.json", "settings.json.bak"]


def test_workspace_trust_is_journaled_in_the_run_journal(env: dict[str, Path]) -> None:
    added = _run(env).journal_payload()
    present = _run(env).journal_payload()

    for payload, outcome in ((added, "added"), (present, "already-present")):
        assert payload == {
            "worktree_path": str(env["dispatch"].resolve()),
            "settings_file": str(env["settings"]),
            "outcome": outcome,
        }
    assert dispatch_core.KIND_DISPATCH_WORKSPACE_TRUST == "dispatch-workspace-trust"


@pytest.mark.parametrize("which", ["home", "primary", "loop-home-root-set", "loop-home-root-unset", "ancestor"])
def test_workspace_trust_refuses_home_primary_checkout_loop_home_root_and_prefix(
    env: dict[str, Path], tmp_path: Path, monkeypatch: pytest.MonkeyPatch, which: str
) -> None:
    if which == "loop-home-root-set":
        monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(tmp_path / "loops"))
    target = {
        "home": env["home"],
        "primary": env["repo"],
        "loop-home-root-set": tmp_path / "loops",
        "loop-home-root-unset": env["home"] / ".bmad-loops",
        "ancestor": env["dispatch"].parent,
    }[which]
    before = env["settings"].read_bytes()

    result = _run(env, worktree=target)

    assert not result.ok and result.reason
    expected = {"home": "home directory", "primary": "primary checkout", "ancestor": "ancestor"}.get(
        which, "loop-home root"
    )
    assert expected in result.reason
    assert env["settings"].read_bytes() == before
    assert not env["settings"].with_name("settings.json.bak").exists()


def test_workspace_trust_prefix_is_a_path_component_ancestor_not_a_string_prefix(env: dict[str, Path]) -> None:
    longer = dispatch_core.dispatch_worktree_path(env["repo"], _SLUG, _KEY + "0").resolve()
    assert str(longer).startswith(str(env["dispatch"].resolve())), "the fixture really is a string prefix"
    env["settings"].write_text(json.dumps({"trustedWorkspaces": [str(longer)]}), encoding="utf-8")

    result = _run(env)

    assert result.outcome == "added"
    assert _listed(env["settings"]) == [str(longer), str(env["dispatch"].resolve())]


@pytest.mark.parametrize("content", [None, "{not json", "[]", '{"trustedWorkspaces": "one"}'])
def test_workspace_trust_missing_or_malformed_settings_refuses_dispatch(
    env: dict[str, Path], content: str | None
) -> None:
    if content is None:
        env["settings"].unlink()
    else:
        env["settings"].write_text(content, encoding="utf-8")

    result = _run(env)

    assert not result.ok and result.journal_payload()["reason"] == result.reason
    if content is None:
        assert "does not exist" in result.reason and not env["settings"].exists()
    else:
        assert "left untouched" in result.reason and env["settings"].read_text(encoding="utf-8") == content


def test_workspace_trust_run_worktree_elsewhere_refuses_dispatch(env: dict[str, Path]) -> None:
    before = env["settings"].read_bytes()

    result = _run(env, worktree=env["repo"] / ".worktrees" / "an-existing-worktree")

    assert not result.ok and "not at its dispatch path" in result.reason
    assert env["settings"].read_bytes() == before


def test_workspace_trust_expands_home_and_creates_no_directory(
    env: dict[str, Path], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    packaged = load_packaged_profiles()["antigravity"].workspace_trust
    assert packaged is not None and packaged.settings_file.startswith("~/")
    bare_home = tmp_path / "bare-home"
    bare_home.mkdir()
    cwd = tmp_path / "cwd"
    cwd.mkdir()
    monkeypatch.setenv("HOME", str(bare_home))
    monkeypatch.chdir(cwd)

    refused = _run(env, trust=packaged)

    assert not refused.ok and "does not exist" in refused.reason
    assert not (bare_home / ".gemini").exists() and not (cwd / "~").exists()

    settings = bare_home / ".gemini" / "antigravity-cli" / "settings.json"
    settings.parent.mkdir(parents=True)
    settings.write_text("{}", encoding="utf-8")
    assert _run(env, trust=packaged).outcome == "added"
    assert _listed(settings) == [str(env["dispatch"].resolve())]


# --- writers that contend -------------------------------------------------------------------------------------------

_TRUST_WORKER = """
import json
import os
import sys
import time
from pathlib import Path

from pyforge.marshal.adapters.fs_local import LocalFs
from pyforge.marshal.adapters.workspace_trust import trust_dispatch_worktree
from pyforge.marshal.core.harness_profile import WorkspaceTrust
from pyforge.marshal.ports.fs import AdvisoryLock

settings, list_key, repo, dispatch_path, barrier, parties, mode = sys.argv[1:8]
parties = int(parties)


def wait(name):
    gate = Path(barrier) / name
    gate.mkdir(parents=True, exist_ok=True)
    (gate / str(os.getpid())).touch()
    deadline = time.monotonic() + 60
    while len(list(gate.iterdir())) < parties:
        if time.monotonic() > deadline:
            sys.exit(5)
        time.sleep(0.005)


reads = []


class Recording(LocalFs):
    def read_text(self, path):
        text = super().read_text(path)
        if Path(path) == Path(settings) and not reads:
            reads.append(json.loads(text).get(list_key, []))
            if mode == "nolock":
                wait("after-read")
        return text

    if mode == "nolock":

        def acquire_advisory_lock(self, path, *, timeout_s):
            return AdvisoryLock(path=path, handle=-1)

        def release_advisory_lock(self, lock):
            pass


wait("before-lock")
result = trust_dispatch_worktree(
    Recording(),
    WorkspaceTrust(settings_file=settings, list_key=list_key),
    worktree=Path(dispatch_path),
    dispatch_path=Path(dispatch_path),
    repo_root=Path(repo),
)
print(json.dumps({"read": reads[0] if reads else None, "outcome": result.outcome, "reason": result.reason}))
"""


def _writers(env: dict[str, Path], tmp_path: Path, keys: list[str], mode: str) -> tuple[list[dict], list[str]]:
    """Run one worker process per key, all against one settings file; each worker's report and the paths."""
    paths = [str(dispatch_core.dispatch_worktree_path(env["repo"], _SLUG, key).resolve()) for key in keys]
    child_env = {**os.environ, "PYTHONPATH": os.pathsep.join(entry for entry in sys.path if entry)}
    barrier = tmp_path / f"barrier-{mode}-{len(keys)}"
    workers = [
        subprocess.Popen(
            [
                sys.executable,
                "-c",
                _TRUST_WORKER,
                str(env["settings"]),
                "trustedWorkspaces",
                str(env["repo"]),
                path,
                str(barrier),
                str(len(keys)),
                mode,
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=child_env,
        )
        for path in paths
    ]
    reports = []
    for worker in workers:
        out, err = worker.communicate(timeout=120)
        assert worker.returncode == 0, err
        reports.append(json.loads(out))
    return reports, paths


def _others_seen(reports: list[dict], paths: list[str]) -> list[int]:
    return sorted(
        sum(1 for other in paths if other != own and other in (report["read"] or []))
        for report, own in zip(reports, paths, strict=True)
    )


def test_workspace_trust_two_writers_keep_both_entries(env: dict[str, Path], tmp_path: Path) -> None:
    reports, paths = _writers(env, tmp_path, [_KEY + "-a", _KEY + "-b"], "lock")

    assert [report["outcome"] for report in reports] == ["added", "added"]
    assert set(_listed(env["settings"])) == {_EARLIER, *paths}
    assert _others_seen(reports, paths) == [0, 1], "the second writer read after the first one's rename"


def test_workspace_trust_two_writers_without_the_lock_lose_an_entry(env: dict[str, Path], tmp_path: Path) -> None:
    reports, paths = _writers(env, tmp_path, [_KEY + "-a", _KEY + "-b"], "nolock")

    assert _others_seen(reports, paths) == [0, 0], "both read before either wrote"
    final = set(_listed(env["settings"]))
    assert _EARLIER in final and len(final & set(paths)) == 1, "one writer's entry is lost"


def test_workspace_trust_three_writers_keep_every_entry(env: dict[str, Path], tmp_path: Path) -> None:
    reports, paths = _writers(env, tmp_path, [_KEY + "-a", _KEY + "-b", _KEY + "-c"], "lock")

    assert [report["outcome"] for report in reports] == ["added"] * 3
    assert set(_listed(env["settings"])) == {_EARLIER, *paths}
    assert _others_seen(reports, paths) == [0, 1, 2]


def test_workspace_trust_lock_not_acquired_refuses_dispatch(env: dict[str, Path]) -> None:
    holder = LocalFs()
    lock = holder.acquire_advisory_lock(env["settings"], timeout_s=1.0)
    before = env["settings"].read_bytes()
    try:
        result = _run(env, lock_timeout_s=0.2)
    finally:
        holder.release_advisory_lock(lock)

    assert not result.ok and "lock" in result.reason
    assert env["settings"].read_bytes() == before


def test_workspace_trust_profile_without_table_writes_nothing() -> None:
    declared = {name for name, profile in load_packaged_profiles().items() if profile.workspace_trust is not None}

    assert declared == {"antigravity"}


def test_workspace_trust_overlay_may_clear_never_set_or_change(tmp_path: Path) -> None:
    overlay = tmp_path / "_bmad-output" / "harness-profiles"
    overlay.mkdir(parents=True)
    base = '\nname = "{name}"\nbinary = "agy"\nargv = ["-p", "{{prompt}}"]\n'
    # Ruling D79: an antigravity overlay repeats the packaged [hook_listing] verbatim, since an overlay may never
    # clear it; this test varies only [workspace_trust].
    listing = '[hook_listing]\nargv = ["-p", "/hooks"]\nhook = "pyforge-session-guardrails"\nstate = "enabled"\n'
    table = '[workspace_trust]\nsettings_file = "{file}"\nlist_key = "trustedWorkspaces"\n'
    packaged = load_packaged_profiles()["antigravity"].workspace_trust
    assert packaged is not None

    (overlay / "antigravity.toml").write_text(base.format(name="antigravity") + listing, encoding="utf-8")
    profiles, errors = load_profiles(tmp_path)
    assert errors == () and profiles["antigravity"].workspace_trust is None, "an overlay may clear the table"

    (overlay / "antigravity.toml").write_text(
        base.format(name="antigravity") + listing + table.format(file=packaged.settings_file), encoding="utf-8"
    )
    profiles, errors = load_profiles(tmp_path)
    assert errors == () and profiles["antigravity"].workspace_trust == packaged, "keeping it unchanged loads"

    (overlay / "antigravity.toml").write_text(
        base.format(name="antigravity") + listing + table.format(file="/tmp/elsewhere.json"), encoding="utf-8"
    )
    profiles, errors = load_profiles(tmp_path)
    assert len(errors) == 1 and "never set or change" in errors[0]
    assert profiles["antigravity"].workspace_trust == packaged, "the change is refused, the packaged table stays"

    (overlay / "antigravity.toml").unlink()
    (overlay / "newcomer.toml").write_text(
        base.format(name="newcomer") + table.format(file="/tmp/x.json"), encoding="utf-8"
    )
    profiles, errors = load_profiles(tmp_path)
    assert len(errors) == 1 and "never set or change" in errors[0] and "newcomer" not in profiles
