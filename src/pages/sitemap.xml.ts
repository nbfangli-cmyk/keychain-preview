import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import products from '../data/products.json';

export const GET: APIRoute = async ({ site }) => {
  const isPreview = import.meta.env.PUBLIC_NOINDEX !== 'false';
  if (!site || isPreview) {
    return new Response('Sitemap is disabled for the preview / until SITE_URL is set.\n', { status: 404 });
  }
  const guides = await getCollection('guides');
  const reports = await getCollection('reports');
  const paths = [
    '/',
    '/keychains/',
    '/bookmarks/',
    '/metal-cards/',
    '/coins/',
    '/custom-keychains/',
    '/about/',
    '/request-a-quote/',
    '/privacy/',
    '/guides/',
    ...guides.map((guide) => `/guides/${guide.data.slug}/`),
    '/research/',
    ...reports.map((report) => `/research/${report.data.slug}/`),
    ...products.map((product) => `/${product.category}/${product.slug}/`),
  ];
  const base = import.meta.env.BASE_URL.endsWith('/') ? import.meta.env.BASE_URL : `${import.meta.env.BASE_URL}/`;
  const baseUrl = new URL(base, site);
  const lastmod = new Date().toISOString().slice(0, 10);
  const urls = paths
    .map((path) => `<url><loc>${new URL(path.replace(/^\/+/, ''), baseUrl).href}</loc><lastmod>${lastmod}</lastmod></url>`)
    .join('');
  const body = `<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls}</urlset>`;
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
