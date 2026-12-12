// Fotografía por tramos el sitio publicado (el «antes»), con el Chrome instalado.
// Uso: node fotografiar_sitio.mjs <url> <carpeta> [ancho=1904] [alto=910] [prefijo=antes]
// Requiere: npm i playwright-core (en la carpeta del proyecto de video).
// Salida: <prefijo>-NN-Y.png, del mismo tamaño que las tomas de grabar_ventana.ps1.
import { chromium } from 'playwright-core'
import { mkdirSync } from 'fs'
const [url, dir, w = '1904', h = '910', pre = 'antes'] = process.argv.slice(2)
if (!url || !dir) { console.error('Uso: node fotografiar_sitio.mjs <url> <carpeta> [ancho] [alto] [prefijo]'); process.exit(2) }
mkdirSync(dir, { recursive: true })
const b = await chromium.launch({ channel: 'chrome' }).catch(() => chromium.launch({ channel: 'msedge' }))
const p = await (await b.newContext({ viewport: { width: +w, height: +h } })).newPage()
await p.goto(url, { waitUntil: 'load', timeout: 60000 })
const max = await p.evaluate(() => document.documentElement.scrollHeight - innerHeight)
console.log('alto', max + +h)
let i = 0
for (let y = 0; ; y += Math.round(+h * 0.83)) {
  const yy = Math.min(y, max)
  await p.evaluate((y) => scrollTo(0, y), yy)
  await p.waitForTimeout(2200)
  await p.screenshot({ path: `${dir}/${pre}-${String(i++).padStart(2, '0')}-${Math.round(yy)}.png` })
  if (yy >= max) break
}
await b.close()
