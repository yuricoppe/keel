// keel template for a web project's Playwright config. The ticket that adds
// the stack copies it and adapts the commands, the port and the projects.
//
// Local:   pnpm e2e                                  builds, serves, tests
// Staged:  E2E_BASE_URL=<deployment url> pnpm e2e    tests a deployment, no local server
//
// A protected deployment (Vercel Deployment Protection) is reached with the
// project's Protection Bypass for Automation secret in the environment as
// VERCEL_AUTOMATION_BYPASS_SECRET. The owner creates it and hands it over
// without pasting it (see keel's release skill, references/vercel.md).
import { defineConfig, devices } from '@playwright/test';

const staged = process.env.E2E_BASE_URL;
const bypass = process.env.VERCEL_AUTOMATION_BYPASS_SECRET;
const port = Number(process.env.E2E_PORT ?? 4173);

export default defineConfig({
  testDir: 'e2e',
  globalSetup: './e2e/global-setup.ts',
  fullyParallel: true,
  retries: process.env.CI ? 1 : 0,
  reporter: process.env.CI ? [['github'], ['html', { open: 'never' }]] : 'list',
  use: {
    baseURL: staged ?? `http://localhost:${port}`,
    // Screenshots of each state the tests reach: the pull request's evidence
    // when no preview image can be attached.
    screenshot: 'on',
    trace: 'retain-on-failure',
    extraHTTPHeaders: bypass
      ? { 'x-vercel-protection-bypass': bypass, 'x-vercel-set-bypass-cookie': 'true' }
      : {},
  },
  projects: [
    { name: 'desktop', use: { ...devices['Desktop Chrome'] } },
    { name: 'mobile', use: { ...devices['Pixel 7'] } },
  ],
  // No local server when a deployment is the target.
  webServer: staged
    ? undefined
    : {
        command: `pnpm build && pnpm preview --port ${port} --strictPort`,
        port,
        reuseExistingServer: false,
      },
});
