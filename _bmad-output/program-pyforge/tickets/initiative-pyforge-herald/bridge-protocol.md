# Bridge protocol — how a deck moves between the repository and a published artifact

Companion to the initiative ticket (HERALD-CAP-1, HERALD-CAP-30, HERALD-CAP-36, HERALD-CAP-66). The repository is the
only source of every deck: its sources are tracked under `presentations/<slug>/`, and nothing copies an artifact's
content over a repository file. Herald never calls claude.ai. The commands, step by step, are in
`docs/how-to/presentation-deck.md` § *The refresh run* and § *The operator's publish*; the verbs and their options are
in `contract.md`.

## Artifact to repository: the hand merge (HERALD-CAP-66)

1. An operator session fetches each artifact `presentations/<slug>/published.json` lists into one directory: the
   artifact's current content and the version id it read.
2. `herald deck hand-merge <slug> --fetched <dir>` reads only those saved files and reports each artifact as
   `unchanged` since its recorded version, `edited` (with a diff from the repository source to the fetched copy) or
   `not-fetched`.
3. Each wanted edit is re-applied by hand to the deck's source in the repository.

## Repository to derived files: the refresh (HERALD-CAP-36, HERALD-CAP-66)

`herald deck sync-all` refreshes each deck's facts, then re-derives the Infographic Deck and the exports, each step
only when the hash of its inputs changed. A second run on unchanged inputs writes nothing. The command has no publish
leg.

## Repository to artifact: the operator's publish

Publishing to claude.ai is the operator's act, never a command's. Each publish is recorded with
`herald deck record-publish <slug> --artifact <name> --source <path> --url <url> --version <id>`, which writes the
artifact's name, source, url, version id and the source's sha256 into `presentations/<slug>/published.json`: the
record the next hand merge starts from.

## Flag

`hand-merge` and `record-publish` sit behind `pyforge.herald.deck_refresh`; with the flag off, `sync-all` runs every
step as if forced.
