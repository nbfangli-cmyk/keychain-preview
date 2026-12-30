# Marked Keychains — custom keychains & metal gifts

An Astro static site for a custom keychain and metal-gift **service provider** (not positioned as a factory).

Production site: <https://markedkeychains.com/> — Cloudflare Pages project `keychain-preview`, with apex and `www` attached; `www` is redirected to the apex.

Preview deployment: <https://keychain-preview.pages.dev/> — preview builds stay `noindex` and do not load analytics. After the production launch, the Pages middleware redirects this legacy hostname to <https://markedkeychains.com/>.

Source backup: <https://github.com/nbfangli-cmyk/keychain-preview>

The earlier GitHub Pages URL now redirects to Cloudflare Pages. The production site is indexed; preview builds are intentionally `noindex, nofollow`.

## Run locally

```powershell
pnpm install
pnpm dev
# http://localhost:4321/
```

Build without production overrides for local preview:

```powershell
pnpm build
pnpm preview
```

## What is built

- Home page
- `/keychains/` — 72 keychains with category filters
- `/bookmarks/` — 12 metal bookmarks
- `/metal-cards/` — 6 metal wallet cards
- `/coins/` — 9 coins and pocket tokens
- 99 product pages under `/<category>/<slug>/` with gallery, specs, related styles and quote CTA
- `/guides/` — buyer guides hub plus ten long-form guides. Sourcing & supply: supplier checklist, cost and MOQ, materials and logo methods, packaging, starting a keychain brand, and mockups/artwork files. Corporate gifting: employee appreciation gifts, trade-show giveaways, company swag without a giant logo, and client appreciation gifts.
- `/research/` — research reports hub plus four evidence reviews: gift retention, quiet branding, employee recognition psychology and trade-show giveaway measurement. Each has citations, evidence limits and a buyer checklist.
- `/custom-keychains/` — service landing page with FAQ and FAQPage structured data
- `/about/`, `/request-a-quote/` and `/privacy/`
- 404, conditional robots and sitemap endpoints

The catalogue now contains the whole approved **99-item scope**: 72 keychains, 12 bookmarks, 6 metal cards and 9 coins / pocket tokens. The first 20 keychains keep their original long-form editorial copy. The other 79 now have source-grounded highlights and a clearly-labelled “From the supplier listing” block, populated from the saved 1688 attributes (material label, packaging, gift-use and gift-occasion tags) plus translated source notes. These are still provisional supplier-listing data, not confirmed specifications.

## Production behaviour

- A production build uses `PUBLIC_NOINDEX=false`. The noindex meta, preview strip, footer preview note and preview wording are then omitted; canonical links, `robots.txt` Allow and the sitemap are enabled. Builds without `PUBLIC_NOINDEX=false` stay preview-only. `functions/_middleware.js` redirects both `www.markedkeychains.com` and the legacy `keychain-preview.pages.dev` hosts to the apex.
- The site email is **info@markedkeychains.com** (Cloudflare Email Routing forwards it to the verified operator inbox). The quote form builds a `mailto:` draft in the visitor's own email client; it does not submit to a server or store entries. The visitor must press Send in their email app. This is labelled on the form. There is no server-side spam protection or receipt confirmation.
- Analytics are provided by the operator: GA4 `G-8N7W8SYGHD` and Microsoft Clarity `100z0qhsy3s` (defaults in `src/components/AnalyticsConsent.astro`; can be overridden by `PUBLIC_GA4_ID` / `PUBLIC_CLARITY_ID` at build). Both scripts load **only after explicit “Allow analytics”**; no analytics request is made before a choice. “Essential only” stores a denial in local storage. A footer “Cookie settings” button reopens the choice. Production builds show the consent banner; preview builds do not include it. `functions/_middleware.js` 301s `www` to the apex.
- The quote page has three low-friction start paths (logo/artwork, product reference, rough idea), explains the three next steps, marks optional fields and links to the buyer guides. `/custom-keychains/` is linked in the header as “How it works”.
- Product copy is a working draft. Dimensions flagged in product JSON as reference notes still need supplier/sample confirmation.
- Supplier catalogue photos are used in the public catalogue. Image usage rights are not confirmed by the operator and remain a launch risk; replace with owned photography or obtain permission when possible.
- `src/data/image_audit_full.json` records the two-pass OCR check of all 493 main images. **83 images were excluded** (68 first-pass, including 8 from the original 20-product edit, + 15 new contrast-enhanced flags); 410 clean main images remain. The supplier images in `keychain_extract` are untouched.
- Four products lost all five main images after the audit: `1069764427001` uses four clean SKU views; `740074333206` uses two clean detail-gallery views; `814897464913` has family-relation labels whited out on three images (Arabic inscription unchanged); `864390840998` uses an English-only placeholder until a clean supplier photo is available. These are **420 gallery images** on the site in total.

To make a production build:

```powershell
$env:SITE_URL='https://markedkeychains.com'
$env:PUBLIC_NOINDEX='false'
$env:PUBLIC_GA4_ID='G-8N7W8SYGHD'
$env:PUBLIC_CLARITY_ID='100z0qhsy3s'
pnpm build
```

The sitemap endpoint enables itself when both `PUBLIC_NOINDEX=false` and `SITE_URL` are set. Canonical links and OG image URLs also switch on at that point.

The sitemap emits a `<lastmod>` date for every URL. It is the production build date (UTC), so rebuild after substantive changes. In production, `robots.txt` also advertises `https://markedkeychains.com/sitemap.xml`.

The head includes `<meta name="p:domain_verify" content="a5ebfd67bac9b2f74247501e32b15de2">` for the Pinterest website claim. After a production deploy, submit the built sitemap URLs to IndexNow:

```powershell
python scripts/indexnow_submit.py --dry-run
python scripts/indexnow_submit.py
```

## Data and copy

- `src/data/products.json` — 99 English product records used by the site (generated, do not hand-edit the JSON for copy changes)
- `scripts/build_full_catalog.py` — current builder; combines the 20 hero records, the 79 edited records and the audited images into `products.json` and `public/images/products/`
- `scripts/rest_editorial.py` — working English title/summary/eyebrow/tags for the 79 products added after the first edit
- `scripts/build_site_data.py` — original hero-copy source, still imported by the current builder
- `src/data/replacement_images/` — clean replacements/cleaned variants used where no unflagged main images remained
- `src/content/guides/*.md` — the guide articles (Astro content collection via `src/content.config.ts`); internal links point to the service page, categories, product pages and sibling guides
- `src/content/reports/*.md` — research reports (Astro content collection `reports`); each cites public research and separates peer-reviewed evidence from industry/vendor surveys
- `src/data/supplier_listing_notes.json` — translated, source-grounded notes from the saved 1688 attributes for the 79 non-hero products; generated by `scripts/build_supplier_listing_notes.py`
- `public/og-default.png` — 1200×630 default social-share card used by pages without a product image; `public/favicon.svg` is the site icon
- `public/550e5e97b6e24283a3a7e9eacdfb48e5.txt` — IndexNow key file, hosted at the site root
- `..\keychain_extract\` — full 119-item extracted dataset, approved-scope files, OCR and review packs
- `..\keychain_extract\review\final_scope.json` — approved 99-item scope
- `..\keychain_extract\review\site_taxonomy_draft.md` — category and facet direction

## Deploy

This is a static build hosted on **Cloudflare Pages**, project `keychain-preview` → <https://markedkeychains.com/>. Custom domains `markedkeychains.com` and `www.markedkeychains.com` are attached to the project with proxied CNAMEs. Build for the root path (no `BASE_PATH`) and upload `dist/` and `functions/` together:

```powershell
Remove-Item Env:BASE_PATH -ErrorAction SilentlyContinue
$env:SITE_URL='https://markedkeychains.com'
$env:PUBLIC_NOINDEX='false'
pnpm build
# On this machine, use the existing signed-in wrangler installation:
node "D:\ollama_generate\lenscompat\node_modules\wrangler\bin\wrangler.js" pages deploy dist --project-name keychain-preview --branch main
```

`scripts/rewrite_gh_pages.py` and the old `/keychain-preview/` path setup are kept only for history; do not run that rewrite for Cloudflare Pages.

## Checks

`scripts/check_layout.mjs` and `scripts/check_interactions.mjs` use `puppeteer-core` with local Chrome to check responsive widths, broken images, filters, gallery, mobile navigation and the mailto form status. `scripts/check_full_catalog.mjs` checks all four collections plus representative replacement-image pages at mobile and desktop widths against local or Cloudflare Pages (`PREVIEW_BASE`). `scripts/check_guides.mjs` checks the guide and research hubs, report pages, TOC anchors, tables and cards on home, service and category pages.
