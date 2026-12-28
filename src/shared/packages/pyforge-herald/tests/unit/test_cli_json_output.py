"""Herald's eighteen verbs that printed text only take ``--json`` and ``--format json`` (steward Story 22.8,
UNIFY-CAP-5): ``deck publish``, ``qa``, ``pptx-fill``, ``pptx-native``, ``pptx-spec``, ``record-publish`` and
``sync-all``; ``success create``, ``get``, ``list``, ``publish``, ``review`` and ``validate``; ``notice archive``,
``author``, ``close``, ``get`` and ``publish``. With either spelling a verb prints the data its text prints, as one
JSON object (``success list`` keeps its one object per claim per line); with neither, its text is unchanged, which
each test pins against the JSON values. A prompt goes to stderr under JSON, so stdout holds only the object."""

from __future__ import annotations

import io
import json
from pathlib import Path

import pytest
from pyforge.testing_kit.flags import flagd_tree

from pyforge.herald import auth, claims, cli, deck_qa, errors, evidence, history, notices, pptx_native, refresh
from pyforge.herald import sync_all as sync_all_module
from pyforge.herald.deck_publish import DECK_PUBLISH_FLAG
from pyforge.herald.deck_store import MemoryDeckStore
from pyforge.herald.pptx_native import DECK_EXPORT_NATIVE_FLAG, DeckNativeExportResult
from pyforge.herald.published import PublishedArtifact
from pyforge.herald.sync_all import DeckSyncReport, SyncAllReport

SPELLINGS = [("--json",), ("--format", "json")]


def _run(argv: list[str], capsys: pytest.CaptureFixture[str]) -> tuple[int, str, str]:
    code = cli.main(argv)
    captured = capsys.readouterr()
    return code, captured.out, captured.err


def _one_object(out: str) -> dict[str, object]:
    payload = json.loads(out)
    assert isinstance(payload, dict)
    assert out.count("\n") == 1
    return payload


@pytest.fixture(autouse=True)
def _offline_evidence(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(evidence, "validate_for_publish", lambda url, **_k: None)

    class _AlwaysValid:
        is_valid = True

    monkeypatch.setattr(evidence, "validate_link", lambda url, **_k: _AlwaysValid())


@pytest.fixture
def operator(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(auth.TOKEN_ENV_VAR, "operator:tok")
    monkeypatch.setattr(auth, "confirm", lambda *_a, **_k: True)


# --- deck ---------------------------------------------------------------------------------------------------------


@pytest.fixture
def publish_tree(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    pptx = tmp_path / "presentations" / "demo-deck" / "src" / "pptx" / "demo-deck-deck-2026-09-01.pptx"
    pptx.parent.mkdir(parents=True)
    pptx.write_bytes(b"export-bytes")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(flagd_tree(tmp_path, {DECK_PUBLISH_FLAG: "on"})))
    return tmp_path


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deck_publish_json_names_its_counts_and_the_text_reads_them(
    publish_tree: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    argv = ["deck", "publish", "demo-deck", "--repo-root", str(publish_tree), "--dry-run"]
    monkeypatch.setattr("pyforge.herald.deck_store.open_deck_store", lambda **_: MemoryDeckStore())
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert set(payload) == {"slug", "dry_run", "uploads", "skipped_objects", "manifest_written"}
    assert payload["slug"] == "demo-deck" and payload["dry_run"] is True

    monkeypatch.setattr("pyforge.herald.deck_store.open_deck_store", lambda **_: MemoryDeckStore())
    code, out, _ = _run(argv, capsys)
    note = "manifest would change" if payload["manifest_written"] else "manifest unchanged"
    assert code == 0
    assert out == (
        f"publish demo-deck: {payload['uploads']} object(s) would upload, {payload['skipped_objects']} unchanged; {note}\n"
    )


def test_deck_publish_json_failure_is_one_json_line_on_stderr(
    publish_tree: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("pyforge.herald.deck_store.open_deck_store", lambda **_: MemoryDeckStore())
    code, out, err = _run(["deck", "publish", "no-such-deck", "--repo-root", str(publish_tree), "--json"], capsys)
    assert code == 2
    assert out == ""
    assert json.loads(err.splitlines()[-1])["error"] == "DeckUsageError"


def _sync_report() -> SyncAllReport:
    artifact = PublishedArtifact(name="poster", source="p.html", url="https://claude.ai/a/1", version="v2")
    return SyncAllReport(
        decks=(
            DeckSyncReport(slug="pyforge-demo", derived=True, published=(artifact,)),
            DeckSyncReport(slug="pyforge-other", error="export failed"),
        )
    )


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deck_sync_all_json_lists_each_deck_and_the_text_reads_it(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    monkeypatch.setattr(sync_all_module, "sync_all", lambda **_k: _sync_report())
    argv = ["deck", "sync-all", "--repo-root", str(tmp_path)]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {
        "decks": [
            {
                "slug": "pyforge-demo",
                "labels": ["derived"],
                "published": [{"name": "poster", "version": "v2", "url": "https://claude.ai/a/1"}],
                "error": None,
            },
            {"slug": "pyforge-other", "labels": ["failed"], "published": [], "error": "export failed"},
        ]
    }
    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == (
        "pyforge-demo: derived\n"
        "  published: poster version v2 https://claude.ai/a/1\n"
        "pyforge-other: failed\n"
        "  error: export failed\n"
    )


def test_deck_sync_all_json_with_no_deck_is_an_empty_list(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sync_all_module, "sync_all", lambda **_k: SyncAllReport(decks=()))
    code, out, _ = _run(["deck", "sync-all", "--repo-root", str(tmp_path), "--json"], capsys)
    assert code == 0
    assert _one_object(out) == {"decks": []}
    assert (
        _run(["deck", "sync-all", "--repo-root", str(tmp_path)], capsys)[1] == "no decks found under presentations/\n"
    )


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deck_record_publish_json_names_the_record_and_the_text_reads_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    source = "presentations/pyforge-demo/project/Demo Infographic standalone.html"
    (tmp_path / source).parent.mkdir(parents=True)
    (tmp_path / source).write_text("<p>poster</p>\n", encoding="utf-8")
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(flagd_tree(tmp_path, {refresh.DECK_REFRESH_FLAG: "on"})))
    argv = ["deck", "record-publish", "pyforge-demo", "--artifact", "poster", "--source", source]
    argv += ["--url", "https://claude.ai/artifact/abc", "--repo-root", str(tmp_path)]
    code, out, _ = _run([*argv, "--version", "v3", *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert payload == {
        "slug": "pyforge-demo",
        "artifact": "poster",
        "version": "v3",
        "url": "https://claude.ai/artifact/abc",
        "source": source,
    }
    code, out, _ = _run([*argv, "--version", "v4"], capsys)
    assert code == 0
    assert out == f"pyforge-demo: recorded poster version v4 (https://claude.ai/artifact/abc) from {source}\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deck_qa_json_is_the_report_its_text_already_prints(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    argv = ["deck", "qa", "pyforge-warden", "--repo-root", str(tmp_path)]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert deck_qa.parse_report(payload).slug == "pyforge-warden"
    code, text, _ = _run(argv, capsys)
    assert code == 0
    assert text == out


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deck_pptx_spec_json_is_the_spec_or_the_file_written(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    code, out, _ = _run(["deck", "pptx-spec", *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert len(payload["layouts"]) == 11
    assert _run(["deck", "pptx-spec"], capsys)[1] == out

    target = tmp_path / "spec.json"
    code, out, _ = _run(["deck", "pptx-spec", "-o", str(target), *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"wrote": str(target)}
    assert _run(["deck", "pptx-spec", "-o", str(target)], capsys)[1] == f"wrote {target}\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deck_pptx_fill_json_names_the_file_written(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    plan = tmp_path / "content_plan.json"
    plan.write_text(
        json.dumps({"slides": [{"layout": 0, "placeholders": {"0": "Hi", "1": "There"}}]}), encoding="utf-8"
    )
    target = tmp_path / "out.pptx"
    code, out, _ = _run(["deck", "pptx-fill", str(plan), "-o", str(target), *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"wrote": str(target)}
    assert _run(["deck", "pptx-fill", str(plan), "-o", str(target)], capsys)[1] == f"wrote {target}\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_deck_pptx_native_json_names_the_export_and_the_text_reads_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(flagd_tree(tmp_path, {DECK_EXPORT_NATIVE_FLAG: "on"})))
    written = tmp_path / "demo-deck-deck-native-2026-12-28.pptx"
    marp = tmp_path / "demo-deck-deck-2026-09-01.md"
    result = DeckNativeExportResult(output_path=written, marp_source=marp, slide_count=3)
    monkeypatch.setattr(pptx_native, "export_native_pptx", lambda *_a, **_k: result)
    argv = ["deck", "pptx-native", "demo-deck", "--repo-root", str(tmp_path)]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"wrote": str(written), "slide_count": 3, "marp_source": str(marp)}
    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == f"wrote {written} (3 slide(s) from {marp.name})\n"


# --- success ------------------------------------------------------------------------------------------------------


def _create(tmp_path: Path, *extra: str) -> list[str]:
    argv = ["success", "--repo-root", str(tmp_path), "create", "warden", "--shipped-date", "2026-08-01"]
    return [*argv, "--evidence-test-results", "https://ci.example/tests", *extra]


def _only_claim_id(tmp_path: Path) -> str:
    (claim,) = claims.read_all(tmp_path / claims.DEFAULT_CLAIMS_PATH)
    return claim.id


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_success_create_json_names_the_draft_and_the_text_reads_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    code, out, _ = _run(_create(tmp_path, *spelling), capsys)
    assert code == 0
    payload = _one_object(out)
    assert payload == {"id": _only_claim_id(tmp_path), "project_name": "warden", "status": "draft"}

    other = tmp_path / "other"
    code, out, _ = _run(_create(other), capsys)
    claim_id = _only_claim_id(other)
    assert code == 0
    assert out == f"created draft claim {claim_id} for 'warden'\nreview with: herald success review {claim_id}\n"


def test_success_group_json_still_reaches_a_verb(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    argv = _create(tmp_path)
    code, out, _ = _run([*argv[:3], "--json", *argv[3:]], capsys)
    assert code == 0
    assert _one_object(out)["status"] == "draft"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_success_review_json_is_the_claim_and_the_text_reads_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    cli.main(_create(tmp_path))
    claim_id = _only_claim_id(tmp_path)
    capsys.readouterr()
    argv = ["success", "--repo-root", str(tmp_path), "review", claim_id]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert (payload["id"], payload["status"], payload["thesis"]) == (claim_id, "draft", None)
    assert [item["url"] for item in payload["evidence"]] == ["https://ci.example/tests"]
    code, out, _ = _run(argv, capsys)
    assert code == 0
    assert out == (
        f"claim {claim_id}: warden (status=draft)\n"
        "shipped: 2026-08-01\n"
        "thesis: (none yet)\n"
        "evidence:\n"
        "  - [test_results] test results: https://ci.example/tests (unvalidated)\n"
        f'to publish: herald success publish {claim_id} --thesis "..."\n'
    )


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_success_publish_json_names_the_claim_and_the_text_reads_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], operator: None, spelling: tuple[str, ...]
) -> None:
    cli.main(_create(tmp_path))
    claim_id = _only_claim_id(tmp_path)
    capsys.readouterr()
    argv = ["success", "--repo-root", str(tmp_path), "publish", claim_id, "--thesis", "Shipped X"]
    code, out, _ = _run([*argv, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert payload == {"id": claim_id, "project_name": "warden", "shipped_date": "2026-08-01", "published": True}

    other = tmp_path / "other"
    cli.main(_create(other))
    other_id = _only_claim_id(other)
    capsys.readouterr()
    code, out, _ = _run(["success", "--repo-root", str(other), "publish", other_id, "--thesis", "Shipped X"], capsys)
    assert code == 0
    assert out == f"published claim {other_id} for warden on 2026-08-01\n"


def test_success_publish_json_prompts_on_stderr_and_names_a_declined_publish(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv(auth.TOKEN_ENV_VAR, "operator:tok")
    cli.main(_create(tmp_path))
    claim_id = _only_claim_id(tmp_path)
    capsys.readouterr()
    monkeypatch.setattr("sys.stdin", io.StringIO("n\n"))
    code, out, err = _run(["success", "--repo-root", str(tmp_path), "publish", claim_id, "--json"], capsys)
    assert code == 0
    assert _one_object(out) == {"id": claim_id, "published": False}
    assert "Continue? [Y/n] " in err

    monkeypatch.setattr("sys.stdin", io.StringIO("n\n"))
    code, out, _ = _run(["success", "--repo-root", str(tmp_path), "publish", claim_id], capsys)
    assert code == 0
    assert out == "Continue? [Y/n] aborted: publish not confirmed\n"


def test_success_publish_json_refusal_is_one_json_line_on_stderr(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv(auth.TOKEN_ENV_VAR, "viewer:tok")
    cli.main(_create(tmp_path))
    claim_id = _only_claim_id(tmp_path)
    capsys.readouterr()
    code, out, err = _run(["success", "--repo-root", str(tmp_path), "publish", claim_id, "--json"], capsys)
    assert code == 1
    assert out == ""
    assert json.loads(err.splitlines()[-1])["tool"] == "herald"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_success_list_takes_both_spellings_one_claim_per_line(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    cli.main(_create(tmp_path))
    cli.main(_create(tmp_path))
    capsys.readouterr()
    code, out, _ = _run(["success", "--repo-root", str(tmp_path), "list", *spelling], capsys)
    assert code == 0
    rows = [json.loads(line) for line in out.splitlines()]
    assert [row["project_name"] for row in rows] == ["warden", "warden"]


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_success_get_takes_both_spellings(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    cli.main(_create(tmp_path))
    claim_id = _only_claim_id(tmp_path)
    capsys.readouterr()
    code, out, _ = _run(["success", "--repo-root", str(tmp_path), "get", claim_id, *spelling], capsys)
    assert code == 0
    assert _one_object(out)["id"] == claim_id
    code, out, _ = _run(["success", "--repo-root", str(tmp_path), "get", claim_id], capsys)
    assert code == 0
    assert out.startswith(f"id: {claim_id}\nproject_name: warden\nstatus: draft\n")


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_success_validate_json_names_each_claim_and_the_text_reads_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], spelling: tuple[str, ...]
) -> None:
    cli.main(_create(tmp_path))
    claim_id = _only_claim_id(tmp_path)
    capsys.readouterr()
    base = ["success", "--repo-root", str(tmp_path), "validate"]
    expected = {"claims": [{"id": claim_id, "valid": 1, "total": 1}]}
    for target in ([claim_id], ["--all"]):
        code, out, _ = _run([*base, *target, *spelling], capsys)
        assert code == 0
        assert _one_object(out) == expected
    assert _run([*base, claim_id], capsys)[1] == f"revalidated claim {claim_id}: 1/1 evidence link(s) valid\n"
    assert _run([*base, "--all"], capsys)[1] == "revalidated evidence for 1 claim(s)\n"


# --- notice -------------------------------------------------------------------------------------------------------

AUTHOR = ["notice", "author", "--type", "deprecation", "--component", "auth-api-v1", "--what", "deprecated"]
AUTHOR += ["--why", "superseded", "--migration", "swap urls", "--deadline", "2026-09-01"]


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_notice_author_json_names_the_notice_and_the_text_reads_it(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    operator: None,
    spelling: tuple[str, ...],
) -> None:
    monkeypatch.chdir(tmp_path)
    code, out, _ = _run([*AUTHOR, *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert payload == {
        "authored": True,
        "component": "auth-api-v1",
        "status": "draft",
        "path": notices.get_notice(tmp_path, "auth-api-v1").path,
    }
    code, out, _ = _run(AUTHOR, capsys)
    assert code == 0
    assert out == f"authored notice 'auth-api-v1' (draft) -> {payload['path']}\n"


def test_notice_author_json_prompts_for_a_missing_field_on_stderr(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv(auth.TOKEN_ENV_VAR, "operator:tok")
    without_migration = [arg for arg in AUTHOR if arg not in ("--migration", "swap urls")]
    monkeypatch.setattr("sys.stdin", io.StringIO("\nswap urls\nn\n"))
    code, out, err = _run([*without_migration, "--json"], capsys)
    assert code == 0
    assert _one_object(out) == {"authored": False}
    assert err.endswith("migration: migration is required.\nmigration: Continue? [Y/n] ")


def _authored(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], *extra: str) -> None:
    tmp_path.mkdir(exist_ok=True)
    monkeypatch.chdir(tmp_path)
    assert cli.main([*AUTHOR, *extra]) == 0
    capsys.readouterr()


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_notice_publish_json_and_the_text(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    operator: None,
    spelling: tuple[str, ...],
) -> None:
    _authored(tmp_path, monkeypatch, capsys)
    code, out, _ = _run(["notice", "publish", "auth-api-v1", *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"component": "auth-api-v1", "published": True}

    _authored(tmp_path / "other", monkeypatch, capsys)
    code, out, _ = _run(["notice", "publish", "auth-api-v1"], capsys)
    assert code == 0
    assert out == "published notice 'auth-api-v1'\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_notice_get_takes_both_spellings(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    operator: None,
    spelling: tuple[str, ...],
) -> None:
    _authored(tmp_path, monkeypatch, capsys, "--publish")
    code, out, _ = _run(["notice", "get", "auth-api-v1", *spelling], capsys)
    assert code == 0
    payload = _one_object(out)
    assert (payload["component"], payload["status"]) == ("auth-api-v1", "published")
    code, out, _ = _run(["notice", "get", "auth-api-v1"], capsys)
    assert code == 0
    assert out == (
        "[published] deprecation/auth-api-v1 (deadline 2026-09-01)\n"
        "what: deprecated\nwhy: superseded\nmigration: swap urls\n"
        f"path: {payload['path']}\n"
    )


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_notice_close_json_and_the_text(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    operator: None,
    spelling: tuple[str, ...],
) -> None:
    _authored(tmp_path, monkeypatch, capsys, "--publish")
    code, out, _ = _run(["notice", "close", "auth-api-v1", "--reason", "done", *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"component": "auth-api-v1", "closed": True}

    _authored(tmp_path / "other", monkeypatch, capsys, "--publish")
    code, out, _ = _run(["notice", "close", "auth-api-v1"], capsys)
    assert code == 0
    assert out == "closed notice 'auth-api-v1'\n"


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_notice_archive_json_and_the_text(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    operator: None,
    spelling: tuple[str, ...],
) -> None:
    _authored(tmp_path, monkeypatch, capsys, "--publish")
    renamed = [arg if arg != "auth-api-v1" else "auth-api-v2" for arg in AUTHOR]
    assert cli.main([*renamed, "--publish"]) == 0
    capsys.readouterr()
    code, out, _ = _run(["notice", "archive", "--rename", "auth-api-v1", "auth-api-v2", *spelling], capsys)
    assert code == 0
    assert _one_object(out) == {"old": "auth-api-v1", "new": "auth-api-v2", "recorded": True}

    _authored(tmp_path / "other", monkeypatch, capsys, "--publish")
    assert cli.main([*renamed, "--publish"]) == 0
    capsys.readouterr()
    code, out, _ = _run(["notice", "archive", "--rename", "auth-api-v1", "auth-api-v2"], capsys)
    assert code == 0
    assert out == "redirect recorded: 'auth-api-v1' -> 'auth-api-v2'\n"


def test_notice_write_json_declined_names_the_verb_false(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], operator: None
) -> None:
    _authored(tmp_path, monkeypatch, capsys, "--publish")
    monkeypatch.setattr(auth, "confirm", lambda *_a, **_k: False)
    assert _one_object(_run(["notice", "close", "auth-api-v1", "--json"], capsys)[1]) == {
        "component": "auth-api-v1",
        "closed": False,
    }
    assert _one_object(_run(["notice", "publish", "auth-api-v1", "--json"], capsys)[1]) == {
        "component": "auth-api-v1",
        "published": False,
    }
    assert _one_object(_run(["notice", "archive", "--rename", "a", "b", "--json"], capsys)[1]) == {
        "old": "a",
        "new": "b",
        "recorded": False,
    }


# --- error, refusal and prompt paths under JSON (the Story 22.8 review) -------------------------------------------

_ALL_DECK_FLAGS = {DECK_PUBLISH_FLAG: "on", DECK_EXPORT_NATIVE_FLAG: "on", refresh.DECK_REFRESH_FLAG: "on"}

_VERBS_BY_DISPATCH = [
    ["deck", "sync-all"],
    ["deck", "record-publish", "demo", "--artifact", "a", "--source", "s", "--url", "https://x", "--version", "v1"],
    ["deck", "qa", "demo"],
    ["deck", "pptx-spec"],
    ["deck", "pptx-fill", "plan.yaml", "-o", "out.pptx"],
    ["deck", "pptx-native", "demo"],
    ["deck", "exports", "demo"],
    ["success", "create", "proj"],
    ["success", "review", "an-id"],
    ["success", "list"],
    ["success", "get", "an-id"],
    ["success", "validate", "an-id"],
    ["notice", "author"],
    ["notice", "publish", "auth-api-v1"],
    ["notice", "get", "auth-api-v1"],
    ["notice", "close", "auth-api-v1"],
    ["notice", "archive", "--rename", "a", "b"],
]


@pytest.mark.parametrize("spelling", SPELLINGS)
@pytest.mark.parametrize("verb", _VERBS_BY_DISPATCH, ids=" ".join)
def test_every_verb_renders_a_herald_error_as_one_json_line_on_stderr(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    verb: list[str],
    spelling: tuple[str, ...],
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(flagd_tree(tmp_path, _ALL_DECK_FLAGS)))
    real_dispatch = cli.dispatch

    def boom() -> None:
        raise errors.HeraldError("boom")

    monkeypatch.setattr(cli, "dispatch", lambda _op, **kw: real_dispatch(boom, **kw))
    code, out, err = _run([*verb, *spelling], capsys)
    assert code == errors.exit_code_for(errors.HeraldError("boom"))
    assert out == ""
    assert json.loads(err.splitlines()[-1]) == {"tool": "herald", "error": "HeraldError", "message": "boom"}


_FLAG_GATED = [
    (DECK_PUBLISH_FLAG, ["deck", "publish", "demo"]),
    (DECK_PUBLISH_FLAG, ["deck", "exports", "demo"]),
    (refresh.DECK_REFRESH_FLAG, ["deck", "hand-merge", "demo"]),
    (refresh.DECK_REFRESH_FLAG, ["deck", "record-publish", "demo", "--artifact", "a", "--source", "s", "--url", "u"]),
    (DECK_EXPORT_NATIVE_FLAG, ["deck", "pptx-native", "demo"]),
    (history.DECK_HISTORY_FLAG, ["deck", "history", "demo"]),
]


@pytest.mark.parametrize(("flag", "verb"), _FLAG_GATED, ids=lambda v: " ".join(v) if isinstance(v, list) else v)
def test_a_flag_off_refusal_under_json_is_one_json_line_and_the_text_is_unchanged(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], flag: str, verb: list[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(flagd_tree(tmp_path, {flag: "off"})))
    argv = [*verb, "--version", "v1"] if verb[1] == "record-publish" else verb
    code, out, err = _run([*argv, "--json"], capsys)
    assert code == 2
    assert out == ""
    payload = json.loads(err.splitlines()[-1])
    assert payload["tool"] == "herald" and payload["error"] == "FlagOff" and flag in payload["message"]

    code, out, err = _run(argv, capsys)
    assert code == 2
    assert out == ""
    assert err.splitlines()[-1] == f"herald: {payload['message']}"


@pytest.mark.parametrize(
    ("verb", "prompt", "declined"),
    [
        (["notice", "publish", "auth-api-v1"], "Continue? [Y/n] ", {"component": "auth-api-v1", "published": False}),
        (["notice", "close", "auth-api-v1"], "Continue? [Y/n] ", {"component": "auth-api-v1", "closed": False}),
        (
            ["notice", "archive", "--rename", "auth-api-v1", "auth-api-v2"],
            "Redirect 'auth-api-v1' -> 'auth-api-v2'? [Y/n] ",
            {"old": "auth-api-v1", "new": "auth-api-v2", "recorded": False},
        ),
    ],
    ids=lambda v: v[1] if isinstance(v, list) else None,
)
def test_a_notice_write_under_json_prompts_on_stderr_and_stdout_holds_the_declined_object(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    verb: list[str],
    prompt: str,
    declined: dict[str, object],
) -> None:
    monkeypatch.setenv(auth.TOKEN_ENV_VAR, "operator:tok")
    monkeypatch.setattr("sys.stdin", io.StringIO("y\n"))
    _authored(tmp_path, monkeypatch, capsys, "--publish")
    monkeypatch.setattr("sys.stdin", io.StringIO("n\n"))
    code, out, err = _run([*verb, "--json"], capsys)
    assert code == 0
    assert _one_object(out) == declined
    assert prompt in err


def test_progress_update_under_json_prompts_for_the_narrative_on_stderr(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv(auth.TOKEN_ENV_VAR, "operator:tok")
    monkeypatch.setattr("sys.stdin", io.StringIO("all clear\n"))
    code, out, err = _run(["progress", "warden", "--update", "--json"], capsys)
    assert code == 0
    assert _one_object(out)["unblock_narrative"] == "all clear"
    assert "Unblock narrative for warden on " in err
