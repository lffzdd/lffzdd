"""Generate the profile banner and project cards (light and dark) into assets/.

Run from the repo root:  python3 scripts/build.py
GitHub strips CSS from README HTML, but SVG images keep their own styles and
animations, so all the visual design lives in these generated files.
"""

from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": dict(bg="#161b22", border="#30363d", text="#e6edf3", muted="#8b949e",
                 accent="#2dd4bf", pill="#1f2a30", pill_text="#99f6e4"),
    "light": dict(bg="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#59636e",
                  accent="#0f766e", pill="#ddf3ef", pill_text="#115e59"),
}

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# Bottom layer first: the stack is built upward, like the learning path.
LAYERS = ["bits & gates", "assembly", "C & linking", "processes & memory",
          "networking", "compilers", "neural nets", "agents"]

CARDS = [
    ("wright", "A coding agent for the terminal. It can call MCP tools, load "
               "skills and hand work to sub-agents.",
     ["Python", "TypeScript", "MCP"]),
    ("MangaTranslator", "Translates whole manga volumes on your own machine. "
                        "Drop in a CBZ or EPUB, get it back translated.",
     ["Tauri", "React", "Python"]),
    ("ClipboardMate", "Clipboard history for macOS, plus a queue that pastes "
                      "items one after another.",
     ["Swift", "macOS"]),
]


def banner(t):
    w, h = 900, 240
    lh, gap, x0 = 20, 5, 560
    layers = []
    for i, name in enumerate(LAYERS):
        y = h - 24 - (i + 1) * lh - i * gap
        inset = i * 6
        lw = 300 - 2 * inset
        op = 0.22 + 0.055 * i
        top = ' class="top"' if i == len(LAYERS) - 1 else ""
        layers.append(
            f'<g class="layer" style="animation-delay:{0.15 + i * 0.18:.2f}s">'
            f'<rect{top} x="{x0 + inset}" y="{y}" width="{lw}" height="{lh}" rx="5" '
            f'fill="{t["accent"]}" fill-opacity="{min(op, 0.9):.2f}"/>'
            f'<text x="{x0 + 150}" y="{y + 14}" text-anchor="middle" class="lt">'
            f'{escape(name)}</text></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
  .h {{ font: 700 40px {FONT}; fill: {t["text"]}; }}
  .s {{ font: 400 17px {FONT}; fill: {t["muted"]}; }}
  .lt {{ font: 600 11.5px {MONO}; fill: {t["text"]}; }}
  .layer {{ animation: rise .5s ease-out backwards; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: none; }} }}
  /* After the stack is built, the top layer keeps breathing: still being built. */
  .top {{ animation: breathe 2.6s ease-in-out {0.15 + len(LAYERS) * 0.18 + 0.3:.2f}s infinite alternate; }}
  @keyframes breathe {{ from {{ fill-opacity: .6; }} to {{ fill-opacity: .85; }} }}
  .cur {{ font-weight: 300; fill: {t["accent"]}; animation: blink 1.1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ fill-opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .layer, .top, .cur {{ animation: none; }} }}
</style>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{t["bg"]}" stroke="{t["border"]}"/>
<text x="44" y="108" class="h">lffzdd<tspan class="cur" dx="4">_</tspan></text>
<text x="46" y="146" class="s">I learn a thing by building it:</text>
<text x="46" y="170" class="s">a C compiler, an epoll proxy, a coding agent.</text>
{chr(10).join(layers)}
</svg>
'''


def card(t, name, desc, tags):
    w, h = 300, 190
    lines = wrap(desc, 37)
    assert len(lines) <= 3, f"{name}: description wraps to {len(lines)} lines"
    body = "".join(f'<text x="22" y="{78 + i * 21}" class="d">{escape(l)}</text>'
                   for i, l in enumerate(lines))
    pills, x = [], 22
    for tag in tags:
        pw = len(tag) * 7 + 18
        pills.append(f'<rect x="{x}" y="{h - 40}" width="{pw}" height="22" rx="11" fill="{t["pill"]}"/>'
                     f'<text x="{x + pw / 2}" y="{h - 25}" text-anchor="middle" class="p">{escape(tag)}</text>')
        x += pw + 8
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
  .t {{ font: 700 20px {FONT}; fill: {t["text"]}; }}
  .d {{ font: 400 14px {FONT}; fill: {t["muted"]}; }}
  .p {{ font: 600 11.5px {FONT}; fill: {t["pill_text"]}; }}
  .a {{ font: 400 18px {FONT}; fill: {t["muted"]}; }}
</style>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>
<rect x="22" y="26" width="4" height="22" rx="2" fill="{t["accent"]}"/>
<text x="34" y="44" class="t">{escape(name)}</text>
<text x="{w - 22}" y="44" text-anchor="end" class="a">↗</text>
{body}
{"".join(pills)}
</svg>
'''


WORKING = [
    ("rendering-from-scratch", "a ray tracer first, then a rasterizer"),
    ("transformer-from-scratch", "autograd first, then a small GPT"),
    ("rag-from-scratch", "retrieval-augmented generation, one piece at a time"),
]


def working(t):
    w, row, pad = 900, 40, 14
    h = pad * 2 + row * len(WORKING)
    rows = []
    for i, (name, note) in enumerate(WORKING):
        cy = pad + row * i + row / 2
        if i:
            rows.append(f'<line x1="24" x2="{w - 24}" y1="{pad + row * i}" y2="{pad + row * i}" '
                        f'stroke="{t["border"]}" stroke-dasharray="2 4"/>')
        # A solid dot plus a ring that keeps expanding and fading: "live" status.
        # Staggered delays so the three rows don't pulse in lockstep.
        rows.append(
            f'<circle class="ring" style="animation-delay:{i * 0.7:.1f}s" cx="36" cy="{cy}" r="5" '
            f'fill="none" stroke="{t["accent"]}" stroke-width="1.5"/>'
            f'<circle cx="36" cy="{cy}" r="4" fill="{t["accent"]}"/>'
            f'<text x="56" y="{cy + 5}" class="n">{escape(name)}</text>'
            f'<text x="300" y="{cy + 5}" class="d">{escape(note)}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
  .n {{ font: 600 14px {MONO}; fill: {t["text"]}; }}
  .d {{ font: 400 15px {FONT}; fill: {t["muted"]}; }}
  .ring {{ transform-box: fill-box; transform-origin: center; opacity: 0;
           animation: ping 2.1s ease-out infinite; }}
  @keyframes ping {{ 0% {{ opacity: .8; transform: scale(.8); }} 80%, 100% {{ opacity: 0; transform: scale(2.4); }} }}
  @media (prefers-reduced-motion: reduce) {{ .ring {{ animation: none; }} }}
</style>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{t["bg"]}" stroke="{t["border"]}"/>
{chr(10).join(rows)}
</svg>
'''


def main():
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"banner-{mode}.svg").write_text(banner(t))
        (OUT / f"working-{mode}.svg").write_text(working(t))
        for name, desc, tags in CARDS:
            (OUT / f"card-{name.lower()}-{mode}.svg").write_text(card(t, name, desc, tags))


if __name__ == "__main__":
    main()
