# Agentic AI across the software lifecycle — a deck

A field guide for engineers on **agentic AI across the SDLC**, grounded in
the open-source [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD). Built as
a self-contained **React + Vite** presentation app.

The deck walks six acts: the case for change → spec-driven development → choosing a
framework → the BMAD agent team → the four phases → scale, governance & ecosystem.

## What is in this folder

| Artifact | Where | What it is |
| --- | --- | --- |
| React + Vite deck | `src/`, `index.html` | The presentation app: fit-to-viewport stage, overview, presenter view, URL-hash deep links. |
| Deck prototype | `project/Agentic SDLC.dc.html` | The tracked source of every slide; `npm run extract` derives the React fragments from it. |
| Lexicon posters | `project/Lexicon Poster.dc.html`, `project/Lexicon to PyForge.dc.html` | Two standalone posters for the seven-noun Lexicon and its PyForge worked example. |
| Marp twins | `project/Agentic SDLC.marp.md`, `src/marp/` | The Marp deck, executive summary, infographic and narration, and the standalone infographic HTML. |
| PowerPoint twins | `src/pptx/` | The deck and the infographic as `.pptx`. |

The deck is a worked example, not a station deck: it has no `facts.yaml`, and `herald deck currency`
holds it to the fleet's current command, flag and task names only. It teaches the BMAD Method's
current vocabulary: AiDD, the `bmad-build`, `bmad-build-auto`, `bmad-agent-po`, `bmad-agent-pm`,
`bmad-agent-architect`, `bmad-deep-recon`, `bmad-review` and `bmad-project-context` skills (each under
`.agents/skills/`), and the persona team of Mary, John, Sally, Winston, Amelia and Sofia. `UPDATE-PLAN.md` lists the old and new names.

Fonts (Space Grotesk, IBM Plex Sans, IBM Plex Mono; SIL OFL 1.1) are bundled: the React app takes them
from `@fontsource`, and the prototype and posters carry them inline. No page loads a remote font.

## Refreshing the deck

Edit `project/Agentic SDLC.dc.html` (or a poster) in the repository, then re-derive:

```bash
cd presentations/agentic-sdlc && npm run extract     # fragments + manifest from the prototype
pixi run -e pyforge-guild deck-currency -- --json --deck agentic-sdlc   # expect verdict current
```

Published Claude Artifacts are where people view, comment and edit; an edit made there comes back by
hand at the next refresh (`herald deck hand-merge`, `herald deck record-publish`). Publishing is the
operator's act.

## Quick start

```bash
npm install
npm run dev      # http://localhost:5173
```

Build a static bundle and preview it:

```bash
npm run build    # → dist/
npm run preview
```

The build in `dist/` is fully static and self-contained — host it anywhere, or open
`dist/index.html` from disk. Chapter-banner images are bundled locally, so it works
offline, fonts included.

## Presenting

| Key | Action |
| --- | --- |
| `→` · `Space` · `PgDn` | Next slide |
| `←` · `PgUp` | Previous slide |
| `Home` · `End` | First / last slide |
| `O` | Overview grid (click a thumbnail to jump) |
| `S` | Presenter view — current + next slide, speaker notes, timer |
| `F` | Fullscreen |
| `?` | Keyboard cheat-sheet |
| `Esc` | Back to the deck |

The current slide is reflected in the URL hash (`#/12`), so any slide is
deep-linkable and survives a reload. **Print to PDF** from the browser to export
(deck chrome is hidden in print).

## How it's structured

Each slide is authored at 1920×1080 in the prototype. Rather than
hand-transcribe hundreds of inline style rules into JSX (error-prone), the slide
markup is extracted mechanically and rendered inside a real React deck engine.

```
scripts/extract-slides.mjs   Parses the prototype → per-slide HTML + manifest
                             (also localizes the four remote banner images and
                             converts the drag-drop <image-slot> to a placeholder)
src/slides/
  fragments/*.html           One 1920×1080 slide body per file (generated)
  manifest.json              id, label, speaker notes, background (generated)
  index.js                   Loads fragments (?raw) + metadata into a slides array
src/deck/
  Deck.jsx                   Main view: fit-to-viewport stage, progress, chrome
  Slide.jsx                  Scales a slide's 1920×1080 frame by a given factor
  useDeck.js                 Navigation, keyboard shortcuts, URL-hash sync
  useFit.js                  Contain-fit scale from a ResizeObserver
  Overview.jsx               Thumbnail grid of all slides
  Presenter.jsx              Speaker view with notes + timer
  HelpOverlay.jsx            Shortcut cheat-sheet
  deck.css                   Deck chrome styling
public/assets/banners/       The four chapter banners, bundled locally
project/                     The tracked prototype, posters and Marp twin (source of truth)
```

### Regenerating slides

When the prototype in `project/Agentic SDLC.dc.html` changes, re-run the extractor:

```bash
npm run extract
```

This rewrites `src/slides/fragments/` and `manifest.json` from the prototype so the
React app stays in sync — the slide content lives in one place.

## Notes

- **Banners** were downloaded from the article series and committed under
  `public/assets/banners/` so the deck is offline- and export-safe.
- **The "See it in action" slide** has three placeholder panels. Drop real
  screenshots into `public/assets/` and reference them in the prototype's
  "In action" section (then `npm run extract`) to fill them in.
