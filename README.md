# Custom Keychains & Metal Gifts — English preview

An Astro static-site preview for a custom keychain and metal-gift **service provider** (not positioned as a factory).

Live preview: <https://nbfangli-cmyk.github.io/keychain-preview/>

GitHub repo: <https://github.com/nbfangli-cmyk/keychain-preview>

The preview is intentionally `noindex, nofollow`; the form is a UI-only preview and does not transmit data.

## Run locally

```powershell
pnpm install
pnpm dev
# http://localhost:4321/
```

Production build:

```powershell
pnpm build
pnpm preview
```

## What is built

- Home page
- `/keychains/` — 20 featured keychains with category filters
- 20 product pages under `/keychains/<slug>/` with gallery, highlights, specs, related styles and quote CTA
- `/custom-keychains/` — service landing page with FAQ and FAQPage structured data
- `/about/` and `/request-a-quote/`
- 404, conditional robots and sitemap endpoints

The 20 featured products are a first editorial cut from the approved **99-item scope** (72 keychains + 27 bookmarks / metal cards / coins). The remaining 79 approved listings still need English titles, slugs, copy and final images before they are added as pages.

## Preview behaviour

- The preview is intentionally **`noindex, nofollow`** and `robots.txt` disallows crawling.
- The inquiry form is a working UI only; it is not connected to an inbox, so it does not send or store data.
- Product copy is a working draft. Dimensions flagged in product JSON as reference notes still need supplier/sample confirmation.
- Supplier catalogue photos are used for preview only. Confirm image usage rights before launch.
- `src/data/image_audit.json` records the OCR check of the 100 main images: 8 images with Chinese text/watermarks were removed from the site and 5 OCR false positives (music waveform / cross motif) were visually cleared and kept. The supplier images in `keychain_extract` are untouched.

To make a production build:

```powershell
$env:PUBLIC_NOINDEX='false'
$env:SITE_URL='https://your-domain.example'
pnpm build
```

The sitemap endpoint enables itself when both `PUBLIC_NOINDEX=false` and `SITE_URL` are set. Canonical links and OG image URLs also switch on at that point.

## Data and copy

- `src/data/products.json` — 20 English product cards used by the site (generated, do not hand-edit the JSON for copy changes)
- `scripts/build_site_data.py` — source for the English copy + copies the 100 main images into `public/images/products/`
- `..\keychain_extract\` — full 119-item extracted dataset, approved-scope files, OCR and review packs
- `..\keychain_extract\review\final_scope.json` — approved 99-item scope
- `..\keychain_extract\review\site_taxonomy_draft.md` — category and facet direction

## Deploy

This is a static build. Host `dist/` on any static host. For the GitHub Pages project-site preview (`/<repo>/`), build with `SITE_URL` + `BASE_PATH=/<repo>/`, then run `scripts/rewrite_gh_pages.py <repo>` and publish `dist/` to the `gh-pages` branch.

## Checks

`scripts/check_layout.mjs` and `scripts/check_interactions.mjs` use `puppeteer-core` with local Chrome to check responsive widths, broken images, filters, gallery, mobile navigation and the form preview.
