// 印刷用の PDF を作る: npm run pdf（npm run build のあとに実行）
// iPhone のホーム画面に追加したアプリでは印刷画面を開けないので、代わりに共有する PDF を、公開する画面そのものから作る。
//   web/dist/pdf/<模試ID>.pdf        問題と解答用紙（A4）
//   web/dist/pdf/<模試ID>-large.pdf  文字を大きくしたもの
//   web/dist/pdf/<模試ID>-key.pdf    解答・解説
//   web/dist/pdf/<模試ID>-ja.pdf     全訳（あるものだけ）
import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { chromium } from "@playwright/test";
import { EXAMS, findExam } from "../content/index";
import { hasTranslation } from "../shared/scoring";

const root = path.resolve(import.meta.dirname, "..");
const done = path.join(root, "web/dist/pdf");
const out = path.join(root, "web/dist/pdf-building"); // 全部できてから pdf/ にする（途中で失敗した半端なものを公開しない）
if (!fs.existsSync(path.join(root, "web/dist/index.html"))) throw new Error("先に npm run build を実行する");
for (const d of [done, out]) fs.rmSync(d, { recursive: true, force: true });
fs.mkdirSync(out, { recursive: true });

const [API, WEB] = [8795, 5195];
const bin = (n: string) => path.join(root, "node_modules/.bin", n);
const servers = [
  spawn(process.execPath, ["--import", "tsx", "api/src/local-server.ts"], { cwd: root, env: { ...process.env, DATA_FILE: "memory", PORT: String(API) }, stdio: "ignore" }),
  spawn(bin("vite"), ["preview", "--port", String(WEB), "--strictPort"], { cwd: path.join(root, "web"), env: { ...process.env, API_PORT: String(API) }, stdio: "ignore" }),
];
const base = `http://localhost:${WEB}`;
const jobs = EXAMS.flatMap((e) => [
  { file: e.id, url: `/exams/${e.id}/print?paper=A4&parts=cover,booklet,mark,write` },
  { file: `${e.id}-large`, url: `/exams/${e.id}/print?paper=A4&parts=cover,booklet,mark,write&text=large` },
  { file: `${e.id}-key`, url: `/exams/${e.id}/answer-key`, key: true },
  ...(hasTranslation(e) ? [{ file: `${e.id}-ja`, url: `/exams/${e.id}/answer-key?view=translation`, key: true }] : []),
]);

try {
  for (let i = 0; ; i++) {
    const ok = await Promise.all([fetch(`${base}/`), fetch(`${base}/api/health`)]).then((r) => r.every((x) => x.ok), () => false);
    if (ok) break;
    if (i > 60) throw new Error("確認用のサーバーが起動しない");
    await new Promise((r) => setTimeout(r, 500));
  }
  const browser = await chromium.launch(process.env.PW_CHROMIUM ? { executablePath: process.env.PW_CHROMIUM } : {});
  let bytes = 0;
  const context = await browser.newContext();
  // 解答・解説の API には1日の回数の上限があるので、同じ中身をここで返す
  await context.route("**/api/guest/answer-key", (r) => r.fulfill({ json: findExam(r.request().postDataJSON().examId) }));
  const worker = async () => {
    const page = await context.newPage();
    for (let job = jobs.shift(); job; job = jobs.shift()) {
      await page.goto(base + job.url);
      if ("key" in job) await page.getByRole("button", { name: "解答・解説を開く" }).click();
      await page.locator(".print-stage .sheet").first().waitFor();
      // 書体が届かないまま作ると見た目が変わるので、読み終えるまで待つ（書体の定義そのものも後から届く）。届かなければ失敗させる
      await page.waitForFunction(
        (names) => document.fonts.status === "loaded" && names.every((n) => [...document.fonts].some((f) => f.family.includes(n) && f.status === "loaded")),
        ["Noto Serif JP", "Tinos"],
        { timeout: 30_000 },
      );
      await page.waitForLoadState("networkidle");
      await page.evaluate(() => document.fonts.ready);
      const pdf = await page.pdf({ path: path.join(out, `${job.file}.pdf`), preferCSSPageSize: true, printBackground: true });
      bytes += pdf.length;
    }
  };
  const total = jobs.length;
  await Promise.all(Array.from({ length: 4 }, worker));
  await browser.close();
  fs.renameSync(out, done);
  console.log(`✓ 印刷用の PDF: ${total}件（計 ${(bytes / 1e6).toFixed(0)}MB）`);
} finally {
  for (const s of servers) s.kill();
  fs.rmSync(out, { recursive: true, force: true });
}
