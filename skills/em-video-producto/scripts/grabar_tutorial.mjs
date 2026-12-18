// Graba un tutorial web paso a paso con Chrome sin interfaz: no usa la pantalla ni el mouse del
// usuario. Deriva de grabar_sitio.mjs (modo RECORRIDO) y le agrega escribir, clic por texto,
// subir archivos, ir a una URL, marcas de paso para los títulos y la sesión guardada.
//
// Uso: node grabar_tutorial.mjs <url> <guion.txt> <salida-sin-ext> [ensayo]
//   Variables: ANCHO=1424 ALTO=744 (vista), DSF=1.5, SALIDA_ANCHO=1520 (ancho del MP4),
//   SESION_ENTRA=archivo.json (entra con la sesión guardada), SESION_SALE=archivo.json (la guarda al final).
//   Las contraseñas llegan solo por variables de entorno (por ejemplo CLAVE_E1): nunca van en el guion,
//   en el registro ni en la pantalla. El campo de contraseña sale desenfocado y sin el botón del ojo.
//
// Guion: un paso por línea; una línea que empieza con # o lo que sigue a « # » es comentario.
//   espera MS                 pausa
//   rueda PX MS               desplaza PX con la rueda, en curva suave (tarda ~2 veces MS)
//   ir X Y MS                 lleva el puntero a X,Y de la vista, con un arco leve
//   iratexto MS texto…        lleva el puntero al elemento visible más pequeño que contiene el texto
//   iracampo MS selector      lleva el puntero al centro del campo (selector CSS)
//   resaltatexto texto…       solo anota la caja del texto (para un resaltado sin mover el puntero)
//   resaltacampo selector     ídem con un campo
//   clic                      pulsa donde está el puntero
//   clictexto MS texto…       iratexto + clic
//   clicampo MS selector      iracampo + clic
//   escribe MS_TECLA texto…   escribe en el campo con foco, tecla por tecla (MS_TECLA ~ 70–110)
//   clave MS_TECLA cuenta:U   escribe la clave del usuario U leída de $CUENTAS (no se registra ni se muestra)
//   clave MS_TECLA nueva      escribe una clave nueva inventada para esta toma (la misma en cada uso)
//   clave MS_TECLA VARIABLE   escribe el valor de la variable de entorno VARIABLE
//   tecla NOMBRE              Enter, Tab, Escape…
//   borra selector            vacía el campo (sin animación: úsalo antes de grabar ese tramo)
//   sube selector archivo     adjunta un archivo a un input[type=file]
//   suelta selector archivo   adjunta el archivo como si se arrastrara a la zona (selector)
//   va URL                    abre otra URL en la misma pestaña (espera a que cargue)
//   espera_texto MS texto…    espera hasta MS a que aparezca el texto (texto visible: no ve los placeholders)
//   marca NOMBRE              anota un instante en el registro (inicio de paso, acercamiento)
//   tapa selector             desenfoca un elemento más (correo, DNI real, token)
//   foto NOMBRE | arriba
// Casillas con estilo propio: el clic en el input a veces no la marca; usa clictexto en su etiqueta
// y confirma con una foto en el ensayo antes de enviar el formulario.
// Modo «ensayo»: no graba; toma las fotos y avisa los textos o campos que no encuentra.
// Salidas: <salida>.mp4 (60 fps constantes), <salida>-registro.txt (instante de cada paso y,
// tras cada iratexto/iracampo/clic*/resalta*, una línea «caja X Y ANCHO ALTO» en px de la vista)
// y <salida>-cuadros/ (cuadros sueltos; se pueden borrar después del montaje).
import { chromium } from 'playwright-core'
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'fs'
import { spawnSync } from 'child_process'
import path from 'path'

const [url, guion, salida, modo] = process.argv.slice(2)
if (!url || !guion || !salida) { console.error('Uso: node grabar_tutorial.mjs <url> <guion.txt> <salida-sin-ext> [ensayo]'); process.exit(2) }
const ensayo = modo === 'ensayo'
const W = +(process.env.ANCHO || 1424), H = +(process.env.ALTO || 744), DSF = +(process.env.DSF || 1.5)
const SAL = +(process.env.SALIDA_ANCHO || 1520)
const pasos = readFileSync(guion, 'utf8').split(/\r?\n/).map(l => l.replace(/(^|\s)#\s.*$/, '').replace(/^#.*/, '').trim()).filter(Boolean)
const dirCuadros = salida + '-cuadros'
mkdirSync(path.dirname(path.resolve(salida)), { recursive: true })

const b = await chromium.launch({ channel: 'chrome', headless: true })
const opciones = { viewport: { width: W, height: H }, deviceScaleFactor: DSF, locale: 'es-PE', timezoneId: 'America/Lima' }
if (process.env.SESION_ENTRA && existsSync(process.env.SESION_ENTRA)) opciones.storageState = process.env.SESION_ENTRA
const ctx = await b.newContext(opciones)
// Tapa contraseñas (desenfoque y sin el ojo de mostrar), oculta la barra de desplazamiento y dibuja el cursor.
await ctx.addInitScript(() => {
  const css = `html{scrollbar-width:none} html::-webkit-scrollbar{display:none}
    input[type=password], .video-tapa { filter: blur(7px) !important; }
    input[type=password] ~ * button, button[data-passwordunmask], [data-passwordunmask], .toggle-sensitive-btn, .input-group-text:has(.fa-eye) { visibility: hidden !important; }
    #cursor-video{position:fixed;left:0;top:0;width:30px;height:30px;z-index:2147483647;pointer-events:none;opacity:0;
      transform-origin:5px 3px;transition:opacity .25s, scale .12s ease-out;filter:drop-shadow(0 3px 6px rgba(14,18,26,.3))}
    #cursor-video.pulsa{scale:.82}`
  const pon = () => {
    if (document.getElementById('cursor-video')) return
    document.head.insertAdjacentHTML('beforeend', `<style>${css}</style>`)
    document.body.insertAdjacentHTML('beforeend', `<svg id="cursor-video" viewBox="0 0 30 30"><path d="M5 3 L5 24 L10.5 18.6 L14.4 27 L18 25.4 L14.2 17.2 L21.6 17.2 Z" fill="#0E121A" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/></svg>`)
    const c = document.getElementById('cursor-video')
    const xy = JSON.parse(sessionStorage.getItem('cursor-video') || 'null')
    if (xy) { c.style.opacity = 1; c.style.translate = `${xy[0] - 5}px ${xy[1] - 3}px` }
    addEventListener('mousemove', e => { c.style.opacity = 1; c.style.translate = `${e.clientX - 5}px ${e.clientY - 3}px`; sessionStorage.setItem('cursor-video', JSON.stringify([e.clientX, e.clientY])) }, true)
    addEventListener('mousedown', () => c.classList.add('pulsa'), true)
    addEventListener('mouseup', () => setTimeout(() => c.classList.remove('pulsa'), 120), true)
  }
  if (document.body) pon(); else addEventListener('DOMContentLoaded', pon)
})
const p = await ctx.newPage()
const cdp = await ctx.newCDPSession(p)
const cuadros = []
if (!ensayo) {
  mkdirSync(dirCuadros, { recursive: true })
  cdp.on('Page.screencastFrame', f => {
    writeFileSync(path.join(dirCuadros, `c${String(cuadros.length).padStart(5, '0')}.jpg`), Buffer.from(f.data, 'base64'))
    cuadros.push(f.metadata.timestamp)
    cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {})
  })
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 95, maxWidth: Math.round(W * DSF), maxHeight: Math.round(H * DSF), everyNthFrame: 1 })
}
const inicio = Date.now(), registro = []
const ahora = () => ((Date.now() - inicio) / 1000).toFixed(2)
await p.goto(url, { waitUntil: 'load', timeout: 60000 })

const curva = k => k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2 // power3.inOut
const dormir = ms => new Promise(r => setTimeout(r, ms))
let mx = W - 80, my = H / 2
const mover = async (x, y, ms) => {
  const n = Math.max(1, Math.round(ms / 16)), x0 = mx, y0 = my
  for (let i = 1; i <= n; i++) { const k = curva(i / n), arco = Math.sin(Math.PI * k) * 18; await p.mouse.move(x0 + (x - x0) * k, y0 + (y - y0) * k - arco); await dormir(16) }
  mx = x; my = y
}
// Centro del elemento visible más pequeño (el más específico) que contiene el texto.
const buscarTexto = t => p.evaluate(t => {
  let mejor = null
  for (const el of document.querySelectorAll('body *')) {
    if (el.id === 'cursor-video' || !el.textContent.includes(t) && !(el.value || '').includes?.(t) && el.getAttribute('aria-label') !== t) continue
    const r = el.getBoundingClientRect(), s = getComputedStyle(el)
    if (!r.width || !r.height || s.visibility === 'hidden' || s.display === 'none') continue
    if (!mejor || r.width * r.height < mejor[2]) mejor = [r.x + r.width / 2, r.y + r.height / 2, r.width * r.height, r.x, r.y, r.width, r.height]
  }
  return mejor
}, t)
const buscarCampo = async sel => { const r = await p.locator(sel).first().boundingBox({ timeout: 4000 }).catch(() => null); return r && [r.x + Math.min(r.width / 2, 160), r.y + r.height / 2, 0, r.x, r.y, r.width, r.height] }
const llegar = async (c, nombre, ms) => {
  if (!c) { console.log('No encuentro:', nombre); return false }
  if (c[1] < 0 || c[1] > H) { console.log(`«${nombre}» está fuera de la vista (y=${Math.round(c[1])}): desplaza antes`); return false }
  anotarCaja(c)
  if (ms !== null) await mover(c[0], c[1], ms)
  return true
}
// Deja en el registro la caja del elemento (px de la vista) para los resaltados de la composición.
const anotarCaja = c => registro.push(`${ahora()}   caja ${c.slice(3).map(n => Math.round(n)).join(' ')}`)
// Claves: «cuenta:USUARIO» la lee en el momento del archivo de CUENTAS (tabla «usuario | nombre | clave | papel»);
// «nueva» inventa una sola vez por toma una clave válida (para el cambio de contraseña); otra cosa = variable de entorno.
// Ninguna se escribe en disco ni en la consola.
let claveNueva = null
const clave = nombre => {
  if (nombre === 'nueva') {
    if (!claveNueva) { const az = 'abcdefghjkmnpqrstuvwxyz', r = n => Math.floor(Math.random() * n); claveNueva = 'Demo' + az[r(23)].toUpperCase() + az[r(23)] + az[r(23)] + r(10) + r(10) + r(10) + '#' + az[r(23)] }
    return claveNueva
  }
  const m = nombre.match(/^cuenta:(\S+)$/)
  if (!m) return process.env[nombre]
  if (!process.env.CUENTAS) { console.log('Falta la variable CUENTAS con la ruta de cuentas-demo.txt'); return null }
  const fila = readFileSync(process.env.CUENTAS, 'utf8').split(/\r?\n/).map(l => l.split('|').map(c => c.trim())).find(c => c[0] === m[1])
  return fila && fila[2]
}
const pulsar = async () => { await p.mouse.down(); await dormir(90); await p.mouse.up() }
const teclear = async (texto, ms) => { for (const ch of texto) { await p.keyboard.type(ch); await dormir(ms * (0.7 + 0.6 * Math.random())) } }

for (const linea of pasos) {
  const [cmd, ...a] = linea.split(/\s+/)
  registro.push(`${ahora()} ${linea}`) // «clave» solo registra el nombre de la variable
  if (cmd === 'espera') await dormir(+a[0])
  else if (cmd === 'arriba') await p.evaluate(() => scrollTo(0, 0))
  else if (cmd === 'rueda') {
    const total = +a[0], n = Math.max(1, Math.round(+(a[1] || 1600) / 16)); let hecho = 0
    for (let i = 1; i <= n; i++) { const obj = Math.round(total * curva(i / n)); await p.mouse.wheel(0, obj - hecho); hecho = obj; await dormir(16) }
  } else if (cmd === 'ir') await mover(+a[0], +a[1], +(a[2] || 900))
  else if (cmd === 'iratexto' || cmd === 'clictexto') {
    const t = a.slice(1).join(' ')
    if (await llegar(await buscarTexto(t), t, +a[0]) && cmd === 'clictexto') { await dormir(150); await pulsar() }
  } else if (cmd === 'iracampo' || cmd === 'clicampo') {
    if (await llegar(await buscarCampo(a[1]), a[1], +a[0]) && cmd === 'clicampo') { await dormir(150); await pulsar() }
  } else if (cmd === 'resaltatexto') { const t = a.join(' '); await llegar(await buscarTexto(t), t, null) }
  else if (cmd === 'resaltacampo') await llegar(await buscarCampo(a[0]), a[0], null)
  else if (cmd === 'clic') await pulsar()
  else if (cmd === 'escribe') await teclear(a.slice(1).join(' '), +a[0])
  else if (cmd === 'clave') {
    const v = clave(a[1])
    if (!v) console.log(`No tengo la clave de ${a[1]}`)
    else await teclear(v, +a[0])
  } else if (cmd === 'tecla') await p.keyboard.press(a[0])
  else if (cmd === 'borra') await p.locator(a[0]).first().fill('')
  else if (cmd === 'sube') await p.locator(a[0]).first().setInputFiles(a.slice(1).join(' '))
  else if (cmd === 'suelta') {
    const archivo = a.slice(1).join(' '), datos = readFileSync(archivo).toString('base64'), nombre = path.basename(archivo)
    await p.locator(a[0]).first().evaluate(async (zona, [datos, nombre]) => {
      const bin = Uint8Array.from(atob(datos), c => c.charCodeAt(0)), dt = new DataTransfer()
      dt.items.add(new File([bin], nombre, { type: nombre.endsWith('.pdf') ? 'application/pdf' : nombre.endsWith('.png') ? 'image/png' : 'image/jpeg' }))
      for (const t of ['dragenter', 'dragover', 'drop']) zona.dispatchEvent(new DragEvent(t, { bubbles: true, cancelable: true, dataTransfer: dt }))
    }, [datos, nombre])
  } else if (cmd === 'va') await p.goto(a[0], { waitUntil: 'load', timeout: 60000 })
  else if (cmd === 'espera_texto') await p.getByText(a.slice(1).join(' ')).first().waitFor({ timeout: +a[0] }).catch(() => console.log('No apareció:', a.slice(1).join(' ')))
  else if (cmd === 'marca') { /* solo registro */ }
  else if (cmd === 'tapa') await p.addStyleTag({ content: `${a.join(' ')}{filter:blur(7px)!important}` })
  else if (cmd === 'foto') {
    // Tras una navegación la captura puede fallar («Unable to capture screenshot»): espera la carga y reintenta.
    for (let i = 0; i < 4; i++) {
      try { await p.waitForLoadState('load', { timeout: 15000 }).catch(() => {}); await p.screenshot({ path: `${salida}-${a[0]}.png`, timeout: 15000 }); break }
      catch (e) { if (i === 3) console.log('No pude tomar la foto', a[0], e.message.split('\n')[0]); else await dormir(1500) }
    }
  }
  else console.log('Paso desconocido:', linea)
}
if (process.env.SESION_SALE) await ctx.storageState({ path: process.env.SESION_SALE })
if (ensayo) {
  console.log(JSON.stringify(await p.evaluate(() => ({ url: location.pathname, alto: document.documentElement.scrollHeight, scrollY }))))
} else {
  await cdp.send('Page.stopScreencast'); await dormir(300)
  const nombre = i => `c${String(i).padStart(5, '0')}.jpg`
  // Chrome a veces entrega cuadros fuera de orden: se ordenan por su marca de tiempo y se descartan los repetidos.
  const orden = cuadros.map((t, i) => [t, i]).sort((x, y) => x[0] - y[0]).filter((c, k, l) => !k || c[0] > l[k - 1][0])
  const lista = orden.map(([t, i], k) => `file '${nombre(i)}'\nduration ${((orden[k + 1]?.[0] ?? t + 0.5) - t).toFixed(4)}`).join('\n')
  writeFileSync(path.join(dirCuadros, 'lista.txt'), `${lista}\nfile '${nombre(orden.at(-1)[1])}'\n`)
  const r = spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(dirCuadros, 'lista.txt'),
    '-vf', `fps=60,scale=${SAL}:-2:flags=lanczos,format=yuv420p`, '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', salida + '.mp4'], { stdio: 'inherit' })
  const dur = orden.length ? orden.at(-1)[0] - orden[0][0] : 0
  console.log(`cuadros ${cuadros.length} en ${dur.toFixed(1)} s → ${salida}.mp4`, r.status === 0 ? 'OK' : 'ERROR ffmpeg')
}
// Los tiempos del registro se pasan al reloj del video: 0 = primer cuadro grabado.
const desfase = !ensayo && cuadros.length ? Math.min(...cuadros) - inicio / 1000 : 0
writeFileSync(salida + '-registro.txt', registro.map(l => l.replace(/^[\d.]+/, t => Math.max(0, t - desfase).toFixed(2))).join('\n') + '\n')
await b.close()
