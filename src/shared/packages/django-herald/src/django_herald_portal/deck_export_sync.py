"""Upsert ``DeckExport`` rows from ``herald deck exports --json`` output."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Any

from django_herald_portal.models import DeckExport


def parse_export_records(payload: str) -> list[dict[str, Any]]:
    """Parse JSON from ``herald deck exports <slug> --json``."""
    data = json.loads(payload)
    if not isinstance(data, list):
        msg = "deck exports JSON must be a list of records"
        raise ValueError(msg)
    out: list[dict[str, Any]] = []
    for row in data:
        if isinstance(row, dict):
            out.append(row)
    return out


_REQUIRED_EXPORT_KEYS = ("sha256", "date", "kind", "size", "content_type", "source_commit")


def _validate_export_rows(slug: str, records: list[dict[str, Any]]) -> None:
    """Refuse a malformed row before any upsert, naming the slug and the row index."""
    for index, row in enumerate(records):
        missing = [key for key in _REQUIRED_EXPORT_KEYS if key not in row]
        if missing:
            raise ValueError(f"{slug} export row {index} is missing {missing[0]}")
        try:
            datetime.strptime(str(row["date"]), "%Y-%m-%d")
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{slug} export row {index} has a bad date") from exc
        try:
            int(row["size"])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{slug} export row {index} has a bad size") from exc


def sync_slug_exports(slug: str, payload: str, *, published_at: datetime | None = None) -> int:
    """Replace ``slug``'s projection rows with *payload*; return rows written."""
    when = published_at or datetime.now(tz=UTC)
    records = parse_export_records(payload)
    _validate_export_rows(slug, records)
    seen_sha: set[str] = set()
    for row in records:
        sha = str(row["sha256"])
        seen_sha.add(sha)
        export_day = datetime.strptime(str(row["date"]), "%Y-%m-%d").replace(tzinfo=UTC).date()
        DeckExport.objects.update_or_create(
            sha256=sha,
            defaults={
                "slug": slug,
                "topic": str(row.get("topic", slug)),
                "kind": str(row["kind"]),
                "export_date": export_day,
                "size": int(row["size"]),
                "content_type": str(row["content_type"]),
                "source_commit": str(row["source_commit"]),
                "published_at": when,
            },
        )
    DeckExport.objects.filter(slug=slug).exclude(sha256__in=seen_sha).delete()
    return len(seen_sha)
