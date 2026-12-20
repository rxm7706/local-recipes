/**
 * /herald/infographics/<page>.html -- the reader's page for one infographic (Story 43.2, CAP-61 on
 * CAP-55): the back-bar around the twin scripts/populate-public.mts copies under /herald/twins/, which is never
 * edited. An endpoint because the page keeps the 2026-10-13 URL, a file name rather than a directory. With
 * `pyforge.herald.deck_history` on, the back-bar links the poster's History page (Story 69.2, CAP-67).
 */
import type { APIRoute, GetStaticPaths } from 'astro';

import { deckHistory, siteShell } from '../../../lib/flags';
import { siteHeaderHtml } from '../../../lib/site-header';
import { siteNav } from '../../../lib/site-nav';
import { infographicBackbar, twinWrapperHtml, type Infographic } from '../../../lib/herald-pages';
import { historyPage } from '../../../lib/poster-history';
import { loadHeraldPages } from '../../../loaders/herald-pages-loader';

export const getStaticPaths: GetStaticPaths = () => {
  return loadHeraldPages().infographics.map((ig) => ({
    params: { page: ig.outName.slice(0, -'.html'.length) },
    props: { ig },
  }));
};

export const GET: APIRoute = ({ props }) => {
  const { ig } = props as { ig: Infographic };
  const header = siteShell()
    ? siteHeaderHtml(siteNav().sections, { toRoot: '../../', pagePath: 'herald/infographics/' })
    : undefined;
  const backbar = infographicBackbar(ig.title, `../${ig.twin}`, deckHistory() ? historyPage(ig.outName) : undefined);
  const html = twinWrapperHtml({ title: ig.title, backbar, rel: '../', twin: ig.twin, header });
  return new Response(html, { headers: { 'Content-Type': 'text/html; charset=utf-8' } });
};
