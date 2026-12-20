"""pyforge.scribe.secret_scan -- no capture or promotion writes a secret-shaped value (Story 46.2, SCRIBE-CAP-40).

Team memory is checked in, and this repository is public. `capture()` and a promotion call `refuse_secrets()` /
`refuse_secret_notes()` BEFORE any write, so a match leaves the tree as it was; the CLI turns the refusal into scribe's
declared `could-not-run` code, 2, the code every other refusal of the station already carries.

The pattern table is not a copy. Steward declares it once, as `_SECRET_PATTERNS` in its `keys.py` (the table
`steward keys audit --secrets` and the NIC-config pre-commit hook use), and a station never imports another station's
package, so this module reads that assignment from the file's source with `ast`, the way
`scripts/nic_config_secret_scan.py` does. Two things follow:

* the table is whatever steward declares today: a pattern steward adds reaches scribe with no change here;
* the file must be reachable. It is found beside this package (the monorepo's `src/shared/packages/`) or above the
  working directory; when neither holds it, `load_patterns()` raises `SecretTableUnavailableError` naming the paths it
  looked for, and a capture refuses with it. A gate that cannot read its rules does not pass.

Steward's table has no assignment shape (`password = ...`), and adding one there would change `steward keys audit` for
every tracked file, so this module holds the one pattern steward lacks, `password-assignment`, beside the table it
reads: a `password`, `passwd` or `passphrase` key assigned a value after `=` (an unquoted one that starts like an access or a call is code, not a value), or a quoted value after `:`.

A finding names where it matched (`text` or `description`), the line and the pattern, never the value.
"""

from __future__ import annotations

import ast
import re
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache
from pathlib import Path

from pyforge.core.errors import PyforgeError

#: The steward module that declares the table, relative to the folder that holds the station packages.
_KEYS_RELATIVE = Path("pyforge-steward") / "src" / "pyforge" / "steward" / "keys.py"
_PACKAGES_RELATIVE = Path("src") / "shared" / "packages"
_TABLE_NAME = "_SECRET_PATTERNS"

Patterns = tuple[tuple[str, re.Pattern[str]], ...]

#: The patterns steward's table lacks (see the module docstring). A value written as a placeholder (`<...>`, `$VAR`,
#: `${...}`, `*`) is not a value, and neither is an unquoted one that starts like an attribute access, a call or an index
#: (`os.environ[...]`, `process.env.X`, `get_password()`): code that reads a password holds none. A quoted value is a
#: value whatever it holds; an unquoted `name.rest` is skipped, the one shape this rule gives up.
_LOCAL_PATTERNS: Patterns = (
    (
        "password-assignment",
        re.compile(
            r"""(?i)(?<![a-z0-9])(?:password|passwd|passphrase)\b\s*=\s*"""
            r"""(?:["'][^"'\s<>${}*]{6,}|(?![a-z_]\w*[.(\[])[^\s"'`<>${}*]{6,})"""
            r"""|["']?(?<![a-z0-9])(?:password|passwd|passphrase)\b["']?\s*:\s*["'][^"'\s<>${}*]{6,}["']"""
        ),
    ),
)


class SecretTableUnavailableError(PyforgeError, ValueError):
    """Steward's pattern table could not be found or read; nothing is scanned, so nothing may be written."""


class SecretRefusedError(PyforgeError, ValueError):
    """A capture or promotion holds a secret-shaped value. The message names each pattern, never the value."""

    def __init__(self, findings: Sequence[str]) -> None:
        self.findings = tuple(findings)
        super().__init__("refused: " + "; ".join(self.findings) + " -- nothing was written")


@dataclass(frozen=True)
class SecretFinding:
    """One match: where it sits, the line (1-based) and the pattern's name. Never the matched text."""

    where: str
    line: int
    pattern: str

    def describe(self) -> str:
        return f"the {self.where} matches the {self.pattern!r} secret pattern (line {self.line})"


def _candidate_keys_files(start: Path | None) -> list[Path]:
    roots = [Path(__file__).resolve()]
    roots.append((start if start is not None else Path.cwd()).resolve())
    candidates: list[Path] = []
    for root in roots:
        for ancestor in (root, *root.parents):
            for candidate in (ancestor / _PACKAGES_RELATIVE / _KEYS_RELATIVE, ancestor / _KEYS_RELATIVE):
                if candidate not in candidates:
                    candidates.append(candidate)
    return candidates


def _read_table(module: Path) -> Patterns:
    """The `(name, pattern)` pairs of `_SECRET_PATTERNS = (("name", re.compile("literal")), ...)` in `module`'s source."""
    tree = ast.parse(module.read_text(encoding="utf-8"), filename=str(module))
    for node in tree.body:
        target: ast.expr
        value: ast.expr | None
        if isinstance(node, ast.AnnAssign):
            target, value = node.target, node.value
        elif isinstance(node, ast.Assign) and len(node.targets) == 1:
            target, value = node.targets[0], node.value
        else:
            continue
        if not (isinstance(target, ast.Name) and target.id == _TABLE_NAME):
            continue
        if not isinstance(value, ast.Tuple):
            break
        table: list[tuple[str, re.Pattern[str]]] = []
        for element in value.elts:
            if not (isinstance(element, ast.Tuple) and len(element.elts) == 2):
                raise ValueError(f"{_TABLE_NAME} entry is not a (name, re.compile(...)) pair")
            name, call = element.elts
            if not (
                isinstance(name, ast.Constant)
                and isinstance(name.value, str)
                and isinstance(call, ast.Call)
                and isinstance(call.func, ast.Attribute)
                and call.func.attr == "compile"
                and not call.keywords
                and len(call.args) == 1
                and isinstance(call.args[0], ast.Constant)
                and isinstance(call.args[0].value, str)
            ):
                raise ValueError(f"{_TABLE_NAME} entry is not a (name, re.compile('literal')) pair")
            table.append((name.value, re.compile(call.args[0].value)))
        if table:
            return tuple(table)
        break
    raise ValueError(f"no {_TABLE_NAME} table")


@cache
def _load(keys_module: Path) -> Patterns:
    try:
        return _read_table(keys_module) + _LOCAL_PATTERNS
    except (OSError, SyntaxError, ValueError, re.error) as exc:
        raise SecretTableUnavailableError(f"cannot read the secret-pattern table in {keys_module}: {exc}") from exc


def load_patterns(keys_module: Path | None = None, *, start: Path | None = None) -> Patterns:
    """Steward's declared table plus this module's one local pattern.

    `keys_module` names the file to read (a test plants one); otherwise it is found beside this package or above
    `start` (default: the working directory). Raises `SecretTableUnavailableError` when it cannot be read.
    """
    if keys_module is not None:
        return _load(keys_module)
    candidates = _candidate_keys_files(start)
    for candidate in candidates:
        if candidate.is_file():
            return _load(candidate)
    looked = ", ".join(str(candidate) for candidate in candidates[:4])
    raise SecretTableUnavailableError(
        f"cannot find steward's secret-pattern table ({_TABLE_NAME} in pyforge-steward's keys.py); looked for it at "
        f"{looked}, ... -- run scribe from the repository, which holds it"
    )


def scan_text(text: str, *, where: str, patterns: Patterns | None = None) -> list[SecretFinding]:
    """Every pattern match in `text`, as findings that name `where`, the line and the pattern, never the value."""
    table = patterns if patterns is not None else load_patterns()
    findings: list[SecretFinding] = []
    for lineno, line in enumerate(text.replace("\x00", "").split("\n"), start=1):
        for name, pattern in table:
            if pattern.search(line):
                findings.append(SecretFinding(where=where, line=lineno, pattern=name))
    return findings


def refuse_secrets(
    *,
    text: str,
    description: str | None = None,
    enforcement: str | None = None,
    patterns: Patterns | None = None,
) -> None:
    """Raise `SecretRefusedError` when `text`, `description` or `enforcement` holds a secret-shaped value."""
    table = patterns if patterns is not None else load_patterns()
    findings = scan_text(text, where="text", patterns=table)
    if description is not None:
        findings += scan_text(description, where="description", patterns=table)
    if enforcement is not None:
        findings += scan_text(enforcement, where="enforcement", patterns=table)
    if findings:
        raise SecretRefusedError([finding.describe() for finding in findings])
