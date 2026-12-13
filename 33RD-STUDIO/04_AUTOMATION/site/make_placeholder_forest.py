#!/usr/bin/env python3
"""Generates a PLACEHOLDER white-forest-with-threads SVG for local theme previews.
It stands in for the existing brand photograph on 33rd.ghost.io, which could not be
downloaded from this environment. Replace it with the real brand asset before launch.
Deterministic (seed 33)."""
import random, sys
W, H = 2400, 1350
rng = random.Random(33)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A white birch forest in fog, crossed by fine colored threads">',
       '<defs><linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBFAF8"/><stop offset=".62" stop-color="#F3F1EC"/><stop offset="1" stop-color="#E9E6E0"/></linearGradient>',
       '<radialGradient id="glow" cx=".55" cy=".35" r=".7"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".9"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient></defs>',
       f'<rect width="{W}" height="{H}" fill="url(#fog)"/>']
trunks = []
for layer, (n, op, wmin, wmax) in enumerate([(26, .18, 10, 22), (18, .35, 18, 34), (11, .62, 30, 52), (6, .9, 46, 78)]):
    for _ in range(n):
        x = rng.uniform(-40, W + 40); w = rng.uniform(wmin, wmax); lean = rng.uniform(-14, 14)
        trunks.append((x, w, layer))
        g = 236 - layer * 5
        out.append(f'<path d="M{x:.0f} {H} L{x+lean:.0f} -10 L{x+lean+w*.86:.0f} -10 L{x+w:.0f} {H} Z" fill="rgb({g},{g-2},{g-6})" fill-opacity="{op}"/>')
        for _ in range(int(5 + layer * 4)):
            y = rng.uniform(0, H); t = y / H; bx = x + lean * (1 - t)
            bw = w * rng.uniform(.25, .7); bh = rng.uniform(2, 5 + layer * 2)
            out.append(f'<rect x="{bx + rng.uniform(0, w - bw):.0f}" y="{y:.0f}" width="{bw:.0f}" height="{bh:.1f}" rx="1.5" fill="#3a3733" fill-opacity="{op*.55:.2f}"/>')
out.append(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')
colors = ["#B8893A", "#5E7F86", "#8A1824", "#7C6A9A", "#B07A6B", "#4F6D52", "#C2A25A", "#3F5E7A"]
near = [t for t in trunks if t[2] >= 2]
for i in range(34):
    a, b = rng.sample(near, 2)
    while abs(a[0] - b[0]) < 420:
        a, b = rng.sample(near, 2)
    y1 = rng.uniform(H * .3, H * .75); y2 = y1 + rng.uniform(-H * .12, H * .12)
    x1, x2 = a[0] + a[1] / 2, b[0] + b[1] / 2
    sag = rng.uniform(10, 70)
    c = colors[i % len(colors)] if i % 9 else "#8A1824"
    out.append(f'<path d="M{x1:.0f} {y1:.0f} Q{(x1+x2)/2:.0f} {max(y1,y2)+sag:.0f} {x2:.0f} {y2:.0f}" stroke="{c}" stroke-width="{rng.uniform(1.4, 2.6):.1f}" fill="none" stroke-opacity="{rng.uniform(.55,.9):.2f}" stroke-linecap="round"/>')
out.append(f'<path d="M{W*.18:.0f} {H*.56:.0f} Q{W*.5:.0f} {H*.62:.0f} {W*.86:.0f} {H*.52:.0f}" stroke="#8A1824" stroke-width="3.2" fill="none" stroke-linecap="round"/>')
out.append("</svg>")
open(sys.argv[1], "w").write("\n".join(out))
