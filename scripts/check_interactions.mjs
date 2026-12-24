import puppeteer from 'puppeteer-core';

const base = process.env.PREVIEW_BASE ?? 'http://localhost:4321/';
const browser = await puppeteer.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  headless: true,
  args: ['--no-sandbox', '--disable-gpu'],
});
const page = await browser.newPage();
const errors = [];
page.on('pageerror', (error) => errors.push(error.message));
await page.setViewport({ width: 1440, height: 1000 });

await page.goto(`${base}keychains/`, { waitUntil: 'networkidle0' });
const allVisible = await page.evaluate(() => Array.from(document.querySelectorAll('.product-card')).filter((x) => !x.hidden).length);
await page.click('[data-filter="blank-custom"]');
const filtered = await page.evaluate(() => ({
  visible: Array.from(document.querySelectorAll('.product-card')).filter((x) => !x.hidden).length,
  count: document.querySelector('.filter-count')?.textContent,
  pressed: document.querySelector('[data-filter="blank-custom"]')?.getAttribute('aria-pressed'),
}));
console.log('FILTER', { allVisible, ...filtered });

await page.goto(`${base}keychains/pu-leather-guitar-pick-coin-pouch-keychain/`, { waitUntil: 'networkidle0' });
const before = await page.$eval('#product-main-image', (img) => img.getAttribute('src'));
await page.click('.gallery-thumb:nth-child(2)');
const after = await page.$eval('#product-main-image', (img) => img.getAttribute('src'));
const currentThumb = await page.$eval('.gallery-thumb:nth-child(2)', (el) => el.getAttribute('aria-current'));
console.log('GALLERY', { before, after, changed: before !== after, currentThumb });

const style = `PU Leather Guitar Pick & Coin Pouch Keychain`;
await page.goto(`${base}request-a-quote/?style=${encodeURIComponent(style)}`, { waitUntil: 'networkidle0' });
const prefill = await page.evaluate(() => ({
  hidden: document.querySelector('#style')?.value,
  message: document.querySelector('#message')?.value,
}));
await page.type('#name', 'Preview Tester');
await page.type('#email', 'preview@example.com');
await page.type('#message', 'A short test note. ');
await page.click('#consent');
await page.click('#quote-form button[type="submit"]');
const status = await page.$eval('#form-status', (el) => el.textContent);
console.log('QUOTE', { ...prefill, status });

await page.goto(`${base}request-a-quote/?start=artwork`, { waitUntil: 'networkidle0' });
const start = await page.evaluate(() => ({
  placeholder: document.querySelector('#message')?.getAttribute('placeholder'),
  focused: document.activeElement?.id,
  current: document.querySelector('[data-start-option="artwork"]')?.getAttribute('aria-current'),
  steps: document.querySelectorAll('.quote-next li').length,
}));
console.log('QUOTE_START', start);

await page.setViewport({ width: 390, height: 844 });
await page.goto(`${base}`, { waitUntil: 'networkidle0' });
const beforeMenu = await page.$eval('.nav-links', (el) => getComputedStyle(el).visibility);
await page.click('.nav-toggle');
await new Promise((resolve) => setTimeout(resolve, 300));
const afterMenu = await page.evaluate(() => ({
  visibility: getComputedStyle(document.querySelector('.nav-links')).visibility,
  expanded: document.querySelector('.nav-toggle')?.getAttribute('aria-expanded'),
}));
console.log('MOBILE_NAV', { beforeMenu, ...afterMenu });
console.log('PAGE_ERRORS', errors);
await browser.close();
