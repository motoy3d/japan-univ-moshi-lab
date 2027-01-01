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

test("お問い合わせフォームの入力欄とボタンが、幅の狭い画面でもカードの内側に収まる", async ({ page }) => {
  for (const width of [320, 393, 412]) {
    await page.setViewportSize({ width, height: 852 });
    await page.goto("/contact");
    await expect(page.getByRole("button", { name: "送信する" })).toBeVisible();
    const over = await page.locator("form.card").evaluate((form) => {
      const style = getComputedStyle(form);
      const right = form.getBoundingClientRect().right - parseFloat(style.paddingRight) - parseFloat(style.borderRightWidth);
      return [...form.querySelectorAll("label, select, input, textarea, p, button")]
        .filter((el) => el.getBoundingClientRect().right > right + 0.5)
        .map((el) => `${el.tagName} +${(el.getBoundingClientRect().right - right).toFixed(1)}px`);
    });
    expect(over, `画面幅 ${width}px`).toEqual([]);
  }
});
