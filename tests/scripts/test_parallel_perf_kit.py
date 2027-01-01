"""``evals/parallel-perf``: the kit that measures the local preflight on a machine (Story 117.59, STEWRD-CAP-175).

Each test name starts with the number of the acceptance case it covers. The shell scripts run for real against a small
git repository, with stand-ins on ``PATH`` for what would take hours or touch the machine: ``systemd-run`` writes the
files that a finished (or dead) run leaves, ``pgrep`` searches a process table the test wrote, ``pixi`` installs
nothing and ``sleep`` returns at once.
"""

from __future__ import annotations

import getpass
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import time
import tomllib
from pathlib import Path
from typing import Any

import pytest

from pyforge.testing_kit.flags import flagd_tree

REPO_ROOT = Path(__file__).resolve().parents[2]
PERF = REPO_ROOT / "evals" / "parallel-perf"
FLAG = "pyforge.steward.parallel_perf_kit"
CLONES = "abcd"

pytestmark = pytest.mark.skipif(sys.platform != "linux", reason="the kit's timed runs need Linux")

_STUBS = {
    "uname": '#!/bin/sh\necho "${FAKE_UNAME:-Linux}"\n',
    "sleep": "#!/bin/sh\nexit 0\n",
    "powerprofilesctl": "#!/bin/sh\necho balanced\n",
    # Like pixi, it may read its stdin: a loop that feeds it the list of clones then loses the rest of that list.
    "pixi": '#!/bin/sh\necho "pixi $*" >> "$FAKE_LOG"\ncat > /dev/null\n',
    # `pgrep -f PATTERN` over the test's own process table.
    "pgrep": '#!/bin/sh\nexec grep -qE -e "$2" "$FAKE_PS"\n',
    "systemctl": (
        '#!/bin/sh\necho "systemctl $*" >> "$FAKE_LOG"\nstate="${FAKE_STATE:-inactive}"\n'
        'case "$*" in *show*) echo "$state";; *is-active*) [ "$state" = active ];; esac\n'
    ),
    "systemd-run": f"""#!{sys.executable}
import datetime, json, os, pathlib, re, sys, time

args = sys.argv[1:]
option = lambda name: next(a.split("=", 1)[1] for a in args if a.startswith(name + "="))
unit, clone = option("--unit").removeprefix("parallel-perf-"), pathlib.Path(option("--working-directory"))
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write("systemd-run " + " ".join(args[:-1]) + "\\n")
base = re.search(r"'([^']+)\\.start'", args[-1]).group(1)
write = lambda ext, text: pathlib.Path(f"{{base}}.{{ext}}").write_text(text + "\\n")
write("start", str(time.time()))
write("log", "a line that names " + os.environ["HOME"])
if os.environ.get("FAKE_STATE") == "active" or unit in os.environ.get("FAKE_DEAD", "").split():
    sys.exit()
if unit not in os.environ.get("FAKE_NO_JOURNAL", "").split():
    lane = {{"task": "pyforge-x-test", "environment": "pyforge-x", "status": "ok", "seconds": 2.0, "cpu_seconds": 3.0,
            "log": os.environ["HOME"], "host": {socket.gethostname()!r}, "user": {getpass.getuser()!r}}}
    row = {{"started_at": datetime.datetime.now(datetime.UTC).isoformat(), "mode": "touched", "jobs": 2, "lanes": [lane]}}
    (clone / ".steward").mkdir(exist_ok=True)
    with open(clone / ".steward/preflight-runs.jsonl", "a") as journal:
        journal.write(json.dumps(row) + "\\n")
write("rc", "0")
write("end", str(time.time() + 5))
if "FAKE_NO_PEAK" in os.environ:
    pathlib.Path(base + ".mempeak").write_text("")
else:
    write("mempeak", os.environ.get("FAKE_PEAK", "1000000"))
""",
}


def _free_bytes() -> int:
    lines = Path("/proc/meminfo").read_text().splitlines()
    return int(next(line for line in lines if line.startswith("MemAvailable")).split()[1]) * 1024


def _summary(kit: Kit) -> str:
    (out,) = (kit.perf / "results" / "laptop").iterdir()
    return (out / "summary.md").read_text()


class Kit:
    """A copy of the kit, beside a small repository that stands for the one it measures."""

    def __init__(self, tmp: Path) -> None:
        self.root = tmp / "checkout"
        self.perf = self.root / "evals" / "parallel-perf"
        self.kit = self.perf / "kit"
        shutil.copytree(PERF / "kit", self.kit)
        run_sh = (self.kit / "run.sh").read_text()
        assert run_sh.count(" 0.5 ") == 1
        (self.kit / "run.sh").write_text(run_sh.replace(" 0.5 ", " 0.02 "))  # the sampler ends within one period
        self.home, self.work = tmp / "home", tmp / "work" / "test-round"
        self.log, self.ps = tmp / "calls.log", tmp / "ps.txt"
        programs = tmp / "bin"
        programs.mkdir()
        self.home.mkdir()
        self.log.touch()
        self.ps.write_text("/usr/bin/bash\n")
        for name, text in _STUBS.items():
            (programs / name).write_text(text)
            (programs / name).chmod(0o755)
        inherited = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "PERF_", "FAKE_"))}
        self.env = inherited | {
            "PATH": f"{programs}:{os.environ['PATH']}",
            "HOME": str(self.home),
            "PERF_HOME": str(tmp / "work"),
            "FAKE_LOG": str(self.log),
            "FAKE_PS": str(self.ps),
            "GIT_CONFIG_GLOBAL": "/dev/null",
            "GIT_CONFIG_SYSTEM": "/dev/null",
        }
        self.commits = self._repository(tmp / "origin")

    def _repository(self, origin: Path) -> list[str]:
        """Six commits: each pull request is one commit ahead of its base, and ``main`` is the last."""
        identity = ["-c", "user.name=T", "-c", "user.email=t@example.com"]

        def git(*args: str) -> str:
            command = ["git", "-C", str(origin), *identity, *args]
            return subprocess.run(command, check=True, capture_output=True, text=True, env=self.env).stdout.strip()

        origin.mkdir()
        git("init", "-q", "-b", "main")
        commits = []
        for number in range(6):
            (origin / "pixi.toml").write_text(f"# commit {number}\n")
            git("add", "pixi.toml")
            git("commit", "-q", "-m", f"commit {number}")
            commits.append(git("rev-parse", "HEAD"))
        pulls = "".join(
            f'\n[[pr]]\nclone = "{clone}"\nnumber = {number}\nhead = "{commits[i + 1]}"\nbase = "{commits[i]}"\n'
            for i, (clone, number) in enumerate(zip(CLONES, (94, 84, 90, 89), strict=True))
        )
        inputs = f'round = "test-round"\nrepo = "{origin}"\nmain = "{commits[-1]}"\n{pulls}'
        (self.kit / "inputs.toml").write_text(inputs)
        return commits

    def run(self, script: str, *args: str, **env: str) -> subprocess.CompletedProcess[str]:
        program = sys.executable if script.endswith(".py") else "bash"
        command = [program, str(self.kit / script), *args]
        return subprocess.run(command, capture_output=True, text=True, env=self.env | env, timeout=300)

    def collect(self, out: Path, label: str = "unnamed") -> subprocess.CompletedProcess[str]:
        return self.run("collect.py", "all", str(self.raw(label)), label, str(out), str(self.kit / "inputs.toml"))

    def calls(self, program: str) -> list[str]:
        return [line for line in self.log.read_text().splitlines() if line.startswith(program)]

    def raw(self, label: str = "unnamed") -> Path:
        return self.work / "runs" / label

    def set_up(self) -> None:
        done = self.run("setup.sh")
        assert done.returncode == 0, done.stderr


@pytest.fixture(name="kit")
def _kit(tmp_path: Path) -> Kit:
    return Kit(tmp_path)


_LAPTOP = {"cpu": "laptop chip", "threads": 16, "power_profile": "power-saver"}
_DESKTOP = {"cpu": "desktop chip", "threads": 32, "power_profile": "performance"}
_FULL = ("full-jobs2", "1" * 40)


def _results(path: Path, machine: dict[str, Any], *runs: tuple[str, str]) -> str:
    """One results folder whose runs are ``(tag, head)``."""
    path.mkdir()
    rows = [
        {"tag": tag, "clone": "a", "pr": None, "head": head, "base": head, "wall_s": 100, "cpu_s": 200, "red": []}
        for tag, head in runs
    ]
    (path / "runs.json").write_text(json.dumps({"round": "r", "label": "l", "host": {}, "runs": rows}))
    (path / "machine.json").write_text(json.dumps(machine))
    return str(path)


@pytest.mark.parametrize("other", [_DESKTOP, _LAPTOP | {"power_profile": "performance"}], ids=["cpu", "power mode"])
def test_case_1_compare_refuses_when_machine_and_commits_both_differ(
    kit: Kit, tmp_path: Path, other: dict[str, Any]
) -> None:
    one = _results(tmp_path / "a", _LAPTOP, _FULL)
    two = _results(tmp_path / "b", other, ("full-jobs2", "2" * 40))
    done = kit.run("compare.py", one, two)
    assert done.returncode != 0
    assert "Both the machine and the commits differ" in done.stderr
    assert done.stdout == ""


@pytest.mark.parametrize(
    ("machine", "head"), [(_DESKTOP, "1" * 40), (_LAPTOP, "2" * 40)], ids=["another machine", "another commit"]
)
def test_case_1_compare_shows_one_difference_at_a_time(
    kit: Kit, tmp_path: Path, machine: dict[str, Any], head: str
) -> None:
    """A run that only one folder has (it died on the other machine) is no difference in commits."""
    one = _results(tmp_path / "a", _LAPTOP, _FULL, ("full-jobs4", "3" * 40))
    two = _results(tmp_path / "b", machine, ("full-jobs2", head))
    done = kit.run("compare.py", one, two)
    assert done.returncode == 0, done.stderr
    assert re.search(r"^full-jobs2 main +100 +100 +1\.00", done.stdout, re.MULTILINE)
    assert "only in one folder: full-jobs4 main" in done.stdout


def test_case_2_results_hold_no_home_path_user_or_host_name(kit: Kit, tmp_path: Path) -> None:
    kit.set_up()
    done = kit.run("run.sh", "touched-89-r1", "touched", "default", "d")
    assert done.returncode == 0, done.stderr
    private = (str(kit.home), getpass.getuser(), socket.gethostname())
    journal = (kit.raw() / "touched-89-r1-d.journal.json").read_text()
    assert all(word in journal for word in private), "the raw files must hold what the results may not"

    out = tmp_path / "out"
    done = kit.collect(out)
    assert done.returncode == 0, done.stderr
    assert {path.name for path in out.iterdir()} == {"machine.json", "runs.json", "summary.md"}
    for path in out.iterdir():
        text = path.read_text()
        assert not re.search(r"/home/|/Users/|/root/", text) and str(tmp_path) not in text, path.name
        assert not [word for word in private if re.search(rf"\b{re.escape(word)}\b", text)], path.name
    (run,) = json.loads((out / "runs.json").read_text())["runs"]
    assert (run["pr"], run["head"], run["base"]) == (89, kit.commits[4], kit.commits[3])
    assert (run["wall_s"], run["cpu_s"], run["red"]) == (5, 3, [])


def test_case_2_tracked_files_hold_no_home_path() -> None:
    files = [path for path in PERF.rglob("*") if path.is_file() and "__pycache__" not in path.parts]
    assert any(path.name == "runs.json" for path in files)
    private = re.compile(r"/home/\w|/Users/\w|/root/\w")
    assert [str(path.relative_to(PERF)) for path in files if private.search(path.read_text())] == []


def test_case_3_every_frozen_commit_is_a_full_hash() -> None:
    inputs = tomllib.loads((PERF / "kit" / "inputs.toml").read_text())
    commits = [inputs["main"], *(pull[key] for pull in inputs["pr"] for key in ("head", "base"))]
    assert [pull["clone"] for pull in inputs["pr"]] == list(CLONES)
    assert [commit for commit in commits if not re.fullmatch(r"[0-9a-f]{40}", commit)] == []


@pytest.mark.parametrize(
    "process",
    [
        "/opt/pixi run --frozen -e pyforge-guild pr-preflight -- --keep-going",
        "/envs/x/bin/python -m pyforge.steward.preflight",
        "/opt/pixi install --frozen",
        "/envs/x/bin/python -m pytest tests",
        "/envs/x/bin/python /envs/x/bin/pytest tests",
    ],
)
def test_case_4_a_busy_machine_starts_nothing(kit: Kit, process: str) -> None:
    kit.ps.write_text(f"/usr/bin/bash\n{process}\n")
    for script, args in (("run.sh", ("t", "touched", "default", "d")), ("setup.sh", ()), ("all.sh", ("laptop",))):
        done = kit.run(script, *args)
        assert done.returncode == 3, (script, done.stdout, done.stderr)
        assert "not starting" in done.stderr
    assert kit.log.read_text() == "" and not list(kit.work.glob("clone-*"))


@pytest.mark.parametrize("how", ["FAKE_DEAD", "FAKE_NO_JOURNAL"])
def test_case_5_a_dead_run_gives_no_result(kit: Kit, how: str) -> None:
    """Neither an older journal row nor the run beside the dead one may count."""
    kit.set_up()
    lane = {"task": "old", "environment": "old", "status": "ok", "seconds": 1}
    journal = kit.work / "clone-b" / ".steward" / "preflight-runs.jsonl"
    journal.parent.mkdir()
    journal.write_text(json.dumps({"started_at": "2026-01-01T00:00:00+00:00", "jobs": 1, "lanes": [lane]}) + "\n")
    assert kit.run("run.sh", "pair", "touched", "default", "a").returncode == 0  # an earlier, good run of this tag

    done = kit.run("run.sh", "pair", "touched", "default", "a", "b", **{how: "pair-b"})
    assert done.returncode == 5, (done.stdout, done.stderr)
    assert "pair-b" in done.stderr and "Traceback" not in done.stderr
    assert list(kit.raw().glob("*.journal.json")) == []


def test_case_5_a_kernel_without_peak_memory_stops_the_measurement(kit: Kit) -> None:
    """Every run would look dead, so the first one ends it, not the sixteenth."""
    done = kit.run("all.sh", "laptop", FAKE_NO_PEAK="1", PERF_PEAK_PROBE=str(kit.root / "absent"))
    assert done.returncode == 4, (done.stdout[-2000:], done.stderr[-2000:])
    assert "memory.peak" in done.stderr and len(kit.calls("systemd-run")) == 1


def test_case_5_a_run_killed_before_its_peak_was_read_is_only_dead(kit: Kit) -> None:
    """The kernel can measure, so a missing peak is this run's own fault and the measurement goes on."""
    kit.set_up()
    done = kit.run("run.sh", "t", "touched", "default", "a", FAKE_NO_PEAK="1", PERF_PEAK_PROBE=str(kit.kit / "run.sh"))
    assert done.returncode == 5 and "t-a" in done.stderr and "memory.peak" not in done.stderr


def test_case_5_an_interrupted_run_stops_its_units(kit: Kit) -> None:
    kit.set_up()
    command = ["bash", str(kit.kit / "run.sh"), "t", "touched", "default", "a", "b"]
    with subprocess.Popen(command, env=kit.env | {"FAKE_STATE": "active"}, start_new_session=True) as process:
        try:
            deadline = time.monotonic() + 60
            while len(kit.calls("systemd-run")) < 2 and time.monotonic() < deadline:
                time.sleep(0.1)
            process.send_signal(signal.SIGTERM)
            process.wait(timeout=30)
            with pytest.raises(ProcessLookupError):  # the sampler ended with run.sh
                os.killpg(process.pid, 0)
        finally:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
    (stop,) = [call for call in kit.calls("systemctl") if " stop " in call]
    assert "parallel-perf-t-a" in stop and "parallel-perf-t-b" in stop


def test_case_5_a_touched_run_drops_the_line_a_full_run_added(kit: Kit) -> None:
    kit.set_up()
    manifest = kit.work / "clone-a" / "pixi.toml"
    before = manifest.read_text()
    assert kit.run("run.sh", "f", "full", "2", "a").returncode == 0
    assert manifest.read_text() != before
    assert kit.run("run.sh", "t", "touched", "default", "a").returncode == 0
    assert manifest.read_text() == before


@pytest.mark.parametrize(("share", "count"), [(0.001, 4), (0.29, 2), (2, 0)])
def test_case_6_only_the_runs_that_fit_in_memory_count(kit: Kit, tmp_path: Path, share: float, count: int) -> None:
    peak = tmp_path / "peak"
    peak.write_text(f"{int(_free_bytes() * share)}\n")
    command = ["bash", "-c", '. "$1"; fit "$2" "$2" "$2" "$2"', "_", str(kit.kit / "lib.sh"), str(peak)]
    done = subprocess.run(command, capture_output=True, text=True, env=kit.env)
    assert done.stdout.strip() == str(count), done.stderr


def test_case_6_runs_share_the_free_memory(kit: Kit) -> None:
    kit.set_up()
    assert kit.run("run.sh", "t", "touched", "default", "a", "b").returncode == 0
    caps = re.findall(r"MemoryMax=(\d+) ", "\n".join(kit.calls("systemd-run")))
    assert len(caps) == 2 and sum(map(int, caps)) <= _free_bytes() * 1.1


def test_case_6_one_run_that_fits_is_not_repeated(kit: Kit) -> None:
    done = kit.run("all.sh", "laptop", FAKE_PEAK=str(int(_free_bytes() * 0.5)))
    assert done.returncode == 0, done.stderr[-2000:]
    for tag in ("touched-four", "full-parallel-jobs2"):
        assert not list(kit.raw("laptop").glob(f"{tag}*"))
        assert f"{tag}: skipped" in _summary(kit)


def test_case_6_a_dead_solo_run_is_why_four_were_skipped(kit: Kit) -> None:
    done = kit.run("all.sh", "laptop", FAKE_DEAD="touched-94-r1-a")
    assert done.returncode == 0, done.stderr[-2000:]
    (line,) = [line for line in _summary(kit).splitlines() if line.startswith("touched-four: skipped")]
    assert "a run alone died" in line


def test_case_7_macos_stops_with_the_message(kit: Kit) -> None:
    for script, args in (("run.sh", ("t", "touched", "default", "a")), ("setup.sh", ()), ("all.sh", ("mac",))):
        done = kit.run(script, *args, FAKE_UNAME="Darwin")
        assert done.returncode == 4
        assert "need Linux with systemd" in done.stderr and "macOS" in done.stderr
    assert kit.log.read_text() == "" and not kit.work.exists()


def test_case_8_the_whole_measurement_mixes_nothing(kit: Kit) -> None:
    """``all.sh`` from end to end: two of four runs fit, one run dies, and older raw files lie in the way."""
    for label in ("laptop", "another-label"):
        kit.raw(label).mkdir(parents=True)
        (kit.raw(label) / "stale-a.journal.json").write_text("{}")

    done = kit.run("all.sh", "laptop", FAKE_PEAK=str(int(_free_bytes() * 0.29)), FAKE_DEAD="touched-90-r2-c")
    assert done.returncode == 0, (done.stdout[-2000:], done.stderr[-2000:])
    (out,) = (kit.perf / "results" / "laptop").iterdir()
    runs = json.loads((out / "runs.json").read_text())["runs"]
    solo = [f"touched-{number}-r{r}" for number in (84, 89, 90, 94) for r in (1, 2) if (number, r) != (90, 2)]
    assert sorted({run["tag"] for run in runs}) == [
        "full-jobs2",
        "full-jobs4",
        "full-parallel-jobs2-only2",
        *solo[:-2],
        "touched-94-jobs2",
        "touched-94-jobs4",
        *solo[-2:],
        "touched-four-only2-r1",
        "touched-four-only2-r2",
    ]
    assert {(run["head"], run["pr"]) for run in runs if run["tag"].startswith("full")} == {(kit.commits[-1], None)}
    assert "No result, the run died: touched-90-r2-c" in (out / "summary.md").read_text()
    assert json.loads((out / "machine.json").read_text())["label"] == "laptop"

    before = (out / "runs.json").read_bytes()
    kit.log.write_text("")
    again = kit.run("all.sh", "laptop")
    assert again.returncode == 2 and "already" in again.stderr and kit.log.read_text() == ""
    assert kit.collect(out, "laptop").returncode != 0
    assert (out / "runs.json").read_bytes() == before


def test_case_8_a_power_mode_that_changed_is_named(kit: Kit, tmp_path: Path) -> None:
    kit.set_up()
    for tag in ("one", "two"):
        assert kit.run("run.sh", tag, "touched", "default", "a").returncode == 0
        (kit.raw() / f"{tag}.machine.json").write_text(json.dumps({"label": "x", "power_profile": f"mode-{tag}"}))
    assert kit.collect(tmp_path / "out").returncode == 0
    machine = json.loads((tmp_path / "out" / "machine.json").read_text())
    assert machine == {"label": "unnamed", "power_profile": "changed: mode-one, mode-two"}


@pytest.mark.parametrize("label", ["", "../up", "two words", "a/b"])
def test_case_8_a_label_is_one_plain_folder_name(kit: Kit, label: str) -> None:
    done = kit.run("all.sh", label)
    assert done.returncode == 2 and "LABEL" in done.stderr
    assert kit.log.read_text() == ""


def test_case_9_the_flag_stops_the_kit_when_off(kit: Kit) -> None:
    """``lib.sh`` asks ``scripts/parallel_perf_switch.py``, which reads the flag file of its own checkout."""
    config = kit.root / "src" / "platform" / "config"
    config.mkdir(parents=True)
    (kit.root / "scripts").mkdir()
    shutil.copy(REPO_ROOT / "scripts" / "parallel_perf_switch.py", kit.root / "scripts")

    flagd_tree(config, {FLAG: "off"})
    for script, args in (("run.sh", ("t", "touched", "default", "a")), ("setup.sh", ()), ("all.sh", ("laptop",))):
        done = kit.run(script, *args)
        assert done.returncode == 6 and FLAG in done.stderr, (script, done.stderr)
    assert kit.log.read_text() == "" and not kit.work.exists()

    flagd_tree(config, {FLAG: "on"})
    assert kit.run("setup.sh").returncode == 0
    (config / "flags.json").unlink()
    assert kit.run("setup.sh").returncode == 0, "no flag file means on"


def test_case_9_a_copy_outside_a_checkout_runs(kit: Kit) -> None:
    assert not (kit.root / "src").exists() and not (kit.root / "scripts").exists()
    kit.set_up()
    installs = [call for call in kit.calls("pixi") if " install " in call]
    assert len(installs) == len(CLONES), "every clone gets its environments"


def test_case_9_the_flag_is_registered_and_on() -> None:
    config = REPO_ROOT / "src" / "platform" / "config"
    flag = json.loads((config / "flags.json").read_text())["flags"][FLAG]
    assert flag["variants"][flag["defaultVariant"]] is True
    overlays = json.loads((config / "flag-overlays.json").read_text())
    assert [overlays[name][FLAG] for name in ("dev", "staging", "production")] == ["on"] * 3
