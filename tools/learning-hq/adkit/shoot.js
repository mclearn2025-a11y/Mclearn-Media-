// Turns the HTML banners from adkit.py into JPG files. Usage: node shoot.js <html folder> <png folder>
const path = require('path'), fs = require('fs');
let chromium; try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
(async () => {
  const [src, out] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
  const sizes = JSON.parse(fs.readFileSync(path.join(src, 'sizes.json'), 'utf8'));
  const b = await chromium.launch();
  for (const [name, [w, h]] of Object.entries(sizes)) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + path.resolve(src, name + '.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(out, name + '.jpg'), type: 'jpeg', quality: 88 }); await p.close(); console.log(name);
  }
  await b.close();
})();
