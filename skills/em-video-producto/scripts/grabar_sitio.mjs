// Graba un recorrido de un sitio publicado con Chrome sin interfaz: no usa la pantalla ni el mouse
// del usuario, y el sitio sigue animando aunque nadie lo mire (a diferencia de grabar_ventana.ps1).
// Uso: node grabar_sitio.mjs <url> <guion.txt> <salida-sin-ext> [ensayo]
//   Variables: ANCHO=1424 ALTO=744 (vista), DSF=1.5 (nitidez), SALIDA_ANCHO=1520 (ancho del MP4).
//   Requiere playwright-core en la carpeta del proyecto (npm i playwright-core) y ffmpeg.
// Guion: un paso por línea; lo que sigue a # es comentario.
//   espera MS            pausa
//   rueda PX MS          desplaza PX con la rueda, en curva suave (tarda ~2 veces MS: medir en el registro)
//   ir X Y MS            lleva el puntero a X,Y de la vista, con un arco leve
//   iratexto MS texto…   lleva el puntero al centro del elemento que contiene el texto
//   clic | foto NOMBRE | arriba
// Modo «ensayo»: no graba; toma las fotos del guion y mide alto de página y posiciones de textos.
// Salidas: <salida>.mp4 (60 fps constantes), <salida>-registro.txt (instante de cada paso)
// y <salida>-cuadros/ (cuadros sueltos; se pueden borrar después del montaje).
import { mkdirSync, readFileSync, writeFileSync } from 'fs'
import { spawnSync } from 'child_process'
import path from 'path'
import { pathToFileURL } from 'url'

const COLA_MINIMA = 0.5

export function calcularColaFinal(finPasosMs, ultimoCuadroMs, minimo = COLA_MINIMA) {
  if (!ultimoCuadroMs || !Number.isFinite(finPasosMs) || finPasosMs <= ultimoCuadroMs) return minimo
  return Math.max(minimo, (finPasosMs - ultimoCuadroMs) / 1000)
}

export function construirListaConcat(cuadros, colaFinalSeg = COLA_MINIMA) {
  if (!cuadros.length) return { lista: '', duracion: 0 }
  const cola = Math.max(COLA_MINIMA, Number.isFinite(colaFinalSeg) ? colaFinalSeg : COLA_MINIMA)
  const nombre = i => `c${String(i).padStart(5, '0')}.jpg`
  const lineas = cuadros.map((t, i) => {
    const dt = i < cuadros.length - 1 ? Math.max(0.001, cuadros[i + 1] - t) : cola
    return `file '${nombre(i)}'\nduration ${dt.toFixed(4)}`
  })
  const duracion = (cuadros.at(-1) - cuadros[0]) + cola
  return { lista: `${lineas.join('\n')}\nfile '${nombre(cuadros.length - 1)}'\n`, duracion }
}

async function main() {
  const [url, guion, salida, modo] = process.argv.slice(2)
  if (!url || !guion || !salida) { console.error('Uso: node grabar_sitio.mjs <url> <guion.txt> <salida-sin-ext> [ensayo]'); process.exit(2) }
  const { chromium } = await import('playwright-core')
  const ensayo = modo === 'ensayo'
  const W = +(process.env.ANCHO || 1424), H = +(process.env.ALTO || 744), DSF = +(process.env.DSF || 1.5)
  const SAL = +(process.env.SALIDA_ANCHO || 1520)
  const pasos = readFileSync(guion, 'utf8').split(/\r?\n/).map(l => l.replace(/#.*/, '').trim()).filter(Boolean)
  const dirCuadros = salida + '-cuadros'
  mkdirSync(path.dirname(path.resolve(salida)), { recursive: true })

  const b = await chromium.launch({ channel: 'chrome', headless: true })
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: DSF, locale: 'es-PE' })
  // Oculta el sello y la barra de edición de Framer y la barra de desplazamiento; dibuja el cursor.
  await ctx.addInitScript(() => {
    const css = `#__framer-badge-container,#__framer-editorbar-container,#__framer-editorbar-label,#__framer-editorbar{display:none!important}
      html{scrollbar-width:none} html::-webkit-scrollbar{display:none}
      #cursor-video{position:fixed;left:0;top:0;width:30px;height:30px;z-index:2147483647;pointer-events:none;opacity:0;
        transform-origin:5px 3px;transition:opacity .25s, scale .12s ease-out;filter:drop-shadow(0 3px 6px rgba(14,18,26,.3))}
      #cursor-video.pulsa{scale:.82}`
    const pon = () => {
      if (document.getElementById('cursor-video')) return
      document.head.insertAdjacentHTML('beforeend', `<style>${css}</style>`)
      document.body.insertAdjacentHTML('beforeend', `<svg id="cursor-video" viewBox="0 0 30 30"><path d="M5 3 L5 24 L10.5 18.6 L14.4 27 L18 25.4 L14.2 17.2 L21.6 17.2 Z" fill="#0E121A" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/></svg>`)
      const c = document.getElementById('cursor-video')
      addEventListener('mousemove', e => { c.style.opacity = 1; c.style.translate = `${e.clientX - 5}px ${e.clientY - 3}px` }, true)
      addEventListener('mousedown', () => c.classList.add('pulsa'), true)
      addEventListener('mouseup', () => setTimeout(() => c.classList.remove('pulsa'), 120), true)
    }
    if (document.body) pon(); else addEventListener('DOMContentLoaded', pon)
  })
  const p = await ctx.newPage()
  const cdp = await ctx.newCDPSession(p)
  const cuadros = []
  let ultimoCuadroMs = 0
  if (!ensayo) {
    mkdirSync(dirCuadros, { recursive: true })
    cdp.on('Page.screencastFrame', f => {
      writeFileSync(path.join(dirCuadros, `c${String(cuadros.length).padStart(5, '0')}.jpg`), Buffer.from(f.data, 'base64'))
      cuadros.push(f.metadata.timestamp)
      ultimoCuadroMs = Date.now()
      cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {})
    })
    await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 95, maxWidth: Math.round(W * DSF), maxHeight: Math.round(H * DSF), everyNthFrame: 1 })
  }
  const inicio = Date.now(), registro = []
  const ahora = () => ((Date.now() - inicio) / 1000).toFixed(2)
  await p.goto(url, { waitUntil: 'commit', timeout: 60000 })

  const curva = k => k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2 // power3.inOut
  const dormir = ms => new Promise(r => setTimeout(r, ms))
  let mx = W - 80, my = H / 2
  const mover = async (x, y, ms) => {
    const n = Math.max(1, Math.round(ms / 16)), x0 = mx, y0 = my
    for (let i = 1; i <= n; i++) { const k = curva(i / n), arco = Math.sin(Math.PI * k) * 18; await p.mouse.move(x0 + (x - x0) * k, y0 + (y - y0) * k - arco); await dormir(16) }
    mx = x; my = y
  }
  for (const linea of pasos) {
    const [cmd, ...a] = linea.split(/\s+/)
    registro.push(`${ahora()} ${linea}`)
    if (cmd === 'espera') await dormir(+a[0])
    else if (cmd === 'arriba') await p.evaluate(() => scrollTo(0, 0))
    else if (cmd === 'rueda') {
      const total = +a[0], n = Math.max(1, Math.round(+(a[1] || 1600) / 16)); let hecho = 0
      for (let i = 1; i <= n; i++) { const obj = Math.round(total * curva(i / n)); await p.mouse.wheel(0, obj - hecho); hecho = obj; await dormir(16) }
    } else if (cmd === 'ir') await mover(+a[0], +a[1], +(a[2] || 900))
    else if (cmd === 'iratexto') {
      const t = a.slice(1).join(' ')
      const c = await p.evaluate(t => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) if (n.textContent.includes(t)) { const r = n.parentElement.getBoundingClientRect(); if (r.height) return [r.x + r.width / 2, r.y + r.height / 2] } return null }, t)
      if (!c) console.log('No encuentro el texto:', t)
      else if (c[1] < 0 || c[1] > H) console.log(`«${t}» está fuera de la vista (y=${Math.round(c[1])}): desplaza antes de ir`)
      else await mover(c[0], c[1], +a[0])
    } else if (cmd === 'clic') { await p.mouse.down(); await dormir(90); await p.mouse.up() }
    else if (cmd === 'foto') await p.screenshot({ path: `${salida}-${a[0]}.png` })
    else console.log('Paso desconocido:', linea)
  }
  if (ensayo) {
    const m = await p.evaluate(() => ({ vista: [innerWidth, innerHeight], alto: document.documentElement.scrollHeight, scrollY }))
    console.log(JSON.stringify(m))
  } else {
    const finPasosMs = Date.now()
    await cdp.send('Page.stopScreencast'); await dormir(300)
    // Cada cuadro dura hasta el siguiente y el último respeta el tiempo real de espera final sin recortarse a 0,5 s.
    const cola = calcularColaFinal(finPasosMs, ultimoCuadroMs)
    const { lista, duracion } = construirListaConcat(cuadros, cola)
    if (!cuadros.length) {
      console.log('Sin cuadros capturados')
    } else {
      writeFileSync(path.join(dirCuadros, 'lista.txt'), lista)
      const r = spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(dirCuadros, 'lista.txt'),
        '-vf', `fps=60,scale=${SAL}:-2:flags=lanczos,format=yuv420p`, '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', salida + '.mp4'], { stdio: 'inherit' })
      console.log(`cuadros ${cuadros.length} en ${duracion.toFixed(1)} s (${(cuadros.length / duracion).toFixed(1)} fps medios, cola ${cola.toFixed(2)} s) → ${salida}.mp4`, r.status === 0 ? 'OK' : 'ERROR ffmpeg')
    }
  }
  writeFileSync(salida + '-registro.txt', registro.join('\n'))
  await b.close()
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  await main()
}
