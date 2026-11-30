"""Generates assets/banner.svg (animated) for the GitHub profile README.
Fonts are subset and embedded so the banner renders the same on GitHub, which loads README images without web fonts."""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W, H = 1280, 440
display = base64.b64encode((ROOT / "tools/fonts/display-subset.woff2").read_bytes()).decode()
mono = base64.b64encode((ROOT / "tools/fonts/mono-subset.woff2").read_bytes()).decode()

PLATES = [  # bottom to top
    ("01 · MODEL", "Claude · Codex · Gemini · local", "236,233,226", "#C9C6BF"),
    ("02 · HARNESS", "tools · memory · routing", "236,233,226", "#C9C6BF"),
    ("03 · POLICY", "data classes · approval gates", "143,211,255", "#8FD3FF"),
    ("04 · EVIDENCE", "weekly ledger · 0 exceptions", "255,106,61", "#FF6A3D"),
]

pw, ph = 240, 130
plates = []
for i, (name, sub, rgb, ink) in enumerate(PLATES):
    y = 278 - i * 56
    fill_a = 0.06 + i * 0.03
    stroke_a = 0.35 + i * 0.15
    plates.append(f'''
  <g class="float" style="animation-delay:{-i * 0.9:.1f}s">
   <g transform="translate(965 {y}) matrix(0.866 0.5 -0.866 0.5 0 0) translate({-pw/2} {-ph/2})">
    <rect width="{pw}" height="{ph}" rx="14" fill="rgba({rgb},{fill_a:.2f})" stroke="rgba({rgb},{stroke_a:.2f})" stroke-width="1.5" filter="url(#glow{i})"/>
    <g clip-path="url(#plateclip)"><rect class="sheen" style="animation-delay:{i * 0.7:.1f}s" x="-160" y="-40" width="70" height="{ph + 80}" fill="url(#sheen)" transform="skewX(-20)"/></g>
    <text x="16" y="26" class="m" font-size="12.5" fill="{ink}" letter-spacing="1.5">{name}</text>
    <text x="16" y="{ph - 14}" class="m" font-size="10.5" fill="#A3A6AD">{sub}</text>
   </g>
  </g>''')

glows = "".join(f'<filter id="glow{i}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceAlpha" stdDeviation="{8 + i * 3}" result="b"/><feFlood flood-color="rgb({p[2]})" flood-opacity="{0.12 + i * 0.08:.2f}"/><feComposite in2="b" operator="in" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter>' for i, p in enumerate(PLATES))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Ray Oyelaja — See through the machine.</title>
<desc id="d">AI governance and audit. A stack of glass layers: model, harness, policy and evidence.</desc>
<style>
@font-face{{font-family:BSD;src:url(data:font/woff2;base64,{display}) format('woff2')}}
@font-face{{font-family:PM;src:url(data:font/woff2;base64,{mono}) format('woff2')}}
.d{{font-family:BSD,'Arial Narrow',sans-serif;font-weight:900}}
.m{{font-family:PM,ui-monospace,monospace}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-7px)}}}}
@keyframes sheen{{0%{{transform:translateX(0) skewX(-20deg)}}60%,100%{{transform:translateX(560px) skewX(-20deg)}}}}
@keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:0}}}}
@keyframes slam{{0%{{opacity:0;transform:translate(1140px,336px) rotate(-8deg) scale(2.4)}}60%{{opacity:1;transform:translate(1140px,336px) rotate(-8deg) scale(.94)}}100%{{opacity:1;transform:translate(1140px,336px) rotate(-8deg) scale(1)}}}}
@keyframes beam{{0%{{transform:translateY(-120px);opacity:0}}30%{{opacity:.9}}100%{{transform:translateY(300px);opacity:0}}}}
@keyframes pulse{{0%{{transform:translateX(0)}}100%{{transform:translateX(1160px)}}}}
.float{{animation:float 6s ease-in-out infinite}}
.sheen{{animation:sheen 5s ease-in-out infinite}}
.cur{{animation:blink 1.1s steps(1) infinite}}
.stamp{{transform:translate(1140px,336px) rotate(-8deg);animation:slam .7s cubic-bezier(.2,.9,.3,1.3) .6s both}}
.beam{{animation:beam 3.4s ease-in-out infinite}}
.pulse{{animation:pulse 4s linear infinite}}
@media (prefers-reduced-motion:reduce){{.float,.sheen,.cur,.stamp,.beam,.pulse{{animation:none}}}}
</style>
<defs>
 <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="rgba(143,211,255,.06)" stroke-width="1"/></pattern>
 <radialGradient id="ice" cx="78%" cy="30%" r="45%"><stop offset="0" stop-color="#8FD3FF" stop-opacity=".22"/><stop offset="1" stop-color="#8FD3FF" stop-opacity="0"/></radialGradient>
 <radialGradient id="ember" cx="62%" cy="95%" r="38%"><stop offset="0" stop-color="#FF6A3D" stop-opacity=".18"/><stop offset="1" stop-color="#FF6A3D" stop-opacity="0"/></radialGradient>
 <linearGradient id="sheen" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".28"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <linearGradient id="beamg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD3FF" stop-opacity="0"/><stop offset=".5" stop-color="#8FD3FF" stop-opacity=".55"/><stop offset="1" stop-color="#8FD3FF" stop-opacity="0"/></linearGradient>
 <clipPath id="plateclip"><rect width="{pw}" height="{ph}" rx="14"/></clipPath>
 <filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
 {glows}
</defs>
<rect width="{W}" height="{H}" rx="18" fill="#07080A"/>
<rect width="{W}" height="{H}" rx="18" fill="url(#grid)"/>
<rect width="{W}" height="{H}" rx="18" fill="url(#ice)"/>
<rect width="{W}" height="{H}" rx="18" fill="url(#ember)"/>

<text x="64" y="92" class="m" font-size="15" fill="#8FD3FF" letter-spacing="2.4">RAY OYELAJA · AI GOVERNANCE &amp; AUDIT</text>
<text x="60" y="196" class="d" font-size="118" fill="#ECE9E2">SEE THROUGH</text>
<text x="60" y="300" class="d" font-size="118" fill="#ECE9E2">THE <tspan fill="#8FD3FF">MACHINE.</tspan></text>
<text x="64" y="346" class="m" font-size="14" fill="#A3A6AD" letter-spacing="1">POLICY YOU CAN READ · GATES YOU CAN TEST · EVIDENCE YOU CAN TRACE</text>

{''.join(plates)}
<rect class="beam" x="950" y="70" width="20" height="150" fill="url(#beamg)" filter="url(#blur6)"/>

<g class="stamp"><rect x="-112" y="-22" width="224" height="44" rx="6" fill="none" stroke="#FF6A3D" stroke-width="3"/><text x="0" y="12" text-anchor="middle" class="d" font-size="27" fill="#FF6A3D" letter-spacing="2">EVIDENCE ON FILE</text></g>

<line x1="60" y1="392" x2="1220" y2="392" stroke="rgba(255,106,61,.35)" stroke-width="2"/>
<rect class="pulse" x="40" y="388" width="44" height="8" rx="4" fill="#FF6A3D" filter="url(#blur6)" opacity=".9"/>
<text x="64" y="420" class="m" font-size="13" fill="#8A8E96" letter-spacing="1">LEDGER 2026-W48 · 8 COMMITS · 7 AI CO-AUTHORED · 0 EXCEPTIONS · NEXT AUDIT SUN 21:00<tspan class="cur" fill="#8FD3FF"> _</tspan></text>
</svg>
'''
(ROOT / "assets").mkdir(exist_ok=True)
(ROOT / "assets" / "banner.svg").write_text(svg, encoding="utf-8")
print("banner.svg", len(svg) // 1024, "KB")
