// The Playwright half of kit/verify.py (restructure C5). `python3 verify.py` writes .verify-routes.json and runs this.
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests',
  outputDir: './test-results',
  workers: 4,
  fullyParallel: true,
  retries: 0,
  forbidOnly: true,
  reporter: 'list',
  // CHROMIUM_PATH: a Chromium already on the machine; unset, Playwright uses the one `npx playwright install chromium` put there
  use: { trace: 'off', launchOptions: process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {} },
  projects: [{ name: 'site' }],
});
