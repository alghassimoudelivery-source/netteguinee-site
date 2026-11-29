// Captures réelles du site en ligne (ordinateur + mobile), pour le PDF client.
import { chromium, devices } from 'playwright';
import fs from 'fs';
const BASE = 'https://netteguinee.com/';
const PAGES = ['', 'a-propos.html', 'services.html', 'realisations.html', 'evenements.html', 'publicite.html',
  'actualites.html', 'article-gala-des-entrepreneurs-retour-en-images.html', 'contact.html', 'mentions-legales.html', 'confidentialite.html'];
fs.mkdirSync('out', { recursive: true });
const b = await chromium.launch();
async function prep(p) {
  await p.waitForLoadState('networkidle');
  await p.evaluate(async () => {
    for (let y = 0; y < document.body.scrollHeight; y += 400) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); }
    window.scrollTo(0, 0);
    await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
    await document.fonts.ready;
  });
  await p.waitForTimeout(500);
}
const ctxs = {
  desktop: await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1.5 }),
  mobile: await b.newContext({ ...devices['iPhone 13'] }),
};
for (const [dev, ctx] of Object.entries(ctxs)) {
  const p = await ctx.newPage();
  for (const path of PAGES) {
    await p.goto(BASE + path, { waitUntil: 'domcontentloaded' });
    await prep(p);
    const name = (path || 'index.html').replace('.html', '');
    // le bouton WhatsApp flottant et l'en-tête collant restent visibles une seule fois
    await p.addStyleTag({ content: '.header{position:relative!important}' });
    await p.screenshot({ path: `out/${dev}-${name}.png`, fullPage: true });
  }
  if (dev === 'mobile') {
    await p.goto(BASE, { waitUntil: 'domcontentloaded' }); await prep(p);
    await p.click('.burger'); await p.waitForTimeout(400);
    await p.screenshot({ path: 'out/mobile-menu-ouvert.png' });
  } else {
    await p.goto(BASE + 'realisations.html', { waitUntil: 'domcontentloaded' }); await prep(p);
    await p.click('button[data-filter="Spectacle"]'); await p.waitForTimeout(300);
    const el = await p.$('.filters'); await el.scrollIntoViewIfNeeded();
    await p.screenshot({ path: 'out/desktop-filtre-spectacles.png' });
  }
}
await b.close();
console.log(fs.readdirSync('out').join('\n'));
