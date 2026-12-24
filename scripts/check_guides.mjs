import puppeteer from 'puppeteer-core';

const base = process.env.PREVIEW_BASE ?? 'http://127.0.0.1:65169/';
const browser = await puppeteer.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  headless: true,
  args: ['--no-sandbox', '--disable-gpu'],
});
const pages = [
  ['guides-hub', 'guides/'],
  ['supplier', 'guides/keychain-supplier-checklist/'],
  ['cost', 'guides/custom-keychain-cost-moq/'],
  ['materials', 'guides/keychain-materials-logo-methods/'],
  ['employee', 'guides/employee-appreciation-gifts/'],
  ['trade-show', 'guides/trade-show-giveaways/'],
  ['packaging', 'guides/keychain-packaging/'],
  ['start-brand', 'guides/start-keychain-brand/'],
  ['mockup', 'guides/keychain-mockup-artwork/'],
  ['company-swag', 'guides/company-swag-ideas-without-big-logo/'],
  ['client-gifts', 'guides/client-appreciation-gifts/'],
  ['research-hub', 'research/'],
  ['research-kept', 'research/the-gift-that-gets-kept/'],
  ['research-quiet', 'research/the-quiet-logo/'],
  ['research-recognition', 'research/recognition-is-not-a-substitute-for-pay/'],
  ['research-trade-show', 'research/trade-show-giveaways-what-the-evidence-says/'],
  ['home', ''],
  ['service', 'custom-keychains/'],
  ['keychains', 'keychains/'],
  ['quote', 'request-a-quote/'],
];

for (const width of [390, 1440]) {
  const ctx = await browser.createBrowserContext();
  const page = await ctx.newPage();
  await page.setViewport({ width, height: 1000, deviceScaleFactor: 1 });
  const errors = [];
  page.on('pageerror', (error) => errors.push(error.message));
  page.on('requestfailed', (request) => errors.push(`REQ ${request.url()}`));
  for (const [name, path] of pages) {
    await page.goto(base + path, { waitUntil: 'networkidle0' });
    if (name === 'home' || name === 'keychains') {
      await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight));
      await new Promise((r) => setTimeout(r, 300));
      await page.evaluate(() => window.scrollTo(0, 0));
    }
    const m = await page.evaluate(() => ({
      h1: document.querySelector('h1')?.textContent?.trim().slice(0, 100),
      h1Count: document.querySelectorAll('h1').length,
      scrollWidth: document.documentElement.scrollWidth,
      innerWidth: window.innerWidth,
      brokenImgs: [...document.images].filter((img) => img.complete && img.naturalWidth === 0).map((img) => img.getAttribute('src')),
      guideCards: document.querySelectorAll('.guide-card').length,
      tocLinks: document.querySelectorAll('.guide-toc a').length,
      tocMissing: [...document.querySelectorAll('.guide-toc a')].filter((a) => !document.getElementById(decodeURIComponent(a.hash.slice(1)))).length,
      tableCount: document.querySelectorAll('.guide-prose table').length,
      overflowTables: [...document.querySelectorAll('.guide-prose table')].filter((t) => t.scrollWidth > t.clientWidth).length,
    }));
    console.log(JSON.stringify({ width, name, ...m, errors: errors.splice(0) }));
    if (width === 1440 && ['guides-hub', 'supplier', 'employee'].includes(name)) {
      await page.screenshot({ path: `C:/Users/young/Downloads/keychain_site/.shots/guides-${name}-${width}.png` });
    }
    if (width === 1440 && ['research-hub', 'research-kept'].includes(name)) {
      await page.screenshot({ path: `C:/Users/young/Downloads/keychain_site/.shots/research-${name}-${width}.png` });
    }
    if (width === 390 && ['supplier', 'guides-hub'].includes(name)) {
      await page.screenshot({ path: `C:/Users/young/Downloads/keychain_site/.shots/guides-${name}-${width}.png` });
    }
  }
  await ctx.close();
}
await browser.close();
