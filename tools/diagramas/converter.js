// Converte uma imagem de fonte aberta em WebP (recorte e redução). Uso:
//   node converter.js entrada.jpg saida.webp ladoMaximo [x,y,largura,altura]
const fs = require('fs');
const { chromium } = require('playwright');
const [, , input, output, max, crop] = process.argv;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const src = 'data:image/jpeg;base64,' + fs.readFileSync(input).toString('base64');
  for (let quality = 0.86; quality > 0.3; quality -= 0.06) {
    const out = await page.evaluate(async ({ src, max, crop, quality }) => {
      const img = new Image();
      img.src = src;
      await img.decode();
      const [x, y, w, h] = crop ? crop.split(',').map(Number) : [0, 0, img.width, img.height];
      const k = Math.min(1, max / Math.max(w, h));
      const c = document.createElement('canvas');
      c.width = Math.round(w * k); c.height = Math.round(h * k);
      const ctx = c.getContext('2d');
      ctx.imageSmoothingQuality = 'high';
      ctx.drawImage(img, x, y, w, h, 0, 0, c.width, c.height);
      return { data: c.toDataURL('image/webp', quality), width: c.width, height: c.height };
    }, { src, max: Number(max), crop, quality });
    const bytes = Buffer.from(out.data.split(',')[1], 'base64');
    if (bytes.length <= 400 * 1024) {
      fs.writeFileSync(output, bytes);
      console.log(output.split('/').pop(), out.width, out.height, bytes.length, quality.toFixed(2));
      break;
    }
  }
  await browser.close();
})();
