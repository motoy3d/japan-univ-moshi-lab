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
  // 論述の欄は字数だけを示し、自己採点の説明は提出後に出す
  await expect(page.getByPlaceholder("25字以内で記述", { exact: true }).first()).toBeVisible();
  await expect(page.getByText("自己採点")).toHaveCount(0);
  await page.getByRole("button", { name: /大問II へ/ }).click();
  await page.getByRole("tab", { name: "設問" }).click();
  await page.getByLabel("数値(51-52)").fill("０９"); // 全角・上の位の 0 も受け付ける
  await page.getByRole("button", { name: "解答を提出する" }).click();
  await page.getByRole("button", { name: "提出して採点する" }).click();
  await expect(page.getByText("自動採点 11 / 81点")).toBeVisible();
  await expect(page.getByText("論述4問は、自分で点を付けます")).toBeVisible();
  // 論述の自己採点は、0点を付けたものと未採点を区別する。A方式は論文テストを使わないので比べない
  const pass = page.getByRole("region", { name: "2026年度の本番と比べる" });
  await expect(pass).not.toContainText("A方式");
  await expect(pass).toContainText("論述は自己採点すると加わります");
  const essays = page.locator("select").and(page.getByLabel(/の自己採点$/));
  for (let i = 0; i < (await essays.count()); i++) await essays.nth(i).selectOption("0");
  await expect(pass).not.toContainText("論述は自己採点すると加わります");
});

test("論文テスト: 大問演習を解いて採点できる", async ({ page }) => {
  await page.goto("/exams/keio-shogaku-ronbun-p02/take");
  await page.getByRole("button", { name: "試験を開始する" }).click();
  await page.getByRole("tab", { name: "設問" }).click();
  await page.getByLabel("数値(15-19)").fill("15000"); // 5桁
  await page.getByLabel("数値(20-21)").fill("26");
  await page.getByRole("button", { name: "解答を提出する" }).click();
  await page.getByRole("button", { name: "提出して採点する" }).click();
  await expect(page.getByText("自動採点 4 / 39点")).toBeVisible();
});
