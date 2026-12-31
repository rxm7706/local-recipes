/**
 * docs-site-install (Story 77.2, HERALD-CAP-69): install docs-site's npm dependencies, and skip
 * ``npm ci`` when ``node_modules`` already matches ``package-lock.json``.
 *
 * The stamp is ``node_modules/.docs-site-install-stamp``, the lockfile's sha256. A missing
 * ``node_modules``, a missing stamp, or a stamp that does not match the lockfile runs ``npm ci``
 * and writes the stamp. ``npm ci`` deletes ``node_modules``, so the stamp is written after it.
 */

import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const SCRIPT_SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
/** The pixi task sets cwd to docs-site/; a test may point cwd at a fixture tree with its own lockfile. */
const DOCS_SITE = fs.existsSync(path.join(process.cwd(), 'package-lock.json')) ? process.cwd() : SCRIPT_SITE;
const LOCK = path.join(DOCS_SITE, 'package-lock.json');
const STAMP = path.join(DOCS_SITE, 'node_modules', '.docs-site-install-stamp');

function lockDigest(): string {
  return createHash('sha256').update(fs.readFileSync(LOCK)).digest('hex');
}

function installMatches(): boolean {
  const astro = path.join(DOCS_SITE, 'node_modules', 'astro', 'bin', 'astro.mjs');
  if (!fs.existsSync(astro) || !fs.existsSync(STAMP) || !fs.existsSync(LOCK)) {
    return false;
  }
  return fs.readFileSync(STAMP, 'utf8').trim() === lockDigest();
}

export function install(): number {
  if (installMatches()) {
    process.stdout.write('docs-site-install: skip npm ci (lockfile matches)\n');
    return 0;
  }
  const done = spawnSync('npm', ['ci'], { cwd: DOCS_SITE, stdio: 'inherit' });
  if (done.status !== 0) {
    return done.status ?? 1;
  }
  fs.mkdirSync(path.dirname(STAMP), { recursive: true });
  fs.writeFileSync(STAMP, `${lockDigest()}\n`);
  return 0;
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
  process.exit(install());
}
