import puppeteer from 'puppeteer-core';

const base = process.env.PREVIEW_BASE ?? 'http://127.0.0.1:65169/keychain-preview/';
const browser = await puppeteer.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  headless: true,
  args: ['--no-sandbox'],
});
const page = await browser.newPage();
const errors = [];
page.on('pageerror', (error) => errors.push(error.message));
page.on('requestfailed', (request) => errors.push(`REQ ${request.url()}`));
await page.setViewport({ width: 1440, height: 1000 });
await page.goto(`${base}keychains/`, { waitUntil: 'networkidle0' });
const cards = await page.$$eval('.product-card', (els) => els.length);
await page.click('[data-filter="blank-custom"]');
const filter = await page.$eval('.filter-count', (el) => el.textContent);
await page.goto(`${base}keychains/pu-leather-guitar-pick-coin-pouch-keychain/`, { waitUntil: 'networkidle0' });
const image = await page.$eval('#product-main-image', (img) => [img.src, img.naturalWidth]);
const cssOk = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
console.log({ cards, filter, image, cssOk, errors: errors.slice(0, 8) });
await browser.close();
