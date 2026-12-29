#!/usr/bin/env node
/*
 * keel journey-review: capture one screenshot per state of a flow, with the
 * provenance the journey builder requires.
 *
 *   node capture.cjs --states states.json --out <journey dir> [--browser <path>]
 *        [--storage-state <file>] [--header <name>=<ENV_VAR>] [--themes light,dark]
 *
 * states.json:
 *   {
 *     "baseUrl": "http://localhost:4173",
 *     "viewport": { "width": 390, "height": 844 },
 *     "locale": "pt-BR",
 *     "fixture": true,
 *     "states": [
 *       { "id": "vazio", "path": "/" },
 *       { "id": "erro-exportar", "path": "/", "setup": "./states/erro-exportar.cjs" }
 *     ]
 *   }
 * A setup module exports async (page) => {} that drives the page into the state
 * (fill, click, page.route to fail a request). It runs after the first load.
 *
 * Writes <out>/assets/<id>-<theme>.png and <out>/capture-manifest.json with,
 * per capture: src, sha256, width, height and provenance (sourceRevision from
 * git, device, runtime, locale, captureDate, fixture, theme). layout.py reads
 * width, height and sha256 from the files; copy the provenance into the spec's
 * defaultProvenance.
 *
 * Playwright is resolved from the project in the current directory (npm, pnpm,
 * yarn), then from NODE_PATH.
 */
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { execSync } = require('node:child_process');
const { createRequire } = require('node:module');

function parseArgs(argv) {
  const a = { themes: 'light', headers: {} };
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i];
    if (k === '--header') {
      const [name, envVar] = String(argv[++i]).split('=');
      if (!name || !envVar || process.env[envVar] === undefined) throw new Error(`--header needs <name>=<ENV_VAR> with ENV_VAR set`);
      a.headers[name] = process.env[envVar];
    } else if (k.startsWith('--')) a[k.slice(2)] = argv[++i];
  }
  if (!a.states || !a.out) throw new Error('--states and --out are required');
  a.themes = a.themes.split(',').map((t) => t.trim()).filter((t) => t === 'light' || t === 'dark');
  if (!a.themes.length) throw new Error('--themes must be light, dark or light,dark');
  return a;
}

function pngSize(file) {
  const b = fs.readFileSync(file);
  return { width: b.readUInt32BE(16), height: b.readUInt32BE(20) };
}

function revision() {
  try {
    const sha = execSync('git rev-parse --short HEAD', { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim();
    const dirty = execSync('git status --porcelain', { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim();
    return dirty ? `${sha}+uncommitted` : sha;
  } catch {
    return 'unknown';
  }
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const spec = JSON.parse(fs.readFileSync(args.states, 'utf8'));
  const specDir = path.dirname(path.resolve(args.states));
  const fromProject = createRequire(path.join(process.cwd(), 'package.json'));
  const load = (name) => { try { return fromProject(name); } catch { return require(name); } };
  const { chromium } = load('playwright');

  const assets = path.join(args.out, 'assets');
  fs.mkdirSync(assets, { recursive: true });
  const executablePath = args.browser || process.env.KEEL_BROWSER;
  const browser = await chromium.launch(executablePath ? { executablePath } : {});
  const viewport = spec.viewport || { width: 1280, height: 800 };
  const manifest = { captures: [] };
  const sourceRevision = revision();
  try {
    for (const theme of args.themes) {
      const context = await browser.newContext({
        viewport,
        locale: spec.locale,
        colorScheme: theme,
        storageState: args['storage-state'] || undefined,
        extraHTTPHeaders: args.headers,
      });
      for (const state of spec.states) {
        if (!/^[A-Za-z][\w-]*$/.test(state.id)) throw new Error(`state id must be CSS-safe: ${state.id}`);
        const page = await context.newPage();
        await page.goto(new URL(state.path || '/', spec.baseUrl).href, { waitUntil: 'networkidle' });
        if (state.setup) {
          const mod = require(path.resolve(specDir, state.setup));
          await (mod.default || mod)(page);
        }
        const src = `assets/${state.id}-${theme}.png`;
        const file = path.join(args.out, src);
        await page.screenshot({ path: file, fullPage: false });
        const { width, height } = pngSize(file);
        manifest.captures.push({
          state: state.id,
          src,
          width,
          height,
          sha256: crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex'),
          provenance: {
            sourceRevision,
            device: `${browser.browserType().name()} ${viewport.width}x${viewport.height}`,
            runtime: `${browser.browserType().name()} ${browser.version()}`,
            locale: spec.locale || 'unknown',
            captureDate: new Date().toISOString(),
            fixture: Boolean(spec.fixture),
            theme,
          },
        });
        await page.close();
      }
      await context.close();
    }
  } finally {
    await browser.close();
  }
  fs.writeFileSync(path.join(args.out, 'capture-manifest.json'), JSON.stringify(manifest, null, 2));
  console.log(`captured ${manifest.captures.length} screenshots into ${assets}`);
}

main().catch((err) => {
  console.error(err.message || err);
  process.exit(1);
});
