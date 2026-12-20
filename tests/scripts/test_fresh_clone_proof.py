"""The fresh-clone proof (``scripts/fresh_clone_proof.py``, steward Story 165.12, STEWRD-CAP-194).

Each test plants a small git repository under ``tmp_path`` (a tracked list of what reads Tier 3 and the readers it
names) and runs the proof's clone and checks on it, or its list check, with no network and no other checkout read.
The dispatch phase needs marshal and the live tree; the proof's own run at build and at Story 165.9 drives it.
"""

from __future__ import annotations

import json
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest
from pyforge.core import flags as core_flags
from pyforge.core import planning_store

_SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(_SCRIPTS))

import fresh_clone_proof as proof

TIER3 = planning_store.execution_dir(Path("."), "steward").as_posix()

#: A reader that requires a Tier-3 file: it opens one and fails when it is not there.
REQUIRES = f"""\
from pathlib import Path
print(Path("{TIER3}/journal.jsonl").read_text())
"""
#: A reader that creates what it needs before it writes.
CREATES = f"""\
from pathlib import Path
folder = Path("{TIER3}")
folder.mkdir(parents=True, exist_ok=True)
(folder / "journal.jsonl").write_text("{{}}\\n")
print("wrote", folder)
"""
#: A reader that degrades with a message when the folder is absent.
DEGRADES = f"""\
from pathlib import Path
folder = Path("{TIER3}")
print("no Tier-3 folder yet: nothing to read" if not folder.is_dir() else sorted(folder.iterdir()))
"""
#: A duty that dirties a tracked file.
DIRTIES = """\
from pathlib import Path
Path("tracked.txt").write_text("changed\\n")
"""
#: A reader that fails and names the Tier-3 folder in words the missing-path rule does not know.
PHRASED = f"""\
import sys
print("no journals under {TIER3}")
sys.exit(1)
"""
#: A reader that names the folder in the same words and exits 0: it informs and does not fail.
INFORMS = f"""\
print("no journals under {TIER3}")
"""
#: A reader that fails for another reason and says the folder's bare name in passing (as a deferral's quoted text does).
IN_PASSING = f"""\
import sys
print("deferred finding: the literal `{planning_store.execution_dir(Path("."), "steward").name}` is still held")
sys.exit(2)
"""
#: A reader that holds the proof's environment: no bytecode written, and a loop-home root of the proof's own.
ENV_CHECK = """\
import os
import sys
from pathlib import Path

home = Path(os.environ.get("BMAD_LOOP_HOME_ROOT", ""))
real = Path(os.environ["REAL_LOOP_HOME_ROOT"])
ok = (
    os.environ.get("PYTHONDONTWRITEBYTECODE") == "1"
    and home.name == "loop-homes"
    and home != real
    and (not home.exists() or not any(home.iterdir()))
)
sys.exit(0 if ok else 3)
"""


def _list(readers: dict[str, str], checks: list[str]) -> str:
    rows = "".join(
        textwrap.dedent(f"""
        [[reader]]
        path = "{path}"
        touch = "reads"
        handling = "{handling}"
        evidence = "{path}:1 plants it"
        """)
        for path, handling in readers.items()
    )
    runs = "".join(
        textwrap.dedent(f"""
        [[check]]
        name = "{Path(path).stem}"
        argv = ["python", "{path}"]
        """)
        for path in checks
    )
    return (
        textwrap.dedent("""\
        [search]
        terms = ["implementation-artifacts", "execution_dir"]
        include = ["**/*.py"]
        exclude = ["tests/**"]
        """)
        + rows
        + runs
    )


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args], check=False, capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr
    return result.stdout


def _plant(tmp_path: Path, files: dict[str, str], *, ignore_tier3: bool = True) -> Path:
    repo = tmp_path / "source"
    base = {
        "tracked.txt": "tracked\n",
        ".gitignore": f"{TIER3}/\n" if ignore_tier3 else "",
    }
    for rel, text in {**base, **files}.items():
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
    _git(repo, "config", "user.email", "t@example.com")
    _git(repo, "config", "user.name", "T")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "planted")
    return repo


def _prove(
    repo: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> tuple[int, str]:
    work = tmp_path / "work"
    code = proof.main(
        ["--source", str(repo), "--workdir", str(work), "--skip-dispatch"]
    )
    out = capsys.readouterr()
    assert list(work.iterdir()) == []  # its temporary directory is gone
    return code, out.out + out.err


def _untouched(repo: Path, head: str) -> None:
    assert _git(repo, "status", "--porcelain", "--ignored") == ""
    assert _git(repo, "rev-parse", "HEAD").strip() == head


def test_a_check_whose_reader_requires_a_tier3_file_is_a_finding_and_exit_1(
    tmp_path, capsys
):
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list({"requires.py": "repaired"}, ["requires.py"]),
            "requires.py": REQUIRES,
        },
    )
    head = _git(repo, "rev-parse", "HEAD").strip()
    code, out = _prove(repo, tmp_path, capsys)
    assert code == proof.EXIT_FINDING
    assert "FINDING: check requires (exit 1) names a missing Tier-3 path:" in out
    assert f"No such file or directory: '{TIER3}/journal.jsonl'" in out
    _untouched(repo, head)


def test_readers_that_create_or_degrade_pass_and_the_clone_stays_clean(
    tmp_path, capsys
):
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list(
                {"creates.py": "creates", "degrades.py": "degrades"},
                ["degrades.py", "creates.py"],
            ),
            "creates.py": CREATES,
            "degrades.py": DEGRADES,
        },
    )
    head = _git(repo, "rev-parse", "HEAD").strip()
    code, out = _prove(repo, tmp_path, capsys)
    assert code == proof.EXIT_OK, out
    assert "check degrades: exit 0" in out and "check creates: exit 0" in out
    assert "Tier 3 before the run: none" in out
    assert f"'tier3': ['{TIER3}/journal.jsonl']" in out
    assert "git status --porcelain in the clone: empty" in out
    assert "FINDING" not in out
    _untouched(repo, head)


def test_a_duty_that_leaves_the_clone_dirty_is_a_finding(tmp_path, capsys):
    repo = _plant(
        tmp_path, {proof.LIST_REL: _list({}, ["dirties.py"]), "dirties.py": DIRTIES}
    )
    code, out = _prove(repo, tmp_path, capsys)
    assert code == proof.EXIT_FINDING
    assert (
        "FINDING: git status --porcelain in the clone is not empty after the run: [' M tracked.txt']"
        in out
    )


def test_a_tier3_path_the_source_tracks_is_a_finding_before_any_check(tmp_path, capsys):
    repo = _plant(
        tmp_path,
        {proof.LIST_REL: _list({}, []), f"{TIER3}/feed.yaml": "tracked by mistake\n"},
        ignore_tier3=False,
    )
    code, out = _prove(repo, tmp_path, capsys)
    assert code == proof.EXIT_FINDING
    assert (
        f"FINDING: the clone holds Tier-3 paths before the run (tracked?): ['{TIER3}/', '{TIER3}/feed.yaml']"
        in out
    )


def test_a_failing_check_that_names_the_tier3_folder_in_other_words_is_a_finding(
    tmp_path, capsys
):
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list(
                {"phrased.py": "repaired", "informs.py": "degrades"},
                ["phrased.py", "informs.py"],
            ),
            "phrased.py": PHRASED,
            "informs.py": INFORMS,
        },
    )
    code, out = _prove(repo, tmp_path, capsys)
    assert code == proof.EXIT_FINDING
    assert (
        f"FINDING: check phrased (exit 1) names a missing Tier-3 path: no journals under {TIER3}"
        in out
    )
    assert "check informs: exit 0" in out and "FINDING: check informs" not in out


def test_a_failing_check_that_says_the_folders_bare_name_in_passing_is_not_a_finding(
    tmp_path, capsys
):
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list({"in_passing.py": "inert"}, ["in_passing.py"]),
            "in_passing.py": IN_PASSING,
        },
    )
    code, out = _prove(repo, tmp_path, capsys)
    assert code == proof.EXIT_OK, out
    assert "check in_passing: exit 2" in out and "FINDING" not in out


def test_a_check_that_cannot_start_is_a_finding_and_not_a_pass(tmp_path, capsys):
    ghost = textwrap.dedent("""
        [[check]]
        name = "ghost"
        argv = ["no-such-command-for-the-fresh-clone-proof"]
        """)
    repo = _plant(tmp_path, {proof.LIST_REL: _list({}, []) + ghost})
    code, out = _prove(repo, tmp_path, capsys)
    assert code == proof.EXIT_FINDING
    assert "FINDING: check ghost did not finish: could not run:" in out


def test_a_check_that_outlives_its_timeout_is_a_finding_and_not_a_pass(
    tmp_path, capsys
):
    slow = textwrap.dedent("""
        [[check]]
        name = "slow"
        argv = ["python", "slow.py"]
        timeout = 1
        """)
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list({}, []) + slow,
            "slow.py": "import time\ntime.sleep(60)\n",
        },
    )
    code, out = _prove(repo, tmp_path, capsys)
    assert code == proof.EXIT_FINDING
    assert "check slow: exit None" in out
    assert "FINDING: check slow did not finish: timed out after 1.0s" in out


def test_every_child_runs_with_no_bytecode_and_a_loop_home_root_of_the_proofs_own(
    tmp_path, capsys, monkeypatch
):
    real = tmp_path / "real-loop-homes"
    real.mkdir()
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(real))
    monkeypatch.setenv("REAL_LOOP_HOME_ROOT", str(real))
    monkeypatch.delenv("PYTHONDONTWRITEBYTECODE", raising=False)
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list({}, ["envcheck.py"]),
            "envcheck.py": ENV_CHECK,
        },
    )
    code, out = _prove(repo, tmp_path, capsys)
    assert code == proof.EXIT_OK, out
    assert "check envcheck: exit 0" in out


# -- the readiness guard ---------------------------------------------------------------------------------------

READINESS_KEYS = (
    "pyforge.marshal.egm_challenge",
    "pyforge.marshal.egm_dispatch_readiness",
)


def _flag_tree(root: Path, *, on: bool) -> None:
    tree = {
        "flags": {
            key: {
                "state": "ENABLED",
                "variants": {"on": True, "off": False},
                "defaultVariant": "on" if on else "off",
            }
            for key in READINESS_KEYS
        }
    }
    path = root / "src/platform/config/flags.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(tree), encoding="utf-8")


def _flag_on(key: str) -> bool:
    """Marshal's ``flag_on`` over core's reader: a broken tree reads as off."""
    try:
        return core_flags.read_boolean(key, default=False)
    except core_flags.FlagConfigError:
        return False


@pytest.mark.parametrize(
    ("clone_on", "callers_on"),
    [(True, False), (False, True)],
    ids=["clone-on", "clone-off"],
)
def test_the_readiness_guard_reads_the_flags_of_the_clone_and_not_of_the_callers_directory(
    tmp_path, monkeypatch, clone_on, callers_on
):
    clone, callers = tmp_path / "clone", tmp_path / "callers"
    _flag_tree(clone, on=clone_on)
    _flag_tree(callers, on=callers_on)
    monkeypatch.delenv("PYFORGE_FLAGS_PATH", raising=False)
    monkeypatch.chdir(callers)
    assert proof.readiness_challenge_on(clone, _flag_on, READINESS_KEYS) is clone_on
    assert Path.cwd() == callers  # the caller's directory is back


@pytest.mark.parametrize(
    ("states", "expected"),
    [
        ((True, True), True),
        ((True, False), False),
        ((False, True), False),
        ((False, False), False),
    ],
    ids=["both-on", "first-only", "second-only", "both-off"],
)
def test_the_readiness_guard_is_on_only_when_every_switch_reads_on(
    tmp_path, states, expected
):
    reads = dict(zip(READINESS_KEYS, states, strict=True))
    assert (
        proof.readiness_challenge_on(tmp_path, reads.__getitem__, READINESS_KEYS)
        is expected
    )


class _SeedReached(Exception):
    """The dispatch phase got past its readiness guard and began to seed the fixture ticket."""


@pytest.mark.parametrize(
    ("states", "refused"),
    [((True, True), True), ((True, False), False), ((False, True), False)],
    ids=["both-on", "challenge-only", "readiness-only"],
)
def test_the_dispatch_phase_stops_before_it_seeds_when_the_readiness_challenge_is_on(
    tmp_path, monkeypatch, states, refused
):
    # the dispatch phase imports marshal, which pyforge-ci (dependency-free) does not carry
    pytest.importorskip("pyforge.marshal.cli.challenge")
    clone = tmp_path / "clone"
    clone.mkdir()
    reads: list[tuple[str, Path]] = []

    def read_boolean(key: str, default: bool = False, **_: object) -> bool:
        # the real reader pins a process-wide flag provider (test-design hub), so the switches are a table here
        reads.append((key, Path.cwd()))
        return dict(zip(READINESS_KEYS, states, strict=True))[key]

    def seed(clone: Path, workdir: Path) -> str:
        raise _SeedReached

    monkeypatch.setattr("pyforge.marshal.cli.challenge.read_boolean", read_boolean)
    monkeypatch.setattr(proof, "_seed_fixture", seed)
    if refused:
        with pytest.raises(
            proof.ProofError, match="readiness challenge is switched on"
        ):
            proof.dispatch_land_mark(clone, tmp_path / "work")
    else:
        with pytest.raises(_SeedReached):
            proof.dispatch_land_mark(clone, tmp_path / "work")
    assert reads and {key for key, _ in reads} <= set(READINESS_KEYS)
    assert {where for _, where in reads} == {clone.resolve()}  # read inside the clone


def test_a_list_that_does_not_parse_cannot_run(tmp_path, capsys):
    repo = _plant(tmp_path, {proof.LIST_REL: "[search\n"})
    code, out = _prove(repo, tmp_path, capsys)
    assert code == proof.EXIT_CANNOT_RUN
    assert f"fresh-clone proof could not run: {proof.LIST_REL}:" in out


# -- the tracked list --------------------------------------------------------------------------------------------


def _check_list(repo: Path, capsys: pytest.CaptureFixture[str]) -> tuple[int, str]:
    code = proof.main(["--source", str(repo), "--check-list"])
    return code, capsys.readouterr().out


def test_the_list_check_names_a_reader_the_list_leaves_out(tmp_path, capsys):
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list({"creates.py": "creates"}, []),
            "creates.py": CREATES,
            "planted.py": "from pyforge.core.planning_store import execution_dir\n",
            "tests/test_x.py": f"P = '{TIER3}'\n",
        },
    )
    code, out = _check_list(repo, capsys)
    assert code == proof.EXIT_FINDING
    assert out.splitlines() == [
        f"planted.py: names a Tier-3 path and has no row in {proof.LIST_REL}"
    ]


def test_the_list_check_names_a_stale_row_and_a_row_without_its_story(tmp_path, capsys):
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list(
                {"requires.py": "repaired", "gone.py": "creates"}, []
            ),
            "requires.py": REQUIRES,
        },
    )
    code, out = _check_list(repo, capsys)
    assert code == proof.EXIT_FINDING
    assert out.splitlines() == [
        f"{proof.LIST_REL}: requires.py: a repaired row names the Story that repairs it (`story`)",
        f"{proof.LIST_REL}: gone.py no longer names a Tier-3 path (or is not tracked): remove its row",
    ]


def test_the_list_check_passes_on_a_complete_list(tmp_path, capsys):
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list(
                {"creates.py": "creates", "degrades.py": "degrades"}, []
            ),
            "creates.py": CREATES,
            "degrades.py": DEGRADES,
        },
    )
    assert _check_list(repo, capsys) == (proof.EXIT_OK, "")


def _row(path: str, **fields: str) -> str:
    body = {
        "touch": "reads",
        "handling": "creates",
        "evidence": f"{path}:1 plants it",
        **fields,
    }
    return "".join(
        [f'\n[[reader]]\npath = "{path}"\n']
        + [f'{key} = "{value}"\n' for key, value in body.items() if value is not None]
    )


def _list_of_rows(*rows: str) -> str:
    return _list({}, []) + "".join(rows)


def test_the_list_check_names_a_path_listed_twice(tmp_path, capsys):
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list_of_rows(_row("creates.py"), _row("creates.py")),
            "creates.py": CREATES,
        },
    )
    code, out = _check_list(repo, capsys)
    assert code == proof.EXIT_FINDING
    assert out.splitlines() == [f"{proof.LIST_REL}: creates.py is listed twice"]


def test_the_list_check_names_a_handling_and_a_touch_the_list_does_not_allow(
    tmp_path, capsys
):
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list_of_rows(
                _row("creates.py", handling="ignores", touch="peeks")
            ),
            "creates.py": CREATES,
        },
    )
    code, out = _check_list(repo, capsys)
    assert code == proof.EXIT_FINDING
    assert out.splitlines() == [
        f"{proof.LIST_REL}: creates.py: handling 'ignores' is not one of creates, degrades, repaired, inert",
        f"{proof.LIST_REL}: creates.py: touch 'peeks' is not one of reads, writes, both, inert",
    ]


def test_the_list_check_names_a_row_without_its_evidence(tmp_path, capsys):
    repo = _plant(
        tmp_path,
        {
            proof.LIST_REL: _list_of_rows(_row("creates.py", evidence=None)),
            "creates.py": CREATES,
        },
    )
    code, out = _check_list(repo, capsys)
    assert code == proof.EXIT_FINDING
    assert out.splitlines() == [
        f"{proof.LIST_REL}: creates.py: a row gives its `evidence` (path:line and why)"
    ]
