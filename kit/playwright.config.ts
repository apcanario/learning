// The Playwright half of kit/verify.py (restructure C5). `python3 verify.py` writes .verify-routes.json and runs this.
import { defineConfig, webkit } from '@playwright/test';
import * as fs from 'fs';

// S4: the history and pause specs run a second time in WebKit, where it is installed; elsewhere those tests are skipped
// (never passed) and this line says so
if (!fs.existsSync(webkit.executablePath()) && process.env.TEST_WORKER_INDEX === undefined)
  console.log('webkit: not available here; history, the scroll save and the pause observer left to an iPhone (P-NAV3)');

const chromium = process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {};

export default defineConfig({
  testDir: './tests',
  outputDir: './test-results',
  workers: 4,
  fullyParallel: true,
  retries: 0,
  forbidOnly: true,
  reporter: 'list',
  // CHROMIUM_PATH: a Chromium already on the machine; unset, Playwright uses the one `npx playwright install chromium` put there
  use: { trace: 'off', launchOptions: chromium },
  projects: [
    // C5 S6: no GPU process and no GPU compositing. A machine with no GPU drew every frame twice over in software; the
    // checks read the same values without it, and the gate is bound by the processor
    { name: 'site', testIgnore: /(frames|perf)\.spec\.ts/, use: { launchOptions: { ...chromium, args: ['--disable-gpu', '--disable-gpu-compositing'] } } },
    { name: 'webkit', testMatch: /(history|pause)\.spec\.ts/, use: { browserName: 'webkit', launchOptions: {} } },
    // the frame rate and the load measure the machine: alone, on 1 worker, only when asked (verify.py's full run sets FRAMES)
    ...(process.env.FRAMES ? [{ name: 'frames', testMatch: /(frames|perf)\.spec\.ts/, workers: 1 }] : []),
  ],
});
