// Gera os diagramas próprios do curso (SVG + WebP). Uso: node gerar.js <pasta de saída dos .webp>
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const out = path.resolve(process.argv[2]);
const W = 900, INK = '#1c1b1f', LINE = '#3f5a78', FILL = '#eef2f7';
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const text = (x, y, lines, size = 34, weight = 400, anchor = 'middle') => lines.map((l, i) =>
  `<text x="${x}" y="${y + i * size * 1.3}" font-size="${size}" font-weight="${weight}" text-anchor="${anchor}" fill="${INK}">${esc(l)}</text>`).join('');
const box = (x, y, w, h) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="18" fill="${FILL}" stroke="${LINE}" stroke-width="3"/>`;
const arrow = d => `<path d="${d}" fill="none" stroke="${LINE}" stroke-width="5" marker-end="url(#a)"/>`;
const svg = (h, body) => `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${h}" viewBox="0 0 ${W} ${h}" font-family="DejaVu Sans, sans-serif">
<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="${LINE}"/></marker></defs>
<rect width="100%" height="100%" fill="#ffffff"/>${body}</svg>`;

// Etapas da dúvida na Primeira Meditação (unidade f01.m02.u02).
function duvida() {
  const steps = [
    [['Os sentidos às vezes enganam'], ['coisas pequenas ou distantes']],
    [['Argumento do sonho'], ['não há sinais seguros que', 'distingam vigília e sono']],
    [['Deus enganador e gênio maligno'], ['hipótese que atinge até verdades', 'simples, como 2 + 3 = 5']],
  ];
  let b = '', y = 30;
  steps.forEach(([t, s], i) => {
    b += box(60, y, 780, 190) + text(450, y + 58, t, 38, 700) + text(450, y + 112, s, 34);
    if (i < steps.length - 1) b += arrow(`M450 ${y + 194}V${y + 244}`);
    y += 250;
  });
  return svg(y - 30, b);
}

// As duas direções da explicação (Eutífron 10a; unidade f01.m03.u02).
function eutifron() {
  let b = box(60, 40, 780, 130) + text(450, 118, ['X é piedoso'], 40, 700);
  b += box(60, 520, 780, 130) + text(450, 598, ['X é amado pelos deuses'], 40, 700);
  b += arrow('M250 180C170 290 170 400 250 510') + text(215, 300, ['(1) é amado', 'porque é', 'piedoso'], 32, 400, 'start');
  b += arrow('M650 510C730 400 730 290 650 180') + text(685, 330, ['(2) é piedoso', 'porque é', 'amado?'], 32, 400, 'end');
  b += text(450, 715, ['Cada seta vai da razão ao que ela explica.', 'Juntas, (1) e (2) seriam circulares.'], 32);
  b += text(450, 830, ['Eutífron aceita (1). Logo, ser amado não é', 'o que torna algo piedoso.'], 32, 700);
  return svg(910, b);
}

// Atribuições registradas no Prólogo de Diógenes Laércio (unidade f01.m04.u01). Esquema, não mapa.
function origens() {
  let b = text(450, 60, ['A quem se atribuía a origem da filosofia?'], 36, 700);
  b += text(450, 108, ['segundo o Prólogo de Diógenes Laércio, §§ 1–4'], 30);
  const others = [['Magos', 'persas'], ['Caldeus', 'Babilônia ou Assíria'], ['Gimnosofistas', 'Índia'], ['Druidas', 'celtas e gauleses'], ['Egípcios', 'Egito']];
  let y = 150;
  others.forEach(([who, where]) => { b += box(40, y, 400, 120) + text(240, y + 50, [who], 34, 700) + text(240, y + 94, [where], 28); y += 140; });
  b += box(480, 150, 380, 330) + text(670, 215, ['Alguns autores'], 34, 700) + text(670, 265, ['atribuíam a', 'origem a povos', 'não gregos', '(os cinco à', 'esquerda).'], 30);
  b += box(480, 500, 380, 330) + text(670, 565, ['Diógenes'], 34, 700) + text(670, 615, ['discorda: foram', 'os gregos. O', 'próprio nome', '«filosofia» recusa', 'tradução.'], 30);
  b += text(450, y + 30, ['O Prólogo cita ainda Mocos (fenício),', 'Zálmoxis (trácio) e Atlas (líbio).'], 30);
  return svg(y + 100, b);
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const [name, make] of [['etapas-da-duvida', duvida], ['dilema-de-eutifron', eutifron], ['origens-segundo-diogenes', origens]]) {
    const source = make();
    fs.writeFileSync(path.join(__dirname, `${name}.svg`), source);
    const { data, width, height } = await page.evaluate(async s => {
      const img = new Image();
      img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s);
      await img.decode();
      const c = document.createElement('canvas');
      c.width = img.width; c.height = img.height;
      c.getContext('2d').drawImage(img, 0, 0);
      return { data: c.toDataURL('image/webp', 0.9), width: c.width, height: c.height };
    }, source);
    const bytes = Buffer.from(data.split(',')[1], 'base64');
    fs.writeFileSync(path.join(out, `${name}.webp`), bytes);
    console.log(name, width, height, bytes.length);
  }
  await browser.close();
})();
