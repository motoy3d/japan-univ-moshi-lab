import { expect, test } from "@playwright/test";

const url = "/exams/keio-shogaku-eigo-02/print";
const button = { name: "印刷 / PDFで保存" };

test("印刷ボタン: 押した操作の中で印刷を呼び、開けば案内は出さない", async ({ page }) => {
  await page.addInitScript(() => {
    const w = window as unknown as { inClick: boolean; printed: boolean[] };
    w.printed = [];
    document.addEventListener("click", () => { w.inClick = true; setTimeout(() => (w.inClick = false), 0); }, true);
    window.print = () => { w.printed.push(w.inClick); window.dispatchEvent(new Event("beforeprint")); };
  });
  await page.goto(url);
  await page.getByRole("button", button).click();
  expect(await page.evaluate(() => (window as unknown as { printed: boolean[] }).printed)).toEqual([true]);
  await page.waitForTimeout(1800);
  await expect(page.getByText("印刷画面が開かないときは")).toHaveCount(0);
});

test("印刷ボタン: 印刷が無視されるブラウザでは開き方を案内する", async ({ page }) => {
  await page.addInitScript(() => { window.print = () => {}; });
  await page.goto(url);
  await page.getByRole("button", button).click();
  await expect(page.getByText("印刷画面が開かないときは")).toBeVisible();
});

test("印刷ボタン: 書体が届かなくても、準備中と表示したあと印刷できる", async ({ page }) => {
  await page.route(/fonts\.gstatic/, () => {});
  await page.goto(url);
  await expect(page.getByRole("button", { name: "印刷の準備中…" })).toBeDisabled();
  await expect(page.getByRole("button", button)).toBeEnabled({ timeout: 8000 });
});

const asHomeScreenApp = () => {
  const w = window as unknown as { shared: { name: string; type: string; active: boolean }[] };
  w.shared = [];
  Object.defineProperty(navigator, "standalone", { value: true });
  Object.defineProperty(navigator, "canShare", { value: () => true });
  Object.defineProperty(navigator, "share", {
    value: async (d: { files: File[] }) => { w.shared.push({ name: d.files[0].name, type: d.files[0].type, active: navigator.userActivation.isActive }); },
  });
};

test("ホーム画面のアプリ: 印刷の代わりに PDF を共有する", async ({ page }) => {
  await page.addInitScript(asHomeScreenApp);
  const asked: string[] = [];
  await page.route("**/pdf/*.pdf", (r) => { asked.push(new URL(r.request().url()).pathname); return r.fulfill({ contentType: "application/pdf", body: "%PDF-1.4 test" }); });
  await page.goto(url);
  await page.getByRole("button", { name: "PDFを共有・印刷" }).click();
  const shared = await page.evaluate(() => (window as unknown as { shared: unknown[] }).shared);
  expect(shared).toEqual([{ name: expect.stringMatching(/第2回.*\.pdf$/), type: "application/pdf", active: true }]);
  await page.getByLabel("文字を大きく").check();
  await expect(page.getByRole("button", { name: "PDFを共有・印刷" })).toBeEnabled();
  expect(new Set(asked)).toEqual(new Set(["/pdf/keio-shogaku-eigo-02.pdf", "/pdf/keio-shogaku-eigo-02-large.pdf"]));
});

test("ホーム画面のアプリ: PDF がなく画面の HTML が返ったときは、Safari での開き方を案内する", async ({ page }) => {
  await page.addInitScript(asHomeScreenApp);
  await page.route("**/pdf/*.pdf", (r) => r.fulfill({ contentType: "text/html", body: "<!doctype html>" }));
  await page.goto("/exams/keio-shogaku-eigo-02/answer-key");
  await page.getByRole("button", { name: "解答・解説を開く" }).click();
  await expect(page.getByText("このアプリからは印刷できませんでした")).toBeVisible();
  await expect(page.getByRole("button", { name: "PDFを共有・印刷" })).toBeDisabled();
});
