// SNS の共有用の画像（og.png）と、ホーム画面のアイコン（apple-touch-icon.png）を作る。
//   npm run images   （絵柄は Sticker.tsx、ロゴは web/public/favicon.svg を使う。書体を Google Fonts から読むのでネット接続が必要）
// og.png を作り直したら、web/index.html の og:image の ?v= を1つ進める（SNS が古い画像を覚えているため）。
import fs from "node:fs";
import { chromium } from "@playwright/test";
import * as React from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { SUBJECT_LINE } from "../shared/subjects";
import { Sticker } from "../web/src/components/Sticker";

// tsx は web/ の部品を React.createElement の形に変換するので、React を見えるようにしておく
(globalThis as { React?: unknown }).React = React;

const out = "web/public";
const logo = fs.readFileSync(`${out}/favicon.svg`, "utf8");
const css = fs.readFileSync("web/src/styles-sticker.css", "utf8");

// 右側に散らすステッカー（地と同じ黄色になる番号 1・5・9 は避ける）: [演習の ID, 左, 上, 大きさの倍率]
const STICKERS: [string, number, number, number][] = [
  ["keio-shogaku-eigo-p08", 715, 66, 1.75],
  ["keio-shogaku-sekaishi-p06", 945, 82, 1.65],
  ["keio-shogaku-eigo-p07", 838, 240, 1.75],
  ["keio-shogaku-eigo-p10", 722, 418, 1.65],
  ["keio-shogaku-eigo-p12", 938, 410, 1.7],
];
const stickers = STICKERS.map(
  ([id, x, y, z]) => `<div style="position:absolute;left:${x / z}px;top:${y / z}px;zoom:${z}">${renderToStaticMarkup(<Sticker exam={{ id }} got />)}</div>`,
).join("");

const fonts = "https://fonts.googleapis.com/css2?family=Mochiy+Pop+One&family=Noto+Sans+JP:wght@700&display=block";
const og = `<!doctype html><html lang="ja"><meta charset="utf-8"><link rel="stylesheet" href="${fonts}"><style>${css}
* { box-sizing: border-box; } p, h1 { margin: 0; }
body { margin: 0; width: 1200px; height: 630px; position: relative; overflow: hidden; background: #fff; color: #121212; font-family: "Noto Sans JP"; font-weight: 700; }
.panel { position: absolute; inset: 28px 34px 34px 28px; background: #ffcf33; border: 5px solid #121212; border-radius: 36px; box-shadow: 9px 9px 0 #121212; }
.copy { position: absolute; left: 76px; top: 84px; }
.copy p { font-size: 34px; }
h1 { margin: 16px 0 26px; font: 400 76px/1.3 "Mochiy Pop One"; white-space: nowrap; }
.copy .free { display: inline-block; padding: 10px 28px 12px; border-radius: 99px; background: #121212; color: #fff; font-size: 30px; box-shadow: 5px 5px 0 #ff5436; }
.brand { position: absolute; left: 76px; bottom: 76px; display: flex; align-items: center; gap: 16px; font-size: 32px; }
.brand svg { width: 56px; height: 56px; } .brand small { font-size: 25px; margin-left: 8px; }
</style><body><div class="panel"></div>
<div class="copy"><p>慶應義塾大学 商学部の</p><h1>本番と同じ形の<br>予想模試</h1><p class="free">${SUBJECT_LINE}　無料・登録なし</p></div>
${stickers}
<div class="brand">${logo}<span>模試ラボ</span><small>moshi-lab.com</small></div></body></html>`;

const browser = await chromium.launch(process.env.PW_CHROMIUM ? { executablePath: process.env.PW_CHROMIUM } : {});
const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
await page.setContent(og, { waitUntil: "load" });
await page.evaluate(() => document.fonts.ready);
if (!(await page.evaluate(() => [...document.fonts].some((f) => f.family.includes("Mochiy") && f.status === "loaded")))) throw new Error("書体を読み込めませんでした");
await page.screenshot({ path: `${out}/og.png` });

// iPhone は角を自動で丸めるので、四隅まで塗る
await page.setViewportSize({ width: 180, height: 180 });
await page.setContent(`<body style="margin:0">${logo.replace("<svg ", '<svg width="180" height="180" style="display:block" ').replace(' rx="8"', "")}</body>`);
await page.screenshot({ path: `${out}/apple-touch-icon.png` });
await browser.close();
console.log("og.png と apple-touch-icon.png を作りました");
