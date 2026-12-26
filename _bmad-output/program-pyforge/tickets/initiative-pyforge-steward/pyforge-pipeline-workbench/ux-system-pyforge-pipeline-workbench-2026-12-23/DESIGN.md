---
name: 'PyForge Pipeline Workbench console'
description: A calm, dense console for Kedro runs, in which colour is kept for the state of things.
status: draft
updated: "2026-12-25"
sources:
  - ../prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md
  - ../naming-pyforge-pipeline-workbench-2026-12-23/naming-pyforge-pipeline-workbench.md
  - ../../../../../../docs/dreams/pyforge-pipeline-workbench.md
  - ../../../../../../presentations/_design-systems/modernist/readme.md
colors:
  # Chrome: six greys and an ink. No hue.
  ground: '#F2F5F4'
  surface: '#FFFFFF'
  band: '#F1F4F3'
  sunk: '#E8EDEB'
  line: '#CDD5D2'
  line-strong: '#74807C'
  ink: '#14201C'
  ink-2: '#495651'
  on-ink: '#FFFFFF'
  # State: five hues. Each has a tint for its own notice.
  live: '#1B5AA0'
  live-tint: '#E5EEF8'
  well: '#1B6A3A'
  well-tint: '#E3F1E7'
  bad: '#AE241C'
  bad-tint: '#FBE9E7'
  attention: '#855000'
  attention-tint: '#FAEEDA'
  person: '#653A9B'
  person-tint: '#F0E8F9'
  # Dark mode, same names.
  ground-dark: '#0F1513'
  surface-dark: '#161D1B'
  band-dark: '#1B2321'
  sunk-dark: '#0B100F'
  line-dark: '#2E3936'
  line-strong-dark: '#7B8985'
  ink-dark: '#E6EDEA'
  ink-2-dark: '#A8B5B1'
  on-ink-dark: '#161D1B'
  live-dark: '#82B7F2'
  live-tint-dark: '#15283C'
  well-dark: '#6FC58F'
  well-tint-dark: '#15301F'
  bad-dark: '#FF9C92'
  bad-tint-dark: '#3D1D1A'
  attention-dark: '#EFB45B'
  attention-tint-dark: '#35270F'
  person-dark: '#C6A7F3'
  person-tint-dark: '#2B2140'
typography:
  title:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: 26px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  heading:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 26px
  body:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: 15px
    fontWeight: '400'
    lineHeight: 23px
  dense:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: 13px
    fontWeight: '600'
    lineHeight: 18px
  data:
    fontFamily: "'IBM Plex Mono', ui-monospace, monospace"
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 20px
rounded:
  none: 0px
  sm: 3px
  md: 6px
spacing:
  '1': 4px
  '2': 8px
  '3': 12px
  '4': 16px
  '5': 24px
  '6': 32px
  '7': 48px
  row-dense: 32px
  row: 40px
  touch: 44px
  measure: 68ch
  page: 1440px
# The next two groups are additions to the DESIGN.md key set.
elevation:
  flat: none
  overlay: '0 8px 28px rgba(8, 16, 13, 0.22)'
motion:
  settle: '160ms ease-out'
  arrive: '600ms ease-out'
components:
  button-primary:
    background: '{colors.ink}'
    foreground: '{colors.on-ink}'
    radius: '{rounded.sm}'
    typography: '{typography.label}'
  button-quiet:
    background: '{colors.surface}'
    foreground: '{colors.ink}'
    border: '{colors.line-strong}'
    radius: '{rounded.sm}'
  button-danger:
    background: '{colors.surface}'
    foreground: '{colors.bad}'
    border: '{colors.bad}'
    radius: '{rounded.sm}'
  state-mark:
    foreground: '{colors.ink}'
    typography: '{typography.label}'
  tag:
    foreground: '{colors.ink}'
    border: '{colors.line-strong}'
    radius: '{rounded.sm}'
    typography: '{typography.label}'
  fixed-four:
    background: '{colors.surface}'
    border: '{colors.ink}'
    typography: '{typography.data}'
  field:
    background: '{colors.surface}'
    foreground: '{colors.ink}'
    border: '{colors.line-strong}'
    border-changed: '{colors.ink}'
    border-invalid: '{colors.bad}'
    radius: '{rounded.sm}'
  notice:
    background: '{colors.surface}'
    foreground: '{colors.ink}'
    radius: '{rounded.sm}'
    typography: '{typography.dense}'
  table:
    background: '{colors.surface}'
    rule: '{colors.line}'
    row-height: '{spacing.row}'
    row-height-dense: '{spacing.row-dense}'
    typography: '{typography.dense}'
  graph:
    background: '{colors.surface}'
    node-border: '{colors.line-strong}'
    edge: '{colors.line-strong}'
    typography: '{typography.data}'
  node-list:
    background: '{colors.surface}'
    rule: '{colors.line}'
    row-height: '{spacing.row-dense}'
  log:
    background: '{colors.surface}'
    band: '{colors.band}'
    line-number: '{colors.ink-2}'
    typography: '{typography.data}'
  facts:
    rule: '{colors.line}'
    typography: '{typography.body}'
  copy-id:
    foreground: '{colors.ink}'
    action: '{colors.ink-2}'
    typography: '{typography.data}'
  open-in:
    foreground: '{colors.ink}'
    label: '{colors.ink-2}'
    typography: '{typography.label}'
  source-line:
    foreground: '{colors.ink}'
    rule: '{colors.line-strong}'
    typography: '{typography.label}'
  tabs:
    foreground: '{colors.ink-2}'
    foreground-current: '{colors.ink}'
    underline-current: '{colors.ink}'
  dialog:
    background: '{colors.surface}'
    radius: '{rounded.md}'
    shadow: '{elevation.overlay}'
  brand-slot:
    foreground: '{colors.ink}'
    typography: '{typography.heading}'
    height: '{spacing.5}'
---

# PyForge Pipeline Workbench console: visual system

These tokens and rules win over any picture of the console. Behaviour is in [EXPERIENCE.md](EXPERIENCE.md). The
components, drawn with these tokens in every state, are in [mockups/components.html](mockups/components.html).

## Brand & Style

The console looks like a well-kept logbook: ink on pale paper, ruled lines, figures in columns. A person reads
it for hours beside other work, and a reviewer prints it. Three rules make the look.

1. **Colour belongs to state.** Buttons, links, tabs and focus rings are ink. A hue on the page always means
   that a run, a node or a dataset is in some state, so a red mark is never competing with a red button.
2. **Dashed means "not vouched for".** A solid edge says the service fixed or saw the thing itself. A dashed
   edge says it was told, or cannot know: a reported run, an unpinned dataset, a lost run.
3. **Four things, always in the same order.** Commit, package lock, parameters, inputs. The same strip stands
   on the form, the live page, the receipt and the approval; the comparison lists the four in that order.

**What comes from the estate.** Archivo and IBM Plex Mono come from the estate's
[modernist system](../../../../../../presentations/_design-systems/modernist/readme.md); both carry the SIL Open Font
License, and their files are in that folder. Its red accent stays behind, because red here must mean "failed".
Its square corners and 2px rules stay behind too: they suit a slide, not a table of forty rows.

**The place for a brand.** `{components.brand-slot}` is a mark up to 24px square with a name beside it, in the top bar,
on the sign-in page and at the head of a printed receipt. It was drawn for a name of 5 to 11 letters, the range of the
five names in the first round of the [naming study](../naming-pyforge-pipeline-workbench-2026-12-23/naming-pyforge-pipeline-workbench.md). The name
is PyForge Pipeline Workbench (ruling 68), 24 letters in three words, so the slot changes (ruling 90): the full name
stands in one line from 760px up, and below that it has a row of its own, with the places in the row under it. There is
no shorter form for now. Nothing else in the design refers to a lamp, a stamp, a mill or a broadcast. A brand may bring one hue.
It may colour the mark and nothing else, and it must reach 3.0 against the top bar in both modes.

## Colors

**Chrome.** `{colors.ground}` is the page. `{colors.surface}` holds anything a person works on.
`{colors.band}` tints every second group of five log lines, so that the eye keeps its place while text moves.
`{colors.sunk}` holds code and a pressed control. `{colors.line}` divides; it carries no meaning.
`{colors.line-strong}` edges every control. `{colors.ink}` is text and action, `{colors.ink-2}` is second-rank
text.

**State.** Each hue answers one question.

| Token | It answers | Used for |
|---|---|---|
| `{colors.live}` | Is it going now? | A running run or node |
| `{colors.well}` | Did it end well? | Succeeded, done |
| `{colors.bad}` | Did the project's code, the run's container or a value fail? | Failed run or node, an invalid field, a destructive button |
| `{colors.attention}` | Did the service prevent it, end it or lose sight of it? | Refused, stopped, lost, an old page |
| `{colors.person}` | Must a person act? | Waiting, rejected, a voided approval |
| `{colors.ink-2}` | None of these | Requested, queued, cancelled, not reached |

**Contrast, computed from the values above.** The target is WCAG 2.2 level AA: 4.5 for text, 3.0 for the edge of
a control. Every pair passes in both modes. The lowest ratio of each foreground across the four grounds
(`surface`, `ground`, `band`, `sunk`):

| Foreground | Light, lowest | On its own tint | Dark, lowest | On its own tint |
|---|---|---|---|---|
| `ink` | 14.16 | 14.06 | 13.50 | 11.98 |
| `ink-2` | 6.49 | 6.44 | 7.57 | 6.72 |
| `live` | 5.88 | 5.94 | 7.64 | 7.14 |
| `well` | 5.60 | 5.68 | 7.68 | 6.82 |
| `bad` | 5.78 | 5.84 | 7.96 | 7.50 |
| `attention` | 5.64 | 5.82 | 8.67 | 7.84 |
| `person` | 6.74 | 6.69 | 7.81 | 7.33 |
| `line-strong` (edge) | 3.46 | not used | 4.40 | not used |
| `on-ink` on `ink` | 16.76 | not used | 14.41 | not used |

For `ink` and `ink-2` the tint column is the lowest over all five tints. `line` is below 3.0 on purpose and
never marks the edge of a control.

## Typography

Two families. **Archivo** says things; **IBM Plex Mono** holds anything a person might compare by eye: ids,
digests, figures, parameter names, log text. Plex Mono tells `0` from `O` and `1` from `l`, which matters when two
digests differ in one character.

| Role | Use |
|---|---|
| `{typography.title}` | One for each page: the name of the thing |
| `{typography.heading}` | Sections |
| `{typography.body}` | Sentences, receipt answers |
| `{typography.dense}` | Tables, notices |
| `{typography.label}` | Labels, buttons, state words, column heads |
| `{typography.data}` | Ids, digests, numbers, log lines, code |

- 13px is the smallest size anywhere. Sizes ship in `rem`, so that a reader's own setting scales them.
- Numbers in a table column sit in `data`, right-aligned, with a narrow no-break space between thousands.
- No text is set in capitals for style.
- The service serves the font files itself, from its own address. A page that has not loaded them yet shows
  the system face.

## Layout & Spacing

A 4px scale. Prose stops at `{spacing.measure}`; a page stops at `{spacing.page}`, except the watching page, which
uses the whole width. Rows are `{spacing.row}` high, or `{spacing.row-dense}` where a person scans many: runs,
versions, nodes. Under 760px a control that stands alone is at least `{spacing.touch}` high; one inside a line of text
is at least 32px. No target is under 24px anywhere.

There is no side bar. The graph and the log need the width, and the map is shallow enough for one bar and one row
of tabs. Breakpoints are in [EXPERIENCE.md](EXPERIENCE.md#information-architecture).

## Elevation & Depth

Surfaces are flat (`{elevation.flat}`) and separated by a rule. Only something that covers the page has
`{elevation.overlay}`: a menu or a dialog. In dark mode the overlay also gets a `{colors.line-strong}` edge, because a
shadow does not show there.

## Shapes

Controls have `{rounded.sm}`, dialogs `{rounded.md}`, and tables, logs and the strip of four
`{rounded.none}`. Nothing is a pill.

The marks carry state by shape first:

| Shape | Meaning | States |
|---|---|---|
| Circle | The ordinary path of a run | Requested, queued, running, succeeded, cancelled |
| Square | It broke, or was kept from running | Refused, failed, stopped |
| Diamond | A person decides | Waiting, rejected |
| Dashed outline | The service cannot vouch for it | Lost, not reported, unpinned |

A filled mark means that the run went as far as it could; an outline means that it has not run, or did not finish.

## Components

Sixteen, and everything on the map is made of them. "Slot" marks a component where an optional part plugs in; what
may plug in is in [EXPERIENCE.md](EXPERIENCE.md#optional-parts).

- **Button.** `{components.button-primary}`, one for each page; `{components.button-quiet}` for the rest;
  `{components.button-danger}` for an act that ends or removes something. Height 36px. Hover: the primary goes to
  `{colors.ink-2}`, the others to `{colors.band}`. Pressed: `{colors.sunk}`. Focus: a 2px `{colors.ink}` ring, 2px
  away from the edge. Busy: the label changes ("Starting…") and the width stays. A button that cannot be used is not
  greyed; it is absent, and a sentence stands in its place.
- **State mark.** `{components.state-mark}`: a 16px shape, then the word, then the reason if there is one. The shape
  takes the state's hue; the word stays ink. 20px at the head of a run.
- **Tag.** *Slot: where it ran.* `{components.tag}`: a word that qualifies a thing. No hue. Solid edge: Latest,
  Replay of 418, Keeps no data, Changed, Checked. Dashed edge: On Dagster, On Airflow, Reported, Type inferred,
  Suggested.
- **Strip of four.** `{components.fixed-four}`: four cells between two 2px ink rules, in the fixed order. Each cell
  holds a label, a value and one line of detail. The upper rule is dashed until the four are fixed, and stays dashed
  for a reported run.
- **Field.** `{components.field}`: label, plain-language help with the type, control. Changed: a 3px ink bar at the
  left, the old value underneath and a way back to it. Invalid: a 2px `{colors.bad}` edge, the mark and a sentence.
- **Notice.** `{components.notice}`: a bar inside the page with a 4px edge in the state's hue, that hue's tint, a bold
  first sentence and at most two actions. It stays until the reader dismisses it or its cause ends. There are no
  toasts.
- **Table.** `{components.table}`: a caption, a head, rules between rows, no vertical rules. The first column links to
  the thing. The current sort shows an arrow and says it in words. Under 760px a row becomes a block of label and
  value.
- **Graph and list.** `{components.graph}` and `{components.node-list}`, always as a pair with one switch. The graph:
  boxes of 188 by 44px with a mark, a name and a time; datasets as plain `data` text between them. Running, failed,
  stopped: a 2.4px edge in the state's hue. Not reached, not reported: a dashed edge. The list: the same facts in
  running order.
- **Log.** *Slot: a link to a log kept elsewhere.* `{components.log}`: line number, time, level, text. A warning or an
  error has the word and a 3px edge in its hue. Node starts and ends are rows of their own, set in `label`.
- **Facts.** *Slots: held in, shown in.* `{components.facts}`: a question at the left, its answer at the right, a rule
  between pairs. The receipt is made of them. An answer that a person or a program wrote carries its origin after
  it, behind a 2px rule: "Written by Mirela, 3 Nov 2027".
- **Copyable id.** `{components.copy-id}`: a short id with a copy button. The short form is 7 characters for a commit
  and 12 for a digest; the button and the printed page give the whole.
- **Open in.** *Slot: links out.* `{components.open-in}`: one line of links to other tools, each with an arrow. With no
  part on, the line is absent and nothing takes its place.
- **Source line.** *Slot: at the head of a dashboard.* `{components.source-line}`: "Made from", the versions and the run,
  each a link, and the way back to the project. It heads every dashboard the product runs, and stands at the foot of
  every sheet and slide of an export.
- **Tabs.** *Slot: Dashboards.* `{components.tabs}`: links with a 2px underline on the current one.
- **Dialog.** `{components.dialog}`: for confirming one act. Never a form, never on top of another dialog.
- **Top bar.** The brand slot, two or three places, the find box, help and the person's own page. In release Run it
  holds only what works: the name, Projects, Runs from the first page of runs on, and the person's page (ruling 89). It
  does not stick to the top while a page scrolls.

## Do's and Don'ts

| Do | Don't |
|---|---|
| Put the word beside every mark | Let a shape or a hue stand alone |
| Keep hue for state | Colour a button, a link, a tab or a heading |
| Show the four in their fixed order | Reorder them to suit one page |
| Use a dashed edge for what the service was only told | Use dashes for decoration |
| Let tables be dense and prose be roomy | Put a card round every group |
| Say "as of 09:42:31" when the page is old | Dim or blur the page and leave the reader to guess |

## Motion

Two movements exist. `{motion.settle}` is for a menu or a dialog that opens. `{motion.arrive}` is a single fade of a tint
behind a node, a row or a line that has just changed. Nothing loops: a running run has a still mark and a clock that
counts. With reduced motion asked for, both durations are zero.

## What an install may change

| May change | May not change |
|---|---|
| The name and the mark in the slot, and one hue for the mark | Any state's word, shape or hue |
| Light, dark or as the system says, for each person | The four and their order |
| Regular or dense rows, for each person | The type families, sizes and contrast |

A theme is a set of token values, not a style sheet. The service refuses a value that breaks a contrast figure
above.

## How far the look reaches into a dashboard

A Vizro dashboard is a program of its own with a light and a dark theme, a replaceable style sheet and custom CSS. The
product gives it a style sheet made from the tokens: ground, surface, ink, lines, type families and radius, in both
themes. It gives no state hues, because a chart that used them would seem to report states. How a dashboard's own
parts behave, and whether they meet the contrast figures above, stays with the dashboard.

## Print

A receipt prints on white in ink. Marks keep their shapes and words. Ids print whole. Navigation, buttons, the log
and the graph stay behind; the node list prints.
