import puppeteer from 'puppeteer-core';
const [,, url, out] = process.argv;
const b = await puppeteer.launch({ executablePath: process.env.CHROME_PATH, headless: true });
const p = await b.newPage(); await p.setViewport({ width: 1960, height: 1000 });
await p.goto(url, { waitUntil: 'load' }); await new Promise(r => setTimeout(r, 500));
await p.screenshot({ path: out, fullPage: true }); await b.close();
