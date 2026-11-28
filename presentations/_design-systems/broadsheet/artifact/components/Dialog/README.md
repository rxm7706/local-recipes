# Dialog

A modal at the top elevation: `.dialog-backdrop` (a fixed, neutral-900 scrim at 50%) holding a `.dialog` surface at `--shadow-lg`.

Build it as `.dialog-backdrop` > `.dialog[role="dialog"][aria-modal="true"]` with `aria-labelledby` pointing at `.dialog-title`, then `.dialog-body` and `.dialog-actions` (buttons right-aligned: a `.btn-secondary` to cancel, a `.btn-primary` to confirm). The surface is `--color-surface` with `--radius-lg`, max 440px wide.

You supply the title, the body copy and the buttons; opening, closing and focus management are yours — the system ships no script for it. The preview pins the backdrop inside a frame so the card can show it; in a real page the backdrop covers the viewport.
