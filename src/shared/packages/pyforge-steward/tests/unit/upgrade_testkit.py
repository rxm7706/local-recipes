"""Fixtures of steward Story 165.1 (STEWRD-CAP-196): a v7 estate, a target checkout, and a Skills CLI.

``v7_repo`` builds a committed repository laid the way the estate is after Stories 164.1, 164.2 and 164.9: a module set
with two BMAD-METHOD rows and one row of another repository, a lock the Skills CLI 1.9.1 would write for it, each locked
skill a real folder under ``.agents/skills/`` with its two harness links, the module's records (``bmod.toml``, its
migrations), the tracked setup answers, the estate's scripts list, two team overrides and a Skill Forge config, and
this repository's own layout check (``scripts/skill_lock_check.py``) copied in. ``target_tree`` builds a checkout of
BMAD-METHOD at the next ref: one skill renamed, one removed, one added, the module's records moved on.
``skill_forge_estate`` adds Skill Forge to such a repository: its conda package and the folders laid from it.

``FakeTools`` stands in for every program the apply runs, so no test runs the Skills CLI, setup, the override check
or the network: it writes what the CLI would write (the skill folders from the target, their links and the lock
entries, hashed by the fixture's own check) and records each argv.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from collections.abc import Mapping, Sequence
from pathlib import Path

from pyforge.steward import skill_tree

# tests/unit -> tests -> pyforge-steward -> packages -> shared -> src -> repo root
REPO_ROOT = Path(__file__).resolve().parents[6]
LAYOUT_CHECK = REPO_ROOT / "scripts" / "skill_lock_check.py"

BMAD_METHOD = "bmad-code-org/BMAD-METHOD"
CURRENT_REF = "v7.2.1"
TARGET_REF = "v7.3.0"
CURRENT_SHA = "1" * 40
TARGET_SHA = "2" * 40
TEA_SHA = "3" * 40
SEVEN = ("claude-code", "cursor", "antigravity", "codex", "github-copilot", "devin", "gemini-cli")
#: The ids the Skills CLI is given (Story 172.2, STEWRD-CAP-213): one for each of the three skill folders.
THREE = ("claude-code", "devin", "universal")
ESTATE_SCRIPT = "_bmad/scripts/estate_tool.py"

# (row name, repo, path, ref, commit, skills)
ROWS = (
    ("core-tools", BMAD_METHOD, "skills/core-tools", CURRENT_REF, CURRENT_SHA, ("bmad-help",)),
    (
        "method",
        BMAD_METHOD,
        "skills/method",
        CURRENT_REF,
        CURRENT_SHA,
        ("bmad-alpha", "bmad-beta", "bmad-old", "bmod-method"),
    ),
    ("tea", "acme/tea", "skills", "v1.0.0", TEA_SHA, ("bmad-tea",)),
)

CUSTOMIZE = '[agent]\npersona = ""\nmenu = []\n'
BMOD_CURRENT = (
    '[bmod]\ncode = "method"\nversion = "7.2.1"\n\n'
    '[[bmod.config_questions]]\nkey = "repo_topology"\nscope = "team"\ndefault = "single"\n'
)
MIGRATION_1 = '[migration]\nmodule = "method"\nfrom = "7.1.0"\nto = "7.2.0"\ntitle = "the record folder moves"\n'
MIGRATION_2 = '[migration]\nmodule = "method"\nfrom = "7.2.1"\nto = "7.3.0"\ntitle = "the plans move into tickets"\n'
RETIRED = (
    'renamed = [\n  { from = "bmad-beta", to = "bmad-gamma" },\n]\nremoved = ["bmad-old", "bmad-never-installed"]\n'
)
# Skill Forge's conda package as the fixture lays it: two skills, the two folders beside them, and a file (no folder).
SKF_SOURCE = ".pixi/envs/pyforge-guild/lib/node_modules/bmad-module-skill-forge/src"
SKF_PACKAGE = {
    "skf-alpha/SKILL.md": "# skf-alpha\n",
    "skf-alpha/steps/step-01.md": "alpha step\n",
    "skf-campaign/SKILL.md": "# skf-campaign\n",
    "knowledge/index.md": "knowledge\n",
    "shared/helpers.md": "shared\n",
    "module.yaml": "code: skf\n",
}


def isolate_git(monkeypatch) -> None:
    """A git hook may export ``GIT_DIR`` or ``GIT_INDEX_FILE``; the user's global config may sign or hook commits."""
    for key in list(os.environ):
        if key.startswith("GIT_"):
            monkeypatch.delenv(key)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)


def git(root: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return done.stdout


def write(root: Path, files: Mapping[str, str]) -> None:
    for rel, body in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")


def layout_check(root: Path):
    return skill_tree._load_layout_check(root / "scripts" / "skill_lock_check.py")


def _link(root: Path, name: str) -> None:
    for folder in skill_tree.HARNESS_FOLDERS:
        link = root / folder / name
        link.parent.mkdir(parents=True, exist_ok=True)
        if os.path.lexists(link):
            link.unlink()
        link.symlink_to(skill_tree.link_text(name))


def _unlink(root: Path, name: str) -> None:
    for folder in skill_tree.HARNESS_FOLDERS:
        link = root / folder / name
        if os.path.lexists(link):
            link.unlink()


def _skill_body(name: str, ref: str) -> dict[str, str]:
    files = {f"{name}/SKILL.md": f"# {name} at {ref}\n"}
    if name.startswith("bmad-"):
        files[f"{name}/customize.toml"] = CUSTOMIZE
    return files


def _module_set_text(rows: Sequence[tuple[str, str, str, str, str, Sequence[str]]]) -> str:
    out = [
        "# The BMAD module set of the fixture: a comment the apply keeps.\n",
        "schema = 1\n",
        "harnesses = [" + ", ".join(f'"{harness}"' for harness in SEVEN) + "]\n",
        "install_ids = [" + ", ".join(f'"{agent}"' for agent in THREE) + "]\n",
        '\n[skills_cli]\npackage = "skills"\nversion = "1.9.1"\n',
    ]
    for name, repo, path, ref, commit, skills in rows:
        listed = "".join(f'  "{skill}",\n' for skill in skills)
        out.append(
            f'\n# The {name} row.\n[[source]]\nname = "{name}"\nrepo = "{repo}"\npath = "{path}"\n'
            f'ref = "{ref}"\ncommit = "{commit}"\nskills = [\n{listed}]\n'
        )
    return "".join(out)


def lock_entry(check, root: Path, *, name: str, repo: str, path: str, ref: str, commit: str) -> dict[str, str]:
    return {
        "source": repo,
        "ref": ref,
        "commit": commit,
        "sourceType": "github",
        "skillPath": f"{path}/{name}/SKILL.md",
        "computedHash": check.skill_folder_hash(root / skill_tree.CANONICAL / name),
    }


def write_lock(root: Path, skills: Mapping[str, Mapping[str, str]]) -> None:
    body = {"version": 2, "skills": {name: dict(skills[name]) for name in sorted(skills)}}
    (root / "skills-lock.json").write_text(json.dumps(body, indent=2) + "\n", encoding="utf-8")


def read_lock(root: Path) -> dict[str, dict[str, str]]:
    return json.loads((root / "skills-lock.json").read_text(encoding="utf-8"))["skills"]


def v7_repo(root: Path, *, branch: str = "work") -> Path:
    """A committed repository laid the way Stories 164.1, 164.2 and 164.9 leave this one."""
    root.mkdir(parents=True)
    git(root, "init", "-q", "-b", branch)
    (root / "scripts").mkdir()
    shutil.copyfile(LAYOUT_CHECK, root / "scripts" / "skill_lock_check.py")
    for _name, _repo, _path, ref, _commit, skills in ROWS:
        for skill in skills:
            write(root, {f"{skill_tree.CANONICAL}/{rel}": body for rel, body in _skill_body(skill, ref).items()})
            _link(root, skill)
    write(
        root,
        {
            f"{skill_tree.CANONICAL}/bmod-method/bmod.toml": BMOD_CURRENT,
            f"{skill_tree.CANONICAL}/bmod-method/migration-1.toml": MIGRATION_1,
            "docs/governance/bmad-module-set.toml": _module_set_text(ROWS),
            "docs/governance/estate-skills.toml": "schema = 1\n\n[groups]\nestate = []\n",
            "docs/governance/bmad-setup-answers.toml": '# The tracked answers.\n\n[modules."method"]\nrepo_topology = "monorepo"\n',
            "docs/governance/bmad-estate-scripts.toml": f'[[script]]\npath = "{ESTATE_SCRIPT}"\nowner = "a fixture"\n',
            ESTATE_SCRIPT: "# the estate's multi-project layer\nLAYERS = 6\n",
            "_bmad/custom/bmad-alpha.toml": '[agent]\npersona = "the estate\'s alpha"\n',
            "_bmad/custom/bmad-beta.toml": '[agent]\npersona = "the estate\'s beta"\n',
            "_bmad/custom/config.toml": '[modules.method]\nrepo_topology = "monorepo"\n',
            "_bmad/skf/config.yaml": "skills_output_folder: skills\n",
            ".gitignore": ".pixi/\n",
        },
    )
    check = layout_check(root)
    write_lock(
        root,
        {
            skill: lock_entry(check, root, name=skill, repo=repo, path=path, ref=ref, commit=commit)
            for _name, repo, path, ref, commit, skills in ROWS
            for skill in skills
        },
    )
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "a v7 estate")
    return root


def skill_forge_estate(root: Path) -> Path:
    """Skill Forge in a ``v7_repo`` as the apply leaves it: its package under the ignored ``.pixi/``, and each folder of
    the package a real copy under ``.agents/skills/``, equal to it, linked from ``.claude/skills/`` (and, for a skill,
    from ``.devin/skills/``), on the estate's list; committed."""
    write(root, {f"{SKF_SOURCE}/{rel}": body for rel, body in SKF_PACKAGE.items()})
    names = sorted({rel.split("/", 1)[0] for rel in SKF_PACKAGE if "/" in rel})
    for name in names:
        shutil.copytree(root / SKF_SOURCE / name, root / skill_tree.CANONICAL / name)
        is_skill = (root / skill_tree.CANONICAL / name / "SKILL.md").is_file()
        for folder in skill_tree.HARNESS_FOLDERS if is_skill else skill_tree.HARNESS_FOLDERS[:1]:
            (root / folder).mkdir(parents=True, exist_ok=True)
            (root / folder / name).symlink_to(skill_tree.link_text(name))
    listed = ", ".join(f'"{name}"' for name in names)
    write(root, {"docs/governance/estate-skills.toml": f"schema = 1\n\n[groups]\nestate = [{listed}]\n"})
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "Skill Forge laid from its package")
    return root


def target_tree(root: Path, *, extra_question: bool = False) -> Path:
    """A checkout of BMAD-METHOD at ``TARGET_REF``: bmad-beta renamed bmad-gamma, bmad-old removed, bmad-new added."""
    method = {
        **_skill_body("bmad-alpha", TARGET_REF),
        **_skill_body("bmad-gamma", TARGET_REF),
        **_skill_body("bmad-new", TARGET_REF),
        "bmod-method/SKILL.md": "# bmod-method at the target\n",
        "bmod-method/bmod.toml": BMOD_CURRENT.replace('"7.2.1"', '"7.3.0"')
        + ('\n[[bmod.config_questions]]\nkey = "team_size"\nscope = "team"\ndefault = "1"\n' if extra_question else ""),
        "bmod-method/retired.toml": RETIRED,
        "bmod-method/migration-1.toml": MIGRATION_1,
        "bmod-method/migration-2.toml": MIGRATION_2,
    }
    write(root, {f"skills/method/{rel}": body for rel, body in method.items()})
    write(root, {f"skills/core-tools/{rel}": body for rel, body in _skill_body("bmad-help", TARGET_REF).items()})
    return root


class FakeTools:
    """Every program the apply runs: the Skills CLI's four forms, setup and the override check.

    ``add`` lays each named skill from *target* (or a fresh body when the target does not ship it) under
    ``.agents/skills/``, links it, and locks it at the argv's ref with ``TARGET_SHA``; ``remove`` takes a skill's folder,
    links and lock entry away, or its links only when *remove_takes_links_only* is true, as the Skills CLI 1.9.1 did
    in the v7.3.0 rehearsal of 2026-12-22 (neither writes anything when *cli_writes* is false: a silent no-op);
    ``install --frozen-lockfile`` writes nothing; ``update`` moves *update_moves* to
    ``update_ref``. Setup moves a renamed skill's override as v7 setup does (*setup_moves*); each exit code is settable,
    an add's by its row's path (*add_exits*: such an add writes nothing).
    """

    def __init__(
        self,
        repo: Path,
        *,
        target: Path | None = None,
        cli_writes: bool = True,
        update_moves: Sequence[str] = (),
        update_ref: str = "v7.9.9",
        setup_moves: Mapping[str, str] | None = None,
        setup_exit: int = 0,
        override_exit: int = 0,
        setup_writes: Mapping[str, str] | None = None,
        add_exits: Mapping[str, int] | None = None,
        remove_takes_links_only: bool = False,
    ) -> None:
        self.repo = repo
        self.target = target
        self.cli_writes = cli_writes
        self.update_moves = tuple(update_moves)
        self.update_ref = update_ref
        self.setup_moves = dict(setup_moves or {})
        self.setup_exit = setup_exit
        self.override_exit = override_exit
        self.setup_writes = dict(setup_writes or {})
        self.add_exits = dict(add_exits or {})
        self.remove_takes_links_only = remove_takes_links_only
        self.calls: list[tuple[tuple[str, ...], dict[str, str] | None]] = []

    def __call__(
        self, argv: Sequence[str], cwd: Path, env: Mapping[str, str] | None = None
    ) -> subprocess.CompletedProcess[str]:
        args = tuple(str(part) for part in argv)
        self.calls.append((args, dict(env) if env is not None else None))
        if any(part.endswith("bmad_setup.py") for part in args):
            return self._setup(args)
        if any(part.endswith("bmad_override_check.py") for part in args):
            return subprocess.CompletedProcess(args, self.override_exit, "", "" if not self.override_exit else "HALT")
        verb = args[2] if len(args) > 2 else ""
        if verb == "add":
            return self._add(args)
        if verb == "remove":
            return self._remove(args)
        if verb == "update":
            return self._update(args)
        return subprocess.CompletedProcess(args, 0, "", "")

    def argvs(self) -> list[tuple[str, ...]]:
        return [args for args, _env in self.calls]

    def _names(self, args: tuple[str, ...], start: int) -> list[str]:
        names: list[str] = []
        for part in args[start:]:
            if part.startswith("-"):
                break
            names.append(part)
        return names

    def _add(self, args: tuple[str, ...]) -> subprocess.CompletedProcess[str]:
        spec = args[3]
        repo_path, ref = spec.split("#", 1)
        owner, name, path = repo_path.split("/", 2)
        if self.add_exits.get(path):
            return subprocess.CompletedProcess(args, self.add_exits[path], "", f"cannot add {path}")
        if not self.cli_writes:
            return subprocess.CompletedProcess(args, 0, "", "")
        skills = self._names(args, args.index("-s") + 1)
        check = layout_check(self.repo)
        lock = read_lock(self.repo)
        for skill in skills:
            folder = self.repo / skill_tree.CANONICAL / skill
            if folder.exists():
                shutil.rmtree(folder)
            source = self.target / path / skill if self.target else None
            if source is not None and source.is_dir():
                shutil.copytree(source, folder)
            else:
                write(self.repo, {f"{skill_tree.CANONICAL}/{rel}": b for rel, b in _skill_body(skill, ref).items()})
            _link(self.repo, skill)
            lock[skill] = lock_entry(
                check, self.repo, name=skill, repo=f"{owner}/{name}", path=path, ref=ref, commit=TARGET_SHA
            )
        write_lock(self.repo, lock)
        return subprocess.CompletedProcess(args, 0, "", "")

    def _remove(self, args: tuple[str, ...]) -> subprocess.CompletedProcess[str]:
        if not self.cli_writes:
            return subprocess.CompletedProcess(args, 0, "", "")
        lock = read_lock(self.repo)
        for skill in self._names(args, 3):
            if self.remove_takes_links_only:
                _unlink(self.repo, skill)
                continue
            folder = self.repo / skill_tree.CANONICAL / skill
            if folder.exists():
                shutil.rmtree(folder)
            _unlink(self.repo, skill)
            lock.pop(skill, None)
        write_lock(self.repo, lock)
        return subprocess.CompletedProcess(args, 0, "", "")

    def _update(self, args: tuple[str, ...]) -> subprocess.CompletedProcess[str]:
        lock = read_lock(self.repo)
        for skill in self.update_moves:
            write(self.repo, {f"{skill_tree.CANONICAL}/{skill}/SKILL.md": f"# {skill} at {self.update_ref}\n"})
            lock[skill] = {**lock[skill], "ref": self.update_ref, "commit": TARGET_SHA}
            lock[skill]["computedHash"] = layout_check(self.repo).skill_folder_hash(
                self.repo / skill_tree.CANONICAL / skill
            )
        write_lock(self.repo, lock)
        return subprocess.CompletedProcess(args, 0, "", "")

    def _setup(self, args: tuple[str, ...]) -> subprocess.CompletedProcess[str]:
        for old, new in self.setup_moves.items():
            source = self.repo / "_bmad/custom" / f"{old}.toml"
            if source.exists():
                source.rename(self.repo / "_bmad/custom" / f"{new}.toml")
        write(self.repo, self.setup_writes)
        return subprocess.CompletedProcess(args, self.setup_exit, "", "" if not self.setup_exit else "setup failed")
