#!/usr/bin/env python3
"""Detector: the eight station planning spines are CURRENT — staleness + coherence only.

The currency axis of the per-project CAP-3 chain audit, swept across every station in
one run. `chain-layers-audit-check` audits ONE station across ALL FOUR checkpoints
(layers, coherence, staleness, orphans); this sweep deliberately narrows to the two
checkpoints the chain-currency reconciler owns (Dream:
archive/docs/dreams/chain-currency-sweep.md; runbook: ``RUNBOOK`` below):

* **staleness** — a feeds edge fired (research newer than brief, spec newer than PRD,
  code newer than retro, …) or a still-building chain's contract fell behind its code.
  A feeds edge is judged only where both of its ends are files of their own (operator
  ruling 2026-12-07 (al)); an edge one of whose ends the ticket tree merges into another
  stage is retired, and the sweep names it (doctor Story 83.10).
* **coherence** — a spec overtaken by its own downstream (open questions while PRD +
  arch exist), an unowned chain, a chain with no Dream.

Layer gaps and orphans are EXCLUDED on purpose: they are policy work owned by the
chain-completeness detectors (and the pending deck-policy decision), and folding the
80-chain deck gap into this exit code would make the sweep permanently red — the
"always red, gets ignored" trap the currency logic itself documents suppressing.

The eight cascades are the eight stations' initiatives of the planning store; the guild's
initiative, which holds no brief, PRD or spine, is not a ninth.

scope=repo: the audit reads the planning store's initiatives, the Dreams and the
stations' packages only. Exit 0 all current; 1 any staleness/coherence finding; 2 a
station's audit could not run (unknown, never green). Pass --json for machine output,
--project <slug> to sweep one station. A red run's output names the runbook.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import sys
from pathlib import Path

DETECTOR = {"scope": "repo"}

REPO_ROOT = Path(__file__).resolve().parent.parent

#: The reconciler's runbook, relative to the repository root: where a red sweep sends the
#: agent who clears it. The store conversion left it in place (steward Story 164.3's
#: judgments: owner doctor Epic 83).
RUNBOOK = "_bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md"

_ROSTER = REPO_ROOT / "docs" / "governance" / "guild-roster.json"
#: The roster's stations, as package names (doctor Story 89.1).
STATIONS = tuple(
    f"pyforge-{name}"
    for name in sorted(json.loads(_ROSTER.read_text(encoding="utf-8"))["stations"])
)

CURRENCY_CHECKS = frozenset(
    {"chain-audit-checkpoint-staleness", "chain-audit-checkpoint-coherence"}
)

#: The checkpoint whose evidence lists the feeds edges the audit retired (doctor Story 83.10).
_STALENESS = "chain-audit-checkpoint-staleness"


def _load_gatherer():
    """The in-process gatherer the subprocess used to call (doctor Story 55.2, AD-1:
    a Doctor source is a library call, never a subprocess reimplementation).
    Since doctor Story 69.1 it is the batch form, which audits every station over
    one fleet scan. Returns ``None`` when ``pyforge.doctor`` is not importable
    here."""
    try:
        from pyforge.doctor.sources import board
    except Exception:  # noqa: BLE001 -- unimportable == COULD NOT RUN, reported per station
        return None
    return board.gather_chain_layers_audits


def _audit_all(
    slugs: tuple[str, ...],
) -> dict[str, tuple[list[dict], list[dict], str | None]]:
    """{station: (currency findings, retired edges, error)}. An error means COULD NOT RUN.

    Story 55.2 made the eight stations one process; Story 69.1 makes them one
    library call, so ``scripts/fleet_scan.py`` loads once and scans the fleet once
    rather than once per station. The gatherer degrades a station whose audit
    raises on its own; a call that raises as a whole is COULD NOT RUN for every
    station. Its human ``[fleet]`` preamble is swallowed so the script's own
    ``--json`` stays parseable. A station's retired edges are read from its
    staleness checkpoint, whatever that checkpoint's status (Story 83.10).
    """
    gather = _load_gatherer()
    if gather is None:
        return {
            slug: (
                [],
                [],
                f"{slug}: pyforge.doctor is not importable here (run under pixi run -e pyforge-guild)",
            )
            for slug in slugs
        }
    sink = io.StringIO()
    try:
        with contextlib.redirect_stdout(sink):
            by_slug = gather(REPO_ROOT, slugs)
    except Exception as exc:  # noqa: BLE001 -- an audit that raises is COULD NOT RUN, never a crash
        return {
            slug: ([], [], f"{slug}: audit raised {type(exc).__name__}: {exc}")
            for slug in slugs
        }
    out: dict[str, tuple[list[dict], list[dict], str | None]] = {}
    for slug in slugs:
        if slug not in by_slug:
            # Never green by omission: a station the gatherer did not answer for was not audited.
            out[slug] = (
                [],
                [],
                f"{slug}: the audit returned no result for this station",
            )
            continue
        rows = [f.to_json_dict() for f in by_slug[slug]]
        out[slug] = (
            [
                {**f, "project": slug}
                for f in rows
                if f.get("check") in CURRENCY_CHECKS and f.get("status") == "fail"
            ],
            [
                {"project": slug, **edge}
                for f in rows
                if f.get("check") == _STALENESS
                for edge in (f.get("evidence") or {}).get("retiredEdges") or []
            ],
            None,
        )
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument(
        "--project",
        metavar="SLUG",
        choices=STATIONS,
        help="sweep a single station instead of all eight",
    )
    args = ap.parse_args()

    slugs = (args.project,) if args.project else STATIONS
    all_hits: list[dict] = []
    all_retired: list[dict] = []
    errors: list[str] = []
    audits = _audit_all(slugs)
    for slug in slugs:
        hits, retired, err = audits[slug]
        if err:
            errors.append(err)
            if not args.json:
                print(f"[chain-currency] {slug}: UNKNOWN — {err}")
            continue
        all_hits.extend(hits)
        all_retired.extend(retired)
        if not args.json:
            state = (
                "current" if not hits else f"{len(hits)} currency checkpoint fail(s)"
            )
            print(f"[chain-currency] {slug}: {state}")
            for h in hits:
                print(f"[chain-currency]   {h['check']}: {h.get('message', '')}")
            for r in retired:
                print(
                    f"[chain-currency]   retired edge {r.get('stage')}→{r.get('than')}: "
                    f"{r.get('end')} is no file of its own (held by {r.get('heldBy')}), so it is not judged"
                )

    if args.json:
        payload: dict[str, object] = {
            "findings": all_hits,
            "errors": errors,
            "retired": all_retired,
        }
        if all_hits:
            payload["runbook"] = RUNBOOK
        print(json.dumps(payload, indent=2))

    if all_hits:
        if not args.json:
            print(
                f"[chain-currency] FINDINGS: {len(all_hits)} across "
                f"{len({h['project'] for h in all_hits})} station(s) — run the "
                f"reconciler sweep ({RUNBOOK})"
            )
        return 1
    if errors:
        return 2
    if not args.json:
        print(f"[chain-currency] all {len(slugs)} station spine(s) current")
    return 0


if __name__ == "__main__":
    sys.exit(main())
