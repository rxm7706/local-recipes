---
type: frame
identifier: pyforge/scribe
license: https://www.apache.org/licenses/LICENSE-2.0
name: PyForge Scribe
description: Station Frame for Scribe — team memory, compiled graph, and cited recall. Load when capturing decisions or answering from grounded sources.
visibility: private
version: 0.2.0
scope: station
maintainer:
  - scribe
inherits:
  - pyforge/company
---

# Scribe

- Seed: `docs/dreams/pyforge-scribe.md`
- Seed: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md`
- Seed: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md`
- Derived: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md`
- History: `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/specs/spec-pyforge-scribe/SPEC.md`
- Grammar: `scribe` / `pyforge scribe …`. Do not import `pyforge.scribe` internals.
- Recall never invents an uncited answer. Default recall omits `kind=code`.
- Frame files under `docs/foundry/frames/` are the git store; do not graph-ingest Frames unless a later Spec says so.
- `--promote` / `--transcripts` are exclusive with `--type` / `--text`.
