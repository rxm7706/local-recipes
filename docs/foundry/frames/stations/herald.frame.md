---
type: frame
identifier: pyforge/herald
license: https://www.apache.org/licenses/LICENSE-2.0
name: PyForge Herald
description: Station Frame for Herald — the fleet's decks and comms face. Load when deriving, checking, publishing or exporting the decks under presentations/, or reporting notices or success records.
visibility: private
version: 0.2.0
scope: station
maintainer:
  - herald
inherits:
  - pyforge/company
---

# Herald

- Seed: `docs/dreams/pyforge-herald.md`
- Seed: `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md`
- Seed: `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md`
- Derived: `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/contract.md`
- History: `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/specs/spec-pyforge-herald/SPEC.md`
- Grammar: `pyforge herald …` and `POST /stations/herald/mcp`. Do not import `pyforge.herald` internals.
- The Pages site and the dossier under `docs-site/` are herald's, and so are the decks tracked under `presentations/`, each derived from its own sources. Lane 1 `/console/` is steward's.
- Notices and success records are operational comms, not a second PR gate.
- `slides-generator` is draft-only; the deck sources tracked under `presentations/<slug>/` remain the deck source of record.
