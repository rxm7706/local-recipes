# Sentinel — repatriated evidence & provenance map

Companion assets for the [`sentinel`](../../dreams/sentinel.md) Dream. On 2026-04-19 the
Sentinel v2.1 effort produced a complete, reviewer-ready release — and never
landed in any repository. These files are the recovered evidence: the commit
message and PR body came through the Design↔Code bridge on 2026-07-23, and the
other 23 text files were fetched from the Design project "LLM Knowledge Bases"
(`fca0375d-4244-41e5-afae-fb59992ce346`) on 2026-11-28, before Claude Design
closes on 2026-12-14. They are tracked here by an operator exception to
`CHAIN-STANDARD.md` § 11 (an archive entry is a `git mv` of a tracked path, and
these files never had one), under `spec-pyforge-scribe` CAP-37.

## Repatriated here

The 23 text files are byte-for-byte copies of the Design project's files,
keeping their project-relative paths. `COMMIT_MSG.txt` and `PR_BODY.md` keep
their entity-decoded form from 2026-07-23. Nothing is deleted or renamed.

### The effort's own release

- **`COMMIT_MSG.txt`** — the canonical commit message that was never committed:
  the full ADR ledger (11 deltas folded; 39 ADRs total), the Apache-2.0 license
  bar, the WASM/airgap branch (§36–§41).
- **`PR_BODY.md`** — the reviewer-ready PR body: fold-in table, ADR ledger,
  reviewer checklist, the move script, open questions (§B).

### The build spec and the two decks

- **`Sentinel-Build-Spec-vlatest.md`** — v2.1, revision `v2026-04-19-2`
  (764 lines, 55,958 B): the activation input for Sentinel's future `bmad-spec` run.
- **`Sentinel-Engineering-Deck-v2026-04-19-2.html`** — the engineering deck
  (18 slides, 31,854 B).
- **`Sentinel-Stakeholder-Deck-v2026-04-19-2.html`** — the stakeholder deck
  (12 slides, 19,017 B).

### `archive/` — nine superseded drafts and audits

Everything v2.1 folds in; `archive/2026-04-19/ARCHIVE_INDEX.md` is the provenance
map of what folded into which section.

- **`archive/Sentinel-Build-Spec.md`** — v1.0.
- **`archive/Sentinel-Build-Spec-Addendum-v1.1.md`** — the v1.1 deltas.
- **`archive/Sentinel-Spec-v2.0-Review.md`** — the v2.0 review and rewrite plan.
- **`archive/2026-04-19/ARCHIVE_INDEX.md`** — the provenance map and the ADR deltas folded.
- **`archive/2026-04-19/Sentinel-Build-Spec-v2026-04-19-1.md`** — v2.0, the first consolidated spec.
- **`archive/2026-04-19/Sentinel-License-Airgap-Audit-v2026-04-19-1.md`** — the license and airgap audit.
- **`archive/2026-04-19/Sentinel-WASM-Analysis-v2026-04-19-1.md`** — the WASM feasibility analysis.
- **`archive/2026-04-19/Sentinel-WASM-AllLocal-Addendum-v2026-04-19-1.md`** — the all-local airgap flavor.
- **`archive/2026-04-19/Sentinel-WASM-Airgap-Install-v2026-04-19-1.md`** — the split-bundle install flow.

### `scripts/` and `tokens/` — the design-tokens pipeline

Claimed by [`modernist-identity`](../../dreams/modernist-identity.md) and
[`deckcraft`](../../dreams/deckcraft.md); the Figma ↔ JSON ↔ POTX tools and their
token files, kept here as evidence of how the pipeline worked.

- **`scripts/commit_v2.1.sh`**, **`scripts/figma-variables-to-tokens.mjs`**,
  **`scripts/merge-tokens.mjs`**, **`scripts/potx-to-tokens.py`**,
  **`scripts/tokens-to-figma-variables.mjs`**, **`scripts/tokens-to-potx.py`** — the six tools.
- **`tokens/README.md`**, **`tokens/tokens.figma.json`**, **`tokens/tokens.json`**,
  **`tokens/tokens.light.json`**, **`tokens/tokens.pptx.json`** — the token contract and its four JSON shapes.

## Not repatriated

- **Images** — the 25 PNG screenshots under `screenshots/` and the one 6.4 MiB
  PNG under `uploads/` (about 8 MB together): binaries, regenerable or reference
  only. No image is tracked under this directory.
- **The origin essay deck** (`LLM Knowledge Bases.html`) — it is not an
  intake file: it is the standalone poster already mirrored, with its
  `deck-stage.js` runtime, at [`presentations/llm-knowledge-bases/`](../../../../presentations/llm-knowledge-bases/).

## Edits to the landed files

None. The 2026-11-28 privacy scan of the landed text (the repository is public)
found no home-directory path, e-mail-like string or credential, so no landed
file was edited. The public repository owner inside the repository URL
`github.com/rxm7706/unity-data-stack` (two archived build specs) is a public
handle, not a local user name, and stays.

## Provenance

Origin: a 2026-04-18 essay on LLM-powered personal knowledge bases → deck
("dark terminal" aesthetic) → 24 hours later, the consolidated v2.1 build spec
(BMAD-METHOD v6.3.x, spec-kit format, "Ready for Implementation"). Methodology
and full lineage: the [`sentinel`](../../dreams/sentinel.md) Dream.
