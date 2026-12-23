import puppeteer from 'puppeteer-core';

const base = process.env.PREVIEW_BASE ?? 'http://127.0.0.1:65169/keychain-preview/';
const browser = await puppeteer.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  headless: true,
  args: ['--no-sandbox', '--disable-gpu'],
});

const samples = [
  ['home', ''],
  ['keychains', 'keychains/'],
  ['bookmarks', 'bookmarks/'],
  ['metal-cards', 'metal-cards/'],
  ['coins', 'coins/'],
  ['replacement-coin', 'coins/lucky-pocket-coin/'],
  ['replacement-arabic', 'keychains/arabic-blessing-keychain/'],
  ['replacement-bookmark', 'bookmarks/graduation-keepsake-bookmark/'],
  ['replacement-guitar', 'keychains/punk-rock-guitar-keychain/'],
  ['new-bookmark', 'bookmarks/leaf-pendant-bookmark/'],
  ['new-card', 'metal-cards/no-matter-where-you-are-wallet-card/'],
];
const expected = { keychains: 72, bookmarks: 12, 'metal-cards': 6, coins: 9 };

for (const width of [390, 1440]) {
  const context = await browser.createBrowserContext();
  const page = await context.newPage();
  await page.setViewport({ width, height: 1000, deviceScaleFactor: 1 });
  const errors = [];
  page.on('pageerror', (error) => errors.push(error.message));
  page.on('requestfailed', (request) => errors.push(`REQ ${request.url()}`));
  for (const [name, path] of samples) {
    await page.goto(base + path, { waitUntil: 'networkidle0' });
    if (path.endsWith('/') && path !== '') {
      await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight));
      await new Promise((resolve) => setTimeout(resolve, 250));
      await page.evaluate(() => window.scrollTo(0, 0));
    }
    const metrics = await page.evaluate(() => ({
      innerWidth: window.innerWidth,
      scrollWidth: document.documentElement.scrollWidth,
      h1: document.querySelector('h1')?.textContent?.trim(),
      cards: document.querySelectorAll('.product-card').length,
      h1Count: document.querySelectorAll('h1').length,
      brokenImgs: Array.from(document.images)
        .filter((img) => img.complete && img.naturalWidth === 0)
        .map((img) => img.getAttribute('src')),
      noindex: document.querySelector('meta[name="robots"]')?.getAttribute('content'),
      navLinks: document.querySelectorAll('.nav-links a').length,
    }));
    console.log(JSON.stringify({ width, name, ...metrics, errors: errors.splice(0) }));
    if (width === 1440 && ['home', 'keychains', 'bookmarks', 'metal-cards', 'coins', 'new-bookmark'].includes(name)) {
      await page.screenshot({ path: `C:/Users/young/Downloads/keychain_site/.shots/full-${name}-1440.png` });
    }
    if (width === 390 && ['home', 'keychains'].includes(name)) {
      await page.screenshot({ path: `C:/Users/young/Downloads/keychain_site/.shots/full-${name}-390.png`, fullPage: false });
    }
  }

  if (width === 1440) {
    await page.goto(base + 'keychains/', { waitUntil: 'networkidle0' });
    const cardTotal = await page.$$eval('.product-card', (els) => els.length);
    for (const filter of ['blank-custom', 'messages', 'music', 'animals', 'everyday', 'all']) {
      await page.click(`[data-filter="${filter}"]`);
      await new Promise((resolve) => setTimeout(resolve, 50));
      const shown = await page.evaluate(() => ({
        countText: document.querySelector('.filter-count')?.textContent,
        visibleCards: Array.from(document.querySelectorAll('.product-card')).filter((el) => !el.hidden).length,
        pressed: document.querySelector('[aria-pressed="true"]')?.getAttribute('data-filter'),
      }));
      console.log(JSON.stringify({ width, filter, cardTotal, ...shown }));
    }
  }
  await context.close();
}
await browser.close();
