import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";

async function solveOnPaper(page: Page, id: string, button: string) {
  await page.goto(`/exams/${id}/take?mode=paper`);
  await page.getByRole("button", { name: button, exact: true }).click();
  await page.getByRole("button", { name: "採点する" }).first().click();
  await expect(page).toHaveURL(/\/results\/local\//);
}

test("演習を解くとステッカーがもらえ、2種類解くと苦手ボスが出る", async ({ page }) => {
  await page.goto("/practice?subject=英語");
  await expect(page.locator("#practice-count")).toHaveText("0 / 12 クリア");

  await solveOnPaper(page, "keio-shogaku-eigo-p04", "1番に3");
  await expect(page.getByRole("heading", { name: "ステッカー獲得" })).toBeVisible();
  await expect(page.getByText("英語の大問演習は 1 / 12枚")).toBeVisible();
  const serious = (await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa"]).analyze()).violations.filter((v) => v.impact === "critical" || v.impact === "serious");
  expect(serious.map((v) => `${v.id}（${v.nodes.slice(0, 2).map((n) => n.target.join(" ")).join(", ")}）`)).toEqual([]);

  await page.getByRole("link", { name: "大問演習の一覧を見る" }).click();
  await expect(page.locator("#practice-count")).toHaveText("1 / 12 クリア");
  await expect(page.locator(".boss")).toHaveCount(0);

  await solveOnPaper(page, "keio-shogaku-eigo-p03", "1番に1");
  await page.goto("/practice?subject=英語");
  await expect(page.locator(".stk-art.got")).toHaveCount(2);
  await expect(page.getByRole("heading", { name: /^苦手ボス/ })).toBeVisible();

  // 同じ演習をもう一度解いても、ステッカーは増えない
  await solveOnPaper(page, "keio-shogaku-eigo-p03", "1番に2");
  await expect(page.getByRole("heading", { name: "ステッカー獲得" })).toHaveCount(0);
});

test("結果の全文が10件を超えて消えても、ステッカーは残る", async ({ page }) => {
  await solveOnPaper(page, "keio-shogaku-eigo-p04", "1番に3");
  await page.evaluate(() => localStorage.setItem("moshi.guest.results.v1", "[]"));
  await page.goto("/practice?subject=英語");
  await expect(page.locator("#practice-count")).toHaveText("1 / 12 クリア");
});

test("受験中の画面は、ステッカーの見た目にしない", async ({ page }) => {
  await page.goto("/exams/keio-shogaku-eigo-p03");
  await expect(page.locator("html")).toHaveAttribute("data-palette", "pop");
  await page.getByRole("link", { name: /今すぐ解く/ }).click();
  await expect(page.locator("html")).toHaveAttribute("data-palette", "sky");
});

test("大問演習がホームにあったころのリンクは、大問演習のページへ移る", async ({ page }) => {
  await page.goto(`/?subject=${encodeURIComponent("世界史")}#practice`);
  await expect(page).toHaveURL(/\/practice\?subject=/);
  await expect(page.locator("#practice-count")).toHaveText("0 / 6 クリア");
});
