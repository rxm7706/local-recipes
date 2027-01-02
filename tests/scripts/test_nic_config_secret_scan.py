"""``scripts/nic_config_secret_scan.py`` and its pre-commit hook (steward Story 118.9, STEWRD-CAP-178).

No secret-shaped value enters a tracked NIC config: the hook scans each staged file under
``src/platform/deploy/nic/`` with ``steward keys audit --secrets``'s pattern table, read from ``keys.py``'s
source, and refuses a planted value. The tracked Hetzner profile names env-var names only and nic's own
``gitops/`` branch.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "nic_config_secret_scan.py"
REGISTRY = ROOT / "scripts" / "gate_flags.toml"
KEYS_MODULE = ROOT / "src" / "shared" / "packages" / "pyforge-steward" / "src" / "pyforge" / "steward" / "keys.py"
CORE_SRC = ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src"
SYSTEM_PYTHON = Path("/usr/bin/python3")
NIC_DIR = ROOT / "src" / "platform" / "deploy" / "nic"
PLANTED = "AGE-SECRET-KEY-1TEST00FAKE00PLACEHOLDER00NOTREAL00SYNTHETIC"
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


def _load():
    spec = importlib.util.spec_from_file_location("nic_config_secret_scan_under_test", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def test_the_pattern_table_is_the_one_keys_audit_uses() -> None:
    names = [name for name, _pattern in _load().load_patterns()]
    assert names == [
        "anthropic-api-key",
        "age-identity",
        "pem-private-key-header",
        "pem-block-base64",
        "github-token",
        "github-fine-grained-token",
        "hetzner-api-token",
    ]
    # Parity with the table keys itself compiles: the same pattern text and the same flags, so an
    # argument the source reader would drop cannot leave this hook scanning a different table.
    from pyforge.steward.keys import _SECRET_PATTERNS

    loaded = [(name, pattern.pattern, pattern.flags) for name, pattern in _load().load_patterns()]
    assert loaded == [(name, pattern.pattern, pattern.flags) for name, pattern in _SECRET_PATTERNS]


@pytest.mark.parametrize(
    "entry",
    [
        're.compile("a", flags=re.IGNORECASE)',
        're.compile("a", re.IGNORECASE)',
        're.compile(pattern="a")',
        're.match("a")',
    ],
)
def test_a_table_entry_with_an_argument_the_reader_would_drop_cannot_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], entry: str
) -> None:
    mod = _load()
    keys = tmp_path / "keys.py"
    keys.write_text(f'import re\n_SECRET_PATTERNS = (("x", {entry}),)\n', encoding="utf-8")
    with pytest.raises(ValueError):
        mod.load_patterns(keys)
    clean = tmp_path / "clean.yaml"
    clean.write_text("env: GITOPS_DEPLOY_KEY\n", encoding="utf-8")
    monkeypatch.setattr(mod, "KEYS_MODULE", keys)
    assert mod.main([str(clean)]) == 2
    assert "could not run" in capsys.readouterr().out


def test_a_planted_secret_is_refused_by_name_not_value(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    config = tmp_path / "my-nebari-hetzner.yaml"
    config.write_text(f"project_name: x\nrepository:\n  existing:\n    key: {PLANTED}\n", encoding="utf-8")
    assert _load().main([str(config)]) == 1
    out = capsys.readouterr().out
    assert f"{config}:4 matches the 'age-identity' plaintext-secret pattern" in out
    assert PLANTED not in out


def test_env_var_names_pass(tmp_path: Path) -> None:
    config = tmp_path / "clean.yaml"
    config.write_text("auth:\n  ssh:\n    env: GITOPS_DEPLOY_KEY\n", encoding="utf-8")
    assert _load().main([str(config)]) == 0


def test_a_missing_file_or_table_cannot_run(tmp_path: Path) -> None:
    mod = _load()
    assert mod.main([str(tmp_path / "absent.yaml")]) == 2
    (tmp_path / "keys.py").write_text("OTHER = 1\n", encoding="utf-8")
    with pytest.raises(ValueError):
        mod.load_patterns(tmp_path / "keys.py")
    (tmp_path / "keys.py").write_text('_SECRET_PATTERNS = (("x", "not-a-call"),)\n', encoding="utf-8")
    with pytest.raises(ValueError):
        mod.load_patterns(tmp_path / "keys.py")
    (tmp_path / "keys.py").write_text('_SECRET_PATTERNS = (("x",),)\n', encoding="utf-8")
    with pytest.raises(ValueError):
        mod.load_patterns(tmp_path / "keys.py")
    (tmp_path / "keys.py").write_text("_SECRET_PATTERNS = []\n", encoding="utf-8")
    with pytest.raises(ValueError):
        mod.load_patterns(tmp_path / "keys.py")


def test_the_script_exits_one_on_a_planted_secret(tmp_path: Path) -> None:
    config = tmp_path / "leak.yaml"
    config.write_text(f"-----BEGIN OPENSSH PRIVATE KEY-----\n{PLANTED}\n", encoding="utf-8")
    proc = subprocess.run([sys.executable, str(SCRIPT), str(config)], capture_output=True, text=True, check=False)
    assert proc.returncode == 1
    assert "pem-private-key-header" in proc.stdout and PLANTED not in proc.stdout


def test_the_pre_commit_stage_runs_the_scan_over_the_nic_configs() -> None:
    config = yaml.safe_load((ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8"))
    assert "pre-commit" in config["default_install_hook_types"]
    hooks = {hook["id"]: hook for repo in config["repos"] for hook in repo["hooks"]}
    hook = hooks["nic-config-secret-scan"]
    assert hook["entry"] == "scripts/nic_config_secret_scan.py"
    assert hook["language"] == "script" and hook["stages"] == ["pre-commit"]
    assert re.match(hook["files"], "src/platform/deploy/nic/my-nebari-hetzner.yaml")
    assert not re.match(hook["files"], "src/platform/config/flags.json")


def test_every_tracked_nic_config_is_clean() -> None:
    configs = sorted(NIC_DIR.glob("*.yaml"))
    assert configs
    assert _load().main([str(path) for path in configs]) == 0


def test_the_tracked_hetzner_config_uses_nics_branch_and_names_no_secret() -> None:
    text = (NIC_DIR / "my-nebari-hetzner.yaml").read_text(encoding="utf-8")
    document = yaml.safe_load(text)
    assert set(document["cluster"]) == {"hetzner"}
    existing = document["repository"]["existing"]
    assert existing["url"] == "git@github.com:rxm7706/local-recipes.git"
    assert existing["branch"] == existing["path"] == f"gitops/{document['project_name']}"
    assert existing["auth"] == {"ssh": {"env": "GITOPS_DEPLOY_KEY"}}
    assert "GIT_TOKEN" not in text
    # Operator-owned values are named placeholders on a reserved TLD, never invented.
    assert document["domain"].endswith(".invalid")
    assert document["certificate"]["acme"]["email"].endswith(".invalid")


def test_every_hook_type_is_named_where_a_reader_learns_the_hooks() -> None:
    text = (ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8")
    types = yaml.safe_load(text)["default_install_hook_types"]
    assert types == ["pre-commit", "commit-msg", "pre-push"]
    assert "either policy hook" not in text  # three hook types, not two
    tutorial = (ROOT / "docs" / "tutorials" / "onboard-a-machine.md").read_text(encoding="utf-8")
    samples = re.findall(r"git-hooks: installed in the shared hooks directory: (.+)", tutorial)
    assert samples and all(sample.split(", ") == types for sample in samples)


def _git_env() -> dict[str, str]:
    env = {key: value for key, value in os.environ.items() if key not in _LEAKY_GIT_VARS and not key.startswith("GIT_")}
    env.pop("PYTHONPATH", None)
    return env


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=repo, capture_output=True, text=True, check=True, env=_git_env()
    ).stdout


def _system_python() -> str:
    assert SYSTEM_PYTHON.is_file()
    return str(SYSTEM_PYTHON)


def _copy_stdlib_reader(repo: Path) -> None:
    source = CORE_SRC / "pyforge" / "core" / "gate_switch.py"
    if not source.is_file():
        return
    target = repo / "src" / "shared" / "packages" / "pyforge-core" / "src" / "pyforge" / "core" / "gate_switch.py"
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(source, target)
    init = CORE_SRC / "pyforge" / "core" / "__init__.py"
    shutil.copy(init, target.parent / "__init__.py")


def _seed_secret_scans(repo: Path, *, variant: str, origin_main: bool) -> Path:
    """A fixture checkout whose origin/main holds the secret_scans switch, scanned by system Python."""
    script = repo / "scripts" / "nic_config_secret_scan.py"
    script.parent.mkdir(parents=True)
    shutil.copy(SCRIPT, script)
    shutil.copy(REGISTRY, repo / "scripts" / "gate_flags.toml")
    keys = repo / "src" / "shared" / "packages" / "pyforge-steward" / "src" / "pyforge" / "steward" / "keys.py"
    keys.parent.mkdir(parents=True)
    shutil.copy(KEYS_MODULE, keys)
    _copy_stdlib_reader(repo)
    flags = repo / "src" / "platform" / "config" / "flags.json"
    flags.parent.mkdir(parents=True)
    flags.write_text(
        json.dumps(
            {
                "flags": {
                    "pyforge.steward.gate_flags": {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": "on",
                    },
                    "pyforge.guild.gate.secret_scans": {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": variant,
                    },
                }
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    planted = repo / "leak.yaml"
    planted.write_text(f"-----BEGIN OPENSSH PRIVATE KEY-----\n{PLANTED}\n", encoding="utf-8")
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "scripts-test@example.com")
    _git(repo, "config", "user.name", "Scripts Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "fixture holds the secret-scan switch")
    sha = _git(repo, "rev-parse", "HEAD").strip()
    if origin_main:
        _git(repo, "update-ref", "refs/remotes/origin/main", sha)
    return planted


def test_system_python_skips_the_scan_when_secret_scans_is_off_on_origin_main(tmp_path: Path) -> None:
    """Pre-commit runs this hook with system Python, which cannot import pyforge."""
    repo = tmp_path / "repo"
    planted = _seed_secret_scans(repo, variant="off", origin_main=True)
    python = _system_python()
    cannot_import = subprocess.run(
        [python, "-c", "import pyforge.core.gate_flags"],
        capture_output=True,
        text=True,
        check=False,
        env=_git_env(),
    )
    assert cannot_import.returncode != 0
    proc = subprocess.run(
        [python, str(repo / "scripts" / "nic_config_secret_scan.py"), str(planted)],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
        env=_git_env(),
    )
    assert proc.returncode == 0
    assert "skipped secret_scans: switch off" in proc.stdout
    assert PLANTED not in proc.stdout


def test_system_python_scans_when_the_origin_main_source_is_missing(tmp_path: Path) -> None:
    """A missing switch source fail-opens: the scan still refuses a planted secret."""
    repo = tmp_path / "repo"
    planted = _seed_secret_scans(repo, variant="off", origin_main=False)
    proc = subprocess.run(
        [_system_python(), str(repo / "scripts" / "nic_config_secret_scan.py"), str(planted)],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
        env=_git_env(),
    )
    assert proc.returncode == 1
    assert "pem-private-key-header" in proc.stdout
    assert PLANTED not in proc.stdout
