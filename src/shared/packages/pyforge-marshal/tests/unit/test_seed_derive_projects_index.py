"""Unit tests for ``pyforge.marshal.seed.derive.projects_index`` (Story 11.2; marshal Story 139.17).

``derive_projects_table`` renders the Projects table of ``_bmad-output/PROJECTS.md`` from the planning store's
initiatives (marshal Story 139.17): one row per ``[[initiative]]`` of the program's ``tickets/tickets.toml``, with the
initiative ticket's ``status`` and the entry's description (its title when the description is empty), sorted by slug,
every cell escaped. Covered: N initiatives, the status and description read, deterministic order, the missing and the
unreadable store (header only), per-column escaping, and prose preservation through the real
``regions.apply.insert_region``. Every store is built by the testing kit (``pyforge.testing_kit.ticket_store``) under
``tmp_path``; no test reads this checkout's store.

The active-project marker, the two top-level artifact links and their resolver, writer and desync reader retired with
the move to BMAD v7 (operator ruling 2026-12-07 (ao)); ``test_seed_model_follows_the_v7_store.py`` holds them absent.
"""

from __future__ import annotations

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.marshal.seed import fs
from pyforge.marshal.seed.derive import projects_index
from pyforge.marshal.seed.errors import PreconditionFailure
from pyforge.marshal.seed.model.version import ModelVersion
from pyforge.marshal.seed.regions.apply import InsertionOutcome, insert_region
from pyforge.marshal.seed.regions.markers import RegionFormat

_VERSION = ModelVersion.parse("1.0.0")
_NO_NEVER_WRITE = fs.NeverWrite(patterns=())


def _data_rows(table: str) -> list[str]:
    return table.splitlines()[2:]


def test_derive_projects_table_renders_one_row_per_initiative(tmp_path):
    kit.build_store(
        tmp_path,
        [
            kit.Initiative("atlas", title="Atlas initiative", frontmatter={"status": "in-progress"}),
            kit.Initiative("marshal", title="Marshal initiative", frontmatter={"status": "done"}),
            kit.Initiative("guild", title="Guild initiative"),
        ],
    )

    table = projects_index.derive_projects_table(tmp_path)

    rows = _data_rows(table)
    assert len(rows) == 3
    atlas = planning_store.initiative_dir(tmp_path, "atlas").name
    marshal = planning_store.initiative_dir(tmp_path, "marshal").name
    assert f"| `{atlas}` | in-progress | Atlas initiative |" in rows
    assert f"| `{marshal}` | done | Marshal initiative |" in rows
    # An initiative ticket with no `status` renders an empty cell, never a guess.
    guild = planning_store.initiative_dir(tmp_path, "guild").name
    assert f"| `{guild}` |  | Guild initiative |" in rows


def test_derive_projects_table_takes_the_description_over_the_title(tmp_path):
    built = kit.build_store(tmp_path, [kit.Initiative("doctor", title="Doctor initiative")])
    program_tickets = built.store / "tickets" / "tickets.toml"
    program_tickets.write_text(
        program_tickets.read_text(encoding="utf-8").replace('description = ""', 'description = "Checks the estate."'),
        encoding="utf-8",
    )

    rows = _data_rows(projects_index.derive_projects_table(tmp_path))

    assert rows == [f"| `{planning_store.initiative_dir(tmp_path, 'doctor').name}` |  | Checks the estate. |"]


def test_derive_projects_table_sorts_deterministically_by_slug(tmp_path):
    """Sorted by slug, not by the order the program lists its initiatives."""
    kit.build_store(tmp_path, [kit.Initiative("warden"), kit.Initiative("atlas"), kit.Initiative("marshal")])

    rows = _data_rows(projects_index.derive_projects_table(tmp_path))

    slugs = [row.split("`")[1] for row in rows]
    assert slugs == sorted(slugs)
    assert len(slugs) == 3


def test_derive_projects_table_with_no_store_is_header_only(tmp_path):
    table = projects_index.derive_projects_table(tmp_path)

    lines = table.splitlines()
    assert lines[0] == "| Slug | Status | Description |"
    assert len(lines) == 2  # header + separator, zero data rows -- no crash


def test_derive_projects_table_with_an_unreadable_program_file_is_header_only(tmp_path):
    built = kit.build_store(tmp_path, [kit.Initiative("atlas")])
    (built.store / "tickets" / "tickets.toml").write_text("[[initiative]\nnot toml", encoding="utf-8")

    assert len(projects_index.derive_projects_table(tmp_path).splitlines()) == 2


def test_derive_projects_table_refuses_a_duplicate_initiative_slug(tmp_path):
    """Two `[[initiative]]` tables with one slug are refused, naming it -- never two identical-looking rows."""
    built = kit.build_store(tmp_path, [kit.Initiative("atlas", title="Atlas initiative")])
    program_tickets = built.store / "tickets" / "tickets.toml"
    text = program_tickets.read_text(encoding="utf-8")
    program_tickets.write_text(text + "\n" + text[text.index("[[initiative]]") :], encoding="utf-8")
    slug = planning_store.initiative_dir(tmp_path, "atlas").name

    with pytest.raises(PreconditionFailure, match=f"duplicate initiative slug {slug!r}"):
        projects_index.derive_projects_table(tmp_path)


def test_derive_projects_table_reads_no_status_through_a_slug_that_leaves_the_store(tmp_path):
    """A slug that is not one folder name (a separator, `..`) still renders its row, but its status is never read
    from a path outside the program's `tickets/`."""
    built = kit.build_store(tmp_path, [kit.Initiative("atlas")])
    outside = tmp_path / "_bmad-output" / "escape.md"
    outside.write_text("---\nstatus: leaked\n---\n", encoding="utf-8")
    program_tickets = built.store / "tickets" / "tickets.toml"
    program_tickets.write_text(
        program_tickets.read_text(encoding="utf-8")
        + '\n[[initiative]]\nid = 99\nslug = "../../escape"\ntitle = "Escape"\ndescription = ""\n',
        encoding="utf-8",
    )

    rows = _data_rows(projects_index.derive_projects_table(tmp_path))

    assert "| `../../escape` |  | Escape |" in rows
    assert all("leaked" not in row for row in rows)


def test_derive_projects_table_reads_no_v6_project_config(tmp_path):
    """The table no longer comes from `_bmad-output/projects/*/.bmad-config.toml`: a v6 project folder alone
    contributes no row."""
    config = tmp_path / "_bmad-output" / "projects" / "pyforge-atlas" / ".bmad-config.toml"
    config.parent.mkdir(parents=True)
    config.write_text('[project]\nslug = "pyforge-atlas"\nstatus = "active"\n', encoding="utf-8")

    assert _data_rows(projects_index.derive_projects_table(tmp_path)) == []


def test_derive_projects_table_escapes_pipes_and_newlines_in_every_column(tmp_path):
    """Every column -- slug, status and description -- is escaped against `|` and any newline."""
    kit.build_store(
        tmp_path,
        [kit.Initiative("atlas", title="line one | pipe", frontmatter={"status": "acti|ve"})],
    )

    lines = projects_index.derive_projects_table(tmp_path).splitlines()

    assert len(lines) == 3
    data_row = lines[2]
    assert data_row.count("|") - data_row.count("\\|") == 4
    assert "acti\\|ve" in data_row
    assert "line one \\| pipe" in data_row


def test_escape_cell_collapses_newlines_and_escapes_a_backtick():
    assert projects_index._escape_cell("a\r\nb\nc|d") == "a b c\\|d"
    assert projects_index._escape_cell("weird`slug") == "weird\\`slug"


def test_derived_table_splices_into_hand_written_prose_without_touching_it(tmp_path):
    """`PROJECTS.md`'s hand-written prose -- everything outside the Projects table -- is byte-identical before and
    after a derive run, proven through the REAL `regions.apply.insert_region` mechanism."""
    kit.build_store(tmp_path, [kit.Initiative("marshal", title="Marshal initiative", frontmatter={"status": "done"})])

    target = tmp_path / "PROJECTS.md"
    prose_before = (
        "# BMAD Projects in this Repository\n\n"
        "Some hand-written prose that must survive byte-identical.\n\n"
        "## Projects\n\n"
        "(placeholder -- not yet a managed region)\n"
    )
    target.write_text(prose_before, encoding="utf-8")

    body = projects_index.derive_projects_table(tmp_path)
    result = insert_region(
        prose_before,
        target,
        "projects-table",
        ("## Projects",),
        body,
        model_version=_VERSION,
        fmt=RegionFormat.HTML,
        repo_root=tmp_path,
        never_write=_NO_NEVER_WRITE,
    )

    assert result.outcome == InsertionOutcome.INSERTED
    content = target.read_text(encoding="utf-8")
    assert content.startswith(
        "# BMAD Projects in this Repository\n\n"
        "Some hand-written prose that must survive byte-identical.\n\n"
        "## Projects\n"
    )
    assert "Marshal initiative" in content


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("no frontmatter here\n", ""),
        ("---\nstatus: done\nno closing fence\n", ""),
        ("---\nstatus: [unclosed\n---\n", ""),
        ("---\n- a list\n---\n", ""),
        ("---\ntitle: no status\n---\n", ""),
        ("---\nstatus: in-progress \n---\n", "in-progress"),
    ],
    ids=["no-frontmatter", "unterminated", "bad-yaml", "not-a-mapping", "no-status", "status-read"],
)
def test_an_initiative_ticket_s_status_is_read_or_left_empty_never_guessed(tmp_path, text, expected):
    """The Status cell comes from the initiative ticket's frontmatter ``status``, and is empty (never a guess) for a
    ticket with no frontmatter, an unterminated or unparseable one, one that is not a mapping, or no ``status``."""
    ticket = tmp_path / "initiative.md"
    ticket.write_text(text, encoding="utf-8")
    assert projects_index._initiative_status(ticket) == expected


def test_an_absent_initiative_ticket_leaves_the_status_cell_empty(tmp_path):
    assert projects_index._initiative_status(tmp_path / "missing.md") == ""


def test_initiative_tables_that_are_not_a_list_or_not_a_table_or_have_no_slug_give_no_row(tmp_path):
    """``[[initiative]]`` entries that are not tables, or carry no slug, are skipped; a program file whose
    ``initiative`` key is not an array of tables gives the header-only table."""
    built = kit.build_store(tmp_path, [kit.Initiative("atlas", title="Atlas", frontmatter={"status": "done"})])
    program_tickets = built.store / "tickets" / "tickets.toml"
    program_tickets.write_text('initiative = "not a list"\n', encoding="utf-8")
    assert _data_rows(projects_index.derive_projects_table(tmp_path)) == []
    program_tickets.write_text('initiative = ["a string, not a table"]\n', encoding="utf-8")
    assert _data_rows(projects_index.derive_projects_table(tmp_path)) == []
    program_tickets.write_text(
        '[[initiative]]\ntitle = "no slug"\n\n[[initiative]]\nslug = "atlas"\n', encoding="utf-8"
    )
    rows = _data_rows(projects_index.derive_projects_table(tmp_path))
    assert [row.split("|")[1].strip() for row in rows] == ["`atlas`"]
