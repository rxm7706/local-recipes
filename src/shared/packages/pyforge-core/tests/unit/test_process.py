"""Unit tests for ``pyforge.core.process`` (Story 14.4, SPEC-pyforge-core
CAP-6) -- ``PosixProcess`` against REAL, trivial, fast subprocesses, adapted
from Marshal's own ``tests/unit/test_process_posix.py`` (Story 2.1/3.4),
which this file supersedes -- import paths only, assertion content
unchanged.
"""

from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

import pyforge.core.process as process_module
from pyforge.core.process import BytesProcessResult, PosixProcess, ProcessError, ProcessResult


@pytest.fixture
def process() -> PosixProcess:
    return PosixProcess()


# --- a passing command ---------------------------------------------------------


def test_run_returns_process_result_for_a_passing_command(process, tmp_path):
    result = process.run([sys.executable, "-c", "print('hi')"], cwd=tmp_path)
    assert isinstance(result, ProcessResult)
    assert result.returncode == 0
    assert result.stdout == "hi\n"
    assert result.stderr == ""


# --- inherit_stdio: the child writes to the caller's streams and reads the caller's stdin (steward Story 133.4) ---


def test_run_inherit_stdio_leaves_the_output_on_the_callers_streams(process, tmp_path, capfd):
    code = "import sys; print('out'); sys.stderr.write('err\\n'); sys.exit(4)"
    result = process.run([sys.executable, "-c", code], cwd=tmp_path, inherit_stdio=True)
    assert result == ProcessResult(returncode=4, stdout="", stderr="")
    streams = capfd.readouterr()
    assert streams.out == "out\n"
    assert streams.err == "err\n"


def test_run_inherit_stdio_still_raises_process_error_for_a_missing_executable(process, tmp_path):
    with pytest.raises(ProcessError, match="executable not found"):
        process.run(["definitely-not-a-real-binary-xyz"], cwd=tmp_path, inherit_stdio=True)


def test_run_names_a_missing_working_directory(process, tmp_path):
    missing = tmp_path / "gone"
    with pytest.raises(ProcessError, match="working directory not found"):
        process.run([sys.executable, "-c", "pass"], cwd=missing)


def test_run_bytes_names_a_missing_working_directory(process, tmp_path):
    missing = tmp_path / "gone"
    with pytest.raises(ProcessError, match="working directory not found"):
        process.run_bytes([sys.executable, "-c", "pass"], cwd=missing)


# --- a failing command: never raises, reports the real exit code -------------


def test_run_reports_a_nonzero_exit_without_raising(process, tmp_path):
    result = process.run([sys.executable, "-c", "import sys; sys.exit(3)"], cwd=tmp_path)
    assert result.returncode == 3


def test_run_captures_stderr(process, tmp_path):
    result = process.run([sys.executable, "-c", "import sys; sys.stderr.write('boom\\n')"], cwd=tmp_path)
    assert result.stderr == "boom\n"
    assert result.returncode == 0


# --- cwd is honored --------------------------------------------------------------


def test_run_uses_the_given_cwd(process, tmp_path):
    (tmp_path / "marker.txt").write_text("here\n", encoding="utf-8")
    result = process.run(
        [
            sys.executable,
            "-c",
            "import pathlib; print(pathlib.Path('marker.txt').read_text().strip())",
        ],
        cwd=tmp_path,
    )
    assert result.stdout.strip() == "here"


# --- env= (Story 75.1): default inherits, a mapping replaces --------------------


_PRINT_ENV = "import os; print(os.environ.get('P75_PROBE', '<unset>'))"


def test_run_inherits_the_environment_by_default(process, tmp_path, monkeypatch):
    monkeypatch.setenv("P75_PROBE", "inherited")
    result = process.run([sys.executable, "-c", _PRINT_ENV], cwd=tmp_path)
    assert result.stdout.strip() == "inherited"


def test_run_with_env_none_still_inherits(process, tmp_path, monkeypatch):
    monkeypatch.setenv("P75_PROBE", "inherited")
    result = process.run([sys.executable, "-c", _PRINT_ENV], cwd=tmp_path, env=None)
    assert result.stdout.strip() == "inherited"


def test_run_with_env_hands_the_child_exactly_that_environment(process, tmp_path, monkeypatch):
    monkeypatch.setenv("P75_PROBE", "inherited")
    child_env = {k: v for k, v in os.environ.items() if k != "P75_PROBE"}
    child_env["P75_OTHER"] = "given"
    script = "import os; print(os.environ.get('P75_PROBE', '<unset>'), os.environ['P75_OTHER'])"
    result = process.run([sys.executable, "-c", script], cwd=tmp_path, env=child_env)
    assert result.stdout.split() == ["<unset>", "given"]


def test_run_env_is_keyword_only(process, tmp_path):
    with pytest.raises(TypeError):
        process.run([sys.executable, "-c", "pass"], tmp_path, None, {})  # type: ignore[misc]


def test_run_passes_env_through_to_subprocess_run(process, tmp_path, monkeypatch):
    import pyforge.core.process as process_module

    seen: dict[str, object] = {}

    def _fake_run(argv, **kwargs):
        seen.update(kwargs)
        return subprocess.CompletedProcess(argv, 0, stdout="", stderr="")

    monkeypatch.setattr(process_module.subprocess, "run", _fake_run)
    given = {"ONLY": "this"}
    process.run(["whatever"], cwd=tmp_path, env=given)
    assert seen["env"] is given
    process.run(["whatever"], cwd=tmp_path)
    assert seen["env"] is None


# --- a missing executable: raises ProcessError, never a raw exception -------


def test_run_raises_process_error_for_a_missing_executable(process, tmp_path):
    with pytest.raises(ProcessError):
        process.run(["definitely-not-a-real-binary-xyz"], cwd=tmp_path)


def test_run_raises_process_error_for_empty_argv(process, tmp_path):
    """A whitespace-only verify command shlex.split()s to an empty list --
    there is no argv[0] to exec. Guarded so this Protocol's "raises
    ProcessError only" contract holds for every caller."""
    with pytest.raises(ProcessError):
        process.run([], cwd=tmp_path)


# --- a timeout: raises ProcessError, never a raw TimeoutExpired -------------


def test_run_raises_process_error_on_timeout(process, tmp_path):
    with pytest.raises(ProcessError, match="timed out"):
        process.run(
            [sys.executable, "-c", "import time; time.sleep(5)"],
            cwd=tmp_path,
            timeout_s=0.2,
        )


def test_run_has_no_timeout_by_default(process, tmp_path):
    """No default timeout_s: a caller's own command duration is entirely
    caller-defined."""
    result = process.run([sys.executable, "-c", "pass"], cwd=tmp_path)
    assert result.returncode == 0


# --- undecodable output degrades instead of raising -------------------------


def test_run_replaces_undecodable_output(process, tmp_path):
    result = process.run(
        [sys.executable, "-c", "import sys; sys.stdout.buffer.write(b'\\xff')"],
        cwd=tmp_path,
    )
    assert result.stdout == "�"


# --- launch-failure translation ----------------------------------------------


def test_run_wraps_missing_executable_launch_failure(process, tmp_path, monkeypatch):
    import pyforge.core.process as process_module

    def _raise_not_found(*args, **kwargs):
        raise FileNotFoundError("no such file")

    monkeypatch.setattr(process_module.subprocess, "run", _raise_not_found)
    with pytest.raises(ProcessError, match="not found"):
        process.run(["whatever"], cwd=tmp_path)


def test_run_wraps_a_generic_launch_oserror(process, tmp_path, monkeypatch):
    import pyforge.core.process as process_module

    def _raise_eacces(*args, **kwargs):
        raise PermissionError("exec format error")

    monkeypatch.setattr(process_module.subprocess, "run", _raise_eacces)
    with pytest.raises(ProcessError, match="cannot launch"):
        process.run(["whatever"], cwd=tmp_path)


def test_run_wraps_a_hung_process(process, tmp_path, monkeypatch):
    import pyforge.core.process as process_module

    def _raise_timeout(*args, **kwargs):
        raise subprocess.TimeoutExpired(cmd=["whatever"], timeout=1.0)

    monkeypatch.setattr(process_module.subprocess, "run", _raise_timeout)
    with pytest.raises(ProcessError, match="timed out"):
        process.run(["whatever"], cwd=tmp_path)


# --- an embedded NUL byte: raises ProcessError, never a raw ValueError ------


def test_run_wraps_an_embedded_null_byte(process, tmp_path):
    """subprocess.run raises a plain ValueError (not an OSError) for a NUL
    byte in argv -- e.g. a TOML `\\u0000` escape survives shlex.split as an
    ordinary character. Uncaught, this would violate `run`'s own "raises
    ProcessError only" contract."""
    with pytest.raises(ProcessError, match="cannot launch"):
        process.run([sys.executable, "-c", "print('hi\x00there')"], cwd=tmp_path)


# --- stdin is redirected, never inherited -----------------------------------


def test_run_does_not_block_on_stdin(process, tmp_path):
    """An unattended invocation has no terminal to answer a prompt -- a
    command that unexpectedly reads stdin must see EOF immediately
    (DEVNULL), never hang waiting on input that can never arrive."""
    result = process.run(
        [sys.executable, "-c", "import sys; print(repr(sys.stdin.read()))"],
        cwd=tmp_path,
        timeout_s=5.0,
    )
    assert result.stdout.strip() == "''"


# --- argv is never shell-interpreted ----------------------------------------


def test_run_never_interprets_shell_metacharacters(process, tmp_path):
    """This adapter's entire security posture rests on `subprocess.run`
    never being called with `shell=True` -- true today by construction, but
    nothing previously exercised a shell-metacharacter-bearing argument to
    prove it stays inert. A command containing `;`/`&&`/a backtick must be
    passed to the target program as ONE literal argument, never split or
    re-interpreted by a shell."""
    marker = tmp_path / "should-not-exist"
    payload = f"; touch {marker} #"
    result = process.run(
        [sys.executable, "-c", "import sys; print(sys.argv[1])", payload],
        cwd=tmp_path,
    )
    assert result.stdout.strip() == payload
    assert not marker.exists()


# --- is_alive: never raises, existence-only ------------------------------------


def test_is_alive_false_for_a_non_positive_pid(process):
    assert process.is_alive(0) is False
    assert process.is_alive(-1) is False


def test_is_alive_true_for_this_process_itself(process):
    assert process.is_alive(os.getpid()) is True


def test_is_alive_false_for_a_reaped_process(process, tmp_path):
    """A child that has exited AND been reaped (``wait()``) no longer has a
    process-table entry -- the clearest "gone" case ``os.kill(pid, 0)`` can
    report."""
    child = subprocess.Popen([sys.executable, "-c", "pass"], cwd=tmp_path)
    child.wait()
    assert process.is_alive(child.pid) is False


def test_is_alive_true_when_permission_denied(process, monkeypatch):
    """A process that EXISTS but this invocation lacks permission to signal
    (``EPERM``) still answers ``True`` -- existence, not ownership, is the
    question. Exercised via monkeypatch since provoking a real ``EPERM``
    needs a process owned by a different user, not reliably available in a
    test environment."""
    import pyforge.core.process as process_module

    def _raise_eperm(pid, sig):
        raise PermissionError("Operation not permitted")

    monkeypatch.setattr(process_module.os, "kill", _raise_eperm)
    assert process.is_alive(1) is True


def test_is_alive_false_for_a_pid_outside_c_int_range(process):
    """``os.kill`` raises a bare ``OverflowError`` -- NOT an ``OSError`` --
    for a pid larger than C ``int``, so it must not escape this method's
    "NEVER raises" contract."""
    assert process.is_alive(2**31) is False
    assert process.is_alive(2**70) is False


def test_is_alive_false_on_an_unexpected_oserror(process, monkeypatch):
    """Defense in depth (this method's own "never raises" contract): any
    OTHER ``OSError`` degrades to the conservative ``False`` rather than
    escaping raw -- there is no exception slot in this method's contract for
    a caller to catch."""
    import pyforge.core.process as process_module

    def _raise_other(pid, sig):
        raise OSError("some unexpected failure")

    monkeypatch.setattr(process_module.os, "kill", _raise_other)
    assert process.is_alive(1) is False


def test_is_alive_false_for_thread_id_that_is_not_process_leader(process, monkeypatch):
    """Story 83.1: A thread ID (that is not a thread group leader) should not
    be considered alive for dispatch session tracking purposes."""
    import pyforge.core.process as process_module

    # Mock os.kill to succeed (indicating something exists at this PID)
    def _mock_kill(pid, sig):
        pass

    # Mock _is_thread_group_leader to return False (it's a thread, not a process)
    def _mock_is_thread_group_leader(self, pid):
        return False

    monkeypatch.setattr(process_module.os, "kill", _mock_kill)
    monkeypatch.setattr(process_module.PosixProcess, "_is_thread_group_leader", _mock_is_thread_group_leader)
    assert process.is_alive(12345) is False


def test_is_alive_true_when_thread_leader_check_fails(process, monkeypatch):
    """When we can't determine if a PID is a thread leader (e.g., /proc files
    unreadable), we degrade gracefully to True to maintain backward compatibility."""
    import pyforge.core.process as process_module

    # Mock os.kill to succeed (indicating something exists at this PID)
    def _mock_kill(pid, sig):
        pass

    # Mock _is_thread_group_leader to return True (assume it's a process when unsure)
    def _mock_is_thread_group_leader(self, pid):
        return True

    monkeypatch.setattr(process_module.os, "kill", _mock_kill)
    monkeypatch.setattr(process_module.PosixProcess, "_is_thread_group_leader", _mock_is_thread_group_leader)
    assert process.is_alive(os.getpid()) is True


# --- process_start_time: never raises, returns timestamp or None ---------------


def test_process_start_time_returns_float_for_this_process(process):
    """Should return a reasonable timestamp for this process."""
    start_time = process.process_start_time(os.getpid())
    assert isinstance(start_time, float)
    assert start_time > 0
    # Should be within the last hour (reasonable for a test process)
    import time

    now = time.time()
    assert start_time < now
    assert start_time > now - 3600


def test_process_start_time_none_for_nonexistent_process(process):
    """Should return None for a process that doesn't exist."""
    # Use a PID that's very unlikely to exist
    fake_pid = 99999999
    assert process.process_start_time(fake_pid) is None


def test_process_start_time_none_on_proc_read_failure(process, monkeypatch):
    """Should return None when /proc files can't be read."""
    import builtins

    original_open = builtins.open

    def _mock_open_failure(path, *args, **kwargs):
        if "/proc/" in str(path):
            raise OSError("Permission denied")
        return original_open(path, *args, **kwargs)

    # The /proc reader is the one under test, whatever host runs this.
    monkeypatch.setattr(process_module.sys, "platform", "linux")
    monkeypatch.setattr(builtins, "open", _mock_open_failure)
    assert process.process_start_time(os.getpid()) is None


# --- process_start_time on a host with no /proc (macOS): the kern.proc.pid sysctl ---


def _kinfo_proc(seconds: int, microseconds: int) -> bytes:
    """A ``struct kinfo_proc`` as the macOS kernel returns it: ``p_starttime`` first, 648 bytes in all."""
    import struct

    return struct.pack("=qi", seconds, microseconds).ljust(648, b"\0")


def test_process_start_time_reads_the_kernel_record_where_there_is_no_proc(process, monkeypatch):
    """With no /proc the start time is the kernel record's ``p_starttime``, and /proc is never opened."""
    import builtins

    original_open = builtins.open
    asked: list[int] = []

    def _no_proc(path, *args, **kwargs):
        assert "/proc/" not in str(path)
        return original_open(path, *args, **kwargs)

    def _reader(pid):
        asked.append(pid)
        return _kinfo_proc(1_800_000_000, 250_000)

    monkeypatch.setattr(process_module.sys, "platform", "darwin")
    monkeypatch.setattr(builtins, "open", _no_proc)
    monkeypatch.setattr(process_module, "_darwin_kinfo_proc", _reader)
    assert process.process_start_time(4242) == 1_800_000_000.25
    assert process.process_start_time(4242) == process.process_start_time(4242)
    assert asked == [4242, 4242, 4242]


@pytest.mark.parametrize(
    "record",
    [
        pytest.param(None, id="no-such-process"),
        pytest.param(b"", id="empty-record"),
        pytest.param(b"\0" * 4, id="truncated-record"),
        pytest.param(_kinfo_proc(0, 0), id="no-start-time-recorded"),
    ],
)
def test_process_start_time_none_when_the_kernel_record_cannot_answer(process, monkeypatch, record):
    monkeypatch.setattr(process_module.sys, "platform", "darwin")
    monkeypatch.setattr(process_module, "_darwin_kinfo_proc", lambda _pid: record)
    assert process.process_start_time(4242) is None


@pytest.mark.parametrize("pid", [0, -1, 2**31, 2**70])
def test_the_kernel_record_reader_refuses_a_pid_it_cannot_ask_about(pid):
    """Never raises: a pid outside the positive C ``int`` range is answered ``None`` without a syscall."""
    assert process_module._darwin_kinfo_proc(pid) is None


def test_the_kernel_record_reader_never_raises_where_the_sysctl_is_unavailable(monkeypatch):
    """A host whose libc cannot be loaded, or has no such sysctl, reads ``None``, never an exception."""

    def _no_libc(*_args, **_kwargs):
        raise OSError("cannot load libc")

    monkeypatch.setattr(process_module.ctypes, "CDLL", _no_libc)
    assert process_module._darwin_kinfo_proc(os.getpid()) is None


def test_process_start_time_is_stable_and_differs_between_processes(process):
    """The identity check rests on this: one process answers the same every time, a later one answers later."""
    own = process.process_start_time(os.getpid())
    assert own is not None
    assert process.process_start_time(os.getpid()) == pytest.approx(own, abs=0.05)
    child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
    try:
        started = process.process_start_time(child.pid)
        assert started is not None
        assert started >= own - 0.05
    finally:
        child.kill()
        child.wait()


# --- _is_thread_group_leader: checks if PID is process leader ------------------


def test_is_thread_group_leader_true_for_process_leader(process):
    """This process should be its own thread group leader."""
    assert process._is_thread_group_leader(os.getpid()) is True


def test_is_thread_group_leader_degrades_to_true_on_proc_failure(process, monkeypatch):
    """When /proc files can't be read, assume it's a process leader for backward compatibility."""
    import builtins

    original_open = builtins.open

    def _mock_open_failure(path, *args, **kwargs):
        if "/proc/" in str(path):
            raise OSError("Permission denied")
        return original_open(path, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", _mock_open_failure)
    assert process._is_thread_group_leader(12345) is True


# --- spawn_detached: detached launch + log redirection -----------------------


def test_spawn_detached_launches_and_redirects_both_streams_to_the_log(process, tmp_path):
    log_path = tmp_path / "spawned.log"
    marker = tmp_path / "marker.txt"
    script = (
        "import sys, pathlib\n"
        "print('stdout line')\n"
        "print('stderr line', file=sys.stderr)\n"
        f"pathlib.Path({str(marker)!r}).write_text('done', encoding='utf-8')\n"
    )
    pid = process.spawn_detached([sys.executable, "-c", script], cwd=tmp_path, log_path=log_path)
    assert isinstance(pid, int) and pid > 0

    deadline = time.monotonic() + 5.0
    while not marker.exists() and time.monotonic() < deadline:
        time.sleep(0.05)
    assert marker.exists(), "the detached child never ran to completion"

    log_text = log_path.read_text(encoding="utf-8")
    assert "stdout line" in log_text
    assert "stderr line" in log_text


def test_spawn_detached_child_does_not_import_from_its_cwd(process, tmp_path):
    """``cwd`` sets the child's working directory, but WITHOUT
    ``PYTHONSAFEPATH`` it also lands on the child's ``sys.path[0]`` -- and a
    caller of this method may hand it a ``cwd`` whose contents it does not
    own (an arbitrary project checkout). A stdlib-shadowing module there
    would otherwise choose what the detached child ran, while the caller had
    already been handed a pid and reported success.

    Asserts the EFFECT, not just the kwarg: a hostile ``json.py`` sits in
    the child's own cwd and must not be what it imports."""
    (tmp_path / "json.py").write_text("raise SystemExit('shadowed stdlib json was imported')\n", encoding="utf-8")
    marker = tmp_path / "imported-from.txt"
    script = f"import json, pathlib\npathlib.Path({str(marker)!r}).write_text(json.__file__, encoding='utf-8')\n"
    log_path = tmp_path / "shadow.log"

    process.spawn_detached([sys.executable, "-c", script], cwd=tmp_path, log_path=log_path)

    deadline = time.monotonic() + 5.0
    while not marker.exists() and time.monotonic() < deadline:
        time.sleep(0.05)
    assert marker.exists(), (
        "the detached child never completed -- it most likely imported the "
        f"shadowing json.py in its cwd; log: {log_path.read_text(encoding='utf-8')}"
    )
    assert str(tmp_path) not in marker.read_text(encoding="utf-8")


def test_spawn_detached_raises_process_error_for_a_missing_executable(process, tmp_path):
    with pytest.raises(ProcessError):
        process.spawn_detached(
            ["definitely-not-a-real-binary-xyz"],
            cwd=tmp_path,
            log_path=tmp_path / "spawned.log",
        )


def test_spawn_detached_raises_process_error_for_empty_argv(process, tmp_path):
    with pytest.raises(ProcessError):
        process.spawn_detached([], cwd=tmp_path, log_path=tmp_path / "spawned.log")


def test_spawn_detached_raises_process_error_when_the_log_cannot_be_opened(process, tmp_path):
    log_path = tmp_path / "nonexistent-dir" / "spawned.log"
    with pytest.raises(ProcessError, match="cannot open log"):
        process.spawn_detached([sys.executable, "-c", "pass"], cwd=tmp_path, log_path=log_path)


def test_spawn_detached_quotes_the_log_path_in_its_error_message(process, tmp_path):
    """This message is interpolated verbatim into some callers' own
    report text, printed UNQUOTED by design -- so a raw path here would
    reopen a report-forgery hole. Every other message in this module already
    reprs its interpolated value (``{list(argv)!r}``, ``{argv[0]!r}``)."""
    log_path = tmp_path / "no-such-dir" / "a\nfindings:\n  FORGED.log"
    with pytest.raises(ProcessError) as excinfo:
        process.spawn_detached([sys.executable, "-c", "pass"], cwd=tmp_path, log_path=log_path)
    assert "\n" not in str(excinfo.value)


def test_spawn_detached_wraps_an_embedded_null_byte(process, tmp_path):
    """Mirrors ``run``'s own identical NUL-byte coverage: ``subprocess.Popen``
    raises a plain ``ValueError`` (not an ``OSError``) for a NUL byte in
    argv -- this method's own "raises ProcessError only" contract must hold
    for this launch path too."""
    with pytest.raises(ProcessError, match="cannot launch"):
        process.spawn_detached(
            [sys.executable, "-c", "print('hi\x00there')"],
            cwd=tmp_path,
            log_path=tmp_path / "spawned.log",
        )


def test_spawn_detached_wraps_an_embedded_null_byte_in_the_log_path(process, tmp_path):
    """The ``open(log_path, "wb")`` that precedes the ``Popen`` had only an
    ``OSError`` clause originally, but ``open()`` raises a plain
    ``ValueError`` for a path carrying an embedded NUL -- the SAME CPython
    split already guarded at the sibling ``Popen`` call above, at ``run``'s
    own call."""
    with pytest.raises(ProcessError, match="cannot open log"):
        process.spawn_detached(
            [sys.executable, "-c", "pass"],
            cwd=tmp_path,
            log_path=tmp_path / "spawned\x00.log",
        )


class _FakeSpawnedProcess:
    def __init__(self, pid: int) -> None:
        self.pid = pid


def test_spawn_detached_calls_popen_with_the_detach_recipe(process, tmp_path, monkeypatch):
    """Proves this generic primitive uses a fixed, deterministic ``Popen``
    kwargs shape rather than a second, divergent detach recipe."""
    import pyforge.core.process as process_module

    calls: list[tuple[list[str], dict]] = []

    def _fake_popen(argv, **kwargs):
        calls.append((list(argv), kwargs))
        return _FakeSpawnedProcess(pid=9999)

    monkeypatch.setattr(process_module.subprocess, "Popen", _fake_popen)
    log_path = tmp_path / "spawned.log"

    pid = process.spawn_detached(["some-command", "arg1"], cwd=tmp_path, log_path=log_path)

    assert pid == 9999
    [(argv, kwargs)] = calls
    assert argv == ["some-command", "arg1"]
    assert kwargs["cwd"] == tmp_path
    assert kwargs["start_new_session"] is True
    assert kwargs["stdin"] == subprocess.DEVNULL
    # Both streams point at the SAME open log file handle.
    assert kwargs["stdout"] is kwargs["stderr"]
    assert Path(kwargs["stdout"].name) == log_path
    # PYTHONUNBUFFERED=1: a child's stdout is fully block-buffered once
    # redirected to a regular file -- omitting it here would silently
    # reintroduce that bug for any future caller of this generic primitive.
    assert kwargs["env"]["PYTHONUNBUFFERED"] == "1"
    # PYTHONSAFEPATH=1: `python -m <pkg>` puts `cwd` on `sys.path[0]`, and a
    # caller of this method may hand it a `cwd` whose contents it does not
    # own. Without this, a stdlib-shadowing module or a stray same-named
    # package at that root decides what the detached child imports.
    assert kwargs["env"]["PYTHONSAFEPATH"] == "1"
    # The child still inherits every OTHER ambient variable -- this is an
    # addition to os.environ, never a replacement of it.
    assert kwargs["env"]["PATH"] == os.environ["PATH"]


def test_spawn_detached_reports_a_generic_message_for_a_bad_cwd_or_missing_executable(process, tmp_path, monkeypatch):
    """``Popen`` raises the identical ``FileNotFoundError`` both when
    ``argv[0]`` cannot be resolved AND when ``cwd`` itself cannot be
    chdir'd into -- this method cannot tell the two apart from the exception
    alone, so its message must not overclaim "executable not found" for a
    failure that could just as well be a bad ``cwd``."""
    import pyforge.core.process as process_module

    def _raise_file_not_found(*args, **kwargs):
        raise FileNotFoundError(2, "No such file or directory")

    monkeypatch.setattr(process_module.subprocess, "Popen", _raise_file_not_found)
    with pytest.raises(ProcessError) as excinfo:
        process.spawn_detached(["whatever"], cwd=tmp_path, log_path=tmp_path / "spawned.log")
    assert "executable not found" not in str(excinfo.value)
    assert "cannot launch" in str(excinfo.value)


def test_spawn_detached_wraps_a_generic_launch_oserror(process, tmp_path, monkeypatch):
    import pyforge.core.process as process_module

    def _raise_eacces(*args, **kwargs):
        raise PermissionError("exec format error")

    monkeypatch.setattr(process_module.subprocess, "Popen", _raise_eacces)
    with pytest.raises(ProcessError, match="cannot launch"):
        process.spawn_detached(["whatever"], cwd=tmp_path, log_path=tmp_path / "spawned.log")


# --- run_bytes (Story 87.19): stdin + byte-exact stdout ---------------------------------


def test_run_bytes_delivers_stdin_and_returns_bytes(process, tmp_path):
    script = (
        "import sys\ndata = sys.stdin.buffer.read()\nsys.stdout.buffer.write(data)\nsys.stdout.buffer.write(b'\\xff')\n"
    )
    result = process.run_bytes(
        [sys.executable, "-c", script],
        cwd=tmp_path,
        input=b"hello",
    )
    assert isinstance(result, BytesProcessResult)
    assert result.returncode == 0
    assert result.stdout == b"hello\xff"


def test_run_without_input_still_closes_stdin(process, tmp_path):
    """A child that reads stdin must see EOF when ``run`` is used (stdin=DEVNULL)."""
    script = "import sys; sys.exit(0 if sys.stdin.read() == '' else 1)"
    result = process.run([sys.executable, "-c", script], cwd=tmp_path)
    assert result.returncode == 0


def test_run_bytes_timeout_raises_process_error(process, tmp_path):
    with pytest.raises(ProcessError, match="timed out"):
        process.run_bytes(
            [sys.executable, "-c", "import time; time.sleep(30)"],
            cwd=tmp_path,
            timeout_s=0.2,
        )


def test_run_bytes_launch_failure_raises_process_error(process, tmp_path):
    with pytest.raises(ProcessError):
        process.run_bytes(["/no/such/binary"], cwd=tmp_path)
