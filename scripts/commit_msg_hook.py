#!/usr/bin/env python3
"""``commit-msg`` hook: a commit message carries no ``Co-Authored-By:`` line
and no AI-attribution trailer (steward Story 66.2, ``spec-pyforge-steward``
CAP-154 -- the AGENTS.md policy line, enforced instead of stated).

Also WARNS (never refuses) on Story 59.6 / CAP-137's commit-subject shape
(Ruling 17, ``archive/docs/dreams/vocabulary-one-name-one-job.md``): a Capitalized
sentence, no trailing period, conventional ``type(scope):`` allowed only
under ``recipes/`` and the CFE changelog. Ruling 17 calls this "the one
shape a commit hook can enforce", but several already-live machine commit
generators (``pyforge-marshal``'s dispatch/land/deploy flows, e.g.
``"marshal: reconcile spec-surface drift for ..."``) predate the rule and
are out of this story's scope to migrate -- making the shape check BLOCKING
would refuse those commits today. It stays advisory until those call sites
are brought into line (tracked as follow-up, not this story). The
auto-checkpoint marker is excluded even from the warning: it is a
deliberately internal, never-pushed commit shape (``worktree_checkpoint.py``)
that would otherwise warn on every idle checkpoint, drowning the signal.

Also refuses a commit whose author or committer is a test fixture's identity
(steward Story 171.1, STEWRD-CAP-212): an email with no domain, or in a domain
reserved for documentation, tests and local names, or in a domain of one
label. A fixture's pair, ``t`` and ``t@example.com``, sat in the clone's own
``.git/config`` from 2026-09-20 to 2026-12-23 and authored more than ten
thousand commits, because nothing read a commit's author. The refusal names
the address and says which configuration key gives it, or that none does. Git
runs this hook when ``git commit`` makes a commit and when ``git merge`` makes
a merge commit, unless ``--no-verify`` is given. ``cherry-pick``, ``revert``,
``rebase``, ``am`` and ``commit-tree`` can each make a commit without it, so a
wrong identity is caught at the next ``git commit`` that runs its hooks, and
may pass until then.

Invoked by pre-commit with the message file as the only argument. Comment
lines (``#``) are ignored, the way git does. Names the rule and the offending
line for the blocking check, and exits 1; a clean message exits 0.

    python scripts/commit_msg_hook.py .git/COMMIT_EDITMSG
"""
from __future__ import annotations

import functools
import importlib.util
import re
import subprocess
import sys
from pathlib import Path
from types import ModuleType

RULE = "AGENTS.md § Policy: commit messages carry no `Co-Authored-By` line and no AI attribution"
PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("Co-Authored-By trailer", re.compile(r"^\s*co-authored-by\s*:", re.I)),
    ("AI-attribution line", re.compile(r"generated (with|by) \[?(claude|copilot|gemini|cursor|codex|chatgpt|openai|anthropic)", re.I)),
    ("AI-attribution emoji line", re.compile(r"^\s*🤖")),
)

IDENTITY_RULE = "a commit's author and committer are never a test fixture's identity (STEWRD-CAP-212)"
# RFC 2606 and RFC 6761 reserve these names for documentation and tests, and RFC 6762 keeps `local` for names on the
# local link: mail reaches no address in or under one. Commits do carry `.local` addresses, where git guessed one from
# a login and a host name; that guess is not the committer's address either, and it is refused with the rest.
_RESERVED_DOMAINS = ("example.com", "example.net", "example.org", "example", "invalid", "test", "localhost", "local")
# The marks git strips from each end of an address before it writes it; a period is not one. A configured value and
# the address git wrote are compared without them.
_CRUD = " \t\n,:;<>\"\\'"
# `git var GIT_AUTHOR_IDENT` prints `Name <email> <seconds> <zone>`.
_IDENT_RE = re.compile(r"^.* <(?P<email>[^<>]*)> \d+ [+-]\d{4}$")

_CONVENTIONAL_RE = re.compile(r"^[a-z][a-z0-9_-]*(\([\w./-]+\))?!?:\s")
_AUTO_CHECKPOINT_MARKER = "(auto-checkpoint)"
ROOT = Path(__file__).resolve().parent.parent


@functools.cache
def _cfe_surface() -> ModuleType | None:
    """The testing kit's ``cfe_surface``, loaded from the tree (steward Story 164.11): it defines the conda-forge-expert
    surface once, and as a module of the standard library alone it loads where the kit's package does not. ``None``
    in a tree that does not hold it: the session hook and marshal's dispatch load this script into other trees, and
    the attribution rule never waits on it."""
    path = ROOT / "src" / "shared" / "packages" / "pyforge-testing-kit" / "src" / "pyforge" / "testing_kit" / "cfe_surface.py"
    spec = importlib.util.spec_from_file_location("pyforge_testing_kit_cfe_surface", path)
    if not path.is_file() or spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def offending_lines(message: str) -> list[tuple[int, str, str]]:
    out: list[tuple[int, str, str]] = []
    for n, line in enumerate(message.splitlines(), 1):
        if line.lstrip().startswith("#"):
            continue
        for name, pat in PATTERNS:
            if pat.search(line):
                out.append((n, name, line.strip()))
                break
    return out


def subject_line(message: str) -> str:
    """The first non-comment, non-blank line -- the commit subject."""
    for line in message.splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            return line.strip()
    return ""


def _staged_paths() -> list[str] | None:
    """Staged paths relative to the repo root, or ``None`` when they could
    not be determined (git unavailable / not a repo) -- callers then skip
    the recipes/CFE-changelog exemption rather than guessing."""
    try:
        result = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return None
    if result.returncode != 0:
        return None
    return [line for line in result.stdout.splitlines() if line]


def _is_recipe_or_changelog_commit(staged: list[str] | None) -> bool:
    if not staged:
        return False
    surface = _cfe_surface()
    changelog = surface.CFE_CHANGELOG_PATH if surface is not None else None
    return all(path.startswith("recipes/") or path == changelog for path in staged)


def subject_shape_warning(subject: str, *, staged: list[str] | None) -> str | None:
    """``None`` when ``subject`` matches Ruling 17's shape (or is exempt),
    otherwise a human-readable reason."""
    if not subject:
        return None
    if _AUTO_CHECKPOINT_MARKER in subject:
        return None
    if _CONVENTIONAL_RE.match(subject):
        if _is_recipe_or_changelog_commit(staged):
            return None
        return (
            "conventional `type(scope):` subject is only for commits under `recipes/` "
            "or the CFE changelog (Ruling 17)"
        )
    if not subject[0:1].isupper():
        return "subject should be a Capitalized sentence (Ruling 17)"
    if subject.endswith("."):
        return "subject should carry no trailing period (Ruling 17)"
    return None


def is_fixture_email(email: str) -> bool:
    """True when ``email`` has no domain (``t``, or nothing), or sits in a reserved domain or under one, or in a
    domain of one label (``t@t``): what a test fixture writes, or git guesses, and mail does not reach."""
    domain = email.rpartition("@")[2].strip().lower().rstrip(".") if "@" in email else ""
    return "." not in domain or any(domain == name or domain.endswith(f".{name}") for name in _RESERVED_DOMAINS)


def _git_line(*args: str) -> str | None:
    """One git command's output, or ``None`` when git is unavailable or the command fails. A name git holds in
    another encoding is read with its odd bytes replaced: the address is what this hook judges."""
    try:
        result = subprocess.run(
            ["git", *args], capture_output=True, encoding="utf-8", errors="replace", check=False
        )
    except OSError:
        return None
    return result.stdout.rstrip("\n") if result.returncode == 0 else None


def _commit_identities() -> list[tuple[str, str]]:
    """``(role, email)`` for the author and the committer git will write. ``git var`` resolves each as the commit
    does: from the variables ``git commit`` hands its hooks (``--author`` among them), else from configuration. A role
    git cannot resolve is left out; git refuses that commit itself."""
    out: list[tuple[str, str]] = []
    for role, variable in (("author", "GIT_AUTHOR_IDENT"), ("committer", "GIT_COMMITTER_IDENT")):
        match = _IDENT_RE.match(_git_line("var", variable) or "")
        if match is not None:
            out.append((role, match.group("email")))
    return out


def _where_git_read(role: str, email: str) -> str:
    """Which configuration key gives ``role`` the address ``email``, with the key's file and scope, or that none
    does. The key git reads for a role is the role's own (``author.email``, ``committer.email``) when that is set and
    not empty, else ``user.email``. When that key's value is the address, the key is named: the environment or
    ``--author`` may have given the same address, a hook cannot tell, and the key is named all the same. When its
    value is another address, or neither key is set, configuration did not give the address, and the places one
    comes from are named."""
    for key in (f"{role}.email", "user.email"):
        fields = (_git_line("config", "--show-scope", "--show-origin", "--get", key) or "").split("\t")
        if len(fields) != 3 or not fields[2]:
            continue
        if fields[2].strip(_CRUD) == email.strip(_CRUD):
            return f"`{key}` in {fields[1]} ({fields[0]} scope)"
        break
    return (
        "no configuration key: the environment, `--author`, the commit being amended or picked, or git's own guess "
        "from the login and the host name"
    )


def fixture_identities(identities: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """The ``(role, email)`` pairs of ``identities`` whose address is a test fixture's."""
    return [(role, email) for role, email in identities if is_fixture_email(email)]


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("usage: commit_msg_hook.py <commit-message-file>")
        return 2
    message = Path(argv[0]).read_text(encoding="utf-8", errors="replace")

    warning = subject_shape_warning(subject_line(message), staged=_staged_paths())
    if warning is not None:
        print(f"commit-msg warning (not refused) -- {warning}")

    hits = offending_lines(message)
    if hits:
        print(f"commit refused -- {RULE}")
        for n, name, line in hits:
            print(f"  line {n}: {name}: {line[:100]}")
        print("remove the line(s) and commit again (git commit --amend / re-run the commit)")

    fixtures = fixture_identities(_commit_identities())
    if fixtures:
        print(f"commit refused -- {IDENTITY_RULE}")
        for role, email in fixtures:
            print(f"  {role}: {email or '(empty)'}, read from {_where_git_read(role, email)}")
        print(
            "correct or unset that value, or set `user.email` where git guessed one, and commit again (a clone's or "
            "a worktree's own value wins over your global one; `--reset-author` gives an amended or picked commit "
            "your own)"
        )
    return 1 if hits or fixtures else 0


if __name__ == "__main__":
    sys.exit(main())
