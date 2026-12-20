# Narration script — PyForge Herald

> Written from the speaker notes (`data-speaker-notes`) of `PyForge Herald.dc.html`, one scene per slide, and rewritten with the deck at each refresh.

## Scene 01 — Cover

Herald is the voice and visual surface of the PyForge Dream-to-Code factory. It argues each Dream as a deck, keeps every deck true to the repository, and proclaims progress, success and operations with the evidence attached.

## Scene 02 — Act I — The Proclaimer

Act I: who Herald is. Herald is the factory's outward voice. Its work is continuous — a Dream argued before the build, the build made legible while it runs, the ship proclaimed after it, the long tail announced.

## Scene 03 — Invisible engineering is failed engineering

The problem: the work is real and the story of it lives in commit logs and scrollback. A page written from memory is wrong by the next merge. Herald derives, never declares: every number a row in a ledger, every command one the station has today.

## Scene 04 — Four Moments of Proclamation

The model: four Moments, and every product passes through all of them. Pitch — a Dream must be argued: the deck family. Progress — a build in flight is not self-explaining: progress records. Success — shipping is not being known to have shipped: claims with evidence. Operations — the long tail nobody announces: notices.

## Scene 05 — Act II — The cast

Act II: the cast. Every station renders its own verdict; Herald renders none of them. It reads their ticket trees and tells their story.

## Scene 06 — One voice for the guild

The guild: Marshal runs the line, Atlas maps the terrain, Warden holds the one pull-request gate, Mason builds and ships, Doctor checks the vitals, Scribe keeps the team's memory, Steward keeps the estate. Herald reads every station's ticket tree and proclaims from it, and Scribe is its inward twin: Herald tells the world, Scribe tells the team.

## Scene 07 — Act III — Running the line

Act III: the mechanics. How a deck is authored, derived, checked, published and brought back current.

## Scene 08 — The repository is the source

Every deck source is tracked under presentations. The operator publishes the deck as a Claude Slides artifact and the poster as an HTML artifact; people view, comment and edit there. At the next refresh each wanted edit is re-applied by hand to the source it was published from. Nothing copies an artifact over a repository file, and Herald never calls claude.ai.

## Scene 09 — The refresh run

The refresh run: one command re-derives the facts, the Infographic Deck and the exports, each step only where an input hash moved. Every derived file carries a stamp naming its inputs' hashes and the tool versions, so a second run on unchanged inputs writes nothing and re-exports no PowerPoint. The browser is the pinned headless shell from the lock, and the fonts are bundled.

## Scene 10 — The check

The check judges structural drift only: a command, flag or path a page cites that the tree no longer has, a roster or verb list that moved, a retired capability shown live, a history marker, a derived file whose inputs changed. A count that moves with every merge is reported, never judged. It needs only the standard library and PyYAML, so it runs from a blobless clone; doctor runs it from its own checkout and holds the verdict.

## Scene 11 — Act IV — The product

Act IV: the product as it stands — the herald CLI and the surfaces of Moments two to four.

## Scene 12 — The herald CLI

The herald CLI is the sole public contract; pyforge herald is the same grammar. Its top-level commands are deck, progress, success, notice and scheduler. The deck verbs derive, check, publish to object storage and export; none of them reaches claude.ai. Every verb and argument is a row of the contract, and a meta-test holds the parser to it.

## Scene 13 — The megaphone

After the crew ships, Herald proclaims. A signed landing becomes a progress record and a draft success claim; the operator reviews and publishes the claim with its evidence links; a notice carries its migration path and deadline. One scheduled pass revalidates evidence and writes the weekly progress snapshot. The Pages site and the dossier are built from the tree.

## Scene 14 — Act V — Who it serves

Act V: who Herald serves and where it runs — offline by construction, on the Foundry Platform.

## Scene 15 — What each reader gets

The operator gets one command to refresh, one check to trust, and keeps the publish. The engineering lead gets decks that match the code. The reviewer gets a refresh as one readable change. The newcomer gets one deck per station in the same six acts. And it all runs offline: bundled fonts, a pinned browser, self-contained twins.

## Scene 16 — Act VI — The road ahead

Act VI: what comes next — now, next and later, and the creed.

## Scene 17 — Now, next, later

Now: the refresh run and the check bring every station deck and herald's docs pages to the present. Next: the operator publishes each deck and poster as Claude Artifacts and records each publish, and a weekly routine runs the check. Later: the foundry root rebuilds herald from its foundry seed and regenerates the decks from these tracked sources; this repository stays the control plane.

## Scene 18 — Make the factory seen

Close: invisible engineering is failed engineering. Herald exists so the Dream is argued before the work, the work is proclaimed after the ship, and every page about it is true on the day it was refreshed.
