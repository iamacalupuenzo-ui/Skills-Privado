// Revisión obligatoria de un sitio levantado. uso: node revisar-responsive.mjs <url> <dir-salida> [anchos=320,365,390,820,1440]
// Por cada ancho: capturas de todo el recorrido, desborde, elementos fuera o recortados, contraste, texto
// sobre imágenes o formas (se revisa a ojo) y destino de cada enlace. Sale con código 1 si hay fallos.
import { chromium } from 'playwright';
import { mkdirSync } from 'node:fs';
const [url, dir, anchos = '320,365,390,820,1440'] = process.argv.slice(2);
if (!url || !dir) { console.log('uso: node revisar-responsive.mjs <url> <dir-salida> [anchos]'); process.exit(2); }
mkdirSync(dir, { recursive: true });
const b = await chromium.launch({ channel: 'chromium' });
let fallos = 0; const enlaces = new Set();
for (const w of anchos.split(',').map(Number)) {
  const movil = w <= 480, alto = movil ? 740 : 900;
  const ctx = await b.newContext({ viewport: { width: w, height: alto }, isMobile: movil, hasTouch: movil, reducedMotion: 'reduce' });
  const p = await ctx.newPage(); const errores = [];
  p.on('pageerror', (e) => errores.push(e.message));
  p.on('console', (m) => m.type() === 'error' && errores.push(m.text()));
  p.on('response', (r) => r.status() >= 400 && errores.push(`${r.status()} ${r.url()}`));
  await p.goto(url, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const H = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0, i = 0; y < H && i < 60; y += alto - 66, i++) {
    await p.evaluate((y) => scrollTo(0, y), y); await p.waitForTimeout(400);
    await p.screenshot({ path: `${dir}/w${w}-${String(i).padStart(2, '0')}.png` });
  }
  const r = await p.evaluate(async () => {
    const W = document.documentElement.clientWidth, mal = [], ojo = [], links = [];
    const lum = ([r, g, bl]) => { const f = (v) => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }; return .2126 * f(r) + .7152 * f(g) + .0722 * f(bl); };
    const rgb = (c) => (c.match(/[\d.]+/g) || []).map(Number);
    const fondo = (e) => { for (; e; e = e.parentElement) { const c = rgb(getComputedStyle(e).backgroundColor); if (c.length && (c.length < 4 || c[3] > .5)) return c; } return [255, 255, 255]; };
    // Dentro de un carrusel o marquesina que sí cabe en la pantalla, salirse es intencional.
    const enCarrusel = (e) => { for (let a = e.parentElement; a && a !== document.body; a = a.parentElement) { const s = getComputedStyle(a), r = a.getBoundingClientRect(); if (s.overflowX !== 'visible' && r.right <= W + 1 && r.left >= -1) return true; } return false; };
    const nombre = (e) => `${e.tagName.toLowerCase()}.${String(e.className?.baseVal ?? e.className).split(' ')[0]} «${e.textContent.trim().slice(0, 30)}»`;
    for (const e of document.querySelectorAll('body *')) {
      if (e.closest('svg') && e.tagName !== 'svg') continue;
      const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) continue;
      let q = e.getBoundingClientRect();
      if (q.width <= 1 || q.height <= 1 || q.right < -500) continue; // solo lectores de pantalla y «saltar al contenido»
      const texto = [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
      const control = e.matches('a,button,input,select,textarea');
      if ((texto || control) && (q.right > W + 1 || q.left < -1) && !enCarrusel(e)) mal.push(['fuera', nombre(e), `${Math.round(q.left)}–${Math.round(q.right)} de ${W}`]);
      if (texto && s.overflow !== 'visible' && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 4)) mal.push(['recortado', nombre(e)]);
      if (!texto) continue;
      const a = lum(rgb(s.color)), c = lum(fondo(e)), k = (Math.max(a, c) + .05) / (Math.min(a, c) + .05);
      const grande = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.6 && +s.fontWeight >= 700);
      if (k < (grande ? 3 : 4.5)) mal.push(['contraste', nombre(e), k.toFixed(2)]);
      e.scrollIntoView({ block: 'center', behavior: 'instant' }); q = e.getBoundingClientRect();
      const x = Math.min(Math.max(q.left + q.width / 2, 1), W - 1), y = q.top + q.height / 2;
      const pila = document.elementsFromPoint(x, y), yo = pila.findIndex((n) => n === e || e.contains(n));
      if (yo >= 0 && pila.slice(yo + 1).some((n) => n.matches('img,video,canvas,svg,svg *') && !e.contains(n))) ojo.push(['texto-sobre-imagen', nombre(e)]);
    }
    scrollTo(0, 0);
    for (const l of document.querySelectorAll('a,button')) {
      const h = l.getAttribute('href'), t = (l.textContent.trim() || l.getAttribute('aria-label') || '').slice(0, 30);
      if (l.tagName === 'A') { links.push(`${t} → ${h ?? '(sin href)'}`); if (!h || h === '#' || (h.startsWith('#') && !document.getElementById(h.slice(1)))) mal.push(['sin-destino', `a «${t}»`, h ?? '']); }
      else if (!t) mal.push(['sin-nombre', nombre(l)]);
    }
    const unicos = (l) => [...new Map(l.map((x) => [x.join(), x])).values()];
    return { mal: unicos(mal), ojo: unicos(ojo), links, desborde: document.documentElement.scrollWidth - innerWidth };
  });
  r.links.forEach((l) => enlaces.add(l));
  if (r.desborde > 0) r.mal.unshift(['desborde', `${r.desborde}px`]);
  errores.forEach((e) => r.mal.push(['consola', e]));
  console.log(`\n== ${w}px: ${r.mal.length} fallos, ${r.ojo.length} para revisar a ojo`);
  [...r.mal, ...r.ojo].slice(0, 40).forEach((x) => console.log('  ' + x.join(' | ')));
  fallos += r.mal.length; await ctx.close();
}
console.log('\n== Destinos de enlaces'); enlaces.forEach((l) => console.log('  ' + l));
console.log(`\nTOTAL fallos: ${fallos}. Capturas en ${dir}. Míralas todas antes de decir «listo».`);
await b.close(); process.exit(fallos ? 1 : 0);
