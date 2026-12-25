"""Story 35.3 (ATLAS-CAP-65): upstream versions and feedstock health come from GitHub.

Legacy's three GitHub reads -- Phase K's releases and tags, Phase N's feedstock health, Phase E.5's
archived listing -- through an injected fetcher (no network), and the three consumers that pick
their rows by ``kind``.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from pyforge.atlas.datasets.rate_limit import RateLimitedScheduler
from pyforge.atlas.datasets.refresh import RefreshRequest
from pyforge.atlas.datasets.request_datasets import GitHubRequestDataset, normalize_release_tag
from pyforge.atlas.pipelines.vcs_health.nodes import (
    detect_archived_feedstocks,
    fetch_live_health,
    track_upstream_versions,
)


def _dataset(tmp_path: Path, **kwargs: Any) -> GitHubRequestDataset:
    halve_min = kwargs.pop("halve_min", None)
    ds = GitHubRequestDataset(
        url="https://api.github.com/graphql",
        filepath=str(tmp_path / "store"),
        scheduler=RateLimitedScheduler(rps=1000.0, bucket_capacity=1000),
        sleep=kwargs.pop("sleep", lambda _s: None),
        **kwargs,
    )
    if halve_min is not None:
        ds.HALVE_MIN = halve_min  # the tests' batches are small; production halves above 12
    return ds


class _GitHub:
    """Answers each GraphQL body by what it asks for, as GitHub would."""

    def __init__(self, archived_pages: list[list[str]] | None = None) -> None:
        self.bodies: list[str] = []
        self.pages = archived_pages if archived_pages is not None else [["gone-feedstock", "not-a-feedstock-repo"]]

    def __call__(self, body: dict[str, Any]) -> dict[str, Any]:
        query = body["query"]
        self.bodies.append(query)
        if "organization" in query:
            page = 1 if "after:" in query else 0
            nodes = [{"name": n, "archivedAt": "2026-01-01T00:00:00Z"} for n in self.pages[page]]
            more = page + 1 < len(self.pages)
            listing = {"nodes": nodes, "pageInfo": {"hasNextPage": more, "endCursor": "c1" if more else None}}
            return {"data": {"organization": {"repositories": listing}}}
        if "releases" in query:
            return {
                "data": {
                    "r0": {"releases": {"nodes": []}, "refs": {"nodes": [{"name": "Release_1_6_15"}]}},  # tag only
                    "r1": {"releases": {"nodes": [{"tagName": "v3.0.44"}]}, "refs": {"nodes": [{"name": "v9"}]}},
                    "r2": None,
                    "r3": {"releases": {"nodes": []}, "refs": {"nodes": []}},
                    "rateLimit": {"cost": 1, "remaining": 4999},
                },
                "errors": [{"type": "NOT_FOUND", "path": ["r2"], "message": "Could not resolve to a Repository"}],
            }
        return {
            "data": {
                "r0": {
                    "pushedAt": "2026-10-17T00:00:00Z",
                    "isArchived": False,
                    "defaultBranchRef": {"target": {"statusCheckRollup": {"state": "SUCCESS"}}},
                    "issues": {"totalCount": 3},
                    "pullRequests": {"totalCount": 1},
                }
            }
        }


UPSTREAM = (
    ("a-pkg", "a", "a"),
    ("b-pkg", "b", "b"),
    ("b-extra", "b", "b"),  # two packages, one repo: one request, two rows
    ("gone-pkg", "c", "gone"),
    ("bare-pkg", "d", "bare"),
)


@pytest.mark.parametrize(
    ("tag", "version"),
    [
        ("v3.0.44", "3.0.44"),
        ("Release_1_6_15", "1_6_15"),
        ("rel-2.0", "2.0"),
        ("RELEASE-1", "1"),
        ("1.0", "1.0"),
        ("", None),
        (None, None),
        ("v", None),
    ],
)
def test_release_tags_normalize_as_legacy_does(tag, version):
    assert normalize_release_tag(tag) == version


def test_the_three_reads_land_as_rows_of_their_kind(tmp_path, monkeypatch):
    from pyforge.atlas.datasets import credentials as credential_switch

    monkeypatch.setattr(credential_switch, "live_vcs_universe", lambda: True)  # load() shows every kind
    github = _GitHub()
    ds = _dataset(tmp_path)

    frame = ds.fetch_github(UPSTREAM, ["feedy"], fetcher=github)

    kinds = frame.groupby("kind").size().to_dict()
    assert kinds == {"upstream": 5, "feedstock": 1, "archived": 1}
    up = frame[frame["kind"] == "upstream"].set_index("key")
    assert up.loc["a-pkg", "upstream_version"] == "1_6_15"  # no release: the latest tag
    assert up.loc["b-pkg", "upstream_version"] == "3.0.44" and up.loc["b-extra", "upstream_version"] == "3.0.44"
    assert up.loc["gone-pkg", "last_error"].startswith("NOT_FOUND")
    assert up.loc["bare-pkg", "last_error"] == "no tags"
    assert sum("releases" in b for b in github.bodies) == 1 and "rateLimit" in github.bodies[0]
    fs = frame[frame["kind"] == "feedstock"].iloc[0]
    assert (fs["repo"], fs["ci_status"], fs["open_issues"], fs["open_prs"]) == (
        "conda-forge/feedy-feedstock",
        "success",
        3,
        1,
    )
    arch = frame[frame["kind"] == "archived"].iloc[0]
    assert (arch["feedstock_name"], bool(arch["archived"])) == ("gone", True)  # a non-feedstock repo is ignored
    assert ds.staleness() is None and len(ds.load()) == 7


def test_the_archived_listing_follows_its_pages(tmp_path):
    github = _GitHub(archived_pages=[["one-feedstock"], ["two-feedstock"]])

    frame = _dataset(tmp_path).fetch_github((), [], fetcher=github)

    assert sorted(frame["feedstock_name"]) == ["one", "two"] and sum("organization" in b for b in github.bodies) == 2


def test_the_feedstock_batches_are_legacys_25(tmp_path):
    github = _GitHub(archived_pages=[[]])

    _dataset(tmp_path).fetch_github((), [f"f{i}" for i in range(26)], fetcher=github)

    assert sum('owner: "conda-forge"' in b for b in github.bodies) == 2


def test_a_rate_limit_that_names_its_wait_is_waited_and_retried(tmp_path, monkeypatch):
    from types import SimpleNamespace

    from kedro.io import DatasetError

    waits: list[float] = []
    calls = {"n": 0}

    def post(_body, _auth):  # noqa: ANN001, ANN202
        calls["n"] += 1
        if calls["n"] == 1:
            response = SimpleNamespace(status_code=403, headers={"Retry-After": "7"})
            raise DatasetError("Failed to send data", SimpleNamespace(response=response))
        return {"data": {"r0": {"releases": {"nodes": [{"tagName": "v1"}]}, "refs": {"nodes": []}}}}

    ds = _dataset(tmp_path, sleep=waits.append, max_retries=2)
    monkeypatch.setattr(ds, "_post", post)

    frame = ds.fetch_github((("p", "o", "r"),), [], auth=object())

    assert waits == [7.0] and frame.set_index("key").loc["p", "upstream_version"] == "1"


def test_a_store_written_before_this_story_keeps_its_rows(tmp_path, monkeypatch):
    from pyforge.atlas.datasets import credentials as credential_switch

    monkeypatch.setattr(credential_switch, "live_vcs_universe", lambda: True)  # load() shows every kind
    ds = _dataset(tmp_path)
    Path(ds._filepath).mkdir(parents=True)
    pd.DataFrame({"feedstock_name": ["x", "y"], "stars": [1, 2]}).to_parquet(ds._store_path, index=False)

    ds.fetch_github((), ["feedy"], fetcher=_GitHub(archived_pages=[[]]))

    kinds = ds.load().groupby("kind")["key"].apply(sorted).to_dict()
    assert kinds == {"feedstock": ["feedy"], "health": ["x", "y"]}  # never collapsed onto one empty key


def _store() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "kind": ["upstream", "feedstock", "archived", "health"],
            "key": ["pkg", "fs", "old", "repo"],
            "conda_name": ["pkg", None, None, None],
            "feedstock_name": [None, "fs", "old", "repo"],
            "upstream_version": ["1.0", None, None, None],
            "last_error": [None, None, None, None],
            "archived": [None, False, True, True],
            "last_commit": [None, "2026-10-17", None, "2020"],
            "open_issues": [None, 3, None, 9],
            "open_prs": [None, 1, None, None],
            "ci_status": [None, "SUCCESS", None, None],
            "stars": [None, None, None, 5],
        }
    )


def test_each_consumer_reads_its_own_kind():
    store = _store()

    assert detect_archived_feedstocks(store)["feedstock_name"].tolist() == ["old"]  # not the health row's repo
    up = track_upstream_versions(store, pd.DataFrame(), pd.DataFrame())
    assert up[["conda_name", "host", "upstream_version"]].values.tolist() == [["pkg", "github", "1.0"]]
    health = fetch_live_health(store)
    assert health[["feedstock_name", "open_prs", "ci_status"]].values.tolist() == [["fs", 1, "SUCCESS"]]


def test_a_store_without_kinds_reads_as_before():
    store = _store().drop(columns=["kind", "key"])

    assert set(detect_archived_feedstocks(store)["feedstock_name"]) == {"old", "repo"}
    assert list(fetch_live_health(store).columns) == ["feedstock_name", "stars", "last_commit", "open_issues"]


def _timed_out(status: int = 502) -> Exception:
    from types import SimpleNamespace

    from kedro.io import DatasetError

    return DatasetError(
        "Failed to send data", SimpleNamespace(response=SimpleNamespace(status_code=status, headers={}))
    )


_NO_ARCHIVED = {"data": {"organization": {"repositories": {"nodes": [], "pageInfo": {"hasNextPage": False}}}}}


def _upstream_only(fetch):  # noqa: ANN001, ANN202
    """``fetch`` for the upstream batches; Phase E.5's archived listing answers empty."""

    def answer(body: dict[str, Any]) -> dict[str, Any]:
        return _NO_ARCHIVED if "organization" in body["query"] else fetch(body)

    return answer


def _answer_each(body: dict[str, Any]) -> dict[str, Any]:
    """Every repository a body names, at version ``v1.<n>`` where n is its alias."""
    n = body["query"].count("repository(")
    return {
        "data": {f"r{i}": {"releases": {"nodes": [{"tagName": f"v1.{i}"}]}, "refs": {"nodes": []}} for i in range(n)}
    }


@pytest.mark.parametrize("status", [502, 504])
def test_a_batch_github_cannot_answer_in_time_is_halved(tmp_path, status):
    sizes: list[int] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        n = body["query"].count("repository(")
        sizes.append(n)
        if n > 2:
            raise _timed_out(status)
        return _answer_each(body)

    upstream = tuple((f"p{i}", "o", f"r{i}") for i in range(5))
    frame = _dataset(tmp_path, max_retries=0, halve_min=1).fetch_github(upstream, [], fetcher=_upstream_only(fetch))

    got = frame.set_index("key")["upstream_version"].to_dict()
    # 5 -> 2 + 3 -> 2 + (1 + 2): each repository keeps its own row, renumbered back into the batch
    assert got == {"p0": "1.0", "p1": "1.1", "p2": "1.0", "p3": "1.0", "p4": "1.1"}
    assert sizes == [5, 2, 3, 1, 2]


def test_a_half_that_still_fails_names_the_failure_on_its_rows(tmp_path):
    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if 'name: "r0"' in body["query"]:
            raise _timed_out()
        return _answer_each(body)

    upstream = (("p0", "o", "r0"), ("p1", "o", "r1"))
    frame = (
        _dataset(tmp_path, max_retries=0, halve_min=1)
        .fetch_github(upstream, [], fetcher=_upstream_only(fetch))
        .set_index("key")
    )

    assert frame.loc["p0", "last_error"] == "HTTP 502" and frame.loc["p0", "upstream_version"] is None
    assert frame.loc["p1", "upstream_version"] == "1.0"


def test_a_batch_that_fails_otherwise_is_not_halved(tmp_path):
    sizes: list[int] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        sizes.append(body["query"].count("repository("))
        raise _timed_out(500)

    _dataset(tmp_path, max_retries=0).fetch_github(
        tuple((f"p{i}", "o", f"r{i}") for i in range(4)), [], fetcher=_upstream_only(fetch)
    )

    assert sizes == [4]


def test_the_graphql_post_stops_waiting_after_a_minute(tmp_path, monkeypatch):
    from pyforge.atlas.datasets import request_datasets as R

    seen: dict[str, Any] = {}

    class _Recording:
        def __init__(self, **kwargs: Any) -> None:
            seen.update(kwargs)

        def save(self, _body: Any) -> None:
            pass

        def get_last_response(self) -> dict[str, Any]:
            return {"data": {}}

    monkeypatch.setattr(R, "APIDataset", _Recording)
    _dataset(tmp_path)._post({"query": "{}"}, auth=object())  # type: ignore[arg-type]

    assert seen["save_args"] == {"timeout": GitHubRequestDataset.GRAPHQL_TIMEOUT_SECONDS} == {"timeout": 60}


def _feedstock_answer(body: dict[str, Any]) -> dict[str, Any]:
    n = body["query"].count("repository(")
    node = {"pushedAt": "t", "isArchived": False, "issues": {"totalCount": 0}, "pullRequests": {"totalCount": 0}}
    return {"data": {f"r{i}": node for i in range(n)}}


def test_phase_n_runs_four_batches_side_by_side_and_keeps_their_order(tmp_path):
    import threading
    import time as _time

    lock, live, peak = threading.Lock(), [0], [0]

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if "organization" in body["query"]:
            return _NO_ARCHIVED
        with lock:
            live[0] += 1
            peak[0] = max(peak[0], live[0])
        _time.sleep(0.02)
        with lock:
            live[0] -= 1
        return _feedstock_answer(body)

    feedstocks = [f"fs{i:03d}" for i in range(200)]  # 8 batches of 25
    frame = _dataset(tmp_path).fetch_github((), feedstocks[::-1], fetcher=fetch)

    assert frame["key"].tolist() == feedstocks and frame["last_error"].isna().all()
    assert 2 <= peak[0] <= GitHubRequestDataset.FEEDSTOCK_CONCURRENCY == 4


def test_each_failed_batch_names_its_own_failure(tmp_path):
    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        query = body["query"]
        if "organization" in query:
            return _NO_ARCHIVED
        if '"fs000-feedstock"' in query:
            raise _timed_out(500)
        if '"fs025-feedstock"' in query:
            raise _timed_out(503)
        return _feedstock_answer(body)

    feedstocks = [f"fs{i:03d}" for i in range(75)]
    frame = _dataset(tmp_path, max_retries=0).fetch_github((), feedstocks, fetcher=fetch).set_index("key")

    assert frame.loc["fs000", "last_error"] == "HTTP 500" and frame.loc["fs024", "last_error"] == "HTTP 500"
    assert frame.loc["fs025", "last_error"] == "HTTP 503" and frame.loc["fs050", "last_error"] is None


def test_a_refusal_stops_the_feedstock_batches_not_yet_sent(tmp_path):
    sent: list[str] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        query = body["query"]
        sent.append(query)
        if "organization" in query:
            return _NO_ARCHIVED
        raise _timed_out(401)

    feedstocks = [f"fs{i:03d}" for i in range(25 * 40)]
    frame = _dataset(tmp_path, max_retries=0).fetch_github((), feedstocks, fetcher=fetch)

    assert len(sent) <= GitHubRequestDataset.FEEDSTOCK_CONCURRENCY  # at most the batches already in flight
    assert set(frame["last_error"]) == {"HTTP 401"}


def test_a_batch_halved_and_answered_leaves_no_marker(tmp_path):
    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if body["query"].count("repository(") > 2:
            raise _timed_out(502)
        return _answer_each(body)

    ds = _dataset(tmp_path, max_retries=0, halve_min=1)
    ds.fetch_github(tuple((f"p{i}", "o", f"r{i}") for i in range(4)), [], fetcher=_upstream_only(fetch))

    assert ds.staleness() is None


def test_repositories_that_still_fail_are_counted_in_the_marker(tmp_path):
    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if 'name: "r0"' in body["query"]:
            raise _timed_out(500)
        return _answer_each(body)

    ds = _dataset(tmp_path, max_retries=0)
    ds.UPSTREAM_BATCH = 1  # one repository a batch: r0's fails, r1's is answered

    ds.fetch_github((("p0", "o", "r0"), ("p1", "o", "r1")), [], fetcher=_upstream_only(fetch))

    assert ds.staleness().reason == "repositories that failed: 1 (HTTP 500) -- they keep last-good"


def _watch_requests(ds: GitHubRequestDataset, monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """The fetches ``save`` starts, by name, whichever way the flag points. None of them runs."""
    asked: list[str] = []
    monkeypatch.setattr(ds, "fetch_github", lambda *a, **k: asked.append("fetch_github"))
    monkeypatch.setattr(ds, "fetch_repo_health", lambda *a, **k: asked.append("fetch_repo_health"))
    return asked


def test_a_run_inside_the_cadence_keeps_the_marker_of_a_partly_failed_refresh(tmp_path, monkeypatch):
    """Story 35.6: a partly failed refresh rewrites the store, so the store looks young; only its marker says that
    some rows were not read. The next run is not due, and must not delete that marker unasked (AD-13)."""

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if 'name: "r0"' in body["query"]:
            raise _timed_out(500)
        return _answer_each(body)

    week = 604800
    ds = _dataset(tmp_path, max_retries=0)
    ds.UPSTREAM_BATCH = 1
    ds.fetch_github((("p0", "o", "r0"), ("p1", "o", "r1")), [], fetcher=_upstream_only(fetch))
    before = ds.staleness()
    assert before is not None and before.stale and not ds._refresh_due(week)  # young by age, stale by its marker

    asked = _watch_requests(ds, monkeypatch)
    ds.save(RefreshRequest(store="vcs_github_api_raw", cadence_seconds=week))

    assert ds.staleness() == before, "a run that asked nothing deleted the marker of the rows never read"
    assert asked == []  # not due: nothing is asked


def test_a_clean_store_inside_its_cadence_stays_unmarked_and_asks_nothing(tmp_path, monkeypatch):
    ds = _dataset(tmp_path)
    ds.fetch_github((("p1", "o", "r1"),), [], fetcher=_upstream_only(_answer_each))
    assert ds.staleness() is None

    asked = _watch_requests(ds, monkeypatch)
    ds.save(RefreshRequest(store="vcs_github_api_raw", cadence_seconds=604800))

    assert ds.staleness() is None and asked == []


# -- review round 1 ------------------------------------------------------------------------------


def _seed(ds: GitHubRequestDataset, rows: list[dict[str, Any]]) -> None:
    Path(ds._filepath).mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_parquet(ds._store_path, index=False)


def _stored(ds: GitHubRequestDataset) -> pd.DataFrame:
    return pd.read_parquet(ds._store_path).set_index(["kind", "key"])


_GOOD_FS = {"kind": "feedstock", "feedstock_name": "fs000", "open_prs": 7.0, "ci_status": "success", "last_error": None}


def test_a_feedstock_the_run_could_not_read_keeps_its_last_good_values(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    _seed(ds, [{**_GOOD_FS, "key": "fs000"}])

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if "organization" in body["query"]:
            return _NO_ARCHIVED
        if '"fs000-feedstock"' in body["query"]:
            raise _timed_out(500)
        return _feedstock_answer(body)

    ds.fetch_github((), [f"fs{i:03d}" for i in range(50)], fetcher=fetch)  # two batches: the first fails

    row = _stored(ds).loc[("feedstock", "fs000")]
    assert (row["open_prs"], row["ci_status"], row["last_error"]) == (7.0, "success", "HTTP 500")
    assert "repositories that failed: 25 (HTTP 500)" in ds.staleness().reason


def test_a_refusal_writes_no_row_for_what_it_never_asked(tmp_path):
    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        query = body["query"]
        if "releases" in query:
            return _answer_each(body)
        if "organization" in query:
            return _NO_ARCHIVED
        raise _timed_out(401)

    ds = _dataset(tmp_path, max_retries=0)
    ds.FEEDSTOCK_CONCURRENCY = 1  # one batch at a time: the refused one, then one never sent
    _seed(ds, [{**_GOOD_FS, "key": f"fs{i:03d}", "feedstock_name": f"fs{i:03d}"} for i in range(50)])
    ds.fetch_github((("p", "o", "r"),), [f"fs{i:03d}" for i in range(50)], fetcher=fetch)

    stored = _stored(ds)
    assert set(stored.xs("feedstock")["open_prs"]) == {7.0}  # every last-good value kept
    assert stored.loc[("feedstock", "fs000"), "last_error"] == "HTTP 401"  # the refused batch: its error
    assert stored.loc[("feedstock", "fs025"), "last_error"] is None  # never asked: untouched
    assert (
        stored.loc[("upstream", "p"), "upstream_version"] == "1.0" and "stopped after HTTP 401" in ds.staleness().reason
    )


def test_the_archived_listing_alone_is_no_success(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    _seed(ds, [{**_GOOD_FS, "key": "fs000"}])

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if "organization" in body["query"]:
            return {"data": {"organization": {"repositories": {"nodes": [{"name": "x-feedstock"}], "pageInfo": {}}}}}
        raise _timed_out(500)

    ds.fetch_github((("p", "o", "r"),), ["fs000"], fetcher=fetch)

    assert _stored(ds).loc[("feedstock", "fs000"), "open_prs"] == 7.0 and len(_stored(ds)) == 1
    assert ds.staleness().reason.startswith("no GitHub repository could be read (HTTP 500)")


def test_with_the_flag_off_the_store_reads_as_before_this_story(tmp_path, monkeypatch):
    from pyforge.atlas.datasets import credentials as credential_switch

    ds = _dataset(tmp_path)
    _seed(
        ds,
        [
            {"kind": "health", "key": "h", "feedstock_name": "h", "stars": 3.0},
            {**_GOOD_FS, "key": "fs000"},
            {"kind": "upstream", "key": "p", "conda_name": "p", "upstream_version": "1.0"},
        ],
    )

    off = ds.load()
    monkeypatch.setattr(credential_switch, "live_vcs_universe", lambda: True)
    on = ds.load()

    assert off["kind"].tolist() == ["health"]
    assert sorted(on["kind"]) == ["feedstock", "health", "upstream"]
    assert fetch_live_health(off)["feedstock_name"].tolist() == ["h"]


def test_halving_stops_at_a_dozen_repositories(tmp_path):
    sizes: list[int] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        sizes.append(body["query"].count("repository("))
        raise _timed_out(502)

    upstream = tuple((f"p{i:03d}", "o", f"r{i:03d}") for i in range(100))
    _dataset(tmp_path, max_retries=0).fetch_github(upstream, [], fetcher=_upstream_only(fetch))

    assert min(sizes) == 6 and len(sizes) == 23  # 100, 50x2, 25x4, 12/13x8, then each 13 as 6/7


def test_ten_batches_failing_whole_in_a_row_stop_the_run(tmp_path):
    sent: list[str] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        sent.append(body["query"])
        raise _timed_out(500)

    ds = _dataset(tmp_path, max_retries=0)
    ds.UPSTREAM_BATCH = 1
    ds.fetch_github(tuple((f"p{i}", "o", f"r{i}") for i in range(15)), [], fetcher=_upstream_only(fetch))

    assert len(sent) == 10 and "10 batches failed in a row (HTTP 500)" in ds.staleness().reason


def test_a_refusal_in_one_thread_stops_a_retry_in_another(tmp_path):
    import threading
    import time as _time

    refused, started = threading.Event(), threading.Event()
    calls: dict[str, int] = {}

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        query = body["query"]
        if "organization" in query:
            return _NO_ARCHIVED
        first = query.split('name: "', 1)[1].split('"', 1)[0]
        calls[first] = calls.get(first, 0) + 1
        if first == "fs000-feedstock":
            started.wait(1)  # the other batch is in flight before this one is refused
            refused.set()
            raise _timed_out(401)
        started.set()
        refused.wait(1)
        _time.sleep(0.05)  # the refusal is recorded before this batch retries
        raise _timed_out(502)

    ds = _dataset(tmp_path, max_retries=3, halve_min=100)
    ds.fetch_github((), [f"fs{i:03d}" for i in range(50)], fetcher=fetch)

    assert calls["fs025-feedstock"] == 1  # never sent again after the other thread's 401


def test_a_rate_limited_answer_stops_the_run(tmp_path):
    sent: list[str] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        sent.append(body["query"])
        return {"errors": [{"type": "RATE_LIMITED", "message": "API rate limit exceeded"}]}

    ds = _dataset(tmp_path, max_retries=0)
    ds.UPSTREAM_BATCH = 1
    ds.fetch_github(tuple((f"p{i}", "o", f"r{i}") for i in range(5)), [], fetcher=fetch)

    assert len(sent) == 1 and "RATE_LIMITED" in ds.staleness().reason


def test_a_failed_archived_page_is_in_the_marker(tmp_path):
    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if "organization" in body["query"]:
            raise _timed_out(500)
        return _answer_each(body)

    ds = _dataset(tmp_path, max_retries=0)
    ds.fetch_github((("p", "o", "r"),), [], fetcher=fetch)

    assert ds.staleness().reason == "archived listing stopped at page 1: HTTP 500"


def test_the_queries_ask_what_legacy_asks():
    ds = GitHubRequestDataset(url="https://api.github.com/graphql", filepath="/tmp/unused")
    k = ds.build_upstream_query([("o", "r")])["query"]
    n = ds.build_feedstock_query(["fs"])["query"]
    e = ds.build_archived_query(None)["query"]

    assert "releases(first: 1, orderBy: {field: CREATED_AT, direction: DESC}) { nodes { tagName } }" in k
    assert 'refs(refPrefix: "refs/tags/", first: 1, orderBy: {field: TAG_COMMIT_DATE, direction: DESC})' in k
    assert (
        "pushedAt isArchived defaultBranchRef { target { ... on Commit { statusCheckRollup { state } } } } "
        "issues(states: OPEN) { totalCount } pullRequests(states: OPEN) { totalCount }"
    ) in n
    assert 'organization(login: "conda-forge")' in e and "repositories(first: 100, isArchived: true" in e


def test_a_retry_is_logged_by_its_status_never_its_text(tmp_path, caplog):
    import logging
    from types import SimpleNamespace

    caplog.set_level(logging.INFO, logger="pyforge.atlas.datasets.request_datasets")

    from kedro.io import DatasetError

    answers = iter(
        [DatasetError("SECRET-TEXT", SimpleNamespace(response=SimpleNamespace(status_code=502, headers={}))), None]
    )

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if "organization" in body["query"]:
            return _NO_ARCHIVED
        exc = next(answers)
        if exc is not None:
            raise exc
        return _answer_each(body)

    _dataset(tmp_path, max_retries=1).fetch_github((("p", "o", "r"),), [], fetcher=fetch)

    assert "HTTP 502, retry 1/1" in caplog.text and "SECRET-TEXT" not in caplog.text


def test_a_read_timeout_is_halved_too(tmp_path):
    import requests
    from kedro.io import DatasetError

    sizes: list[int] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        n = body["query"].count("repository(")
        sizes.append(n)
        if n > 2:
            try:
                raise requests.exceptions.ReadTimeout("slow")
            except requests.exceptions.ReadTimeout as cause:
                raise DatasetError("Failed to connect to the remote server") from cause
        return _answer_each(body)

    _dataset(tmp_path, max_retries=0, halve_min=1).fetch_github(
        tuple((f"p{i}", "o", f"r{i}") for i in range(4)), [], fetcher=_upstream_only(fetch)
    )

    assert sizes == [4, 2, 2]


def test_a_feedstock_github_could_not_resolve_names_its_error(tmp_path):
    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if "organization" in body["query"]:
            return _NO_ARCHIVED
        answer = _feedstock_answer(body)
        answer["data"]["r1"] = None
        answer["errors"] = [{"type": "NOT_FOUND", "path": ["r1"], "message": "Could not resolve"}]
        return answer

    frame = _dataset(tmp_path).fetch_github((), ["a", "b"], fetcher=fetch).set_index("key")

    assert frame.loc["b", "last_error"] == "NOT_FOUND: Could not resolve" and frame.loc["a", "last_error"] is None


def test_the_live_health_keeps_one_row_per_feedstock_with_its_error():
    store = pd.DataFrame(
        [
            {"kind": "feedstock", "key": "a", "feedstock_name": "a", "open_prs": 1, "last_error": None},
            {"kind": "feedstock", "key": "a", "feedstock_name": "a", "open_prs": 2, "last_error": None},
            {"kind": "feedstock", "key": "b", "feedstock_name": "b", "open_prs": None, "last_error": "HTTP 500"},
        ]
    )

    out = fetch_live_health(store)

    assert out["feedstock_name"].tolist() == ["a", "b"] and out["last_error"].tolist()[1] == "HTTP 500"


def test_a_repo_named_in_two_cases_is_asked_once(tmp_path):
    asked: list[int] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        asked.append(body["query"].count("repository("))
        return _answer_each(body)

    frame = _dataset(tmp_path).fetch_github(
        (("a", "Owner", "Repo"), ("b", "owner", "repo")), [], fetcher=_upstream_only(fetch)
    )

    assert asked == [1] and frame.set_index("key").loc[["a", "b"], "upstream_version"].tolist() == ["1.0", "1.0"]


# -- review round 2 ------------------------------------------------------------------------------


def _rate_limited(status: int, retry_after: str) -> Exception:
    from types import SimpleNamespace

    from kedro.io import DatasetError

    response = SimpleNamespace(status_code=status, headers={"Retry-After": retry_after})
    return DatasetError("Failed to send data", SimpleNamespace(response=response))


def test_with_nothing_asked_the_archived_listing_writes_nothing(tmp_path):
    ds = _dataset(tmp_path)
    _seed(ds, [{**_GOOD_FS, "key": "fs000"}])

    frame = ds.fetch_github((), [], fetcher=_GitHub())

    assert frame["kind"].tolist() == ["archived"] and len(_stored(ds)) == 1  # read, never written
    assert ds.staleness().reason.startswith("nothing fetched (no Phase K or N repository was asked)")


@pytest.mark.parametrize(("error", "kept"), [("SERVICE_UNAVAILABLE", True), ("NOT_FOUND", False)])
def test_an_error_on_one_feedstocks_alias_keeps_its_last_good_unless_it_is_gone(tmp_path, error, kept):
    ds = _dataset(tmp_path, max_retries=0)
    _seed(ds, [{**_GOOD_FS, "key": "fs000"}])

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if "organization" in body["query"]:
            return _NO_ARCHIVED
        answer = _feedstock_answer(body)
        answer["data"]["r0"] = None
        answer["errors"] = [{"type": error, "path": ["r0"], "message": "x"}]
        return answer

    ds.fetch_github((), ["fs000", "fs001"], fetcher=fetch)

    row = _stored(ds).loc[("feedstock", "fs000")]
    assert str(row["last_error"]).startswith(error) and bool(row["open_prs"] == 7.0) is kept


def test_a_batch_sent_and_then_stopped_keeps_the_failure_it_met(tmp_path):
    from pyforge.atlas.datasets import request_datasets as R

    answers = iter([True, True, False])  # before and after the token, then a stop before the retry

    def fetch(_body: dict[str, Any]) -> dict[str, Any]:
        raise _timed_out(502)

    _payload, exc = _dataset(tmp_path, max_retries=3)._fetch_batch_with_retry(
        [("o", "r")], fetcher=fetch, before_attempt=lambda: next(answers)
    )

    assert not isinstance(exc, R._Stopped) and R._http_status(exc) == 502


def test_a_stop_while_waiting_for_a_token_sends_nothing(tmp_path):
    from pyforge.atlas.datasets import request_datasets as R

    sent: list[dict[str, Any]] = []
    answers = iter([True, False])  # the stop lands while this thread holds the token

    _payload, exc = _dataset(tmp_path)._fetch_batch_with_retry(
        [("o", "r")], fetcher=sent.append, before_attempt=lambda: next(answers)
    )

    assert sent == [] and isinstance(exc, R._Stopped)


def test_a_half_the_stop_left_unsent_carries_the_failure_of_its_batch(tmp_path):
    sizes: list[int] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        query = body["query"]
        if "organization" in query:
            return _NO_ARCHIVED
        if "releases" in query:
            return _answer_each(body)
        sizes.append(query.count("repository("))
        raise _timed_out(502 if sizes[-1] == 4 else 401)  # the batch times out; its first half is refused

    ds = _dataset(tmp_path, max_retries=0, halve_min=1)
    _seed(ds, [{**_GOOD_FS, "key": f"fs00{i}", "feedstock_name": f"fs00{i}"} for i in range(4)])
    ds.fetch_github((("p", "o", "r"),), [f"fs00{i}" for i in range(4)], fetcher=fetch)

    stored = _stored(ds)
    assert sizes == [4, 2]  # the second half is never sent
    assert stored.loc[("feedstock", "fs000"), "last_error"] == "HTTP 401"
    assert stored.loc[("feedstock", "fs002"), "last_error"] == "HTTP 502"  # asked, in the batch that failed
    assert stored.loc[("feedstock", "fs002"), "open_prs"] == 7.0


def test_a_wait_one_batch_is_told_pauses_every_other(tmp_path, monkeypatch):
    import threading

    told, started = threading.Event(), threading.Event()
    waited: set[str] = set()  # the worker threads that waited out the 30 s
    calls: dict[str, int] = {}

    def sleep(seconds: float) -> None:
        if round(seconds) == 30:
            if threading.current_thread() is not threading.main_thread():
                waited.add(threading.current_thread().name)
            told.set()

    def post(body: dict[str, Any], _auth: object) -> dict[str, Any]:
        query = body["query"]
        if "organization" in query:
            return _NO_ARCHIVED
        first = query.split('name: "', 1)[1].split('"', 1)[0]
        calls[first] = calls.get(first, 0) + 1
        if first == "fs000-feedstock" and calls[first] == 1:
            started.wait(2)  # the other batch is in flight in its own thread
            raise _rate_limited(429, "30")
        if first == "fs025-feedstock" and calls[first] == 1:
            started.set()
            told.wait(2)  # the first batch has been told to wait 30 s
            raise _timed_out(502)  # so this one's retry waits the rest of those 30 s too
        return _feedstock_answer(body)

    ds = _dataset(tmp_path, sleep=sleep, max_retries=2, halve_min=100)
    monkeypatch.setattr(ds, "_post", post)
    ds.fetch_github((), [f"fs{i:03d}" for i in range(50)], auth=object())

    # the batch told to wait, and the other batch before its retry (the main thread waits too, before Phase E.5)
    assert len(waited) == 2


def test_a_batch_answered_between_failures_resets_the_breaker(tmp_path):
    sent: list[str] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        sent.append(body["query"])
        if len(sent) == 9:
            return _answer_each(body)
        raise _timed_out(500)

    ds = _dataset(tmp_path, max_retries=0)
    ds.UPSTREAM_BATCH = 1
    ds.fetch_github(tuple((f"p{i}", "o", f"r{i}") for i in range(15)), [], fetcher=_upstream_only(fetch))

    assert len(sent) == 15 and "in a row" not in ds.staleness().reason


def test_with_the_flag_off_a_store_from_before_this_story_reads_whole(tmp_path):
    ds = _dataset(tmp_path)
    _seed(ds, [{"feedstock_name": "a", "stars": 1.0}, {"feedstock_name": "b", "stars": 2.0}])  # no kind column

    assert ds.load()["feedstock_name"].tolist() == ["a", "b"]


def test_a_retry_after_is_honoured_only_on_403_and_429(tmp_path, monkeypatch):
    waits: list[float] = []
    calls = {"n": 0}

    def post(_body: dict[str, Any], _auth: object) -> dict[str, Any]:
        calls["n"] += 1
        if calls["n"] == 1:
            raise _rate_limited(502, "7")
        return {"data": {"r0": {"releases": {"nodes": [{"tagName": "v1"}]}, "refs": {"nodes": []}}}}

    ds = _dataset(tmp_path, sleep=waits.append, max_retries=2)
    monkeypatch.setattr(ds, "_post", post)
    ds.fetch_github((("p", "o", "r"),), [], auth=object())

    assert 7.0 not in waits and len(waits) == 1  # the backoff, not the header


def test_the_marker_names_the_first_failure(tmp_path):
    statuses = iter([500, 503])

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        status = next(statuses, None)
        if status is None:
            return _answer_each(body)
        raise _timed_out(status)

    ds = _dataset(tmp_path, max_retries=0)
    ds.UPSTREAM_BATCH = 1
    ds.fetch_github(tuple((f"p{i}", "o", f"r{i}") for i in range(3)), [], fetcher=_upstream_only(fetch))

    assert "repositories that failed: 2 (HTTP 500)" in ds.staleness().reason


def test_each_phase_logs_its_progress(tmp_path, caplog):
    import logging

    caplog.set_level(logging.INFO, logger="pyforge.atlas.datasets.request_datasets")

    _dataset(tmp_path).fetch_github(UPSTREAM, ["feedy"], fetcher=_GitHub())

    assert "GitHub upstream versions: batch 1 of 1" in caplog.text
    assert "GitHub feedstock health: batch 1 of 1" in caplog.text


def test_a_batch_that_times_out_after_a_stop_is_not_halved(tmp_path):
    import threading
    import time as _time

    refused, started = threading.Event(), threading.Event()
    sizes: list[int] = []

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        query = body["query"]
        if "organization" in query:
            return _NO_ARCHIVED
        sizes.append(query.count("repository("))
        if '"fs000-feedstock"' in query:
            started.wait(1)
            refused.set()
            raise _timed_out(401)
        started.set()
        refused.wait(1)
        _time.sleep(0.05)  # the refusal is recorded before this batch answers
        raise _timed_out(502)  # timed out, but the run has stopped: never split

    ds = _dataset(tmp_path, max_retries=0, halve_min=1)
    ds.fetch_github((), [f"fs{i:03d}" for i in range(50)], fetcher=fetch)

    assert sorted(sizes) == [25, 25]


# -- review round 3 ------------------------------------------------------------------------------


def test_the_first_refusal_names_the_run_whatever_a_caught_batch_met(tmp_path, monkeypatch):
    import threading
    import time as _time

    started, refused = threading.Event(), threading.Event()
    calls: dict[str, int] = {}

    def sleep(seconds: float) -> None:
        if round(seconds) == 30:  # the 403's wait: the other thread's 401 lands meanwhile
            refused.wait(2)
            _time.sleep(0.05)

    def post(body: dict[str, Any], _auth: object) -> dict[str, Any]:
        query = body["query"]
        if "organization" in query:
            return _NO_ARCHIVED
        first = query.split('name: "', 1)[1].split('"', 1)[0]
        calls[first] = calls.get(first, 0) + 1
        if first == "fs000-feedstock":
            started.wait(2)
            raise _rate_limited(403, "30")
        started.set()
        refused.set()
        raise _timed_out(401)

    ds = _dataset(tmp_path, sleep=sleep, max_retries=2, halve_min=100)
    monkeypatch.setattr(ds, "_post", post)
    ds.fetch_github((), [f"fs{i:03d}" for i in range(50)], auth=object())

    assert ds.staleness().reason == "no GitHub repository could be read (HTTP 401) -- keeping last-good"
    assert calls["fs000-feedstock"] == 1  # the 403's retry is never sent after the refusal


def test_an_error_on_one_alias_alone_names_itself_in_the_marker(tmp_path):
    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if "organization" in body["query"]:
            return _NO_ARCHIVED
        answer = _feedstock_answer(body)
        answer["data"]["r0"] = None
        answer["errors"] = [{"type": "SERVICE_UNAVAILABLE", "path": ["r0"], "message": "x"}]
        return answer

    ds = _dataset(tmp_path, max_retries=0)
    ds.fetch_github((), ["fs000", "fs001"], fetcher=fetch)

    assert "repositories that failed: 1 (SERVICE_UNAVAILABLE: x)" in ds.staleness().reason


def test_with_nothing_asked_a_failed_archived_listing_is_named(tmp_path):
    def fetch(_body: dict[str, Any]) -> dict[str, Any]:
        raise _timed_out(500)

    ds = _dataset(tmp_path, max_retries=0)
    ds.fetch_github((), [], fetcher=fetch)

    reason = ds.staleness().reason
    assert "no Phase K or N repository was asked" in reason and "archived listing stopped at page 1: HTTP 500" in reason


def test_an_answer_with_no_data_is_its_rows_error_and_keeps_last_good(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    _seed(ds, [{**_GOOD_FS, "key": "fs000"}])

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        query = body["query"]
        if "organization" in query:
            return _NO_ARCHIVED
        if "releases" in query:
            return _answer_each(body)
        return {"errors": [{"message": "Something went wrong"}]}  # GitHub's answer when a query times out inside

    ds.fetch_github((("p", "o", "r"),), ["fs000"], fetcher=fetch)

    row = _stored(ds).loc[("feedstock", "fs000")]
    assert row["open_prs"] == 7.0 and str(row["last_error"]).startswith("GraphQL error:")


def test_a_stop_while_a_retry_waits_for_its_token_keeps_the_failure_met(tmp_path):
    from pyforge.atlas.datasets import request_datasets as R

    answers = iter([True, True, True, False])  # first try sent and failed; the stop lands during the retry's token

    def fetch(_body: dict[str, Any]) -> dict[str, Any]:
        raise _timed_out(502)

    _payload, exc = _dataset(tmp_path, max_retries=3)._fetch_batch_with_retry(
        [("o", "r")], fetcher=fetch, before_attempt=lambda: next(answers)
    )

    assert not isinstance(exc, R._Stopped) and R._http_status(exc) == 502


def test_a_repository_missing_from_the_answer_clears_its_values(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    _seed(ds, [{**_GOOD_FS, "key": "fs000"}])

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if "organization" in body["query"]:
            return _NO_ARCHIVED
        answer = _feedstock_answer(body)
        del answer["data"]["r0"]  # no node, no error: GitHub no longer knows it
        return answer

    ds.fetch_github((), ["fs000", "fs001"], fetcher=fetch)

    row = _stored(ds).loc[("feedstock", "fs000")]
    assert row["last_error"] == "repository not found in response" and pd.isna(row["open_prs"])


# -- Story 10.9: a repository GitHub refuses keeps its last-good values and marks the store ----------


_REFUSED = {"type": "FORBIDDEN", "path": ["r1"], "message": "SAML"}
_REFUSED_FIELDS = {"releases": None, "refs": None}
_ONLY_TAGS = {"releases": None, "refs": {"nodes": [{"name": "3.0.0rc1"}]}}
_TWO = (("p0", "o", "r0"), ("p1", "o", "r1"))


@pytest.mark.parametrize(
    ("node", "error", "version", "marked"),
    [
        (None, _REFUSED, "1.1", True),
        (_REFUSED_FIELDS, {**_REFUSED, "path": ["r1", "releases"]}, "1.1", True),
        (_ONLY_TAGS, {**_REFUSED, "path": ["r1", "releases"]}, "1.1", True),
        (None, {"type": "FORBIDDEN", "message": "SAML"}, "1.1", True),
        (None, {**_REFUSED, "type": "NOT_FOUND"}, None, False),
        ({"releases": {"nodes": []}, "refs": {"nodes": []}}, None, None, False),
    ],
    ids=["refused", "its-fields-refused", "releases-refused", "an-error-that-names-none", "gone", "no-tags"],
)
def test_an_upstream_repository_github_refuses_keeps_its_version_and_marks_the_store(
    tmp_path, node, error, version, marked
):
    ds = _dataset(tmp_path, max_retries=0)
    ds.fetch_github(_TWO, [], fetcher=_upstream_only(_answer_each))

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        answer = _answer_each(body)
        answer["data"]["r1"] = node
        return {**answer, "errors": [error] if error else []}

    ds.fetch_github(_TWO, [], fetcher=_upstream_only(fetch))

    row, marker = _stored(ds).loc[("upstream", "p1")], ds.staleness()
    assert (row["upstream_version"] if pd.notna(row["upstream_version"]) else None) == version
    assert row["last_error"] == (f"{error['type']}: SAML" if error else "no tags")
    expected = "repositories that failed: 1 (FORBIDDEN: SAML) -- they keep last-good" if marked else None
    assert (marker and marker.reason) == expected


def _refusing(*aliases: str, answer=_answer_each, **error: Any):
    """GitHub's answer with ``aliases`` refused inside it."""

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        good = answer(body)
        good["data"].update(dict.fromkeys(aliases))
        return {**good, "errors": [{**_REFUSED, **error, "path": [alias]} for alias in aliases]}

    return fetch


def test_a_release_that_was_read_stands_when_only_the_tags_were_refused(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        answer = _answer_each(body)
        answer["data"]["r1"] = {"releases": {"nodes": [{"tagName": "v9"}]}, "refs": None}
        return {**answer, "errors": [{**_REFUSED, "path": ["r1", "refs"]}]}

    ds.fetch_github(_TWO, [], fetcher=_upstream_only(fetch))

    row = _stored(ds).loc[("upstream", "p1")]
    assert row["upstream_version"] == "9" and pd.isna(row["last_error"]) and ds.staleness() is None


def test_a_refused_repository_is_counted_once_however_many_packages_name_it(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)

    ds.fetch_github((*_TWO, ("p2", "o", "r1"), ("p3", "o", "r1")), [], fetcher=_upstream_only(_refusing("r1")))

    assert ds.staleness().reason == "repositories that failed: 1 (FORBIDDEN: SAML) -- they keep last-good"


def test_when_every_repository_is_refused_the_store_is_kept_and_no_batch_is_blamed(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    ds.fetch_github(_TWO, [], fetcher=_upstream_only(_answer_each))
    before = ds._store_path.read_bytes()

    ds.fetch_github(_TWO, [], fetcher=_upstream_only(_refusing("r0", "r1")))

    assert ds._store_path.read_bytes() == before
    assert ds.staleness().reason == "no GitHub repository could be read (FORBIDDEN: SAML) -- keeping last-good"


def _unwritable_store(ds, monkeypatch) -> None:
    write = ds._atomic_write

    def full(target: Any, write_fn: Any) -> None:
        if target == ds._store_path:
            raise OSError(28, "No space left on device")
        write(target, write_fn)

    monkeypatch.setattr(ds, "_atomic_write", full)


def test_a_write_that_failed_stays_named_when_a_repository_was_refused_too(tmp_path, monkeypatch):
    ds = _dataset(tmp_path, max_retries=0)
    _unwritable_store(ds, monkeypatch)

    ds.fetch_github(_TWO, [], fetcher=_upstream_only(_refusing("r1")))
    assert ds.staleness().reason.startswith("write failed: OSError")

    ds._clear_stale()
    ds.fetch_repo_health([("o", "r0"), ("o", "r1")], fetcher=_refusing("r1", answer=_health))
    assert ds.staleness().reason.startswith("write failed: OSError")


def _health(body: dict[str, Any], stars: int = 5) -> dict[str, Any]:
    node = {"isArchived": False, "stargazerCount": stars, "pushedAt": "t", "issues": {"totalCount": 1}}
    return {"data": {f"r{i}": node for i in range(body["query"].count("repository("))}}


@pytest.mark.parametrize(("error", "kept"), [("FORBIDDEN", True), ("NOT_FOUND", False)])
def test_with_the_flag_off_a_refused_repository_keeps_its_values_and_marks_the_store(tmp_path, error, kept):
    ds = _dataset(tmp_path, max_retries=0)
    repos = [("o", "r0"), ("o", "r1")]
    ds.fetch_repo_health(repos, fetcher=_health)
    ds._mark_stale("an earlier refresh")

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        answer = _health(body, stars=6)
        answer["data"]["r1"] = None
        return {**answer, "errors": [{**_REFUSED, "type": error}]}

    ds.fetch_repo_health(repos, fetcher=fetch)

    stored, marker = _stored(ds), ds.staleness()
    assert stored.loc[("health", "r0"), "stars"] == 6 and stored.loc[("health", "r1"), "last_error"] == f"{error}: SAML"
    assert bool(stored.loc[("health", "r1"), "stars"] == 5) is kept
    assert (marker and marker.reason) == (
        "repositories that failed: 1 (FORBIDDEN: SAML) -- they keep last-good" if kept else None
    )

    ds.fetch_repo_health(repos, fetcher=_health)
    assert ds.staleness() is None and _stored(ds)["last_error"].isna().all()


def test_with_the_flag_off_a_batch_that_failed_marks_the_store_without_the_errors_text(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    repos = [("o", f"r{i:03d}") for i in range(102)]  # two batches: the second, of two, fails
    ds.fetch_repo_health(repos, fetcher=_health)

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if '"r100"' in body["query"]:
            raise RuntimeError("Invalid header value b'Bearer not-a-real-token'")
        return _health(body, stars=6)

    ds.fetch_repo_health(repos, fetcher=fetch)

    stored = _stored(ds)["stars"]
    assert stored[("health", "r000")] == 6 and stored[("health", "r100")] == 5
    assert ds.staleness().reason == "repositories that failed: 2 (RuntimeError) -- they keep last-good"


@pytest.mark.parametrize("read_first", [False, True])
def test_with_the_flag_off_a_refused_repository_leaves_its_namesakes_values_alone(tmp_path, read_first):
    ds = _dataset(tmp_path, max_retries=0)
    repos = [("a", "tool"), ("b", "tool")]  # one key: the store keeps the name without its owner
    ds.fetch_repo_health(repos, fetcher=_health)

    refused = "r1" if read_first else "r0"
    ds.fetch_repo_health(repos, fetcher=_refusing(refused, answer=lambda body: _health(body, stars=99)))

    row = _stored(ds).loc[("health", "tool")]
    assert row["stars"] == 99 and pd.isna(row["last_error"])
    assert ds.staleness().reason == "repositories that failed: 1 (FORBIDDEN: SAML) -- they keep last-good"


def test_with_the_flag_off_a_store_from_before_the_kinds_keeps_a_refused_repositorys_values(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    ds._store_path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({"feedstock_name": ["r0", "r1"], "stars": [50, 51], "archived": [False, True]}).to_parquet(
        ds._store_path, index=False
    )

    ds.fetch_repo_health([("o", "r0"), ("o", "r1")], fetcher=_refusing("r1", answer=_health))

    stored = _stored(ds)
    assert stored.loc[("health", "r0"), "stars"] == 5
    assert stored.loc[("health", "r1"), "stars"] == 51 and bool(stored.loc[("health", "r1"), "archived"])


def test_with_the_flag_off_a_refused_field_keeps_the_repositorys_values(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    repos = [("o", "r0"), ("o", "r1")]
    ds.fetch_repo_health(repos, fetcher=_health)

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        answer = _health(body, stars=6)
        answer["data"]["r1"] = {"isArchived": False, "stargazerCount": None, "pushedAt": None, "issues": None}
        return {**answer, "errors": [{**_REFUSED, "path": ["r1", "issues"]}]}

    ds.fetch_repo_health(repos, fetcher=fetch)

    row = _stored(ds).loc[("health", "r1")]
    assert row["stars"] == 5 and row["open_issues"] == 1 and row["last_error"] == "FORBIDDEN: SAML"
    assert ds.staleness().reason == "repositories that failed: 1 (FORBIDDEN: SAML) -- they keep last-good"


def test_with_the_flag_off_a_batch_answered_without_data_keeps_its_values(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    repos = [("o", f"r{i:03d}") for i in range(101)]
    ds.fetch_repo_health(repos, fetcher=_health)

    ds.fetch_repo_health(repos, fetcher=lambda body: {} if '"r100"' in body["query"] else _health(body, stars=6))

    row = _stored(ds).loc[("health", "r100")]
    assert row["stars"] == 5 and row["last_error"] == "no data"
    assert ds.staleness().reason == "repositories that failed: 1 (no data) -- they keep last-good"


def test_with_the_flag_off_nothing_read_keeps_the_store_and_says_so(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    repos = [("o", "r0"), ("o", "r1")]
    ds.fetch_repo_health(repos, fetcher=_health)
    before = ds._store_path.read_bytes()

    ds.fetch_repo_health(repos, fetcher=_refusing("r0", "r1", answer=_health))

    assert ds._store_path.read_bytes() == before
    assert ds.staleness().reason == "fetch returned no data — keeping last-good"


def test_with_the_flag_off_a_stop_is_named_and_not_counted(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        if '"r100"' in body["query"]:
            raise _timed_out(401)
        return _health(body)

    ds.fetch_repo_health([("o", f"r{i:03d}") for i in range(201)], fetcher=fetch, auth=object())

    assert ds.staleness().reason == "stopped after HTTP 401 -- the remaining batches keep last-good"


def test_with_the_flag_off_a_field_refused_everywhere_holds_back_no_other_value(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    repos = [("o", "r0"), ("o", "r1")]
    archived = {
        alias: {**node, "isArchived": True} for alias, node in _health({"query": "repository(" * 2})["data"].items()
    }
    ds.fetch_repo_health(repos, fetcher=lambda _body: {"data": archived})

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        data = {alias: {**node, "issues": None, "isArchived": None} for alias, node in _health(body, 9)["data"].items()}
        return {"data": data, "errors": [{**_REFUSED, "path": [alias, "issues"]} for alias in data]}

    ds.fetch_repo_health(repos, fetcher=fetch)

    stored = _stored(ds)
    assert list(stored["stars"]) == [9, 9] and list(stored["open_issues"]) == [1, 1]
    assert list(stored["archived"]) == [True, True]  # refused: the null is no False
    assert ds.staleness().reason == "repositories that failed: 2 (FORBIDDEN: SAML) -- they keep last-good"


@pytest.mark.parametrize("others", [("NOT_FOUND", "FORBIDDEN"), ("FORBIDDEN", "NOT_FOUND"), (None, "FORBIDDEN")])
def test_with_the_flag_off_one_row_is_kept_for_two_namesakes(tmp_path, others):
    ds = _dataset(tmp_path, max_retries=0)
    repos = [("a", "tool"), ("b", "tool"), ("c", "read")]
    if others[0]:  # else the store is new: nothing merges the two rows afterwards
        ds.fetch_repo_health(repos, fetcher=_health)

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        answer = _health(body)
        errors = [{**_REFUSED, "type": kind, "path": [f"r{i}"]} for i, kind in enumerate(others) if kind]
        answer["data"].update({error["path"][0]: None for error in errors})
        return {**answer, "errors": errors}

    ds.fetch_repo_health(repos, fetcher=fetch)

    stored = pd.read_parquet(ds._store_path).query("key == 'tool'")
    assert list(stored["stars"]) == [5]  # the one that was read, else the refused one with its last-good
    assert list(stored["last_error"]) == ([None] if others[0] is None else ["FORBIDDEN: SAML"])


@pytest.mark.parametrize(
    "node",
    [_REFUSED_FIELDS, {"releases": {"nodes": [None]}, "refs": {"nodes": []}}, None],
    ids=["a-null-field", "a-null-in-a-list", "answered-whole"],
)
def test_an_error_that_names_none_counts_only_where_the_answer_has_a_null(tmp_path, node):
    ds = _dataset(tmp_path, max_retries=0)
    ds.fetch_github(_TWO, [], fetcher=_upstream_only(_answer_each))

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        answer = _answer_each(body)
        answer["data"]["r0"] = None
        if node:
            answer["data"]["r1"] = node
        gone = {**_REFUSED, "type": "NOT_FOUND", "path": ["r0"]}
        return {**answer, "errors": [{"message": "Something went wrong"}, gone]}

    ds.fetch_github(_TWO, [], fetcher=_upstream_only(fetch))

    stored = _stored(ds)
    assert stored.loc[("upstream", "p0"), "last_error"] == "NOT_FOUND: SAML"  # its own error stands
    assert pd.isna(stored.loc[("upstream", "p0"), "upstream_version"])  # and it is gone, whatever else was refused
    assert stored.loc[("upstream", "p1"), "upstream_version"] == "1.1"
    assert stored.loc[("upstream", "p1"), "last_error"] == ("Something went wrong" if node else None)
    assert (ds.staleness() is not None) is bool(node)


def test_an_error_that_names_none_leaves_a_feedstock_answered_whole_alone(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    answer = {"data": {"r0": _NODE, "r1": None}, "errors": [{"message": "Something went wrong"}]}

    ds.fetch_github((), ["fs000", "fs001"], fetcher=_upstream_only(lambda _body: answer))

    assert list(_stored(ds)["last_error"]) == [None, "Something went wrong"]
    assert ds.staleness().reason == "repositories that failed: 1 (Something went wrong) -- they keep last-good"


def test_the_marker_names_the_first_cause(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)

    def refusing(good):
        def fetch(body: dict[str, Any]) -> dict[str, Any]:
            answer = good(body)
            answer["data"].update(r1=None, r2=None)
            errors = [
                {"type": kind, "path": [alias], "message": "x"} for kind, alias in (("FIRST", "r1"), ("LAST", "r2"))
            ]
            return {**answer, "errors": errors}

        return fetch

    said = "repositories that failed: 2 (FIRST: x) -- they keep last-good"
    ds.fetch_github((*_TWO, ("p2", "o", "r2")), [], fetcher=_upstream_only(refusing(_answer_each)))
    assert ds.staleness().reason == said
    ds.fetch_repo_health([("o", "r0"), ("o", "r1"), ("o", "r2")], fetcher=refusing(_health))
    assert ds.staleness().reason == said


# -- the feedstock half: a refused field, whichever it is ------------------------------------------


_NODE = {
    "pushedAt": "new",
    "isArchived": False,
    "issues": {"totalCount": 2},
    "pullRequests": {"totalCount": 2},
    "defaultBranchRef": {"target": {"statusCheckRollup": {"state": "FAILURE"}}},
}
_LAST = {"last_commit": "old", "archived": True, "open_issues": 1.0, "open_prs": 1.0, "ci_status": "success"}
_NEW = {"last_commit": "new", "archived": False, "open_issues": 2.0, "open_prs": 2.0, "ci_status": "failure"}


@pytest.mark.parametrize(
    ("field", "value", "column"),
    [
        ("pushedAt", None, "last_commit"),
        ("isArchived", None, "archived"),
        ("issues", None, "open_issues"),
        ("pullRequests", None, "open_prs"),
        ("defaultBranchRef", {"target": {"statusCheckRollup": None}}, "ci_status"),
    ],
)
def test_a_feedstocks_refused_field_keeps_its_last_good_value_beside_the_new_ones(tmp_path, field, value, column):
    ds = _dataset(tmp_path, max_retries=0)
    _seed(ds, [{"kind": "feedstock", "key": "fs000", "feedstock_name": "fs000", "last_error": None, **_LAST}])
    error = {"type": "FORBIDDEN", "path": ["r0", field], "message": "SAML"}

    ds.fetch_github(
        (), ["fs000"], fetcher=_upstream_only(lambda _b: {"data": {"r0": {**_NODE, field: value}}, "errors": [error]})
    )

    row = _stored(ds).loc[("feedstock", "fs000")]
    assert {name: row[name] for name in _NEW} == {**_NEW, column: _LAST[column]}
    assert row["last_error"] == "FORBIDDEN: SAML"
    assert ds.staleness().reason == "repositories that failed: 1 (FORBIDDEN: SAML) -- they keep last-good"


def test_an_error_that_names_none_counts_for_a_null_deep_in_the_answer(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    _seed(ds, [{"kind": "feedstock", "key": "fs000", "feedstock_name": "fs000", "last_error": None, **_LAST}])
    node = {**_NODE, "defaultBranchRef": {"target": {"statusCheckRollup": None}}}

    ds.fetch_github(
        (), ["fs000"], fetcher=_upstream_only(lambda _b: {"data": {"r0": node}, "errors": [{"message": "a timeout"}]})
    )

    row = _stored(ds).loc[("feedstock", "fs000")]
    assert row["ci_status"] == "success" and row["open_prs"] == 2 and row["last_error"] == "a timeout"
    assert ds.staleness().reason == "repositories that failed: 1 (a timeout) -- they keep last-good"


def test_a_null_github_means_is_no_refusal(tmp_path):
    ds = _dataset(tmp_path, max_retries=0)
    node = {**_NODE, "isArchived": None, "issues": None}
    gone = {"type": "NOT_FOUND", "path": ["r0", "issues"], "message": "x"}

    def fetch(body: dict[str, Any]) -> dict[str, Any]:
        return {"data": {"r0": None}} if "releases" in body["query"] else {"data": {"r0": node}, "errors": [gone]}

    ds.fetch_github((("p", "o", "r"),), ["fs000"], fetcher=_upstream_only(fetch))

    stored = _stored(ds)
    assert (
        stored.loc[("feedstock", "fs000"), "last_error"] is None and not stored.loc[("feedstock", "fs000"), "archived"]
    )
    assert stored.loc[("feedstock", "fs000"), "archived"] is not None
    assert stored.loc[("upstream", "p"), "last_error"] == "repository not found in response" and ds.staleness() is None
