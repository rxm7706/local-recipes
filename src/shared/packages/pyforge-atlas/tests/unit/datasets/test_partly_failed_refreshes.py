"""Story 10.10 (AD-13): a refresh in which only some requests failed keeps what they did not give, and says so.

The GitLab, Codeberg, registry and PyPI JSON stores follow the rule the GitHub store has (Story 10.9): a row the
run could not read keeps its last-good values beside its error, and the store is marked with how many failed and
the first cause. What is gone, or has no version, was read. No network: every fetcher is injected.

Story 10.11: the PyPI JSON store asks a part of its list at a time, so it keeps the names of what failed until read.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from types import SimpleNamespace
from typing import Any
from urllib.parse import unquote

import pandas as pd
import pytest
import requests
from kedro.io import DatasetError

from pyforge.atlas.datasets import credentials as credential_switch
from pyforge.atlas.datasets import public_sources, request_datasets
from pyforge.atlas.datasets import vcs_sources as V
from pyforge.atlas.datasets.rate_limit import RateLimitedScheduler
from pyforge.atlas.datasets.refresh import RefreshRequest
from pyforge.atlas.datasets.request_datasets import PyPIJsonFanOutDataset
from pyforge.atlas.datasets.vcs_sources import RegistryUpstreamDataset, VcsHostSeedDataset

WEEK = 604_800
NOT_JSON = object()
BARE_STRING = object()
PAIRS = (("pkg-a", "own/a"), ("pkg-b", "own/b"), ("pkg-c", "own/c"))


def _http(status: int) -> Exception:
    return DatasetError("https://user:secret@host/x", SimpleNamespace(response=SimpleNamespace(status_code=status)))


def _timeout() -> Exception:
    failure = DatasetError("https://user:secret@host/x")
    failure.__cause__ = TimeoutError("timed out")
    return failure


FAILURES = [
    pytest.param(_http(403), "HTTP 403", id="refused"),
    pytest.param(_http(503), "HTTP 503", id="down"),
    pytest.param(_timeout(), "TimeoutError", id="timed-out"),
    pytest.param(NOT_JSON, "no JSON in response", id="not-json"),
    pytest.param({"message": "down"}, "an error in response", id="error-object"),
    pytest.param({"error": "down"}, "an error in response", id="error-object-2"),
    pytest.param({"errors": ["down"]}, "an error in response", id="error-object-3"),
    pytest.param(BARE_STRING, "no JSON in response", id="bare-string"),
]


# -- the host and registry stores ----------------------------------------------------------------

#: The three ways these ten stores ask: a host's releases and tags, a host's tags (flag off), a registry
KINDS = ["gitlab", "codeberg", "codeberg-flag-off", "npm"]


@pytest.fixture(params=KINDS)
def kind(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> str:
    monkeypatch.setattr(credential_switch, "live_vcs_universe", lambda: request.param in ("gitlab", "codeberg"))
    return request.param


@pytest.fixture(params=["gitlab", "codeberg"])
def host(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> str:
    monkeypatch.setattr(credential_switch, "live_vcs_universe", lambda: True)
    return request.param


def _store(tmp_path: Path, kind: str, **limits: Any) -> Any:
    name = kind.removesuffix("-flag-off")
    common: dict[str, Any] = {
        "filepath": str(tmp_path / name),
        "scheduler": RateLimitedScheduler(rps=1000.0, bucket_capacity=1000),
        "max_retries": 0,
        **limits,
    }
    if name == "npm":
        return RegistryUpstreamDataset(url="https://registry.npmjs.org", registry="npm", **common)
    return VcsHostSeedDataset(url=f"https://{name}.example/api", host=name, **common)


def _what(kind: str) -> str:
    return "packages" if kind == "npm" else "repositories"


def _fetcher(kind: str, answers: dict[str, Any], releases: dict[str, Any] | None = None) -> Any:
    """``answers``: identifier -> its version, an exception to raise, ``NOT_JSON`` or the body itself; ``releases``
    overrides what a host's releases say, so its tags can say something else."""

    def fetch(asked: str) -> Any:
        found = re.search(r"own/\w+", unquote(asked))
        assert found is not None, asked
        is_release = "/releases" in asked
        said = (releases if is_release and releases is not None else answers)[found[0]]
        if isinstance(said, Exception):
            raise said
        if said is NOT_JSON:
            return None  # what ``_coerce_json`` makes of a body it cannot parse
        if said is BARE_STRING:
            return "down"
        if isinstance(said, dict):
            return said
        if kind == "npm":
            return {"dist-tags": {"latest": said}}
        if is_release:
            return [{"tag_name": said}] if kind == "gitlab" else {"tag_name": said}
        return [{"name": said}]

    return fetch


def _all(version: Any) -> dict[str, Any]:
    return dict.fromkeys(("own/a", "own/b", "own/c"), version)


def _versions(store: Any) -> dict[str, str | None]:
    rows = store.load()
    return {n: (v if pd.notna(v) else None) for n, v in zip(rows["conda_name"], rows["upstream_version"], strict=True)}


def _errors(store: Any) -> dict[str, str]:
    rows = store.load()
    return {n: e for n, e in zip(rows["conda_name"], rows["last_error"], strict=True) if pd.notna(e)}


@pytest.mark.parametrize(("failure", "cause"), FAILURES)
def test_a_row_that_failed_keeps_its_last_good_version_and_marks_the_store(tmp_path, kind, failure, cause):
    store = _store(tmp_path, kind)
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1")))
    assert store.staleness() is None

    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("2") | {"own/b": failure}))

    assert _versions(store) == {"pkg-a": "2", "pkg-b": "1", "pkg-c": "2"} and set(_errors(store)) == {"pkg-b"}
    assert isinstance(failure, Exception) or _errors(store)["pkg-b"] == cause
    marker = store.staleness()
    assert marker.reason == f"{_what(kind)} that failed: 1 ({cause}) -- they keep last-good"
    assert marker.stale and marker.last_good_exists


@pytest.mark.parametrize("answer", [_http(404), _http(410), None], ids=["gone", "gone-for-good", "no-version"])
def test_a_row_that_was_read_and_holds_no_version_is_no_failure(tmp_path, kind, answer):
    store = _store(tmp_path, kind)
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1")))

    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("2") | {"own/b": answer}))

    assert _versions(store) == {"pkg-a": "2", "pkg-b": None, "pkg-c": "2"} and set(_errors(store)) == {"pkg-b"}
    assert store.staleness() is None


@pytest.mark.parametrize("flag_on", [True, False])
def test_an_identifier_no_request_can_be_made_for_is_no_failure(tmp_path, monkeypatch, flag_on):
    monkeypatch.setattr(credential_switch, "live_vcs_universe", lambda: flag_on)
    store = _store(tmp_path, "codeberg")
    if not flag_on:  # an injected fetcher would skip the path builder, which is what refuses it
        monkeypatch.setattr(store, "fetch_one", lambda i, *, fetcher: store.request_path(i) and [{"name": "1"}])

    store.load_many([PAIRS[0], ("pkg-d", "own/a/deeper")], fetcher=_fetcher("codeberg", _all("1")))

    assert _versions(store) == {"pkg-a": "1", "pkg-d": None} and "codeberg" in _errors(store)["pkg-d"]
    assert store.staleness() is None


def test_a_row_that_fails_at_its_first_refresh_is_written_without_a_version(tmp_path, kind):
    store = _store(tmp_path, kind)

    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1") | {"own/b": _http(403)}))

    assert _versions(store) == {"pkg-a": "1", "pkg-b": None, "pkg-c": "1"} and set(_errors(store)) == {"pkg-b"}
    assert store.staleness().reason.startswith(f"{_what(kind)} that failed: 1 (HTTP 403)")


def test_the_next_refresh_that_reads_the_row_clears_its_error_and_the_marker(tmp_path, kind):
    store = _store(tmp_path, kind)
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1")))
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("2") | {"own/b": _http(403)}))

    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("3")))

    assert set(_versions(store).values()) == {"3"} and _errors(store) == {} and store.staleness() is None


def test_the_marker_counts_what_was_asked_and_names_the_first_cause(tmp_path, kind):
    """Two packages of one repository are one failure."""
    pairs = [("pkg-a", "own/a"), ("pkg-b", "own/b"), ("pkg-b2", "own/b"), ("pkg-c", "own/c")]
    store = _store(tmp_path, kind)

    store.load_many(pairs, fetcher=_fetcher(kind, _all("1") | {"own/b": _http(403)}))
    assert store.staleness().reason == f"{_what(kind)} that failed: 1 (HTTP 403) -- they keep last-good"

    failed = {"own/b": _http(500), "own/c": _http(403)}
    _store(tmp_path / "two", kind).load_many(pairs, fetcher=_fetcher(kind, _all("1") | failed))
    reason = _store(tmp_path / "two", kind).staleness().reason
    assert reason == f"{_what(kind)} that failed: 2 (HTTP 500) -- they keep last-good"


def test_the_first_cause_is_named_when_one_repository_fails_in_two_ways(tmp_path):
    store, causes = _store(tmp_path, "npm"), [_http(403), _http(500)]
    good = _fetcher("npm", _all("1"))

    def fetch(name: str) -> Any:
        if name == "own/b":
            raise causes.pop(0)
        return good(name)

    store.load_many([*PAIRS, ("pkg-b2", "own/b")], fetcher=fetch)

    assert store.staleness().reason.startswith("packages that failed: 1 (HTTP 403)")


@pytest.mark.parametrize("columns", [["conda_name"], ["conda_name", "upstream_version"]])
def test_a_store_written_before_the_later_columns_is_refreshed(tmp_path, kind, columns):
    store = _store(tmp_path, kind)
    store._store_path.parent.mkdir(parents=True)
    old = pd.DataFrame({"conda_name": ["pkg-a", "pkg-b"], "upstream_version": ["1", "1"]})
    old[columns].to_parquet(store._store_path, index=False)

    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("2") | {"own/b": _http(403)}))

    kept = "1" if "upstream_version" in columns else None
    assert _versions(store) == {"pkg-a": "2", "pkg-b": kept, "pkg-c": "2"}


def test_a_refresh_that_read_no_version_writes_nothing_over_the_store(tmp_path, kind):
    """The versions a refused row keeps are not versions the run read."""
    store = _store(tmp_path, kind)
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1")))
    before = store._store_path.read_bytes()

    store.load_many(PAIRS, fetcher=_fetcher(kind, _all(_http(403))))

    assert store._store_path.read_bytes() == before
    assert store.staleness().reason.startswith("fetch returned no data")


def test_a_run_the_host_stopped_keeps_a_refused_rows_version_and_its_own_reason(tmp_path, kind):
    store = _store(tmp_path, kind, max_consecutive_failures=1)
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1")))

    store.load_many(PAIRS, fetcher=_fetcher(kind, {"own/a": "2", "own/b": _http(403), "own/c": _http(503)}))

    assert _versions(store) == {"pkg-a": "2", "pkg-b": "1", "pkg-c": "1"} and set(_errors(store)) == {"pkg-b"}
    assert "unavailable this run: HTTP 503" in store.staleness().reason


def test_a_first_run_the_host_stopped_writes_one_row_for_each_package(tmp_path):
    store = _store(tmp_path, "npm", max_consecutive_failures=2)

    store.load_many(PAIRS, fetcher=_fetcher("npm", {"own/a": "1", "own/b": _http(503), "own/c": _http(503)}))

    assert sorted(store.load()["conda_name"]) == ["pkg-a", "pkg-b", "pkg-c"]
    assert _versions(store) == {"pkg-a": "1", "pkg-b": None, "pkg-c": None}


def test_a_write_that_failed_stays_named_when_a_request_failed_too(tmp_path, kind, monkeypatch):
    store = _store(tmp_path, kind)
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1")))
    write = store._atomic_write

    def full(target: Path, write_fn: Any) -> None:
        if target == store._store_path:
            raise OSError("No space left on device")
        write(target, write_fn)

    monkeypatch.setattr(store, "_atomic_write", full)
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("2") | {"own/b": _http(403)}))

    assert store.staleness().reason.startswith("write failed: ")


def test_what_failed_last_time_is_asked_after_what_answered(tmp_path, kind):
    """Story 51.1: asked in the same second, the ones that fail go last, also now that they keep a version."""
    store = _store(tmp_path, kind)
    store._now = lambda: 1000.0
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1")))
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("2") | {"own/a": _http(403)}))

    order = [name for name, _ in store._stalest_first(PAIRS, store._stored())]

    assert order == ["pkg-b", "pkg-c", "pkg-a"]


@pytest.mark.parametrize(
    "failure", [_http(503), _timeout(), NOT_JSON, {"message": "down"}], ids=["down", "timed-out", "not-json", "error"]
)
def test_a_tag_does_not_stand_in_for_releases_the_host_failed_to_give(tmp_path, host, failure):
    store = _store(tmp_path, host)
    store.load_many(PAIRS, fetcher=_fetcher(host, _all("1")))

    store.load_many(PAIRS, fetcher=_fetcher(host, _all("2-rc1"), releases=_all("1") | {"own/b": failure}))

    assert set(_versions(store).values()) == {"1"} and set(_errors(store)) == {"pkg-b"}
    assert store.staleness().reason.startswith("repositories that failed: 1 (")


@pytest.mark.parametrize("answer", [_http(404), _http(403), None], ids=["gone", "refused", "none"])
def test_a_tag_is_the_version_where_the_host_gives_no_release(tmp_path, host, answer):
    store = _store(tmp_path, host)

    store.load_many(PAIRS, fetcher=_fetcher(host, _all("2"), releases=_all("1") | {"own/b": answer}))

    assert _versions(store) == {"pkg-a": "1", "pkg-b": "2", "pkg-c": "1"} and _errors(store) == {}
    assert store.staleness() is None


@pytest.mark.parametrize("releases", [_http(503), _http(403), NOT_JSON], ids=["down", "refused", "not-json"])
def test_a_repository_without_a_tag_has_no_release_to_miss(tmp_path, host, releases):
    """A release needs a tag, so the tags' answer settles it, whatever became of the releases."""
    store = _store(tmp_path, host)
    store.load_many(PAIRS, fetcher=_fetcher(host, _all("1")))

    store.load_many(
        PAIRS, fetcher=_fetcher(host, _all("1") | {"own/b": None}, releases=_all("1") | {"own/b": releases})
    )

    assert _versions(store)["pkg-b"] is None and _errors(store) == {"pkg-b": "no tags"}
    assert store.staleness() is None


@pytest.mark.parametrize("stops", [False, True], ids=["finished", "stopped"])
def test_a_row_whose_releases_failed_to_come_is_kept_as_any_failed_one(tmp_path, host, stops):
    """In a run the host then stops, too, where a row that failed for the cause that stopped it is not written."""
    store = _store(tmp_path, host, max_consecutive_failures=2)
    store.load_many(PAIRS, fetcher=_fetcher(host, _all("1")))
    stop = {"own/c": _http(503)} if stops else {}

    releases = _fetcher(host, _all("2-rc1") | stop, releases=_all("2") | {"own/b": _http(503)} | stop)
    store.load_many(PAIRS, fetcher=releases)

    assert _versions(store) == {"pkg-a": "2", "pkg-b": "1", "pkg-c": "1" if stops else "2"}
    assert _errors(store) == ({} if stops else {"pkg-b": "HTTP 503"})


def test_a_body_the_store_cannot_read_is_a_failure(tmp_path, monkeypatch):
    def misread(payload: Any) -> str:
        return payload["dist-tags"]["latest"]

    monkeypatch.setitem(V._REGISTRY_SPECS, "npm", V._EndpointSpec(V._npm_path, misread))
    store = _store(tmp_path, "npm")
    store.load_many(PAIRS, fetcher=_fetcher("npm", _all("1")))
    read = _fetcher("npm", _all("2"))

    store.load_many(PAIRS, fetcher=lambda name: {"odd": 1} if name == "own/b" else read(name))

    assert _versions(store) == {"pkg-a": "2", "pkg-b": "1", "pkg-c": "2"}
    assert store.staleness().reason == "packages that failed: 1 (KeyError) -- they keep last-good"


def _asked(store: Any, kind: str, monkeypatch: pytest.MonkeyPatch, **request: Any) -> bool:
    """Whether ``save`` asks; the fetch itself is replaced, so nothing leaves the test."""
    runs: list[Any] = []
    monkeypatch.setattr(store, "load_many", runs.append)
    store.save(RefreshRequest(store=store._expected_store, cadence_seconds=WEEK, **request))
    return bool(runs)


def test_a_store_some_requests_failed_for_waits_for_its_cadence_and_keeps_its_marker(tmp_path, kind, monkeypatch):
    """One repository refused for good would otherwise have the whole list asked again at every run."""
    store = _store(tmp_path, kind)
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1") | {"own/b": _http(403)}))
    marker = store.staleness()
    assert marker is not None

    assert not _asked(store, kind, monkeypatch) and store.staleness() == marker
    assert _asked(store, kind, monkeypatch, force=True)
    monkeypatch.setattr(store, "_refresh_due", lambda _cadence: True)
    assert _asked(store, kind, monkeypatch)


def test_a_version_is_read_from_a_body_that_carries_a_message_too(tmp_path):
    store = _store(tmp_path, "npm")

    store.load_many(PAIRS, fetcher=lambda _name: {"dist-tags": {"latest": "1"}, "message": "deprecated"})

    assert set(_versions(store).values()) == {"1"} and store.staleness() is None


def test_a_store_that_cannot_be_read_does_not_wait_for_its_cadence(tmp_path, kind, monkeypatch):
    store = _store(tmp_path, kind)
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1") | {"own/b": _http(403)}))
    store._store_path.write_bytes(b"no parquet")

    assert store.load().empty and _asked(store, kind, monkeypatch)


def test_a_store_a_stopped_or_empty_run_marked_is_still_due_at_once(tmp_path, kind, monkeypatch):
    for reason in ("npm unavailable this run: HTTP 503; finished 1 of 3", "fetch returned no data — keeping last-good"):
        store = _store(tmp_path, kind)
        store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1")))
        assert not _asked(store, kind, monkeypatch)
        store._mark_stale(reason)
        assert _asked(store, kind, monkeypatch)


# -- the PyPI JSON store -------------------------------------------------------------------------

PROJECTS = (("a", "a"), ("b", "b"), ("c", "c"))


@pytest.fixture(params=[True, False], ids=["live", "flag-off"])
def live(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> bool:
    monkeypatch.setattr(public_sources, "live", lambda: request.param)
    monkeypatch.delenv("PYPI_JSON_FANOUT_LIMIT", raising=False)
    return request.param


@pytest.fixture
def switched_on(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(public_sources, "live", lambda: True)
    monkeypatch.delenv("PYPI_JSON_FANOUT_LIMIT", raising=False)


def _pypi(tmp_path: Path) -> PyPIJsonFanOutDataset:
    store = PyPIJsonFanOutDataset(
        url="https://pypi.org", filepath=str(tmp_path / "pypi"), mapping_filepath=str(tmp_path / "absent.json")
    )
    store.retry_sleep = lambda _seconds: None
    return store


def _refused_by_pypi(status: int) -> Exception:
    response = requests.Response()
    response.status_code = status
    failure = DatasetError("Failed to fetch data")
    failure.__cause__ = requests.HTTPError(
        f"{status} for url: https://user:secret@pypi.org/pypi/b/json", response=response
    )
    return failure


PYPI_FAILURES = [
    pytest.param(_refused_by_pypi(403), "HTTP 403", id="refused"),
    pytest.param(_refused_by_pypi(503), "HTTP 503", id="down"),
    pytest.param(_timeout(), "TimeoutError", id="timed-out"),
    pytest.param(NOT_JSON, "no project in response", id="not-json"),
    pytest.param(None, "no project in response", id="null"),
    pytest.param({"message": "down"}, "no project in response", id="error-object"),
    pytest.param({"info": None}, "no project in response", id="empty-info"),
    pytest.param({"info": "down"}, "no project in response", id="info-no-object"),
]


def _refresh(store: PyPIJsonFanOutDataset, serial: int, pairs: Any = PROJECTS, **failed: Any) -> str:
    """One refresh in which every project's version is ``serial``, but for the ``failed`` ones; what it asked."""
    asked: list[str] = []

    def fetch(url: str) -> Any:
        asked.append(url.split("/pypi/")[1].split("/")[0])
        said = failed.get(asked[-1], serial)
        if isinstance(said, Exception):
            raise said
        if said is NOT_JSON:
            return requests.Response()  # what ``_coerce_api_json`` hands on when a body is no JSON
        if not isinstance(said, int):
            return said
        return {"info": {"version": str(said)}, "last_serial": said}

    store.fetch_candidates(fetcher=fetch, pairs=pairs, serials=[(name, serial) for name, _ in pairs])
    return "".join(asked)


def _projects(store: PyPIJsonFanOutDataset) -> dict[str, str | None]:
    rows = store.load()
    return {n: (v if pd.notna(v) else None) for n, v in zip(rows["pypi_name"], rows["version"], strict=True)}


@pytest.mark.parametrize(("failure", "cause"), PYPI_FAILURES)
def test_a_project_that_failed_keeps_its_row_and_marks_the_store(tmp_path, live, failure, cause):
    store = _pypi(tmp_path)
    _refresh(store, 1)
    assert store.staleness() is None

    _refresh(store, 2, b=failure)

    assert _projects(store) == {"a": "2", "b": "1", "c": "2"}
    assert store.staleness().reason == f"projects that failed: 1 ({cause}) -- they keep last-good"


@pytest.mark.parametrize("status", [404, 410])
def test_a_project_pypi_does_not_serve_is_no_failure(tmp_path, live, status):
    store = _pypi(tmp_path)

    _refresh(store, 1, b=_refused_by_pypi(status))

    assert _projects(store) == {"a": "1", "c": "1"} and store.staleness() is None


def test_a_run_that_reads_the_project_again_clears_the_marker(tmp_path, live):
    store = _pypi(tmp_path)
    _refresh(store, 1, b=_refused_by_pypi(403))
    assert store.is_stale()

    _refresh(store, 2)

    assert _projects(store) == {"a": "2", "b": "2", "c": "2"} and store.staleness() is None


def test_a_run_without_the_serials_does_not_take_a_failed_project_for_a_current_one(tmp_path, switched_on):
    store = _pypi(tmp_path)
    _refresh(store, 1)
    _refresh(store, 2, b=_refused_by_pypi(500))

    store.fetch_candidates(fetcher=lambda url: pytest.fail(f"asked {url}"), pairs=PROJECTS)

    assert _projects(store)["b"] == "1" and store.staleness().reason.startswith("projects that failed: 1 (HTTP 500)")


def test_every_answer_that_is_no_json_is_an_outage(tmp_path, live):
    store = _pypi(tmp_path)
    _refresh(store, 1)

    _refresh(store, 2, a=NOT_JSON, b=NOT_JSON, c=NOT_JSON)

    assert set(_projects(store).values()) == {"1"}
    assert store.staleness().reason.startswith("every request in the batch failed (3)")


@pytest.mark.parametrize("status", [404, 410])
def test_a_run_of_only_gone_projects_is_no_outage(tmp_path, switched_on, status):
    store = _pypi(tmp_path)

    _refresh(store, 1, a=_refused_by_pypi(status), b=_refused_by_pypi(status), c=_refused_by_pypi(status))

    assert store.staleness() is None


def test_known_misses_beside_a_failure_still_mark_the_store(tmp_path, switched_on):
    store = _pypi(tmp_path)

    _refresh(store, 1, a=_refused_by_pypi(404), b=_refused_by_pypi(500), c=_refused_by_pypi(404))

    assert store.staleness().reason == "projects that failed: 1 (HTTP 500) -- they keep last-good"


def test_a_failure_in_an_early_chunk_is_counted_with_the_later_ones(tmp_path, switched_on, monkeypatch):
    monkeypatch.setattr(PyPIJsonFanOutDataset, "PERSIST_EVERY", 1)
    store = _pypi(tmp_path)

    _refresh(store, 1, a=_timeout(), b=_refused_by_pypi(500))

    assert _projects(store) == {"c": "1"}
    assert store.staleness().reason == "projects that failed: 2 (TimeoutError) -- they keep last-good"


@pytest.mark.parametrize("failed", [{}, {"c": _refused_by_pypi(500)}], ids=["all-answered", "one-failed"])
def test_a_chunk_that_could_not_be_written_stays_named(tmp_path, switched_on, monkeypatch, failed):
    monkeypatch.setattr(PyPIJsonFanOutDataset, "PERSIST_EVERY", 1)
    store = _pypi(tmp_path)
    write, refused = store._atomic_write, []

    def full_once(target: Path, write_fn: Any) -> None:
        if target == store._store_path and not refused:
            refused.append(target)
            raise OSError("No space left on device")
        write(target, write_fn)

    monkeypatch.setattr(store, "_atomic_write", full_once)
    _refresh(store, 1, **failed)

    assert "a" not in _projects(store) and store.staleness().reason.startswith("write failed: ")
    assert json.loads((tmp_path / "pypi" / "failed.json").read_text(encoding="utf-8")).keys() == {"a", *failed}


def test_a_batch_that_could_not_be_written_stays_named_when_a_project_failed_too(tmp_path, live, monkeypatch):
    store = _pypi(tmp_path)
    write = store._atomic_write

    def full(target: Path, write_fn: Any) -> None:
        if target == store._store_path:
            raise OSError("No space left on device")
        write(target, write_fn)

    monkeypatch.setattr(store, "_atomic_write", full)
    _refresh(store, 1, b=_refused_by_pypi(500))

    assert store.staleness().reason.startswith("write failed: ")


def test_with_the_flag_off_a_run_that_is_not_due_asks_nothing_and_keeps_the_marker(tmp_path, monkeypatch):
    monkeypatch.setattr(public_sources, "live", lambda: False)
    store = _pypi(tmp_path)
    _refresh(store, 1, b=_refused_by_pypi(403))
    marker = json.loads(store._staleness_path.read_text(encoding="utf-8"))
    monkeypatch.setattr(store, "fetch_candidates", lambda **_: pytest.fail("a run that is not due asked"))

    store.save(RefreshRequest(store="pypi_json_raw", cadence_seconds=WEEK))

    assert json.loads(store._staleness_path.read_text(encoding="utf-8")) == marker


# Story 10.11: the marker names a failed project until it is read, not only in the run it failed in.


def _limit(monkeypatch: pytest.MonkeyPatch, projects: int) -> None:
    monkeypatch.setenv("PYPI_JSON_FANOUT_LIMIT", str(projects))


def _nothing_to_ask(store: PyPIJsonFanOutDataset, serials: Any = ()) -> None:
    store.fetch_candidates(fetcher=lambda url: pytest.fail(f"asked {url}"), pairs=PROJECTS, serials=serials)


def _reason(store: PyPIJsonFanOutDataset) -> str | None:
    marker = store.staleness()
    return marker and marker.reason.removesuffix(" -- they keep last-good")


def _full(store: PyPIJsonFanOutDataset, monkeypatch: pytest.MonkeyPatch) -> None:
    write = store._atomic_write

    def full(target: Path, write_fn: Any) -> None:
        if target == store._store_path:
            raise OSError("No space left on device")
        write(target, write_fn)

    monkeypatch.setattr(store, "_atomic_write", full)


@pytest.fixture
def switched_off(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(public_sources, "live", lambda: False)
    monkeypatch.delenv("PYPI_JSON_FANOUT_LIMIT", raising=False)


def test_a_failed_project_stays_named_while_the_rotation_asks_the_others(tmp_path, switched_off, monkeypatch):
    _limit(monkeypatch, 2)
    store = _pypi(tmp_path)

    asked, said = [], []
    for failed in ({"b": _refused_by_pypi(500)}, {}, {}):
        asked.append(_refresh(store, 1, **failed))
        said.append(_reason(store))

    assert asked == ["ab", "ca", "bc"]  # the rotation is what it was: a failed project waits for its turn
    assert said == ["projects that failed: 1 (HTTP 500)"] * 2 + [None]


def test_a_failed_project_a_limit_leaves_out_stays_named(tmp_path, switched_on, monkeypatch):
    store = _pypi(tmp_path)
    _refresh(store, 1)
    _refresh(store, 2, b=_refused_by_pypi(500))

    _limit(monkeypatch, 1)
    assert _refresh(store, 3) == "a" and _reason(store) == "projects that failed: 1 (HTTP 500)"

    _limit(monkeypatch, 3)
    assert _refresh(store, 3) == "bc" and store.staleness() is None


def test_the_marker_counts_the_failures_of_every_run(tmp_path, switched_off, monkeypatch):
    _limit(monkeypatch, 2)
    store = _pypi(tmp_path)

    _refresh(store, 1, b=_refused_by_pypi(500))
    _refresh(store, 1, a=_refused_by_pypi(403))

    assert _reason(store) == "projects that failed: 2 (HTTP 403)"


@pytest.mark.parametrize("status", [404, 410])
def test_a_failed_project_pypi_no_longer_serves_is_named_no_more(tmp_path, live, status):
    store = _pypi(tmp_path)
    _refresh(store, 1, b=_refused_by_pypi(500))

    _refresh(store, 2, b=_refused_by_pypi(status))
    assert store.staleness() is None

    _refresh(store, 3, b=_refused_by_pypi(status))
    assert store.staleness() is None


def test_a_failed_project_is_named_only_while_the_mapping_names_it(tmp_path, switched_off, monkeypatch):
    store = _pypi(tmp_path)
    _refresh(store, 1, b=_refused_by_pypi(500))

    _refresh(store, 1, pairs=(PROJECTS[0], PROJECTS[2]))
    assert store.staleness() is None

    _limit(monkeypatch, 1)
    assert _refresh(store, 1) == "a" and _reason(store) == "projects that failed: 1 (HTTP 500)"


def test_a_run_with_nothing_to_ask_keeps_the_name_the_serials_leave_out(tmp_path, switched_on):
    store = _pypi(tmp_path)
    _refresh(store, 1)
    _refresh(store, 2, b=_refused_by_pypi(500))

    _nothing_to_ask(store, serials=[("a", 2), ("c", 2)])

    assert _reason(store) == "projects that failed: 1 (HTTP 500)"


@pytest.mark.parametrize("serials", [(), [("a", 1)]], ids=["no-serials", "serials"])
def test_a_run_with_nothing_to_ask_ends_a_marker_no_project_stands_behind(tmp_path, switched_on, monkeypatch, serials):
    store = _pypi(tmp_path)
    _refresh(store, 1)
    _limit(monkeypatch, 0)
    assert _refresh(store, 1) == "" and store.is_stale()

    monkeypatch.delenv("PYPI_JSON_FANOUT_LIMIT")
    _nothing_to_ask(store, serials=serials)

    assert store.staleness() is None


def test_a_project_whose_answer_was_not_written_is_named_after_the_next_good_write(tmp_path, live, monkeypatch):
    store = _pypi(tmp_path)
    _refresh(store, 1)
    with monkeypatch.context() as disk:
        _full(store, disk)
        _refresh(store, 2)
    assert _reason(store).startswith("write failed: ")

    _limit(monkeypatch, 1)
    assert _refresh(store, 3) == "a" and _reason(store) == "projects that failed: 2 (not written)"

    _limit(monkeypatch, 3)
    _refresh(store, 3)
    assert _projects(store) == {"a": "3", "b": "3", "c": "3"} and store.staleness() is None


def test_an_outage_leaves_its_projects_named_until_each_is_read(tmp_path, live, monkeypatch):
    store = _pypi(tmp_path)
    _refresh(store, 1)
    _refresh(store, 2, a=_timeout(), b=_timeout(), c=_timeout())
    assert _reason(store).startswith("every request in the batch failed (3)")

    _limit(monkeypatch, 1)
    assert _refresh(store, 2) == "a" and _reason(store) == "projects that failed: 2 (TimeoutError)"


def test_a_run_that_broke_off_leaves_what_had_failed_named(tmp_path, switched_on, monkeypatch):
    monkeypatch.setattr(PyPIJsonFanOutDataset, "PERSIST_EVERY", 1)
    store = _pypi(tmp_path)
    _refresh(store, 1)
    _refresh(store, 2, c=_refused_by_pypi(500))
    with pytest.raises(RuntimeError):
        _refresh(store, 3, b=RuntimeError("broke off"))
    assert _projects(store)["a"] == "3" and _reason(store) == "projects that failed: 1 (HTTP 500)"

    with pytest.raises(RuntimeError):
        _refresh(store, 4, a=_timeout(), b=RuntimeError("broke off"))
    assert _reason(store) == "projects that failed: 2 (TimeoutError)"

    _nothing_to_ask(store)
    assert _reason(store) == "projects that failed: 2 (TimeoutError)"


def test_a_run_that_broke_off_after_a_write_failed_gives_that_reason(tmp_path, switched_on, monkeypatch):
    monkeypatch.setattr(PyPIJsonFanOutDataset, "PERSIST_EVERY", 1)
    store = _pypi(tmp_path)
    _full(store, monkeypatch)

    with pytest.raises(RuntimeError):
        _refresh(store, 1, b=RuntimeError("broke off"))

    assert _reason(store).startswith("write failed: ")


def test_names_that_cannot_be_kept_are_still_in_the_runs_own_marker(tmp_path, switched_on, monkeypatch):
    def full(_target: Path, _write: Any) -> None:
        raise OSError("No space left on device")

    monkeypatch.setattr(PyPIJsonFanOutDataset, "PERSIST_EVERY", 1)
    monkeypatch.setattr(request_datasets, "atomic_write", full)
    store = _pypi(tmp_path)

    _refresh(store, 1, a=_timeout(), b=_refused_by_pypi(500))

    assert _reason(store) == "projects that failed: 2 (TimeoutError)"


@pytest.mark.parametrize("kept", ["no json", "[]", '{"b": "HTTP 500"}'])
def test_a_file_of_names_that_cannot_be_read_names_nobody(tmp_path, live, monkeypatch, kept):
    store = _pypi(tmp_path)
    _refresh(store, 1)
    _refresh(store, 2, b=_refused_by_pypi(500))
    (tmp_path / "pypi" / "failed.json").write_text(kept, encoding="utf-8")

    _limit(monkeypatch, 1)

    assert _refresh(store, 3) == "a" and store.staleness() is None


def test_no_marker_carries_an_exceptions_text(tmp_path, kind):
    store = _store(tmp_path, kind)
    store.load_many(PAIRS, fetcher=_fetcher(kind, _all("1") | {"own/b": _timeout()}))
    pypi = _pypi(tmp_path)
    _refresh(pypi, 1, b=_refused_by_pypi(500))

    for path in (store._staleness_path, pypi._staleness_path, tmp_path / "pypi" / "failed.json"):
        assert "secret" not in path.read_text(encoding="utf-8") and "host" not in path.read_text(encoding="utf-8")
