"""Unit tests for pyforge.scribe.secret_scan -- no capture or promotion writes a secret-shaped value (Story 46.2).

Every secret-shaped value here is assembled at run time from pieces, so no file of the repository holds one. The table
under test is a planted `keys.py` (the module reads steward's declaration from source; a planted one proves it reads
rather than copies); the live table is read by `tests/meta/test_secret_scan_reads_the_declared_table.py`.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.scribe.secret_scan import (
    SecretRefusedError,
    SecretTableUnavailableError,
    load_patterns,
    refuse_secrets,
    scan_text,
)

_PLANTED = 'import re\n\n_SECRET_PATTERNS = (("planted-token", re.compile(r"zz-[a-z]{8}")),)\n'


@pytest.fixture()
def planted_keys(tmp_path: Path) -> Path:
    path = tmp_path / "keys.py"
    path.write_text(_PLANTED, encoding="utf-8")
    return path


def test_the_table_is_read_from_the_named_module_never_copied(planted_keys: Path) -> None:
    names = [name for name, _ in load_patterns(planted_keys)]

    assert names == ["planted-token", "password-assignment"]
    assert [f.pattern for f in scan_text("a zz-abcdefgh b", where="text", patterns=load_patterns(planted_keys))] == [
        "planted-token"
    ]


@pytest.mark.parametrize(
    "source",
    [
        "x = 1\n",  # no table
        "_SECRET_PATTERNS = ()\n",  # an empty table scans nothing
        'import re\n_SECRET_PATTERNS = (("n", re.compile(PATTERN)),)\n',  # not a literal
        'import re\n_SECRET_PATTERNS = (("n", re.compile("a", re.I)),)\n',  # a flag would be dropped
        "def broken(:\n",  # not Python
    ],
)
def test_a_table_that_cannot_be_read_is_unavailable_never_empty(tmp_path: Path, source: str) -> None:
    keys = tmp_path / "keys.py"
    keys.write_text(source, encoding="utf-8")

    with pytest.raises(SecretTableUnavailableError, match="cannot read the secret-pattern table"):
        load_patterns(keys)


def test_a_missing_module_is_unavailable_naming_the_path(tmp_path: Path) -> None:
    with pytest.raises(SecretTableUnavailableError, match="keys.py"):
        load_patterns(tmp_path / "absent" / "keys.py")


@pytest.mark.parametrize(
    "line",
    [
        "PASSWORD" + "=" + "correct-horse-battery",
        "export DB_PASSWORD" + "=" + "'hunter2hunter2'",
        '"password"' + ": " + '"s3cretvalue"',
        "passphrase" + " = " + "open-sesame-now",
        "password" + " = " + '"hunter2.hunter2"',  # a quoted value is a value, dots and all
        "PASSWORD" + "=" + "creds_tuple",  # a bare name is not an access or a call: it may be the value
    ],
)
def test_a_password_assignment_is_a_secret(planted_keys: Path, line: str) -> None:
    findings = scan_text(f"note\n{line}\n", where="text", patterns=load_patterns(planted_keys))

    assert [(f.pattern, f.line) for f in findings] == [("password-assignment", 2)]


@pytest.mark.parametrize(
    "line",
    [
        "Never put a password in a commit.",
        "password" + ": " + "required",  # prose, not an assignment
        "PASSWORD" + "=" + "$DB_PASSWORD",
        "PASSWORD" + "=" + "<your password>",
        "password" + " = " + "${VAULT_VALUE}",
        "PASSWORD" + "=" + "****",
        "PASSWORD" + "=" + "short",
        # code that reads a password starts like an attribute access, a call or an index: not a value
        "password" + " = " + 'os.environ["DB_SECRET"]',
        "const password" + " = " + "process.env.DB_SECRET",
        "password" + " = " + "getpass.getpass()",
        "password" + " = " + "get_password()",
        "password" + " = " + "keyring[entry]",
    ],
)
def test_a_sentence_or_a_placeholder_about_a_password_is_not_a_secret(planted_keys: Path, line: str) -> None:
    assert scan_text(line, where="text", patterns=load_patterns(planted_keys)) == []


def test_a_finding_names_where_the_line_and_the_pattern_never_the_value(planted_keys: Path) -> None:
    value = "zz-" + "abcdefgh"
    patterns = load_patterns(planted_keys)

    with pytest.raises(SecretRefusedError) as raised:
        refuse_secrets(text=f"first line\nsecond {value}", description=f"has {value} too", patterns=patterns)

    message = str(raised.value)
    assert "the text matches the 'planted-token' secret pattern (line 2)" in message
    assert "the description matches the 'planted-token' secret pattern (line 1)" in message
    assert value not in message
    assert "nothing was written" in message


def test_clean_text_and_description_pass(planted_keys: Path) -> None:
    refuse_secrets(text="Run the tests first.", description="Run tests first.", patterns=load_patterns(planted_keys))
