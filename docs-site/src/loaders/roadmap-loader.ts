import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

import type { Loader } from 'astro/loaders';

import { type Roadmap, StatusInputShapeError, validateRoadmap } from '../lib/status.ts';

/**
 * The roadmap's data (herald Story 67.8, spec-pyforge-herald CAP-65, AD-23: data the one generator reads at build):
 * `scripts/docs_roadmap.py --emit -` over the tree the dossier reads, the same data `docs/reference/roadmap.md` is
 * generated from and the dossier's roadmap stats are counted from (`verify_claims.py`). `/status/` and the roadmap
 * deck read it from the `roadmap` collection, so the status code runs no process. A failed run or a malformed payload
 * fails the build. Node builtins only, so the herald tests import it with node's type stripping.
 */

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '../../..');
/** The tree the roadmap counts: `HERALD_PAGES_REPO_ROOT` (a test's fixture), else this one -- the dossier's rule. */
const DATA_ROOT = process.env.HERALD_PAGES_REPO_ROOT ? path.resolve(process.env.HERALD_PAGES_REPO_ROOT) : REPO_ROOT;
/** The generator, in this checkout. */
export const ROADMAP_GENERATOR = path.join(REPO_ROOT, 'scripts/docs_roadmap.py');

/** The roadmap's data for `root`, from `generator --emit -` run with `python` (`HERALD_PYTHON`, else the one on PATH). */
export function readRoadmap(
  root: string = DATA_ROOT,
  generator: string = ROADMAP_GENERATOR,
  python: string = process.env.HERALD_PYTHON || 'python',
): Roadmap {
  const file = `${path.basename(generator)} --emit`;
  let out: string;
  try {
    out = execFileSync(python, [generator, '--emit', '-', '--root', root], {
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'pipe'],
    });
  } catch (error) {
    const stderr = String((error as { stderr?: unknown }).stderr ?? '').trim();
    throw new StatusInputShapeError(`${file}: the generator failed (${stderr || String(error)})`);
  }
  let data: unknown;
  try {
    data = JSON.parse(out);
  } catch (exc) {
    throw new StatusInputShapeError(`${file}: not valid JSON (${(exc as Error).message})`);
  }
  validateRoadmap(data, file);
  return data;
}

export function roadmapLoader(): Loader {
  return {
    name: 'roadmap-loader',
    load: async ({ store }) => {
      store.clear();
      store.set({ id: 'roadmap', data: readRoadmap() as unknown as Record<string, unknown> });
    },
  };
}
