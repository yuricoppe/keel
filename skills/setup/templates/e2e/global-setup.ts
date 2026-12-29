// keel template. Fails fast, with the reason, when the target cannot be
// reached, instead of letting every test time out on a login or challenge page.
import type { FullConfig } from '@playwright/test';

export default async function globalSetup(config: FullConfig) {
  const target = process.env.E2E_BASE_URL;
  if (!target) return; // local server: Playwright waits for it itself

  const bypass = process.env.VERCEL_AUTOMATION_BYPASS_SECRET;
  const res = await fetch(target, {
    redirect: 'manual',
    headers: bypass ? { 'x-vercel-protection-bypass': bypass } : {},
  });

  if (res.headers.get('x-vercel-mitigated') === 'challenge') {
    throw new Error(`${target} answered with a firewall challenge. Wait for it to clear, or use the protection bypass secret.`);
  }
  if (res.status === 401 || res.status === 403 || (res.status >= 300 && res.status < 400)) {
    throw new Error(
      bypass
        ? `${target} refused the protection bypass secret (HTTP ${res.status}).`
        : `${target} is protected (HTTP ${res.status}). Set VERCEL_AUTOMATION_BYPASS_SECRET.`,
    );
  }
  if (!res.ok) throw new Error(`${target} answered HTTP ${res.status}.`);
  void config;
}
