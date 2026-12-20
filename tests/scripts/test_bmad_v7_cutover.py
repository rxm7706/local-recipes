"""Steward Story 165.9 (STEWRD-CAP-199): the cutover's Deps check and its Tier-3 copy, ``scripts/bmad_v7_cutover.py``.

The copy runs on scratch git repositories under ``tmp_path``, laid as the primary checkout lays its Tier-3 folders
(``pyforge.core.planning_store.execution_dir``), and writes to a parent folder outside them. The Then this file holds:
the copy verifies by file count and digest, exits 1 on a planted difference, and writes nothing inside the
repository. The Deps check reads a ticket tree through a stubbed reader, and once the real one.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.core.ticket_tree import TicketRow

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "bmad_v7_cutover.py"
CORE_SRC = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src"
DATE = "2026-12-18"


def _load():
    spec = importlib.util.spec_from_file_location("bmad_v7_cutover_under_test", SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


m = _load()


def _git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    ).stdout


def _tier3(root: Path, station: str) -> Path:
    return planning_store.execution_dir(root, station)


def _primary(tmp_path: Path) -> Path:
    """A checkout with a tracked file, an ignore rule and three stations' Tier-3 folders (the others absent)."""
    root = tmp_path / "primary"
    root.mkdir()
    _git(root, "init", "-q")
    (root / ".gitignore").write_text(
        "_bmad-output/projects/*/implementation-artifacts/\n", encoding="utf-8"
    )
    (root / "README.md").write_text("primary\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(
        root,
        "-c",
        "user.name=t",
        "-c",
        "user.email=t@example.invalid",
        "commit",
        "-q",
        "-m",
        "seed",
    )
    files = {
        "steward": {
            "status.yaml": "a: done\n",
            "runs/r1/journal.jsonl": '{"k": 1}\n',
            "deferred-work.md": "x\n",
        },
        "marshal": {"runs/a/b/c.json": "{}\n", "feed.yaml": "f\n"},
        "doctor": {"note.txt": "n\n"},
    }
    for station, tree in files.items():
        for rel, text in tree.items():
            path = _tier3(root, station) / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    os.symlink("journal.jsonl", _tier3(root, "steward") / "runs" / "r1" / "latest")
    return root


def _snapshot(root: Path) -> dict[str, tuple[str, int, str]]:
    """Every path under ``root`` (``.git`` included), with its kind, its mode and its content's digest."""
    out: dict[str, tuple[str, int, str]] = {}
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        base = Path(dirpath)
        for name in dirnames + filenames:
            path = base / name
            rel = path.relative_to(root).as_posix()
            if path.is_symlink():
                out[rel] = ("link", 0, os.readlink(path))
            elif path.is_dir():
                out[rel] = ("dir", path.stat().st_mode, "")
            else:
                out[rel] = (
                    "file",
                    path.stat().st_mode,
                    hashlib.sha256(path.read_bytes()).hexdigest(),
                )
    return out


def _run(
    *args: str, cwd: Path | None = None, script: Path = SCRIPT
) -> subprocess.CompletedProcess[str]:
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in ("PYTHONDONTWRITEBYTECODE", "PYTHONPYCACHEPREFIX")
    }
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
        cwd=cwd,
        env=env,
        check=False,
    )


def _copy(root: Path, into: Path) -> tuple[subprocess.CompletedProcess[str], Path]:
    done = _run("copy", "--root", str(root), "--into", str(into), "--date", DATE)
    return done, into / DATE


# -- the copy -----------------------------------------------------------------------------------------------------


def test_the_copy_holds_every_file_and_verifies_by_count_and_digest(
    tmp_path: Path,
) -> None:
    root = _primary(tmp_path)
    done, copy = _copy(root, tmp_path / "out")
    assert done.returncode == 0, done.stdout + done.stderr
    manifest = json.loads((copy / m.MANIFEST).read_text(encoding="utf-8"))
    steward = manifest["folders"]["steward"]
    assert (
        steward["count"] == 4
        and steward["path"]
        == "_bmad-output/projects/pyforge-steward/implementation-artifacts"
    )
    assert manifest["folders"]["atlas"] == {
        "path": manifest["folders"]["atlas"]["path"],
        "files": None,
        "count": None,
        "digest": None,
    }
    assert (copy / steward["path"] / "runs" / "r1" / "latest").is_symlink()
    assert (copy / steward["path"] / "runs" / "r1" / "journal.jsonl").read_text(
        encoding="utf-8"
    ) == '{"k": 1}\n'
    assert manifest["head"] == _git(root, "rev-parse", "HEAD").strip()
    again = _run("verify", "--copy", str(copy), "--root", str(root))
    assert again.returncode == 0, again.stdout + again.stderr


def _own(tmp_path: Path) -> Path:
    """A checkout that holds the script and the pyforge-core it loads, as this one does, and no bytecode cache."""
    own = tmp_path / "own"
    shutil.copytree(
        CORE_SRC,
        own / "src" / "shared" / "packages" / "pyforge-core" / "src",
        ignore=shutil.ignore_patterns("__pycache__"),
    )
    (own / "scripts").mkdir()
    shutil.copy2(SCRIPT, own / "scripts" / SCRIPT.name)
    _git(own, "init", "-q")
    return own


def test_the_copy_writes_nothing_inside_the_repository(tmp_path: Path) -> None:
    """Nothing changes in the checkout it copies, nor in the checkout that holds the script (no bytecode cache)."""
    root = _primary(tmp_path)
    own = _own(tmp_path)
    before_root, before_own = _snapshot(root), _snapshot(own)
    done = _run(
        "copy",
        "--root",
        str(root),
        "--into",
        str(tmp_path / "out"),
        "--date",
        DATE,
        script=own / "scripts" / SCRIPT.name,
        cwd=root,
    )
    assert done.returncode == 0, done.stdout + done.stderr
    verified = _run(
        "verify",
        "--copy",
        str(tmp_path / "out" / DATE),
        "--root",
        str(root),
        script=own / "scripts" / SCRIPT.name,
        cwd=root,
    )
    assert verified.returncode == 0, verified.stdout + verified.stderr
    assert _snapshot(root) == before_root
    assert _snapshot(own) == before_own


@pytest.mark.parametrize("inside", ["root", "tier3", "own"])
def test_a_destination_inside_a_checkout_is_refused(
    tmp_path: Path, inside: str
) -> None:
    """The checkout it copies, its Tier-3 folder, and the checkout that holds the script are each refused."""
    root = _primary(tmp_path)
    own = _own(tmp_path)
    into = {
        "root": root / "backup",
        "tier3": _tier3(root, "steward"),
        "own": own / "backup",
    }[inside]
    before_root, before_own = _snapshot(root), _snapshot(own)
    done = _run(
        "copy",
        "--root",
        str(root),
        "--into",
        str(into),
        "--date",
        DATE,
        script=own / "scripts" / SCRIPT.name,
    )
    assert done.returncode == 2, done.stdout + done.stderr
    assert "inside the checkout" in done.stderr
    assert _snapshot(root) == before_root
    assert _snapshot(own) == before_own


def _other_checkout(tmp_path: Path, how: str) -> Path:
    """A git work tree that is neither the copied checkout nor the one holding the script: a checkout, or a worktree."""
    other = tmp_path / "elsewhere" / "other"
    other.mkdir(parents=True)
    _git(other, "init", "-q")
    if how == "worktree":
        (other / "f.txt").write_text("f\n", encoding="utf-8")
        _git(other, "add", "-A")
        _git(
            other,
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@example.invalid",
            "commit",
            "-q",
            "-m",
            "seed",
        )
        wt = tmp_path / "elsewhere" / "worktree"
        _git(other, "worktree", "add", "-q", "-b", "side", str(wt))
        assert (wt / ".git").is_file()  # a worktree's .git is a file, not a folder
        return wt
    return other


@pytest.mark.parametrize("how", ["checkout", "worktree"])
@pytest.mark.parametrize("below", ["backup", "a/b/c"])
def test_a_destination_inside_any_other_git_work_tree_is_refused(
    tmp_path: Path, how: str, below: str
) -> None:
    """Outside every checkout, as the runbook says: a checkout or worktree the script knows nothing of counts too."""
    root = _primary(tmp_path)
    other = _other_checkout(tmp_path, how)
    before_root, before_other = _snapshot(root), _snapshot(other)
    done = _run(
        "copy",
        "--root",
        str(root),
        "--into",
        str(other / below),
        "--date",
        DATE,
    )
    assert done.returncode == 2, done.stdout + done.stderr
    assert "inside the git work tree" in done.stderr
    assert _snapshot(root) == before_root
    assert _snapshot(other) == before_other


def test_a_destination_beside_a_git_work_tree_is_accepted(tmp_path: Path) -> None:
    """The walk up stops at the first work tree, so a sibling folder of a checkout is not inside it."""
    root = _primary(tmp_path)
    other = _other_checkout(tmp_path, "checkout")
    done, copy = _copy(root, other.parent / "copies")
    assert done.returncode == 0, done.stdout + done.stderr
    assert copy.is_dir()


def _plant(copy: Path, how: str) -> str:
    folder = copy / "_bmad-output/projects/pyforge-steward/implementation-artifacts"
    if how == "changed":
        (folder / "status.yaml").write_text("a: in-progress\n", encoding="utf-8")
        return "status.yaml: digest"
    if how == "extra":
        (folder / "stray.txt").write_text("s\n", encoding="utf-8")
        return "stray.txt: not in the copy's manifest"
    if how == "missing":
        (folder / "deferred-work.md").unlink()
        return "deferred-work.md: missing"
    (folder / "runs" / "r1" / "latest").unlink()
    os.symlink("elsewhere", folder / "runs" / "r1" / "latest")
    return "runs/r1/latest: digest"


@pytest.mark.parametrize("how", ["changed", "extra", "missing", "relinked"])
def test_a_planted_difference_in_the_copy_exits_1_naming_the_file(
    tmp_path: Path, how: str
) -> None:
    root = _primary(tmp_path)
    done, copy = _copy(root, tmp_path / "out")
    assert done.returncode == 0, done.stdout + done.stderr
    named = _plant(copy, how)
    verified = _run("verify", "--copy", str(copy))
    assert verified.returncode == 1, verified.stdout + verified.stderr
    assert named in verified.stdout
    if how in ("extra", "missing"):
        assert "file(s), not 4" in verified.stdout


def test_a_planted_difference_in_the_live_folders_exits_1(tmp_path: Path) -> None:
    root = _primary(tmp_path)
    done, copy = _copy(root, tmp_path / "out")
    assert done.returncode == 0, done.stdout + done.stderr
    (_tier3(root, "marshal") / "feed.yaml").write_text("g\n", encoding="utf-8")
    (_tier3(root, "atlas") / "new.txt").parent.mkdir(parents=True)
    (_tier3(root, "atlas") / "new.txt").write_text("n\n", encoding="utf-8")
    verified = _run("verify", "--copy", str(copy), "--root", str(root))
    assert verified.returncode == 1, verified.stdout + verified.stderr
    assert (
        "pyforge-marshal/implementation-artifacts/feed.yaml: digest" in verified.stdout
    )
    assert (
        "pyforge-atlas/implementation-artifacts: present, but absent where it was copied from"
        in verified.stdout
    )


def test_a_copy_that_differs_from_its_source_exits_1(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """A file that changes while it is copied (a live writer) is named: the copy step itself verifies."""
    root = _primary(tmp_path)

    def corrupting_copy(src: str, dst: str) -> object:
        out = shutil.copy2(src, dst)
        if src.endswith("feed.yaml"):
            Path(dst).write_text("corrupt\n", encoding="utf-8")
        return out

    monkeypatch.setattr(m, "_copy_file", corrupting_copy)
    assert (
        m.main(
            [
                "copy",
                "--root",
                str(root),
                "--into",
                str(tmp_path / "out"),
                "--date",
                DATE,
            ]
        )
        == 1
    )
    assert "feed.yaml: digest" in capsys.readouterr().out


@pytest.mark.parametrize(
    "case", ["no-git", "taken", "no-manifest", "bad-manifest", "unknown-station"]
)
def test_it_exits_2_when_it_cannot_run(tmp_path: Path, case: str) -> None:
    if case == "no-git":
        plain = tmp_path / "plain"
        plain.mkdir()
        done = _run(
            "copy",
            "--root",
            str(plain),
            "--into",
            str(tmp_path / "out"),
            "--date",
            DATE,
        )
    elif case == "taken":
        root = _primary(tmp_path)
        (tmp_path / "out" / DATE).mkdir(parents=True)
        (tmp_path / "out" / DATE / "earlier.txt").write_text("e\n", encoding="utf-8")
        done = _run(
            "copy", "--root", str(root), "--into", str(tmp_path / "out"), "--date", DATE
        )
    else:
        copy = tmp_path / "out" / DATE
        copy.mkdir(parents=True)
        if case == "bad-manifest":
            (copy / m.MANIFEST).write_text("{not json", encoding="utf-8")
        elif case == "unknown-station":
            (copy / m.MANIFEST).write_text(
                json.dumps(
                    {"schema": 1, "folders": {"nobody": {"path": "x", "files": None}}}
                ),
                encoding="utf-8",
            )
        done = _run("verify", "--copy", str(copy))
    assert done.returncode == 2, done.stdout + done.stderr
    assert "cannot run" in done.stderr


def test_restore_puts_the_copy_back_and_moves_later_writes_aside(
    tmp_path: Path,
) -> None:
    """The way back: what was written after the copy is kept beside the copy, never lost; an absent folder stays so."""
    root = _primary(tmp_path)
    done, copy = _copy(root, tmp_path / "out")
    assert done.returncode == 0, done.stdout + done.stderr
    (_tier3(root, "steward") / "written-after-the-merge.md").write_text(
        "v7\n", encoding="utf-8"
    )
    (_tier3(root, "marshal") / "feed.yaml").unlink()
    _tier3(root, "warden").mkdir(parents=True)
    (_tier3(root, "warden") / "late.txt").write_text("l\n", encoding="utf-8")
    restored = _run("restore", "--copy", str(copy), "--root", str(root))
    assert restored.returncode == 0, restored.stdout + restored.stderr
    assert _run("verify", "--copy", str(copy), "--root", str(root)).returncode == 0
    assert not _tier3(root, "warden").exists()
    displaced = [p for p in copy.iterdir() if p.name.startswith("displaced-")]
    assert len(displaced) == 1
    kept = (
        displaced[0]
        / "_bmad-output/projects/pyforge-steward/implementation-artifacts/written-after-the-merge.md"
    )
    assert kept.read_text(encoding="utf-8") == "v7\n"
    assert (
        displaced[0]
        / "_bmad-output/projects/pyforge-warden/implementation-artifacts/late.txt"
    ).is_file()


@pytest.mark.parametrize("station", ["doctor", "marshal", "steward", "warden"])
def test_restore_refuses_a_live_folder_that_is_a_link_before_it_moves_any_other(
    tmp_path: Path, station: str
) -> None:
    """A refusal leaves everything as it was: no station is moved aside first, and no displaced directory is made."""
    root = _primary(tmp_path)
    done, copy = _copy(root, tmp_path / "out")
    assert done.returncode == 0, done.stdout + done.stderr
    live = _tier3(root, station)
    elsewhere = tmp_path / "elsewhere"
    if live.exists():
        shutil.move(str(live), str(elsewhere))
    else:
        elsewhere.mkdir()
    live.parent.mkdir(parents=True, exist_ok=True)
    os.symlink(elsewhere, live)
    before_root, before_copy = _snapshot(root), _snapshot(copy)
    restored = _run("restore", "--copy", str(copy), "--root", str(root))
    assert restored.returncode == 2, restored.stdout + restored.stderr
    assert "is a link" in restored.stderr
    assert _snapshot(root) == before_root
    assert _snapshot(copy) == before_copy
    assert not [p for p in copy.iterdir() if p.name.startswith("displaced-")]


def test_restore_refuses_a_copy_that_does_not_match_its_manifest(
    tmp_path: Path,
) -> None:
    root = _primary(tmp_path)
    done, copy = _copy(root, tmp_path / "out")
    assert done.returncode == 0, done.stdout + done.stderr
    _plant(copy, "changed")
    (_tier3(root, "doctor") / "note.txt").write_text("later\n", encoding="utf-8")
    restored = _run("restore", "--copy", str(copy), "--root", str(root))
    assert restored.returncode == 1, restored.stdout + restored.stderr
    assert "nothing restored" in restored.stdout
    assert (_tier3(root, "doctor") / "note.txt").read_text(
        encoding="utf-8"
    ) == "later\n"


# -- deps ---------------------------------------------------------------------------------------------------------


def _row(
    ref: str, status: str, *, after: tuple[str, ...] = (), notes: tuple[str, ...] = ()
) -> TicketRow:
    return TicketRow(
        ref=ref,
        title=f"Story {ref}",
        type="story",
        v6_key=None,
        status=status,
        after=after,
        notes=notes,
    )


def _tree(statuses: dict[str, dict[str, str]]):
    me = _row(
        "165.9",
        "in-progress",
        after=("165.1",),
        notes=("needs: marshal:139.*", "needs: herald:74.1", "a note that is no need"),
    )

    def read(root: Path, station: str) -> list[TicketRow]:
        rows = [_row(ref, status) for ref, status in statuses.get(station, {}).items()]
        return [me, *rows] if station == "steward" else rows

    return read


@pytest.mark.parametrize(
    ("statuses", "code", "named"),
    [
        (
            {
                "steward": {"165.1": "done"},
                "marshal": {"139.1": "done", "139.24": "planned"},
                "herald": {"74.1": "done", "74.6": "blocked"},
            },
            0,
            "deps: ok, 3 of the 4 Stories Story 165.9 names read done, and marshal 139.24 runs after the merge",
        ),
        (
            {
                "steward": {"165.1": "done"},
                "marshal": {"139.1": "done", "139.24": "done"},
                "herald": {"74.1": "done", "74.6": "blocked"},
            },
            0,
            "deps: ok, each of the 4 Stories Story 165.9 names reads done\n",
        ),
        (
            {
                "steward": {"165.1": "done"},
                "marshal": {"139.1": "in-review", "139.24": "planned"},
                "herald": {"74.1": "done", "74.6": "blocked"},
            },
            1,
            "marshal 139.1: in-review, not done",
        ),
        (
            {
                "steward": {"165.1": "blocked"},
                "marshal": {"139.1": "done", "139.24": "done"},
                "herald": {"74.1": "done", "74.6": "done"},
            },
            1,
            "steward 165.1: blocked, not done",
        ),
        (
            {
                "steward": {"165.1": "done"},
                "marshal": {"139.1": "done", "139.24": "planned"},
                "herald": {"74.6": "blocked"},
            },
            2,
            "herald:74.1, which herald's ticket tree does not hold",
        ),
    ],
    ids=[
        "all-done-but-139.24",
        "all-done",
        "a-marshal-story-in-review",
        "a-steward-dep-blocked",
        "a-named-story-missing",
    ],
)
def test_deps_reads_every_story_the_entry_names(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    statuses: dict[str, dict[str, str]],
    code: int,
    named: str,
) -> None:
    monkeypatch.setattr(m, "read_statuses", _tree(statuses))
    assert m.main(["deps", "--root", str(REPO_ROOT)]) == code
    captured = capsys.readouterr()
    assert named in captured.out + captured.err
    if code != 2:
        assert "after the merge: marshal 139.24" in captured.out
        assert "after the merge: herald 74.6" in captured.out


def test_deps_reads_the_real_entry() -> None:
    """The live tree holds every Story the entry names: the verdict is 0 or 1, never could-not-run."""
    done = _run("deps", "--root", str(REPO_ROOT))
    assert done.returncode in (0, 1), done.stdout + done.stderr
    assert "after the merge: marshal 139.24" in done.stdout


def test_the_count_deps_prints_is_the_entry_s_own() -> None:
    """The message's numbers are the Deps the entry names (herald's 74.6 is none of them) and those that read done."""
    deps = m.resolve_deps(REPO_ROOT, {})
    refs = {(station, row.ref) for station, row in deps}
    assert ("herald", "74.6") not in refs
    not_done = {(s, r.ref) for s, r in deps if r.status != "done"}
    done = _run("deps", "--root", str(REPO_ROOT))
    if done.returncode == 0:
        assert not_done <= set(m.AFTER_THE_MERGE) & refs
        if not_done:
            assert (
                f"deps: ok, {len(deps) - len(not_done)} of the {len(deps)} Stories"
                in done.stdout
            )
        else:
            assert f"deps: ok, each of the {len(deps)} Stories" in done.stdout
