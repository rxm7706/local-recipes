/**
 * /herald/infographics/history/<slug>/<date>-<sha10>.html -- one committed version of a gallery poster (Story 69.2,
 * spec-pyforge-herald CAP-67), framed the way the current version's page frames its twin (./../../[page].html.ts): the
 * back-bar around the version's twin, which scripts/populate-public.mts writes from `git show <commit>:<path>` under
 * /herald/twins/infographics/history/<slug>/ and never edits beyond its font links. Built only with
 * `pyforge.herald.deck_history` on.
 */
import type { APIRoute, GetStaticPaths } from 'astro';

import { siteShell } from '../../../../../lib/flags';
import { historyVersionBackbar, twinWrapperHtml } from '../../../../../lib/herald-pages';
import type { PosterHistory, PosterVersion } from '../../../../../lib/poster-history';
import { siteHeaderHtml } from '../../../../../lib/site-header';
import { siteNav } from '../../../../../lib/site-nav';
import { loadPosterHistories } from '../../../../../loaders/herald-pages-loader';

/** From this page to the /herald/ mount. */
const REL = '../../../';

export const getStaticPaths: GetStaticPaths = () => {
  return loadPosterHistories().flatMap((history) =>
    history.versions.map((version) => ({
      params: { slug: history.slug, version: version.file.slice(0, -'.html'.length) },
      props: { history, version },
    })),
  );
};

export const GET: APIRoute = ({ props }) => {
  const { history, version } = props as { history: PosterHistory; version: PosterVersion };
  const header = siteShell()
    ? siteHeaderHtml(siteNav().sections, { toRoot: `${REL}../`, pagePath: 'herald/infographics/' })
    : undefined;
  const title = `${history.title} · ${version.date} · ${version.sha10}`;
  const backbar = historyVersionBackbar({
    title,
    currentHref: `../../${history.outName}`,
    twinHref: `${REL}${version.twin}`,
    downloadName: version.downloadName,
  });
  const description = `${history.title} as committed on ${version.date} (${version.sha10}), framed under the PyForge site header.`;
  const html = twinWrapperHtml({ title, backbar, rel: REL, twin: version.twin, header, description });
  return new Response(html, { headers: { 'Content-Type': 'text/html; charset=utf-8' } });
};
