import puppeteer from 'puppeteer-core';

const browser = await puppeteer.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  headless: true,
  args: ['--no-sandbox', '--disable-gpu'],
});

const pages = [
  ['home', 'http://localhost:4321/'],
  ['keychains', 'http://localhost:4321/keychains/'],
  ['product', 'http://localhost:4321/keychains/pu-leather-guitar-pick-coin-pouch-keychain/'],
  ['custom', 'http://localhost:4321/custom-keychains/'],
  ['about', 'http://localhost:4321/about/'],
  ['quote', 'http://localhost:4321/request-a-quote/'],
];

for (const width of [390, 768, 1440]) {
  const context = await browser.createBrowserContext();
  const page = await context.newPage();
  await page.setViewport({ width, height: 900, deviceScaleFactor: 1 });
  for (const [name, url] of pages) {
    const errors = [];
    page.on('pageerror', (error) => errors.push(error.message));
    await page.goto(url, { waitUntil: 'networkidle0' });
    const metrics = await page.evaluate(() => ({
      innerWidth: window.innerWidth,
      scrollWidth: document.documentElement.scrollWidth,
      bodyScrollWidth: document.body.scrollWidth,
      height: document.documentElement.scrollHeight,
      h1: document.querySelector('h1')?.textContent?.trim().slice(0, 90),
      links: document.querySelectorAll('a[href]').length,
      brokenImgs: Array.from(document.images).filter((img) => !img.complete || img.naturalWidth === 0).map((img) => img.getAttribute('src')),
    }));
    console.log(JSON.stringify({ width, name, ...metrics, errors }));
    if (width === 390 && ['home', 'product', 'quote'].includes(name)) {
      await page.screenshot({ path: `C:/Users/young/Downloads/keychain_site/.shots/${name}-${width}.png`, fullPage: name === 'home' });
    }
  }
  await context.close();
}

await browser.close();
