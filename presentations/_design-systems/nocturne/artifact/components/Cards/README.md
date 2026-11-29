A `.card` is a surface-filled content block on `color-surface`: a kicker, a title, a body and an optional meta row.

- Build it from `.card` with `.card-kicker` (10px capitals in `color-accent`), `.card-title` (17px, heading face), `.card-body` (13px at 80%, grows to fill the card) and `.card-meta` (11px at 50%, a 13px inline icon beside a short text). You provide the text; the card sets its own padding (`space-3`) and gap (`space-2`).
- Lay cards out in a grid; the specimen uses three columns.
- Elevation is a utility: `.elev-sm` (`shadow-sm`, a quiet lift for list rows and inputs), `.elev-md` (`shadow-md`, cards and popovers sit here) and `.elev-lg` (`shadow-lg`, dialogs float above everything). On a dark ground elevation is an edge plus ambient darkness — never stack heavy shadows.
- Known gap, kept as the source has it: `.card-meta` text at 50% of `color-text` on `color-surface` measures 4.3:1, under the 4.5:1 floor. Keep meta rows short and non-essential.
