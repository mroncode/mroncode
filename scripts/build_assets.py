"""Build the profile README images, one light and one dark version of each.

Run from the repo root:  python scripts/build_assets.py
Every image shares one palette and one type system so the README reads as a
single piece rather than a collage of widgets.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": dict(ink="#e6edf3", muted="#8d96a0", type="#b9a7ec", kw="#d79bd0",
                 panel="#e6edf3", panel_a="0.035", line="#e6edf3", line_a="0.14",
                 chip_a="0.06", hi="#b9a7ec", hi_a="0.16"),
    "light": dict(ink="#1f2328", muted="#59636e", type="#5e5086", kw="#8f4e8b",
                  panel="#1f2328", panel_a="0.03", line="#1f2328", line_a="0.16",
                  chip_a="0.05", hi="#5e5086", hi_a="0.12"),
}

MONO = "'JetBrains Mono','Cascadia Code','SF Mono',Menlo,Consolas,monospace"
SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif"


def css(t: dict, extra: str = "") -> str:
    return f"""<style>
  .m {{ font-family: {MONO}; }}
  .s {{ font-family: {SERIF}; }}
  .ink {{ fill: {t['ink']}; }}
  .mu {{ fill: {t['muted']}; }}
  .ty {{ fill: {t['type']}; }}
  .kw {{ fill: {t['kw']}; }}
  {extra}
</style>"""


def save(name: str, body: str) -> None:
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(body, encoding="utf-8")
    print("wrote", name)


# --------------------------------------------------------------------- hero --
def hero(t: dict) -> str:
    W, H = 1000, 390
    sig_chars = len("ronak :: Idea -> Proof -> System")
    info = [
        ("studies  ", "Data Science and AI at IIT Madras, final year"),
        ("qualifies", "Chartered Accountancy, ICAI, CA Final"),
        ("builds   ", "safe AI and data systems, 3 years at Aj Hindi Daily"),
        ("teaches  ", "maths and computing for free, Shodhsrija Foundation"),
    ]
    anim = f"""
  .type {{ animation: type 1.5s steps({sig_chars}) .4s both; }}
  @keyframes type {{ from {{ transform: translateX(-640px); }} to {{ transform: none; }} }}
  .ln {{ opacity: 0; animation: show .01s linear both; }}
  .caret {{ animation: blink 1.1s steps(1) 3.6s infinite both; }}
  @keyframes show {{ to {{ opacity: 1; }} }}
  @keyframes blink {{ 0% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .type, .ln, .caret {{ animation: none; opacity: 1; transform: none; }}
  }}"""
    rows = []
    y0 = 262
    for i, (k, v) in enumerate(info):
        delay = 2.2 + i * 0.28
        rows.append(
            f'<text class="m ln" x="64" y="{y0 + i * 24}" font-size="15" '
            f'style="animation-delay:{delay:.2f}s">'
            f'<tspan class="mu">-- </tspan><tspan class="kw">{k}</tspan>'
            f'<tspan class="ink" x="190">{escape(v)}</tspan></text>'
        )
    arrow = '<tspan class="mu"> -&gt; </tspan>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">
<title id="title">Ronak Gupta</title>
<desc id="desc">ronak :: Idea -> Proof -> System. Data Science and AI at IIT Madras (final year), CA Final at ICAI, three years building safe AI and data systems at Aj Hindi Daily, teaching mathematics and computing for free through Shodhsrija Foundation.</desc>
{css(t, anim)}
<defs><clipPath id="reveal"><rect class="type" x="40" y="110" width="640" height="60"/></clipPath></defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{t['panel']}" fill-opacity="{t['panel_a']}" stroke="{t['line']}" stroke-opacity="{t['line_a']}"/>
<g>
  <circle cx="30" cy="28" r="5" fill="{t['line']}" fill-opacity=".22"/>
  <circle cx="48" cy="28" r="5" fill="{t['line']}" fill-opacity=".22"/>
  <circle cx="66" cy="28" r="5" fill="{t['line']}" fill-opacity=".22"/>
  <text class="m mu" x="{W/2}" y="33" font-size="13" text-anchor="middle">ghci  ~/mroncode</text>
</g>
<line x1="1" y1="54" x2="{W-1}" y2="54" stroke="{t['line']}" stroke-opacity="{t['line_a']}"/>
<text class="m mu" x="64" y="96" font-size="15">ghci&gt; :t ronak</text>
<g clip-path="url(#reveal)">
  <text class="m" x="64" y="152" font-size="34" font-weight="600" letter-spacing="-0.5">
    <tspan class="ink">ronak</tspan><tspan class="mu"> :: </tspan><tspan class="ty">Idea</tspan>{arrow}<tspan class="ty">Proof</tspan>{arrow}<tspan class="ty">System</tspan>
  </text>
</g>
<text class="m ln mu" x="64" y="194" font-size="15" style="animation-delay:1.9s">-- Ronak Gupta. I write programs that mean something, and then prove it.</text>
<text class="m ln mu" x="64" y="232" font-size="15" style="animation-delay:2.05s">ghci&gt; :info ronak</text>
{chr(10).join(rows)}
<text class="m ln" x="64" y="{y0 + 4 * 24 + 16}" font-size="15" style="animation-delay:3.4s"><tspan class="mu">ghci&gt; </tspan><tspan class="ty caret">▍</tspan></text>
</svg>
"""


# -------------------------------------------------------------------- stack --
STACK = [
    ("Languages", ["Haskell", "Python", "C++", "Rust", "OCaml", "Bash",
                   "functional programming", "type-level programming",
                   "advanced abstraction"]),
    ("Proofs", ["Liquid Haskell", "Z3", "Hoare logic", "theorem proving",
                "verified algorithms", "formal logic"]),
    ("Systems", ["GHC", "GHC Core", "Cabal", "Hspec", "CUDA", "custom GPU kernels",
                 "concurrency", "performance", "compiler engineering",
                 "metaprogramming", "Linux"]),
    ("Quant", ["AI / ML", "stochastic processes", "time-series analysis",
               "financial systems", "accounting and audit"]),
]
HIGHLIGHT = {"Haskell", "Liquid Haskell", "GHC"}


def stack(t: dict) -> str:
    W, gap, pad = 1000, 16, 22
    cw = (W - gap) / 2
    fs, char, chip_h, chip_px = 13, 7.9, 28, 12

    def layout(items):
        x, y, out = pad, 62, []
        for it in items:
            w = len(it) * char + chip_px * 2
            if x + w > cw - pad:
                x, y = pad, y + chip_h + 10
            out.append((it, x, y, w))
            x += w + 8
        return out, y + chip_h + pad

    cards = [layout(items) for _, items in STACK]
    row_h = [max(cards[0][1], cards[1][1]), max(cards[2][1], cards[3][1])]
    H = row_h[0] + gap + row_h[1]
    parts = []
    for i, ((name, _), (chips, _)) in enumerate(zip(STACK, cards)):
        ox = (i % 2) * (cw + gap)
        oy = 0 if i < 2 else row_h[0] + gap
        h = row_h[i // 2]
        parts.append(f'<g transform="translate({ox:.1f},{oy})">')
        parts.append(f'<rect x=".5" y=".5" width="{cw-1:.1f}" height="{h-1}" rx="12" '
                     f'fill="{t["panel"]}" fill-opacity="{t["panel_a"]}" '
                     f'stroke="{t["line"]}" stroke-opacity="{t["line_a"]}"/>')
        parts.append(f'<text class="m" x="{pad}" y="38" font-size="15">'
                     f'<tspan class="kw">module</tspan> <tspan class="ty">{name}</tspan>'
                     f' <tspan class="kw">where</tspan></text>')
        for it, x, y, w in chips:
            hi = it in HIGHLIGHT
            fill = t["hi"] if hi else t["line"]
            alpha = t["hi_a"] if hi else t["chip_a"]
            cls = "ty" if hi else "ink"
            weight = ' font-weight="600"' if hi else ""
            parts.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{chip_h}" rx="7" '
                         f'fill="{fill}" fill-opacity="{alpha}"/>')
            parts.append(f'<text class="m {cls}" x="{x + w/2:.1f}" y="{y + 18.5}" '
                         f'font-size="{fs}" text-anchor="middle"{weight}>{escape(it)}</text>')
        parts.append("</g>")
    flat = "; ".join(f"{n}: {', '.join(i)}" for n, i in STACK)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(flat)}">
{css(t)}
{chr(10).join(parts)}
</svg>
"""


# ------------------------------------------------------------------- quotes --
QUOTES = [
    (["Simplicity is prerequisite", "for reliability."], "Edsger W. Dijkstra"),
    (["The purpose of computing is", "insight, not numbers."], "Richard Hamming"),
]


def quotes(t: dict) -> str:
    W, H = 1000, 168
    cw = W / 2
    parts = [f'<line x1="{cw}" y1="24" x2="{cw}" y2="{H-24}" stroke="{t["line"]}" stroke-opacity="{t["line_a"]}"/>']
    for i, (lines, who) in enumerate(QUOTES):
        x = 24 + i * cw + (16 if i else 0)
        parts.append(f'<text class="s ty" x="{x}" y="62" font-size="54" opacity=".5">“</text>')
        for j, ln in enumerate(lines):
            parts.append(f'<text class="s ink" x="{x + 34}" y="{64 + j * 32}" font-size="25" font-style="italic">{escape(ln)}</text>')
        parts.append(f'<text class="m mu" x="{x + 34}" y="{64 + len(lines) * 32 + 16}" font-size="13">-- {escape(who)}</text>')
    label = " ".join(f"“{' '.join(l)}” — {w}." for l, w in QUOTES)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(label)}">
{css(t)}
{chr(10).join(parts)}
</svg>
"""


if __name__ == "__main__":
    for theme, t in THEMES.items():
        save(f"hero-{theme}.svg", hero(t))
        save(f"stack-{theme}.svg", stack(t))
        save(f"quotes-{theme}.svg", quotes(t))
