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
