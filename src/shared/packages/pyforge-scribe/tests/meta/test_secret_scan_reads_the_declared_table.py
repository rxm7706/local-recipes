"""Meta test -- scribe's secret scan reads steward's declared pattern table and refuses each family it declares
(scribe Story 46.2, SCRIBE-CAP-40).

The table is `_SECRET_PATTERNS` in steward's `keys.py`, the one `steward keys audit --secrets` and the NIC-config
pre-commit hook use. This test reads it from the checkout, so it is a live-tree test: it fails when scribe's default
table lacks a pattern steward declares (a copy that drifted), and when `capture()` writes a value of any family
instead of refusing it. Every value is assembled from pieces, so no file here holds a secret-shaped string.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.scribe.capture import capture
from pyforge.scribe.secret_scan import SecretRefusedError, _read_table, load_patterns

pytestmark = pytest.mark.live_tree

_KEYS = Path("src/shared/packages/pyforge-steward/src/pyforge/steward/keys.py")


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


#: One value of each family steward declares, plus the local one, assembled at run time.
_FAMILIES = {
    "anthropic-api-key": "sk-" + "ant-" + "a1" * 12,
    "age-identity": "AGE-SECRET-" + "KEY-1" + "Q" * 24,
    "pem-private-key-header": "-----BEGIN " + "OPENSSH PRIVATE KEY-----",
    "github-token": "gh" + "p_" + "aB1" * 14,
    "github-fine-grained-token": "github_" + "pat_" + "A1" * 12,
    "hetzner-api-token": "aB" * 32,
    "password-assignment": "DB_PASSWORD" + "=" + "correct-horse-battery",
}


def test_the_default_table_holds_every_pattern_steward_declares() -> None:
    declared = [name for name, _ in _read_table(_repo_root() / _KEYS)]
    held = [name for name, _ in load_patterns()]

    assert declared  # the table is not empty, so this is not a vacuous pass
    assert held[: len(declared)] == declared
    assert held[len(declared) :] == ["password-assignment"]


@pytest.mark.parametrize("family", sorted(_FAMILIES))
def test_a_capture_of_each_family_is_refused_and_writes_nothing(tmp_path: Path, family: str) -> None:
    root = tmp_path / ".agents" / "memory"
    (root / "hubs").mkdir(parents=True)
    (root / "hubs" / "feedback.md").write_text("# Feedback\n\n## Entries\n", encoding="utf-8")
    value = _FAMILIES[family]

    with pytest.raises(SecretRefusedError) as raised:
        capture(root, "feedback", f"A rule that carries {value} by mistake.", description="A rule.")

    assert family in str(raised.value)
    assert value not in str(raised.value)
    assert list(root.rglob("*.md")) == [root / "hubs" / "feedback.md"]
    assert (root / "hubs" / "feedback.md").read_text(encoding="utf-8") == "# Feedback\n\n## Entries\n"
    assert not (root / "feedback").exists()
