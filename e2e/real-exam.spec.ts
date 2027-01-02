// 試験監督モード・1日通し模試・本番との比較を、時計を進めて通しで確かめる
import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";

const noSerious = async (page: Page) => {
  const r = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa"]).analyze();
  expect(r.violations.filter((v) => v.impact === "critical" || v.impact === "serious").map((v) => `${v.id} ${v.nodes[0].target.join(" ")}`)).toEqual([]);
};

test("試験監督モード: 始める → 途中で開き直す → 早く終える → 時間が答えの入力に入る", async ({ page }) => {
  await page.clock.install({ time: new Date() });
  await page.goto("/exams/keio-shogaku-eigo-01");
  await page.getByRole("link", { name: "試験監督モードで時間を計る" }).click();
  await noSerious(page);
  await page.getByRole("button", { name: /今すぐ始める/ }).click();
  await expect(page.getByRole("timer")).toHaveText(/^(90:00|89:5\d)$/);
  await noSerious(page);
  await page.clock.fastForward("50:00");
  await page.reload();
  await expect(page.getByRole("timer")).toHaveText(/^(40:00|39:\d\d)$/);
  await expect(page.getByRole("button", { name: "音を有効にする" })).toBeVisible();
  await page.getByRole("button", { name: "終わりにする" }).click();
  await page.getByRole("button", { name: "解き終えた" }).click();
  await expect(page.getByRole("heading", { name: "終了です" })).toBeVisible();
  await page.getByRole("link", { name: "答えを入力して採点" }).click();
  await expect(page.getByLabel("かかった時間")).toHaveValue("50");
});

test("1日通し模試: 3科目を採点し、論述の自己採点まで入れて合格最低点と比べる", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("link", { name: /1日通し模試/ }).click();
  await expect(page.getByLabel("英語の回")).toHaveValue("keio-shogaku-eigo-05");
  await noSerious(page);
  await page.getByRole("button", { name: "この組み合わせで準備する" }).click();
  await expect(page.getByText("これから")).toHaveCount(3);
  await expect(page.getByRole("link", { name: "試験監督モードで受ける" }).first()).toHaveAttribute("href", /eigo-05\/proctor\?at=10:00$/);
  await noSerious(page);

  for (const id of ["keio-shogaku-eigo-05", "keio-shogaku-sekaishi-04", "keio-shogaku-ronbun-01"]) {
    await page.goto(`/exams/${id}/take?mode=paper`);
    await page.getByRole("button", { name: "採点する" }).first().click();
    await expect(page).toHaveURL(/\/results\/local\//);
    await expect(page.getByRole("heading", { name: /本番と比べる/ })).toBeVisible();
    await expect(page.getByText("B方式 合格最低点")).toBeVisible();
    const essays = page.locator("select").and(page.getByLabel(/の自己採点$/));
    for (let i = 0; i < (await essays.count()); i++) await essays.nth(i).selectOption("1");
    await page.getByRole("link", { name: /時間割に戻る/ }).click();
  }
  await expect(page.getByRole("heading", { name: "3科目の合計" })).toBeVisible();
  await expect(page.getByText(/合格最低点 300点まで/)).toBeVisible();
  await expect(page.getByText("未採点")).toHaveCount(0);
  await expect(page.locator(".full-score")).toContainText("/ 400点");
  await noSerious(page);
});
