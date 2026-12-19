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
    ("wright", "A terminal coding agent on native function calling: file, "
               "shell, web and MCP tools, skills, sub-agents.",
     ["Python", "TypeScript", "MCP"]),
    ("MangaTranslator", "Desktop workspace for translating manga: Tauri + React on a "
                        "local image pipeline, with CBZ and EPUB import.",
     ["Tauri", "React", "Python"]),
    ("ClipboardMate", "Lightweight macOS clipboard history manager with a sequential "
                      "paste-queue HUD.",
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
        layers.append(
            f'<g class="layer" style="animation-delay:{0.15 + i * 0.18:.2f}s">'
            f'<rect x="{x0 + inset}" y="{y}" width="{lw}" height="{lh}" rx="5" '
            f'fill="{t["accent"]}" fill-opacity="{min(op, 0.9):.2f}"/>'
            f'<text x="{x0 + 150}" y="{y + 14}" text-anchor="middle" class="lt">'
            f'{escape(name)}</text></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
  .h {{ font: 700 40px {FONT}; fill: {t["text"]}; }}
  .s {{ font: 400 17px {FONT}; fill: {t["muted"]}; }}
  .m {{ font: 500 15px {MONO}; fill: {t["accent"]}; }}
  .lt {{ font: 600 11.5px {MONO}; fill: {t["text"]}; }}
  .layer {{ animation: rise .5s ease-out backwards; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: none; }} }}
  .cur {{ animation: blink 1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
</style>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{t["bg"]}" stroke="{t["border"]}"/>
<text x="44" y="96" class="h">Hi, I'm lffzdd</text>
<text x="46" y="132" class="s">Learning bottom-up: start from first principles,</text>
<text x="46" y="156" class="s">then build the thing from scratch.</text>
<text x="46" y="198" class="m">$ make everything --from-scratch</text>
<rect class="cur" x="343" y="185" width="9" height="17" fill="{t["accent"]}"/>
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


def main():
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"banner-{mode}.svg").write_text(banner(t))
        for name, desc, tags in CARDS:
            (OUT / f"card-{name.lower()}-{mode}.svg").write_text(card(t, name, desc, tags))


if __name__ == "__main__":
    main()
