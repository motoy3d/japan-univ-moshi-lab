import { expect, test } from "@playwright/test";

test("プライバシーポリシーからお問い合わせを送り、運営者が管理画面で読める", async ({ page }) => {
  await page.goto("/privacy");
  await expect(page.locator(".legal")).not.toContainText("【");
  await page.getByRole("link", { name: "お問い合わせフォーム" }).click();
  await page.getByLabel("種類").selectOption("privacy");
  await page.getByLabel("返信先のメールアドレス").fill("student@example.com");
  await page.getByLabel("内容").fill("受験記録の削除をお願いします");
  await page.getByRole("button", { name: "送信する" }).click();
  await expect(page.getByRole("status")).toContainText("受け付けました");

  await page.goto("/login?next=/admin");
  await page.getByLabel("ユーザー名").fill("admin");
  await page.getByRole("button", { name: "ログイン", exact: true }).click();
  await page.getByRole("tab", { name: "お問い合わせ" }).click();
  await expect(page.getByRole("cell", { name: "受験記録の削除をお願いします" })).toBeVisible();
  await expect(page.getByRole("link", { name: "student@example.com" })).toBeVisible();
});

test("登録なしの受験の前に、利用規約が適用されることを示す", async ({ page }) => {
  for (const path of ["/exams/keio-shogaku-eigo-01", "/exams/keio-shogaku-eigo-p03/take", "/exams/keio-shogaku-eigo-01/take?mode=paper", "/exams/keio-shogaku-eigo-01/answer-key"]) {
    await page.goto(path);
    await expect(page.getByText("利用規約が適用されます")).toBeVisible();
  }
});
