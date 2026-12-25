#!/usr/bin/env python3
"""Mutation-only: ingest the deferrals a build or a review wrote into tracked ledgers.

Hand-driven ``bmad-build-auto`` runs record deferrals in spec frontmatter (BMAD
6.11 era). bmad-loop's ``Engine._harvest_spec_deferrals`` bridges loop runs into
Tier-3 since 0.9.1; this script closes the hand-driven gap by promoting
findings into each initiative's tracked ``deferred-work-ledger.md`` without a
human relay (marshal Story 25.6 / CAP-6). Doctor Story 83.7: a build writes its
deferrals as a ``deferred:`` list in its plan, so every plan and story file of
the initiative is read, and the ledger is the initiative's, both from the store
adapter (``pyforge.doctor.sources.store``). Marshal Story 142.2: BMAD v7.3.0
writes no such list, so a bullet under ``## Follow-ups`` of a Story's
``-result.md``, or anywhere in the initiative's ``deferred-work.md``, is a
deferral too. Marshal Story 142.6: v7.3.0 writes its result into the Story's
``-plan.md`` where it has one, so that section is read there too when the
plan's frontmatter has the key ``review`` or ``blocked_reason``.

Story 21.8 / CAP-9: a deferral citing no resolvable repo path is **refused**
(not appended), and so is a bullet whose last sentence begins with ``Severity``
and does not give one of ``low``, ``medium`` and ``high`` (marshal Story 142.2).
Refusals go to stderr and count toward exit code 1 when nothing ingestible
remains for a project; partial batches still ingest the rows not refused.

Imports the pure helpers from ``pyforge.doctor.sources.chain`` — the same
algorithms the ``deferred-work`` detector uses — rather than duplicating
parsing or fingerprint logic.

Usage (plain ``python``, no pixi task — mirrors ``deferred_work_promote.py``):
        python scripts/deferred_work_intake.py --fix [--project SLUG ...]
"""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

for _pkg in ("pyforge-doctor", "pyforge-core"):
    _src = REPO_ROOT / "src" / "shared" / "packages" / _pkg / "src"
    if str(_src) not in sys.path:
        sys.path.insert(0, str(_src))

from pyforge.doctor.sources.chain import (  # noqa: E402
    DeferredWorkHome,
    deferred_work_homes,
    discover_plan_deferrals,
    format_frontmatter_intake_entry,
    frontmatter_deferral_in_tracked,
    intake_refusal,
    legacy_entry_for_frontmatter_deferral,
    mint_id_for_entry,
)
from pyforge.doctor.sources.store import StoreUnavailable  # noqa: E402


@dataclass
class _Outcome:
    slug: str
    status: str  # "ingested" | "no-op" | "aborted" | "refused"
    message: str
    refused: int = 0


def _homes() -> dict[str, DeferredWorkHome]:
    """Every initiative the store holds, by its short name (``doctor``, ``guild``), each with its ledger and Tier-3
    file from the store adapter (doctor Story 83.7)."""
    return {home.initiative: home for home in deferred_work_homes(REPO_ROOT)}


def _ingest_project(slug: str, home: DeferredWorkHome) -> _Outcome:
    tracked_path = home.tracked
    tier3_path = home.tier3 if home.tier3 is not None else home.tracked

    findings = discover_plan_deferrals(REPO_ROOT, home.initiative)
    if not findings:
        return _Outcome(slug, "no-op", f"{slug}: no deferrals found")

    tracked_existed = tracked_path.is_file()
    tracked_text = tracked_path.read_text(encoding="utf-8") if tracked_existed else ""
    to_ingest = [f for f in findings if not frontmatter_deferral_in_tracked(f, tracked_text)]
    if not to_ingest:
        return _Outcome(
            slug,
            "no-op",
            f"{slug}: all {len(findings)} deferral(s) already in tracked ledger",
        )

    already_minted: set[str] = set()
    blocks: list[str] = []
    minted_ids: list[str] = []
    refused: list[str] = []
    for finding in to_ingest:
        if refusal := intake_refusal(finding):
            refused.append(refusal)
            continue
        try:
            new_id = mint_id_for_entry(
                legacy_entry_for_frontmatter_deferral(finding),
                slug,
                tier3_path if tier3_path.is_file() else tracked_path,
                tracked_path if tracked_path.is_file() else tier3_path,
                already_minted,
            )
        except ValueError as exc:
            for refusal in refused:
                print(refusal, file=sys.stderr)
            return _Outcome(
                slug,
                "aborted",
                f"{slug}: ABORTED, no write — could not mint id for {finding.spec_rel!r}: {exc}",
                refused=len(refused),
            )
        already_minted.add(new_id)
        minted_ids.append(new_id)
        blocks.append(format_frontmatter_intake_entry(new_id, finding))

    for refusal in refused:
        print(refusal, file=sys.stderr)

    if refused and not blocks:
        return _Outcome(
            slug,
            "refused",
            f"{slug}: refused {len(refused)} deferral(s), each for the reason on stderr",
            refused=len(refused),
        )

    new_blocks_text = "\n".join(blocks)
    if tracked_text:
        prefix = tracked_text if tracked_text.endswith("\n") else tracked_text + "\n"
        if not prefix.endswith("\n\n"):
            prefix += "\n"
        new_text = prefix + new_blocks_text
    else:
        new_text = new_blocks_text

    tracked_path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(tracked_path.parent), prefix=tracked_path.name + ".")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(new_text)
        os.replace(tmp_name, tracked_path)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise

    ids_str = ", ".join(minted_ids)
    refused_note = (
        f"; refused {len(refused)}, each for the reason on stderr"
        if refused
        else ""
    )
    return _Outcome(
        slug,
        "ingested",
        f"{slug}: ingested {len(minted_ids)} deferral(s) — "
        f"{ids_str}{refused_note}",
        refused=len(refused),
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--fix",
        action="store_true",
        help="append missing deferrals into tracked ledgers",
    )
    ap.add_argument(
        "--project",
        action="append",
        metavar="SLUG",
        default=None,
        help="limit --fix to this project short name (repeatable)",
    )
    args = ap.parse_args()

    if args.project and not args.fix:
        ap.error("--project only makes sense with --fix")

    if not args.fix:
        print(
            "this script ingests a plan's `deferred:` list, the bullets under "
            "`## Follow-ups` of a result file, or of a plan with the key "
            "`review` or `blocked_reason`, and every bullet of an "
            "initiative's deferred-work.md into each project's tracked "
            "deferred-work-ledger.md. Nothing is written without --fix. Pass "
            "--fix [--project SLUG ...].",
            file=sys.stderr,
        )
        return 2

    try:
        homes = _homes()
    except StoreUnavailable as exc:
        print(f"no planning store to ingest into: {exc}", file=sys.stderr)
        return 2

    if args.project:
        unknown = sorted(set(args.project) - set(homes))
        if unknown:
            print(
                f"unknown project(s): {', '.join(unknown)}\n"
                f"known: {', '.join(sorted(homes))}",
                file=sys.stderr,
            )
            return 2
        targets = sorted(set(args.project))
    else:
        targets = sorted(homes)

    if not targets:
        print("no initiative in the planning store — nothing to do")
        return 0

    exit_code = 0
    refused_total = 0
    for slug in targets:
        try:
            outcome = _ingest_project(slug, homes[slug])
        except Exception as exc:  # noqa: BLE001
            print(f"{slug}: ABORTED, no write — unexpected {exc.__class__.__name__}: {exc}")
            exit_code = 1
            continue
        print(outcome.message)
        refused_total += outcome.refused
        if outcome.status in {"aborted", "refused"}:
            exit_code = 1
    if refused_total:
        print(
            f"\n{refused_total} deferral(s) refused, each for the reason on "
            f"stderr. Correct the text it names, then run this again: this run "
            f"wrote no row for a refused deferral."
        )
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
