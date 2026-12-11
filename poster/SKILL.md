---
name: poster
description: Design and render image cards in the user's Poster style: a slanted colour slab with a huge condensed title, a bento grid of solid blocks with one oversized headline number, a yellow "next target" strip and little pixel mascots. Use this whenever you build or restyle a generated image a bot or app posts (Discord stats cards, leaderboards, podiums, profile cards, share images, recap or "wrapped" cards, season or event results), render cards with Pillow, or the user says "poster style", "make it like the peppermint cards", "make the card look better" or "it looks too basic", even if they don't say "poster".
---

# Poster

The user's image cards are posters: loud, blocky and readable from across the room. They picked this look over four other directions after seeing a competitor's soft white cards and deciding they didn't want to look like them. Every rule here came from that round or from a correction they made. Follow it the first time.

Their taste is settled, so don't ask for a vibe or a palette. Read `references/look.md` and build.

## What makes it a poster

- **Slab.** The top 300px is the card's colour, slanted at the bottom (lower on the left), over a sliver of the game's scene art. The title sits on it in huge uppercase condensed type with a soft shadow.
- **Subject.** The player's full-body skin (or the thing the card is about) stands at the right, overlapping the slab's edge into the grid.
- **Bento.** One headline stat fills a 2x2 block in the card's colour with a number up to 118px. Everything else is a solid block: white, dark, or deep accent, never two of the same next to each other.
- **Target strip.** A full-width yellow block says what to chase next ("143 TO PASS DINNERBONE") with the board position on the right.
- **Mascots.** Two small pixel sprites stand on top of the grid. The user loves them; keep them on every card that has them.
- **Footer.** The brand logo bottom left; the command, date and domain bottom right, in small uppercase.

## Never

- White sheet cards with grey tiles on a darker lip, a coloured header band, small grey caps labels over big rounded numbers, a dark footer bar. That's the look the user rejected for being a copy of a competitor's.
- Rounded heavy display fonts (Fredoka, Lilita One, Nunito Black for numbers). Numbers and titles are Barlow Condensed ExtraBold.
- Outlines, drop shadows on blocks, gradients other than the scene under the slab, rounded pill-shaped tiles. Blocks are 6px-radius rectangles.
- A tile alone on the last row, stretched across the whole card. Pull one tile down from the row above so the last row has two.
- Card-specific stats that belong to one game shown as their own top-level command or card when they could be a block or a button on that game's card.

## Building one

If the project already renders cards (look for a `render/` package, a `kit.py`, a Canvas helper), restyle through its shared helpers, not per card.

Otherwise, or to mock one up, use the bundled script. It takes a JSON spec and writes a PNG:

```bash
python3 <skill-dir>/scripts/poster.py spec.json card.png --fonts <dir>
```

It downloads Barlow Condensed and Noto Sans Symbols 2 into `--fonts` on first run (Pillow is the only dependency). The spec:

- `kind`: leave out for a stats card, `"board"` for a leaderboard.
- `title`, `subtitle`, `name`, `tag` (`{text, color}`, a rank pill), `accent` (hex), `footer`, and `logo` (an image path) or `brand` (text).
- `level`: optional, `{text, color, progress, caption}`. A chip with game-coloured text, a slim bar and a caption.
- `scene`, `skin`, `mascots`: optional image paths.
- Stats cards: `stats` is a list of `{label, value, rank}`. The first entry is the headline block. `race` is `{headline, detail}` for the target strip.
- Boards: `rows` is a list of `{position, name, value, tag, face, skin}`; `skin` is used on the podium (positions 1 to 3). `you` is a pinned yellow row. `unit` is appended to podium values.

Read `references/look.md` for the measurements and colour rules, and `references/pillow.md` before writing your own renderer.

## Check it

Render it with real-looking data and look at the PNG before showing it: a long name, a zero-stat player, a pale accent (aqua, yellow) and a card with many stats. Fix overlaps, clipped text and lonely tiles. Then show the image itself, never only its path.

## Showing options

When the user asks to see designs, render 3 to 5 that really differ in layout and attitude, not just colour, with the same data, each at the same width. Name each in a line, then recommend one in a sentence. When they pick one, show it across several card kinds (stats, profile, board, podium) before building it in.
