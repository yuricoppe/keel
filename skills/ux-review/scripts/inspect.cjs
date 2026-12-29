#!/usr/bin/env node
/*
 * keel ux-review: capture the evidence a UX review needs from a running page.
 *
 * For each viewport it writes, under --out:
 *   <vp>-screenshot.png   full-page screenshot
 *   <vp>-aria.yml         the accessibility tree as Playwright's ARIA snapshot
 *   <vp>-tab-walk.json    each Tab stop: role, name, box, focus indicator, obscured or not
 *   <vp>-axe.json         axe-core violations for WCAG 2.0/2.1/2.2 A and AA rules
 *   <vp>-targets.json     interactive elements smaller than 24x24 CSS px
 * and summary.json with the counts.
 *
 * It needs `playwright` and `@axe-core/playwright`. Run it from the root of a
 * project that has them as dependencies (npm, pnpm or yarn: they are resolved
 * from the current directory), or install them once somewhere and point
 * NODE_PATH there:
 *   npm i --prefix ~/.keel-inspect playwright @axe-core/playwright
 *   npx --prefix ~/.keel-inspect playwright install chromium
 *   NODE_PATH=~/.keel-inspect/node_modules node inspect.cjs --url http://localhost:5173
 *
 * Options:
 *   --url <url>                   page to inspect (required)
 *   --out <dir>                   output folder (default ./ux-evidence)
 *   --viewports 375x812,1280x800  comma-separated WIDTHxHEIGHT
 *   --setup <file.cjs>            module exporting async (page) => {} that drives the
 *                                 page into the state under review (fill a form, mock a
 *                                 failing request with page.route, click "Pay")
 *   --tabs <n>                    Tab presses in the keyboard walk (default 30)
 *   --reduced-motion              emulate prefers-reduced-motion: reduce
 *   --dark                        emulate prefers-color-scheme: dark
 *   --browser <path>              use an installed Chrome or Chromium instead of
 *                                 Playwright's download (also: KEEL_BROWSER env var)
 *   --storage-state <file>        start with a saved session (cookies, storage),
 *                                 e.g. for a deployment behind a login
 *   --header <name>=<ENV_VAR>     send a header whose value is read from an environment
 *                                 variable, e.g. x-vercel-protection-bypass=VERCEL_AUTOMATION_BYPASS_SECRET;
 *                                 repeatable; the value is never printed
 */
'use strict';

const fs = require('node:fs');
const path = require('node:path');

function parseArgs(argv) {
  const args = { out: 'ux-evidence', viewports: '375x812,1280x800', tabs: 30 };
  args.headers = {};
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--header') {
      const [name, envVar] = String(argv[++i]).split('=');
      if (!name || !envVar || process.env[envVar] === undefined) {
        throw new Error(`--header needs <name>=<ENV_VAR> with ENV_VAR set (got ${name}=${envVar})`);
      }
      args.headers[name] = process.env[envVar];
    } else if (a === '--reduced-motion') args.reducedMotion = true;
    else if (a === '--dark') args.dark = true;
    else if (a.startsWith('--')) args[a.slice(2)] = argv[++i];
  }
  if (!args.url) throw new Error('--url is required');
  args.tabs = Number(args.tabs);
  args.viewports = String(args.viewports).split(',').map((v) => {
    const [w, h] = v.split('x').map(Number);
    if (!w || !h) throw new Error(`bad viewport: ${v}`);
    return { width: w, height: h, label: `${w}x${h}` };
  });
  return args;
}

async function tabWalk(page, presses) {
  const stops = [];
  for (let i = 0; i < presses; i++) {
    await page.keyboard.press('Tab');
    const info = await page.evaluate(() => {
      const el = document.activeElement;
      if (!el || el === document.body) return null;
      const r = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      const cx = r.left + r.width / 2;
      const cy = r.top + r.height / 2;
      const inView = cx >= 0 && cy >= 0 && cx <= innerWidth && cy <= innerHeight;
      const top = inView ? document.elementFromPoint(cx, cy) : null;
      const label =
        el.getAttribute('aria-label') ||
        (el.getAttribute('aria-labelledby') &&
          el.getAttribute('aria-labelledby').split(/\s+/).map((id) => document.getElementById(id)?.textContent || '').join(' ')) ||
        (el.labels && el.labels[0] && el.labels[0].textContent) ||
        el.getAttribute('title') ||
        el.textContent ||
        '';
      return {
        tag: el.tagName.toLowerCase(),
        role: el.getAttribute('role') || null,
        name: label.trim().replace(/\s+/g, ' ').slice(0, 120),
        box: { x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height) },
        focusIndicator: {
          outline: `${cs.outlineStyle} ${cs.outlineWidth} ${cs.outlineColor}`,
          boxShadow: cs.boxShadow,
          visible: cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0 || cs.boxShadow !== 'none',
        },
        // Focus is obscured when the element at its centre is something else that is not inside it.
        obscured: inView ? !(top === el || el.contains(top)) : 'out of viewport',
        path: (() => {
          const parts = [];
          let n = el;
          while (n && n.nodeType === 1 && parts.length < 5) {
            parts.unshift(n.tagName.toLowerCase() + (n.id ? `#${n.id}` : ''));
            n = n.parentElement;
          }
          return parts.join(' > ');
        })(),
      };
    });
    stops.push(info);
  }
  // A repeated identical sequence at the end with fewer distinct stops than presses can mean a trap.
  const distinct = new Set(stops.filter(Boolean).map((s) => s.path + s.name)).size;
  return { presses, distinct, stops };
}

async function smallTargets(page) {
  return page.evaluate(() => {
    const selector = 'a[href], button, input:not([type=hidden]), select, textarea, summary, [role=button], [role=link], [role=checkbox], [role=radio], [role=switch], [role=tab], [role=menuitem], [tabindex]:not([tabindex="-1"])';
    return [...document.querySelectorAll(selector)]
      .map((el) => {
        const r = el.getBoundingClientRect();
        return { el, w: r.width, h: r.height, visible: r.width > 0 && r.height > 0 };
      })
      .filter((t) => t.visible && (t.w < 24 || t.h < 24))
      .map((t) => ({
        tag: t.el.tagName.toLowerCase(),
        name: (t.el.getAttribute('aria-label') || t.el.textContent || '').trim().slice(0, 80),
        width: Math.round(t.w * 10) / 10,
        height: Math.round(t.h * 10) / 10,
        inlineInText: getComputedStyle(t.el).display === 'inline',
      }));
  });
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  // Resolve from the project in the current directory first (works with pnpm's
  // layout), then from NODE_PATH or this script's own location.
  const { createRequire } = require('node:module');
  const fromProject = createRequire(path.join(process.cwd(), 'package.json'));
  const load = (name) => {
    try { return fromProject(name); } catch { return require(name); }
  };
  const { chromium } = load('playwright');
  const { default: AxeBuilder } = load('@axe-core/playwright');
  const setup = args.setup ? require(path.resolve(args.setup)) : null;
  fs.mkdirSync(args.out, { recursive: true });

  const executablePath = args.browser || process.env.KEEL_BROWSER;
  const browser = await chromium.launch(executablePath ? { executablePath } : {});
  const summary = { url: args.url, at: new Date().toISOString(), viewports: {} };
  try {
    for (const vp of args.viewports) {
      const context = await browser.newContext({
        viewport: { width: vp.width, height: vp.height },
        reducedMotion: args.reducedMotion ? 'reduce' : 'no-preference',
        colorScheme: args.dark ? 'dark' : 'light',
        storageState: args['storage-state'] || undefined,
        extraHTTPHeaders: args.headers,
      });
      const page = await context.newPage();
      await page.goto(args.url, { waitUntil: 'networkidle' });
      if (setup) await (setup.default || setup)(page);

      const file = (name) => path.join(args.out, `${vp.label}-${name}`);
      await page.screenshot({ path: file('screenshot.png'), fullPage: true });
      fs.writeFileSync(file('aria.yml'), await page.locator('body').ariaSnapshot());

      const axe = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
        .analyze();
      const violations = axe.violations.map((v) => ({
        id: v.id,
        impact: v.impact,
        help: v.help,
        wcag: v.tags.filter((t) => /^wcag\d/.test(t)),
        nodes: v.nodes.map((n) => ({ target: n.target, summary: n.failureSummary })),
      }));
      fs.writeFileSync(file('axe.json'), JSON.stringify(violations, null, 2));

      const targets = await smallTargets(page);
      fs.writeFileSync(file('targets.json'), JSON.stringify(targets, null, 2));

      // The walk changes focus and may scroll, so it runs last.
      await page.evaluate(() => document.activeElement && document.activeElement.blur());
      const walk = await tabWalk(page, args.tabs);
      fs.writeFileSync(file('tab-walk.json'), JSON.stringify(walk, null, 2));

      summary.viewports[vp.label] = {
        axeViolations: violations.length,
        smallTargets: targets.length,
        tabStops: walk.distinct,
        stopsWithoutVisibleFocus: walk.stops.filter((s) => s && !s.focusIndicator.visible).length,
        obscuredStops: walk.stops.filter((s) => s && s.obscured === true).length,
      };
      await context.close();
    }
  } finally {
    await browser.close();
  }
  fs.writeFileSync(path.join(args.out, 'summary.json'), JSON.stringify(summary, null, 2));
  console.log(JSON.stringify(summary, null, 2));
}

main().catch((err) => {
  console.error(err.message || err);
  process.exit(1);
});
