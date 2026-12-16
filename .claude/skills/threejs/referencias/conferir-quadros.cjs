// Tira prints de quadros de uma cena three.js sem GPU (Chromium com SwiftShader).
// Uso: node conferir-quadros.cjs <pasta> [largura] [altura] [t1,t2,...]
// A <pasta> precisa ter um index.html que, depois de montar a cena, defina
// window.cena = { quadro(t) } e window.pronto = true. Os prints saem na própria pasta.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const [pasta = '.', W = '720', H = '1280', ts = '0.5,4'] = process.argv.slice(2);
const raiz = path.resolve(pasta);
const tipos = { '.js': 'text/javascript', '.html': 'text/html', '.png': 'image/png', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => {
  const f = path.join(raiz, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(raiz)) { r.statusCode = 403; return r.end(); }
  r.setHeader('Content-Type', tipos[path.extname(f)] || 'application/octet-stream');
  fs.createReadStream(f).on('error', () => { r.statusCode = 404; r.end(); }).pipe(r);
}).listen(8765);
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +W, height: +H } });
  p.on('console', (m) => { if (!/GPU stall/.test(m.text())) console.log('console:', m.text()); });
  p.on('pageerror', (e) => console.log('erro:', e.message));
  await p.goto(`http://localhost:8765/index.html?w=${W}&h=${H}`);
  await p.waitForFunction('window.pronto', null, { timeout: 30000 });
  for (const t of ts.split(',').map(Number)) {
    await p.evaluate((t) => window.cena.quadro(t), t);
    const arq = path.join(raiz, `quadro-${t}.png`);
    await p.locator('canvas').first().screenshot({ path: arq });
    console.log('salvo:', arq);
  }
  await b.close(); srv.close();
})();
