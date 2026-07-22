import { expect, test } from "@playwright/test";

test("home page renders the Forge hero", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: /forge/i })).toBeVisible();
  await expect(page.getByRole("button", { name: /get started/i })).toBeVisible();
});
