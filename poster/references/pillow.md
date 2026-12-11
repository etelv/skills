# Rendering with Pillow

What made the Peppermint cards crisp and fast. `scripts/poster.py` follows all of it.

- **Draw at 2x, downsample once.** Pillow's shapes have no antialiasing. Keep layout in 1x units, multiply by 2 when drawing, and `resize(..., LANCZOS)` at the end. A Canvas class that scales every call keeps callers out of pixel maths.
- **Baselines, not boxes.** Draw text with `anchor="ls"` and position by baseline. Different fonts then line up without per-font offsets.
- **Per-glyph fallback.** Barlow Condensed has no stars, skulls or other symbols that game levels use (`✫ ✪ ☠ ❈`). Draw character by character, and use a symbol font (Noto Sans Symbols 2, or DejaVu Sans) for any character the main font renders as its `.notdef` box; compare the glyph's mask with the mask of a private-use character to tell.
- **Shrink to fit.** Every title, name and value gets a maximum width and a minimum size; loop the size down until it fits. Long usernames and 7-digit values are the normal case, not an edge case.
- **Soft shadow for text on art.** Stamp the text in near-black at 65% on a separate layer, offset a few percent of the size, blur it, composite, then draw the text on top. Only text that sits on scene art gets one.
- **Pixel art stays blocky.** Scale sprites, faces and scenes with `NEAREST`; skin renders from a renderer service with `LANCZOS`.
- **Pale colours.** Keep a `tone()` for accents and a `readable()` that darkens pale chat colours on white. Never trust a game's colour to read on your fill.
- **Speed.** A card takes 150 to 300 ms. Cache the PNG per subject for a minute or so, and render in a worker thread (`asyncio.to_thread`) so the bot's event loop stays free. It isn't worth porting to another language: the waiting is on the database and skin fetches.
- **Preview script.** Keep a script that renders every card kind from fixtures, including a long name, a zero-stat player, a rainbow prestige and a pale accent, and look at all of them after a change.
