#!/usr/bin/env python3
"""Render finalist names as lowercase wordmarks and app icons on one HTML page.

Usage: wordmarks.py OUT.html "name:emoji" ["name:emoji" ...]
"""
import hashlib
import html
import sys

FONTS = [
    ("Fredoka", "rounded", "font-family:'Fredoka',sans-serif;font-weight:500"),
    ("Quicksand", "light", "font-family:'Quicksand',sans-serif;font-weight:500"),
    ("DM Sans", "clean", "font-family:'DM Sans',sans-serif;font-weight:600;letter-spacing:-0.03em"),
    ("Instrument Serif", "elegant", "font-family:'Instrument Serif',serif;font-weight:400"),
    ("Silkscreen", "retro", "font-family:'Silkscreen',monospace;font-weight:400;font-size:28px"),
]

# Soft pastel pairs for icon backgrounds; each name gets a stable one.
PALETTES = [
    ("#d8f3dc", "#95d5b2"), ("#fde2e4", "#fab1c0"), ("#e2ece9", "#a8dadc"),
    ("#fff1c1", "#ffd166"), ("#e7e0ff", "#b8a9ff"), ("#dbeafe", "#93c5fd"),
    ("#ffe5d0", "#ffb38a"), ("#f1f5f9", "#cbd5e1"),
]

FONT_LINK = (
    "https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,600"
    "&family=Fredoka:wght@500&family=Instrument+Serif&family=Quicksand:wght@500"
    "&family=Silkscreen&display=swap"
)


def palette(name):
    return PALETTES[int(hashlib.md5(name.encode()).hexdigest(), 16) % len(PALETTES)]


def card(name, emoji):
    light, deep = palette(name)
    n = html.escape(name.lower())
    rows = "".join(
        f'<div class="row"><span class="mark" style="{style}">{n}</span>'
        f'<span class="font">{label}</span></div>'
        for _, label, style in FONTS
    )
    return f"""
<section class="card" id="{n}">
  <div class="home">
    <div class="icon" style="background:linear-gradient(160deg,{light},{deep})">{html.escape(emoji)}</div>
    <div class="label">{n}</div>
  </div>
  <div class="marks">{rows}</div>
</section>"""


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out, specs = sys.argv[1], sys.argv[2:]
    cards = []
    for spec in specs:
        name, _, emoji = spec.partition(":")
        cards.append(card(name.strip(), emoji.strip() or "✦"))
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Finalists</title>
<link rel="stylesheet" href="{FONT_LINK}">
<style>
  :root {{ --bg:#faf9f7; --card:#fff; --ink:#1d1d1f; --muted:#9a9a9f; --line:#efede9; --home:#f2f0ec; }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --bg:#141415; --card:#1d1d1f; --ink:#f5f5f7; --muted:#77777c; --line:#2a2a2d; --home:#262628; }}
  }}
  * {{ box-sizing:border-box; margin:0; }}
  body {{ background:var(--bg); color:var(--ink); font-family:-apple-system,system-ui,sans-serif; padding:32px 16px; }}
  main {{ max-width:760px; margin:0 auto; display:grid; gap:20px; }}
  .card {{ background:var(--card); border:1px solid var(--line); border-radius:20px; padding:24px;
          display:grid; grid-template-columns:140px 1fr; gap:28px; align-items:center; }}
  .home {{ background:var(--home); border-radius:16px; padding:22px 0 16px; display:grid; justify-items:center; gap:8px; }}
  .icon {{ width:72px; height:72px; border-radius:17px; display:grid; place-items:center; font-size:38px;
          box-shadow:0 1px 2px rgba(0,0,0,.06),0 4px 12px rgba(0,0,0,.06); }}
  .label {{ font-size:12px; font-weight:500; }}
  .marks {{ display:grid; gap:6px; }}
  .row {{ display:flex; align-items:baseline; justify-content:space-between; gap:12px;
         border-bottom:1px solid var(--line); padding-bottom:6px; }}
  .row:last-child {{ border-bottom:0; padding-bottom:0; }}
  .mark {{ font-size:40px; line-height:1.15; }}
  .font {{ font-size:11px; color:var(--muted); text-transform:uppercase; letter-spacing:.08em; }}
  @media (max-width:560px) {{
    .card {{ grid-template-columns:1fr; }}
    .mark {{ font-size:32px; }}
  }}
</style></head>
<body><main>{''.join(cards)}
</main></body></html>
"""
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    print(out)


if __name__ == "__main__":
    main()
