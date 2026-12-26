// Diagramas dos lotes (F02–F15): caixas em coluna ou grade, descritas por dados.
// Uso: node lotes.js <arquivo.json> <pasta de saída dos .webp>
// Entrada: [{name, title?, boxes:[[título, linhas...]], arrows?:bool, columns?:1|2, foot?:[linhas]}]
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const [, , input, outDir] = process.argv;
const W = 900, INK = '#1c1b1f', LINE = '#3f5a78', FILL = '#eef2f7';
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const text = (x, y, lines, size, weight = 400) => lines.map((l, i) =>
  `<text x="${x}" y="${y + i * size * 1.3}" font-size="${size}" font-weight="${weight}" text-anchor="middle" fill="${INK}">${esc(l)}</text>`).join('');

function draw({ title, boxes, arrows, columns = 1, foot }) {
  let body = '', y = 30;
  if (title) { body += text(450, y + 36, title, 36, 700); y += 36 + title.length * 47; }
  const gap = arrows ? 60 : 24;
  const w = columns === 2 ? 405 : 780, size = columns === 2 ? 27 : 32;
  for (let i = 0; i < boxes.length; i += columns) {
    const row = boxes.slice(i, i + columns);
    const h = Math.max(...row.map(([, ...lines]) => 100 + lines.length * size * 1.3));
    row.forEach(([head, ...lines], c) => {
      const x = columns === 2 ? (row.length === 1 ? 247 : 30 + c * 435) : 60;
      body += `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="18" fill="${FILL}" stroke="${LINE}" stroke-width="3"/>`;
      body += text(x + w / 2, y + 56, [head], size + 3, 700) + text(x + w / 2, y + 108, lines, size);
    });
    y += h;
    if (i + columns < boxes.length) {
      if (arrows) body += `<path d="M450 ${y + 4}V${y + gap - 8}" fill="none" stroke="${LINE}" stroke-width="5" marker-end="url(#a)"/>`;
      y += gap;
    }
  }
  if (foot) { y += 56; body += text(450, y, foot, 30); y += (foot.length - 1) * 39; }
  const height = Math.round(y + 40);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${height}" viewBox="0 0 ${W} ${height}" font-family="DejaVu Sans, sans-serif">
<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="${LINE}"/></marker></defs>
<rect width="100%" height="100%" fill="#ffffff"/>${body}</svg>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const spec of JSON.parse(fs.readFileSync(input))) {
    const source = draw(spec);
    fs.writeFileSync(path.join(__dirname, `${spec.name}.svg`), source);
    const { data, width, height, wide } = await page.evaluate(async s => {
      const holder = document.createElement('div');
      holder.innerHTML = s;
      document.body.replaceChildren(holder);
      const wide = [...holder.querySelectorAll('text')].filter(t => { const b = t.getBBox(); return b.x < 0 || b.x + b.width > 900; }).map(t => t.textContent);
      const img = new Image();
      img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s);
      await img.decode();
      const c = document.createElement('canvas');
      c.width = img.width; c.height = img.height;
      c.getContext('2d').drawImage(img, 0, 0);
      return { data: c.toDataURL('image/webp', 0.9), width: c.width, height: c.height, wide };
    }, source);
    fs.writeFileSync(path.join(outDir, `${spec.name}.webp`), Buffer.from(data.split(',')[1], 'base64'));
    console.log(spec.name, width, height, wide.length ? 'FORA DA ÁREA: ' + wide.join(' | ') : '');
  }
  await browser.close();
})();
