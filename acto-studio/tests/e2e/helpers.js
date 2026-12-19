import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');

const SITE = fileURLToPath(new URL('../../site', import.meta.url));

export async function startSite(port) {
  const proc = spawn('python3', ['-m', 'http.server', String(port), '-d', SITE], { stdio: 'ignore' });
  for (let i = 0; i < 50; i++) {
    try { await fetch(`http://127.0.0.1:${port}/`); return proc; } catch { await new Promise((r) => setTimeout(r, 100)); }
  }
  throw new Error('server did not start');
}

export const launch = () => chromium.launch();
