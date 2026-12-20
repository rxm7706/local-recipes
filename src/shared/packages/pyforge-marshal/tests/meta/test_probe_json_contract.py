"""Meta test -- the NFR-9 contract guard for ``bmad-loop probe-adapter
--json``'s own document shape (Story 6.4, FR-43).

``adapters/harness_bmadloop.py::BmadLoopHarness.adapter_probe`` stores this
document VERBATIM (opaque, never parsed -- see the story's own spec Design
Notes for why), so Marshal never notices a silent upstream shape change on
its own. No shape-pinning idiom already existed in this codebase for "fails
loudly on upstream drift" (researched directly: no ``SCHEMA_VERSION``/
``dataclasses.fields``/"contract test" precedent anywhere under
``tests/meta/`` or ``tests/unit/test_harness_bmadloop_*.py`` -- the closest
sibling, ``HARNESS_VERSION_RANGE_TEXT``, pins a VERSION NUMBER, not a
document SHAPE). This test imports the REAL installed ``bmad_loop.probe``
module directly -- a test-only exception to AD-3's "only ``adapters/
harness_bmadloop.py`` imports ``bmad_loop``" rule, mirroring the SAME
exception ``tests/meta/test_ad34_egress_registry_completeness.py`` already
takes to inspect package internals -- and asserts, character-for-character,
the ``SCHEMA_VERSION`` constant and the exact key set ``render_json``
produces. Either changing means this test fails BEFORE any downstream
story (6.5's smoke run, 6.6's matrix) is misled by a silently-reshaped
``probe_output``.
"""

from __future__ import annotations

import bmad_loop
from bmad_loop import probe

from pyforge.marshal.adapters.harness_bmadloop import harness_version_tuple

# Confirmed live against the installed 0.9.0 package, 2026-08-07 (see this
# story's own spec, Design Notes and Code Map). A bump means the JSON
# document's own shape changed and `adapter_probe`'s own docstring/this
# story's Design Notes must be revisited before trusting `probe_output`'s
# contents downstream.
_EXPECTED_SCHEMA_VERSION = 2

# The key set held unchanged from 0.9.0 through 0.12.0: this file's pin did
# not move between 2026-08-07 and 2026-12-06 while the suite passed on 0.11.x
# and on 0.12.0 (verified 2026-09-26, DW-marshal-bmad-loop-0-12-cap-2026-09-26).
_KEYS_THROUGH_0_12 = frozenset(
    {
        "schema_version",
        "cli",
        "mode",
        "known_profile",
        "binary",
        "binary_found",
        "dialect",
        "usage_parser",
        "hooks_registered",
        "declared_events",
        "version",
        "help",
        "captured_events",
        "transcript",
        "tokens",
        "warnings",
        "next_steps",
    }
)

# Story 1.13 (2026-12-06), verified on 0.13.2 only (no 0.13.0 or 0.13.1 copy
# was at hand; a mismatch there fails loudly): bmad-loop 0.13.2 adds two optional fields at the
# same SCHEMA_VERSION 2, `hook_trust` (Codex only) and `workspace_trust`
# (only under --workspace), each `None` or one of `trusted | untrusted |
# unverifiable`. `adapter_probe` stores the document opaque after
# `_redact_probe_output` redacts it as a mapping, and nothing in marshal reads
# a key of it, so the two additive keys are admitted; the guard stays exact
# per minor.
_EXPECTED_KEYS_BY_MINOR = {
    (0, 11): _KEYS_THROUGH_0_12,
    (0, 12): _KEYS_THROUGH_0_12,
    (0, 13): _KEYS_THROUGH_0_12 | {"hook_trust", "workspace_trust"},
}


def _expected_keys_for_installed_minor() -> frozenset[str]:
    parsed = harness_version_tuple(bmad_loop.__version__)
    assert parsed is not None and len(parsed) >= 2, bmad_loop.__version__
    minor = parsed[:2]
    assert minor in _EXPECTED_KEYS_BY_MINOR, (
        f"no pinned probe-adapter --json key set for bmad-loop {bmad_loop.__version__}; "
        "verify the document's shape against that release and add its minor here"
    )
    return _EXPECTED_KEYS_BY_MINOR[minor]


def test_probe_schema_version_matches_the_pinned_value():
    assert probe.SCHEMA_VERSION == _EXPECTED_SCHEMA_VERSION, (
        "bmad_loop.probe.SCHEMA_VERSION changed -- probe-adapter --json's own "
        "document shape may have changed too; re-verify adapter_probe's own "
        "docstring and this story's Design Notes before trusting probe_output"
    )


def test_probe_json_document_has_exactly_the_pinned_key_set():
    import json

    finding = probe.ProfileFinding(cli="claude", mode="scan", known_profile=True, binary="claude", parser="none")
    document = json.loads(probe.render_json(finding))
    assert set(document.keys()) == _expected_keys_for_installed_minor(), (
        "bmad-loop probe-adapter --json's own key set drifted from what this "
        "package pins -- a key was added, renamed, or removed upstream"
    )


def test_adapter_probe_argv_parses_under_the_installed_bmad_loop(monkeypatch, tmp_path):
    """Story 1.13: the argv ``adapter_probe`` launches must be one the
    installed bmad-loop's own parser accepts. From Story 6.4 it sent
    ``--cli <name>``, while ``probe-adapter`` takes the CLI as a positional
    in 0.12.0 and 0.13.2 alike, so every probe exited 2 ("unrecognized
    arguments: --cli") and ``probe_output`` was always ``None``. The real
    parser judges the argv; only the handler and the mux setup are stubbed,
    so nothing is scanned or launched."""
    import subprocess

    import bmad_loop.cli as bmad_loop_cli

    import pyforge.marshal.adapters.harness_bmadloop as module

    launched: list[list[str]] = []

    def _fake_run(args, **kwargs):
        launched.append(list(args))
        stdout = "claude 1.0.0\n" if args[-1] == "--version" else '{"schema_version": 2}'
        return subprocess.CompletedProcess(args=args, returncode=0, stdout=stdout, stderr="")

    monkeypatch.setattr(module.shutil, "which", lambda binary: "/usr/bin/" + binary)
    monkeypatch.setattr(module.subprocess, "run", _fake_run)
    module.BmadLoopHarness().adapter_probe("claude", tmp_path)
    probe_argv = next(argv for argv in launched if argv[:2] == ["bmad-loop", "probe-adapter"])

    parsed: dict[str, object] = {}

    def _record(args):
        parsed.update(cli=args.cli, json=args.json, probe=args.probe, project=args.project)
        return 0

    monkeypatch.setattr(bmad_loop_cli, "cmd_probe", _record)
    monkeypatch.setattr(bmad_loop_cli, "_configure_mux", lambda project: None)
    assert bmad_loop_cli.main(probe_argv[1:]) == 0
    # No --probe: a scan that starts no coding session, pointed at the loop
    # home the profile was resolved from rather than the caller's cwd.
    assert parsed == {"cli": "claude", "json": True, "probe": False, "project": str(tmp_path)}
