import type { APIRoute } from 'astro';

export const GET: APIRoute = ({ site }) => {
  const isPreview = import.meta.env.PUBLIC_NOINDEX !== 'false';
  const sitemap = new URL('/sitemap.xml', site ?? 'https://markedkeychains.com').href;
  const body = isPreview
    ? 'User-agent: *\nDisallow: /\n'
    : `User-agent: *\nAllow: /\nSitemap: ${sitemap}\n`;
  return new Response(body, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
