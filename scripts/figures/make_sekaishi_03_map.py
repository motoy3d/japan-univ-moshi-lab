# 世界史 第3回 大問III 問4 の地図（イギリスが獲得した拠点 A〜D）を SVG で作る。できた SVG は web/public/figures/ に置き、コミットする。
#   python3 -I scripts/figures/make_sekaishi_03_map.py <ne_50m_land.geojson>
# 入力（コミットしない）: Natural Earth 1:50m Land（パブリックドメイン）
#   https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_land.geojson
# 印の位置（経度・緯度）: A ジブラルタル、B ケープタウン、C シンガポール、D 香港
import json
import pathlib
import sys

OUT = pathlib.Path(__file__).resolve().parents[2] / "web" / "public" / "figures"
FONT = "'Hiragino Mincho ProN','Yu Mincho','Noto Serif JP',serif"


def make_map(geojson_path):
    lon0, lon1, lat0, lat1 = -25.0, 128.0, -42.0, 52.0
    W = 640
    sx = W / (lon1 - lon0)
    H = round((lat1 - lat0) * sx)
    pad = 2.0

    def xy(lon, lat):
        lon = min(max(lon, lon0 - pad), lon1 + pad)
        lat = min(max(lat, lat0 - pad), lat1 + pad)
        return (lon - lon0) * sx, (lat1 - lat) * sx

    data = json.loads(pathlib.Path(geojson_path).read_text(encoding="utf-8"))
    paths = []
    for f in data["features"]:
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            for ring in poly:
                lons = [p[0] for p in ring]
                lats = [p[1] for p in ring]
                if max(lons) < lon0 or min(lons) > lon1 or max(lats) < lat0 or min(lats) > lat1:
                    continue
                pts, last = [], None
                for lon, lat in ring:
                    x, y = xy(lon, lat)
                    p = (round(x, 1), round(y, 1))
                    if p != last:
                        pts.append(p)
                        last = p
                if len(pts) < 4:
                    continue
                paths.append("M" + "L".join(f"{x},{y}" for x, y in pts) + "Z")

    marks = [("A", -5.35, 36.14, -16, -6), ("B", 18.42, -33.92, 8, 14), ("C", 103.82, 1.35, -8, 18), ("D", 114.17, 22.30, 8, -4)]
    m = []
    for label, lon, lat, dx, dy in marks:
        x, y = xy(lon, lat)
        m.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#000"/>')
        m.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" font-size="15" font-weight="700" font-family="{FONT}">{label}</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="ヨーロッパ・アフリカ・アジアの地図。A〜Dの4か所に印がある">
<rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>
<path d="{''.join(paths)}" fill="#d9d9d9" stroke="#555" stroke-width="0.5" fill-rule="evenodd"/>
{''.join(m)}
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="none" stroke="#000"/>
</svg>
'''
    (OUT / "keio-shogaku-sekaishi-03-map.svg").write_text(svg, encoding="utf-8")
    print(f"地図: {len(paths)} 本の輪郭、{len(svg) // 1024} KB")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    make_map(sys.argv[1])
