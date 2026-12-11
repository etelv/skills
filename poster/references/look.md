# The Poster look

Measurements are for a 900px-wide card. Draw at 2x and downsample (see `pillow.md`).

## Colour

| Token | Value | For |
|---|---|---|
| ground | `#16161E` | everything under the slab |
| block | `#2C2C3A` | dark tiles, odd table rows |
| block alt | `#22222E` | even table rows |
| white | `#FFFFFF` | light tiles, the #2 podium block, titles |
| ink | `#232734` | text on white and yellow |
| muted | `#828292` | labels on white |
| subtle | `#9696A6` | footer, positions in table rows |
| chip | `#1A1C28` | behind game-coloured text (levels, prestiges) |
| target | `#F7BA24` | the target strip and the pinned "you" row |

- The **accent** is the game's or the card's own colour. Run it through `tone()` first: pale accents (aqua, yellow, white-ish) are deepened until white text holds on them, and yellows lean toward amber on the way down because a darkened yellow turns olive.
- The **deep accent** is the accent darkened 45%. Tiles cycle white, block, deep accent by `(column + row) % 3`, so no two neighbours share a fill.
- **Game colours** (Minecraft chat colours, rank colours) were picked for dark backgrounds. Show them on a dark chip or a dark row. On white, darken the pale ones; on an accent block, drop them and use white.
- Rank tags are pills in the rank's colour with a 2px white ring, text white or ink by luminance.

## Slab (0 to 304)

- The scene art scaled to cover the top 304px, then the accent at 92% opacity as a polygon `(0,0) (900,0) (900,220) (0,290)`, then a band in the deep accent from `(0,290) (900,220)` down to `(900,234) (0,304)`.
- Title: Barlow Condensed ExtraBold, uppercase, white, up to 120px (shrink to fit, minimum 56), baseline 150 at x 40, soft blurred shadow.
- Line under it at baseline 196: name (30px white), rank pill, then the context (mode, "player profile", "guild leader") uppercase in the accent lightened 60%. Leave the name out when it already is the title.
- Level row at baseline 247: chip, a 220 x 12 bar (white fill on the accent darkened 40%), caption in SemiBold 20.
- Subject: full-body skin 300px tall, right edge 60px in, top at 20, so its feet land in the grid.

## Grid (from 330)

- 36px side gutters, 12px gaps, 4 columns, tiles 104px tall, radius 6.
- Headline: 2x2 block in the accent. Label SemiBold 26 at +48, rank `#12` ExtraBold 30 right-aligned, value ExtraBold up to 118 at +168.
- Tiles: label SemiBold 18 uppercase at +30, rank SemiBold 18 at the right (accent on white, white elsewhere), value ExtraBold up to 54 at +88, shrinking to fit.
- Fill order: the two cells right of the headline on rows 0 and 1, then full rows of four. A short last row stretches its tiles evenly; a single tile pulls the last tile of the row above down with it.
- Pick the headline deliberately: the stat the card's board ranks (wins, kills); for a guild or clan with no board, its size (members, level).

## Target strip

64px tall, full width, 12px under the grid. Yellow with ink: "N TO PASS NAME" in ExtraBold 32 on the left, "#12 ON THE X BOARD" in SemiBold 24 at the right in yellow darkened 55%. Top of the board: "TOP OF THE BOARD". Not ranked: a dark block, "NOT ON THE X BOARD YET" in white.

## Boards

- Podium under the slab: three blocks in the order 2, 1, 3, widths 30/40/30%, heights 250, 214, 190 (bottoms aligned). #1 accent, #2 white, #3 deep accent. `#1` ExtraBold 58 top left; the skin stands inside the block's right edge; rank pill, name (30) and "VALUE UNIT" (SemiBold 22) bottom left. Without skins the podium is 200 tall; with faces only, 200 with the face at 84px.
- Rows 4 to 10: 54px blocks, 8px apart, alternating block and block alt. Position centred at x 76 (subtle, 30), face 32px, level chip, rank pill, name 28, value 32 right-aligned.
- The viewer's row, when they're off the page: pinned 8px under the table, yellow, with a `YOU` pill.

## Mascots

Small pixel sprites about 63px tall, two at most, standing on the top edge of the grid to the right of the headline (on a board, on top of the #3 block), never overlapping each other or the title. Scale pixel art with nearest-neighbour.

## Footer

The logo 22px tall at x 36, 50px from the bottom; on the right, "/COMMAND · DATE · DOMAIN" in SemiBold 18 uppercase, subtle. No bar behind it.
