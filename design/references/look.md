# The look

Soft and dark, like the Claude desktop app, with a little of macOS's roundness. Neutral grays, white text, colour only where it means something. Each rule below came from a correction the user made.

## Surfaces

Surfaces are told apart by **fill, never outlines**. From darkest to lightest:

| Token | Value | For |
|---|---|---|
| `--base` | `#101010` | the window behind the panes |
| `--panel` | `#161616` | a well inside a card, code blocks |
| `--bg` | `#1a1a1a` | the panes themselves: sidebar, main view, side panel, all the same |
| `--raised` | `#222222` | cards, dialogs, the message box, chips, the user's chat bubble |
| `--popover` | `#242424` | menus, dropdowns, popovers, toasts |
| `--selected` | `#2c2c2c` | text fields, selected rows, an open tab |
| `--button` | `#3a3a3a` | the primary button, switch and checkbox wells |

Hairlines (`--border`) only divide the app's main areas inside a pane: pane headers and rows in a list or settings card. Never put a border around a card, a button or a field.

## Colour

- Neutral grays and white only. The accent is `#d6d6d6`. **No orange, anywhere.**
- Colour carries meaning only:
  - green: added, success;
  - red: removed, destructive;
  - amber: modified, warning, waiting on you;
  - blue: changed lines in diffs, links.
- Counts and badges are neutral: a gray pill with a bold white number (`.count-pill`), never coloured.
- Body text is `#e3e3e3`; secondary text is `#a0a0a0`. The old `#8b8b8b` failed contrast on `--selected` (4.2:1, under the 4.5:1 minimum).
- A tint is fine only when it labels something (like a family colour for related items). Keep it off the state colours.

## Corners

| Radius | For |
|---|---|
| 6 | small tags, row tools, icon tiles |
| 8 | controls (buttons, fields) and rows |
| 12 | menus and popovers |
| 14 | cards and the panes of the window |
| 18 | dialogs and chat bubbles |
| 20 | the message box |
| 999 | chips, pills and pill-shaped tab tracks |

## Type

- The system sans (`-apple-system`) for UI, at 13px for most text, 12px for secondary, 11px for small print. Titles 18 to 20px, weight 600.
- JetBrains Mono, with no ligatures, for code, paths, branch names, hashes and diff stats.
- Labels are sentence case: no `text-transform: uppercase`, no tracked small caps, no Title Case on buttons.
- Numbers that line up use `font-variant-numeric: tabular-nums`.
- Desktop apps run at zoom 1.2 by default; check sizes at that zoom.

## Controls

**Buttons**
- Filled, never outlined, never bright white.
- 24 to 28px tall and sized to their content: never stretched to fill a row.
- Kinds: `.btn` is a gray fill for most actions; `.btn.primary` is a lighter gray, one per view; `.btn.danger` is muted red `#b5473f` with white text; `.btn.ghost` has no fill until hovered.
- Related actions sit in one joined group (`.btn-group`, e.g. Commit | Commit & Push), all the same height.
- Low-value actions are icon-only with a tooltip. The main ones keep a text label.
- Close is an × icon button with a "Close (Esc)" tooltip, never a boxed `Esc` key.

**Fields and switches**
- Text fields are a `--selected` gray well with a thin ring only while you type.
- Dropdowns are the app's own select (a gray field with a chevron), never the native one.
- Checkboxes are 14px filled wells: `#5a5a5a` with a thin light tick when on, never a white fill.
- Toggles are a 30×18 switch: light gray `#d6d6d6` with a dark knob when on, dark with a gray knob when off.
- View switches (Preview / Diff) are a segmented control: a filled track with the selected side raised in it, icons only, the name in the tooltip.

**Icons and keys**
- Icons are thin-stroke monochrome SVG (1.2 to 1.4 stroke, round caps), muted by default.
- Disclosure uses chevrons, not triangles. Folders are gray outlines.
- Key hints are plain muted text (`↵ open · Esc close`), not boxed keycaps, and never inside a button's label; put the key in the tooltip.

## Layout

- **Panes float.** The sidebar, main view and side panel are rounded (14px) panes on `--base`, 8px apart and 8px in from the window's edges. They're all the same solid `--bg`: no glass, no blur, no gradient on the window behind them. The status bar sits on `--base` under the panes, with no fill or line of its own.
- **Resize handles** are the 8px gaps between panes. A thin line shows in the gap on hover; never leave an invisible hot zone.
- **Sidebars:**
  - Search stays at the bottom of the sidebar, next to settings.
  - Nested rows line their text up under the parent's text.
  - Group titles (owners, organisations) are muted and semibold, with their chevron at the end.
- **Cards group things.** A side panel's sections are cards (`--raised`, 14px), not blocks between hairlines.
- **Settings pages** follow System Settings:
  - a side list of sections, each with a thin icon in a 22px tile (`--selected`, lighter when selected);
  - a search field above the list;
  - one card per section, with hairlines only between its rows;
  - a label and muted description on the left of each row, the control on the right.
- **Hide indicators that say nothing** (no dot for an idle item), but keep their space when a status can appear, so text doesn't jump.
- **Growth:** things grow up to a limit, then scroll (a message box up to 40% of the window).
- **Popups and dialogs** are centred with margins, never `translate(-50%)`.
- **Menus** stay on screen, switch submenus with hover intent, and clamp long descriptions to two lines.
- **Widths:** check narrow and full-screen. Toolbars wrap, side panels stack, and nothing overflows into the next pane.
- **Columns:** headers line up exactly with the content under them.

## Motion

- **Menus and popovers:** in from 96% scale over 150 ms, out over 120 ms, with `transform-origin` at their trigger.
- **Dialogs:** from 98% over 180 ms.
- **Backdrops:** fade.
- **Icon swaps** (copy → ✓): sharpen and grow in from 60%.
- **Buttons and rows:** give to 97% on press.
- Ease out, make exits shorter than entrances, no bounce, never tween while dragging. Everything stops under reduced motion.

## Feedback

- **Toasts:** at most two, small, gone in a few seconds, sliding out smoothly. Repeats merge (×N). A bell keeps the history.
- **Status** is a mark, never a word; the word goes in the tooltip. Working is a small cycling glyph, waiting on you an amber dot, and unseen results make a title bold.
- **Confirmations:** ask before anything destructive or outward-facing (push, publish, delete), or offer Undo.

## What the user turned down

These looked right on paper and were reverted. Don't bring them back unless asked.

- **A translucent, blurred sidebar ("glass")**, and any gradient on the window behind the panes. They read as smudges.
- **Search at the top of the sidebar.** It belongs at the bottom.
- **Text bigger than the app's own sizes.** "Not that much bigger, do it like ours."
- **Title case** on buttons and titles, a system accent colour, and borders on glass surfaces. These are Apple guideline items that the house rules override.
