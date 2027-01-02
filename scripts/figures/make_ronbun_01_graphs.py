# 論文テスト 第1回 大問II 問3 のグラフ（4つの選択肢）→ web/public/figures/keio-shogaku-ronbun-01-graphs.svg
import math
import pathlib

OUT = pathlib.Path(__file__).resolve().parents[2] / "web/public/figures/keio-shogaku-ronbun-01-graphs.svg"
FONT = "'Noto Serif JP','Hiragino Mincho ProN','Yu Mincho',serif"
PW, PH, GX, GY, L, T = 196, 150, 82, 78, 58, 34  # 1つのグラフの大きさと余白
curves = [
    lambda r: 0.8 * r,
    lambda r: 0.85 * (1 - math.exp(-5 * r)) / (1 - math.exp(-5)),
    lambda r: r / (1 - r) / 12,
    lambda r: 0.8 * (1 / (1 + math.exp(-14 * (r - 0.55))) - 1 / (1 + math.exp(7.7))),
]
g = []
for i, f in enumerate(curves):
    x0, y0 = L + (i % 2) * (PW + GX), T + (i // 2) * (PH + GY)
    pts = []
    for k in range(0, 1001):
        r = k / 1000
        if r >= 1 and i == 2:
            break
        v = f(r)
        if v > 1:
            break
        pts.append(f"{x0 + r * PW:.1f},{y0 + PH - v * PH:.1f}")
    g.append(f'<text x="{x0 + PW / 2}" y="{y0 - 14}" font-size="16" font-weight="700" text-anchor="middle">グラフ{i + 1}</text>')
    g.append(f'<path d="M{x0} {y0 - 4}V{y0 + PH}H{x0 + PW + 12}" fill="none" stroke="#000" stroke-width="1.4"/>')
    g.append(f'<path d="M{x0 + PW} {y0}V{y0 + PH}" stroke="#000" stroke-width="1" stroke-dasharray="4 4"/>')
    g.append(f'<polyline points="{" ".join(pts[::5] + [pts[-1]])}" fill="none" stroke="#000" stroke-width="2.4"/>')
    g.append(f'<text x="{x0}" y="{y0 + PH + 18}" font-size="13" text-anchor="middle">0</text><text x="{x0 + PW}" y="{y0 + PH + 18}" font-size="13" text-anchor="middle">100％</text><text x="{x0 + PW / 2}" y="{y0 + PH + 18}" font-size="14" text-anchor="middle">稼働率</text>')
    g.append(f'<text x="{x0 - 30}" y="{y0 + 32}" font-size="14" text-anchor="middle">' + "".join(f'<tspan x="{x0 - 18}" dy="{0 if j == 0 else 17}">{c}</tspan>' for j, c in enumerate("待ち時間W")) + "</text>")
W, H = L + 2 * PW + GX + 30, T + 2 * PH + GY + 30
OUT.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}"><rect width="100%" height="100%" fill="#fff"/>' + "".join(g) + "</svg>\n", encoding="utf-8")
print(OUT)
