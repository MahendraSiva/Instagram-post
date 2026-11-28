const puppeteer = require('puppeteer-core');
const path = require('path');
(async () => {
  const only = process.argv.slice(2).map(Number);
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--hide-scrollbars'] });
  const p = await b.newPage();
  await p.setViewport({ width: 1080, height: 1920 });
  await p.goto('file://' + path.resolve('reel.html'), { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.fonts.ready); const TOT = await p.evaluate(() => VD.total);
  const frames = only.length ? only.map(s => Math.round(s * 30)) : [...Array(Math.round(TOT*30)).keys()];
  for (const f of frames) {
    await p.evaluate(t => window.render(t), f / 30);
    const name = only.length ? `check_${(f/30).toFixed(1)}.jpg` : `frames/f_${String(f).padStart(4, '0')}.jpg`;
    await p.screenshot({ path: name, type: 'jpeg', quality: 92 });
  }
  await b.close();
})();
