#!/usr/bin/env python3
"""Render a Poster-style stats card or leaderboard from a JSON spec.

Usage: poster.py SPEC.json OUT.png [--fonts DIR]

Needs Pillow and the two Barlow Condensed weights (ExtraBold, SemiBold) in the fonts
directory; fetch_fonts() downloads them there when they're missing. See SKILL.md for
the spec format.
"""
import argparse
import colorsys
import json
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2
W = 900
GROUND = (22, 22, 30)
BLOCK = (44, 44, 58)
BLOCK_ALT = (34, 34, 46)
INK = (35, 39, 52)
WHITE = (255, 255, 255)
MUTED = (130, 130, 146)
SUBTLE = (150, 150, 166)
CHIP = (26, 28, 40)
TARGET = (247, 186, 36)
SLAB = 304
GX, GAP, TILE, COLUMNS, GRID_TOP = 36, 12, 104, 4, 330
CELL = (W - 2 * GX - (COLUMNS - 1) * GAP) / COLUMNS
FONTS = {
    "BarlowCondensed-ExtraBold.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/barlowcondensed/BarlowCondensed-ExtraBold.ttf",
    "BarlowCondensed-SemiBold.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/barlowcondensed/BarlowCondensed-SemiBold.ttf",
    "NotoSansSymbols2-Regular.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/notosanssymbols2/NotoSansSymbols2-Regular.ttf",
}
SYMBOLS = "NotoSansSymbols2-Regular.ttf"


def fetch_fonts(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for name, url in FONTS.items():
        if not (folder / name).exists():
            urllib.request.urlretrieve(url, folder / name)


def covers(font: ImageFont.FreeTypeFont, char: str) -> bool:
    """A glyph the font lacks renders as its .notdef box, the same mask as any other missing glyph"""
    return char.isspace() or bytes(font.getmask(char)) != bytes(font.getmask(""))


def darken(c, f):
    return tuple(max(0, int(v * (1 - f))) for v in c)


def lighten(c, f):
    return tuple(min(255, int(v + (255 - v) * f)) for v in c)


def luminance(c):
    return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255


def tone(accent):
    """Deepen pale accents until white text holds on them; yellows lean amber so they don't go olive"""
    h, l, s = colorsys.rgb_to_hls(*(v / 255 for v in accent))
    while luminance(accent) > 0.56 and l > 0.05:
        l -= 0.02
        if 0.09 < h < 0.19:
            h -= 0.006
        accent = tuple(round(v * 255) for v in colorsys.hls_to_rgb(h, l, s))
    return accent


def rgb(value):
    if isinstance(value, str):
        value = value.lstrip("#")
        return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))
    return tuple(value)


class Canvas:
    def __init__(self, width, height, fonts: Path):
        self.width, self.height = width, height
        self.image = Image.new("RGBA", (width * S, height * S), (*GROUND, 255))
        self.fonts = fonts

    def font(self, size, weight="ExtraBold"):
        return ImageFont.truetype(str(self.fonts / f"BarlowCondensed-{weight}.ttf"), round(size * S))

    def block(self, box, fill, radius=6, alpha=255):
        layer = Image.new("RGBA", self.image.size)
        ImageDraw.Draw(layer).rounded_rectangle([round(v * S) for v in box], radius=radius * S, fill=(*fill, alpha))
        self.image.alpha_composite(layer)

    def polygon(self, points, fill, alpha=255):
        layer = Image.new("RGBA", self.image.size)
        ImageDraw.Draw(layer).polygon([(x * S, y * S) for x, y in points], fill=(*fill, alpha))
        self.image.alpha_composite(layer)

    def glyphs(self, text, size, weight):
        """Each character with the font that draws it: Barlow has no stars or skulls, so those fall back"""
        main = self.font(size, weight)
        symbols = ImageFont.truetype(str(self.fonts / SYMBOLS), round(size * S))
        return [(char, main if covers(main, char) or not covers(symbols, char) else symbols) for char in text]

    def measure(self, text, size, weight="ExtraBold"):
        return sum(font.getlength(char) for char, font in self.glyphs(text, size, weight)) / S

    def fit(self, text, width, size, weight="ExtraBold", minimum=16):
        while size > minimum and self.measure(text, size, weight) > width:
            size -= 1
        return size

    def text(self, xy, text, size, color, weight="ExtraBold", anchor="left", shadow=False):
        """Baseline-anchored text; returns its width"""
        glyphs = self.glyphs(text, size, weight)
        width = sum(font.getlength(char) for char, font in glyphs) / S
        x = xy[0] - (width if anchor == "right" else width / 2 if anchor == "center" else 0)

        def stamp(draw, dx, dy, fill):
            cursor = (x + dx) * S
            for char, font in glyphs:
                draw.text((cursor, (xy[1] + dy) * S), char, font=font, fill=fill, anchor="ls")
                cursor += font.getlength(char)

        if shadow:
            layer = Image.new("RGBA", self.image.size)
            stamp(ImageDraw.Draw(layer), size * 0.04, size * 0.07, (8, 10, 20, 170))
            self.image.alpha_composite(layer.filter(ImageFilter.GaussianBlur(size * 0.08 * S)))
        stamp(ImageDraw.Draw(self.image), 0, 0, (*color, 255))
        return width

    def pill(self, xy, text, color, size=14):
        """A rank or tag: a filled pill whose vertical middle sits on xy[1]"""
        width, height = self.measure(text, size) + size * 1.2, size * 1.65
        x, top = xy[0], xy[1] - height / 2
        self.block((x - 2, top - 2, x + width + 2, top + height + 2), WHITE, radius=round(height * 0.32 + 2))
        self.block((x, top, x + width, top + height), color, radius=round(height * 0.32))
        ink = INK if luminance(color) > 0.62 else WHITE
        self.text((x + width / 2, top + height / 2 + size * 0.36), text, size, ink, anchor="center")
        return width

    def paste(self, path, xy, height, pixel=True):
        art = Image.open(path).convert("RGBA")
        width = art.width * height / art.height
        art = art.resize((round(width * S), round(height * S)), Image.NEAREST if pixel else Image.LANCZOS)
        self.image.alpha_composite(art, (round(xy[0] * S), round(xy[1] * S)))
        return width

    def finish(self, out):
        self.image.resize((self.width, self.height), Image.LANCZOS).convert("RGB").save(out)


def slab(c: Canvas, spec, accent):
    """Slanted accent block over the scene; a sliver of the scene shows under the slant"""
    if spec.get("scene"):
        art = Image.open(spec["scene"]).convert("RGBA")
        scale = max(W / art.width, SLAB / art.height)
        art = art.resize((round(art.width * scale * S), round(art.height * scale * S)), Image.NEAREST)
        c.image.alpha_composite(art.crop((0, 0, W * S, SLAB * S)), (0, 0))
    c.polygon([(0, 0), (W, 0), (W, 220), (0, 290)], accent, 235)
    c.polygon([(0, 290), (W, 220), (W, 234), (0, SLAB)], darken(accent, 0.45))


def header(c: Canvas, spec, accent, skin_room):
    title = spec["title"].upper()
    c.text((40, 150), title, c.fit(title, W - GX - 8 - skin_room, 120, minimum=56), WHITE, shadow=True)
    x = 44
    if spec.get("name"):
        x += c.text((x, 196), spec["name"], 30, WHITE) + 12
    if spec.get("tag"):
        x += c.pill((x, 186), spec["tag"]["text"], rgb(spec["tag"]["color"])) + 14
    if spec.get("subtitle"):
        c.text((x, 196), spec["subtitle"].upper(), 30, lighten(accent, 0.6))
    level = spec.get("level")
    if level:
        chip_w = c.measure(level["text"], 18, "SemiBold") + 16
        c.block((44, 225, 44 + chip_w, 253), CHIP)
        c.text((44 + chip_w / 2, 245), level["text"], 18, rgb(level.get("color", "#ffffff")), "SemiBold", anchor="center")
        bar = (44 + chip_w + 12, 233, 44 + chip_w + 232, 245)
        c.block(bar, darken(accent, 0.4))
        c.block((bar[0], bar[1], bar[0] + max(12, 220 * level.get("progress", 0)), bar[3]), WHITE)
        if level.get("caption"):
            c.text((bar[2] + 12, 247), level["caption"].upper(), 20, lighten(accent, 0.6), "SemiBold")


def mascots(c: Canvas, paths, top, left, right):
    x = left
    for path in paths[:2]:
        art = Image.open(path)
        width = art.width * 63 / art.height
        if x + width > right:
            break
        c.paste(path, (x, top - 63 + 4), 63)
        x += width + 40


def bento(count):
    """Hero 2x2 top-left, the rest in reading order; a short last row stretches, never leaving a tile alone"""
    taken = {(0, 0), (1, 0), (0, 1), (1, 1)}
    cells, col, row = [], 2, 0
    for _ in range(count):
        while (col, row) in taken:
            col, row = (0, row + 1) if col == COLUMNS - 1 else (col + 1, row)
        cells.append([col, row, 1])
        col, row = (0, row + 1) if col == COLUMNS - 1 else (col + 1, row)
    if not cells:
        return cells, 2
    last = cells[-1][1]
    tail = [cell for cell in cells if cell[1] == last]

    def stretch(group):
        for i, cell in enumerate(group):
            cell[0], cell[2] = i * COLUMNS / len(group), COLUMNS / len(group)

    if len(tail) == 1 and last >= 3:
        cells[-2][1] = last
        tail.insert(0, cells[-2])
        stretch([cell for cell in cells if cell[1] == last - 1])
    if last >= 2 and len(tail) < COLUMNS:
        stretch(tail)
    return cells, max(2, last + 1)


def stats_card(spec, out, fonts):
    accent = tone(rgb(spec["accent"]))
    hero, rest = spec["stats"][0], spec["stats"][1:]
    cells, rows = bento(len(rest))
    race = spec.get("race")
    height = GRID_TOP + rows * (TILE + GAP) + (76 if race else 0) + 58
    c = Canvas(W, height, fonts)
    slab(c, spec, accent)
    skin_room = 0
    if spec.get("skin"):
        art = Image.open(spec["skin"])
        skin_width = art.width * 300 / art.height
        c.paste(spec["skin"], (W - 60 - skin_width, 20), 300, pixel=False)
        skin_room = skin_width + 90

    header(c, spec, accent, skin_room)
    width = 2 * CELL + GAP
    c.block((GX, GRID_TOP, GX + width, GRID_TOP + 2 * TILE + GAP), accent)
    c.text((GX + 24, GRID_TOP + 48), hero["label"].upper(), 26, lighten(accent, 0.65), "SemiBold")
    if hero.get("rank"):
        c.text((GX + width - 22, GRID_TOP + 48), f"#{hero['rank']:,}", 30, WHITE, anchor="right")
    c.text((GX + 22, GRID_TOP + 168), hero["value"], c.fit(hero["value"], width - 48, 118, minimum=40), WHITE)

    palette = (WHITE, BLOCK, darken(accent, 0.45))
    for stat, (col, row, span) in zip(rest, cells):
        x, y = GX + col * (CELL + GAP), GRID_TOP + row * (TILE + GAP)
        w = span * CELL + (span - 1) * GAP
        fill = palette[int(col + row) % 3]
        light = fill == WHITE
        c.block((x, y, x + w, y + TILE), fill)
        c.text((x + 16, y + 30), stat["label"].upper(), 18, MUTED if light else lighten(fill, 0.5), "SemiBold")
        if stat.get("rank"):
            c.text((x + w - 16, y + 30), f"#{stat['rank']:,}", 18, accent if light else WHITE, "SemiBold", anchor="right")
        c.text((x + 16, y + 88), stat["value"], c.fit(stat["value"], w - 32, 54, minimum=24), INK if light else WHITE)

    if race:
        y = GRID_TOP + rows * (TILE + GAP)
        c.block((GX, y, W - GX, y + 64), TARGET)
        c.text((GX + 22, y + 44), race["headline"].upper(), 32, INK)
        if race.get("detail"):
            c.text((W - GX - 22, y + 44), race["detail"].upper(), 24, darken(TARGET, 0.55), "SemiBold", anchor="right")
    footer(c, spec)
    mascots(c, spec.get("mascots", []), GRID_TOP + 2, GX + width + 20, W - GX - 40)
    c.finish(out)


def board(spec, out, fonts):
    accent = tone(rgb(spec["accent"]))
    rows = spec["rows"]
    podium = {row["position"]: row for row in rows if row["position"] <= 3}
    table = [row for row in rows if row["position"] > 3]
    you = spec.get("you")
    tall = 250 if any(row.get("skin") for row in podium.values()) else 200
    height = GRID_TOP + (tall + 16 if podium else 0) + len(table) * 62 + (74 if you else 0) + 70
    c = Canvas(W, height, fonts)
    slab(c, spec, accent)
    header(c, spec, accent, 0)

    y = GRID_TOP
    if podium:
        bottom = y + tall
        shares, drops = {1: 0.4, 2: 0.3, 3: 0.3}, {1: 0, 2: 36, 3: 60}
        fills = {1: accent, 2: WHITE, 3: darken(accent, 0.45)}
        total, x = W - 2 * GX - 2 * GAP, GX
        for position in (2, 1, 3):
            w = total * shares[position]
            row = podium.get(position)
            if row:
                top = bottom - tall + drops[position] * tall / 250
                light = fills[position] == WHITE
                ink = INK if light else WHITE
                c.block((x, top, x + w, bottom), fills[position])
                c.text((x + 18, top + 62), f"#{position}", 58, ink)
                room = w - 36
                if row.get("skin"):
                    figure = bottom - top - 24
                    art = Image.open(row["skin"])
                    fw = art.width * figure / art.height
                    c.paste(row["skin"], (x + w - fw - 14, bottom - figure - 12), figure, pixel=False)
                    room -= fw + 4
                if row.get("tag"):
                    c.pill((x + 18, bottom - 92), row["tag"]["text"], rgb(row["tag"]["color"]), 12)
                c.text((x + 18, bottom - 52), row["name"], c.fit(row["name"], room, 30), ink)
                c.text((x + 18, bottom - 18), f"{row['value']} {spec.get('unit', '')}".strip().upper(), 22,
                       MUTED if light else lighten(fills[position], 0.55), "SemiBold")
            x += w + GAP
        y = bottom + 16

    def line(row, y, h, fill, ink, number, mark=None):
        c.block((GX, y, W - GX, y + h), fill)
        base = y + h / 2 + 11
        c.text((GX + 40, base), f"{row['position']:,}", c.fit(f"{row['position']:,}", 60, 30), number, anchor="center")
        x = GX + 76
        if row.get("face"):
            x += c.paste(row["face"], (x, y + (h - 32) / 2), 32) + 14
        if mark:
            x += c.pill((x, y + h / 2), mark, INK, 12) + 10
        value_w = c.text((W - GX - 20, base), row["value"], 32, ink, anchor="right")
        if row.get("tag"):
            x += c.pill((x, y + h / 2), row["tag"]["text"], rgb(row["tag"]["color"]), 13) + 10
        c.text((x, base - 2), row["name"], c.fit(row["name"], W - GX - 50 - value_w - x, 28), ink)

    for i, row in enumerate(table):
        line(row, y, 54, BLOCK if i % 2 == 0 else BLOCK_ALT, WHITE, SUBTLE)
        y += 62
    if you:
        line(you, y + 8, 58, TARGET, INK, INK, mark="YOU")
    footer(c, spec)
    third = GX + (W - 2 * GX - 2 * GAP) * 0.7 + 2 * GAP
    mascots(c, spec.get("mascots", []), GRID_TOP + (60 * tall / 250 if podium else 0) + 2, third + 10, W - GX - 10)
    c.finish(out)


def footer(c: Canvas, spec):
    if spec.get("logo"):
        c.paste(spec["logo"], (GX, c.height - 50), 22, pixel=False)
    elif spec.get("brand"):
        c.text((GX, c.height - 30), spec["brand"].upper(), 24, WHITE)
    if spec.get("footer"):
        c.text((W - GX, c.height - 32), spec["footer"].upper(), 18, SUBTLE, "SemiBold", anchor="right")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("spec")
    parser.add_argument("out")
    parser.add_argument("--fonts", default=str(Path(__file__).resolve().parent.parent / "fonts"))
    args = parser.parse_args()
    fonts = Path(args.fonts)
    fetch_fonts(fonts)
    spec = json.loads(Path(args.spec).read_text())
    (board if spec.get("kind") == "board" else stats_card)(spec, args.out, fonts)
    print(args.out)


if __name__ == "__main__":
    main()
