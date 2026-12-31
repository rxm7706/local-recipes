"""Story 241.3 (STEWRD-CAP-218): a green full preflight still posts pyforge/preflight-full."""

from __future__ import annotations

import json
from pathlib import Path

from pyforge.steward import preflight_receipt

SHA = "0123456789abcdef0123456789abcdef01234567"
RUN = "3f2b8c4e-9d1a-4c6b-8e7f-0a1b2c3d4e5f"


class FakeGh:
    def __init__(self) -> None:
        self.calls: list[list[str]] = []

    def __call__(self, argv: list[str]) -> tuple[int, str]:
        self.calls.append(argv)
        joined = " ".join(argv)
        if "/commits/" in joined:
            return 0, "{}"
        if "/statuses/" in joined:
            return 0, "{}"
        return 1, "unexpected call"

    def posts(self) -> list[list[str]]:
        return [call for call in self.calls if "/statuses/" in " ".join(call)]


def test_a_green_full_run_still_posts_the_preflight_full_status(tmp_path: Path) -> None:
    gh = FakeGh()
    deps = preflight_receipt.ReceiptDeps(
        receipts=tmp_path / "receipts",
        gh=gh,
        clock=lambda: 1000.0,
        sleep=lambda _s: None,
        spawn=lambda _argv: None,
    )
    outcome = preflight_receipt.on_green_full_run(deps, SHA, run_id=RUN, repo_root=tmp_path, lanes=3)
    assert outcome == "posted"
    (post,) = gh.posts()
    assert "context=pyforge/preflight-full" in " ".join(post)
    recorded = json.loads((tmp_path / "receipts" / f"{SHA}.json").read_text(encoding="utf-8"))
    assert recorded["posted"] is True
