// 論文テスト: 語群・接続語・数値・抜き出しに答えて採点するまで
import { expect, test } from "@playwright/test";

const id = "keio-shogaku-ronbun-01";

test("論文テスト: 数値・抜き出しに答えて採点できる", async ({ page }) => {
  await page.goto(`/exams/${id}/take`);
  await page.getByRole("button", { name: "試験を開始する" }).click();
  await page.locator(".passage .blank").first().click();
  await page.locator(".pick", { hasText: "客観的" }).first().click();
  await page.getByRole("tab", { name: "設問" }).click();
  await page.getByLabel("数値(17-19)").fill("175");
  await page.getByLabel("記述(ア)").fill("温度計");
  await page.getByRole("button", { name: /大問II へ/ }).click();
  await page.getByRole("tab", { name: "設問" }).click();
  await page.getByLabel("数値(51-52)").fill("０９"); // 全角・上の位の 0 も受け付ける
  await page.getByRole("button", { name: "解答を提出する" }).click();
  await page.getByRole("button", { name: "提出して採点する" }).click();
  await expect(page.getByText("自動採点 11 / 81点")).toBeVisible();
  // 論文テストの大問演習はまだないので、おすすめは出さない
  await expect(page.getByRole("heading", { name: /^続けて解く|^解答・解説/ }).first()).toBeVisible();
  await expect(page.locator(".review-practice")).toHaveCount(0);
});

test("論文テスト: ホームの模試の一覧に出て、演習がない科目は大問演習の絞り込みに出さない", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: /^論文テスト/ })).toBeVisible();
  await page.goto("/practice");
  await expect(page.getByRole("tab", { name: "世界史" })).toBeVisible();
  await expect(page.getByRole("tab", { name: "論文テスト" })).toHaveCount(0);
});
