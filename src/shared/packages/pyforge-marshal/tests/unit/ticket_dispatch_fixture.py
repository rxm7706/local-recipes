"""Kit-built ticket stores for marshal unit tests that used to plant a v6 story spec.

The package half starts no process and reads no checkout, so ``tickets.py`` is answered here from
``pyforge.core.ticket_tree.read_statuses`` rather than by running the script.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from pyforge.core import planning_store, ticket_tree
from pyforge.core.process import ProcessResult
from pyforge.testing_kit import ticket_store as kit

from pyforge.marshal.core.identity import normalize

_SURFACE = {"surface": ["src/**"], "difficulty": "medium"}
_VERIFICATION = "\n## Verification\n\n**Commands:**\n\n**Manual checks:**\n- none\n"


def seed_ticket(
    root: Path,
    slug: str,
    story: str,
    *,
    status: str = "ready-for-dev",
    plan_text: str | None = None,
) -> Path:
    """Ensure ``slug``'s initiative holds a breakdown and a ticket whose ``v6_key`` is ``story``.

    Returns the plan path. A second call for the same story rewrites that ticket's plan status.
    """
    key = normalize(story)
    # The drain still lists live stations from `_bmad-output/projects/`.
    (Path(root) / "_bmad-output" / "projects" / slug).mkdir(parents=True, exist_ok=True)
    initiative = planning_store.initiative_dir(root, slug)
    breakdown = initiative / "tickets" / "tickets.toml"
    if not breakdown.is_file() and not any(initiative.glob("tickets/*/tickets/tickets.toml")):
        kit.build_store(
            root,
            [
                kit.Initiative(
                    slug,
                    [
                        kit.Epic(
                            key.epic,
                            "Dispatch",
                            [
                                kit.Entry(
                                    key.seq,
                                    story,
                                    v6_key=story,
                                    story=dict(_SURFACE),
                                    plan=kit.Plan(status, body=plan_text or _VERIFICATION),
                                )
                            ],
                        )
                    ],
                )
            ],
        )
    else:
        try:
            present = ticket_tree.read_statuses(root, slug)
        except ticket_tree.TicketTreeError:
            present = []
        if not any(item.v6_key == story or item.ref == f"{key.epic}.{key.seq}" for item in present):
            _append_ticket(root, slug, story, status=status, plan_text=plan_text)
    row = next(
        item
        for item in ticket_tree.read_statuses(root, slug)
        if item.v6_key == story or item.ref == f"{key.epic}.{key.seq}"
    )
    if row.plan is None:
        raise AssertionError(f"ticket {story!r} has no plan")
    text = row.plan.read_text(encoding="utf-8")
    if f"status: {status}" not in text.split("---", 2)[1]:
        lines = []
        for line in text.splitlines():
            if line.startswith("status:"):
                lines.append(f"status: {status}")
            else:
                lines.append(line)
        row.plan.write_text("\n".join(lines) + "\n", encoding="utf-8")
    if plan_text is not None:
        row.plan.write_text(
            _with_plan_keys(plan_text, story=row.title or story, ticket=key.seq, status=status), encoding="utf-8"
        )
    return row.plan


def story_file_of(plan: Path) -> Path:
    """The story file beside a plan ``seed_ticket`` wrote."""
    return plan.with_name(plan.name.replace("-plan.md", ".md"))


def plant_story(root: Path, slug: str, story: str, text: str, *, status: str | None = None) -> Path:
    """Seed ``story`` and put ``text`` on its plan and on the story file the launch reads.

    The story file keeps its ticket keys and takes the declaration the test wrote (``surface``,
    ``difficulty``, a flag block). Returns the plan path.
    """
    plan = seed_ticket(root, slug, story, status=status or "ready-for-dev", plan_text=text)
    write_plan(plan, text, status=status)
    story_file = story_file_of(plan)
    current = story_file.read_text(encoding="utf-8")
    base_front = current.split("---", 2)[1] if current.startswith("---") else ""
    written_front = text.split("---", 2)[1] if text.startswith("---") else ""
    # The story file's body is the story (a prose park lives there). The plan holds the build text.
    if current.startswith("---") and current.count("---") >= 2 and current.split("---", 2)[2].strip():
        body = current.split("---", 2)[2]
    else:
        body = text.split("---", 2)[2] if text.startswith("---") and text.count("---") >= 2 else f"\n# {story}\n"
    keep = [
        line for line in base_front.splitlines() if line.startswith(("id:", "title:", "parent:", "after:", "hitl:"))
    ]
    extra: list[str] = []
    copying = False
    for line in written_front.splitlines():
        if line.startswith(("id:", "title:", "parent:", "after:", "hitl:", "status:", "ticket:")):
            copying = False
            continue
        if line and not line.startswith((" ", "\t", "-")):
            copying = True
        if copying and line:
            extra.append(line)
    if not any(line.startswith("type:") for line in extra):
        keep.insert(1, 'type: "story"')
    if not any(line.startswith("surface:") for line in extra):
        extra.append('surface: ["src/**"]')
    if not any(line.startswith("difficulty:") for line in extra):
        extra.append('difficulty: "medium"')
    story_file.write_text("---\n" + "\n".join([*keep, *extra]) + "\n---" + body, encoding="utf-8")
    return plan


def write_plan(path: Path, text: str, *, status: str | None = None) -> None:
    """Rewrite a plan a test planted as a v6 spec body, keeping the ``ticket`` the reader joins on."""
    current = path.read_text(encoding="utf-8")
    front = current.split("---", 2)[1] if current.startswith("---") else ""
    ticket = next((line.split(":", 1)[1].strip() for line in front.splitlines() if line.startswith("ticket:")), "0")
    title = next(
        (line.split(":", 1)[1].strip().strip('"') for line in front.splitlines() if line.startswith("title:")),
        path.stem,
    )
    kept = status or next(
        (line.split(":", 1)[1].strip() for line in front.splitlines() if line.startswith("status:")), "ready-for-dev"
    )
    rewritten = _with_plan_keys(text, story=title, ticket=int(ticket), status=kept)
    if status is not None:
        rewritten = (
            "\n".join(f"status: {status}" if line.startswith("status:") else line for line in rewritten.splitlines())
            + "\n"
        )
    path.write_text(rewritten, encoding="utf-8")


def _with_plan_keys(text: str, *, story: str, ticket: int, status: str) -> str:
    """Keep ``ticket`` and ``status`` on a plan a test wrote as a v6 spec body."""
    if not text.startswith("---"):
        return f'---\ntitle: "{story}"\nticket: {ticket}\nstatus: {status}\n---\n{text}'
    parts = text.split("---", 2)
    front = parts[1] if len(parts) > 1 else ""
    body = parts[2] if len(parts) > 2 else ""
    written = next((line.split(":", 1)[1].strip() for line in front.splitlines() if line.startswith("status:")), status)
    lines = [line for line in front.splitlines() if line and not line.startswith(("ticket:", "status:", "title:"))]
    header = [f'title: "{story}"', f"ticket: {ticket}", f"status: {written}", *lines]
    return "---\n" + "\n".join(header) + "\n---" + body


def _epic_home(initiative: Path, epic_id: int) -> tuple[Path, str]:
    """The folder and slug of ``epic_id`` in an initiative, creating the epic when the store lacks it."""
    import tomllib

    table = initiative / "tickets" / "tickets.toml"
    listed: list[dict] = []
    if table.is_file():
        listed = list(tomllib.loads(table.read_text(encoding="utf-8")).get("epic", []))
    for epic in listed:
        if int(epic.get("id", -1)) == epic_id and isinstance(epic.get("slug"), str):
            return initiative / "tickets" / str(epic["slug"]), str(epic["slug"])
    slug = f"epic-{epic_id}"
    epic_dir = initiative / "tickets" / slug
    epic_dir.mkdir(parents=True, exist_ok=True)
    (epic_dir / f"{slug}.md").write_text(
        f'---\ntype: epic\ntitle: "Epic {epic_id}"\n---\n\n# Epic {epic_id}\n', encoding="utf-8"
    )
    addition = f'\n[[epic]]\nid = {epic_id}\nslug = "{slug}"\ntitle = "Epic {epic_id}"\ndescription = ""\n'
    if table.is_file():
        table.write_text(table.read_text(encoding="utf-8") + addition, encoding="utf-8")
    else:
        table.parent.mkdir(parents=True, exist_ok=True)
        table.write_text(addition.lstrip(), encoding="utf-8")
    return epic_dir, slug


def _append_ticket(root: Path, slug: str, story: str, *, status: str, plan_text: str | None) -> None:
    """Add one ticket to an initiative ``seed_ticket`` already built. Other initiatives stay."""
    key = normalize(story)
    initiative = planning_store.initiative_dir(root, slug)
    epic_dir, epic_slug = _epic_home(initiative, key.epic)
    tickets = epic_dir / "tickets"
    tickets.mkdir(parents=True, exist_ok=True)
    breakdown = tickets / "tickets.toml"
    entry = f'\n[[entry]]\nid = {key.seq}\ntype = "story"\ntitle = "{story}"\nv6_key = "{story}"\n'
    if breakdown.is_file():
        breakdown.write_text(breakdown.read_text(encoding="utf-8") + entry, encoding="utf-8")
    else:
        breakdown.write_text(entry.lstrip(), encoding="utf-8")
    stem = f"story-{story}"
    (tickets / f"{stem}.md").write_text(
        "---\n"
        f"id: {key.seq}\n"
        'type: "story"\n'
        f'title: "{story}"\n'
        f'parent: "{epic_slug}"\n'
        "after: []\n"
        "hitl: false\n"
        'surface: ["src/**"]\n'
        'difficulty: "medium"\n'
        "---\n\n"
        f"# {story}\n",
        encoding="utf-8",
    )
    raw = (
        plan_text
        if plan_text is not None
        else f'---\ntitle: "{story}"\nticket: {key.seq}\nstatus: {status}\n---\n{_VERIFICATION}'
    )
    (tickets / f"{stem}-plan.md").write_text(
        _with_plan_keys(raw, story=story, ticket=key.seq, status=status), encoding="utf-8"
    )


def copy_store_into_worktree(repo_root: Path, worktree: Path) -> None:
    store = planning_store.store_root(repo_root)
    if store.is_dir():
        shutil.copytree(store, planning_store.store_root(worktree), dirs_exist_ok=True)


def _station_of(folder: Path) -> str:
    name = folder.name
    prefix = "initiative-pyforge-"
    if name.startswith(prefix):
        return name[len("initiative-") :]
    if name == "initiative-guild":
        return "guild"
    raise ticket_tree.TicketTreeError(f"{folder}: no station")


def _epic_name(row: ticket_tree.TicketRow) -> str | None:
    path = row.story or row.plan
    if path is None:
        return None
    # ``.../<epic>/tickets/<file>``
    return path.parent.parent.name


def _row_payload(row: ticket_tree.TicketRow) -> dict[str, object]:
    return {
        "ref": row.ref,
        "status": row.status,
        "state": row.status,
        "after": list(row.after),
        "epic": _epic_name(row),
        "file": row.story.name if row.story is not None else None,
        "plan": str(row.plan) if row.plan is not None else None,
        "story_file": str(row.story) if row.story is not None else None,
    }


def answer_tickets(argv: list[str], cwd: Path) -> ProcessResult | None:
    """A ``tickets.py`` call answered from the kit store, or ``None`` when ``argv`` is not that script."""
    script_at = next((i for i, part in enumerate(argv) if str(part).endswith("tickets.py")), None)
    if script_at is None:
        return None
    rest = argv[script_at + 1 :]
    if len(rest) < 4 or rest[0] != "--project-root":
        return ProcessResult(returncode=1, stdout="", stderr='{"error": "tickets.py call is incomplete"}')
    root = Path(rest[1])
    command = rest[2]
    folder = Path(rest[3])
    extra = rest[4:]
    try:
        station = _station_of(folder)
        rows = ticket_tree.read_statuses(root, station)
        v6 = ticket_tree.v6_keys(root, station)
    except (ticket_tree.TicketTreeError, planning_store.PlanningStoreError) as exc:
        return ProcessResult(returncode=1, stdout="", stderr=json.dumps({"error": str(exc)}))
    if command == "find":
        wanted = extra[0] if extra else ""
        ref = v6.get(wanted, wanted)
        row = next((item for item in rows if item.ref == ref or item.v6_key == wanted), None)
        if row is None:
            return ProcessResult(returncode=1, stdout="", stderr=json.dumps({"error": f"no ticket {wanted}"}))
        return ProcessResult(returncode=0, stdout=json.dumps(_row_payload(row)), stderr="")
    payload_rows = [_row_payload(row) for row in rows]
    if command == "status":
        return ProcessResult(
            returncode=0,
            stdout=json.dumps({"tickets": payload_rows, "epics": []}),
            stderr="",
        )
    if command == "next":
        ready = [row for row in payload_rows if row["status"] in {"ready-for-dev", "backlog", ""}]
        return ProcessResult(
            returncode=0,
            stdout=json.dumps({"ready_to_start": ready, "ready_to_refine": []}),
            stderr="",
        )
    return ProcessResult(returncode=1, stdout="", stderr=json.dumps({"error": f"unsupported {command}"}))
