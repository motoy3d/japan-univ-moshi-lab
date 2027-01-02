# 論文テスト 大問演習2 問3 のグラフ（4つの選択肢）→ web/public/figures/keio-shogaku-ronbun-p02-graphs.svg
# 仕入れる数（10〜50束）ごとの利益の平均。正解のグラフ3は、本文の割合から計算した値で描く。
import pathlib

OUT = pathlib.Path(__file__).resolve().parents[2] / "web/public/figures/keio-shogaku-ronbun-p02-graphs.svg"
FONT = "'Noto Serif JP','Hiragino Mincho ProN','Yu Mincho',serif"
PW, PH, GX, GY, L, T = 196, 150, 82, 78, 58, 34  # 1つのグラフの大きさと余白
QS, DEMAND = [10, 20, 30, 40, 50], {10: 10, 20: 20, 30: 40, 40: 20, 50: 10}


def profit(q):
    return sum(w * (1200 * min(q, d) - 300 * q) for d, w in DEMAND.items()) / 100


assert [profit(q) for q in QS] == [9000, 16800, 22200, 22800, 21000]
curves = [
    [9000, 16800, 21600, 24000, 24600],
    [9000, 18000, 22800, 18000, 9000],
    [profit(q) for q in QS],
    [18600, 22800, 19200, 13800, 7200],
]
g = []
for i, ys in enumerate(curves):
    x0, y0 = L + (i % 2) * (PW + GX), T + (i // 2) * (PH + GY)
    xs = [x0 + 16 + k * 41 for k in range(5)]
    pts = [(x, y0 + PH - y / 27000 * PH) for x, y in zip(xs, ys)]
    g.append(f'<text x="{x0 + PW / 2}" y="{y0 - 14}" font-size="16" font-weight="700" text-anchor="middle">グラフ{i + 1}</text>')
    g.append(f'<path d="M{x0} {y0 - 4}V{y0 + PH}H{x0 + PW + 12}" fill="none" stroke="#000" stroke-width="1.4"/>')
    g += [f'<path d="M{x} {y0}V{y0 + PH}" stroke="#000" stroke-width=".7" stroke-dasharray="3 4"/>' for x in xs]
    g.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="#000" stroke-width="2.2"/>')
    g += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6"/>' for x, y in pts]
    g += [f'<text x="{x}" y="{y0 + PH + 17}" font-size="13" text-anchor="middle">{q}</text>' for x, q in zip(xs, QS)]
    g.append(f'<text x="{x0 + PW / 2}" y="{y0 + PH + 34}" font-size="13" text-anchor="middle">仕入れる数（束）</text>')
    g.append(f'<text font-size="14" text-anchor="middle">' + "".join(f'<tspan x="{x0 - 18}" y="{y0 + 32 + 17 * j}">{c}</tspan>' for j, c in enumerate("利益の平均")) + "</text>")
W, H = L + 2 * PW + GX + 30, T + 2 * PH + GY + 44
OUT.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}"><rect width="100%" height="100%" fill="#fff"/>' + "".join(g) + "</svg>\n", encoding="utf-8")
print(OUT)
