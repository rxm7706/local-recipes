/**
 * Loads the herald overview, gallery and deck-family pages' data at build time (Story 43.2, CAP-61):
 * `docs-site/src/content/site.yml` (Story 43.7 moved it beside the generator) and each
 * `presentations/<slug>/facts.yaml` parsed here, the rest read by `src/lib/herald-pages.ts` -- all in place, nothing
 * copied or edited.
 *
 * `HERALD_PAGES_REPO_ROOT` points the loader at another tree (the herald tests' fixtures, laid out as this
 * repository is); unset, it is this repository.
 */

import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

import { parse as parseYaml } from 'yaml';

import { deckHistory, gateRoadmap } from '../lib/flags.ts';
import {
  collectFamilies,
  collectInfographics,
  neighbours,
  type Family,
  type FamilyFacts,
  type Infographic,
  type SiteConfig,
} from '../lib/herald-pages.ts';
import { posterHistories, type PosterHistory } from '../lib/poster-history.ts';

/** The site's configuration (the infographics to publish, the overview's tiles, the artifact URL), from the root. */
export const SITE_YML = 'docs-site/src/content/site.yml';

export interface HeraldPages {
  site: SiteConfig;
  neighbours: Array<Record<string, unknown>>;
  infographics: Infographic[];
  families: Family[];
}

/**
 * The tree the pages read: `HERALD_PAGES_REPO_ROOT`, else the repository holding the build's working
 * directory (`docs-site/`). Not this module's own URL: the build bundles pages into `.astro/` chunks.
 */
export function heraldPagesRoot(): string {
  const override = process.env.HERALD_PAGES_REPO_ROOT;
  if (override) {
    return path.resolve(override);
  }
  for (let dir = process.cwd(); ; dir = path.dirname(dir)) {
    if (fs.existsSync(path.join(dir, 'pixi.toml')) && fs.existsSync(path.join(dir, SITE_YML))) {
      return dir;
    }
    if (path.dirname(dir) === dir) {
      throw new Error(`no repository with ${SITE_YML} above ${process.cwd()}`);
    }
  }
}

/** ``scripts/deck_facts.py`` from the checkout above the build cwd (Astro bundles this module, so not ``import.meta.url``). */
function deckFactsScript(): string {
  for (let dir = process.cwd(); ; dir = path.dirname(dir)) {
    const script = path.join(dir, 'scripts', 'deck_facts.py');
    if (fs.existsSync(script)) {
      return script;
    }
    if (path.dirname(dir) === dir) {
      throw new Error(`herald pages: scripts/deck_facts.py not found above ${process.cwd()}`);
    }
  }
}

/** The checkout pixi owns: a test build links ``.pixi`` into a copy, and pixi refuses that moved path. */
function pixiOwnerRoot(repoRoot: string): string {
  const pixiDir = path.join(repoRoot, '.pixi');
  try {
    if (fs.lstatSync(pixiDir).isSymbolicLink()) {
      return path.dirname(fs.realpathSync(pixiDir));
    }
  } catch {
    // Fixture trees have no ``.pixi``; derive from the root the caller named.
  }
  return repoRoot;
}

/** Story 77.2: the derived ledger, written on demand when the gate is on; else the tracked file. */
export function derivedFactsPath(repoRoot: string, slug: string): string {
  const tracked = path.join(repoRoot, 'presentations', slug, 'facts.yaml');
  if (!gateRoadmap()) {
    return tracked;
  }
  const derived = path.join(repoRoot, 'docs-site/build/facts', slug, 'facts.yaml');
  if (!fs.existsSync(derived) && fs.existsSync(tracked)) {
    fs.mkdirSync(path.dirname(derived), { recursive: true });
    const python = process.env.HERALD_PYTHON || 'python';
    try {
      execFileSync(python, [deckFactsScript(), slug, '--emit', derived, '--root', pixiOwnerRoot(repoRoot)], {
        encoding: 'utf8',
        stdio: ['ignore', 'pipe', 'pipe'],
      });
    } catch (error) {
      const stderr = String((error as { stderr?: unknown }).stderr ?? '').trim();
      throw new Error(`herald pages: derived facts failed for ${slug}: ${stderr || String(error)}`);
    }
  }
  if (fs.existsSync(derived)) {
    return derived;
  }
  if (fs.existsSync(tracked)) {
    throw new Error(`herald pages: derived facts missing for ${slug} (${derived})`);
  }
  return tracked;
}

function readFacts(repoRoot: string, slug: string): FamilyFacts | null {
  const file = derivedFactsPath(repoRoot, slug);
  if (!fs.existsSync(file)) {
    return null;
  }
  const data = parseYaml(fs.readFileSync(file, 'utf8')) as Record<string, unknown> | null;
  const facts = Array.isArray(data?.facts) ? data.facts : [];
  return { count: facts.length, derivedAt: String(data?.derived_at ?? '') };
}

let loaded: HeraldPages | null = null;

/** The pages' data, read once per build. Throws (failing the build) on a second current export of a kind. */
export function loadHeraldPages(): HeraldPages {
  if (loaded) {
    return loaded;
  }
  const repoRoot = heraldPagesRoot();
  const site = parseYaml(fs.readFileSync(path.join(repoRoot, SITE_YML), 'utf8')) as SiteConfig;
  const infographics = collectInfographics(site, repoRoot);
  loaded = {
    site,
    neighbours: neighbours(site, repoRoot),
    infographics,
    families: collectFamilies(infographics, repoRoot, (slug) => readFacts(repoRoot, slug)),
  };
  return loaded;
}

let histories: PosterHistory[] | null = null;

/**
 * Each gallery infographic's poster history, read from git once per build (Story 69.2, CAP-67;
 * `src/lib/poster-history.ts`): with `pyforge.herald.deck_history` off, none, and the build writes no History page.
 */
export function loadPosterHistories(): PosterHistory[] {
  if (histories) {
    return histories;
  }
  histories = deckHistory() ? posterHistories(loadHeraldPages().infographics, heraldPagesRoot()) : [];
  return histories;
}
