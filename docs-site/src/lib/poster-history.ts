/**
 * Each gallery infographic's poster history, read from git at build time (Story 69.2, spec-pyforge-herald CAP-67).
 *
 * Git is the history: no older version is copied into the tracked tree. With `pyforge.herald.deck_history` on, the
 * build lists every commit that changed a gallery infographic's poster (`git log --follow`, renames included, newest
 * first), writes each version as git holds it (`git show <commit>:<path at that commit>`) as a twin under
 * `/herald/twins/infographics/history/<slug>/` with the one change a twin gets (its font links vendored, AD-21), and
 * the History page and one framed page per version under `/herald/infographics/history/<slug>/`. The pages are build
 * output, never tracked.
 *
 * Git guesses a rename from content, and two decks' posters look alike, so the follow stops where the poster's path
 * leaves its deck folder or stops being the same output (`sameOutput`, the CLI's `pyforge.herald.history.same_output`):
 * a poster moved in from another deck lists only its versions inside its own deck.
 *
 * The build runs git as the loaders run their measurers (`execFileSync`, no shell), with `core.fsmonitor` off, no
 * signature lines in a log and every path taken literally (the CLI's `GIT`), and without the `GIT_*` variables a hook
 * may set, so the repository read is the one the build reads (`HERALD_PAGES_REPO_ROOT`, else this one). The log is read
 * NUL-separated (`-z`), so a path is the one git holds, never C-quoted (a `"`, `\`, tab or newline in a name). A shallow
 * clone is refused: it would list only the versions it fetched, which `pages.yml`'s full-history checkout
 * (`fetch-depth: 0`, `filter: blob:none`) prevents. A blobless (partial) clone is not shallow: it holds every commit
 * and tree, and `git show` fetches a version's blob from its promisor remote. Node builtins only: the herald tests
 * import it with node's type stripping.
 */

import { execFileSync } from 'node:child_process';
import path from 'node:path';

import { TWINS_DIR, twinFontsHref, vendorFontLinks, type Infographic } from './herald-pages.ts';
import { repositoryCommitsUrl } from './shelf.mjs';

/** Where the History pages live under the `/herald/` mount, one directory per gallery infographic. */
export const HISTORY_DIR = 'infographics/history';

/** An infographic's History directory: its page name under `/herald/infographics/` without `.html`. */
export function historySlug(outName: string): string {
  return outName.replace(/\.html$/, '');
}

/** An infographic's History page, relative to `/herald/infographics/` (its page and the gallery link it). */
export function historyPage(outName: string): string {
  return `${path.posix.relative('infographics', HISTORY_DIR)}/${historySlug(outName)}/index.html`;
}

/** One committed version of a poster. */
export interface PosterVersion {
  /** The commit, forty hex characters, and its first ten. */
  sha: string;
  sha10: string;
  /** The commit's committer date, `YYYY-MM-DD`. */
  date: string;
  subject: string;
  /** The poster's path at that commit, relative to the repository root (a rename shows the older name). */
  path: string;
  /** The version's page and twin file name, `<date>-<sha10>.html`. */
  file: string;
  /** The version's twin, relative to the `/herald/` mount. */
  twin: string;
  /** The name a download saves the twin under. */
  downloadName: string;
}

/** A gallery infographic and every committed version of its poster, newest first. */
export interface PosterHistory {
  /** The History page's directory under `HISTORY_DIR`: the infographic's page name without `.html`. */
  slug: string;
  title: string;
  /** The poster today, relative to the repository root. */
  source: string;
  /** The current version's page under `/herald/infographics/`. */
  outName: string;
  versions: PosterVersion[];
  /** The poster's commit history on the repository host, for what git holds beyond the site. */
  commitsUrl: string;
}

const GIT_OPTIONS = ['-c', 'core.fsmonitor=false', '-c', 'log.showSignature=false', '--literal-pathspecs'];
/** One record of `git log`: a record separator, then the commit, its date and its subject, tab-separated. */
const LOG_FORMAT = '--format=%x1e%H%x09%cs%x09%s';
const SHA = /^[0-9a-f]{40}$/;
const DATE = /^\d{4}-\d{2}-\d{2}$/;
/** A `--name-status` status: a letter, and a score after a rename's or copy's. */
const STATUS = /^[A-Z][0-9]*$/;

// The output kinds of a deck folder, as the CLI's `pyforge.herald.history.kind_of` reads them (Story 69.1).
const POSTER_SUFFIX = ' Infographic standalone.html';
const SUMMARY_SUFFIX = ' - Executive Summary.dc.html';
const DECK_SUFFIX = ' - Infographic Deck.dc.html';
const PROTOTYPE_SUFFIX = '.dc.html';
const DATED = /^(?<stem>.+)-\d{4}-\d{2}-\d{2}(?<ext>\.[^/]+)$/;

/** The deck folder `presentations/<slug>` a repository path sits in, or `null`. */
function deckFolder(file: string): string | null {
  const parts = file.split('/');
  return parts.length > 2 && parts[0] === 'presentations' ? `presentations/${parts[1]}` : null;
}

/** The output kind of `file` in the deck folder `deck` (`history.kind_of`), or `null`. */
function outputKind(file: string, deck: string): string | null {
  if (!file.startsWith(`${deck}/`)) {
    return null;
  }
  const rest = file.slice(deck.length + 1);
  const cut = rest.lastIndexOf('/');
  const folder = cut < 0 ? '' : rest.slice(0, cut);
  const name = rest.slice(cut + 1);
  if (folder === 'project') {
    if (name.endsWith(POSTER_SUFFIX)) {
      return 'poster';
    }
    if (name.endsWith(SUMMARY_SUFFIX)) {
      return 'summary';
    }
    if (name.endsWith(DECK_SUFFIX)) {
      return 'infographic-deck';
    }
    if (name.endsWith(PROTOTYPE_SUFFIX)) {
      return 'deck';
    }
  } else if (folder === 'src/marp' && (name.endsWith('.md') || name.endsWith('.html'))) {
    return 'marp';
  } else if (folder === 'src/pptx' && name.endsWith('.pptx')) {
    return 'pptx';
  }
  return null;
}

/** What makes two paths one output (`history.series_key`): a dated file's folder, stem and extension, else the path. */
function seriesKey(file: string): string {
  const cut = file.lastIndexOf('/');
  const match = DATED.exec(file.slice(cut + 1));
  return match?.groups ? `${file.slice(0, cut)}/${match.groups.stem}-YYYY-MM-DD${match.groups.ext}` : file;
}

/**
 * Whether `git log --follow -- source` still follows `source`'s poster at `candidate` (`history.same_output`): the
 * path stays in the deck folder, and a dated output keeps its folder, stem and extension, any other output its kind.
 * A source outside a deck folder, or of no output kind, follows no rename.
 */
export function sameOutput(candidate: string, source: string): boolean {
  if (candidate === source) {
    return true;
  }
  const deck = deckFolder(source);
  if (deck === null || !candidate.startsWith(`${deck}/`)) {
    return false;
  }
  if (seriesKey(source) !== source) {
    return seriesKey(candidate) === seriesKey(source);
  }
  const kind = outputKind(source, deck);
  return kind !== null && outputKind(candidate, deck) === kind;
}

/** One commit of `git log -z --name-status`: its header and its last status entry (none for a merge). */
interface LogRecord {
  head: string;
  status: string[];
}

/**
 * The records of `git log -z --name-status` with `LOG_FORMAT`, newest first. Every field is NUL-terminated: a record's
 * header, then each entry's status and its path (a rename's or copy's old and new path), each path as git holds it.
 */
function logRecords(out: string, source: string): LogRecord[] {
  const records: LogRecord[] = [];
  const tokens = out.split('\0');
  let index = 0;
  while (index < tokens.length) {
    const token = tokens[index++].replace(/^\n+/, '');
    if (token.startsWith('\x1e')) {
      records.push({ head: token.slice(1), status: [] });
      continue;
    }
    if (!token) {
      continue;
    }
    const record = records.at(-1);
    if (record === undefined || !STATUS.test(token)) {
      throw new Error(`git log --follow -- ${source}: an unexpected field ${JSON.stringify(token)}`);
    }
    const width = token[0] === 'R' || token[0] === 'C' ? 2 : 1;
    record.status = [token, ...tokens.slice(index, index + width)];
    index += width;
  }
  return records;
}

/** This process's environment without the `GIT_*` variables (a hook's `GIT_DIR` would point git at another tree). */
function gitEnv(): Record<string, string | undefined> {
  return Object.fromEntries(Object.entries(process.env).filter(([name]) => !name.startsWith('GIT_')));
}

function git(repoRoot: string, args: string[]): Buffer {
  try {
    return execFileSync('git', [...GIT_OPTIONS, ...args], {
      cwd: repoRoot,
      env: gitEnv(),
      maxBuffer: 512 * 1024 * 1024,
      stdio: ['ignore', 'pipe', 'pipe'],
    });
  } catch (exc) {
    const said = String((exc as { stderr?: Buffer }).stderr ?? '').trim() || String(exc);
    throw new Error(`git ${args.join(' ')} failed in ${repoRoot} (Story 69.2, the History pages): ${said}`);
  }
}

/** Refuse a shallow clone: its log stops at the fetched commits, so a History page would miss versions silently. */
export function refuseShallow(repoRoot: string): void {
  if (git(repoRoot, ['rev-parse', '--is-shallow-repository']).toString('utf8').trim() === 'true') {
    throw new Error(
      `${repoRoot} is a shallow clone: the History pages list every committed version of each poster, so the build ` +
        'needs the full history (spec-pyforge-herald CAP-67; pages.yml checks out with fetch-depth: 0 and ' +
        'filter: blob:none, every commit and tree and no blob up front)',
    );
  }
}

/**
 * Every commit that changed `source` (relative to `repoRoot`), newest first, following renames while the path stays
 * the same output (`sameOutput`), each with the poster's path at that commit. A commit that deleted it holds no version
 * and is left out; a record git prints without a status line (a merge) keeps the path of the newer record.
 */
export function posterVersions(repoRoot: string, source: string, slug: string): PosterVersion[] {
  const log = git(repoRoot, ['log', '-z', '--follow', '--name-status', LOG_FORMAT, '--', source]).toString('utf8');
  const versions: PosterVersion[] = [];
  let newerPath = source;
  for (const { head, status } of logRecords(log, source)) {
    const [sha, date, ...subject] = head.split('\t');
    if (!SHA.test(sha ?? '') || !DATE.test(date ?? '')) {
      throw new Error(`git log --follow -- ${source}: an unexpected record ${JSON.stringify(head)}`);
    }
    const at = status.length > 1 ? status[status.length - 1] : newerPath;
    if (!sameOutput(at, source)) {
      break; // git's rename guess left this poster: what it follows now is another deck's or another output
    }
    // the commits before a rename hold the poster under its older name, the rename's first path
    newerPath = /^[RC]/.test(status[0] ?? '') && status.length > 2 ? status[1] : at;
    if (status[0] === 'D') {
      continue;
    }
    const sha10 = sha.slice(0, 10);
    const file = `${date}-${sha10}.html`;
    versions.push({
      sha,
      sha10,
      date,
      subject: subject.join('\t'),
      path: at,
      file,
      twin: `${TWINS_DIR}/${HISTORY_DIR}/${slug}/${file}`,
      downloadName: `${path.posix.basename(at, path.posix.extname(at))} ${date} ${sha10}${path.posix.extname(at)}`,
    });
  }
  return versions;
}

/** Each gallery infographic's history (the build's input with `pyforge.herald.deck_history` on). */
export function posterHistories(infographics: Infographic[], repoRoot: string): PosterHistory[] {
  refuseShallow(repoRoot);
  return infographics.map((ig) => {
    const slug = historySlug(ig.outName);
    return {
      slug,
      title: ig.title,
      source: ig.source,
      outName: ig.outName,
      versions: posterVersions(repoRoot, ig.source, slug),
      commitsUrl: repositoryCommitsUrl(ig.source),
    };
  });
}

/** One version's twin as the site serves it: `git show <commit>:<path>`, its font links vendored (AD-21). */
export function versionTwin(repoRoot: string, version: PosterVersion): string {
  const committed = git(repoRoot, ['show', `${version.sha}:${version.path}`]).toString('utf8');
  return vendorFontLinks(committed, twinFontsHref(version.twin));
}
