"""Steward's thirty-nine commands that printed text only take ``--json`` and ``--format json`` (steward Story 22.9,
UNIFY-CAP-5). With either spelling a command prints the data its text prints, as one JSON object; with neither its text
is unchanged, which each test pins against the JSON values. Under JSON a failed command's text becomes one JSON line on
stderr (``main``), a kill-switch refusal too, and a verdict (findings, a mismatch, ungrounded text) is its object on
stdout with the failing exit code."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from pyforge.testing_kit.flags import flagd_tree

from pyforge.steward import budget, cli, cutover, keys, restore, revoke, track
from pyforge.steward.interfaces import DutyResult

SPELLINGS = [("--json",), ("--format", "json")]
FIXTURES = Path(__file__).parent.parent / "fixtures"


def _run(argv: list[str], capsys: pytest.CaptureFixture[str]) -> tuple[int, str, str]:
    code = cli.main(argv)
    captured = capsys.readouterr()
    return code, captured.out, captured.err


def _one_object(out: str) -> dict[str, object]:
    payload = json.loads(out)
    assert isinstance(payload, dict)
    return payload


def _error_line(err: str) -> dict[str, object]:
    payload = json.loads(err.splitlines()[-1])
    assert isinstance(payload, dict)
    return payload


# --- the rules every command shares ------------------------------------------------------------------------------


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_a_failed_command_under_json_is_one_json_line_on_stderr_and_its_text_is_unchanged(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    def refuse(*_a: object, **_k: object) -> None:
        raise ValueError("bad input")

    monkeypatch.setattr(keys, "encrypt_file", refuse)
    argv = ["keys", "encrypt", "plain.txt", "-r", "age1x", "-o", "out.age"]
    code, out, err = _run([*argv, *spelling], capsys)
    assert code == cli.EXIT_FAILED
    assert out == ""
    assert _error_line(err) == {"tool": "steward", "error": "DutyFailed", "message": "keys encrypt: bad input"}

    code, out, err = _run(argv, capsys)
    assert code == cli.EXIT_FAILED
    assert (out, err) == ("", "keys encrypt: bad input\n")


def test_a_kill_switch_refusal_under_json_is_one_json_line_and_its_text_is_unchanged(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(flagd_tree(tmp_path, {"pyforge.steward.budget": "off"})))
    code, out, err = _run(["budget", "check", "--json"], capsys)
    assert code == cli.EXIT_USAGE
    assert out == ""
    payload = _error_line(err)
    assert payload["tool"] == "steward" and payload["error"] == "FlagOff"
    assert "pyforge.steward.budget" in str(payload["message"])

    code, out, err = _run(["budget", "check"], capsys)
    assert code == cli.EXIT_USAGE
    assert out == "" and err.splitlines()[-1] == f"steward: {payload['message']}"


@pytest.mark.parametrize("spelling", [("--json",), ("--format", "json"), ("--format=json",)])
def test_a_bad_flag_environment_under_json_is_one_json_line_and_its_text_is_unchanged(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", "no-such-environment")
    code, out, err = _run(["budget", "check", *spelling], capsys)
    assert (code, out) == (cli.EXIT_USAGE, "")
    payload = _error_line(err)
    assert payload["tool"] == "steward" and payload["error"] == "FlagConfigError"
    assert "no-such-environment" in str(payload["message"])

    code, out, err = _run(["budget", "check"], capsys)
    assert (code, out) == (cli.EXIT_USAGE, "")
    assert err == f"steward: {payload['message']}\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_a_failed_ledger_query_under_json_is_one_json_line_on_stderr(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    failed = DutyResult(ok=False, summary="ledger-query: cannot read the ledger")
    monkeypatch.setattr(type(cli.resolve_duty("ledger-query")), "run", lambda _self, _ns: failed)
    code, out, err = _run(["ledger-query", *spelling], capsys)
    assert (code, out) == (cli.EXIT_FAILED, "")
    assert _error_line(err) == {"tool": "steward", "error": "DutyFailed", "message": failed.summary}

    code, out, err = _run(["ledger-query"], capsys)
    assert (code, out, err) == (cli.EXIT_FAILED, "", f"{failed.summary}\n")


# --- keys ---------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("verb", ["encrypt", "decrypt"])
@pytest.mark.parametrize("spelling", SPELLINGS)
def test_keys_encrypt_and_decrypt_json_name_the_file_written(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], verb: str, spelling: tuple[str, ...]
) -> None:
    monkeypatch.setattr(keys, f"{verb}_file", lambda *_a, **_k: None)
    key_flag = ["-r", "age1x"] if verb == "encrypt" else ["-i", "id.txt"]
    argv = ["keys", verb, "in.txt", *key_flag, "-o", "out.bin"]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"verb": verb, "wrote": "out.bin"}

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == f"keys {verb}: wrote out.bin\n"


_ENTRY = keys.KeyIdentityEntry(
    name="ghe-fleet-read-2",
    scope="ghe-fleet-read",
    provenance="issued",
    status="active",
    last_rotated="2026-12-28",
    identity_path=".steward/identities/ghe-fleet-read-2.txt",
)


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_keys_rotate_json_names_the_new_entry_and_never_a_secret(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    monkeypatch.setattr(keys, "rotate_identity", lambda *_a, **_k: _ENTRY)
    argv = ["keys", "rotate", "--scope", "ghe-fleet-read", "--new-identity", "new.txt", "--inventory", "inv.yaml"]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert payload == {"scope": "ghe-fleet-read", "name": _ENTRY.name, "identity_path": _ENTRY.identity_path}

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == (
        f"keys rotate: scope 'ghe-fleet-read' now active as '{_ENTRY.name}' (identity at {_ENTRY.identity_path})\n"
    )


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_keys_revoke_json_names_the_retired_entry_and_its_remediation(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    retired = keys.KeyIdentityEntry(**{**_ENTRY.__dict__, "status": "retired"})
    monkeypatch.setattr(keys, "revoke_identity", lambda *_a, **_k: retired)
    monkeypatch.setattr(keys, "_remediation_for", lambda _e: "revoke the token on the server")
    argv = ["keys", "revoke", "--scope", "ghe-fleet-read", "--inventory", "inv.yaml"]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {
        "scope": "ghe-fleet-read",
        "name": _ENTRY.name,
        "status": "retired",
        "remediation": "revoke the token on the server",
    }

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert (
        out
        == f"keys revoke: scope 'ghe-fleet-read' ('{_ENTRY.name}') marked retired.\nrevoke the token on the server\n"
    )


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_keys_audit_json_names_each_scan_and_the_text_prints_the_same(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    (tmp_path / "innocuous.txt").write_text("nothing secret here")
    argv = ["keys", "audit", "--secrets", str(tmp_path)]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert payload == {
        "ok": True,
        "drift": None,
        "secrets": {"target": str(tmp_path), "findings": []},
        "inventory": None,
    }

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == f"[secrets] clean: {tmp_path}\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_keys_audit_json_without_a_scan_names_no_scan(
    capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    code, out, _ = _run(["keys", "audit", *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"ok": True, "drift": None, "secrets": None, "inventory": None}

    code, out, _ = _run(["keys", "audit"], capsys)
    assert (code, out) == (0, "keys audit: pass --drift and/or --secrets <path>\n")


def test_keys_audit_json_findings_are_its_object_on_stdout_with_exit_1(capsys: pytest.CaptureFixture[str]) -> None:
    target = FIXTURES / "plaintext_secret_candidate"
    code, out, err = _run(["keys", "audit", "--secrets", str(target), "--json"], capsys)
    assert code == cli.EXIT_FAILED
    payload = _one_object(out)
    assert payload["ok"] is False
    findings = payload["secrets"]["findings"]  # type: ignore[index]
    assert findings and all(isinstance(f, str) for f in findings)

    code, out, err = _run(["keys", "audit", "--secrets", str(target)], capsys)
    assert code == cli.EXIT_FAILED
    assert out == "" and err == "".join(f"[secrets] {f}\n" for f in findings)


# --- restore, revoke, track ---------------------------------------------------------------------------------------


def _drill_module(result: dict[str, object]) -> SimpleNamespace:
    def run_restore_drill(*, backup_path: Path) -> dict[str, object]:
        subprocess.run([sys.executable, "-c", "print('child output')"], check=True)
        return result

    return SimpleNamespace(run_restore_drill=run_restore_drill)


_DRILL = {
    "ok": True,
    "manifest_path": "/b/manifest.json",
    "expected": {"run_state_count": 3, "wagtail_page_count": 2},
    "actual": {"run_state_count": 3, "wagtail_page_count": 2},
    "scratch_database": "pyforge_restore_drill",
}


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_restore_drill_json_is_the_drill_and_a_child_writes_to_stderr(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    monkeypatch.setattr(restore, "_load_postgres_backup_module", lambda: _drill_module(_DRILL))
    argv = ["restore", "--drill", "--backup-path", str(tmp_path)]
    assert cli.main([*argv, *spelling]) == 0
    out, err = capfd.readouterr()
    assert _one_object(out) == {"backup_path": str(tmp_path.resolve()), **_DRILL}
    assert "child output" in err

    assert cli.main(argv) == 0
    out, _ = capfd.readouterr()
    assert out == "child output\nrestore drill: counts match manifest\n"


def test_restore_drill_json_mismatch_is_its_object_on_stdout_with_exit_1(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capfd: pytest.CaptureFixture[str]
) -> None:
    mismatch = {**_DRILL, "ok": False, "actual": {"run_state_count": 1, "wagtail_page_count": 2}}
    monkeypatch.setattr(restore, "_load_postgres_backup_module", lambda: _drill_module(mismatch))
    assert cli.main(["restore", "--drill", "--backup-path", str(tmp_path), "--json"]) == cli.EXIT_FAILED
    out, _ = capfd.readouterr()
    assert _one_object(out)["ok"] is False


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_revoke_json_names_the_subject_and_its_counts(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    report = {"ok": True, "cancelled_runs": 2, "revoked_tasks": ["t1", "t2", "t3"], "revoke_error": None}
    monkeypatch.setattr(revoke, "run_revoke", lambda *_a, **_k: report)
    code, out, _ = _run(["revoke", "--sub", "user-7", *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {
        "sub": "user-7",
        "ok": True,
        "cancelled_runs": 2,
        "revoked_tasks": 3,
        "revoke_error": None,
    }

    code, out, _ = _run(["revoke", "--sub", "user-7"], capsys)
    assert code == 0
    assert out == "revoke user-7: cancelled 2 run(s), revoked 3 task(s)\n"


def test_revoke_json_partial_revoke_is_its_object_on_stdout_with_exit_1(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    report = {"ok": False, "cancelled_runs": 1, "revoked_tasks": [], "revoke_error": "broker down"}
    monkeypatch.setattr(revoke, "run_revoke", lambda *_a, **_k: report)
    code, out, _ = _run(["revoke", "--sub", "user-7", "--json"], capsys)
    assert code == cli.EXIT_FAILED
    assert _one_object(out)["revoke_error"] == "broker down"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_track_assemble_json_names_the_file_and_run(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    monkeypatch.setattr(track, "assemble", lambda *_a, **_k: {"run_id": "run-42"})
    argv = ["track", "assemble", "--run-dir", "runs/42", "--out", "track.json"]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"wrote": "track.json", "run_id": "run-42"}

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == "track assemble: wrote track.json (run_id=run-42)\n"


# --- guards -------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_guards_catalog_json_wraps_the_rows_the_text_prints(
    capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    code, out, _ = _run(["guards", "catalog", *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert set(payload) == {"verdict", "catalog"} and payload["verdict"] == "never"

    code, out, _ = _run(["guards", "catalog"], capsys)
    assert code == 0
    assert json.loads(out) == payload["catalog"]


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_guards_lacking_json_names_the_gaps(capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]) -> None:
    code, out, _ = _run(["guards", "lacking", *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert set(payload) == {"spec", "lacking"} and payload["spec"] is None

    code, out, _ = _run(["guards", "lacking"], capsys)
    assert code == 0
    assert out == (" ".join(payload["lacking"]) if payload["lacking"] else "(none)") + "\n"  # type: ignore[arg-type]


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_guards_source_ground_json_is_the_verdict(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    (tmp_path / "cited.py").write_text("x = 1\n")
    text = tmp_path / "copy.md"
    text.write_text("A claim [source: cited.py].\n")
    argv = ["guards", "source-ground", "--text", str(text), "--repo", str(tmp_path)]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert set(payload) == {"grounded", "citations", "reason", "verdict"} and payload["grounded"] is True

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == "source-ground: ok\n"


def test_guards_source_ground_json_ungrounded_is_its_object_on_stdout_with_exit_1(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    text = tmp_path / "copy.md"
    text.write_text("A claim with no citation.\n")
    code, out, _ = _run(["guards", "source-ground", "--text", str(text), "--repo", str(tmp_path), "--json"], capsys)
    assert code == cli.EXIT_FAILED
    assert _one_object(out)["grounded"] is False


# --- cutover flip, budget -----------------------------------------------------------------------------------------


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_cutover_flip_json_names_the_root_read_back(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    flags = tmp_path / "flags.json"
    monkeypatch.setattr(cutover, "resolve_flags_path", lambda _p=None: flags)
    monkeypatch.setattr(cutover, "flip_root", lambda *_a, **_k: None)
    monkeypatch.setattr(cutover, "read_cutover_root", lambda _f: "foundry")
    code, out, _ = _run(["cutover", "flip", "--to", "foundry", *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"cutover_root": "foundry", "flags": str(flags)}

    code, out, _ = _run(["cutover", "flip", "--to", "foundry"], capsys)
    assert code == 0
    assert out == "cutover flip → foundry\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_budget_set_json_names_the_ceiling_and_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    path = tmp_path / "budget.yaml"
    monkeypatch.setattr(budget, "default_budget_path", lambda: path)
    code, out, _ = _run(["budget", "set", "--cap", "1500usd/month", *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert payload["path"] == str(path)
    assert {k: payload["ceiling"][k] for k in ("amount", "currency", "period")} == {  # type: ignore[index]
        "amount": 1500,
        "currency": "usd",
        "period": "month",
    }

    code, out, _ = _run(["budget", "set", "--cap", "1500usd/month"], capsys)
    assert code == 0
    assert out == f"budget set: ceiling declared — 1500 usd/month (written to {path})\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_budget_check_json_says_not_configured_with_exit_3(
    capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    code, out, _ = _run(["budget", "check", *spelling], capsys)
    assert code == cli.EXIT_BUDGET_NOT_CONFIGURED
    payload = _one_object(out)
    assert payload["configured"] is False

    code, out, _ = _run(["budget", "check"], capsys)
    assert code == cli.EXIT_BUDGET_NOT_CONFIGURED
    assert out == f"{payload['message']}\n"


# --- deploy --------------------------------------------------------------------------------------------------------

_LOCMEM = "django.core.cache.backends.locmem.LocMemCache"
_IN_MEMORY_LAYER = "channels.layers.InMemoryChannelLayer"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deploy_perimeter_json_without_an_output_dir_names_the_valid_topology(
    capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    code, out, _ = _run(["deploy", "perimeter", *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {
        "mode": "validate",
        "workers": 1,
        "cache_backend": _LOCMEM,
        "channel_layer_backend": _IN_MEMORY_LAYER,
        "asgi_application": None,
        "output_dir": None,
        "written": [],
    }

    code, out, _ = _run(["deploy", "perimeter"], capsys)
    assert code == 0
    assert out == (
        f"deploy perimeter: topology valid (workers=1, cache_backend={_LOCMEM!r}, "
        f"channel_layer_backend={_IN_MEMORY_LAYER!r}) — no --output-dir given, nothing written\n"
    )


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deploy_perimeter_json_with_an_output_dir_names_the_three_files_written(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    output_dir = tmp_path / "manifests"
    argv = [
        "deploy",
        "perimeter",
        "--workers",
        "2",
        "--cache-backend",
        "django.core.cache.backends.redis.RedisCache",
        "--channel-layer-backend",
        "channels_redis.core.RedisChannelLayer",
        "--trusted-address",
        "10.0.0.1",
        "--tls-cert",
        "/etc/tls/dashboard.crt",
        "--tls-key",
        "/etc/tls/dashboard.key",
        "--app-db-role",
        "platform_app",
        "--audit-retention-db-role",
        "platform_audit_retention",
        "--output-dir",
        str(output_dir),
    ]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert payload["mode"] == "render" and payload["output_dir"] == str(output_dir)
    assert payload["written"] == [
        str(output_dir / "pyforge-steward-dashboard@.service"),
        str(output_dir / "pyforge-steward-dashboard.nginx.conf"),
        str(output_dir / "pyforge-steward-dashboard-audit-grants.sql"),
    ]
    assert all(Path(path).is_file() for path in payload["written"])  # type: ignore[union-attr]

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == (
        f"deploy perimeter: rendered daphne unit + nginx edge config + audit-table grants SQL to {output_dir}\n"
    )


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deploy_static_json_names_the_board_and_the_file_written(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    root = tmp_path / "repo"
    (root / "docs" / "dashboard").mkdir(parents=True)
    monkeypatch.setattr("pyforge.steward.deploy.repo_root", lambda: root)
    panel = tmp_path / "panel.html"
    panel.write_text("<div>panel</div>", encoding="utf-8")
    argv = ["deploy", "static", "--board", "demo", "--panel", f"East={panel}"]
    index = root / "docs" / "dashboard" / "demo" / "index.html"
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"board": "demo", "wrote": str(index)}

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == f"deploy static: wrote {index}\n"


def _nic_config(tmp_path: Path) -> Path:
    path = tmp_path / "my-nebari-local.yaml"
    document = {
        "project_name": "my-nebari-local",
        "domain": "nebari.local",
        "repository": {"local": {}},
        "cluster": {"local": {}},
    }
    path.write_text(json.dumps(document), encoding="utf-8")
    return path


def _fake_nic(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, returncode: int, stdout: str) -> None:
    from pyforge.steward import deploy_nic

    def runner(_argv: list[str], _cwd: Path, _env: dict[str, str]) -> SimpleNamespace:
        return SimpleNamespace(returncode=returncode, stdout=stdout, stderr="")

    deps = deploy_nic.NicDeps(root=tmp_path, runner=runner, nic_executable=lambda: "/usr/bin/nic")
    monkeypatch.setattr(deploy_nic, "_production_deps", lambda _root: deps)


@pytest.mark.parametrize(
    ("action", "subcommand"),
    [
        ("validate", "validate"),
        ("up", "deploy"),
        ("kubeconfig", "kubeconfig"),
        ("outputs", "outputs"),
        ("down", "destroy"),
    ],
)
@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deploy_nic_json_names_the_run_and_only_its_redacted_line(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    spelling: tuple[str, ...],
    action: str,
    subcommand: str,
) -> None:
    _fake_nic(tmp_path, monkeypatch, 0, "done\n")
    config = _nic_config(tmp_path)
    argv = ["deploy", "nic", action, "-f", str(config)]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    message = f"deploy nic {action}: nic {subcommand} exited 0: done"
    assert {k: v for k, v in payload.items() if k != "seconds"} == {
        "action": action,
        "subcommand": subcommand,
        "config": "my-nebari-local.yaml",
        "ok": True,
        "exit": 0,
        "message": message,
    }
    assert isinstance(payload["seconds"], float)

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == f"{message}\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_a_failed_nic_run_under_json_is_its_object_on_stdout_with_nics_exit_code(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    _fake_nic(tmp_path, monkeypatch, 3, "final error\n")
    argv = ["deploy", "nic", "validate", "-f", str(_nic_config(tmp_path))]
    code, out, err = _run([*argv, *spelling], capsys)
    assert (code, err) == (3, "")
    payload = _one_object(out)
    assert payload["ok"] is False and payload["exit"] == 3
    assert payload["message"] == "deploy nic validate: nic validate exited 3: final error"

    code, out, err = _run(argv, capsys)
    assert (code, out) == (3, "")
    assert err == f"{payload['message']}\n"


# --- sync ----------------------------------------------------------------------------------------------------------

_SYNC_CONFIG = """\
github:
  project_id: PVT_abc123
  status_field_id: gh_status
  link_field_id: gh_link
  baseline_field_id: gh_baseline
jira:
  base_url: https://example.atlassian.net
  project_key: PROJ
  link_field_id: jira_link
  baseline_field_id: jira_baseline
"""


def _sync_transport(request: object) -> object:
    from pyforge.steward.sync import TransportResponse

    if request.full_url == "https://api.github.com/graphql":  # type: ignore[attr-defined]
        body = json.loads(request.data)  # type: ignore[attr-defined]
        if "items" in body["query"]:
            items = {"nodes": [], "pageInfo": {"hasNextPage": False, "endCursor": None}}
            return TransportResponse(status=200, body=json.dumps({"data": {"node": {"items": items}}}).encode())
        node = {
            "id": "ITEM_1",
            "fieldValues": {
                "nodes": [
                    {"text": "PROJ-1", "field": {"id": "gh_link"}},
                    {"text": "In Progress", "field": {"id": "gh_status"}},
                    {"text": '{"status": "To Do"}', "field": {"id": "gh_baseline"}},
                ]
            },
        }
        return TransportResponse(status=200, body=json.dumps({"data": {"node": node}}).encode())
    fields = {"status": {"name": "To Do"}, "jira_link": "ITEM_1", "jira_baseline": '{"status": "To Do"}'}
    return TransportResponse(status=200, body=json.dumps({"fields": fields}).encode())


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_sync_reconcile_json_carries_the_decision_details(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    config = tmp_path / "sync-config.yaml"
    config.write_text(_SYNC_CONFIG, encoding="utf-8")
    monkeypatch.setattr("pyforge.steward.sync._default_transport", _sync_transport)
    argv = ["sync", "reconcile", "--github-item", "ITEM_1", "--config", str(config), "--dry-run"]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert payload["trigger"] == "single" and payload["dry_run"] is True and payload["ok"] is True
    assert payload["decision"] == "push_to_jira"
    assert payload["github_item_id"] == "ITEM_1" and payload["jira_issue_key"] == "PROJ-1"

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == f"{payload['message']}\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_sync_reconcile_schedule_json_lists_the_candidates(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    config = tmp_path / "sync-config.yaml"
    config.write_text(_SYNC_CONFIG, encoding="utf-8")
    monkeypatch.setattr("pyforge.steward.sync._default_transport", _sync_transport)
    argv = ["sync", "reconcile", "--schedule", "--config", str(config)]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {
        "trigger": "schedule",
        "dry_run": False,
        "ok": True,
        "message": "sync reconcile --schedule: 0 candidates, 0 ok, 0 failed",
        "candidates": [],
    }

    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == "sync reconcile --schedule: 0 candidates, 0 ok, 0 failed\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_a_failed_sync_reconcile_under_json_is_its_object_on_stdout_with_exit_1(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    config = tmp_path / "sync-config.yaml"
    config.write_text(_SYNC_CONFIG, encoding="utf-8")
    failed = DutyResult(
        ok=False, summary="sync reconcile: jira write failed: 500", details={"decision": "push_to_jira"}
    )
    monkeypatch.setattr("pyforge.steward.sync.reconcile", lambda **_k: failed)
    argv = ["sync", "reconcile", "--github-item", "ITEM_1", "--config", str(config)]
    code, out, err = _run([*argv, *spelling], capsys)
    assert (code, err) == (cli.EXIT_FAILED, "")
    assert _one_object(out) == {
        "trigger": "single",
        "dry_run": False,
        "ok": False,
        "message": "sync reconcile: jira write failed: 500",
        "decision": "push_to_jira",
    }

    code, out, err = _run(argv, capsys)
    assert (code, out) == (cli.EXIT_FAILED, "")
    assert err == "sync reconcile: jira write failed: 500\n"


# --- load, passport, quarantine and glass export: the parent's --json, now on the leaf too ------------------------


@pytest.fixture
def stub_vendor_rows(monkeypatch: pytest.MonkeyPatch) -> None:
    from pyforge.steward import passport, quarantine

    minted = {"status": "minted", "passport_id": "p-1", "vendor_id": "acme"}
    monkeypatch.setattr(passport, "mint_vendor_passport", lambda **_k: minted)
    monkeypatch.setattr(quarantine, "list_quarantine_shelf", lambda **_k: {"status": "ok", "count": 0, "rows": []})


_PARENT_AND_LEAF = [
    (["load", "--json", "inbound"], ["load", "inbound"], ["--file", "missing.csv", "--waybill", "w1"]),
    (
        ["load", "--json", "outbound"],
        ["load", "outbound"],
        ["--file", "missing.csv", "--waybill", "w1", "--slice", "s1", "--signer", "ops"],
    ),
    (["passport", "--json", "mint"], ["passport", "mint"], ["--vendor-id", "acme"]),
    (["quarantine", "--json", "shelf"], ["quarantine", "shelf"], []),
    (["glass", "--json", "export"], ["glass", "export"], []),
]


@pytest.mark.parametrize(("parent", "leaf", "rest"), _PARENT_AND_LEAF)
@pytest.mark.parametrize("spelling", [("--json",), ("--format", "json")])
def test_the_leaf_spelling_prints_what_the_parent_flag_prints(
    stub_vendor_rows: None,
    capsys: pytest.CaptureFixture[str],
    parent: list[str],
    leaf: list[str],
    rest: list[str],
    spelling: tuple[str, ...],
) -> None:
    if leaf == ["glass", "export"] and spelling[0] == "--format":
        pytest.skip("glass export's --format picks csv or markdown; its JSON spelling is --json")
    expected = _run([*parent, *rest], capsys)
    got = _run([*leaf, *rest, *spelling], capsys)
    assert got == expected
    code, out, err = got
    json.loads(out or err)


@pytest.mark.parametrize("verb", ["inbound", "outbound"])
@pytest.mark.parametrize("spelling", SPELLINGS)
def test_a_failure_that_is_already_an_object_is_that_object_on_one_stderr_line(
    capsys: pytest.CaptureFixture[str], verb: str, spelling: tuple[str, ...]
) -> None:
    rest = ["--file", "missing.csv", "--waybill", "w1"]
    if verb == "outbound":
        rest += ["--slice", "s1", "--signer", "ops"]
    code, out, err = _run(["load", verb, *rest, *spelling], capsys)
    assert (code, out) == (cli.EXIT_FAILED, "")
    assert len(err.splitlines()) == 1
    payload = json.loads(err)
    assert set(payload) == {"ok", "message"} and payload["ok"] is False
    assert str(payload["message"]).startswith(f"load {verb}: ")
    assert str(payload["message"]).endswith("missing.csv: not found")


@pytest.fixture
def stub_estate(monkeypatch: pytest.MonkeyPatch) -> dict[str, DutyResult]:
    """Each estate verb's runner answers the result set for it here; the duty's JSON is that result's record."""
    from pyforge.steward import estate, estate_realize, estate_reconcile, estate_verify

    class _AnyDeps:
        def __getattr__(self, _name: str) -> None:
            return None

    answers: dict[str, DutyResult] = {}
    monkeypatch.setattr(estate, "_production_deps", lambda _root: _AnyDeps())
    monkeypatch.setattr(estate, "run_refresh", lambda _deps, **_k: answers["refresh"])
    monkeypatch.setattr(estate_reconcile, "production_reconcile_seams", lambda _runner: _AnyDeps())
    monkeypatch.setattr(estate_reconcile, "ReconcileDeps", lambda **_k: None)
    monkeypatch.setattr(estate_reconcile, "run_reconcile", lambda _deps, **_k: answers["reconcile"])
    monkeypatch.setattr(estate_verify, "production_verify_deps", lambda _root: None)
    monkeypatch.setattr(estate_verify, "run_verify", lambda _deps, **_k: answers["verify"])
    monkeypatch.setattr(estate_realize, "production_realize_deps", lambda _root: None)
    monkeypatch.setattr(estate_realize, "run_realize", lambda _deps, **_k: answers["realize"])
    return answers


_ESTATE_RECORDS = [
    (
        "refresh",
        DutyResult(
            ok=True,
            summary="estate refresh: journal → .steward/estate/refresh.json\nrealize-due: pixi",
            details={"journal_path": Path(".steward/estate/refresh.json"), "steps": [{"argv": ["pixi"], "exit": 0}]},
        ),
    ),
    (
        "reconcile",
        DutyResult(
            ok=True,
            summary="estate reconcile: generators and checks journaled\nmoved paths: 0",
            details={"reconcile": {"generators": [], "checks": [], "moved_paths": []}},
        ),
    ),
    (
        "verify",
        DutyResult(
            ok=True,
            summary="estate verify: ok\njournal → .steward/estate/verify.json",
            details={"journal_path": ".steward/estate/verify.json", "verify": {"platforms": {}, "rows": []}},
        ),
    ),
    ("realize", DutyResult(ok=True, summary="pixi", details={"due": ["pixi"], "plan": True})),
]


@pytest.mark.parametrize(("verb", "answer"), _ESTATE_RECORDS)
@pytest.mark.parametrize("spelling", SPELLINGS)
def test_estate_json_is_the_verbs_record_and_its_text(
    stub_estate: dict[str, DutyResult],
    capsys: pytest.CaptureFixture[str],
    spelling: tuple[str, ...],
    verb: str,
    answer: DutyResult,
) -> None:
    stub_estate[verb] = answer
    code, out, _ = _run(["estate", verb, *spelling], capsys)
    assert code == 0
    expected = json.loads(json.dumps(answer.details, default=str))
    assert _one_object(out) == {**expected, "ok": True, "message": answer.summary}

    code, out, _ = _run(["estate", verb], capsys)
    assert code == 0
    assert out == f"{answer.summary}\n"


def test_a_failed_estate_verify_under_json_is_its_record_on_stdout_with_the_failing_exit(
    stub_estate: dict[str, DutyResult], capsys: pytest.CaptureFixture[str]
) -> None:
    record = {"journal_path": ".steward/estate/verify.json", "verify": {"platforms": {}, "rows": [{"verdict": "red"}]}}
    stub_estate["verify"] = DutyResult(ok=False, summary="estate verify: FAIL\njournal → x", details=record)
    code, out, _ = _run(["estate", "verify", "--json"], capsys)
    assert code == cli.EXIT_FAILED
    assert _one_object(out) == {**record, "ok": False, "message": "estate verify: FAIL\njournal → x"}


def test_an_estate_refusal_under_json_is_one_json_line_on_stderr_with_its_exit(
    stub_estate: dict[str, DutyResult], capsys: pytest.CaptureFixture[str]
) -> None:
    stub_estate["reconcile"] = DutyResult(
        ok=False, summary="estate reconcile: refused — dirty", details={"exit_code": 3}
    )
    code, out, err = _run(["estate", "reconcile", "--json"], capsys)
    assert (code, out) == (3, "")
    assert _error_line(err) == {
        "tool": "steward",
        "error": "DutyFailed",
        "message": "estate reconcile: refused — dirty",
    }


def test_a_quarantine_admit_crash_under_json_is_one_json_line_on_stderr(capsys: pytest.CaptureFixture[str]) -> None:
    argv = ["quarantine", "admit", "--vendor-id", "acme", "--arrived-at", "not-a-date"]
    code, out, err = _run([*argv, "--json"], capsys)
    assert code == cli.EXIT_FAILED
    assert out == ""
    payload = _error_line(err)
    assert payload["error"] == "DutyFailed"
    assert str(payload["message"]).startswith("quarantine failed: ")

    code, out, err = _run(argv, capsys)
    assert code == cli.EXIT_FAILED
    assert err == f"{payload['message']}\n"
